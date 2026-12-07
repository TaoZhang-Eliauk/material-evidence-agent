# 路线 A 可直接提交文字：C14

## A. 发现问题与候选关系

本研究智能体将“正极晶体形貌”与“catholyte 组成”作为两个可独立检索的变量，并以高 SOC 日历老化为统一任务场景。文献证据显示，LNO-coated PC-NMC811 在 LPSCl 与 LIC-LPSCl catholyte 下的 180 h 高 SOC 保持结果显著不同；与此同时，SC811 与 PC811 在 LPSCl 型硫化物全固态电池中具有不同的界面化学、阻抗增长和形貌失效行为。由此生成候选命题 C14：在固定高 SOC 日历老化协议下，SC811/PC811 是否会改变 LPSCl 与 LIC-LPSCl 的老化表现及其相对差距？

## B. 主动检索、反例检索与数据库约束

Agent 以形貌、catholyte、NMC811、高 SOC 日历老化、化学表征和机械表征为约束，执行精确检索与术语扩展检索。检索确认：Li et al.（*Materials Horizons*, 2025, DOI 10.1039/D4MH01211A）提供了 PC811 的 catholyte 轴与统一 180 h 协议；Kim et al.（*Energy Storage Materials*, 2026, DOI 10.1016/j.ensm.2026.105009）提供了 LPSCl 下的 SC811/PC811 形貌轴；Song et al.（*Journal of Materials Chemistry A*, 2026, DOI 10.1039/D5TA10176J）则构成反例，显示在 LIC 型卤化物体系中形貌优势可能被共同的电化学-机械失效所掩盖。

数据库约束检查发现：公开可核查资料没有一项同时满足“PC811 与 SC811、LPSCl 与 LIC-LPSCl、同一高 SOC 日历协议、化学与机械输出、可用重复数据”五个条件。因此 Agent 拒绝把异论文数据拼接成 2×2 统计数据，输出“当前文献不足以直接估计交互项”的负结果。

## C. 路线 A 的优化输出

基于信息增益，Agent 将 `SC811 × LIC-LPSCl` 标为最关键缺失格，同时识别到仅补一个格仍可能受跨论文混杂影响。因此优化后的最小验证集是统一协议下四组各 3 个独立电池：PC811×LPSCl、PC811×LIC-LPSCl、SC811×LPSCl、SC811×LIC-LPSCl。协议为三次形成循环、3.678 V vs Li_xIn 保持 180 h、再进行诊断循环；主输出为容量保持率、末端泄漏电流和界面阻抗相对变化，并以 CEI 化学与裂纹/脱粘面积作机制佐证。

## D. 可证伪判据与当前结论

对每个主输出拟合 `y ~ morphology + catholyte + morphology:catholyte`。仅当交互项达到预设统计门槛（p < 0.05）且具有工程量级效应（容量保持率差异至少 10 个百分点或阻抗相对变化差异至少 30%）时，保留 C14；否则报告“在本协议下未观察到足够交互”，并淘汰命题。当前项目已完成发现、反例检索、约束数据库验证与预注册优化设计；尚未取得统一四格实验原始数据，故不宣称已验证材料性能结论。

## E. 可追溯交付物

- `C14_web_search_log_2026-08-16.md`：检索式、命中与排除记录。
- `C14_evidence_matrix_2026-08-16.json`：原始证据结构化记录。
- `C14_route_a_literature_database_2026-08-16.json`：四格映射。
- `outputs/C14_route_a_constraint_search_2026-08-16.json`：约束搜索结果。
- `C14_route_a_preregistered_validation_2026-08-16.md`：最小实验与淘汰规则。
- `outputs/C14_route_a_validation_template_2026-08-16.xlsx`：待未来填入的四格原始数据与交互计算模板。
