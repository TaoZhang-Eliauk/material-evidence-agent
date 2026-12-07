import argparse
import hashlib
import json
import os
import re
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

import httpx
from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
RUN_LABEL = os.getenv("LLM_RUN_LABEL") or "llm_v1"
MARKDOWN = ROOT / "data" / "parsed" / "mineru" / "s41524-020-00432-1" / "paper_full.md"
PDF = ROOT / "data" / "pdf" / "pilot" / "s41524-020-00432-1_arxiv.pdf"
SCHEMA = ROOT / "schemas" / "material_evidence_record.schema.json"
SYSTEM_PROMPT = Path(os.getenv("LLM_SYSTEM_PROMPT") or ROOT / "prompts" / "material_extraction_system.txt")
OUTPUT_DIR = ROOT / "data" / "extracted" / "s41524-020-00432-1" / RUN_LABEL
PREPARED_INPUT = OUTPUT_DIR / "numbered_source.txt"
RAW_RESPONSE = OUTPUT_DIR / "raw_model_response.json"
EVIDENCE_OUTPUT = OUTPUT_DIR / "evidence_llm.json"
AUDIT_OUTPUT = OUTPUT_DIR / "llm_call_audit.json"

SECTION_PREFIXES = (
    "## Abstract",
    "## 2.",
    "## 3.",
    "## 4. Conclusions",
)


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def pdf_sha256() -> str:
    """Hash of the source PDF; the PDF is not redistributed, so fall back to the recorded hash."""
    if PDF.exists():
        return sha256_file(PDF)
    if EVIDENCE_OUTPUT.exists():
        return json.loads(EVIDENCE_OUTPUT.read_text(encoding="utf-8"))["document"]["source_sha256"]
    return "0" * 64


def selected_line_numbers(lines: list[str]) -> list[int]:
    headings = []
    for index, line in enumerate(lines, start=1):
        if line.startswith("## "):
            headings.append((index, line))
    selected = set()
    for position, (start, heading) in enumerate(headings):
        if not heading.startswith(SECTION_PREFIXES):
            continue
        end = headings[position + 1][0] - 1 if position + 1 < len(headings) else len(lines)
        selected.update(range(start, end + 1))
    return sorted(selected)


def prepare_source(lines: list[str]) -> str:
    numbers = selected_line_numbers(lines)
    return "\n".join(f"L{number:04d}: {lines[number - 1]}" for number in numbers)


def section_for_line(lines: list[str], line_number: int) -> str:
    for index in range(line_number - 1, -1, -1):
        if lines[index].startswith("## "):
            return lines[index][3:].strip()
    return "Unknown"


def page_range_for_line(lines: list[str], line_number: int) -> str:
    current = "unknown"
    for index in range(line_number):
        line = lines[index]
        if line.startswith("<!-- SOURCE_PAGES:"):
            current = line.removeprefix("<!-- SOURCE_PAGES:").removesuffix("-->").strip()
    return current


def compact_whitespace(value: str) -> str:
    return re.sub(r"\s+", " ", value).strip()


def quote_matches_source(quote: str, source: str) -> bool:
    """Accept a contiguous quote or ordered verbatim spans joined by an ellipsis."""
    normalized_source = compact_whitespace(source)
    normalized_quote = compact_whitespace(quote)
    if normalized_quote in normalized_source:
        return True

    spans = [compact_whitespace(part) for part in re.split(r"(?:\.{3}|…)", quote)]
    spans = [span for span in spans if span]
    if len(spans) < 2:
        return False

    cursor = 0
    for span in spans:
        position = normalized_source.find(span, cursor)
        if position < 0:
            return False
        cursor = position + len(span)
    return True


def normalize_multi_value_conditions(record: dict) -> None:
    """Preserve multi-valued conditions without violating scalar Schema fields."""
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
            rendered = ", ".join(str(item) for item in value)
            other.append(f"{field}: [{rendered}]")
            conditions[field] = None
    conditions["other"] = other
    record["conditions"] = conditions


def verify_and_enrich_records(records: list[dict], lines: list[str]) -> list[dict]:
    verified = []
    for index, record in enumerate(records, start=1):
        record["record_id"] = record.get("record_id") or f"LLM{index:03d}"
        normalize_multi_value_conditions(record)
        evidence = record.get("evidence") or {}
        start = evidence.get("line_start")
        end = evidence.get("line_end")
        quote = evidence.get("quote") or ""
        if not isinstance(start, int) or not isinstance(end, int) or start < 1 or end < start or end > len(lines):
            raise ValueError(f"Invalid evidence line range for {record['record_id']}: {start}-{end}")
        source = "\n".join(lines[start - 1:end])
        if not quote_matches_source(quote, source):
            raise ValueError(f"Evidence quote mismatch for {record['record_id']} at lines {start}-{end}")
        record["evidence"] = {
            "quote": quote,
            "markdown_file": Path(os.path.relpath(MARKDOWN, ROOT)).as_posix(),
            "line_start": start,
            "line_end": end,
            "section": section_for_line(lines, start),
            "source_page_range": page_range_for_line(lines, start),
        }
        record["verification_status"] = "llm_extracted_quote_verified"
        verified.append(record)
    return verified


