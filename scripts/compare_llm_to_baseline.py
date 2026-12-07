import argparse
import csv
import json
import math
import re
from difflib import SequenceMatcher
from pathlib import Path

from llm_extract_pilot import quote_matches_source


ROOT = Path(__file__).resolve().parents[1]
BASELINE = ROOT / "data" / "extracted" / "s41524-020-00432-1" / "evidence_baseline.json"
DEFAULT_CANDIDATE = ROOT / "data" / "extracted" / "s41524-020-00432-1" / "llm_v1" / "evidence_llm.json"
MARKDOWN = ROOT / "data" / "parsed" / "mineru" / "s41524-020-00432-1" / "paper_full.md"
OUTPUT_DIR = ROOT / "data" / "evaluation" / "s41524-020-00432-1"


def normalize(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", (value or "").casefold())


def predicate_family(value: str) -> str:
    normalized = normalize(value)
    if "predictedionicconductivityrange" in normalized:
        return "predicted_ionic_conductivity_range"
    if "ionicconductivity" in normalized and "enhancement" not in normalized:
        return "ionic_conductivity"
    if "anionsiteexchangefraction" in normalized or "siteexchangedisorder" in normalized:
        return "anion_site_exchange_fraction"
    if (
        "disorderconductivityeffect" in normalized
        or "conductivityenhancementrelativetopure" in normalized
        or "higherconductivitythanpurestructure" in normalized
    ):
        return "disorder_conductivity_effect"
    if (
        "reportedconductivityvariationcauses" in normalized
        or "explanationforconflictingreportedconductivities" in normalized
        or "explanationforhigherexperimentalconductivity" in normalized
        or "mayhavehigherconductivitydueto" in normalized
        or "diffusivityvariationsexplainedby" in normalized
    ):
        return "reported_conductivity_variation_causes"
    return normalized.removeprefix("has")


def record_key(record: dict) -> tuple[str, str]:
    return (
        normalize(record["subject"]["material_formula_normalized"]),
        predicate_family(record["predicate"]),
    )


def object_similarity(left: dict, right: dict) -> float:
    return SequenceMatcher(None, normalize(left.get("text", "")), normalize(right.get("text", ""))).ratio()


def numbers_match(expected: dict, actual: dict, relative_tolerance: float = 0.02) -> bool:
    for field in ("value", "lower", "upper", "uncertainty"):
        left = expected.get(field)
        right = actual.get(field)
        if left is None:
            continue
        if right is None:
            return False
        if not math.isclose(float(left), float(right), rel_tol=relative_tolerance, abs_tol=1e-12):
            return False
    return True


def quote_is_valid(record: dict, lines: list[str]) -> bool:
    evidence = record.get("evidence", {})
    start, end = evidence.get("line_start"), evidence.get("line_end")
    if not isinstance(start, int) or not isinstance(end, int) or start < 1 or end < start or end > len(lines):
        return False
    quote = evidence.get("quote", "")
    source = "\n".join(lines[start - 1:end])
    return bool(quote.strip()) and quote_matches_source(quote, source)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--candidate", type=Path, default=DEFAULT_CANDIDATE)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    candidate_path = BASELINE if args.self_test else args.candidate
    if not candidate_path.exists():
        raise FileNotFoundError(f"Candidate extraction does not exist: {candidate_path}")

    baseline = json.loads(BASELINE.read_text(encoding="utf-8"))["records"]
    candidate = json.loads(candidate_path.read_text(encoding="utf-8"))["records"]
    lines = MARKDOWN.read_text(encoding="utf-8").splitlines()
    remaining = set(range(len(candidate)))
    comparisons = []

    for expected in baseline:
        compatible = [index for index in remaining if record_key(candidate[index]) == record_key(expected)]
        if not compatible:
            comparisons.append({
                "baseline_record_id": expected["record_id"],
                "candidate_record_id": "",
                "status": "missed",
                "claim_class_match": False,
                "numeric_match": False,
                "quote_verified": False,
            })
            continue
        best = max(compatible, key=lambda index: object_similarity(expected["object"], candidate[index]["object"]))
        remaining.remove(best)
        actual = candidate[best]
        claim_class_match = expected["claim_class"] == actual["claim_class"]
        numeric_match = numbers_match(expected["object"], actual["object"])
        quote_verified = quote_is_valid(actual, lines)
        status = "matched" if claim_class_match and numeric_match and quote_verified else "mismatch"
        comparisons.append({
            "baseline_record_id": expected["record_id"],
            "candidate_record_id": actual["record_id"],
            "status": status,
            "claim_class_match": claim_class_match,
            "numeric_match": numeric_match,
            "quote_verified": quote_verified,
        })

    extras = [candidate[index] for index in sorted(remaining)]
    summary = {
        "baseline_count": len(baseline),
        "candidate_count": len(candidate),
        "matched_count": sum(row["status"] == "matched" for row in comparisons),
        "mismatch_count": sum(row["status"] == "mismatch" for row in comparisons),
        "missed_count": sum(row["status"] == "missed" for row in comparisons),
        "additional_candidate_count": len(extras),
        "numeric_error_count": sum(bool(row["candidate_record_id"]) and not row["numeric_match"] for row in comparisons),
        "claim_class_error_count": sum(bool(row["candidate_record_id"]) and not row["claim_class_match"] for row in comparisons),
        "citation_error_count": sum(bool(row["candidate_record_id"]) and not row["quote_verified"] for row in comparisons),
    }
    payload = {
        "baseline_file": str(BASELINE),
        "candidate_file": str(candidate_path),
        "summary": summary,
        "comparisons": comparisons,
        "additional_candidates": [
            {
                "record_id": record["record_id"],
                "claim_class": record["claim_class"],
                "material_formula": record["subject"]["material_formula_normalized"],
                "predicate": record["predicate"],
                "review_status": "additional_candidate_pending_review",
            }
            for record in extras
        ],
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    suffix = "self_test" if args.self_test else candidate_path.parent.name
    json_path = OUTPUT_DIR / f"comparison_{suffix}.json"
    csv_path = OUTPUT_DIR / f"comparison_{suffix}.csv"
    json_path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(comparisons[0].keys()))
        writer.writeheader()
        writer.writerows(comparisons)
    print("COMPARISON_OK")
    for key, value in summary.items():
        print(key.upper(), value)
    print("JSON", json_path)
    print("CSV", csv_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
