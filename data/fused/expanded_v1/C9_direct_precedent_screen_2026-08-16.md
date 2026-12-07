# C9 直接先例与数据库可得性筛查

## 结论

C9 的广义主张——将 argyrodite 的导电性与结构/相稳定性联动优化并寻找可行窗口——已有直接先例。因此 C9 不能作为基础任务中通过新颖性筛查的隐藏知识连接。

## 证据

| 角色 | 文献/资源 | 直接性判断 |
|---|---|---|
| 电导模型的明确边界 | Kong et al., *Small* (2026), DOI: 10.1002/smll.202509918 | 该文说明其组成模型尚未显式纳入相稳定性或可合成性，并承认不能预测固溶范围；支持“需要约束验证”，不支持“C9 已新颖”。 |
| 反例/直接先例 | *Mechanistic insights into superionic thioarsenate argyrodite solid electrolytes via machine learning interatomic potentials*, 2025, DOI: 10.1039/D5TA05538E | 在 argyrodite 中直接联合相稳定性与离子传导，报告无序--电导提升与结构稳定性降低的权衡及可行窗口；覆盖 C9 的广义科学关系。 |
| 可用验证源 | OQMD REST API, https://www.oqmd.org/api/ | 官方说明 REST 数据传输无需用户凭据，数据为 CC-BY 4.0；可用于后续候选的公开数据验证。 |
| 备用验证源 | Materials Project API, https://docs.materialsproject.org/downloading-data/using-the-api/getting-started | 官方说明 API 需要账户 API key；当前未配置，因此不是本轮可执行的数据源。 |

## 保留边界

可将 C9 留作路线 A 的算法基线：复现“候选生成 → 公开数据库查询 → 可行/不可行/未知三类排序”的流程。该基线展示 Agent 的可追溯性，但不能声称发现新的稳定高电导材料。
