# C14 补充联网检索日志（2026-08-16）

## 目的与判定规则

目标不是证明“从未有人做过”，而是在可公开检索的文献中寻找**同一研究、同一可比协议**的四格原始数据：

| 因子 1 | 因子 2 |
|---|---|
| PC811、SC811 | LPSCl、LIC-LPSCl |

且需同时具有固定高 SOC 日历老化（或电压保持）以及至少一个化学输出和一个机械/形貌输出。只要缺失任一格、任一因子、老化协议或输出维度，即不作为“完整四格论文”。

## 检索式

第一轮（精确因子组合）：

- `"single crystal" "polycrystalline" NMC811 Li6PS5Cl Li3InCl6`
- `"NMC811" "Li3InCl6" "Li6PS5Cl" morphology calendar aging`
- `"NMC811" "LIC-LPSCl" "single crystal"`

第二轮（术语扩展）：

- `"NMC811" "Li3InCl6" "Li6PS5Cl" "single-crystalline"`
- `"NMC811" "Li3InCl6" "Li6PS5Cl" "polycrystalline"`
- `"calendar aging" "Li3InCl6" "single crystal" solid-state battery`
- `"NMC811" "LPSCl" "LIC" morphology "180 h"`

检索渠道：公开网页索引、期刊 DOI 页面与综述/引文页面；检索日期为 2026-08-16。

## 命中与排除

| 文献 | 能提供的格/信息 | 不满足完整四格的原因 |
|---|---|---|
| Li et al., *Materials Horizons* (2025), DOI: 10.1039/D4MH01211A | PC811；LPSCl、LIC-LPSCl 等多 catholyte；固定高 SOC 180 h 老化 | 未提供 SC811 × LIC-LPSCl 的同协议比较。 |
| Kim et al., *Energy Storage Materials* (2026), DOI: 10.1016/j.ensm.2026.105009 | SC811 与 PC811；LPSCl；老化后 CEI/形貌证据 | 仅 LPSCl，不含 LIC-LPSCl 对照。 |
| Doerrer et al., *ACS Applied Materials & Interfaces* (2021), DOI: 10.1021/acsami.1c07952 | SC NMC811/LPSCl 的电化学-机械稳定性 | 非 LIC-LPSCl 对照，且不是本研究所需的日历老化 2×2。 |
| Halide-based SSB review (2024), PII: S2405829724008079 | 指向 NMC811/LIC 的日历老化研究及其界面化学 | 未报告 PC/SC × LPSCl/LIC-LPSCl 的四格同协议数据。 |
| Papadopoulos et al., *Composites Part B* (2025), DOI: 10.1016/j.compositesb.2025.112133 | NMC/LIC 与 LPSCl 相关界面设计的近邻工作 | 不是 PC811/SC811 与 LPSCl/LIC-LPSCl 的统一日历老化四格。 |
| Song et al., *Journal of Materials Chemistry A* (2026), DOI: 10.1039/D5TA10176J | PC 与 SC 的高镍 NM91 在 LIC 型卤化物体系的电化学-机械对比 | 正极组成、catholyte 配方和测试不是 C14 四格；但报告二者可出现相同失效模式，是 C14 “形貌一定改善结果”的反例。 |

## 结论

本次两轮有界公开检索未找到满足全部判定规则的同协议完整四格论文。该结果是**检索范围内的负证据**，不是对全球所有未索引论文、在投稿件或专利的不存在证明。

因此，现有路线 A 不能合法地把不同论文的数字拼成 2×2 数据集。最有信息量的缺口仍为 **SC811 × LIC-LPSCl**：应通过统一的新实验取得该格，或向原作者索取同协议原始数据；取得后再在现有 `C14_route_a_validation_template_2026-08-16.xlsx` 中填入四组原始重复值并检验交互项。

新增反例使路线 A 的结论边界更明确：实验并不以“SC 一定更好”为目标，而是检验形貌效应是否随 catholyte 而变；若四格的交互项不成立，也是一条有效、可追溯的淘汰结论。
