# OpenResearch：二阶 CKD 一般理论接手

更新：2026-12-12。

请先读 [项目入口](START_HERE.md)，再按以下顺序读取：

1. [重要成果总表](research_materials/consolidation_2026-12-12/01_PROJECT_RESULTS.md)。
2. [无噪 L1–L4、收敛与稳定性保障](research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md)。
3. [后续研究计划](research_materials/consolidation_2026-12-12/03_RESEARCH_PLAN.md)。
4. [来源地图](research_materials/consolidation_2026-12-12/04_SOURCE_MAP.md)，随后读取当前任务涉及的原证明。

## 研究指令

研究项目是二阶 CKD 的一般理论，基础系统为 x_{t+1}=A₁x_t+A₂x_{t−1}。主目标是解释有效目标、预测、可见恢复、完整恢复、恢复速度和计算误差。无噪 L1–L4、固定前缀求解及一般充分深度已有结果，先整理并接回原论文。统一误差传播和精度保障已完成，直接读取 [数值精度专题](research_materials/theory_work/noiseless_precision_2026-12-12/00_README.md) 及完整证明。随后按过程创新、观测误差和受扰表征的原计划建立含噪扩展，计算误差继续使用本轮接口。

使用一般可检查条件、清楚的目标和协议。每项任务交付背景、定义、命题、完整证明、参数依赖和论文位置。原证明、复核和历史材料按来源地图保存。特定周期、固定根式频率、算术端点和低谷材料作为历史档案保留，不继续研究。

实验服务于具体理论问题，新增实验在对应命题和指标明确后安排。当前整理任务不启动实验。

## 后续工作顺序

| 次序 | 交付 |
| --- | --- |
| 1 | 原论文中的一般无噪主线与证明整合 |
| 2 | 将已完成的统一传播定理写入论文 |
| 3 | 将已完成的计算精度、上下溢及范围条件并入实现章节 |
| 4 | 干净特征、带噪标签及过程创新的理论 |
| 5 | 观测误差、稳定校正及含噪 L2–L4 |

旧平台设置、原 62 题与专门支线提示词保留在 [历史入口](research_materials/consolidation_2026-12-12/previous_entrypoints/OPENRESEARCH_START_HERE.md) 及其来源中。当前任务按上述一般理论计划展开。
