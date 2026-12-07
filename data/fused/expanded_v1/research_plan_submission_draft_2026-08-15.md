# 研究计划书（提交版初稿）

## 题目

**Li6PS5Cl 干燥室兼容性的可比评价基线：露点、暴露时间、表面变化与离子电导恢复的受控研究**

## 摘要

Li6PS5Cl（LPSC）硫化物固体电解质具有较高离子电导和良好可加工性，但其对微量水分的敏感性限制了干燥室加工的可靠性。已有研究已经报告 LPSC 在低露点干燥室或湿化空气中的电导下降、表面化学/结构变化、热处理部分恢复以及表面保护策略。因此，本研究不以“首次发现湿气退化机制”为目标，而是建立可复现、可横向比较的干燥室兼容性评价基线。研究将在固定粉体批次、压片密度、样品几何和 EIS 协议下，系统改变露点（−70、−50、−30 °C）与暴露时间（0、2、24、72 h），测量离子电导保持率，并使用 XPS 或 Raman/DRIFTS 之一跟踪预定义的表面化学指标；对预选样品实施统一热处理，量化电导恢复率和不可恢复损失。每个关键条件至少设置 3 个独立压片，完整报告原始阻抗谱、拟合规则、密度和样品排除原因。预期产出是可供复现的“露点—时间—电导保持率—表面变化—恢复率”数据基线及工艺窗口。研究结果只在所用材料批次和协议范围内解释，不将 EIS 和表面谱学相关性表述为唯一反应机制。

**关键词：**Li6PS5Cl；硫化物固体电解质；干燥室；露点；电化学阻抗谱；湿气稳定性

## 一、研究背景与研究问题

LPSC 在实际加工中需要面对低露点干燥室而非理想惰性气氛。现有研究已表明湿气暴露可造成电导损失并形成水解/含氧表面产物；热处理可能移除部分吸附或水合物种，但不能保证完全恢复。不同文献的露点、时间、粉体/压片状态和 EIS 处理方式不一致，因此难以直接比较。

本研究的问题是：**在固定样品和测量协议下，露点与暴露时间如何共同影响 LPSC 的离子电导保持率、表面化学变化及热处理恢复率？**

## 二、研究目标与假设

### 目标

1. 建立 LPSC 的可比较露点—时间暴露矩阵。
2. 量化暴露前后离子电导保持率与热处理恢复率。
3. 建立与电导变化同步报告的表面化学指标。
4. 形成可复现的干燥室兼容性评价记录模板。

### 可证伪假设

- **H1：**露点升高或暴露时间延长会导致电导保持率下降，并伴随预定义表面化学指标变化；统一热处理只能部分恢复损失。
- **H0：**在预设重复性误差内，以上指标不随露点/时间系统变化，或热处理后完全恢复。

## 三、研究设计

| 项目 | 预注册方案 |
|---|---|
| 样品 | 同一批 Li6PS5Cl 粉体；记录批号、储存史、粉体质量及粒径/形貌。 |
| 露点 | `−70 °C`、`−50 °C`、`−30 °C`；若设备达不到，记录实际稳定露点。 |
| 时间 | `0 h`、`2 h`、`24 h`、`72 h`。 |
| 重复 | 每个关键条件至少 3 个独立压片。 |
| 固定变量 | 压片压力、直径、厚度、相对密度、阻挡电极、EIS 频率范围/扰动幅值、等效电路和热处理条件。 |
| 主测量 | 暴露前后同一协议的室温 EIS；保存完整原始阻抗谱与拟合参数。 |
| 表面/结构 | XRD 检查相与峰形；XPS 或 Raman/DRIFTS 二选一作为预定义表面化学主证据。 |
| 恢复 | 对预选暴露子集采用同一热处理，然后重复 EIS 和表面表征。 |

## 四、指标与判定标准

- **主终点：**电导保持率 `σ_exposed / σ_initial × 100%`。
- **恢复率：**`(σ_recovered − σ_exposed) / (σ_initial − σ_exposed)`；仅在初始值高于暴露后值时计算。
- **次终点：**预定义谱学峰面积/强度比、XRD 峰形变化、相对密度、EIS 拟合残差。
- **结果判定：**只有当独立重复中，电导保持率随露点/时间出现可重复变化，且预定义表面指标同步变化时，才报告“本协议下的工艺窗口”。
- **解释边界：**不凭单一 EIS 或单一谱学指标声称唯一机制；压实、孔隙、粒径、接触和转移暴露均作为替代解释记录。

