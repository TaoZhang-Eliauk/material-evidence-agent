# C14：高 SOC 日历老化中正极形貌 × catholyte 的交互 Gap

## 可提交的条件化 Gap

在固定的 LiNbO3 表面保护、高 SOC 日历老化协议与相近高载量条件下，**NMC811 的晶体形貌（单晶 SC811 / 多晶 PC811）是否会改变 catholyte 的日历老化表现及其排序**（至少比较 LPSCl 与 LIC–LPSCl）？

可检验预测：SC811 较少的晶界开裂和不同的 CEI 演化，将改变 LPSCl 与 LIC–LPSCl 在高 SOC 保持后的泄漏电流、界面阻抗增长、硫/磷副产物和接触损失的相对差距；这不预设排序一定反转。

## 证据链

| 环节 | 直接证据 | 对 C14 的作用 |
|---|---|---|
| A. catholyte 轴确实影响老化 | Li et al., *Materials Horizons* 2025，DOI 10.1039/D4MH01211A：LNO-coated NMC811 在 3.678 V vs Li_xIn（约 4.3 V vs Li/Li+）保持 180 h；LPSCl 的保持率为 73.1%，LIC–LPSCl 为 25.8%。XAS/XPS/SEM 显示 LIC–LPSCl 有元素硫、Li2S/Li3P、阻抗增长和颗粒开裂。 | 给出同一高 SOC 日历协议下，catholyte 会显著改变化学与机械退化的因果锚点。 |
| B. 形貌轴确实影响老化 | Kim et al., *Energy Storage Materials* 2026，DOI 10.1016/j.ensm.2026.105009：首次系统比较 SC811 与 PC811 在 LPSCl 硫化物体系中的日历老化；SC811 形成磷酸盐/氧硫化物富集 CEI，而 PC811 有更明显的副产物和失效。 | 给出形貌会改变高 SOC、LPSCl 界面的 CEI 与耐久性这一独立因果锚点。 |
| C. 两轴存在可连接的机制 | Li et al. 2025 的补充实验已显示，把原 PC-NMC811 换成 SC-NMC811 可降低 180 h 保持时的泄漏电流并提高保持率；论文明确说机制仍需进一步研究。 | 说明交互不是任意拼接，而是已有初步信号；尚未做 catholyte 交叉。 |

## 直接先例反查

本轮检索使用了 `calendar aging + single crystal/polycrystalline + catholyte + NMC811`、`NMC811 + LPSCl + LIC-LPSCl + morphology` 等检索式。

没有发现一篇研究在**同一老化协议**中同时包含：

1. PC811 与 SC811；
2. LPSCl 与 LIC–LPSCl（或同等明确的 catholyte 对）；
3. 高 SOC 电压保持后的电化学结果；
4. 化学 CEI 和机械/接触损失的对应表征；
5. 对“形貌是否改变 catholyte 排序”的交互统计。

已知最接近的 2025 研究仅有 catholyte 轴，2026 研究仅有形貌轴；故它们是 C14 的依据而非直接先例。这个非发现仅限于本轮可检索公开资料，不等于全球文献不存在。

## 最小验证实验 / 路线 A 可执行方案

固定：LiNbO3 涂层厚度、NMC811 批次、正极配方/载量、LPSCl 隔膜、In/Li_xIn 对电极、温度、压力、形成循环。

四格：`PC811×LPSCl`、`PC811×LIC–LPSCl`、`SC811×LPSCl`、`SC811×LIC–LPSCl`；每格至少 3 个独立电池。

协议：3 次 0.1 C 形成（1.98–3.678 V vs Li_xIn），在 3.678 V 保持 180 h，随后 0.1 C 诊断循环。

主要输出：

1. 保持末端泄漏电流与保持后容量保持率；
2. EIS/DRT 的 CEI 阻抗增量；
3. S K-edge XAS 或 ToF-SIMS/XPS 的 S0、Li2S、Li3P/P2Sx 等化学指标；
4. 截面 SEM/FIB-SEM 的裂纹、脱粘/接触损失面积分数。

统计判定：以形貌、catholyte 及其交互项拟合每个主要输出；只有交互项在预设显著性和效应量门槛下成立，才可声称形貌改变 catholyte 的表现。否则输出“两个主效应存在，但没有交互证据”。

## 风险边界

C14 是**研究 Gap 和可证伪假设**，不是已证实的材料性能结论。现有证据支持“值得做四格验证”，不支持预先宣称 SC811 必然使任何 catholyte 更好或一定改变排序。

## 路线 A：约束搜索与数据库验证结果

`C14_route_a_literature_database_2026-08-16.json` 将最接近证据映射到四格。`run_c14_route_a_constraint_search.py` 的结果为：

| 四格 | 已有证据强度（满分 4） | 可否直接并入交互分析 |
|---|---:|---|
| PC811 × LPSCl | 4 | 可作为同协议的文献锚点 |
| PC811 × LIC–LPSCl | 4 | 可作为同协议的文献锚点 |
| SC811 × LPSCl | 2 | 不可：有老化/机制证据，但电池结构和条件不完全一致 |
| SC811 × LIC–LPSCl | 0 | 不可：未定位到匹配的高 SOC 日历老化记录 |

因此，路线 A 的数据库验证结论是：**已有 3 个文献格、仅 2 个完整匹配格，不能池化拟合交互项。** 最有信息增益的缺口是 `SC811 × LIC–LPSCl`，但为了避免跨来源混杂，最小严谨验证批次仍为同一协议下四组各 3 次重复（共 12 个电池）。
