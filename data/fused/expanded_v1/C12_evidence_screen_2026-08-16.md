# C12 定向文献筛查：NMC | LPSCl 中化学/机械主导机制的条件切换

日期：2026-08-16  
筛查边界：高镍 NMC（重点 NMC811）与 Li-argyrodite（重点 LPSCl）的复合正极；目标不是泛称“存在多机制”，而是检验是否已有研究直接量化“堆叠压力 × 正极负载 × 截止电压”下化学界面阻抗增长与机械接触丢失之间的主导切换边界。

## 1. 证据包（9 篇/项）

| 角色 | 文献 | 可用事实 | 对 C12 的影响 |
|---|---|---|---|
| 背景 | Chung et al., *J. Energy Chem.* (2026), DOI: 10.1016/j.jechem.2025.12.043 | NMC|argyrodite 中化学分解、氧反应、裂纹和接触丢失协同，贡献难以拆分。 | 支持问题重要性；不是切换边界证据。 |
| 机械/接触 | Shi et al., *Adv. Energy Mater.* (2023), DOI: 10.1002/aenm.202300310 | NCM/LPSCl 循环中物理分离与非活性界面层都造成接触损失；作者明确说明两者影响相近、实验上难区分。 | 支持需要条件化分离；反对把单一阻抗直接归因于一种机制。 |
| 化学界面 | *Chemical Imaging of Cathode--Electrolyte Interphase in Sulfide Solid-State Batteries*, *ACS Energy Lett.* (2026), DOI: 10.1021/acsenergylett.5c03034 | 直接成像 NMC--argyrodite 界面，识别硫化物氧化与 Ni 还原的界面产物。 | 提供化学机制的正交验证信号。 |
| 力学模型 | *Electro-chemo-mechanical finite-element model...*, *J. Electrochem. Soc.* (2023), DOI: 10.1149/1945-7111/acf26f | NMC811/LPSCl 模型比较单晶/多晶及多个压力，预测颗粒尺寸和压力影响力学损伤。 | 提供压力--力学分支的可计算反例/验证源。 |
| 对照体系 | *Deciphering the critical degradation factors of solid composite electrodes with halide electrolytes*, *Energy Storage Materials* (2023), DOI: 10.1016/j.ensm.2023.102981 | NCM--LPSCl 主要受电阻性界面相影响，而 NCM--Li3InCl6 主要受裂纹诱导的力学变形影响。 | 支持“主导机制取决于条件/体系”；尚非 LPSCl 内部切换边界。 |
| 湿气化学反例 | Hwang et al., *Adv. Energy Mater.* (2026), DOI: 10.1002/aenm.202600010 | 低露点湿气降解产物可抽取高镍 NMC 晶格氧、诱发 Ni 还原与表面重构。 | 说明湿气历史是化学分支的必要控制变量。 |
| 温度反例 | *Designing high-temperature-stable sulfide electrolytes...*, *Journal of Energy Chemistry* (2026) | 温度依赖的 NCM/LPSC1.5 降解路径与纳米涂层抑制作用。 | 说明温度也会混杂，不得只用压力解释。 |
| 电池压力条件 | *Enabling Uniform and Accurate Control of Cycling Pressure for All-Solid-State Batteries* (2026) | 报告 NMC811/LPSCl 电池在不同循环压力下阻抗变化。 | 提供压力条件化数据的近邻来源；待获取原文后抽取数值。 |
| 微结构条件 | *Interfacial chemistry-driven reaction dynamics...*, *Cell Reports Physical Science* (2025), DOI: 10.1016/j.xcrp.2025.102347 | 对不同截止电压研究 NMC|argyrodite 界面反应与微结构演化。 | 提供截止电压条件化数据的近邻来源。 |

## 2. 直接先例判定

本轮没有发现一篇原始研究在**同一 NMC|LPSCl 体系**中同时：

1. 系统扫描堆叠压力、正极负载和截止电压；
2. 用独立信号区分化学界面阻抗与机械接触丢失；
3. 定量拟合或报告两者主导权发生切换的边界。

这不是“未检索到即为新”的结论，而是一次有边界的未命中。候选只获得**暂定保留资格**，必须在路线 A 中用结构化数据和反例查询继续验证。

## 3. C12 的严格表述与反证

**候选关系：** 对 NMC|LPSCl 复合正极，在固定材料组成和测量 SOC 下，压力、负载和截止电压的组合可预测容量衰减主要由化学界面增长还是机械接触丢失主导。

**反证规则：**

- 若后续原文显示同一条件下二者无法分离，或不存在可重复的主导区间，则 C12 淘汰；
- 若找到已有直接的三变量切换图/模型，C12 淘汰为新关系；
- 若结构化数据支持可分离的主导区间，才可将其升级为“经证据支持的候选”，仍不得称为已发现机制。

## 4. 下一步：路线 A 的最小验证

建立一个条件化数据表，字段固定为：NMC 配方、LPSCl 配方、NMC 负载、堆叠压力、截止电压、温度、SOC/EIS 测量点、循环数、容量保持、界面阻抗、化学表征信号、裂纹/接触证据、论文 DOI 和定位页码。随后用：

1. 约束搜索提出少量缺口条件组合；
2. LLM 仅生成检索式/解释候选；
3. 以原文数值和显微/光谱证据验证或淘汰；
4. 报告未知和无法比较的数据，绝不插补成结论。
