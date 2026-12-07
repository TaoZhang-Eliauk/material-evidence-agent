import hashlib
import csv
import json
import os
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
MARKDOWN = ROOT / "data" / "parsed" / "mineru" / "s41524-020-00432-1" / "paper_full.md"
PDF = ROOT / "data" / "pdf" / "pilot" / "s41524-020-00432-1_arxiv.pdf"
OUTPUT = ROOT / "data" / "extracted" / "s41524-020-00432-1" / "evidence_baseline.json"
REVIEW_CSV = ROOT / "data" / "extracted" / "s41524-020-00432-1" / "evidence_baseline_review.csv"


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def find_line(lines: list[str], phrase: str) -> int:
    for index, line in enumerate(lines, start=1):
        if phrase.casefold() in line.casefold():
            return index
    raise ValueError(f"Evidence phrase not found: {phrase}")


def section_for_line(lines: list[str], line_number: int) -> str:
    for index in range(line_number - 1, -1, -1):
        if lines[index].startswith("## "):
            return lines[index][3:].strip()
    return "Unknown"


def page_range_for_line(lines: list[str], line_number: int) -> str:
    current = "unknown"
    for index in range(line_number):
        line = lines[index]
        if line.startswith("<!-- SOURCE_PAGES:"):
            current = line.removeprefix("<!-- SOURCE_PAGES:").removesuffix("-->").strip()
    return current


def evidence(lines: list[str], phrase: str) -> dict:
    line_number = find_line(lines, phrase)
    return {
        "quote": lines[line_number - 1].strip(),
        "markdown_file": Path(os.path.relpath(MARKDOWN, ROOT)).as_posix(),
        "line_start": line_number,
        "line_end": line_number,
        "section": section_for_line(lines, line_number),
        "source_page_range": page_range_for_line(lines, line_number),
    }


def subject(formula: str, state: str, raw: str = "") -> dict:
    return {
        "material_formula_raw": raw or formula,
        "material_formula_normalized": formula,
        "material_state": state,
    }


def conditions(*, temperature: float | None, method: str | None, disorder: float | None = None,
               vacancies: str | None = None, other: list[str] | None = None) -> dict:
    return {
        "temperature_K": temperature,
        "method": method,
        "anion_disorder_fraction": disorder,
        "lithium_vacancies": vacancies,
        "other": other or [],
    }


lines = MARKDOWN.read_text(encoding="utf-8").splitlines()