## 五、10 周工作安排

| 周次 | 工作 | 可交付物 |
|---|---|---|
| 1 | 完成实验室安全审查、仪器预约、样品与记录模板确认 | 风险评估与预注册记录表 |
| 2 | 粉体基线表征、压片工艺摸底、EIS 拟合规则冻结 | 基线数据与拟合 SOP |
| 3–4 | −70 °C 与 −50 °C 露点下的时间序列暴露和 EIS | 原始阻抗谱与条件日志 |
| 5–6 | −30 °C 露点暴露；XRD 与主表面表征 | 表面/结构数据包 |
| 7 | 统一热处理恢复试验 | 恢复率数据表 |
| 8 | 重复关键条件、核查密度和异常样品 | 质控与偏差记录 |
| 9 | 预注册规则下的数据分析与作图 | 结果图、全部原始值与分析脚本/表格 |
| 10 | 撰写方法、结果、局限性与数据包说明 | 完整研究报告初稿 |

## 六、风险与安全

LPSC 接触水分可能释放 H2S。暴露、取样、转移和废弃物处置只能由具备干燥室/手套箱、通风、气体监测和机构 SOP 的实验人员执行。缺乏上述条件时，不得自行开展本研究；本文件仅用作未来实验设计与文献研究。

## 七、预期产出

1. 一套露点—时间暴露和 EIS 数据记录模板；
2. 完整的原始数据、密度记录与拟合参数；
3. LPSC 在本协议下的电导保持率/恢复率图谱；
4. 一份明确边界的干燥室兼容性工艺窗口报告。

## 八、参考文献（DOI 可核查版）

1. Kim Y-S, et al. *Moisture-induced surface degradation mechanism of argyrodite Li6PS5Cl under dry-room conditions*. **Nature Communications** (2026). https://doi.org/10.1038/s41467-026-75537-0
2. Aoki Y, Tsuji H, Kimura K, Ito T, Ogawa K. *Revealing the Structural Origins of Ionic Conductivity Degradation in Li6PS5Cl: A Detailed Spectroscopic Study of Moisture-Induced Chemical and Crystallographic Transformations*. **ACS Applied Energy Materials** (2026). https://doi.org/10.1021/acsaem.6c01042
3. Adem LH, Olana BN, Taklu BW, Dandena BD, Serbessa GG, Hwang B-J, Lin SD. *In situ DRIFTS analysis of the evolution of surface species over Li6PS5Cl solid state electrolyte during moisture-induced degradation and during heat treatment*. **Electrochimica Acta** 498 (2024) 144622. https://doi.org/10.1016/j.electacta.2024.144622
4. Li Z, et al. *Surface molecular engineering to enable processing of sulfide solid electrolytes in humid ambient air*. **Nature Communications** (2024). https://doi.org/10.1038/s41467-024-55634-8
5. De Klerk NJJ, Roslon I, Wagemaker M. *Substitutional Disorder: Structure and Ion Dynamics of the Argyrodites Li6PS5Cl, Li6PS5Br and Li6PS5I*. **Physical Chemistry Chemical Physics** (2019). https://doi.org/10.1039/C9CP00664H
6. Yu C, et al. *Facile Synthesis toward the Optimal Structure-Conductivity Characteristics of the Argyrodite Li6PS5Cl Solid-State Electrolyte*. **ACS Applied Materials & Interfaces** (2018). https://doi.org/10.1021/acsami.8b07476

## 九、提交前核对清单

- [ ] 由实验室负责人确认 H2S、通风、监测与废弃物 SOP。
- [ ] 将名义露点替换为设备可记录的真实稳定露点。
- [ ] 将热处理温度、时间和气氛写入预注册表，不在看结果后改变。
- [ ] 由文献管理软件按目标期刊/学校格式复核作者、年份、卷期和页码。
- [ ] 在正式声称新颖性前，补做 Web of Science/Scopus 与专利数据库检索。
