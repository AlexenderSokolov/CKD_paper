# CKD_paper — 二阶 CKD 与 Transformer

## 二阶 CKD 的两头 Transformer 实验 · 2026-12-19

[实验报告与复现步骤](experiments/ckd_transformer_20261219/README.md) · [构造和训练协议](experiments/ckd_transformer_20261219/METHODS.md) · [主图](experiments/ckd_transformer_20261219/results/ckd_transformer.png) · [分组数据](experiments/ckd_transformer_20261219/results/summary.csv) · [45 份模型权重](experiments/ckd_transformer_20261219/results/checkpoints.json)

在三类无噪二阶系统上，六层微调相对理论初始化的末位沿轨 MSE 下降 75.6%，等半径换向 MSE 下降 39.9%。两项平均误差仍高于直接求解的 CKD 固定点。报告另含逐层复算、线性对照和浮点暂态检查。

**构造实验已收尾**　[取反与独立换向的结果解释](experiments/ckd_transformer_20261219/interpretation/README.md) · [同球面分离命题与奇部下界](experiments/ckd_transformer_20261219/interpretation/SAME_SPHERE.md) · [分组图](experiments/ckd_transformer_20261219/interpretation/parity.png) · [45 组复算](experiments/ckd_transformer_20261219/interpretation/cells.csv)

微调模型在末位取反时有 40 组优于 CKD 固定点，改用等半径独立方向时为 0 组。分析区分了奇偶恒等式、保距单轨固定指数核的风险下界和训练机制猜测。具体胜场来自已有实验。

## 无噪整合已完成 · 当前完整入口

[完整统一稿](research_materials/consolidation_2026-12-12/unified_noiseless/CKD_Noiseless_Unified_2026-12-12.md) 已将原论文九项、一般L1–L4、共享几何、固定前缀和最新计算精度写入同一符号体系，保留完整证明、反例、参数条件与旧编号映射。[噪声准备稿](research_materials/consolidation_2026-12-12/unified_noiseless/CKD_Noise_Preparation_2026-12-12.md) 给出下一阶段的固定模型、能量恒等式、二阶矩入口和任务清单。分章版见 [Notion](https://app.notion.com/p/434b41f6f152816b97eedfe0b810c83a)。


**研究目标：建立二阶 CKD 的一般分析理论，说明预测、算子恢复与有限计算分别在什么条件下获得保障。** 原论文、Attention 构造、后续理论、70 份正式训练权重和已完成的分析实验共同保存在本仓库。

## 当前入口 · 2026-12-12

**[项目接手](START_HERE.md)** · **[重要成果](research_materials/consolidation_2026-12-12/01_PROJECT_RESULTS.md)** · **[无噪保障](research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md)** · **[数值稳定性与计算精度](research_materials/theory_work/noiseless_precision_2026-12-12/00_README.md)** · **[研究计划](research_materials/consolidation_2026-12-12/03_RESEARCH_PLAN.md)** · **[来源地图](research_materials/consolidation_2026-12-12/04_SOURCE_MAP.md)** · **[Notion 总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)**

## 目前的重要结论

| 问题 | 已有一般条件性保障 |
| --- | --- |
| 目标与共同结构 | 有效目标和归一化机制、共享二阶几何充要系统族、统一目标范数与预测预算 |
| **L1 预测** | source 能量恒等式；自核有界时绝对预测误差趋零及平均平方误差界 |
| **L2 可见恢复** | 静态／动态分解；实际度量守恒的有限维轨道有可见恢复与条件定量率 |
| **L3 完整恢复** | 独立单行重启下，目标覆盖是完整恢复的充要条件，给几乎必然与均方收敛 |
| **L4 恢复速度** | 一般样本／目标谱条件与有界椭球混合分布族的完整均方率和标签数 |
| 精确求解与深度 | 固定前缀步长条件、source 有限终止、一类一般紧致有限频系统的充分联合深度 |
| 稳定性与精度 | 因果 Gram 条件界；任意层缺陷的全深度传播；source 稳定终点精度；明确 p、层数、下溢与数值范围 |

本轮已完成统一误差传播与计算精度保障，完整证明和英文论文节选见新专题。接下来整合上述理论进入论文，再按过程创新、观测误差和受扰表征的原计划开展含噪扩展。详细假设、公式、原证明和拟交付结果见当前文档。

特定周期、固定根式频率、算术端点和低谷材料作为历史成果保存，停止继续研究。原 53/62 统计及旧计划用于追溯当时的任务。

## 已有实验与分析

普通 Transformer 的补充实验已收尾。两批各 32 个独立系统的历史响应与 CKD 参照相对误差为 0.4275、0.4116，方向余弦为 0.9093、0.9143。新的归一化对照支持保留 row(source)。这些结果用于分析 CKD 与训练后模型的功能对应及其条件。

| 材料 | 入口 |
| --- | --- |
| 原论文源码与导入来源 | [paper](paper/)、[导入清单](paper/SOURCE_IMPORT_MANIFEST.json) |
| 原 M1/M2/M3/R1 与正式训练 | [原始实验](runs/route_a/README.md) |
| 代码、70 份权重及数据来源 | [完整复现索引](research_materials/REPRODUCE_20261205.md) |
| 已有实验章节与数值 | [实验分析文稿](research_materials/reviews/2026-12-05/CKD_Paper_Experiment_Section_2026-12-05.md) |
| 早期四轮、11 月 30 日理论及后续证明 | [阶段来源地图](research_materials/consolidation_2026-12-12/04_SOURCE_MAP.md) |
| 最新暂停包与原文件对应 | [归档说明](research_materials/archive/2026-12-11_swarm/README_ARCHIVE.md)、[603 项映射](research_materials/consolidation_2026-12-12/pause_source_map.csv) |
| 外部报告及逐条审查 | [12 月 6 日报告](research_materials/external_reviews/2026-12-06/README.md)、[12 月 11 日报告](research_materials/external_reviews/2026-12-11/README.md) |
| 历史完整仓库导航 | [2026-12-09 导航](docs/CKD_Repository_Guide_2026-12-09.md) |

## 如何继续

接手研究读 [START_HERE](START_HERE.md)；使用 OpenResearch 读 [研究指令](OPENRESEARCH_START_HERE.md)。后续每项命题围绕一般系统或分布类，说明对象、条件、结论、证明、参数依赖和论文位置。实验在理论问题明确后用于分析。

## 目录

- `paper/`：原始 LaTeX、文献和论文数据，以及已单独记录的稿件修订。
- `research_materials/consolidation_2026-12-12/`：当前成果、无噪保障、计划和来源索引。
- `research_materials/theory/`：按主题组织的早期理论。
- `research_materials/theory_work/`：后续完整证明和复核。
- `research_materials/archive/`：历史轮次与最新科研原件。
- `research_materials/reviews/`：实验、外部报告和理论分析。
- `experiments/`、`runs/`、`research_notes/`：既有实验代码、权重、结果与原运行布局。

本次整理前的入口及其旧研究安排保存在 [previous_entrypoints](research_materials/consolidation_2026-12-12/previous_entrypoints/)。原始源码与既有受审证明保持来源可追溯。