records = [
    {
        "record_id": "F001",
        "claim_class": "literature_fact",
        "subject": subject("Li5PS4Cl2", "simulated crystalline phase"),
        "predicate": "ionic_conductivity",
        "object": {
            "text": "0.35 ± 0.05 S cm^-1 at 300 K",
            "value": 0.35,
            "lower": None,
            "upper": None,
            "uncertainty": 0.05,
            "unit_raw": "S cm^-1",
            "unit_normalized": "S/cm"
        },
        "conditions": conditions(temperature=300, method="EMD simulation"),
        "evidence": evidence(lines, "has an ionic conductivity of"),
        "verification_status": "rule_extracted_pending_review"
    },
    {
        "record_id": "F002",
        "claim_class": "literature_fact",
        "subject": subject("Li6PS5Cl", "ordered/pure simulated structure"),
        "predicate": "predicted_ionic_conductivity_range",
        "object": {
            "text": "10^-5 to 10^-4 S cm^-1 at 300 K",
            "value": None,
            "lower": 1e-5,
            "upper": 1e-4,
            "uncertainty": None,
            "unit_raw": "S cm^-1",
            "unit_normalized": "S/cm"
        },
        "conditions": conditions(temperature=300, method="NEMD at 600/800 K with Arrhenius extrapolation"),
        "evidence": evidence(lines, "is predicted to be"),
        "verification_status": "rule_extracted_pending_review"
    },
    {
        "record_id": "F003",
        "claim_class": "literature_fact",
        "subject": subject("Li6PS5Cl", "S/Cl-disordered simulated structure"),
        "predicate": "anion_site_exchange_fraction",
        "object": {
            "text": "25% of Cl on 4a sites exchanged with S2 on 4c sites",
            "value": 0.25,
            "lower": None,
            "upper": None,
            "uncertainty": None,
            "unit_raw": "fraction",
            "unit_normalized": "1"
        },
        "conditions": conditions(temperature=None, method="structural model", disorder=0.25),
        "evidence": evidence(lines, "25% of the Cl ions"),
        "verification_status": "rule_extracted_pending_review"
    },
    {
        "record_id": "I001",
        "claim_class": "author_interpretation",
        "subject": subject("Li6PS5Cl", "S/Cl-disordered versus ordered simulated structures"),
        "predicate": "disorder_conductivity_effect",
        "object": {
            "text": "The disordered structure is approximately two orders of magnitude more conductive than the pure structure",
            "value": 2.0,
            "lower": None,
            "upper": None,
            "uncertainty": None,
            "unit_raw": "orders of magnitude",
            "unit_normalized": "log10 ratio"
        },
        "conditions": conditions(temperature=300, method="EMD/NEMD plus Arrhenius extrapolation", disorder=0.25),
        "evidence": evidence(lines, "approximately two orders of magnitude higher"),
        "verification_status": "rule_extracted_pending_review"
    },
    {
        "record_id": "F004",
        "claim_class": "literature_fact",
        "subject": subject("Li5.75PS4.75Cl1.25", "S/Cl-disordered structure with Li vacancies"),
        "predicate": "ionic_conductivity",
        "object": {
            "text": "0.09 ± 0.03 S cm^-1 at 300 K",
            "value": 0.09,
            "lower": None,
            "upper": None,
            "uncertainty": 0.03,
            "unit_raw": "S cm^-1",
            "unit_normalized": "S/cm"
        },
        "conditions": conditions(
            temperature=300,
            method="simulation",
            disorder=None,
            vacancies="two Li removed from an eight-unit-cell supercell",
            other=["two S2 ions replaced by Cl"]
        ),
        "evidence": evidence(lines, "calculated to be"),
        "verification_status": "rule_extracted_pending_review"
    },
    {
        "record_id": "H001",
        "claim_class": "author_hypothesis",
        "subject": subject("Li6PS5Cl", "experimentally synthesized samples"),
        "predicate": "reported_conductivity_variation_causes",
        "object": {
            "text": "Experimental differences may arise from annealing-driven S/Cl disorder, crystallinity, excess chlorine, Li vacancies, or impurities",
            "value": None,
            "lower": None,
            "upper": None,
            "uncertainty": None,
            "unit_raw": None,
            "unit_normalized": None
        },
        "conditions": conditions(
            temperature=300,
            method="interpretation of prior experimental literature",
            other=["annealing temperature", "crystallinity", "excess chlorine", "Li vacancy", "impurities"]
        ),
        "evidence": evidence(lines, "experimental results differ by a factor of two"),
        "verification_status": "rule_extracted_pending_review"
    }
]

payload = {
    "document": {
        "title": "Diffusion of Lithium Ions in Lithium-Argyrodite Solid-State Electrolytes from Equilibrium and Nonequilibrium Molecular Dynamics Simulations",
        "doi": "10.1038/s41524-020-00432-1",
        "sciverse_unique_id": "",
        "source_file": Path(os.path.relpath(PDF, ROOT)).as_posix(),
        "source_sha256": sha256(PDF)
    },
    "extraction": {
        "extractor": "deterministic pilot baseline v1",
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "scope": "selected composition-disorder-conductivity claims from one pilot paper",
        "limitations": [
            "Not exhaustive",
            "Markdown line and MinerU chunk ranges are recorded; exact PDF page mapping is pending",
            "All records require manual verification before use as final evidence",
            "Chemical formula normalization is limited to explicitly configured pilot cases"
        ]
    },
    "records": records
}

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
with REVIEW_CSV.open("w", encoding="utf-8-sig", newline="") as handle:
    fieldnames = [
        "record_id", "claim_class", "material_formula", "material_state", "predicate",
        "result", "temperature_K", "method", "section", "source_page_range",
        "line_start", "verification_status", "evidence_quote"
    ]
    writer = csv.DictWriter(handle, fieldnames=fieldnames)
    writer.writeheader()
    for record in records:
        obj = record["object"]
        result = obj.get("text") or str(obj.get("value") or "")
        writer.writerow({
            "record_id": record["record_id"],
            "claim_class": record["claim_class"],
            "material_formula": record["subject"]["material_formula_normalized"],
            "material_state": record["subject"]["material_state"],
            "predicate": record["predicate"],
            "result": result,
            "temperature_K": record["conditions"].get("temperature_K"),
            "method": record["conditions"].get("method"),
            "section": record["evidence"]["section"],
            "source_page_range": record["evidence"]["source_page_range"],
            "line_start": record["evidence"]["line_start"],
            "verification_status": record["verification_status"],
            "evidence_quote": record["evidence"]["quote"],
        })
print("EXTRACTION_OK")
print("RECORDS", len(records))
print("OUTPUT", OUTPUT)
print("REVIEW_CSV", REVIEW_CSV)
