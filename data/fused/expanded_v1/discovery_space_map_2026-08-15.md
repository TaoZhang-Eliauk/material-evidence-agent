# Li-argyrodite 发现空间地图（第一轮）

日期：2026-08-15  
用途：为基础任务的最终发现收口建立检索边界；这不是 Research Gap 清单，也不将“未在本轮命中”表述为新发现。

## 1. 规则

- 只有同时满足“可追溯的原始证据、可被反例推翻、未发现直接先例”的候选，才能进入路线 A。
- 只要一篇直接先例已足以覆盖候选关系，即按既定停止规则标为“已覆盖”，不为凑篇数继续堆砌文献。
- 下表的“待验证交叉”仅意味着本轮宽检索不足以判定，不意味着该交叉为研究空白。

## 2. 已确认拥挤的变量关系

| 变量组合 | 覆盖判断 | 直接证据/含义 |
|---|---|---|
| 阴离子无序或构型熵 -> 离子电导 | 高 | 高熵 Li-argyrodite 已报告构型熵与电导的直接关联（Li et al., 2023, DOI: 10.1002/anie.202314155）。不能再把“熵提高电导”作为候选。 |
| 多尺度无序/短程有序 -> 离子输运 | 高 | 已有专门研究讨论短程有序等多尺度无序如何塑造离子输运（DOI: 10.1039/D5EE01612F）。不能写成“首次发现短程有序影响输运”。 |
| 退火温程或冷却速率 -> 电导/结构 | 高 | Li5.5PS4.5Cl1.5 冷却方式研究（DOI: 10.3365/KJMM.2021.59.4.247）；高熵体系也有冷却速率工作。不能仅以“优化冷却速率”为新方向。 |
| 组分/掺杂 -> 耐湿性与 Li 界面兼容性 | 高 | O 掺杂 Cl-rich argyrodite（DOI: 10.1016/j.jallcom.2023.172134）、Bi/O/Br 三掺杂（DOI: 10.1016/j.cej.2025.170475）等均同时测过该类目标。 |
| 组分优化 -> 电导与化学/电化学稳定性协同 | 高 | 已使用粒子群优化直接寻找兼顾电导与稳定性的 Li-argyrodite 组分（DOI: 10.1002/aesr.202200197）。单纯“用优化算法找平衡组分”不构成路线 A 的新知识连接。 |
| 干燥环境水分 -> 表面降解/电导保持 | 高 | 现有 E3 原文已给出 Li6PS5Cl 干燥房水分诱导表面降解机理；另有掺杂提高耐湿性的直接工作。 |

## 3. 低覆盖交叉（只可作为下一轮筛查入口）

| 暂定交叉 | 为什么尚未判为 Gap | 下一轮必须找的反例/近邻论文 |
|---|---|---|
| 同一组成中：短程有序定量指标 × 受控微量水暴露后的电导保持/表面反应动力学 | **不作为可主张的 Gap**：虽未命中“同组成仅变 SRO”的完整三项同测，但更宽、可科学解释的局域阴离子环境/无序--耐湿--输运关系已由 2026 年 Li6PS5Cl1−xBrx 研究直接覆盖。 | 已完成定向检索；不得用“同组成”这一更窄表述绕开直接近邻先例。 |
| 高熵/多元取代体系中：冷却速率 × 表面富集/耐湿性 × 离子电导 | 已有高熵、冷却速率及耐湿性工作；缺少的是对三者是否已在同一实验设计中联合量化的结论。 | 检索 high-entropy + cooling rate + surface/air stability；若有一篇直接联合研究即淘汰。 |
| 加工诱导的微结构/相干尺度 × 局域无序 × EIS/NMR 输运差异 | EIS-NMR、加工-电导和无序-输运均已有直接先例；需要确认是否已有三者的可量化桥接。 | 检索 coherence/grain boundary + NMR + EIS + disorder；优先原始研究，不能仅凭综述判定。 |

## 4. 当前决策

当前没有任何候选可被标为“已通过”。下一步不是启动路线 A 的材料预测，而是从第 3 节选一个交叉，补齐 5--10 篇最直接的支持、反例和近邻研究；每篇记录 DOI、样品体系、测量条件、直接性和淘汰理由。若命中直接联合先例，立即淘汰并转下一个交叉。

## 5. 本轮外部检索记录（用于可追溯复核）

- Li et al., *High-Entropy Lithium Argyrodite Solid Electrolytes Enabling Stable All-Solid-State Batteries*, 2023, DOI: 10.1002/anie.202314155.
- *How multi-length scale disorder shapes ion transport in lithium argyrodites*, DOI: 10.1039/D5EE01612F.
- Park and Lee, *Structure and Ion Conductivity Study of Argyrodite (Li5.5PS4.5Cl1.5) according to Cooling Method*, 2021, DOI: 10.3365/KJMM.2021.59.4.247.
- *Achieving superior moisture-resistant and electrochemical properties of chlorine-rich Li-argyrodites via high oxygen dose*, 2023, DOI: 10.1016/j.jallcom.2023.172134.
- *Synergized tri-doping enables enhanced moisture stability and Li metal compatibility of argyrodite electrolytes with sustained high ionic conductivity*, 2025, DOI: 10.1016/j.cej.2025.170475.
- *Optimal Composition of Li Argyrodite with Harmonious Conductivity and Chemical/Electrochemical Stability: Fine-Tuned Via Tandem Particle Swarm Optimization*, 2022, DOI: 10.1002/aesr.202200197.
- Ming et al., *Enhancing Argyrodite Electrolyte Conductivity and Air Stability via Anion Entropy–Enthalpy Tuning*, 2026, DOI: 10.34133/energymatadv.0199. 该文在 Li6PS5Cl1−xBrx 系列中记录了 30% RH 与 −40 °C 露点暴露后的电导保持、H2S 与结构信息。
