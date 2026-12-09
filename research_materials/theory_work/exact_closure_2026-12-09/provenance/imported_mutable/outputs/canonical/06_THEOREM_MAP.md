# 规范定理与审查索引

I0.1 规范工作稿。2026-12-08T16:28:27+08:00（北京时间）按同一时刻读回的账本和官方完成检查，原 62 项均保留，51 项通过证据结构门槛，11 项仍开放或待整合。判定引用实际数学证明及其审查范围。作者、问题及正文 SHA-256、依赖和双审回执见[逐题覆盖稿](../integration/I0_COVERAGE.md)。本规范工作稿尚待最终覆盖审查。

## 六份历史基线

| 历史稿 | 作者 | 原证明 Git 提交与文件 SHA-256 | 继承范围及审查 |
| --- | --- | --- | --- |
| [A0](../../inputs/round2/results/A_L1_L2/A0_errata.md) | Director | `424b7df762e55f7fe5880046c9f0aa7c0d60421e`<br>`fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547` | L1 预算、目标相关取等、REC-10 与固定扩张见证的范围。 [审稿](../../inputs/round2/results/reviews/A0_review_cobalt.md) |
| [A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | Director | `606bd20e92739fdca7ea589795f8b636857c9abe`<br>`f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a` | 两个非零实际守恒旋转分量、共同算术约束下的显式平方 HS 上界和整数。 [审稿](../../inputs/round2/results/reviews/A1_review_cobalt.md) |
| [B0](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) | Director | `5d9d6cabf4c781cca9e88403aa74e18d6d95c2ea`<br>`f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c` | E01–E04 的真实核、首槽和强迫，E08 固定点与 source 终止。 [审稿](../../inputs/round2/results/reviews/B0_review_quartz.md) |
| [B1](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | Director | `5d9d6cabf4c781cca9e88403aa74e18d6d95c2ea`<br>`a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a` | 真实守恒单圆的 $3<K_{\rm orb}<2+e^x$，传播项严格改善须 $F>0,L\ge2$。 [审稿](../../inputs/round2/results/reviews/B1_review_cobalt.md) |
| [C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | cobalt | `9d32bd7fc0cfb9cb41a4d48fb4c2dc620c317618`<br>`57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df` | 独立重启的目标充要条件、开放支持族反例、旧合法指数域和等差壳。 [审稿](../../inputs/round2/results/reviews/C0_C1_review_quartz.md) |
| [C1](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md) | cobalt | `379004af21600761fc6830a65cd72506a48b429a`<br>`350ef0b5d318b9640e7c80ca3ce48f53bd7b9b7f3343a48538f7bbb69020d085` | 原充分包络、有限菜单、认证起点和 56 条相邻整数证书。 [审稿](../../inputs/round2/results/reviews/C0_C1_review_director.md) |

旧版写回、审稿订正与证书出处见[历史原审稿索引](../../inputs/round2/results/reviews/README.md)和 [R0.4 版本对齐](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md)。历史账本中 B-ROW-OLD-3478fa4 的 `refuted` 保留，以 B0 的对角强迫及 B-JOINT-CORRECTED 为合法替代。历史 `paper_integrated=no` 和 `coauthor_approved=not recorded` 沿用。新结果的 [共享命题表](../CLAIMS.csv) 本次读回为 `pending_canonical_integration`，工作稿的采用范围见下表。

[共同对象与协议](00_OBJECTS_AND_PROTOCOLS.md) · [L1](01_L1_PREDICTION.md) · [L2](02_L2_VISIBLE_RECOVERY.md) · [深度与长度](03_DEPTH_AND_LENGTH.md) · [L3](04_L3_FULL_RECOVERY.md) · [L4](05_L4_RATES_AND_COMPLEXITY.md)

## R0 基线修复

| 原题 | 条件与指标 | 结论、反例或当前缺口 | 证明及注册依赖 | 审查与采用 |
| --- | --- | --- | --- | --- |
| [R0.1](../integration/I0_COVERAGE.md#r01) | 任意固定有限前缀的因果 matched row、带权块最大范数 | 诱导范数是绝对行和。真实二槽见证分别为 $(1+\sqrt2)/3$ 和 $\sqrt3/3$，排除旧谱范数标签。修正脚本沿用实际核。 | [证明入口](../baseline/PROPAGATION_NORM_ERRATUM.md) · 共同冻结合同 | `FIXED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#r01) |
| [R0.2](../integration/I0_COVERAGE.md#r02) | 黄金比频率和全部非零整数 | 可用 $\kappa=1/3,\sigma\ge1$。旧 $1/\sqrt5$ 在 $j=1$ 失败，二次代数范数给全整数替代。 | [证明入口](../baseline/SMALL_DIVISOR_ERRATUM.md) · 共同冻结合同 | `FIXED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#r02) |
| [R0.3](../integration/I0_COVERAGE.md#r03) | 零初值单位 source、实际 G、目标相关强极限和有限窗口 | 精确预算、相对指标量词、静态取等和 REC-10 乘序统一。平方可和、绝对和与末步率各有其依据。窗口 Gram 平均再除窗长。 | [证明入口](../baseline/L1_CANONICAL_ERRATUM.md) · 共同冻结合同 | `FIXED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#r03) |
| [R0.4](../integration/I0_COVERAGE.md#r04) | 六份冻结历史稿和确切受审版本 | A0/A1/B0/B1/C0/C1 保留。C0/C1 四处论据订正。旧 B-ROW-OLD-3478fa4 为 refuted，新结果按正确稿依赖。 | [证明入口](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) · 共同冻结合同 | `FIXED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#r04) |
| [R0.5](../integration/I0_COVERAGE.md#r05) | 同一研究包、实际启动配置和指导者回执 | 输入清单、原生唤醒、模型路由和旧备用活动归属已读回，沿用冻结运行证据。配置和平台限制以回执的实际量词为准。 | [证明入口](../baseline/RUNTIME_BASELINE.md) · 共同冻结合同 | `INTEGRATED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#r05) |

## L1 与 L2

| 原题 | 条件与指标 | 结论、反例或当前缺口 | 证明及注册依赖 | 审查与采用 |
| --- | --- | --- | --- | --- |
| [A2.1](../integration/I0_COVERAGE.md#a21) | 固定守恒白化单圆，正旋转幅与有效丢番图常数 | 全前缀充分上界，平方 HS 阶 $M_N^{4\sigma}\log N/N$，$M_N=\log N/\log\log N$。显式生效点、完整阶乘尾和任意正容差整数。 | [证明入口](../theory/A2.md) · [R0.2](../integration/I0_COVERAGE.md#r02)、[R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a21) |
| [A2.2](../integration/I0_COVERAGE.md#a22) | 同真实圆参数族，固定核 G 和能量，允许每 N 选择不同无理角 | 每个 $N$ 有合法角使 $D_N\ge e^{-1}/\sqrt2$，排除全无理族统一趋零。固定成员仍收敛。 | [证明入口](../theory/A2.md) · 共同冻结合同 | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a22) |
| [A2.3-pointwise](../integration/I0_COVERAGE.md#a23-pointwise) | 固定真实单频和一个无界整数序列 | 固定 $\alpha_0=\sqrt2-1\in\mathcal A_{1/4,1}$，全大整数 $D_N^2=O(M_N^2/N)$，同轨道无界子序列同阶。归一化 limsup 有限且正，旧候选在该域被排除。 | [证明入口](../theory/A2.md) · [A2.1](../integration/I0_COVERAGE.md#a21) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a23-pointwise) |
| [A2.3-uniform](../integration/I0_COVERAGE.md#a23-uniform) | 先固定共同 $(\kappa,\sigma)$ 的非空物理族 | 对每个先固定非空类，真实平方 HS 的可达上包络为 $S(J_N+b+1)^2/N$。上界对所有正整数成立，同一类匹配无界子序列，包含极限有效算术常数。 | [上包络证明](../theory/A2_arithmetic_adaptive_peak_envelope.md) · [A2.1](../integration/I0_COVERAGE.md#a21) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a23-uniform) |
| [A2.4](../integration/I0_COVERAGE.md#a24) | 守恒单频下的零幅、常值、有理周期、无理频率和零步 | 区分可见、完整、实际首达及包络首达。非单调包络取运行最小值保持首达。旧直接相邻判据有真实周期二反例。当前附页双审通过。 | [证明入口](../theory/A2.md) · 共同冻结合同 | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a24) |
| [A3.1](../integration/I0_COVERAGE.md#a31) | 冻结纯特征线族，全部固定 $\lambda>0$ | 真实物理标签 $y_t=\lambda^{t+1}$，原单位与归一化三角递推逐列同一，首槽和实际读出保留。 | [证明入口](../theory/A3.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a31) |
| [A3.2](../integration/I0_COVERAGE.md#a32) | 同族 $0<\lambda<1$ | 绝对误差由显式几何式趋零，全部非零标签的相对极限由 $C_\lambda$ 的可认证公式和全尾确定。 | [证明入口](../theory/A3.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a32) |
| [A3.3](../integration/I0_COVERAGE.md#a33) | 同一衰减物理族的实际系数 | $C_\lambda>0$，相对成功集合为空。$\lambda=1/2$ 是真实失败例。绝对一致仍成立。 | [证明入口](../theory/A3.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a33) |
| [A3.4](../integration/I0_COVERAGE.md#a34) | 同族全部固定 $\lambda>1$ 的两类成功集合 | 第九档 $[\mu_9,\mu_8)$ 的原单位和相对误差发散通过独立复算与静态对抗审查。$1<\lambda<\mu_9$ 的真实主、次主系数共零和原单位余项仍待判定。 | [证明入口](../theory/A3.md) · [第九档复算](../reviews/A3_k9_segmented_recompute.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PARTIAL` · 保留开放 · [审查记录](../integration/I0_COVERAGE.md#a34) |
| [A3.5](../integration/I0_COVERAGE.md#a35) | 参数边界、真标签位置及抽象比较的独立量词 | $\lambda=1$ 一次更新后准确，延拓 $\lambda=0$ 全零标签、相对指标不适用。例证严格区分首修正、长期、Schur 以及固定或一致读出。 | [证明入口](../theory/A3.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a35) |
| [A4.1](../integration/I0_COVERAGE.md#a41) | 同 A3 物理系统和实际 G，固定闭区间 $[199/100,201/100]$ | 首两步 $E_2\nu_1>1/5$，真参数代入和有理余量可核。 | [证明入口](../theory/A4.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a41) |
| [A4.2](../integration/I0_COVERAGE.md#a42) | 同一可见 HS 方向和全部后续更新 | 整个平方 Gram 尾至多 $1/131071$，归一化修正对该方向的影响小于 $1/50$。 | [证明入口](../theory/A4.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a42) |
| [A4.3](../integration/I0_COVERAGE.md#a43) | 该闭区间每个成员和所有 $N\ge2$ | 真实 $D_N>9/50$。首缺陷及全尾给同一个可见误差下界。 | [证明入口](../theory/A4.md) · [R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a43) |
| [A-L2.1](../integration/I0_COVERAGE.md#a-l21) | 守恒固定有限频与实际合并原子的有限间距或选定尺度 | 有效全 $N$ 定量界以及严格正容差的后验证书，可无共同丢番图模数。可计算性限定有效实输入。 | [证明入口](../theory/A_L2_ARITHMETIC.md) · [R0.2](../integration/I0_COVERAGE.md#r02)、[R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a-l21) |
| [A-L2.2](../integration/I0_COVERAGE.md#a-l22) | 实际轨道关系格，可非饱和、带扭结 | 先合并完整谱质量和实际目标向量，再求间距。周期窗、单频和混合闭包都有适用入口。 | [证明入口](../theory/A_L2_RESONANCE.md) · [R0.2](../integration/I0_COVERAGE.md#r02)、[R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a-l22) |
| [A-L2.3](../integration/I0_COVERAGE.md#a-l23) | 两个非零真实旋转分量；固定轨道与固定算术族；平方 HS | 完整谱尾等价、原 $\sigma=3$ 冻结族全整数最坏率 $M_N^6/N$、原固定 A1 上对数指数 4 与下对数指数区间 $[1,2]$ 均获子审。固定轨道临界端点和尖锐低包络仍开放。 | [L2 正文](02_L2_VISIBLE_RECOVERY.md#a-l23-两频真尾的局部双审) · [R0.2](../integration/I0_COVERAGE.md#r02)、[R0.3](../integration/I0_COVERAGE.md#r03) | `PARTIAL` · [审查记录](../integration/I0_COVERAGE.md#a-l23) |
| [A-L2.4](../integration/I0_COVERAGE.md#a-l24) | 任意固定有限活动频数 m，含共振，守恒实际度量 | 全 $N$ 包络、有效整数与 B2 接口。有共同小除数时平方归一化率 $O(M_N^{4\sigma+m-1}\log N/N)$，常数随 m。 | [证明入口](../theory/A_L2_MULTIFREQUENCY.md) · [R0.2](../integration/I0_COVERAGE.md#r02)、[R0.3](../integration/I0_COVERAGE.md#r03) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#a-l24) |

## 前缀长度与深度

| 原题 | 条件与指标 | 结论、反例或当前缺口 | 证明及注册依赖 | 审查与采用 |
| --- | --- | --- | --- | --- |
| [B2.1](../integration/I0_COVERAGE.md#b21) | 真实紧致有限频轨道、参考守恒参数化和任意实际 G | 相邻拼接、真实角色和两种因果矩阵完整。一般实际 G 的真来源核可有同相位差不同权重。 | [证明入口](../theory/B2.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b21) |
| [B2.2](../integration/I0_COVERAGE.md#b22) | 任意固定 m 的实际守恒非共振子域 | 全 $T,L$ 逐模真实强迫、正负 Fourier 尾和充分整数。单频核、分母和强迫退回 B0/B1。 | [证明入口](../theory/B2.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b22) |
| [B2.3](../integration/I0_COVERAGE.md#b23) | 同一紧致父域任意固定实际 G | 实际差核充要条件为轨道张成上保 G。否则用详细平衡 Haar 正收缩和 Fock 源表示，得全 $T,L$ 充分界。 | [证明入口](../theory/B2.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b23) |
| [B2.4](../integration/I0_COVERAGE.md#b24) | 有限频的周期、共振和含扭结闭包 | 完整角色合并及实际周期余数给全 $T,L$ 充分界。真实近共振族排除统一的核平均。 | [证明入口](../theory/B2.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b24) |
| [B2.5](../integration/I0_COVERAGE.md#b25) | 零目标、直流、零幅、负一、重复频率、任意实际 G 与读出边界 | 按活动角色分支。有非零直流不能套用零目标。保留一般度量的真实前缀传播和幅值变化。 | [证明入口](../theory/B2.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b25) |
| [B2.6](../integration/I0_COVERAGE.md#b26) | 正物理容差、有效系统参数和精确关系格 | 给可复算的充分 $T,L$ 和 $N=T-1$。零深度、纯直流、取整及一般实际 G 均有规定，实际最小资源在相应问题另审。 | [证明入口](../theory/B2.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b26) |
| [BP.1](../integration/I0_COVERAGE.md#bp1) | 固定实际轨道和一步带权块最大诱导范数 | $K_*=\sup_t R_t$ 可用真实行和、有限段及无穷尾认证。实际系统分别取到 $K_*=3$ 与 $K_*>3$。 | [证明入口](../theory/B_PROPAGATION_CONSTANT.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#bp1) |
| [BP.2](../integration/I0_COVERAGE.md#bp2) | 实际物理目标的同轨 Duhamel 传播、短层与增长层 | 已审 B2/B3 子域有有序充分界和短对数比较。一般非周期非守恒中间层缺带符号末槽及同域必要界。 | [证明入口](../theory/B_PROPAGATION_FORCING.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PARTIAL` · 保留开放 · [覆盖记录](../integration/I0_COVERAGE.md#bp2) |
| [BP.3](../integration/I0_COVERAGE.md#bp3) | 固定点物理门槛和全部晚层，真实非正规瞬态 | 有界 $T\beta$ 族的全深度极限，以及实际标签的 source 末槽 $O(T^{-1})$ 与 matched row 求解尾 $O((L+1)^{-1/4}+T^{-1/4})$ 均获子审。一般固定非周期系统的有效 source 门槛和深度接桥仍开放。 | [深度正文](03_DEPTH_AND_LENGTH.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PARTIAL` · [局部复核](../integration/I0_COVERAGE.md#bp3) |
| [B3.1](../integration/I0_COVERAGE.md#b31) | 固定紧致真实系统、固定 L、matched row 的实际物理末槽 | 实际 limsup 等于 Haar 理想层相位最大值。混合直流的正层必要深度只取谐波幅值。真圆见证等号处一级可无界次超标。 | [证明入口](../theory/B3.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b31) |
| [B3.2](../integration/I0_COVERAGE.md#b32) | 固定真实守恒圆、有效小除数和所述对数路径 | 同一实际误差的两侧主项为 $bq^L$，$c=93/200$ 的合法例严格扩大旧充分区。临界参数单列。 | [证明入口](../theory/B3.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b32) |
| [B3.3-paths](../integration/I0_COVERAGE.md#b33-paths) | 冻结固定层、对数、正幂、大深度全尾和 source 分界 | 一般实际度量的非保角交叉作者稿处理的是前缀均方。原题的同一真实末槽仍缺控制，短对数、正幂及长层边界保留各自已有适用域。 | [证明入口](../theory/B3.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PARTIAL` · 保留开放 · [审查记录](../integration/I0_COVERAGE.md#b33-paths) |
| [B3.3-universal](../integration/I0_COVERAGE.md#b33-universal) | 先固定紧致有限频真实系统，再任取 $T,L\to\infty$ | source 的同一常值物理见证在 $L=T-2$ 失败。非保角交叉作者稿给前缀均方结论。matched row 的一般非周期物理末槽全称仍开放。 | [证明入口](../theory/B3.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PARTIAL` · 保留开放 · [审查记录](../integration/I0_COVERAGE.md#b33-universal) |
| [B3.4](../integration/I0_COVERAGE.md#b34) | 分别要求 source 与 row 的真实必要深度 | 常值 source 有 $T-1$ 终止必要见证，非恒定作者稿给近终止界及守恒混合族的线性临界。新稿按作者证据记录，无直流路径、一般实际度量线性临界和 matched row 必要性仍开放。 | [证明入口](../theory/B_SOURCE_MATCHEDROW.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PARTIAL` · 保留开放 · [审查记录](../integration/I0_COVERAGE.md#b34) |
| [B3.5](../integration/I0_COVERAGE.md#b35) | 固定系统和预先固定物理族，原单位物理末槽 | 共同算术类给短对数路径匹配。度量和物理幅度退化两类不同。正幅正能量、无共同小除数的族在登记路径上无统一几何层率或前缀正幂率。 | [证明入口](../theory/B3.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#b35) |
| [B3.6](../integration/I0_COVERAGE.md#b36) | 同系统、同算法、同物理末槽和同路径下配对充分必要 | 固定紧致有限频在实际商角色满足 $2\gamma<b$ 的指数条带域，任意实际 $G$、全部联合深度的 matched-row 充分收敛已双审。强小除数域、同域必要率及有效 source 尾起点仍开放。 | [深度卷](03_DEPTH_AND_LENGTH.md) · [R0.1](../integration/I0_COVERAGE.md#r01)、[R0.2](../integration/I0_COVERAGE.md#r02) | `PARTIAL` · 保留开放 · [覆盖记录](../integration/I0_COVERAGE.md#b36) |

## 独立重启的有限样本与谱尾

| 原题 | 条件与指标 | 结论、反例或当前缺口 | 证明及注册依赖 | 审查与采用 |
| --- | --- | --- | --- | --- |
| [C1.X.1](../integration/I0_COVERAGE.md#c1x1) | 冻结单位盘、原公式和 $m=0,1,2$ 旧锚点 | 连续合法 $\gamma\in(0,1/3)$ 的全部域、折点和两个阈值各自唯一最小点已认证。 | [证明入口](../theory/C1_continuous_envelope.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c1x1) |
| [C1.X.2](../integration/I0_COVERAGE.md#c1x2) | 同单位盘两个均方阈值 $1/2,1/4$ | 旧连续包络首充分整数分别 $349270773,5611171495$。前一整数排除全域，达标步有实际合法 $\gamma$。 | [证明入口](../theory/C1_continuous_envelope.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c1x2) |
| [C1.X.3](../integration/I0_COVERAGE.md#c1x3) | 真实单位盘二阶算子和原物理目标 | 角频与实坐标的真实有限迹、外向积分和传播全尾证书。Jensen 一阶量只承担下界。 | [证明入口](../theory/C1_true_error_bounds.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c1x3) |
| [C1.X.4](../integration/I0_COVERAGE.md#c1x4) | 同单位盘、同阈值、同 $a_N$ | 真实首达 4、8，和新锚点充分数相同。四层资源与相邻步严格区间均已认证。 | [证明入口](../theory/C1_efficiency_gap.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c1x4) |
| [C2.1](../integration/I0_COVERAGE.md#c21) | 均匀白化球、全有限整数 $k\ge2$ 和归一化 Fock | 有理中心差分权重、消矩和显式全 Taylor 尾。实际采样仍是同一独立重启。 | [证明入口](../theory/C2_differences.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c21) |
| [C2.2](../integration/I0_COVERAGE.md#c22) | 同球与物理一次方向、全谱段 | 目标谱尾 $b_k=2ka/(2k+1)$ 与样本尾共同给合法内点负矩和真实均方率。 | [证明入口](../theory/C2_spectral_tail.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c22) |
| [C2.3-old](../integration/I0_COVERAGE.md#c23-old) | 旧 Gamma 端点 $\gamma=2a/3$ | 用二阶更强尾证明该端点全 $N$ 纯幂，有显式有限常数。 | [证明入口](../theory/C2_endpoints.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c23-old) |
| [C2.3-finite](../integration/I0_COVERAGE.md#c23-finite) | 任意固定有限 $k\ge2$ 与 $\gamma=b_k$ | 下一阶 $b_{k+1}$ 严格覆盖，每个有限端点均有全 $N$ 纯幂。 | [证明入口](../theory/C2_endpoints.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c23-finite) |
| [C2.3-limit](../integration/I0_COVERAGE.md#c23-limit) | 同域极限端点 $\gamma=a=2/(p+2)$ | 按 C3.2 的固定指数尾证明纯幂，同域 $\gamma=(1+a)/2$ 也合法。 | [证明入口](../theory/C2_endpoints.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c23-limit) |
| [C2.4](../integration/I0_COVERAGE.md#c24) | 同单位盘、旧连续基准与两个固定阈值 | 真实短步新锚点给 4 和 8 的首充分数，认证两阈值改善。充分整数比较与真实首达独立证明。 | [证明入口](../theory/C2_constants_finite_N.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c24) |
| [C2.6](../integration/I0_COVERAGE.md#c26) | 固定偶数 p、正半径均匀白化球、非零物理一次读出 | 实际 MSE 与一次径向谱 Laplace 和相对等价。全整数上下包络 $M_N^{p+1}/N$、$M_N^{p-1}\log M_N/N$ 各有匹配子序列，纯幂端点 1 不取到。 | [证明入口](../theory/C2_sharpness.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c26) |
| [C3.1](../integration/I0_COVERAGE.md#c31) | 均匀椭球正主质量、任意同支持污染、轴界与目标能量界 | 全闭支持小球界及内球节点可达，支撑闭张成整个 Fock，真实完整恢复。 | [证明入口](../theory/C3_distribution_family.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c31) |
| [C3.2](../integration/I0_COVERAGE.md#c32) | 同一闭支持，包括污染原子及几何边界 | 样本与一次目标的两种显式低谱尾给每个固定 $\gamma<1$ 的统一负矩。 | [证明入口](../theory/C3_spectral_conditions.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c32) |
| [C3.3](../integration/I0_COVERAGE.md#c33) | 同一整个族、真实独立单行重启，均方/RMS | 正谱迹与真实双侧投影给全 N 统一完整均方保证、共同参数和充分整数。 | [证明入口](../theory/C3.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c33) |
| [C3.4](../integration/I0_COVERAGE.md#c34) | 主质量、最小正轴、覆盖与能量界的退化 | 真实固定读出与同域变化族分别给障碍。确切不覆盖和合同内族一致率分开。 | [证明入口](../theory/C3_boundaries.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c34) |

## 壳覆盖及动态接桥

| 原题 | 条件与指标 | 结论、反例或当前缺口 | 证明及注册依赖 | 审查与采用 |
| --- | --- | --- | --- | --- |
| [C4.0](../integration/I0_COVERAGE.md#c40) | 历史有限、Bessel 与等差完整白化壳，静态平方缺口 | 完整径向 Gram、临界尾和严格 Carlson 条件已从原证明继承。采样子集的缺口至少为完整壳缺口。轴点与完整壳覆盖有别。 | [证明入口](../theory/C4_established_shells.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `INTEGRATED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c40) |
| [C4.1](../integration/I0_COVERAGE.md#c41) | 固定交替偏移节点 $s_j=[j+(-1)^j/4]/\rho$ 和实际一次目标 | 径向平方范数及抽取角次数一的严格接口，静态平方缺口为 $a_0G_\rho^2$。 | [证明入口](../theory/C4_radial_interface.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c41) |
| [C4.2](../integration/I0_COVERAGE.md#c42) | 同壳族的严格亚临界和超临界 | 双正弦构造给正缺口，右半平面零点密度给超临界零缺口。 | [证明入口](../theory/C4_irregular_regions.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `CLASSIFIED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c42) |
| [C4.3](../integration/I0_COVERAGE.md#c43) | 同壳族 $\rho=1/(2\pi)$ | 移去有限简单负零点并保留全部正节点，得到有限径向范数及严格正缺口。 | [证明入口](../theory/C4_critical.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `CLASSIFIED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c43) |
| [C4.4](../integration/I0_COVERAGE.md#c44) | 全部 $\rho>0$ 与非零物理一次目标 | $\rho\le1/(2\pi)$ 正静态平方缺口，严格超临界零。正区有可算下界，有限完整壳缺口给递减上侧。 | [证明入口](../theory/C4.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `CLASSIFIED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c44) |
| [C4.5](../integration/I0_COVERAGE.md#c45) | 每壳正概率、全角支持，独立单行重启 | C0 概率一事件给 $a_N$ 趋于静态平方缺口。任意确定访问的动态恢复需独立投影条件。 | [证明入口](../theory/C4_dynamic_bridge.md) · [R0.4](../integration/I0_COVERAGE.md#r04) | `PROVED` · 纳入工作稿 · [审查记录](../integration/I0_COVERAGE.md#c45) |

## I0 整合

| 原题 | 条件与指标 | 结论、反例或当前缺口 | 证明及注册依赖 | 审查与采用 |
| --- | --- | --- | --- | --- |
| [I0.1](../integration/I0_COVERAGE.md#i01) | 全注册问题、真实对象、证明、反例、依赖与采用状态 | 七卷工作稿和逐题索引已写入当前完整双审的结果。总数学合同和两位非作者的最终覆盖审查仍待达成。 | 待正式证据 · 共同冻结合同 | `PARTIAL` · 保留开放 · [覆盖记录](../integration/I0_COVERAGE.md#i01) |
| [I0.2](../integration/I0_COVERAGE.md#i02) | 已授权的冻结数学版本和规范稿同步 | 最终冻结版本与实际读回回执是当前合同所需证据。状态按账本。 | 待正式证据 · 共同冻结合同 | `NOT_STARTED` · 保留开放 · [覆盖记录](../integration/I0_COVERAGE.md#i02) |
| [I0.3](../integration/I0_COVERAGE.md#i03) | 实际运行结束或合法交接和干净读回 | 待具名机械归档交接和可打包载荷的关键复算与读回。状态按账本。 | 待正式证据 · 共同冻结合同 | `NOT_STARTED` · 保留开放 · [覆盖记录](../integration/I0_COVERAGE.md#i03) |

## 反例所否定的原断言

| 断言 | 见证及应保留的边界 |
| --- | --- |
| 旧 B-ROW-OLD-3478fa4 的逐行强迫拆式 | 非零首槽、$\ell=0$ 分别得真 $\lambda y_1$ 和旧式零。替代为 B0 的带对角式，原负结果见[历史账本](../../inputs/round2/results/01_claims.csv)。 |
| 任意合法平方包络可直接作相邻首达比较 | 合法周期二的非单调上界可在更早整数先达标。替代用同首达的运行最小值。见 [A2.4 撤回和复审](../reviews/eleventh_adversarial_audit_A2_4_running_min.md)。 |
| 绝对残差趋零蕴含相对残差趋零 | 真实衰减族在 $0<\lambda<1$ 全部有严格正相对极限，包括 $\lambda=1/2$。见 [A3.2–.3](../theory/A3_decay_and_boundary.md)。 |
| 单频所有无理角共享可见恢复率 | A2.2 对每个长度可换角，排除共同趋零。A2.3 固定系统上的否定纯 $1/N$ 用固定角和无界子序列。见[L2](02_L2_VISIBLE_RECOVERY.md)。 |
| 一步最佳带权诱导常数普遍等于 3，或该常数给真实残差必要深度 | 实际 $R_{36}>3$ 的系统否定前一句。一步诱导范数和真强迫的物理下界使用各自证据。见 [BP.1](../theory/B_PROPAGATION_CONSTANT_general_G.md)和[深度卷](03_DEPTH_AND_LENGTH.md)。 |
| source 的任意联合深度都恢复末槽 | 同一真实常值系统取 $L=T-2$ 后误差仍为 $\lvert b\rvert$，匹配行的普遍联合题独立。见 [常值见证](../checks/B3_source_necessity.md)。 |
| 开集支撑的所有重启分布共享趋零均方界 | 固定非零读出，$(1-\eta)\delta_0+\eta U$ 在每个有限 $N$ 有 $a_N\ge(1-\eta)^Na_0$。见[历史 C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)。 |
| 固定均匀白化球的实际均方达纯 $1/N$ | 同一物理一次目标有可达的上包络和严格更高的下包络，$N a_N$ 无界。见 [C2.6](../checks/C2_pointwise_radial_lower_envelope.md)。 |
| 壳的一次目标覆盖等于完整 Fock 覆盖，或自动推出任意访问的动态恢复 | 等差壳严格超临界的坐标轴例可遗漏交叉二次方向。动态正结论按独立访问与全角支持接 C0。见 [L3](04_L3_FULL_RECOVERY.md)。 |
