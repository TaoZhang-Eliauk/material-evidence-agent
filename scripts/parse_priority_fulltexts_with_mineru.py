import hashlib
import shutil
import json
import os
import re
import subprocess
import argparse
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from mineru import MinerU
from pypdf import PdfReader


ROOT = Path(__file__).resolve().parents[1]
SOURCE_DIR = ROOT / "data" / "pdf" / "core_v1"
OUTPUT_ROOT = ROOT / "data" / "parsed" / "mineru" / "core_v1"
# Path to poppler's pdfinfo; override with the PDFINFO environment variable.
PDFINFO = Path(os.environ.get("PDFINFO", shutil.which("pdfinfo") or "pdfinfo"))
FALLBACK_PDFINFO = PDFINFO
CHUNK_SIZE = 20


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def page_count(path: Path) -> int:
    errors = []
    for executable in (PDFINFO, FALLBACK_PDFINFO):
        if not executable.exists():
            errors.append(f"missing: {executable}")
            continue
        try:
            completed = subprocess.run(
                [str(executable), str(path)],
                check=True,
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
            )
        except subprocess.CalledProcessError as exc:
            errors.append(f"{executable}: exit {exc.returncode}")
            continue
        match = re.search(r"^Pages:\s+(\d+)\s*$", completed.stdout, flags=re.MULTILINE)
        if match:
            return int(match.group(1))
        errors.append(f"{executable}: no page-count output")
    try:
        return len(PdfReader(str(path)).pages)
    except Exception as exc:
        errors.append(f"pypdf: {exc}")
    raise RuntimeError(f"Could not determine page count for {path}: {'; '.join(errors)}")


def ranges(total: int) -> list[tuple[int, int]]:
    return [(start, min(start + CHUNK_SIZE - 1, total)) for start in range(1, total + 1, CHUNK_SIZE)]


