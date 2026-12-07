import hashlib
import json
import os
import re
import sys
import time
import argparse
from datetime import datetime, timezone
from pathlib import Path

import httpx
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
INPUT_MANIFEST = ROOT / "data" / "extracted" / "core_v1" / "llm_v2_input_manifest.json"
SCHEMA = ROOT / "schemas" / "material_evidence_record.schema.json"
SYSTEM_PROMPT = Path(
    os.getenv("LLM_SYSTEM_PROMPT")
    or ROOT / "prompts" / "material_extraction_system_v2.txt"
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def compact_whitespace(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def render_mineru_latex(value: str) -> str:
    """Reduce MinerU's inline math markup without changing words or values."""
    def render_math(match: re.Match[str]) -> str:
        math = match.group(1)
        replacements = {
            r"\approx": "≈", r"\times": "×", r"\circ": "°", r"\cdot": "·",
            r"\sigma": "σ", r"\mathrm": "", r"\mathsf": "", r"\mathbf": "",
            r"\operatorname": "", r"\text": "", r"\bar": "",
        }
        for source, target in replacements.items():
            math = math.replace(source, target)
        math = re.sub(r"\\(?:mathrm|mathsf|mathbf|operatorname|text|bar)\s*", "", math)
        math = re.sub(r"\\[ ,!]", "", math)
        math = re.sub(r"\\", "", math)
        math = re.sub(r"_\s*\{\s*([^{}]*)\s*\}", r"\1", math)
        math = re.sub(r"\^\s*\{\s*([^{}]*)\s*\}", r"^\1", math)
        math = math.replace("{", "").replace("}", "")
        math = math.replace("_", "").replace("^°", "°")
        return re.sub(r"\s+", "", math)

    value = re.sub(r"\$([^$]*)\$", render_math, value)
    return compact_whitespace(value)


def quote_comparison_key(value: str) -> str:
    rendered = render_mineru_latex(value).replace("·", "-")
    return re.sub(r"\s+", "", rendered)


def quote_matches_source(quote: str, source: str) -> bool:
    normalized_source = compact_whitespace(source)
    normalized_quote = compact_whitespace(quote)
    if normalized_quote in normalized_source:
        return True
    rendered_source = render_mineru_latex(source)
    rendered_quote = render_mineru_latex(quote)
    if rendered_quote in rendered_source:
        return True
    source_key = quote_comparison_key(source)
    quote_key = quote_comparison_key(quote)
    if quote_key in source_key:
        return True
    spans = [compact_whitespace(part) for part in re.split(r"(?:\.{3}|…)", quote)]
    spans = [span for span in spans if span]
    if len(spans) < 2:
        return False
    cursor = 0
    for span in spans:
        position = source_key.find(quote_comparison_key(span), cursor)
        if position < 0:
            return False
        cursor = position + len(span)
    return True


def section_for_line(lines: list[str], line_number: int) -> str:
    for index in range(line_number - 1, -1, -1):
        if lines[index].startswith("## "):
            return lines[index][3:].strip()
        if lines[index].startswith("# "):
            return lines[index][2:].strip()
    return "Unknown"


def page_range_for_line(lines: list[str], line_number: int) -> str:
    current = "unknown"
    for index in range(line_number):
        line = lines[index]
        if line.startswith("<!-- SOURCE_PAGES:"):
            current = line.removeprefix("<!-- SOURCE_PAGES:").removesuffix("-->").strip()
    return current


def normalize_multi_value_conditions(record: dict) -> None:
    conditions = record.get("conditions") or {}
    other = conditions.get("other") or []
    if not isinstance(other, list):
        other = [str(other)]
    for field in ("temperature_K", "anion_disorder_fraction", "lithium_vacancies"):
        value = conditions.get(field)
        if not isinstance(value, list):
            continue
        if len(value) == 1:
            conditions[field] = value[0]
        else:
            other.append(f"{field}: [{', '.join(str(item) for item in value)}]")
            conditions[field] = None
    conditions["other"] = other
    record["conditions"] = conditions


def verify_and_enrich_records(
    records: list[dict], lines: list[str], markdown: Path, *, record_id_offset: int = 0,
    record_id_prefix: str | None = None,
) -> list[dict]:
    verified = []
    prefix = record_id_prefix or markdown.parent.name
    for index, record in enumerate(records, start=1):
        record["record_id"] = f"{prefix}-LLM{record_id_offset + index:03d}"
        normalize_multi_value_conditions(record)
        evidence = record.get("evidence") or {}
        start = evidence.get("line_start")
        end = evidence.get("line_end")
        quote = evidence.get("quote") or ""
        if not isinstance(start, int) or not isinstance(end, int):
            raise ValueError(f"Non-integer evidence range for {record['record_id']}")
        if start < 1 or end < start or end > len(lines):
            raise ValueError(f"Invalid evidence range for {record['record_id']}: {start}-{end}")
        source = "\n".join(lines[start - 1 : end])
        if not quote_matches_source(quote, source):
            raise ValueError(
                f"Evidence quote mismatch for {record['record_id']} at lines {start}-{end}"
            )
        record["evidence"] = {
            "quote": quote,
            "markdown_file": Path(os.path.relpath(markdown, ROOT)).as_posix(),
            "line_start": start,
            "line_end": end,
            "section": section_for_line(lines, start),
            "source_page_range": page_range_for_line(lines, start),
        }
        record["verification_status"] = "llm_extracted_quote_verified"
        verified.append(record)
    return verified


def verify_records_with_rejections(
    records: list[dict], lines: list[str], markdown: Path, *, record_id_prefix: str | None = None,
) -> tuple[list[dict], list[dict]]:
    verified, rejected = [], []
    for index, original in enumerate(records, start=1):
        record = json.loads(json.dumps(original))
        try:
            verified.extend(
                verify_and_enrich_records(
                    [record], lines, markdown, record_id_offset=index - 1,
                    record_id_prefix=record_id_prefix,
                )
            )
        except Exception as exc:
            evidence = original.get("evidence") or {}
            rejected.append(
                {
                    "model_record_index": index,
                    "model_record_id": original.get("record_id", ""),
                    "line_start": evidence.get("line_start"),
                    "line_end": evidence.get("line_end"),
                    "reason": str(exc),
                }
            )
    return verified, rejected


def apply_line_number_map(records: list[dict], paper: dict) -> list[dict]:
    map_path = paper.get("line_number_map_path")
    if not map_path:
        return records
    mapping = {int(key): int(value) for key, value in json.loads(Path(map_path).read_text(encoding="utf-8")).items()}
    mapped = json.loads(json.dumps(records))
    for record in mapped:
        evidence = record.get("evidence") or {}
        for key in ("line_start", "line_end"):
            value = evidence.get(key)
            if value not in mapping:
                raise ValueError(f"Local evidence line {value!r} is not present in the explicit line-number map")
            evidence[key] = mapping[value]
    return mapped


def run_paper(client: httpx.Client, paper: dict, *, endpoint: str, model: str) -> dict:
    paper_id = paper["paper_id"]
    numbered_path = Path(paper["numbered_source_path"])
    markdown = Path(paper["markdown_path"])
    output_dir = numbered_path.parent
    raw_path = output_dir / "raw_model_response.json"
    evidence_path = output_dir / "evidence_llm.json"
    audit_path = output_dir / "llm_call_audit.json"
    numbered_source = numbered_path.read_text(encoding="utf-8")
    lines = markdown.read_text(encoding="utf-8").splitlines()
    system_prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
    request_body = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {
                "role": "user",
                "content": "Extract all relevant claims from the following numbered source and return JSON.\n\n"
                + numbered_source,
            },
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0,
        "max_completion_tokens": 12000,
        "stream": False,
    }
    if "aliyuncs.com" in endpoint:
        request_body["enable_thinking"] = False
    elif "deepseek.com" in endpoint:
        request_body["thinking"] = {"type": "disabled"}

    started_at = datetime.now(timezone.utc)
    started = time.perf_counter()
    audit = {
        "paper_id": paper_id,
        "created_at_utc": started_at.isoformat(),
        "endpoint": endpoint,
        "model": model,
        "system_prompt_file": str(SYSTEM_PROMPT),
        "system_prompt_sha256": sha256_file(SYSTEM_PROMPT),
        "request_body_sha256": sha256_bytes(
            json.dumps(request_body, ensure_ascii=False, sort_keys=True).encode("utf-8")
        ),
        "source_sha256": sha256_bytes(numbered_source.encode("utf-8")),
        "api_key_logged": False,
        "status": "failed",
    }
    try:
        response = client.post(
            endpoint,
            headers={
                "Authorization": f"Bearer {os.environ['DASHSCOPE_API_KEY']}",
                "Content-Type": "application/json",
            },
            json=request_body,
        )
        audit["duration_seconds"] = round(time.perf_counter() - started, 3)
        response.raise_for_status()
        raw = response.json()
        raw_path.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        content = raw["choices"][0]["message"].get("content") or ""
        model_output = json.loads(content)
        if set(model_output) != {"records"} or not isinstance(model_output["records"], list):
            raise ValueError("LLM output must contain only a records array")
        mapped_records = apply_line_number_map(model_output["records"], paper)
        records, rejected_records = verify_records_with_rejections(
            mapped_records, lines, markdown, record_id_prefix=paper_id
        )
        if not records:
            raise ValueError("No model records passed evidence validation")
        payload = {
            "document": {
                "title": paper["title"],
                "doi": paper["doi"],
                "sciverse_unique_id": "",
                "source_file": Path(os.path.relpath(markdown, ROOT)).as_posix(),
                "source_sha256": sha256_file(markdown),
            },
            "extraction": {
                "extractor": f"LLM structured extraction: {model}",
                "created_at_utc": datetime.now(timezone.utc).isoformat(),
                "scope": "Title through conclusions; references and administrative sections excluded",
                "limitations": [
                    "Model output accepted only after JSON Schema and exact-quote validation",
                    "MinerU chunk page ranges are recorded; exact per-record PDF page mapping remains approximate",
                    "No material-expert review has been completed",
                    f"{len(rejected_records)} model records were rejected by evidence validation",
                ],
            },
            "records": records,
        }
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        Draft202012Validator(schema).validate(payload)
        evidence_path.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        audit.update(
            {
                "status": "done",
                "response_id": raw.get("id"),
                "finish_reason": raw.get("choices", [{}])[0].get("finish_reason"),
                "usage": raw.get("usage", {}),
                "record_count": len(records),
                "rejected_record_count": len(rejected_records),
                "rejected_records": rejected_records,
                "line_number_map_path": paper.get("line_number_map_path", ""),
                "schema_valid": True,
                "all_quotes_verified": True,
            }
        )
        print("PAPER_OK", paper_id, len(records), flush=True)
    except Exception as exc:
        audit["duration_seconds"] = round(time.perf_counter() - started, 3)
        audit["error"] = str(exc)
        print("PAPER_FAILED", paper_id, str(exc), flush=True)
    finally:
        audit_path.write_text(
            json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
    return audit


def replay_paper(paper: dict) -> dict:
    """Validate a saved API response after a local validator improvement."""
    paper_id = paper["paper_id"]
    numbered_path = Path(paper["numbered_source_path"])
    markdown = Path(paper["markdown_path"])
    output_dir = numbered_path.parent
    raw_path = output_dir / "raw_model_response.json"
    evidence_path = output_dir / "evidence_llm.json"
    audit_path = output_dir / "llm_call_audit.json"
    audit = json.loads(audit_path.read_text(encoding="utf-8")) if audit_path.exists() else {}
    try:
        raw = json.loads(raw_path.read_text(encoding="utf-8"))
        content = raw["choices"][0]["message"].get("content") or ""
        model_output = json.loads(content)
        if set(model_output) != {"records"} or not isinstance(model_output["records"], list):
            raise ValueError("LLM output must contain only a records array")
        lines = markdown.read_text(encoding="utf-8").splitlines()
        mapped_records = apply_line_number_map(model_output["records"], paper)
        records, rejected_records = verify_records_with_rejections(
            mapped_records, lines, markdown, record_id_prefix=paper_id
        )
        if not records:
            raise ValueError("No model records passed evidence validation")
        payload = {
            "document": {
                "title": paper["title"], "doi": paper["doi"], "sciverse_unique_id": "",
                "source_file": Path(os.path.relpath(markdown, ROOT)).as_posix(), "source_sha256": sha256_file(markdown),
            },
            "extraction": {
                "extractor": f"LLM structured extraction: {raw.get('model', 'unknown')}",
                "created_at_utc": datetime.now(timezone.utc).isoformat(),
                "scope": "Title through conclusions; references and administrative sections excluded",
                "limitations": [
                    "Saved model output replayed after LaTeX-aware quote validation",
                    "MinerU chunk page ranges are recorded; exact per-record PDF page mapping remains approximate",
                    "No material-expert review has been completed",
                    f"{len(rejected_records)} model records were rejected by evidence validation",
                ],
            },
            "records": records,
        }
        Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8"))).validate(payload)
        evidence_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        audit.update({
            "status": "done", "record_count": len(records),
            "rejected_record_count": len(rejected_records), "rejected_records": rejected_records,
            "line_number_map_path": paper.get("line_number_map_path", ""),
            "schema_valid": True,
            "all_quotes_verified": True, "replayed_at_utc": datetime.now(timezone.utc).isoformat(),
            "replay_reason": "LaTex-aware quote validator added; no API request was made",
        })
        audit.pop("error", None)
        print("REPLAY_OK", paper_id, len(records), flush=True)
    except Exception as exc:
        audit.update({"status": "failed", "replay_error": str(exc)})
        print("REPLAY_FAILED", paper_id, str(exc), flush=True)
    audit_path.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return audit


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--replay", action="store_true", help="Validate saved raw responses without an API call")
    parser.add_argument("--force", action="store_true", help="Re-run papers that already have a completed audit")
    parser.add_argument("--input-manifest", type=Path, default=INPUT_MANIFEST)
    parser.add_argument("--paper", action="append", help="Restrict execution to one or more paper IDs")
    args = parser.parse_args()
    manifest_path = args.input_manifest
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if args.replay:
        audits = [replay_paper(paper) for paper in manifest["papers"] if (Path(paper["numbered_source_path"]).parent / "raw_model_response.json").exists()]
        print("REPLAY_DONE", sum(item["status"] == "done" for item in audits), len(audits))
        return 0 if audits and all(item["status"] == "done" for item in audits) else 1
    if not os.getenv("DASHSCOPE_API_KEY"):
        print("ERROR: DASHSCOPE_API_KEY is not configured", file=sys.stderr)
        return 2
    base_url = (os.getenv("LLM_BASE_URL") or "").rstrip("/")
    if not base_url:
        print("ERROR: LLM_BASE_URL is not configured", file=sys.stderr)
        return 2
    endpoint = f"{base_url}/chat/completions"
    model = os.getenv("LLM_MODEL") or "qwen3.7-plus"
    papers = manifest["papers"]
    if args.paper:
        wanted = {paper_id.upper() for paper_id in args.paper}
        papers = [paper for paper in papers if paper["paper_id"].upper() in wanted]
        missing = wanted - {paper["paper_id"].upper() for paper in papers}
        if missing:
            raise ValueError(f"No matching paper IDs in manifest: {sorted(missing)}")
    if not args.force:
        papers = [
            paper
            for paper in papers
            if not (
                (Path(paper["numbered_source_path"]).parent / "llm_call_audit.json").exists()
                and json.loads(
                    (Path(paper["numbered_source_path"]).parent / "llm_call_audit.json").read_text(
                        encoding="utf-8"
                    )
                ).get("status")
                == "done"
            )
        ]
    if not papers:
        print("DONE 0 0")
        print("No incomplete papers require an API call")
        return 0
    with httpx.Client(timeout=300.0) as client:
        audits = [
            run_paper(client, paper, endpoint=endpoint, model=model)
            for paper in papers
        ]
    summary_path = manifest_path.parent / "llm_v2_run_summary.json"
    summary_path.write_text(
        json.dumps(audits, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    completed = sum(item["status"] == "done" for item in audits)
    print("DONE", completed, len(audits))
    print("SUMMARY", summary_path)
    return 0 if completed == len(audits) else 1


if __name__ == "__main__":
    raise SystemExit(main())
