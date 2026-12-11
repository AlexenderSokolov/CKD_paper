# 05｜数学来源指引

背景材料介绍问题与已有工具，专题评议指出可吸收的推导和仍缺的条件，数学原稿给出完整证明与证书。建议先读对应背景，再读专题评议，随后进入本节列出的原稿。下列路径均相对本包根目录。

## 1. 研究对象与已有结果

[01_OBJECTS_RESULTS_AND_STATUS.txt](sources/background/01_OBJECTS_RESULTS_AND_STATUS.txt) 是共同入口。研究对象始终是真实无噪二阶系统、实际正定度量、相邻初态和物理读出。固定前缀的深度问题中，每个自然前缀重新从零预测开始，深度增加不增加标签。source 与 matched row 的实际递推不同，首达、规定层误差和同前缀全尾分别讨论。

精确定义见 [00_COMMON.md](sources/papers/docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tasks/00_COMMON.md)，原题见 [04_QUESTION_REGISTER.json](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/plan/04_QUESTION_REGISTER.json)。已完成结论和待复核稿的具体范围见[成果索引](sources/papers/成果状态索引.json)，使用时保留各项定理的参数与边界条件。

[完整数学评议](sources/review/CKD_Gemini_Report_Review_2026-12-11.md)、[逐项主张表](sources/review/CKD_Gemini_Claim_Ledger_2026-12-11.csv)和[R00–R11研究计划](sources/review/CKD_Next_Research_Plan_2026-12-11.md)说明上一轮推导中哪些可以保留、哪些需要更正。四份专题评议在下文分别链接。背景 [08_SOURCE_INDEX_AND_RESEARCH_OUTPUT.txt](sources/background/08_SOURCE_INDEX_AND_RESEARCH_OUTPUT.txt) 提供原文编号与文献线索。

数学原件保留原目录层级。下文用以下简称定位：

~~~text
W = sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work
C = W/outputs/continuation_20261209
R = W/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266
~~~

已有数学审阅记录保存在各原稿对应的 reviews 目录。两类数学审查的具体要求见 [03_REVIEW_AND_CLOSURE.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/plan/03_REVIEW_AND_CLOSURE.md)。

## 2. 二周期系统的必要深度与整数零点（D1）

先读[背景05](sources/background/05_D1_DEPTH_AND_INTEGER_ROOTS.txt)，再读 [s1_d1_review.md](sources/review/s1_d1_review.md) 第2节。近固定点 source 原稿已经分类若干容差尺度下的最小全尾层；浅层补充结果处理 q=1/b、整数 b≥2、L=1,2 的精确零点。首达可能因早期相消发生，不能从全尾层数直接读出。

| 原件 | 内容 |
|---|---|
| [R/D1/prism/proof_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/D1/prism/proof_v01.md) | 反相二周期、固定点残差、近终止端展开与容差分类 |
| [R/reviews/D1-source-v01/equation_audit-cobalt/review_note.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/reviews/D1-source-v01/equation_audit-cobalt/review_note.md) | source 关键等式与浅层零点推导 |
| [R/D1/prism/integer_roots_v01/proof_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/D1/prism/integer_roots_v01/proof_v01.md) | q=1/2、3≤L≤128、全部整数前缀的零点排除候选 |

有界深度稿的证书、原生成程序和插值表达程序均在同目录 checks/，直接依赖见同目录 manifest_v01.json。该稿仍缺两类独立数学审查。其关键是先证明全前缀残差的奇偶多项式表示，再以整数根界与模根提升穷尽可能整数根。

新研究可从精确生成函数、递推、近端闭式进入，继而分别处理大根区域和中段。形式大根展开尚需有效余项、唯一性及整数间隙；固定比例渐近也尚未覆盖比例退化的边界。容差回接必须同时核对指定层确实达标和更早层非零，保留 T=5、8 的例外。

## 3. 一般系统的收敛与传播误差（M1/P1）

读[背景03](sources/background/03_M1_P1_CONVERGENCE_AND_PROPAGATION.txt)和 [mp_review.md](sources/review/mp_review.md)。M1 已有严格平方根型条件下的真实末槽充分结论；P1 已有有限齐次肩部控制。临界等号、慢算术和完整物理传播域仍有缺口。

主要原稿是 [M1/strict_type_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/M1/strict_type_v01.md)、[P1/shoulder_bound_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/shoulder_bound_v01.md)和[P1/proof_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/proof_v01.md)。综合稿已有对抗审查，仍缺逐式审查；相关意见在 R/reviews/P1-composite-v01/。

