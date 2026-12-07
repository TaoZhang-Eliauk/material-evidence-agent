"""Apply the predeclared Route A data gate to the C13 source database."""

from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data/route_a_v1/C13_source_database_2026-08-16.json"
OUTPUT = ROOT / "data/route_a_v1/outputs/C13_database_validation_2026-08-16.json"


def is_number(value: object) -> bool:
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def main() -> None:
    database = json.loads(INPUT.read_text(encoding="utf-8"))
    screened = []
    for record in database["records"]:
        missing = []
        if not record["exact_target_system"]:
            missing.append("exact_target_system")
        for field in database["inclusion_rule"]["required_numeric_fields"]:
            if not is_number(record.get(field)):
                missing.append(field)
        for field in database["inclusion_rule"]["required_mechanism_fields"]:
            if record.get(field) is not True:
                missing.append(field)
        screened.append(
            {
                "record_id": record["record_id"],
                "eligible": not missing,
                "missing_or_mismatched_fields": missing,
                "source_doi": record["source_doi"],
            }
        )

    eligible = [record for record in screened if record["eligible"]]
    minimum = database["inclusion_rule"]["minimum_records_for_boundary_search"]
    result = {
        "candidate_id": database["candidate_id"],
        "records_screened": len(screened),
        "eligible_same_system_records": len(eligible),
        "minimum_required_for_boundary_search": minimum,
        "boundary_search_started": len(eligible) >= minimum,
        "decision": (
            "Proceed to a conditional-boundary search."
            if len(eligible) >= minimum
            else "Negative validation: do not estimate a pressure-loading-cutoff boundary; the screened database lacks three fully comparable records."
        ),
        "record_screen": screened,
    }
    OUTPUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