def parse_one(client: MinerU, source: Path, *, precision: bool = False) -> dict:
    paper_id = source.name.split("_", 1)[0]
    output_dir = OUTPUT_ROOT / paper_id
    output_dir.mkdir(parents=True, exist_ok=True)
    audit_path = output_dir / "parse_audit.json"
    full_markdown = output_dir / "paper_full.md"
    total_pages = page_count(source)
    started = datetime.now(timezone.utc)
    chunk_records = []
    markdown_parts = []

    for index, (start, end) in enumerate(ranges(total_pages), start=1):
        label = f"{start}-{end}"
        chunk_path = output_dir / f"paper_pages_{start}_{end}.md"
        chunk_started = datetime.now(timezone.utc)
        try:
            if precision:
                result = client.extract(
                    str(source),
                    model="vlm",
                    ocr=False,
                    formula=True,
                    table=False,
                    language="en",
                    pages=label,
                    timeout=600,
                )
            else:
                result = client.flash_extract(
                    str(source),
                    language="en",
                    page_range=label,
                    is_ocr=False,
                    enable_formula=True,
                    enable_table=False,
                    timeout=300,
                )
            chunk_completed = datetime.now(timezone.utc)
            record = {
                "chunk_index": index,
                "page_range": label,
                "task_id": result.task_id,
                "state": result.state,
                "error_code": result.err_code,
                "error_message": result.error,
                "duration_seconds": round((chunk_completed - chunk_started).total_seconds(), 3),
                "markdown_characters": len(result.markdown or ""),
            }
            chunk_records.append(record)
            if result.state != "done" or not result.markdown:
                raise RuntimeError(
                    f"MinerU returned state={result.state!r}, "
                    f"err_code={result.err_code!r}, error={result.error!r}"
                )
            result.save_markdown(str(chunk_path), with_images=True)
            markdown_parts.append(f"<!-- SOURCE_PAGES: {label} -->\n\n{result.markdown.strip()}\n")
            print("CHUNK_OK", paper_id, label, len(result.markdown), flush=True)
        except Exception as exc:
            chunk_records.append(
                {
                    "chunk_index": index,
                    "page_range": label,
                    "state": "failed",
                    "error_message": str(exc),
                    "duration_seconds": round(
                        (datetime.now(timezone.utc) - chunk_started).total_seconds(), 3
                    ),
                }
            )
            audit = {
                "paper_id": paper_id,
                "source_path": str(source),
                "source_sha256": sha256(source),
                "source_size_bytes": source.stat().st_size,
                "source_page_count": total_pages,
                "result_state": "failed",
                "chunks": chunk_records,
            }
            audit_path.write_text(
                json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
            )
            print("PAPER_FAILED", paper_id, label, str(exc), flush=True)
            return audit

    full_markdown.write_text("\n\n".join(markdown_parts), encoding="utf-8")
    completed = datetime.now(timezone.utc)
    audit = {
        "paper_id": paper_id,
        "source_path": str(source),
        "source_sha256": sha256(source),
        "source_size_bytes": source.stat().st_size,
        "source_page_count": total_pages,
        "parser": "MinerU Open SDK",
        "parser_version": version("mineru-open-sdk"),
        "mode": "precision_chunked" if precision else "flash_chunked",
        "external_api_dependency": True,
        "token_required": precision,
        "chunk_size_pages": CHUNK_SIZE,
        "parameters": {
            "language": "en",
            "is_ocr": False,
            "enable_formula": True,
            "enable_table": False,
        },
        "started_at_utc": started.isoformat(),
        "completed_at_utc": completed.isoformat(),
        "duration_seconds": round((completed - started).total_seconds(), 3),
        "chunks": chunk_records,
        "result_state": "done",
        "markdown_path": str(full_markdown),
        "markdown_characters": len(full_markdown.read_text(encoding="utf-8")),
    }
    audit_path.write_text(
        json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("PAPER_OK", paper_id, total_pages, audit["markdown_characters"], flush=True)
    return audit


def main() -> None:
    global SOURCE_DIR, OUTPUT_ROOT
    parser = argparse.ArgumentParser()
    parser.add_argument("--paper", action="append", help="Paper ID to parse, e.g. R13; may be supplied more than once")
    parser.add_argument(
        "--source-dir",
        type=Path,
        default=SOURCE_DIR,
        help="Directory containing PDF files; defaults to the core_v1 PDF directory",
    )
    parser.add_argument(
        "--output-root",
        type=Path,
        default=OUTPUT_ROOT,
        help="Directory for MinerU output; defaults to the core_v1 parse directory",
    )
    parser.add_argument(
        "--precision",
        action="store_true",
        help="Use the token-authenticated standard API; requires MINERU_TOKEN in the environment",
    )
    args = parser.parse_args()
    SOURCE_DIR = args.source_dir
    OUTPUT_ROOT = args.output_root
    OUTPUT_ROOT.mkdir(parents=True, exist_ok=True)
    sources = sorted(SOURCE_DIR.glob("*.pdf"), key=lambda path: path.name.casefold())
    if args.paper:
        wanted = {value.upper() for value in args.paper}
        sources = [source for source in sources if source.name.split("_", 1)[0].upper() in wanted]
        missing = wanted - {source.name.split("_", 1)[0].upper() for source in sources}
        if missing:
            raise ValueError(f"No PDF found for requested paper IDs: {sorted(missing)}")
    token = os.environ.get("MINERU_TOKEN") if args.precision else None
    if args.precision and not token:
        raise RuntimeError("--precision requires MINERU_TOKEN in the environment")
    client = MinerU(token)
    manifest = [parse_one(client, source, precision=args.precision) for source in sources]
    manifest_path = OUTPUT_ROOT / "parse_manifest.json"
    manifest_path.write_text(
        json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("DONE", sum(item["result_state"] == "done" for item in manifest), len(manifest))
    print("MANIFEST", manifest_path)


if __name__ == "__main__":
    main()
