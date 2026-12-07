import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE_MANIFEST = ROOT / "data" / "extracted" / "core_v1" / "llm_v2_input_manifest.json"
OUTPUT_MANIFEST = ROOT / "data" / "extracted" / "core_v1" / "llm_v2_retry_manifest.json"
SEGMENTS = {"R9": [(5, 99), (100, 161)], "R14": [(3, 100), (101, 200)]}


def main() -> None:
    source = json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
    paper_by_id = {paper["paper_id"]: paper for paper in source["papers"]}
    segments = []
    for paper_id, ranges in SEGMENTS.items():
        paper = paper_by_id[paper_id]
        numbered_lines = Path(paper["numbered_source_path"]).read_text(encoding="utf-8").splitlines()
        for index, (start, end) in enumerate(ranges, start=1):
            selected = [
                line for line in numbered_lines
                if start <= int(line[1:5]) <= end
            ]
            if not selected:
                raise ValueError(f"No source lines for {paper_id} segment {index}")
            output_dir = (
                ROOT / "data" / "extracted" / "core_v1" / paper_id / "llm_v2" / "segments" / f"S{index}"
            )
            output_dir.mkdir(parents=True, exist_ok=True)
            output = output_dir / "numbered_source.txt"
            output.write_text("\n".join(selected) + "\n", encoding="utf-8")
            segments.append(
                {
                    "paper_id": f"{paper_id}_S{index}",
                    "parent_paper_id": paper_id,
                    "segment_index": index,
                    "source_line_start": start,
                    "source_line_end": end,
                    "doi": paper["doi"],
                    "title": paper["title"],
                    "markdown_path": paper["markdown_path"],
                    "markdown_sha256": paper["markdown_sha256"],
                    "numbered_source_path": str(output),
                    "selected_line_count": len(selected),
                    "source_characters": len(output.read_text(encoding="utf-8")),
                }
            )
            print("PREPARED", paper_id, index, len(selected), segments[-1]["source_characters"])
    payload = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "purpose": "Retry long or interrupted papers using smaller source segments",
        "papers": segments,
    }
    OUTPUT_MANIFEST.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("MANIFEST", OUTPUT_MANIFEST)


if __name__ == "__main__":
    main()

