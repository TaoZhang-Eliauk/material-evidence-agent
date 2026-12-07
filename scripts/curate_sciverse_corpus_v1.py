import csv
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "processed" / "sciverse_corpus_v1.csv"
OUTPUT = ROOT / "data" / "processed" / "sciverse_corpus_v1_curated.csv"


CORE_RULES = {
    "optimal structure-conductivity": "直接研究 Li6PS5Cl 合成、结构与电导率关系",
    "diffusion of lithium ions in lithium-argyrodite": "直接提供锂扩散机理证据",
    "time-saving synthesis approach": "直接涉及银硫族电解质合成工艺",
    "li-rich and halide-deficient": "直接涉及 Li/卤素非化学计量组成调控",
    "mechanistic origin of superionic lithium diffusion": "直接涉及阴离子无序与超离子扩散机理",
    "effect of processing on structure and ionic conductivity": "直接比较工艺、结构与电导率",
    "structure-conduction correlations in a chlorine-rich": "直接研究富氯组成的结构—电导关联",
    "cl- and al-doped argyrodite": "Li6PS5Cl 掺杂对照，可区分氯效应与共掺杂效应",
    "multivalent cation doped": "Li6PS5Cl 机械球磨及阳离子掺杂对照",
    "second sintering process": "直接涉及二次烧结与 Li6PS5Cl 电导率",
    "li5.5ps4.5cl1.5 argyrodite as a case study": "富氯组成中无序与离子输运的直接案例",
    "rapid crystallization and kinetic freezing": "Br 体系工艺—无序关系的关键对照",
    "local charge inhomogeneity and lithium distribution": "Cl/Br/I 系列结构与锂分布对照",
    "substitutional disorder: structure and ion dynamics": "Cl/Br/I 系列阴离子无序和动力学直接对照",
    "synergistic effects of chlorine substitution": "直接讨论氯取代效应",
    "quantitative analysis of crystallinity": "结晶度和溶液加工对结构—性能关系的证据",
}

CONTEXT_RULES = {
    "chlorine-rich sulfide inorganic": "富氯硫化物界面性质背景",
    "sn-o dual-substituted": "富氯共掺杂体系的稳定性对照",
    "impact of the chlorination": "氯化程度对电极界面的背景证据",
    "innovative approaches to li-argyrodite": "银硫族电解质综述背景",
    "iodine and fluorine dual-doped": "其他卤素共掺杂对照",
    "li4.3als3.3cl0.7": "无序硫化物—氯化物的旁系结构对照",
    "cyanide argyrodite": "取向无序机理的跨体系对照",
    "clbr0.7": "Cl/Br 混合卤素玻璃陶瓷对照",
    "li5.5ps4.5br1.5": "Br 富卤组成对照",
    "safeguarding remarkable ionic conductivity": "界面稳定性背景",
    "deep potential model": "后续模拟验证工具背景",
    "peeking across grain boundaries": "晶界效应背景",
    "molecular modeling of argyrodite": "模拟方法综述背景",
}


def clean_title(value: str) -> str:
    value = re.sub(r"<[^>]*>", "", value or "")
    value = re.sub(r"\[!?/?(?:sub|i)\]", "", value)
    value = re.sub(r"[‐‑‒–—−]", "-", value)
    value = re.sub(r"\s+", " ", value)
    return value.strip().casefold()


def classify(title: str) -> tuple[str, str]:
    cleaned = clean_title(title)
    for phrase, reason in CORE_RULES.items():
        if phrase in cleaned:
            return "core", reason
    for phrase, reason in CONTEXT_RULES.items():
        if phrase in cleaned:
            return "context", reason
    return "exclude", "主题过宽、材料体系偏离或未直接支撑本项目核心变量"


with SOURCE.open("r", encoding="utf-8-sig", newline="") as source:
    rows = list(csv.DictReader(source))

for row in rows:
    label, reason = classify(row.get("title", ""))
    row["screening_label"] = label
    row["screening_reason"] = reason

order = {"core": 0, "context": 1, "exclude": 2}
rows.sort(
    key=lambda row: (
        order[row["screening_label"]],
        -int(row.get("heuristic_relevance") or 0),
        -(float(row.get("best_score") or 0)),
    )
)

fieldnames = list(rows[0].keys())
with OUTPUT.open("w", encoding="utf-8-sig", newline="") as target:
    writer = csv.DictWriter(target, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(rows)

counts = {label: sum(row["screening_label"] == label for row in rows) for label in order}
print(f"CORE: {counts['core']}")
print(f"CONTEXT: {counts['context']}")
print(f"EXCLUDE: {counts['exclude']}")
print(f"OUTPUT: {OUTPUT}")
