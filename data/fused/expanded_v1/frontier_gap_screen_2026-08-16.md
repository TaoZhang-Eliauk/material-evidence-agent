# 前沿论文反向 Gap 筛查（第一轮）

日期：2026-08-16  
原则：只把“作者声明的限制”当作候选入口；必须再查当篇是否已解决核心问题，以及是否已有相邻直接先例。

| 编号 | 最新论文中的入口 | 核查结果 | 决定 |
|---|---|---|---|
| F1 / C9 | Kong et al. (*Small*, 2026) 的组成电导模型未显式纳入相稳定性/可合成性，也不能预测固溶范围。 | 2025 年 thioarsenate argyrodite 的 MLIP/第一性原理工作已直接研究稳定性--无序--电导权衡及可行窗口。广义关系已有先例；OQMD 可无凭据公开查询，MP 需账户密钥。 | **降级为路线 A 方法基线**，不可主张为材料新发现。 |
| F2 | Li6.5P0.5Ge0.5S5I 的低 S/I 无序却可能具有较高电导，挑战“无序越高电导越高”的简单规则。 | Nature Communications (2025) 已在 Li6PS5Cl、Li6PS5I、Li5.25PS4.25ClBr0.75、Li6.5Ge0.5P0.5S5I 中计算局域结构、非局域多体色散、扩散通道和迁移势垒。其结论是 Li 偏离化学计量的影响超过阴离子位点无序，并解释 I 子晶格/势能面的作用。 | **排除为新关系**：矛盾本身及主要机制已被原始研究直接处理；可留作 Agent 的反例。 |
| F3 | Al--Se 共取代中，多面体旋转抑制是否是耐湿提升的独立机制。 | 2026 年原始研究已比较母体、Al-only 与 Al/Se 共取代样品，给出 −40 °C 露点下暴露前后电导、表面降解和计算机制，并将“PS4 旋转抑制”作为结论。O、Sb/O、Ge/O 等共掺杂耐湿路线也已有直接实验。 | **排除为新关系**：提出问题的论文已经直接处理核心机制；不能把“共掺杂是否提升耐湿性”作为新 Gap。 |

## 当前最重要的结论

“只从最新论文找 Gap”提高了效率，但不自动产生新方向：最新论文常会在同一篇内解决其引言中的未解问题。当前最诚实的产出是一个能识别这类伪 Gap 的前沿筛查器。

## 下一轮候选选择规则

1. 只选论文**结论或展望**中仍保留、且当篇未量化解决的限制；不能只摘引言的 `remains unclear`。
2. 先用 5--10 篇支持、反例与近邻原始研究筛查；一篇关系直接相同的先例即停止。
3. 只有候选同时具备公开可验证数据、明确材料变量和可执行的搜索/优化目标，才交给路线 A。

## 核心来源

- Kong et al., *Small* (2026), DOI: 10.1002/smll.202509918.
- *Non-local interactions determine local structure and lithium diffusion in solid electrolytes*, *Nature Communications* (2025), DOI: 10.1038/s41467-025-56662-8.
- *Mechanistic insights into superionic thioarsenate argyrodite solid electrolytes via machine learning interatomic potentials*, *Journal of Materials Chemistry A* (2025), DOI: 10.1039/D5TA05538E.
- Park et al., *Improved Air Stability of Li Argyrodites Through PS4 Rotation Suppression by Al and Se Co-Substitution for All-Solid-State Batteries*, *Advanced Science* (2026), DOI: 10.1002/advs.202519093.
- *The crucial role of oxygen substitution in argyrodite solid electrolytes from the bulk to the surface under atmospheric conditions*, *Journal of Materials Chemistry A* (2022), DOI: 10.1039/D2TA03649E.
- OQMD REST API: https://www.oqmd.org/api/.
