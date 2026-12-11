# CKD 二阶系统续研交接

## 研究对象与起点

保持无噪声真实二阶系统、相邻初态、实际正定核度量和物理读出。在线研究的误差是可见特征空间上的 Hilbert–Schmidt 算子误差。固定前缀的末槽只使用 $T-1$ 个已揭晓标签，每个前缀从零初始化。分别陈述 source 和 matched row 的规定层误差、首达层与持续达标层。

起点继承上一轮冻结状态 4a782600625a6b5f43537eadb085fe94c330149e，本轮直接原件以用户的交接包为准。共享目录为 E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11。该目录的 sources/ 是解包原件，新证明、审阅、修订和批次成果表写入 results/。原 ZIP 与本说明一同固定在本地续研分支，ZIP 的 SHA-256 为 ed7f81d58d4df0cf91888e045d5dfab4c3666c881c1c53821b03f87bfa5513ae。比较原件时以字节哈希为准。

每位成员开工时记录实际 HEAD、所用稿件和证据的哈希，并在自己的工作树或独占成果路径操作。若启动检出的版本不同，在自己的工作树切到相同准备提交的新分支后再做证明。共享目录的背景、计划、证明任务与来源指引依次是 01_RESEARCH_BACKGROUND.md、02_RESEARCH_PLAN.md、03_PROOF_TASKS.md、05_SOURCE_GUIDE.md。

下文路径相对共享目录。W 指 sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work，C 指 W/outputs/continuation_20261209，R 指 W/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266。

## 第一批并行任务

### Claude Opus · 二周期逐式复核

直接输入为 03_PROOF_TASKS.md 第 1 节、sources/background/05_D1_DEPTH_AND_INTEGER_ROOTS.txt、sources/review/s1_d1_review.md 第 2 节、R/D1/prism/integer_roots_v01/proof_v01.md 的式 (1)–(3)、同目录 manifest_v01.json，以及 R/D1/prism/proof_v01.md。必要时核对 R/reviews/D1-source-v01/equation_audit-cobalt/review_note.md 的浅层等式。

从严格过去项的真实递推独立重建符号、n=T−1、奇偶系数、负下标时二项式为零、整数多项式和首一化。逐式报告正确式或首个缺口。写入 results/D1/equation_review_v01.md。

### GPT-6.2 Astra · 二周期范围与边界复核

直接输入为同一冻结稿的式 (2)–(4)、同目录 manifest_v01.json、checks/terminal_log.txt、checks/verify_certificate_v01.py 及 checks/frozen_inputs/。逐项核对全部深度与奇偶分支、短前缀、首一根界的端点、全部模根、单根导数条件、提升的完备性与代表的最终代入。分清有限深度和无上界的整数 T。使用 T=5、8 的一层零点校准索引，复算结果与解析覆盖分别签核。写入 results/D1/range_review_v01.md。

两位审稿人基于冻结作者提交 0370d01d4f12ac05d00e4c38e70328dc04969dba 独立完成首轮意见，正文 SHA-256 为 7ec5df2d155027628a1555bb4e1bc810b0c253263fc07e31cdcd41cbe276d1af。原件目录内的快速核验命令为 python -I -B checks/verify_certificate_v01.py。准备阶段用 Python 3.14.4 实际复算，252 个目标多项式、99 个需要提升的多项式、234 个界内代表，未发现精确零点。4 个浅层奇偶多项式用于校准。两份独立稿交齐后再合并证明或修订。

### GPT-6.2 Sol · 临界次阶窗口

直接输入为 03_PROOF_TASKS.md 第 2 节、sources/background/03_M1_P1_CONVERGENCE_AND_PROPAGATION.txt、sources/review/mp_review.md、R/M1/strict_type_v01.md、R/P1/proof_v01.md 及 R/P1/basalt-audit/block1_reconciliation_v02.md。真实残差回接另读 C/run08/joint/finite_drive_v01.md、C/Buniform/deep_loglog_v01.md、W/outputs/theory/B3_matchedrow_residual_stability.md。

在同一实际合成预算的 b、J 和给定余量下，从头证明共同整数截断。要求全部充分大 L、两侧余量的符号及取整、同一 K 在非深区的统一控制。纯窗口单列为完整命题，真实回接另列输入和缺口。写入 results/M1/critical_window_v01.md。完成初稿后由另一模型独立逐式复核。

## 后续证明与缺失审阅

第一批验收后按 02_RESEARCH_PLAN.md 第 3–4 节推进。五组短命题包含已在第一批作出的临界窗口，以及二周期生成函数、局部递推和边值，半幂入口的两相下界，真实 Fock 距离率到 Haar 衰减的接口，半整数族到固定根式端点的双向归约。短命题按 03_PROOF_TASKS.md 第 1–5 节取公式。新增四组的直接材料如下。

