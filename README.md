# 证链智研：可审计的材料科学文献证据 Agent

**Material Evidence Agent** — 一个面向材料科学文献的调研 Agent：自动检索、解析全文，用大模型抽取结构化证据，再由确定性程序逐条核验，只有能回溯到原文的记录才进入后续分析。

> 本项目是 GOAI 世界人工智能开源大赛 · AI for Research 赛道「方向三：材料科学文献驱动的科学发现智能体」的参赛作品（初赛），在 2026 Datawhale × 浙江大学 × 西湖大学 AI 夏令营期间完成。研究对象为硫化物固态电解质（锂硫银锗矿 Li₆PS₅Cl）及硫化物全固态电池正极界面。

![证据门控流程](docs/figures/evidence_gate_pipeline.png)

## 核心思路：LLM 负责"读"，程序负责"验"

大模型擅长理解复杂表述，但会编造数值、混淆"实验事实"和"作者推测"、把测试条件不同的数据当成可比数据。本项目的做法是把每条知识拆成一个 **EvidenceRecord**，让 LLM 只做抽取，所有可以程序化判断的事情都交给确定性代码：

| 环节 | 由谁完成 | 说明 |
|---|---|---|
| 文献检索与筛选 | Sciverse API + 规则打分 | 语义检索、元数据补全、摘要级筛选 |
| 全文解析 | MinerU（官方 Python SDK，调用 mineru.net 解析服务） | PDF → 带页段位置的 Markdown；长 PDF 自动分片 |
| 结构化抽取 | LLM（通义千问，OpenAI 兼容接口） | 输出材料、谓词、数值、单位、条件、声明类别、原文行号与引文 |
| **Schema 校验** | jsonschema | 字段类型、取值范围、必填项 |
| **逐字引文核验** | 程序 | 引文必须在所标行号范围内逐字存在，否则剔除 |
| 声明分级 | LLM（提示词写明判定规则）+ Schema 枚举约束 | 区分 `literature_fact` / `author_interpretation` / `author_hypothesis` |
| 跨文献融合 | 程序 | 谓词规范化、同属性多值分组；条件不全时**不**自动判为矛盾或研究空白 |
| 候选关系门控（路线 A） | 程序 + 人工 | 直接先例检索、反例检索、四格约束搜索，通不过就淘汰 |

每次 LLM 调用都保存原始响应、提示词版本、token 用量与审计记录（`llm_call_audit.json`），API Key 不落盘。出于版权考虑，公开仓库省略了部分论文的原始响应，见文末「数据、依赖与许可」。

## 结果

### 1. 提示词对照实验（先导论文，单篇）

论文：Baktash et al., *npj Comput. Mater.* 6, 162 (2020)，以 6 条人工整理的规则基线为对照。

| 指标 | V1 提示词 | V2 提示词 |
|---|---:|---:|
| 抽取记录数 | 10 | 15 |
| 全字段通过 / 基线 6 条 | 1 | **6** |
| 漏抽 | 1 | 0 |
| 数值错误或遗漏 | 1 | 0 |
| 声明类别错误 | 3 | 0 |
| 引用定位错误 | 0 | 0 |

V2 的改进来自三条约束：计算结果归为文献事实、强制抽取百分比/范围/数量级、对位点交换做专项完整性检查。详见 [`data/evaluation/s41524-020-00432-1/v1_v2_feasibility_summary.md`](data/evaluation/s41524-020-00432-1/v1_v2_feasibility_summary.md)。

### 2. 核心语料（7 篇全文：1 篇先导 + 6 篇核心）

- 通过 Schema 与逐字引文核验的记录 **315 条**：文献事实 240、作者解释 47、作者假设 28
- R9 整篇调用时模型输出 JSON 被截断，R14 遇到网络中断；因此对 R9、R13、R14 这类长论文改为分段抽取，用行号映射合并回原文，并保留合并审计
- 融合结果：[`data/fused/core_v1/`](data/fused/core_v1/)（`evidence_records.csv` 可直接用表格软件打开）

### 3. 路线 A：构效关系候选的门控

- 候选目录共 10 个关系（C1–C7、C12–C14），经确定性硬门控后 9 个被淘汰：C1–C7 与 C12 已有直接先例，C13 不满足进入条件。最早的 C1–C7 全部被淘汰本身是**有效的负结果**，说明这一范围已有文献覆盖，不能据此虚构"新发现"
- 只有 C14 目前未发现直接先例、通过门控；通过门控只代表可以进入后续验证，不等于已证实的发现
- C14 关注高镍正极 × 硫化物 catholyte 的高 SOC 日历老化问题：公开文献中找不到同协议的完整 2×2 数据，因此给出了一份**预注册验证方案**（最小数据集、主输出、判定阈值、淘汰条件）：[`data/route_a_v1/`](data/route_a_v1/)

![C14 证据覆盖矩阵](docs/figures/c14_coverage_matrix.png)

## 快速开始

```bash
git clone https://github.com/TaoZhang-Eliauk/material-evidence-agent.git
cd material-evidence-agent
python -m venv .venv && source .venv/bin/activate    # Windows: .venv\Scripts\activate
pip install httpx jsonschema

# 离线演示：不调用 API，用保存的模型原始响应重新跑一遍核验和基线对比
python scripts/run.py demo
```

预期输出 `MATCHED_COUNT 6`、`CITATION_ERROR_COUNT 0`。

### 调用 LLM 重新抽取

