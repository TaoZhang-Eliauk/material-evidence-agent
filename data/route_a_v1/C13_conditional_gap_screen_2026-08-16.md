# C13 条件化 Gap 反例筛查（2026-08-16）

## C13：待验证的条件化命题

在**未涂层单晶 NMC622 | Li6PS5Cl**复合正极中，正极载量、堆叠压力和上截止电压是否存在可量化边界，使容量衰减从化学界面层增长主导转为孔隙/接触损失主导？

本命题不声称“化学与机械降解会耦合”是新发现；该宽泛命题已有直接先例。C13 只问这个特定体系中是否存在一个可测、可预测的条件边界。

## 反例检索范围

检索式聚焦：`NMC622 + Li6PS5Cl + stack pressure + cut-off voltage`、`areal loading`、`XPS/chemical + pore/contact`，以及 `single-crystal` 变体。

## 最接近的先例与排除理由

| 来源 | 已覆盖内容 | 为什么不构成 C13 的直接先例 |
|---|---|---|
| Park et al., AEM 2023, DOI 10.1002/aenm.202203861 | NMC622|LPSCl；低压力 0.75 MPa；化学/机械降解均被讨论。 | 以 LiDFBOP 衍生 CEI 涂层作为比较变量；未报告压力 × 载量 × 截止电压的同体系边界矩阵。它排除了宽泛 C12，但未回答 C13。 |
| Park et al., Nat. Commun. 2025, DOI 10.1038/s41467-025-63959-1 | 单晶 NMC622|LPSCl；13 MPa；3.88 V vs In/InLi；化学与三维微结构均有测量。 | 比较变量是 LiDFP 涂层；没有多压力、多载量、多截止电压的交叉扫描。 |
| `Cathode chemomechanics controls Li metal solid-state battery performance under low stack pressures`（2025，PMC12537972） | NMC622 在 1 MPa、不同截止电压和载量下的低压力运行；有压力/力学分析。 | 使用 Li|LPSC|LIC|正极的双层电解质结构，主要归因于 Li 侧空洞；没有 LPSCl 正极界面的化学互层与机械指标同步比较。 |
| `Understanding Interfaces at the Positive and Negative Electrodes on Sulfide-Based Solid-State Batteries`，DOI 10.1021/acsaem.3c01894 | NMC622|LPSCl 给出了组成、约 1.6 mAh cm^-2 载量和不同压制压力。 | 不是循环堆叠压力、载量、截止电压的机制边界实验，也未形成化学和机械同步指标矩阵。 |

## 本轮判定

**暂时保留 C13，证据等级为“待验证的数据 Gap”，不是已证实的新发现”。** 在本轮限定检索中，未发现同时满足以下全部条件的直接先例：

1. 未涂层单晶 NMC622|Li6PS5Cl 正极界面；
2. 至少两个压力、载量和上截止电压条件；
3. 对每个条件同时有化学界面与孔隙/接触损失指标；
4. 用这些指标识别机制主导性的切换边界。

这个“未发现”只适用于本轮可检索公开文献，不能证明全球文献中不存在该研究。

## 可证伪标准与路线 A 输入

- **推翻 C13：** 找到任一同体系研究已完成上述条件矩阵与同步表征；将 C13 标记为已有直接先例。
- **支持 C13 进入路线 A：** 数据库中能收集至少 3 条同体系、条件字段齐全、两类指标齐全的独立记录；再搜索条件边界。
- **当前状态：** 已对 6 条最接近来源运行 `run_c13_database_validation.py`。合格同体系记录为 **0**（门槛为 3），因此路线 A 输出“数据不足，不能估计边界”，没有启动边界搜索或性能预测。完整逐条原因见 `C13_source_database_2026-08-16.json` 与 `outputs/C13_database_validation_2026-08-16.json`。
