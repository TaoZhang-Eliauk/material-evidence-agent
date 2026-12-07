import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_MANIFEST = ROOT / "data" / "extracted" / "core_v1" / "llm_v2_input_manifest.json"
OUTPUT_MANIFEST = ROOT / "data" / "extracted" / "core_v1" / "r9_s2b_local_retry_manifest.json"
START, END = 99, 132


def main() -> None:
    source = json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
    paper = next(item for item in source["papers"] if item["paper_id"] == "R9")
    original = Path(paper["numbered_source_path"]).read_text(encoding="utf-8").splitlines()
    selected = [line for line in original if START <= int(line[1:5]) <= END]
    output_dir = ROOT / "data" / "extracted" / "core_v1" / "R9" / "llm_v2" / "segments" / "S2B_local"
    output_dir.mkdir(parents=True, exist_ok=True)
    line_map = {}
    local_lines = []
    for local_number, line in enumerate(selected, start=1):
        original_number = int(line[1:5])
        line_map[local_number] = original_number
        local_lines.append(f"L{local_number:04d}: {line[7:]}")
    source_path = output_dir / "numbered_source.txt"
    map_path = output_dir / "line_number_map.json"
    source_path.write_text("\n".join(local_lines) + "\n", encoding="utf-8")
    map_path.write_text(json.dumps(line_map, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    payload = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Retry R9 lines 99-132 with local line labels and an explicit reversible map",
        "papers": [{
            "paper_id": "R9_S2B_local",
            "parent_paper_id": "R9",
            "source_line_start": START,
            "source_line_end": END,
            "doi": paper["doi"],
            "title": paper["title"],
            "markdown_path": paper["markdown_path"],
            "markdown_sha256": paper["markdown_sha256"],
            "numbered_source_path": str(source_path),
            "line_number_map_path": str(map_path),
            "selected_line_count": len(selected),
            "source_characters": len(source_path.read_text(encoding="utf-8")),
        }],
    }
    OUTPUT_MANIFEST.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("PREPARED", len(selected), payload["papers"][0]["source_characters"])
    print("MANIFEST", OUTPUT_MANIFEST)


if __name__ == "__main__":
    main()

