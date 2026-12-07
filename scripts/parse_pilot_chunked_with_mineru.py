import hashlib
import json
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from mineru import MinerU


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "pdf" / "pilot" / "s41524-020-00432-1_arxiv.pdf"
OUTPUT_DIR = ROOT / "data" / "parsed" / "mineru" / "s41524-020-00432-1"
FULL_MARKDOWN = OUTPUT_DIR / "paper_full.md"
AUDIT = OUTPUT_DIR / "parse_audit_full.json"
PAGE_RANGES = ("1-20", "21-32")


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    client = MinerU()
    started = datetime.now(timezone.utc)
    chunk_records = []
    markdown_parts = []

    for index, page_range in enumerate(PAGE_RANGES, start=1):
        chunk_started = datetime.now(timezone.utc)
        result = client.flash_extract(
            str(SOURCE),
            language="en",
            page_range=page_range,
            is_ocr=False,
            enable_formula=True,
            enable_table=False,
            timeout=300,
        )
        chunk_completed = datetime.now(timezone.utc)
        record = {
            "chunk_index": index,
            "page_range": page_range,
            "task_id": result.task_id,
            "state": result.state,
            "error_code": result.err_code,
            "error_message": result.error,
            "duration_seconds": round((chunk_completed - chunk_started).total_seconds(), 3),
            "markdown_characters": len(result.markdown or ""),
        }
        chunk_records.append(record)
        if result.state != "done" or not result.markdown:
            AUDIT.write_text(
                json.dumps({"chunks": chunk_records}, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            raise RuntimeError(
                f"MinerU chunk {page_range} failed: "
                f"err_code={result.err_code!r}, error={result.error!r}"
            )
        chunk_path = OUTPUT_DIR / f"paper_pages_{page_range.replace('-', '_')}.md"
        result.save_markdown(str(chunk_path), with_images=True)
        markdown_parts.append(f"<!-- SOURCE_PAGES: {page_range} -->\n\n{result.markdown.strip()}\n")
        print("CHUNK_OK", page_range, len(result.markdown))

    FULL_MARKDOWN.write_text("\n\n".join(markdown_parts), encoding="utf-8")
    completed = datetime.now(timezone.utc)
    audit = {
        "source_path": str(SOURCE),
        "source_sha256": sha256(SOURCE),
        "source_size_bytes": SOURCE.stat().st_size,
        "source_page_count": 32,
        "parser": "MinerU Open SDK",
        "parser_version": version("mineru-open-sdk"),
        "mode": "flash_chunked",
        "external_api_dependency": True,
        "token_required": False,
        "single_call_page_limit": 20,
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
        "markdown_path": str(FULL_MARKDOWN),
        "markdown_characters": len(FULL_MARKDOWN.read_text(encoding="utf-8")),
    }
    AUDIT.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("MINERU_FULL_PARSE_OK")
    print("MARKDOWN", FULL_MARKDOWN)
    print("AUDIT", AUDIT)


if __name__ == "__main__":
    main()
