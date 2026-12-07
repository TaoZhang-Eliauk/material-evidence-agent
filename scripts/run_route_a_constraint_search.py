"""Run the deterministic gate before any Route A candidate is called a discovery.

This is deliberately conservative: LLM-generated candidates can be supplied later,
but direct precedent and condition-completeness are checked in code rather than
delegated to a model.
"""

from __future__ import annotations

import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DEFAULT_CATALOG = ROOT / "data" / "route_a_v1" / "candidate_catalog.json"
DEFAULT_OUTPUT_DIR = ROOT / "data" / "route_a_v1" / "runs"


def evaluate(candidate: dict) -> dict:
    evidence_count = len(candidate.get("evidence_ids", []))
    direct_precedent = bool(candidate.get("direct_precedent"))
    searchable = bool(candidate.get("searchable"))
    status = "eligible_for_external_search"
    reasons: list[str] = []

    if evidence_count < 2:
        status = "rejected"
        reasons.append("fewer than two traceable evidence records")
    if direct_precedent:
        status = "rejected"
        reasons.append("direct precedent already identified")
    if not searchable:
        status = "rejected"
        reasons.append("not eligible to enter optimization as a novel relation")

    return {
        "candidate_id": candidate["candidate_id"],
        "relation": candidate["relation"],
        "evidence_count": evidence_count,
        "direct_precedent": direct_precedent,
        "searchable": searchable,
        "status": status,
        "reasons": reasons,
        "required_variables": candidate.get("variables", []),
        "evidence_ids": candidate.get("evidence_ids", []),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--catalog", type=Path, default=DEFAULT_CATALOG)
    parser.add_argument("--output-dir", type=Path, default=DEFAULT_OUTPUT_DIR)
    args = parser.parse_args()

    catalog = json.loads(args.catalog.read_text(encoding="utf-8"))
    evaluations = [evaluate(candidate) for candidate in catalog["candidates"]]
    eligible = [item for item in evaluations if item["status"] == "eligible_for_external_search"]

    payload = {
        "created_at_utc": datetime.now(timezone.utc).isoformat(),
        "catalog": str(args.catalog.relative_to(ROOT)),
        "candidate_seed_mode": catalog["candidate_seed_policy"]["bootstrap_origin"],
        "llm_seed_call_executed": False,
        "llm_seed_call_reason": "This deterministic gate does not call an LLM; candidates come from the curated catalog.",
        "evaluations": evaluations,
        "eligible_candidate_ids": [item["candidate_id"] for item in eligible],
        "result_boundary": (
            "An empty eligible set is a valid negative search result; it must not be replaced "
            "by an unsupported candidate."
            if not eligible
            else "Passing this gate only means no direct precedent was found and the candidate may "
            "enter external search or validation; it is not a confirmed discovery."
        ),
    }

    args.output_dir.mkdir(parents=True, exist_ok=True)
    (args.output_dir / "route_a_constraint_search.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    lines = [
        "# Route A 候选关系硬门控运行",
        "",
        f"- 候选数：{len(evaluations)}",
        f"- 可进入外部搜索/优化的候选数：{len(eligible)}",
        "- 本次未调用项目 LLM 端点；候选来自已核验语料的确定性模板。",
        "",
        "| 候选 | 状态 | 淘汰/保留理由 |",
        "|---|---|---|",
    ]
    for item in evaluations:
        reason = "; ".join(item["reasons"]) or "passes current gate"
        lines.append(f"| {item['candidate_id']} | {item['status']} | {reason} |")
    lines.extend([
        "",
        "## 解释边界",
        "",
        (
            "空候选集是有效的负结果，表明当前主题范围内的候选已被直接先例覆盖；不能据此虚构路线 A 发现。"
            if not eligible
            else "通过门控只表示目前未发现直接先例、可以进入外部检索或验证，不等于已证实的科学发现。"
        ),
    ])
    (args.output_dir / "route_a_constraint_search_summary.md").write_text(
        "\n".join(lines) + "\n", encoding="utf-8"
    )
    print("CANDIDATES", len(evaluations))
    print("ELIGIBLE", len(eligible))
    print("OUTPUT", args.output_dir)


if __name__ == "__main__":
    main()
