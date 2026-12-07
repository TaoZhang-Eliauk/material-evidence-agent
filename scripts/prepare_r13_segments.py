import json
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "extracted" / "core_v1" / "llm_v2_input_manifest.json"
OUTPUT = ROOT / "data" / "extracted" / "core_v1" / "r13_segment_manifest.json"
RANGES = (("S1", 13, 68), ("S2", 69, 117), ("S3", 118, 160), ("S4", 161, 205), ("S5", 206, 240), ("S6", 241, 285), ("S7", 286, 325), ("S8", 326, 362))


def main() -> None:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    paper = next(item for item in source["papers"] if item["paper_id"] == "R13")
    original_lines = Path(paper["numbered_source_path"]).read_text(encoding="utf-8").splitlines()
    segments = []
    for label, start, end in RANGES:
        selected = [line for line in original_lines if start <= int(line[1:5]) <= end]
        output_dir = ROOT / "data" / "extracted" / "core_v1" / "R13" / "llm_v2" / "segments" / label
        output_dir.mkdir(parents=True, exist_ok=True)
        local_lines, line_map = [], {}
        for local_number, line in enumerate(selected, start=1):
            line_map[local_number] = int(line[1:5])
            local_lines.append(f"L{local_number:04d}: {line[7:]}")
        source_path, map_path = output_dir / "numbered_source.txt", output_dir / "line_number_map.json"
        source_path.write_text("\n".join(local_lines) + "\n", encoding="utf-8")
        map_path.write_text(json.dumps(line_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        segments.append({
            "paper_id": f"R13_{label}", "parent_paper_id": "R13", "segment_label": label,
            "source_line_start": start, "source_line_end": end, "doi": paper["doi"], "title": paper["title"],
            "markdown_path": paper["markdown_path"], "markdown_sha256": paper["markdown_sha256"],
            "numbered_source_path": str(source_path), "line_number_map_path": str(map_path),
            "selected_line_count": len(selected), "source_characters": len(source_path.read_text(encoding="utf-8")),
        })
        print("PREPARED", label, len(selected), segments[-1]["source_characters"])
    OUTPUT.write_text(json.dumps({"created_at_utc": datetime.now(timezone.utc).isoformat(), "purpose": "Segmented R13 extraction with local line labels mapped back to original Markdown", "papers": segments}, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("MANIFEST", OUTPUT)


if __name__ == "__main__":
    main()

