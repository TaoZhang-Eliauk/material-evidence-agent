import json
from datetime import datetime, timezone
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FUSED = ROOT / "data" / "fused" / "core_v1"
OUTPUT = FUSED / "gap_readiness_audit.md"


def main() -> None:
    corpus = json.loads((FUSED / "evidence_corpus.json").read_text(encoding="utf-8"))
    records_by_paper = {}
    for entry in corpus["entries"]:
        records_by_paper.setdefault(entry["paper_id"], 0)
        records_by_paper[entry["paper_id"]] += 1
    lines = [
        "# Gap 生成就绪度审计（核心七篇）",
        "",
        f"生成时间：{datetime.now(timezone.utc).isoformat()}",
        "",
        "## 当前可确认的证据覆盖",
        "",
        "| 证据环节 | 已覆盖文献 | 可支持的限定性结论 |",
        "|---|---|---|",
        "| 组成与工艺 | R5、R7、R9 | 含氯/卤素组成与合成、退火或球磨条件被记录，可作为条件变量。 |",
        "| 结构与无序 | R1、R3、R9、R13、R14 | 阴离子无序、位点占据及相关结构描述具有可追溯证据。 |",
        "| 输运与性能 | R1、R3、R5、R7、R9、R13、R14 | 离子电导、扩散、活化能及相关测量或模拟条件被结构化保存。 |",
        "| 机理解释 | R1、R3、R13、R14 | 已保存作者解释或假设，且与直接观测记录保持声明类别区分。 |",
        "",
        "这表明“工艺/组成 → 结构/无序 → 输运”的跨文献证据链已具备初步融合条件；它不等同于已验证的单一因果模型。",
        "",
        "## 当前不允许作出的结论",
        "",
        "- 不将 207 条机器抽取记录称为材料专家金标准。",
        "- 不将不同配方、温度、测量方法或样品历史下的数值差异称为矛盾。",
        "- 不将本核心语料中未见的组合称为“新颖 Gap”或“科学发现”。",
        "",
        "## 进入候选 Gap 阶段前的门槛",
        "",
        "1. 扩大至少一轮反向/否定检索语料；R2 已从当前核心集移除，不作为阻塞项。",
        "2. 对候选关系做多检索式新颖性复查，并记录每篇反例的纳入或排除理由。",
        "3. 由至少两名团队成员对关键记录进行独立复核；若无法获得材料专家，仅报告团队复核结果。",
        "4. 仅在变量、样品制备、测量温度与方法可比时，生成“待验证差异”；其余保留为条件依赖的文献事实。",
        "",
        "## 当前语料计数",
        "",
        "| 文献 | 通过记录数 |",
        "|---|---:|",
    ]
    lines.extend(f"| {paper} | {count} |" for paper, count in sorted(records_by_paper.items()))
    lines.extend([
        "",
        f"总计：{len(corpus['entries'])} 条通过记录，{len(corpus['documents'])} 篇全文。",
        "",
        "关联文件：`evidence_corpus.json`、`evidence_records.csv`、`review_candidates.json`。",
    ])
    OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("OUTPUT", OUTPUT)


if __name__ == "__main__":
    main()