def build_payload(records: list[dict], *, model: str, endpoint: str) -> dict:
    return {
        "document": {
            "title": "Diffusion of Lithium Ions in Lithium-Argyrodite Solid-State Electrolytes from Equilibrium and Nonequilibrium Molecular Dynamics Simulations",
            "doi": "10.1038/s41524-020-00432-1",
            "sciverse_unique_id": "",
            "source_file": Path(os.path.relpath(PDF, ROOT)).as_posix(),
            "source_sha256": pdf_sha256(),
        },
        "extraction": {
            "extractor": f"LLM structured extraction: {model}",
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "scope": "Abstract, computational methods, results and conclusions from one pilot paper",
            "limitations": [
                "Model output is accepted only after JSON Schema and exact-quote validation",
                "MinerU chunk page ranges are recorded; exact PDF page mapping is pending",
                f"External endpoint used: {endpoint}",
            ],
        },
        "records": records,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--prepare-only", action="store_true")
    args = parser.parse_args()

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    lines = MARKDOWN.read_text(encoding="utf-8").splitlines()
    numbered_source = prepare_source(lines)
    PREPARED_INPUT.write_text(numbered_source + "\n", encoding="utf-8")
    print("PREPARED_SOURCE", PREPARED_INPUT)
    print("SOURCE_LINES", len(numbered_source.splitlines()))
    print("SOURCE_CHARACTERS", len(numbered_source))
    if args.prepare_only:
        return 0

    api_key = os.getenv("LLM_API_KEY") or os.getenv("DASHSCOPE_API_KEY") or os.getenv("DEEPSEEK_API_KEY")
    if not api_key:
        print("ERROR: LLM_API_KEY, DASHSCOPE_API_KEY or DEEPSEEK_API_KEY is not configured", file=sys.stderr)
        return 2
    base_url = (os.getenv("LLM_BASE_URL") or "").rstrip("/")
    if not base_url:
        print("ERROR: LLM_BASE_URL is not configured", file=sys.stderr)
        return 2
    model = os.getenv("LLM_MODEL") or "qwen3.7-plus"
    endpoint = f"{base_url}/chat/completions"
    system_prompt = SYSTEM_PROMPT.read_text(encoding="utf-8")
    user_prompt = (
        "Extract all relevant claims from the following numbered source and return JSON.\n\n"
        + numbered_source
    )
    request_body = {
        "model": model,
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ],
        "response_format": {"type": "json_object"},
        "temperature": 0,
        "max_completion_tokens": 12000,
        "stream": False,
    }
    if "aliyuncs.com" in base_url:
        request_body["enable_thinking"] = False
    elif "deepseek.com" in base_url:
        request_body["thinking"] = {"type": "disabled"}

    started = time.perf_counter()
    with httpx.Client(timeout=300.0) as client:
        response = client.post(
            endpoint,
            headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"},
            json=request_body,
        )
    duration = time.perf_counter() - started
    response.raise_for_status()
    raw = response.json()
    RAW_RESPONSE.write_text(json.dumps(raw, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    content = raw["choices"][0]["message"].get("content") or ""
    if not content.strip():
        raise ValueError("LLM returned empty content")
    model_output = json.loads(content)
    if set(model_output) != {"records"} or not isinstance(model_output["records"], list):
        raise ValueError("LLM output must contain only a records array")
    records = verify_and_enrich_records(model_output["records"], lines)
    payload = build_payload(records, model=model, endpoint=endpoint)
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    Draft202012Validator(schema).validate(payload)
    EVIDENCE_OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    audit = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "endpoint": endpoint,
        "model": model,
        "run_label": RUN_LABEL,
        "system_prompt_file": str(SYSTEM_PROMPT),
        "system_prompt_sha256": sha256_file(SYSTEM_PROMPT),
        "request_body_sha256": sha256_bytes(json.dumps(request_body, ensure_ascii=False, sort_keys=True).encode("utf-8")),
        "source_sha256": sha256_bytes(numbered_source.encode("utf-8")),
        "duration_seconds": round(duration, 3),
        "response_id": raw.get("id"),
        "finish_reason": raw.get("choices", [{}])[0].get("finish_reason"),
        "usage": raw.get("usage", {}),
        "record_count": len(records),
        "schema_valid": True,
        "all_quotes_verified": True,
        "api_key_logged": False,
    }
    AUDIT_OUTPUT.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("LLM_EXTRACTION_OK")
    print("RECORDS", len(records))
    print("EVIDENCE", EVIDENCE_OUTPUT)
    print("AUDIT", AUDIT_OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