```bash
cp .env.example .env          # 填入 DASHSCOPE_API_KEY 与 LLM_BASE_URL
python scripts/run.py pilot   # 先导论文
python scripts/run.py core --paper R3   # 核心语料中的单篇（需先下载并解析全文，见下）
```

Windows 用户也可以用 `windows/` 下的 PowerShell 启动脚本：它们从剪贴板读取 Key，运行结束后清空剪贴板和环境变量。

### 从零重建语料

论文 PDF 和全文解析结果受出版商版权约束，**不随仓库分发**。按以下顺序可以自行重建：

```bash
pip install -r requirements.txt
# 先按 Sciverse 文档配置 API token（Windows 可用 windows/update_sciverse_token.ps1）
python scripts/sciverse_search_001.py && python scripts/build_sciverse_corpus.py
python scripts/curate_sciverse_corpus_v1.py && python scripts/enrich_and_screen_core_v1.py
pwsh scripts/download_priority_fulltexts.ps1          # 优先从开放获取来源下载，个别论文需自行获取
python scripts/parse_priority_fulltexts_with_mineru.py
python scripts/prepare_core_v1_llm_inputs.py
python scripts/run.py core
python scripts/fuse_core_v1_evidence.py
```

## 目录结构

每个文件的详细用途见 [`docs/项目文件说明.md`](docs/项目文件说明.md)。

```
prompts/        抽取提示词（V1、V2）
schemas/        EvidenceRecord 的 JSON Schema
scripts/        各阶段脚本，run.py 为跨平台入口
windows/        Windows PowerShell 启动脚本
data/
  processed/    候选文献元数据（已去除摘要与正文片段）
  parsed/       仅含先导论文的 MinerU 解析结果（CC BY 4.0）
  extracted/    LLM 抽取结果、原始响应、调用审计、分段合并记录
  evaluation/   先导论文 V1/V2 对照
  fused/        跨文献融合与人工复核记录
  route_a_v1/   路线 A 候选门控、证据矩阵、预注册验证方案
docs/figures/   流程图与证据覆盖图
```

### 脚本索引

| 阶段 | 脚本 |
|---|---|
| 检索与筛选 | `sciverse_search_001.py` `meta_search_li6ps5cl.py` `build_sciverse_corpus.py` `curate_sciverse_corpus_v1.py` `enrich_and_screen_core_v1.py` `targeted_metadata_recovery_v1.py` |
| 下载与解析 | `download_priority_fulltexts.ps1` `split_large_pdf_for_mineru.py` `parse_pilot_with_mineru.py` `parse_pilot_chunked_with_mineru.py` `parse_priority_fulltexts_with_mineru.py` |
| 抽取与核验 | `extract_pilot_evidence_baseline.py` `llm_extract_pilot.py` `replay_llm_response.py` `prepare_core_v1_llm_inputs.py` `llm_extract_core_v1.py` `prepare_*_segments.py` `merge_segmented_evidence.py` |
| 评测与融合 | `compare_llm_to_baseline.py` `fuse_core_v1_evidence.py` `build_gap_readiness_audit.py` |
| 路线 A | `run_route_a_constraint_search.py` `run_c12_comparability_gate.py` `run_c13_database_validation.py` `run_c14_gap_validation.py` `run_c14_route_a_constraint_search.py` |

## 局限

- 通过核验只说明记录**可追溯到原文**，不等于科学上正确；字段粒度、任务相关性和机理表述仍需材料领域专家复核。
- 先导对照只有 1 篇论文、6 条内部基线，不能表述为总体准确率。下一步应扩展到多篇论文并建立双人复核的测试集。
- 核心语料规模小（7 篇），融合结果用于展示流程，不支持拟合因果模型。
- 路线 A 的 C14 是**待验证问题**，预注册方案尚未执行实验。

## 数据、依赖与许可

- **代码、提示词、Schema**：MIT License。
- **先导论文文本**（`data/parsed/mineru/s41524-020-00432-1/` 及对应 `numbered_source.txt`）：A. Baktash, J. C. Reid, T. Roman, D. J. Searles, "Diffusion of lithium ions in Lithium-argyrodite solid-state electrolytes", *npj Computational Materials* 6, 162 (2020), [doi:10.1038/s41524-020-00432-1](https://doi.org/10.1038/s41524-020-00432-1)，正式版以 [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) 发表；本仓库中的文本由 MinerU 从其 arXiv 预印本（[1912.02971](https://arxiv.org/abs/1912.02971)）解析得到，未作修改。
- **其他论文**：不分发全文，只保留元数据和抽取记录中用于溯源的引文。R13（RSC，CC BY 3.0）和 E3（Nature Communications，CC BY 4.0）保留完整引文；R9、R14、E4 未确认开放许可，引文截断为前 15 个词并保留原文行号，模型原始响应不公开；R3、R5、R7 的引文合计约占原文 3%–4%。
- **外部服务**：Sciverse API（文献检索）、阿里云百炼 / 通义千问 `qwen3.7-plus`（商业 API，可替换为任何 OpenAI 兼容接口）、MinerU（通过 Apache-2.0 许可的 `mineru-open-sdk` 调用 mineru.net 解析服务；精确模式需要 `MINERU_TOKEN`）。
- **AI 使用声明**：本项目通过与 AI 编程助手持续对话完成。作者提出目标、给出指令与反馈、推动迭代；代码、提示词、实验设计与文档均主要由 AI 生成。

## 作者

张涛（北京交通大学）· 个人参赛
