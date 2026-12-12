# 成果来源、历史材料与当前采用关系

## 无噪整合已完成 · 当前完整入口

[完整统一稿](unified_noiseless/CKD_Noiseless_Unified_2026-12-12.md) 已将原论文九项、一般L1–L4、共享几何、固定前缀和最新计算精度写入同一符号体系，保留完整证明、反例、参数条件与旧编号映射。[噪声准备稿](unified_noiseless/CKD_Noise_Preparation_2026-12-12.md) 给出下一阶段的固定模型、能量恒等式、二阶矩入口和任务清单。分章版见 [Notion](https://app.notion.com/p/434b41f6f152816b97eedfe0b810c83a)。


更新：2026-12-12。

## 1. 本次整理覆盖哪些材料

本次以原论文、原 Notion 八章、仓库四轮早期理论、11 月 30 日理论与诊断、12 月 5–11 日分析／复核／接续结果为依据。会话检索用于定位“重要成果”“核心结果”“关键问题”和已确认的研究方向；具体数学结论回到证明原文核对。

| 材料 | 保存与定位方式 |
| --- | --- |
| 整理前的仓库 | 基线提交 `d5d8bc402c3055821000ccf0da2ab51337a868cf`；[3179 个原有文件索引](repository_baseline_inventory.csv) 记录 Git 路径、blob 和模式 |
| 最新暂停包的科研文件 | [603 项来源地图](pause_source_map.csv)；66 项与既有仓库原字节相同，映射到原路径；537 项新材料或不同版本按原字节保存 |
| 本次新增的历史科研材料 | [2026-12-11 暂停材料](../archive/2026-12-11_swarm/README_ARCHIVE.md)，涵盖成果、证明、复核、旧计划和待整理稿 |
| 原 Notion 内容 | [修改前的 11 页快照](notion_snapshot_before_2026-12-12/)，含总纲、八章、原论文重读和参考资料 |
| 上一版仓库入口 | [四份原入口](previous_entrypoints/)，保存原 README、START_HERE、OPENRESEARCH_START_HERE、AGENTS |
| 外部研究报告 | [12 月 11 日 Gemini 原件](../external_reviews/2026-12-11/README.md)；76 项主张的逐条审查随暂停材料保存 |

来源地图保留每个选择的科研文件及其准确位置。原暂停附件继续保留完整平台存档；仓库新增内容聚焦论文、研究稿、证据和计划。

## 2. 按研究进程找原件

| 阶段 | 主要内容 | 原件入口 |
| --- | --- | --- |
| 原论文 | 二阶状态、CKD 目标、预算、共享几何、Attention 实现 | [论文源码](../../paper/)、[原结果对照](../reference/original-paper.md) |
| 早期第 1 轮 | 对象、目标、恢复、几何和实现的首次拆解 | [第 1 轮来源](../provenance/rounds/round-01.md)、[归档](../archive/round-01/) |
| 早期第 2 轮 | 修正、预算尺度、网络桥接、恢复问题 | [第 2 轮来源](../provenance/rounds/round-02.md)、[归档](../archive/round-02/) |
| 早期第 3 轮 | 证明补强、程序修补与复现问题 | [第 3 轮来源](../provenance/rounds/round-03.md)、[归档](../archive/round-03/) |
| 早期第 4 轮 | 独立重证、恢复边界、新颖性整理 | [第 4 轮来源](../provenance/rounds/round-04.md)、[归档](../archive/round-04/) |
| 稳定主题索引 | 表示、目标、预测、几何、恢复、实现 | [理论目录](../theory/)、[命题索引](../reference/proofs.md)、[历史修订](../reference/versions-and-open-questions.md) |
| 2026-11-30 理论 | 时序、有限深度、有限精度、共享几何、算子恢复、噪声与信息 | [理论总览](../theory_work/2026-11-30/00_overview.md) |
| 2026-11-30 诊断 | 冻结查询、数值、深度、长度、二阶响应、噪声信息 | [N0–N7 总览](../next_work/2026-11-30/00_overview.md) |
| 2026-12-05 实验整合 | 70 份权重、Tied、普通模型响应、归一化确认 | [综合复现索引](../REPRODUCE_20261205.md)、[分析报告](../reviews/2026-12-05/) |
| 2026-12-06 外部研究 | 第一份 Gemini 理论报告及逐条数学审查 | [原件目录](../external_reviews/2026-12-06/README.md) |
| 2026-12-07 无噪整理 | L1 规范、投影机制、L3/L4 与深度修正 | [基础稿](../theory_work/noiseless_swarm/)、[勘误](../reviews/2026-12-07/CKD_Proof_Corrections_2026-12-07.md) |
| 2026-12-09 至 10 接续 | 一般多频 L2、一般重启 L3、分布族 L4、真实传播和深度 | [精确理论目录](../theory_work/exact_closure_2026-12-09/)、[当前证明目录](../theory_work/exact_closure_2026-12-09/work/outputs/theory/) |
| 2026-12-11 最新材料 | P1/M1 一般工具、外部报告审查及专门问题历史 | [暂停材料说明](../archive/2026-12-11_swarm/README_ARCHIVE.md)、[逐文件对应](pause_source_map.csv) |
| 2026-12-12 统一主线 | 成果总表、无噪保障、后续一般计划 | [本目录入口](00_README.md) |

## 3. 当前主结论应引用哪份证明

历史页眉与后续复核有差异时，同时读取规范修正和匹配版本的复核。

| 主结论 | 原证明 | 补充与状态依据 |
| --- | --- | --- |
| 有效目标、归一化和优化解释 | [目标机制](../theory/02_targets.md) | [版本修订](../reference/versions-and-open-questions.md) |
| 真实物理目标的全域表示 | [REP-HS](../theory_work/noiseless_swarm/A_foundations/REP-HS.md) | [相应复核](../theory_work/noiseless_swarm/reviews/REP-HS_cobalt.md) |
| L1 能量与预测 | [L1-SOURCE](../theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) | [规范勘误](../theory_work/exact_closure_2026-12-09/work/outputs/baseline/L1_CANONICAL_ERRATUM.md) |
| 共享几何及统一目标范数 | [GEO](../theory/05_geometry.md) | [原论文主结果](../../paper/sections/03_main_results.tex) |
| 静态／动态分解、单壳缺口、窗口双向关系 | [恢复理论 T4](../theory_work/2026-11-30/05_operator_recovery.md) | [T4/T5 逐项复核](../theory_work/2026-11-30/verification/review_t4_t5.md) |
| L2 多频一般收敛与条件率 | [A_L2_MULTIFREQUENCY](../theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md) | [共振接口](../theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_RESONANCE.md)、[算术条件](../theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_ARITHMETIC.md) |
| L3 一般重启恢复 | [C0](../theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | [独立证明与复核](../theory_work/exact_closure_2026-12-09/work/inputs/audit_round2/C_review.md) |
| L4 谱条件与率 | [谱条件](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_spectral_conditions.md)、[均方证明](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md) | [逐式复核](../theory_work/exact_closure_2026-12-09/work/outputs/reviews/fifth_equation_audit_C3.md)、[对抗复核](../theory_work/exact_closure_2026-12-09/work/outputs/reviews/fifth_adversarial_audit_C3.md) |
| L4 分布族 | [分布族](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_distribution_family.md) | [条件依赖](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_boundaries.md) |
| 固定前缀收敛与终止 | [DEP-FIXED](../theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) | [B0 修正](../theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) |
| 一般充分联合深度 | [深尾定理](../theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md) | [同版接受记录](../theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/BUNIFORM_ACCEPTANCE.json) |
| 传播与实现精度 | [有限精度理论](../theory_work/2026-11-30/03_finite_precision.md)、[真实残差稳定性](../theory_work/exact_closure_2026-12-09/work/outputs/theory/B3_matchedrow_residual_stability.md) | [数值分析](../next_work/2026-11-30/02_numerics.md)，最新 P1/M1 稿见暂停来源地图 |
| 噪声与信息 | [T5](../theory_work/2026-11-30/06_noise_and_information.md) | [N6](../next_work/2026-11-30/06_noise_information.md)、[BCLS 风险修订](../reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md) |

## 4. 旧索引更新与重要修订

| 旧表达或编号 | 当前准确读法 |
| --- | --- |
| REC-06、OPEN-02 的有限点／单壳候选状态 | 11 月 30 日已完成对应对称 Fock 证明并复核；无限壳专门问题按原状态保留 |
| REC-10、OPEN-04 的反向窗口常数 | 同窗 Gram 和下界中的 1/4 因子已有证明；平均 Gram 另除窗口长度 |
| 早期贡献 C3 | 指预测与恢复之分及相关贡献定位 |
| 壳层 C3 | 指静态能量壳覆盖问题；本目录称“历史壳层结果” |
| 最新分布族 C3 | 指椭球混合族、样本／目标谱条件、真实二阶矩及 L4 率 |
| 早期 L1–L4 证据等级 | 是当时文档的来源／证明等级，区别于当前四阶段研究目标 |
| 旧稿“待规范写回” | 结合后续同版复核判断数学状态，保留写作整合与已成立结论的区别 |
| 旧 53/62 与余题清单 | 记录当时冻结任务的完成数；当前论文计划围绕一般理论重新组织 |

特别保留的修正包括：严格过去标签、真实固定点补项、平方可和、静态／动态分解、投影乘序、平均与末步率、均方二阶矩递推、BCLS 风险，以及原代码中的核类型／特征截断修订。

## 5. 原 Notion 章节与新成果的关系

| 原 Notion 页 | 本轮衔接内容 |
| --- | --- |
| [研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) | 更新总目标、L1–L4 现状和当前计划，保留原章节与实验 |
| [01 问题设定](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) | 真实 AR(2)、source 更新、对象和时序 |
| [02 目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) | 有效目标、列尺度、行缩放、优化解释 |
| [03 预测预算](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) | L1、核尺度和剩余预算 |
| [04 共享几何](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) | 系统族、共同度量、统一范数、三个尺度 |
| [05 Attention 实现](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) | 准备好的 token、双头分母、精确计算和深度 |
| [06 算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) | 接入当前一般 L2、重启 L3 与分布族 L4 |
| [07 实验分析](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a) | 原 70 权重和分析实验保留 |
| [08 研究计划](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0) | 采用当前一般保障、传播、精度与含噪计划 |

仓库早期主题章号与 Notion 章号有差异，引用以章节标题和实际路径为准。

## 6. 保存与续用

旧证明保持原字节；新综述、状态更新和计划单独写入本目录。已有一般成果进入论文主线；专门周期、固定根式频率、算术端点和低谷材料保留历史索引。

下一轮从 [当前研究计划](03_RESEARCH_PLAN.md) 接续。每个新命题说明使用哪项既有结果、补上哪项一般保证及其论文位置。


## 本次完整统一稿的补充来源

数值专题00–06、原九项映射、一般L2–L4与P1/M1来源已并入 [新来源清单](unified_noiseless/SOURCE_MANIFEST.json)。详见 [覆盖与修正说明](unified_noiseless/chapters/06_Integration_Notes.md) 和 [本次审读](unified_noiseless/review/)。原被审文件保持原字节。
