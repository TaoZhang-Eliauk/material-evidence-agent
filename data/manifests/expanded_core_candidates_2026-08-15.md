# 扩展核心语料候选清单

生成日期：2026-08-15  
状态：仅完成题录和摘要级筛选；**尚未纳入证据语料或 Gap 结论**。入库前必须取得合法可访问的原文、解析并逐条引文核对。

## 优先获取（补足微结构、晶界与湿度边界）

| 优先级 | 暂定 ID | 文献 | DOI / 链接 | 作用 | 当前判断 |
|---:|---|---|---|---|---|
| 1 | E1 | *Investigating the densification of Li6PS5Cl solid electrolyte through multi-scale characterization techniques* (2025) | [10.1016/j.ensm.2025.104589](https://www.sciencedirect.com/science/article/pii/S2405829725005872) | 同步 EIS、微 CT、QENS；分离压实与晶界影响。 | 是“压力/晶界造成电导变化”的直接先例，应入库作为反例与方法基准。 |
| 2 | E2 | *Revealing the Structural Origins of Ionic Conductivity Degradation in Li6PS5Cl* (2026) | [10.1021/acsaem.6c01042](https://pubs.acs.org/doi/abs/10.1021/acsaem.6c01042) | 露点控制下的湿度、结构变化、热恢复和 EIS。 | 是“湿度—结构—电导”的直接先例，应防止把该方向误判为空白。 |
| 3 | E3 | *Moisture-induced surface degradation mechanism of argyrodite Li6PS5Cl under dry-room conditions* (2026) | [Nature Communications](https://www.nature.com/articles/s41467-026-75537-0) | 干燥房痕量水分下的表面演化、XPS 与第一性原理。 | 将湿度问题从“宏观电导衰减”补全到表面反应机制。 |
| 4 | E4 | *Disorder-Dependent Li Diffusion in Li6PS5Cl Investigated by Machine-Learning Potential* (2024) | [10.1021/acsami.4c08865](https://pubs.acs.org/doi/abs/10.1021/acsami.4c08865) | S/Cl 无序、4c 占位与 >400 K 非 Arrhenius 输运。 | 已用于排除前一候选问题；应正式入库以保留可追溯性。 |

## 第二优先（补足跨尺度表征与方法边界）

| 优先级 | 暂定 ID | 文献 | DOI / 链接 | 作用 | 当前判断 |
|---:|---|---|---|---|---|
| 5 | E5 | *Structure-conduction correlations in a chlorine-rich superionic lithium-argyrodite solid electrolyte: A DRT analysis* (2023) | [ScienceDirect](https://www.sciencedirect.com/science/article/pii/S0378775323009552) | DRT 分析高电导下难以分离的体相/晶界响应。 | 为 EIS 拟合与粒界解释提供方法审计。 |
| 6 | E6 | *Impact of structural coherence and disorder on the ionic transport and lattice dynamics in Li+-conducting argyrodites* (2025) | [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12541574/) | 后处理能量输入、相干长度、输运与晶格动力学。 | 已用于排除宽泛“后处理/无序”方向；需要原文记录其具体适用组成。 |
| 7 | E7 | *Mechanical Milling-induced Microstructure Changes in Argyrodite LPSCl* (2025) | [OSTI 原文](https://www.osti.gov/pages/servlets/purl/2341299) | 球磨引起的缺陷、孔隙和 EIS/NMR 变化。 | 可检验“局域缺陷”与“压实/孔隙”是否被混淆。 |
| 8 | E8 | *Structure and diffusion pathways in Li6PS5Cl argyrodite from neutron ...* | [DESY 原文](https://bib-pubdb1.desy.de/record/452838/files/document%28102%29.pdf) | 中子结构与扩散路径、并讨论 EIS/PFG NMR 的尺度差异。 | 为 S/Cl 占位和跨方法可比性补强。 |

## 入库顺序与停用规则

1. 先获取 E1、E2、E3、E4 的合法原文；每篇依次完成 PDF 校验、MinerU 解析、分段抽取和逐条引文核对。
2. 只有通过核对的记录才可进入 `evidence_corpus.json`；摘要、搜索结果和未核对的 PDF 不进入融合结论。
3. 若 E1–E4 已充分覆盖压实、湿度与高温无序机理，则不再把这些宽泛主题作为 Gap 候选，转向跨主题的具体条件组合。
4. 任何新增候选问题必须先经过与本清单的反向检索，再写入研究构想。

## 目前的安全结论

- “压实/晶界效应”已有直接、跨尺度研究。
- “干燥房痕量水分导致 LPSCl 表面劣化”已有直接机制研究。
- “S/Cl 无序与高温非 Arrhenius 输运”已有直接建模研究。
- 因此当前阶段的工作是**补齐原文证据与重新筛选交叉问题**，不是宣布任何新 Gap。
