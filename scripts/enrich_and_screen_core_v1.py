import csv
import html
import json
import re
from difflib import SequenceMatcher
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CURATED = ROOT / "data" / "processed" / "sciverse_corpus_v1_curated.csv"
META_RAW = ROOT / "data" / "raw" / "sciverse" / "meta_search_li6ps5cl.json"
OUTPUT = ROOT / "data" / "processed" / "sciverse_core_v1_abstract_screened.csv"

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


def title_similarity(left: str, right: str) -> float:
    left_norm = normalized_title(left)
    right_norm = normalized_title(right)
    if not left_norm or not right_norm:
        return 0.0
    if left_norm == right_norm:
        return 1.0
    if left_norm in right_norm or right_norm in left_norm:
        return min(len(left_norm), len(right_norm)) / max(len(left_norm), len(right_norm))
    return SequenceMatcher(None, left_norm, right_norm).ratio()


def evidence_sentences(abstract: str) -> str:
    abstract = clean_text(abstract)
    if not abstract:
        return ""
    sentences = re.split(r"(?<=[.!?])\s+", abstract)
    ranked = []
    for sentence in sentences:
        text = sentence.casefold()
        score = (
            2 * any(term in re.sub(r"[^a-z0-9.]+", "", text) for term in MATERIAL_TERMS)
            + any(term in text for term in VARIABLE_TERMS)
            + any(term in text for term in OUTCOME_TERMS)
        )
        if score:
            ranked.append((score, sentence))
    ranked.sort(key=lambda item: item[0], reverse=True)
    return " ".join(sentence for _, sentence in ranked[:2])[:1800]


def abstract_status(abstract: str) -> tuple[str, str]:
    text = clean_text(abstract).casefold()
    compact = re.sub(r"[^a-z0-9.]+", "", text)
    material = any(term in compact for term in MATERIAL_TERMS)
    variable = any(term in text for term in VARIABLE_TERMS)
    outcome = any(term in text for term in OUTCOME_TERMS)
    if not text:
        return "metadata_only", "元数据已匹配，但 Sciverse 本次记录未提供摘要，需全文核验"
    if material and variable and outcome:
        return "abstract_candidate", "摘要同时出现目标材料、研究变量和输运/电导结果，进入全文核验"
    return "abstract_review_needed", "摘要信息不完整或研究对象偏离，需人工阅读全文后决定"


with CURATED.open("r", encoding="utf-8-sig", newline="") as handle:
    core_rows = [row for row in csv.DictReader(handle) if row["screening_label"] == "core"]

meta = json.loads(META_RAW.read_text(encoding="utf-8"))
results = meta.get("results", [])

output_rows = []
for core in core_rows:
    candidates = sorted(
        ((title_similarity(core["title"], item.get("title", "")), item) for item in results),
        key=lambda pair: pair[0],
        reverse=True,
    )
    similarity, match = candidates[0] if candidates else (0.0, {})
    accepted_match = similarity >= 0.84
    if not accepted_match:
        match = {}

    abstract = match.get("abstract") or ""
    status, status_reason = abstract_status(abstract) if match else (
        "metadata_match_failed",
        "在本轮 100 条结构化检索结果中未找到高置信度题名匹配",
    )
    row = dict(core)
    row.update(
        {
            "metadata_match_score": f"{similarity:.3f}",
            "metadata_match_status": "matched" if accepted_match else "unmatched",
            "matched_title": clean_text(match.get("title", "")),
            "unique_id": match.get("unique_id", ""),
            "doi": match.get("doi", ""),
            "author": match.get("author", ""),
            "publication_published_year": match.get("publication_published_year", core.get("publication_published_year", "")),
            "publication_venue_name_unified": match.get("publication_venue_name_unified", ""),
            "access_is_oa": match.get("access_is_oa", ""),
            "access_oa_status": match.get("access_oa_status", ""),
            "access_oa_url": match.get("access_oa_url", ""),
            "is_content_accessible": match.get("is_content_accessible", ""),
            "abstract": clean_text(abstract),
            "abstract_evidence": evidence_sentences(abstract),
            "abstract_screening_status": status,
            "abstract_screening_reason": status_reason,
        }
    )
    output_rows.append(row)

output_rows.sort(
    key=lambda row: (
        row["metadata_match_status"] != "matched",
        row["abstract_screening_status"] != "abstract_candidate",
        -float(row["metadata_match_score"]),
    )
)

fieldnames = list(output_rows[0].keys())
with OUTPUT.open("w", encoding="utf-8-sig", newline="") as handle:
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(output_rows)

print("CORE_INPUT", len(core_rows))
print("METADATA_MATCHED", sum(row["metadata_match_status"] == "matched" for row in output_rows))
print("ABSTRACT_CANDIDATE", sum(row["abstract_screening_status"] == "abstract_candidate" for row in output_rows))
print("METADATA_ONLY", sum(row["abstract_screening_status"] == "metadata_only" for row in output_rows))
print("REVIEW_NEEDED", sum(row["abstract_screening_status"] == "abstract_review_needed" for row in output_rows))
print("MATCH_FAILED", sum(row["abstract_screening_status"] == "metadata_match_failed" for row in output_rows))
print("OUTPUT", OUTPUT)
