import csv
import json
import re
from collections import Counter, defaultdict
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "data" / "fused" / "core_v1"
SOURCES = (
    ("R1", ROOT / "data" / "extracted" / "s41524-020-00432-1" / "llm_v2" / "evidence_llm.json"),
    ("R3", ROOT / "data" / "extracted" / "core_v1" / "R3" / "llm_v2" / "evidence_llm.json"),
    ("R5", ROOT / "data" / "extracted" / "core_v1" / "R5" / "llm_v2" / "evidence_llm.json"),
    ("R7", ROOT / "data" / "extracted" / "core_v1" / "R7" / "llm_v2" / "evidence_llm.json"),
    ("R9", ROOT / "data" / "extracted" / "core_v1" / "R9" / "llm_v2" / "evidence_llm.json"),
    ("R13", ROOT / "data" / "extracted" / "core_v1" / "R13" / "llm_v2" / "evidence_llm.json"),
    ("R14", ROOT / "data" / "extracted" / "core_v1" / "R14" / "llm_v2" / "evidence_llm.json"),
)


def predicate_key(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", (value or "").casefold()).strip("_")


def compact_conditions(conditions: dict) -> dict:
    return {
        "temperature_K": conditions.get("temperature_K"),
        "method": (conditions.get("method") or "").casefold(),
        "anion_disorder_fraction": conditions.get("anion_disorder_fraction"),
        "lithium_vacancies": (conditions.get("lithium_vacancies") or "").casefold(),
    }


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    documents, entries = [], []
    for paper_id, path in SOURCES:
        payload = json.loads(path.read_text(encoding="utf-8"))
        document = dict(payload["document"])
        document["paper_id"] = paper_id
        document["record_count"] = len(payload["records"])
        documents.append(document)
        for record in payload["records"]:
            entries.append({"paper_id": paper_id, "doi": document["doi"], "record": record})

    class_counts = Counter(item["record"]["claim_class"] for item in entries)
    predicate_counts = Counter(predicate_key(item["record"]["predicate"]) for item in entries)
    numeric_groups = defaultdict(list)
    for item in entries:
        record = item["record"]
        obj = record["object"]
        if obj.get("value") is None:
            continue
        key = (
            record["subject"].get("material_formula_normalized", ""),
            predicate_key(record["predicate"]),
            obj.get("unit_normalized") or obj.get("unit_raw") or "",
            json.dumps(compact_conditions(record["conditions"]), ensure_ascii=False, sort_keys=True),
        )
        numeric_groups[key].append(item)

    review_candidates = []
    for key, group in numeric_groups.items():
        values = {item["record"]["object"]["value"] for item in group}
        papers = {item["paper_id"] for item in group}
        if len(values) > 1 and len(papers) > 1:
            review_candidates.append(
                {
                    "material_formula_normalized": key[0],
                    "predicate_key": key[1],
                    "unit": key[2],
                    "common_conditions": json.loads(key[3]),
                    "values": sorted(values),
                    "papers": sorted(papers),
                    "interpretation": "multiple reported values under matched structured fields; requires source-context review, not treated as a contradiction",
                    "records": [
                        {
                            "paper_id": item["paper_id"],
                            "record_id": item["record"]["record_id"],
                            "value": item["record"]["object"]["value"],
                            "quote": item["record"]["evidence"]["quote"],
                            "line_start": item["record"]["evidence"]["line_start"],
                            "line_end": item["record"]["evidence"]["line_end"],
                        }
                        for item in group
                    ],
                }
            )

    corpus = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "Six-paper Li-argyrodite core set; only individually schema-valid and quote-verified LLM records",
        "limitations": [
            "This is a machine-extracted evidence corpus, not a materials-expert gold standard",
            "A shared predicate or material formula does not by itself establish comparability",
            "Review candidates are not asserted contradictions or novel scientific gaps",
        ],
        "documents": documents,
        "entries": entries,
    }
    (OUTPUT_DIR / "evidence_corpus.json").write_text(
        json.dumps(corpus, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    (OUTPUT_DIR / "review_candidates.json").write_text(
        json.dumps(review_candidates, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    with (OUTPUT_DIR / "evidence_records.csv").open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=[
            "paper_id", "doi", "record_id", "claim_class", "material_formula_normalized",
            "material_state", "predicate", "object_text", "value", "unit_normalized",
            "temperature_K", "method", "anion_disorder_fraction", "lithium_vacancies",
            "source_page_range", "line_start", "line_end", "quote",
        ])
        writer.writeheader()
        for item in entries:
            record, conditions, obj, evidence = item["record"], item["record"]["conditions"], item["record"]["object"], item["record"]["evidence"]
            writer.writerow({
                "paper_id": item["paper_id"], "doi": item["doi"], "record_id": record["record_id"],
                "claim_class": record["claim_class"], "material_formula_normalized": record["subject"].get("material_formula_normalized", ""),
                "material_state": record["subject"].get("material_state", ""), "predicate": record["predicate"],
                "object_text": obj.get("text", ""), "value": obj.get("value"), "unit_normalized": obj.get("unit_normalized"),
                "temperature_K": conditions.get("temperature_K"), "method": conditions.get("method"),
                "anion_disorder_fraction": conditions.get("anion_disorder_fraction"), "lithium_vacancies": conditions.get("lithium_vacancies"),
                "source_page_range": evidence.get("source_page_range"), "line_start": evidence.get("line_start"),
                "line_end": evidence.get("line_end"), "quote": evidence.get("quote"),
            })
    summary = [
        "# 核心文献跨文献证据融合（初步）",
        "",
        "## 语料范围",
        "",
        f"- 论文数：{len(documents)}",
        f"- 通过记录数：{len(entries)}",
        f"- 待上下文复核的同属性多值组：{len(review_candidates)}",
        "- 任何多值组均未自动标记为矛盾或研究空白。",
        "",
        "## 文献记录数",
        "",
        "| 文献 | DOI | 通过记录数 |",
        "|---|---|---:|",
    ]
    summary.extend(f"| {doc['paper_id']} | {doc['doi']} | {doc['record_count']} |" for doc in documents)
    summary.extend(["", "## 声明类别", "", "| 类别 | 数量 |", "|---|---:|"])
    summary.extend(f"| {key} | {value} |" for key, value in sorted(class_counts.items()))
    summary.extend(["", "## 高频谓词", "", "| 谓词规范键 | 数量 |", "|---|---:|"])
    summary.extend(f"| {key} | {value} |" for key, value in predicate_counts.most_common(20))
    (OUTPUT_DIR / "fusion_summary.md").write_text("\n".join(summary) + "\n", encoding="utf-8")
    print("DOCUMENTS", len(documents))
    print("RECORDS", len(entries))
    print("REVIEW_CANDIDATES", len(review_candidates))


if __name__ == "__main__":
    main()