| 短命题 | 原稿与评议 |
| --- | --- |
| 二周期精确代数 | R/D1/prism/integer_roots_v01/proof_v01.md、R/D1/prism/proof_v01.md、sources/review/s1_d1_review.md 第 2 节 |
| 两相下界 | R/S1/proposition_p1_v01.md、sources/background/04_S1_HALF_POWER.txt、sources/review/s1_d1_review.md 第 1 节 |
| 距离率到 Haar 衰减 | R/Q1/proof_v01.md、sources/background/02_Q1_SPECTRAL_RATE.txt、sources/review/q1_review.md |
| 半整数端点归约 | R/pulsar/A2/half_integer_extremum_v01.md、W/outputs/theory/A_L2_A1_algebraic_endpoint.md、sources/review/arithmetic_review.md |

复核以下原稿的缺失审阅。原审阅路径均从 R/reviews/ 起，绑定正文与直接依赖哈希。

| 原稿 | 补齐的审阅 | 已有意见目录 |
| --- | --- | --- |
| R/P1/proof_v01.md | 综合传播逐式，含移轴、中心与肩部连接线、外尾及物理固定点 | P1-composite-v01 |
| R/Q1/proof_v01.md | 谱阈值到物理半窗的对抗审阅，含等深 RMS、端点、两个真实分量 | Q1-spectral-threshold-v01 |
| R/pulsar/A2/proof_v01.md | 极值基础逐式，含逐整数角距–质量判据 | A2-extremal-v01 |
| R/pulsar/A2/half_integer_extremum_v01.md | 高半整数整稿的范围与边界 | A2-half-integer-v01 |
| R/pulsar/A2/coverage_v01.md | 覆盖计数逐式，基础判据依赖和同族无界尺度 | A2-count-coverage-v01 |
| R/A1/A1a/proof_v01.md | 固定素支撑逐式，含退化子和、S-单位和原始化 | A1a-fixed-prime-v01 |

## 两条攻关线

二周期大根以 03_PROOF_TASKS.md 第 6 节和 sources/review/s1_d1_review.md 第 2 节为输入。用真实奇前缀分支的双极点精确式，在显式邻域证明存在、唯一、有效统一余项和整数间隙。交付一个明确 C 与 L₀，逐一标明同 128 层证书的衔接、邻域外仍需覆盖的区域及首达容差的回接条件。第一条待攻估计是 Laurent 剩余系数怎样同时控制多项式与导数。

固定混合核以 03_PROOF_TASKS.md 第 4、7 节、R/Q1/proof_v01.md、sources/review/q1_review.md 和 sources/background/02_Q1_SPECTRAL_RATE.txt 为输入。明确一族 g_N，分别界定预算和真实最小源的全 Fock 残差，证明固定 γ>0 及对全部大预算的延拓。真实正弦余弦分别核对；既有有限 Fourier 区间和双对偶检查只供筛选。有限维余项、换核、单扇区及无法消元的预算，按能证明的准确范围记录。正幂率、距离接口与物理窗口审阅俱备后再写预测误差推论。两条攻关线分别指定作者与非作者同版审阅，可同步进行。

## 验收与续接

主进度按独立审阅通过并明确适用域的证明数计。上一轮已有严格平方根型 matched-row 充分域和有限齐次肩部。D1 有界深度稿已有可重放证书，两类数学审阅待补齐。Q1 真实临界谱阶仍位于 [1/2,1]，没有已验收的正幂距离率。实际验收时保留系统、量词、常数及依赖，注明已有结论、计算证据、条件定理或完整证明。

P1 原来针对一般度量算术假设的误读已由 v02 撤回。肩部和连接线按真实围道一并计算，有限复算不代替一般控界。A2 每个固定指数的单次覆盖保留其原尺度，普通端点与逐整数低谷使用各自量词。首达与全尾分别证明，保留 T=5、8 的浅层相消。沿已有失败记录定位首个缺失估计，避免重新扫描同一有限对象。

启动后，主控先核成员实际活动、输入与分工，再按共享板跟踪首份结果、同版审阅和后续派单。审退时只修订有依据的问题并复核受影响处。某条线暂未闭合时，保存最后成立的公式、首个缺失引理、具体障碍和下一项估计，同时继续其他可执行单元。两条主线以及后续方向按 02_RESEARCH_PLAN.md 第 5–8 节推进。每批更新一份成果表，交付可阅读的证明、审阅意见、实际覆盖与下一批任务。最终整理三条最重要的具体命题，记录各自前提和验收边界。
