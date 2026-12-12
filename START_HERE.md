# 二阶 CKD：从这里接手

## 有限时域过程噪声：可见证书与表示边界已完成

[过程噪声总入口](research_materials/process_noise_finite_horizon/2026-12-12/README.md) 已接入基础预算、联合风险、末次预测、状态依赖概率分析和本批可见证书。

最新结果包括：冻结过去窗口后控制未来末段的噪声证书；一般连续创新下低维可预见精确表示的严格边界；未知真实系统下的可见二次参照转移；原 CKD 输出的物理误差置信区间。三份完整证明、两张图、原 1,152 个前缀全量诊断与非作者独立复核见 [最新整合](research_materials/process_noise_finite_horizon/2026-12-12/continuation_04/06_INTEGRATION.md)；[Notion 完整进度](https://app.notion.com/p/434b41f6f15281459af3c6a8d5a98faf) 保留全部证明、结果与审阅。窗口与物理区间在部分原面板设置下缩紧；基本拟合转移此次未改善，准确条件和负结果一并保存。

下一步收紧窗口残差、早期权重与方向覆盖代价，并完成证书计算误差外包络。自然连续轨迹、原指数核、source 单位增益及有限时域范围保持。

## 无噪整合已完成 · 当前完整入口

[完整统一稿](research_materials/consolidation_2026-12-12/unified_noiseless/CKD_Noiseless_Unified_2026-12-12.md) 已将原论文九项、一般L1–L4、共享几何、固定前缀和最新计算精度写入同一符号体系，保留完整证明、反例、参数条件与旧编号映射。[噪声准备稿](research_materials/consolidation_2026-12-12/unified_noiseless/CKD_Noise_Preparation_2026-12-12.md) 给出下一阶段的固定模型、能量恒等式、二阶矩入口和任务清单。分章版见 [Notion](https://app.notion.com/p/434b41f6f152816b97eedfe0b810c83a)。


更新：2026-12-12。

## 我们要解决什么

研究未知二阶系统 x_{t+1}=A₁x_t+A₂x_{t−1}，分析 CKD 怎样利用已揭晓的历史标签预测、学习规律，并在明确的信息和计算条件下获得收敛保障。论文以一般条件性理论为主，实验用于分析。

## 现在完成到哪里

**L1–L4 都有保障性定理。** 已有预测能量预算、一般守恒轨道的可见恢复、独立重启下完整恢复的覆盖判据，以及可检查分布族上的完整误差率。固定前缀求解和一类一般系统上的充分深度也已有证明。

**数值稳定性与计算精度的一般条件性理论也已完成。** 新增因果 Gram 条件界、source 路径传播、matched-row 全深度增益、状态与舍入反馈闭合、source 强终点界，以及满足目标误差的层数、有效位数和数值范围条件。先读 [新专题](research_materials/theory_work/noiseless_precision_2026-12-12/00_README.md)，再整合论文并推进明确噪声入口下的理论扩展。

## 建议阅读顺序

| 顺序 | 文档 | 读完应知道什么 |
| --- | --- | --- |
| 1 | [成果总表](research_materials/consolidation_2026-12-12/01_PROJECT_RESULTS.md) | 原论文、后续理论、实验与重要修订取得了什么 |
| 2 | [无噪保障](research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md) | L1–L4 和稳定性的准确假设、结论、公式与证明入口 |
| 3 | [当前研究计划](research_materials/consolidation_2026-12-12/03_RESEARCH_PLAN.md) | 一般传播、精度与含噪阶段怎样推进 |
| 4 | [来源地图](research_materials/consolidation_2026-12-12/04_SOURCE_MAP.md) | 所有阶段原件、旧编号修订和逐文件对应 |
| 5 | [原论文源码](paper/) 与 [Notion 总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) | 原始论证与完整八章阅读版 |

## 当前研究范围

特定周期、固定根式频率、算术端点和低谷研究已停止，旧成果保留在档案。新的研究使用一般系统／分布类、可检查条件和清楚的误差量。原 62 题清单用于历史追溯。

接手后先读上述完整统一稿；进一步研究按“问题—已有依据—拟证结论—完整证明—论文位置”交付。可直接使用的研究指令见 [计划第 9 节](research_materials/consolidation_2026-12-12/03_RESEARCH_PLAN.md)。

## 历史和实验材料

- [原四轮与全部后续来源](research_materials/consolidation_2026-12-12/04_SOURCE_MAP.md)
- [70 份权重及实验复现索引](research_materials/REPRODUCE_20261205.md)
- [既有实验分析报告](research_materials/reviews/2026-12-05/CKD_Paper_Experiment_Section_2026-12-05.md)
- [12 月 11 日最新科研材料](research_materials/archive/2026-12-11_swarm/README_ARCHIVE.md)
- [修改前的仓库入口](research_materials/consolidation_2026-12-12/previous_entrypoints/)
