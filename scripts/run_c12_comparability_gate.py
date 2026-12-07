"""Route A minimum database-validation gate for candidate C12.

This does not infer a materials mechanism.  It only checks whether the evidence
table contains records that can validly be compared to test the proposed
pressure/loading/cut-off relationship.
"""

from __future__ import annotations

import json
from pathlib import Path

from openpyxl import load_workbook


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/route_a_v1/outputs/C12_evidence_table_2026-08-16.xlsx"
OUTPUT = ROOT / "data/route_a_v1/outputs/C12_comparability_gate_2026-08-16.json"

REQUIRED = (
    "NMC_composition",
    "LPSCl_or_SE",
    "cathode_loading_mg_cm2",
    "stack_pressure_MPa",
    "upper_cutoff_V_vs_InLi",
    "chemical_interphase_evidence",
    "mechanical_contact_evidence",
)


def has_value(value: object) -> bool:
    return value is not None and str(value).strip() not in {"", "not extracted"}


def main() -> None:
    workbook = load_workbook(INPUT, data_only=True, read_only=True)
    sheet = workbook["Evidence raw"]
    headers = [cell.value for cell in next(sheet.iter_rows(min_row=1, max_row=1))]
    rows = [dict(zip(headers, values)) for values in sheet.iter_rows(min_row=2, values_only=True)]

    assessments = []
    for row in rows:
        missing = [field for field in REQUIRED if not has_value(row.get(field))]
        assessments.append(
            {
                "record_id": row["record_id"],
                "same_system_key": f"{row['NMC_composition']} | {row['LPSCl_or_SE']}",
                "eligible": not missing,
                "missing_required_fields": missing,
            }
        )

    eligible = [item for item in assessments if item["eligible"]]
    systems: dict[str, int] = {}
    for item in eligible:
        systems[item["same_system_key"]] = systems.get(item["same_system_key"], 0) + 1
    comparable_groups = {key: count for key, count in systems.items() if count >= 3}

    result = {
        "candidate_id": "C12",
        "input_workbook": str(INPUT),
        "total_records": len(assessments),
        "eligible_records": len(eligible),
        "same_system_groups_with_at_least_3_records": comparable_groups,
        "gate_passed": bool(comparable_groups),
        "decision": (
            "Proceed to conditional relationship search."
            if comparable_groups
            else "Do not infer a switching boundary: the current database has no same-system group with three fully specified comparable records."
        ),
        "record_assessments": assessments,
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
