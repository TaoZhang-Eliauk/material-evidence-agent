import asyncio
import csv
import html
import json
import re
from datetime import datetime, timezone
from difflib import SequenceMatcher
from pathlib import Path

from sciverse import AgentToolsClient


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "processed" / "sciverse_core_v1_abstract_screened.csv"
OUTPUT = ROOT / "data" / "processed" / "sciverse_core_v1_abstract_screened.csv"
RAW_DIR = ROOT / "data" / "raw" / "sciverse" / "metadata_targeted_v1"

MATERIAL_TERMS = ("argyrodite", "li6ps5cl", "li5.5ps4.5cl1.5", "li6ps5x")
VARIABLE_TERMS = (
    "chlorine", "chloride", "halide", "anneal", "sinter", "milling",
    "processing", "synthesis", "disorder", "occupancy", "crystallinity",
    "structure", "composition",
)
OUTCOME_TERMS = ("conductiv", "diffusion", "transport", "activation energy", "mobility")


def clean_text(value: str) -> str:
    value = html.unescape(value or "")
    value = re.sub(r"<[^>]*>", "", value)
    value = re.sub(r"\[!?/?(?:sub|sup|i)\]", "", value)
    value = re.sub(r"[‐‑‒–—−]", "-", value)
    return re.sub(r"\s+", " ", value).strip()


def normalized_title(value: str) -> str:
    return re.sub(r"[^a-z0-9]+", "", clean_text(value).casefold())


def similarity(left: str, right: str) -> float:
    a, b = normalized_title(left), normalized_title(right)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    if a in b or b in a:
        return min(len(a), len(b)) / max(len(a), len(b))
    return SequenceMatcher(None, a, b).ratio()


def evidence_sentences(abstract: str) -> str:
    abstract = clean_text(abstract)
    sentences = re.split(r"(?<=[.!?])\s+", abstract)
    ranked = []
    for sentence in sentences:
        text = sentence.casefold()
        compact = re.sub(r"[^a-z0-9.]+", "", text)
        score = (
            2 * any(term in compact for term in MATERIAL_TERMS)
            + any(term in text for term in VARIABLE_TERMS)
            + any(term in text for term in OUTCOME_TERMS)
        )
        if score:
            ranked.append((score, sentence))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return " ".join(sentence for _, sentence in ranked[:2])[:1800]


def screening(abstract: str) -> tuple[str, str]:
    text = clean_text(abstract).casefold()
    compact = re.sub(r"[^a-z0-9.]+", "", text)
    if not text:
        return "metadata_only", "元数据已匹配，但 Sciverse 本次记录未提供摘要，需全文核验"
    material = any(term in compact for term in MATERIAL_TERMS)
    variable = any(term in text for term in VARIABLE_TERMS)
    outcome = any(term in text for term in OUTCOME_TERMS)
    if material and variable and outcome:
        return "abstract_candidate", "摘要同时出现目标材料、研究变量和输运/电导结果，进入全文核验"
    return "abstract_review_needed", "摘要信息不完整或研究对象偏离，需人工阅读全文后决定"


async def main() -> None:
    RAW_DIR.mkdir(parents=True, exist_ok=True)
    with SOURCE.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))

    pending = [row for row in rows if row["metadata_match_status"] == "unmatched"]
    recovered = 0
    async with AgentToolsClient(timeout=60.0) as client:
        for index, row in enumerate(pending, start=1):
            query = clean_text(row["title"])
            response = await client.search_papers(
                query=query,
                page=1,
                page_size=5,
                freshness_boost="NONE",
            )
            record = {
                "query": query,
                "retrieved_at_utc": datetime.now(timezone.utc).isoformat(),
                "response": response,
            }
            (RAW_DIR / f"target_{index:02d}.json").write_text(
                json.dumps(record, ensure_ascii=False, indent=2) + "\n",
                encoding="utf-8",
            )
            candidates = sorted(
                ((similarity(query, item.get("title", "")), item) for item in response.get("results", [])),
                key=lambda pair: pair[0],
                reverse=True,
            )
            score, match = candidates[0] if candidates else (0.0, {})
            if score < 0.84:
                print(f"UNMATCHED {index}: {score:.3f} {query[:70]}")
                continue

            recovered += 1
            abstract = match.get("abstract") or ""
            status, reason = screening(abstract)
            row.update(
                {
                    "metadata_match_score": f"{score:.3f}",
                    "metadata_match_status": "matched",
                    "matched_title": clean_text(match.get("title", "")),
                    "unique_id": match.get("unique_id", ""),
                    "doi": match.get("doi", ""),
                    "author": match.get("author", ""),
                    "publication_published_year": match.get("publication_published_year", row.get("publication_published_year", "")),
                    "publication_venue_name_unified": match.get("publication_venue_name_unified", ""),
                    "access_is_oa": match.get("access_is_oa", ""),
                    "access_oa_status": match.get("access_oa_status", ""),
                    "access_oa_url": match.get("access_oa_url", ""),
                    "is_content_accessible": match.get("is_content_accessible", ""),
                    "abstract": clean_text(abstract),
                    "abstract_evidence": evidence_sentences(abstract),
                    "abstract_screening_status": status,
                    "abstract_screening_reason": reason,
                }
            )
            print(f"RECOVERED {index}: {score:.3f} {query[:70]}")

    rows.sort(
        key=lambda row: (
            row["metadata_match_status"] != "matched",
            row["abstract_screening_status"] != "abstract_candidate",
            -float(row["metadata_match_score"]),
        )
    )
    with OUTPUT.open("w", encoding="utf-8-sig", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)

    print("TARGETED", len(pending))
    print("RECOVERED", recovered)
    print("TOTAL_MATCHED", sum(row["metadata_match_status"] == "matched" for row in rows))
    print("ABSTRACT_CANDIDATE", sum(row["abstract_screening_status"] == "abstract_candidate" for row in rows))
    print("METADATA_ONLY", sum(row["abstract_screening_status"] == "metadata_only" for row in rows))
    print("REVIEW_NEEDED", sum(row["abstract_screening_status"] == "abstract_review_needed" for row in rows))
    print("MATCH_FAILED", sum(row["metadata_match_status"] == "unmatched" for row in rows))
    print("OUTPUT", OUTPUT)


asyncio.run(main())
