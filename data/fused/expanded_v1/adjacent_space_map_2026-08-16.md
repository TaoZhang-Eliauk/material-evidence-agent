# 相邻发现空间比较（第二轮）

日期：2026-08-16  
目标：离开已高度拥挤的“单一 Li-argyrodite 组成--电导/耐湿”空间，但不脱离固态电池与 argyrodite 主线。

| 相邻空间 | 本轮文献密度与直接先例 | 公开验证可行性 | 决定 |
|---|---|---|---|
| Br 掺杂 thioarsenate argyrodite | 2025 年已有 MLIP/第一性原理同时研究相稳定性、无序与离子输运，并明确给出权衡窗口。 | 有计算数据，但广义关系已被覆盖。 | 不作为新候选。 |
| 复氢阴离子/borohydride argyrodite | 2022--2026 年已有 BH4 取代、AgCl 增强、In 掺杂和 Li 金属界面稳定的连续研究。 | 数据分散，且共掺杂范式高度拥挤。 | 不作为优先候选。 |
| 氧化物 argyrodite | 已有 Li6+xP1-xSixO5Cl 的电导与空气稳定性原始研究；材料类型与当前硫化物语料、路线 A 数据源不连续。 | 需要新建独立语料和指标体系。 | 暂不优先。 |
| 高镍层状氧化物正极 | 2026 综述指出 CAM|SE 界面中化学分解、过渡金属溶解/氧反应、颗粒开裂和接触丢失相互耦合，仍难以分离各自对性能衰减的贡献。 | 需建立电池条件化数据表；不能直接用 Materials Project 单独验证。 | **选为 C12 的筛查入口。** |

## C12：待筛查的条件化候选

> 在高镍层状氧化物 | Li-argyrodite 复合正极中，随着堆叠压力、正极负载和循环上限电压的组合变化，容量衰减的主导项会在“化学界面阻抗增长”与“机械接触丢失”之间发生可识别的切换。

### 为什么它仅是候选入口

- 2026 综述支持该体系存在多机制耦合及难以拆分贡献；它**不**证明存在上述“切换边界”。
- 该关系可证伪：若在相同条件化数据中两种机制不呈可分辨的主导区间，或已有研究已直接拟合该切换关系，则淘汰。
- 路线 A 可以将其设为条件化搜索任务：搜索实验条件组合和界面/结构证据，而不是空泛地“优化循环性能”。

### 下一步硬门槛

必须补齐 5--10 篇原始研究，且每篇至少记录：正极化学组成、LPSCl 组成、负载、堆叠压力、截止电压、循环条件、阻抗/界面表征、裂纹或接触证据、容量保持。缺少这些字段的论文只能作背景，不能用于关系判定。

## 来源

- *Degradation mechanisms of composite cathodes in argyrodite-based all-solid-state batteries*, *Journal of Energy Chemistry* (2026), DOI: 10.1016/j.jechem.2025.12.043.
- *Mechanistic insights into superionic thioarsenate argyrodite solid electrolytes via machine learning interatomic potentials*, *Journal of Materials Chemistry A* (2025), DOI: 10.1039/D5TA05538E.
- *Control of Ionic Conductivity by Lithium Distribution in Cubic Oxide Argyrodites Li6+xP1-xSixO5Cl*, *JACS* (2022), DOI: 10.1021/jacs.2c09863.
