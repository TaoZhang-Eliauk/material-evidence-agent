import hashlib
import json
import os
from datetime import datetime, timezone
from pathlib import Path

from jsonschema import Draft202012Validator


ROOT = Path(__file__).resolve().parents[1]
SCHEMA = ROOT / "schemas" / "material_evidence_record.schema.json"
PAPERS = {
    "R9": {
        "title": "Li-Rich and Halide-Deficient Argyrodite Fast Ion Conductors",
        "doi": "10.1021/acs.chemmater.2c02343",
        "segments": ("S1A", "S1B", "S2A", "S2B_local", "S3A", "S3B"),
    },
    "R13": {
        "title": "Substitutional Disorder: Structure and Ion Dynamics of the Argyrodites Li6PS5Cl, Li6PS5Br and Li6PS5I",
        "doi": "10.1039/c9cp00664h",
        "segments": ("S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8"),
    },
    "R14": {
        "title": "Effects of Disorder on the Energy Landscape and Motional Mechanisms Involved in Lithium Ion Dynamics and Transport in Solid Electrolytes: Li5.5PS4.5Cl1.5 Argyrodite as a Case Study",
        "doi": "10.48550/arxiv.2503.13142",
        "segments": ("S1", "S2"),
    },
}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def signature(record: dict) -> str:
    evidence = record["evidence"]
    return json.dumps(
        {
            "subject": record["subject"],
            "predicate": record["predicate"],
            "object": record["object"],
            "conditions": record["conditions"],
            "line_start": evidence["line_start"],
            "line_end": evidence["line_end"],
            "quote": evidence["quote"],
        },
        ensure_ascii=False,
        sort_keys=True,
    )


def main() -> None:
    validator = Draft202012Validator(json.loads(SCHEMA.read_text(encoding="utf-8")))
    for paper_id, metadata in PAPERS.items():
        base = ROOT / "data" / "extracted" / "core_v1" / paper_id / "llm_v2"
        markdown = ROOT / "data" / "parsed" / "mineru" / "core_v1" / paper_id / "paper_full.md"
        records, segment_audits, seen = [], [], set()
        for segment in metadata["segments"]:
            segment_dir = base / "segments" / segment
            evidence_path = segment_dir / "evidence_llm.json"
            audit_path = segment_dir / "llm_call_audit.json"
            audit = json.loads(audit_path.read_text(encoding="utf-8"))
            segment_audits.append(
                {
                    "segment": segment,
                    "status": audit.get("status"),
                    "record_count": audit.get("record_count", 0),
                    "rejected_record_count": audit.get("rejected_record_count", 0),
                    "audit_path": str(audit_path),
                }
            )
            if audit.get("status") != "done" or not evidence_path.exists():
                raise RuntimeError(f"Incomplete segment {paper_id}/{segment}")
            payload = json.loads(evidence_path.read_text(encoding="utf-8"))
            for record in payload["records"]:
                key = signature(record)
                if key not in seen:
                    seen.add(key)
                    records.append(record)
        merged = {
            "document": {
                "title": metadata["title"],
                "doi": metadata["doi"],
                "sciverse_unique_id": "",
                "source_file": Path(os.path.relpath(markdown, ROOT)).as_posix(),
                "source_sha256": sha256(markdown),
            },
            "extraction": {
                "extractor": "Segmented LLM structured extraction: qwen3.7-plus",
                "created_at_utc": datetime.now(timezone.utc).isoformat(),
                "scope": "Merged non-reference sections across independently validated source segments",
                "limitations": [
                    "Only records passing JSON Schema and exact or LaTeX-rendered quote verification are included",
                    "Segment-local line labels, where used, were reversibly mapped to original Markdown lines before validation",
                    "No material-expert review has been completed",
                ],
            },
            "records": records,
        }
        validator.validate(merged)
        output = base / "evidence_llm.json"
        output.write_text(json.dumps(merged, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        audit = {
            "paper_id": paper_id,
            "created_at_utc": datetime.now(timezone.utc).isoformat(),
            "segments": segment_audits,
            "records_before_deduplication": sum(item["record_count"] for item in segment_audits),
            "records_after_deduplication": len(records),
            "rejected_record_count": sum(item["rejected_record_count"] for item in segment_audits),
            "schema_valid": True,
            "output_path": str(output),
        }
        (base / "merge_audit.json").write_text(
            json.dumps(audit, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
        )
        print("MERGED", paper_id, len(records))


if __name__ == "__main__":
    main()
