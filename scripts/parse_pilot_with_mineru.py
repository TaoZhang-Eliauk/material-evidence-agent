import hashlib
import json
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path

from mineru import MinerU


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "pdf" / "pilot" / "s41524-020-00432-1_arxiv.pdf"
OUTPUT_DIR = ROOT / "data" / "parsed" / "mineru" / "s41524-020-00432-1"
MARKDOWN = OUTPUT_DIR / "paper_full.md"
AUDIT = OUTPUT_DIR / "parse_audit_full.json"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    started = datetime.now(timezone.utc)
    client = MinerU()
    result = client.flash_extract(
        str(SOURCE),
        language="en",
        is_ocr=False,
        enable_formula=True,
        enable_table=False,
        timeout=300,
    )
    completed = datetime.now(timezone.utc)
    audit = {
        "source_path": str(SOURCE),
        "source_sha256": sha256(SOURCE),
        "source_size_bytes": SOURCE.stat().st_size,
        "parser": "MinerU Open SDK",
        "parser_version": version("mineru-open-sdk"),
        "mode": "flash",
        "external_api_dependency": True,
        "token_required": False,
        "parameters": {
            "language": "en",
            "page_range": None,
            "is_ocr": False,
            "enable_formula": True,
            "enable_table": False,
        },
        "started_at_utc": started.isoformat(),
        "completed_at_utc": completed.isoformat(),
        "duration_seconds": round((completed - started).total_seconds(), 3),
        "result_state": result.state,
        "task_id": result.task_id,
        "error_code": result.err_code,
        "error_message": result.error,
        "markdown_path": str(MARKDOWN),
        "markdown_characters": len(result.markdown or ""),
    }
    AUDIT.write_text(json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    if result.state != "done" or not result.markdown:
        raise RuntimeError(
            "MinerU parsing did not finish successfully: "
            f"state={result.state!r}, err_code={result.err_code!r}, error={result.error!r}"
        )
    result.save_markdown(str(MARKDOWN), with_images=True)
    print("MINERU_PARSE_OK")
    print("STATE", result.state)
    print("MARKDOWN_CHARS", len(result.markdown))
    print("MARKDOWN", MARKDOWN)
    print("AUDIT", AUDIT)


if __name__ == "__main__":
    main()
