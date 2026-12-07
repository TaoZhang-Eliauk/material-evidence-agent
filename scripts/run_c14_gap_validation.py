"""Validate whether the C14 morphology-by-catholyte gap has a direct precedent."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/route_a_v1/C14_evidence_matrix_2026-08-16.json"
OUTPUT = ROOT / "data/route_a_v1/outputs/C14_gap_validation_2026-08-16.json"


def main() -> None:
    matrix = json.loads(INPUT.read_text(encoding="utf-8"))
    required = (
        "morphology_axis",
        "catholyte_axis",
        "common_high_soc_hold",
        "chemical_output",
        "mechanical_output",
    )
    screened = []
    for record in matrix["evidence_records"]:
        missing = [field for field in required if record[field] is not True]
        screened.append(
            {
                "record_id": record["record_id"],
                "is_direct_precedent": not missing,
                "missing_direct_precedent_elements": missing,
                "doi": record["doi"],
            }
        )
    direct_precedents = [record for record in screened if record["is_direct_precedent"]]
    result = {
        "candidate_id": matrix["candidate_id"],
        "sources_screened": len(screened),
        "direct_precedents_found": len(direct_precedents),
        "gap_retained": not direct_precedents,
        "decision": (
            "Reject C14: a direct morphology-by-catholyte calendar-aging precedent was found."
            if direct_precedents
            else "Retain C14 as a conditional, testable research gap: the evidence supports each axis separately but no screened source contains their full interaction matrix."
        ),
        "source_assessment": screened,
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
