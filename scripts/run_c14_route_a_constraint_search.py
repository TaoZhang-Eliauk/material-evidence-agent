"""Constraint search and experiment-priority calculation for Route A candidate C14."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/route_a_v1/C14_route_a_literature_database_2026-08-16.json"
OUTPUT = ROOT / "data/route_a_v1/outputs/C14_route_a_constraint_search_2026-08-16.json"


def main() -> None:
    database = json.loads(INPUT.read_text(encoding="utf-8"))
    target = database["target_protocol"]
    by_cell = {(record["morphology"], record["catholyte"]): record for record in database["literature_records"]}
    cells = []
    for morphology in ("PC811", "SC811"):
        for catholyte in target["catholytes"]:
            record = by_cell[(morphology, catholyte)]
            evidence_score = 0
            if record["source_doi"]:
                evidence_score += 1
            if record["same_hold_protocol"]:
                evidence_score += 2
            if record["all_required_outputs"]:
                evidence_score += 1
            missing = []
            if not record["source_doi"]:
                missing.append("any direct record")
            if not record["same_hold_protocol"]:
                missing.append("matched high-SOC hold protocol")
            if not record["all_required_outputs"]:
                missing.append("complete chemical and mechanical outputs")
            cells.append(
                {
                    "cell": f"{morphology} x {catholyte}",
                    "evidence_score_out_of_4": evidence_score,
                    "missing": missing,
                    "priority": 4 - evidence_score,
                }
            )

    ranked = sorted(cells, key=lambda item: item["priority"], reverse=True)
    complete_common_protocol = all(
        by_cell[(morphology, catholyte)]["same_hold_protocol"]
        and by_cell[(morphology, catholyte)]["all_required_outputs"]
        for morphology in ("PC811", "SC811")
        for catholyte in target["catholytes"]
    )
    result = {
        "candidate_id": "C14",
        "literature_cells_found": sum(bool(item["source_doi"]) for item in database["literature_records"]),
        "matched_complete_cells": sum(
            record["same_hold_protocol"] and record["all_required_outputs"]
            for record in database["literature_records"]
        ),
        "all_four_cells_comparable": complete_common_protocol,
        "ranked_information_gaps": ranked,
        "route_a_decision": (
            "Use a pre-registered new 2x2 experiment; do not pool results across the existing papers."
            if not complete_common_protocol
            else "Proceed to fit the morphology-by-catholyte interaction from the comparable evidence."
        ),
        "minimum_new_validation_batch": {
            "groups": ["PC811 x LPSCl", "PC811 x LIC-LPSCl", "SC811 x LPSCl", "SC811 x LIC-LPSCl"],
            "replicates_per_group": 3,
            "total_cells": 12,
            "primary_interaction": "(SC811-PC811 at LPSCl) - (SC811-PC811 at LIC-LPSCl)",
        },
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