次阶窗口任务首先补齐共同预算、整数取整和真实固定点修正。传播分析必须保留中心、肩部、连接线和外尾；一个中段上界不能代替总残差界。条件 Fock 桥接则要明确实际物理向量的换权归属、大球除法和全局残差估计，不能将“现有上界不够”解释成算法不收敛。

## 4. 半幂深度的指定初相问题（S1）

读[背景04](sources/background/04_S1_HALF_POWER.txt)及 [s1_d1_review.md](sources/review/s1_d1_review.md) 第1节。背景附件保留 last-crossing、扇区、good-point、Perron 和平台结论。当前开放入口是[R/S1/proposition_p1_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/S1/proposition_p1_v01.md)。

短命题可先从精确一步关系推出首个非零标记附近的两相下界：对每个允许的小参数，在两个固定位置中至少有一个达到下界，所选位置可以随参数变化。需要固定位置时，再明确选取无穷子列的步骤。h(v)=0 的入口另行处理。

更进一步的形式递推要检查每阶零均值可解性、乘积卷积和解析预算；真实入口的统一余项另行证明。只在严格子扇区成立的估计不足以得到全圆盘结论。引用复分析或拟解析工具时，需先将文献变量、forcing 与实际 source 入口一一对应。

## 5. 固定混合核的谱衰减速度（Q1）

读[背景02](sources/background/02_Q1_SPECTRAL_RATE.txt)和 [q1_review.md](sources/review/q1_review.md)。冻结对象是固定立方系统及其真实混合核，最小源位于实际 feature span。已有半阶源和窗口结构不能直接给出更强的谱尾指数。

[R/Q1/proof_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/Q1/proof_v01.md) 是谱阈值到原窗口的候选归约，已有逐式审查，仍缺对抗审查；已有意见见 R/reviews/Q1-spectral-threshold-v01/equation-prism/。该稿不决定真实临界谱阶。

本轮接口短命题先证明“正幂距离率推出改进的 Haar 衰减”，明确严格指数区间；谱尾、VSC、预解范数的其他联系留给相应后续命题。主攻目标是对同一真实无限对象得到一个正幂距离率。逼近构造需要控制真实无限尾，余弦与正弦扇区按真实输出系数共同处理。

P1、Q1 的少量同名历史材料分别保存在 sources/versions/ 的对应提交目录，引用时与正文采用的版本对应即可。

## 6. 固定根式的端点与低谷（A1）

读[背景06](sources/background/06_A1_FIXED_RADICAL.txt)和 [arithmetic_review.md](sources/review/arithmetic_review.md)。普通端点的正性需要统一临界下界，零性需要同一固定根式对上的趋零无穷序列。低谷研究中的移动质量带桥梁则要求对每个充分大整数时间成立。各结论按自己的量词陈述。

基线原文包括 W/outputs/theory/A_L2_A1_algebraic_endpoint.md、W/outputs/theory/A_L2_fixed_orbit_log_time_valleys.md，以及 C/Aarithmetic_run06/endpoint_pell_reduction_v01.md。[R/A1/A1a/proof_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/A1/A1a/proof_v01.md) 讨论固定素支撑的障碍，已有对抗审查，仍缺逐式审查；它尚未解决普通端点的正负性。

薄层研究应使用完整 log Bessel 质量，保留影响目标带宽的线性项。下一步是具有明确边界余项的格点计数，再讨论联合指数和。算术变换与 Littlewood 的关系必须保留方向，不应把单向蕴含写成等价。

## 7. 算术参数族的极值结构（A2）

读[背景07](sources/background/07_A2_EXTREMAL_FAMILIES.txt)及 [arithmetic_review.md](sources/review/arithmetic_review.md)。核心原稿在 R/pulsar/A2/：

| 原稿 | 数学内容与尚缺部分 |
|---|---|
| [proof_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/pulsar/A2/proof_v01.md) | 内域极值和逐整数物理判据；仍缺逐式审查 |
| [half_integer_extremum_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/pulsar/A2/half_integer_extremum_v01.md) | σ=n+1/2、n≥60 的显式极值结构；仍缺整稿对抗审查 |
| [coverage_v01.md](sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/pulsar/A2/coverage_v01.md) | 全整数满幂率所需的计数条件；仍缺逐式审查及基础依赖的确认 |

相关意见分别在 R/reviews/A2-extremal-v01/、A2-half-integer-v01/ 和 A2-count-coverage-v01/。有限壳和固定指数证据位于原稿的 checks/。

短代数任务可先完成半整数极值点与固定根式端点的双向高度比较，常数允许依赖固定 n。新尺度任务则必须始终保持同一个 σ、原几何、共同算术常数和读出界；几个不同 σ 的单尺度见证不能相互拼接。变半径路线宜先证明单原子质量窗口，再进入共振计数与时间窗覆盖。
