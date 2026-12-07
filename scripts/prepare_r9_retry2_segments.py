import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "extracted" / "core_v1" / "llm_v2_input_manifest.json"
OUTPUT = ROOT / "data" / "extracted" / "core_v1" / "r9_retry2_manifest.json"
RANGES = (("S1A", 5, 46), ("S1B", 47, 66), ("S2A", 67, 98), ("S2B", 99, 132), ("S3A", 133, 157), ("S3B", 158, 161))


def main() -> None:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    paper = next(item for item in source["papers"] if item["paper_id"] == "R9")
    numbered_lines = Path(paper["numbered_source_path"]).read_text(encoding="utf-8").splitlines()
    segments = []
    for label, start, end in RANGES:
        lines = [line for line in numbered_lines if start <= int(line[1:5]) <= end]
        output_dir = ROOT / "data" / "extracted" / "core_v1" / "R9" / "llm_v2" / "segments" / label
        output_dir.mkdir(parents=True, exist_ok=True)
        output_path = output_dir / "numbered_source.txt"
        output_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
        segments.append(
            {
                "paper_id": f"R9_{label}",
                "parent_paper_id": "R9",
                "segment_label": label,
                "source_line_start": start,
                "source_line_end": end,
                "doi": paper["doi"],
                "title": paper["title"],
                "markdown_path": paper["markdown_path"],
                "markdown_sha256": paper["markdown_sha256"],
                "numbered_source_path": str(output_path),
                "selected_line_count": len(lines),
                "source_characters": len(output_path.read_text(encoding="utf-8")),
            }
        )
        print("PREPARED", label, len(lines), segments[-1]["source_characters"])
    OUTPUT.write_text(json.dumps({
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Second retry of R9 with smaller source segments to prevent output truncation",
        "papers": segments,
    }, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("MANIFEST", OUTPUT)


if __name__ == "__main__":
    main()

