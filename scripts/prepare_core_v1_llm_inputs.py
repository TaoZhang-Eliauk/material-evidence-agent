import hashlib
import json
import re
import argparse
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PARSED_ROOT = ROOT / "data" / "parsed" / "mineru" / "core_v1"
OUTPUT_ROOT = ROOT / "data" / "extracted" / "core_v1"

PAPERS = {
    "R3": {
        "doi": "10.26434/chemrxiv.12349703",
        "title": "Mechanistic Origin of Superionic Lithium Diffusion in Anion-Disordered Li6PS5X Argyrodites",
    },
    "R5": {
        "doi": "10.1002/aesr.202200197",
        "title": "Effect of Processing on Structure and Ionic Conductivity of Chlorine-Rich Lithium Argyrodites",
    },
    "R7": {
        "doi": "10.1021/acsami.8b07476",
        "title": "Facile Synthesis toward the Optimal Structure-Conductivity Characteristics of the Argyrodite Li6PS5Cl Solid-State Electrolyte",
    },
    "R9": {
        "doi": "10.1021/acs.chemmater.2c02343",
        "title": "Li-Rich and Halide-Deficient Argyrodite Fast Ion Conductors",
    },
    "R13": {
        "doi": "10.1039/c9cp00664h",
        "title": "Substitutional Disorder: Structure and Ion Dynamics of the Argyrodites Li6PS5Cl, Li6PS5Br and Li6PS5I",
    },
    "R14": {
        "doi": "10.48550/arxiv.2503.13142",
        "title": "Effects of Disorder on the Energy Landscape and Motional Mechanisms Involved in Lithium Ion Dynamics and Transport in Solid Electrolytes: Li5.5PS4.5Cl1.5 Argyrodite as a Case Study",
    },
    "E3": {
        "doi": "10.1038/s41467-026-75537-0",
        "title": "Moisture-induced surface degradation mechanism of argyrodite Li6PS5Cl under dry-room conditions",
    },
    "E4": {
        "doi": "10.1021/acsami.4c08865",
        "title": "Disorder-Dependent Li Diffusion in Li6PS5Cl Investigated by Machine-Learning Potential",
    },
}
DEFAULT_PAPERS = ("R3", "R5", "R7", "R9", "R13", "R14")

STOP_HEADINGS = (
    "data availability",
    "declaration of competing interest",
    "associated content",
    "supporting information",
    "acknowledgements",
    "acknowledgments",
    "references",
)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def normalize_heading(line: str) -> str:
    return re.sub(r"[^a-z ]+", " ", line.casefold()).strip()


def selected_line_numbers(lines: list[str]) -> list[int]:
    title_indices = [index for index, line in enumerate(lines) if line.startswith("# ")]
    if not title_indices:
        raise ValueError("No level-1 paper title found")
    start = title_indices[-1]
    end = len(lines)
    for index in range(start + 1, len(lines)):
        line = lines[index]
        if not line.startswith("## "):
            continue
        heading = normalize_heading(line.removeprefix("## "))
        if any(stop in heading for stop in STOP_HEADINGS):
            end = index
            break
    return list(range(start + 1, end + 1))


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--paper", action="append", choices=sorted(PAPERS))
    parser.add_argument("--parsed-root", type=Path, default=PARSED_ROOT)
    parser.add_argument("--output-root", type=Path, default=OUTPUT_ROOT)
    args = parser.parse_args()
    parsed_root = args.parsed_root
    output_root = args.output_root
    selected_papers = args.paper or DEFAULT_PAPERS
    manifest = []
    for paper_id in selected_papers:
        metadata = PAPERS[paper_id]
        markdown = parsed_root / paper_id / "paper_full.md"
        lines = markdown.read_text(encoding="utf-8").splitlines()
        numbers = selected_line_numbers(lines)
        numbered = "\n".join(f"L{number:04d}: {lines[number - 1]}" for number in numbers) + "\n"
        output_dir = output_root / paper_id / "llm_v2"
        output_dir.mkdir(parents=True, exist_ok=True)
        output = output_dir / "numbered_source.txt"
        output.write_text(numbered, encoding="utf-8")
        record = {
            "paper_id": paper_id,
            **metadata,
            "markdown_path": str(markdown),
            "markdown_sha256": sha256(markdown),
            "numbered_source_path": str(output),
            "selected_line_start": numbers[0],
            "selected_line_end": numbers[-1],
            "selected_line_count": len(numbers),
            "source_characters": len(numbered),
            "estimated_tokens_at_4_chars": (len(numbered) + 3) // 4,
        }
        manifest.append(record)
        print(
            "PREPARED",
            paper_id,
            record["selected_line_count"],
            record["source_characters"],
            record["estimated_tokens_at_4_chars"],
        )

    manifest_path = output_root / "llm_v2_input_manifest.json"
    payload = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "prompt_path": str(ROOT / "prompts" / "material_extraction_system_v2.txt"),
        "paper_count": len(manifest),
        "total_source_characters": sum(item["source_characters"] for item in manifest),
        "total_estimated_tokens_at_4_chars": sum(
            item["estimated_tokens_at_4_chars"] for item in manifest
        ),
        "papers": manifest,
    }
    manifest_path.write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print("MANIFEST", manifest_path)


if __name__ == "__main__":
    main()
