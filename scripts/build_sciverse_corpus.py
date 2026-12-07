import asyncio
import csv
import json
import re
from datetime import datetime, timezone
from pathlib import Path

from sciverse import AgentToolsClient


ROOT = Path(__file__).resolve().parents[1]
RAW_DIR = ROOT / "data" / "raw" / "sciverse" / "corpus_v1"
PROCESSED_DIR = ROOT / "data" / "processed"

QUERIES = {
    "q1_composition_chlorine": (
        "Li6-xPS5-xCl1+x lithium argyrodite solid electrolyte chlorine content "
        "chloride-rich composition room-temperature ionic conductivity"
    ),
    "q2_annealing_synthesis": (
        "Li6PS5Cl lithium argyrodite annealing temperature synthesis conditions "
        "heat treatment ball milling ionic conductivity"
    ),
    "q3_anion_disorder_mechanism": (
        "Li6PS5Cl argyrodite anion site disorder S Cl occupancy crystal structure "
        "lithium ion transport mechanism conductivity"
    ),
    "q4_conflicting_evidence": (
        "Li6-xPS5-xCl1+x argyrodite contradictory ionic conductivity chlorine "
        "substitution annealing disorder experimental results"
    ),
}


def normalized_title(value: str) -> str:
    value = re.sub(r"<[^>]+>", "", value or "")
    return re.sub(r"[^a-z0-9]+", "", value.casefold())


def relevance_flags(hit: dict) -> dict[str, bool]:
    text = " ".join(
        str(hit.get(key) or "") for key in ("title", "abstract", "chunk", "primary_topic")
    ).casefold()
    return {
        "mentions_argyrodite": "argyrodite" in text,
        "mentions_li6ps5cl": "li6ps5cl" in re.sub(r"[^a-z0-9]+", "", text),
        "mentions_chlorine": any(term in text for term in ("chlorine", "chloride", " cl ")),
        "mentions_conductivity": "conductiv" in text,
        "mentions_annealing": any(term in text for term in ("anneal", "heat treatment", "sinter")),
        "mentions_disorder": any(term in text for term in ("disorder", "site occupancy", "site exchange")),
    }


async def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    PROCESSED_DIR.mkdir(parents=True, exist_ok=True)
    all_hits: list[dict] = []

    async with AgentToolsClient(timeout=60.0) as client:
        for query_id, query in QUERIES.items():
            response = await client.semantic_search(
                query=query,
                top_k=20,
                mode="balanced",
            )
            record = {
                "query_id": query_id,
                "query": query,
                "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
                "response": response,
            }
            (RAW_DIR / f"{query_id}.json").write_text(
                json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            hits = response.get("hits", [])
            print(f"{query_id}: {len(hits)} hits")
            for rank, hit in enumerate(hits, start=1):
                enriched = dict(hit)
                enriched["query_id"] = query_id
                enriched["query"] = query
                enriched["query_rank"] = rank
                enriched.update(relevance_flags(hit))
                all_hits.append(enriched)

    deduped: dict[str, dict] = {}
    for hit in all_hits:
        key = hit.get("doc_id") or normalized_title(str(hit.get("title") or ""))
        if not key:
            continue
        if key not in deduped:
            item = dict(hit)
            item["matched_query_ids"] = [hit["query_id"]]
            item["best_score"] = hit.get("score")
            deduped[key] = item
        else:
            item = deduped[key]
            if hit["query_id"] not in item["matched_query_ids"]:
                item["matched_query_ids"].append(hit["query_id"])
            score = hit.get("score")
            if score is not None and (item.get("best_score") is None or score > item["best_score"]):
                item["best_score"] = score
            for flag in relevance_flags(hit):
                item[flag] = bool(item.get(flag) or hit.get(flag))

    rows = list(deduped.values())
    for row in rows:
        row["heuristic_relevance"] = sum(
            int(bool(row.get(flag)))
            for flag in (
                "mentions_argyrodite",
                "mentions_li6ps5cl",
                "mentions_chlorine",
                "mentions_conductivity",
                "mentions_annealing",
                "mentions_disorder",
            )
        )
    rows.sort(
        key=lambda row: (
            row["heuristic_relevance"],
            len(row["matched_query_ids"]),
            row.get("best_score") or 0,
        ),
        reverse=True,
    )

    json_path = PROCESSED_DIR / "sciverse_corpus_v1.json"
    json_path.write_text(
        json.dumps(rows, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    csv_path = PROCESSED_DIR / "sciverse_corpus_v1.csv"
    fieldnames = [
        "doc_id",
        "title",
        "publication_published_year",
        "publication_venue_name_unified",
        "best_score",
        "heuristic_relevance",
        "matched_query_ids",
        "citation_count",
        "influential_citation_count",
        "primary_topic",
        "abstract",
        "chunk",
    ]
    with csv_path.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames, extrasaction="ignore")
        writer.writeheader()
        for row in rows:
            output = dict(row)
            output["matched_query_ids"] = ";".join(row["matched_query_ids"])
            writer.writerow(output)

    print(f"TOTAL_RAW_HITS: {len(all_hits)}")
    print(f"UNIQUE_HITS: {len(rows)}")
    print(f"JSON: {json_path}")
    print(f"CSV: {csv_path}")


asyncio.run(main())
