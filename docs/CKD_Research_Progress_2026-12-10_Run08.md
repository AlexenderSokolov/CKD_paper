# 第八轮续研｜给定长度后，多少层能一直保持精度？

**最直接的结果是 source 的全尾最少层数。** 固定一条非恒定轨道和一个正容差，输入长度为 $T$ 时，从哪一层开始，往后每层都能达标？本轮用同一前缀的相邻两层消除了单层偶然抵消的影响。对每个固定系统，答案可以定位到相差有界的层数。对一大类频率，还能算出线性主项后具体的对数修正。

[八份证明和对应复核](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/README.md) · [逐项范围审计](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/scope_audit.md) · [余项表](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/remaining.json) · [两处记号更正](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/erratum.md) · [第七轮报告](CKD_Research_Progress_2026-12-10_Run07.md)

2026 年 12 月 10 日。沿用 60547ff67f63c340f4be9db13cbd7e22ab9515b2 的冻结范围。八篇数学稿件各有逐式和对抗两份同版本非作者 AI 复核，另有独立范围审计。新增结论计入对应子问题。**原题验收数仍为 53/62。**

## 1. 对象、算法与量词

固定无噪紧致有限频实二阶系统、相邻初态和实际正定度量 $G$。记
$$
z_t=(x_t,x_{t-1}),\qquad y_t=x_{t+1}=[A_1\ A_2]z_t,\quad
Q_{ts}=\mathbf1_{s\le t}\exp(z_t^\top Gz_s-z_s^\top Gz_s).
$$
长度 $T$ 时已揭晓 $T-1$ 个标签，考察预测第 $T$ 个标签的实际误差 $r_T^{(L)}$。零初始预测、单位增益。source 使用 $Q$，matched row 共用含对角元的行和 $Z_t=\sum_{s\le t}Q_{ts}$，每行除以 $Z_t$。研究对象是这两种明确的数学更新。使用训练权重的普通网络需要单独检验。

| 同一长度下要回答的问题 | 会受什么影响 | 本轮进展 |
|---|---|---|
| 规定只算 $L_T$ 层，结果怎样 | 带符号项恰在这层抵消 | source 的高幂和低幂区间扩大 |
| 最早哪层达标 | 一次偶然抵消就足够 | 本轮不从全尾公式倒推首达 |
| 从哪层起，以后每层都达标 | 要同时排除所有更深层的反弹 | source 取得误差有界的层数公式 |
| 任取 $T,L$ 同时趋向无穷会怎样 | 需要控制全部深度路径 | matched row 对任意固定度量与共振结构给出新的算术充分条件 |

```mermaid
flowchart TD
    A["固定真实轨道、初态和实际度量"] --> B["source"]
    A --> C["matched row"]
    B --> D["给定层数"]
    B --> E["此后每层都达标"]
    D --> F["高幂看末次越过，低幂看取整平台"]
    E --> G["相邻两层比较，得到全尾最少深度"]
    C --> H["一般系统的全部联合路径"]
    C --> I["固定立方系统的对数深度"]
    H --> J["有限频率近似与逆频差条件"]
    I --> K["谱分段与真实窗口误差"]
```

## 2. 同一前缀上，如何数出全尾最少层数

[完整证明](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/tail/finite_depth_v01.md) · [原压力定义](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/../Bsource_general/nonconvolution_pressure_v01.md)

定义
$$
n_T(\varepsilon)=\min\{l\ge0:\sup_{j\ge l}\|r_T^{(j)}\|\le\varepsilon\}.
$$
假设物理标签非恒零，轨道非恒定。令 $w_i=G^{1/2}z_i$。从前 $T-1$ 个槽选出一个递增子集，每选一个点就乘 $x$，相邻选点及末选点到查询点之间再乘 $\exp(-\|w_i-w_j\|^2/2)$。空集权重为 1。所有权重之和为 $A_T(x)$。记
$$
K_T(s)=\log A_T(e^s),\quad P(s)=\lim_{T\to\infty}K_T(s)/T,\quad
S(c)=\inf_s(P(s)-cs).
$$
$S(c)$ 有唯一内部零点 $c_*$。取 $P'(t_*)=c_*$，有 $t_*>0$。这里的 $t_*$ 是权重参数。用首个选点的实际标签减去固定点残差，再乘该点的高斯因子，给各个非空子集带上向量标记。带标记总和除以未标记总和的极限称为有符号入口。$k$ 表示该解析向量在 $t_*$ 的消失阶，入口非零时 $k=0$。

**为何比较相邻两层。** 从残差中减去固定点残差，忽略整体正负号，得到暂态 $g_T(l)$。正权重给出大小尺度，向量标记仍可能让某层特别小。临界区的归一化主项含 Hermite 多项式。它在根处取零，但导数非零。把同一积分的两个相邻系数相减，误差也随差分再缩小一阶。因此至少一层能看见正确尺度。

令 $s_l$ 满足 $K_T'(s_l)=l$，$z_l=(l-K_T'(t_*))/\sqrt{K_T''(t_*)}$（此处 $z_l$ 是标准化偏移）。记 $H_k$ 为概率论约定的 Hermite 多项式。临界附近的正数指标是
$$
J_l=\frac{\exp(K_T(s_l)-l s_l)}{\sqrt{2\pi K_T''(s_l)}}\,
 T^{-k/2}\big(|H_k(z_l)|+T^{-1/2}\big).
$$
在足够小的固定带 $|l/T-c_*|\le\delta$ 中，
$$
\max(\|g_T(l)\|,\|g_T(l+1)\|)\asymp J_l\asymp\sup_{j\ge l}\|g_T(j)\|.
$$
后一个比较用到正权重随深度的指数下降，允许乘上固定次数的多项式。取带内第一个 $J_l\le\varepsilon_T$ 的层数，加减一个不随 $T$ 增长的常数，就能夹住 $n_T(\varepsilon_T)$。要求 $|\log\varepsilon_T|=o(T)$ 且 $\|r_T^*\|=o(\varepsilon_T)$，这包括任意固定正容差。于是 $n_T/T\to c_*$。该结论依赖既定系统的 $k$，未给从浮点数据判定解析零点的通用程序。

当 $K_T(t_*)-TP(t_*)$ 与 $K_T'(t_*)-c_*T$ 都有界时，固定正容差还给出

| 入口 | 全尾最少层数，忽略有界加法误差 |
|---|---|
| $k=0$ | $c_*T-\log T/(2t_*)$ |
| 偶数阶 $k$ | $c_*T-(k+1)\log T/(2t_*)$ |
| 奇数阶 $k$ | $c_*T-(k+2)\log T/(2t_*)+\log\log T/t_*$ |

有限周期、逆小除数次指数增长的系统满足上述两项偏差条件。奇数阶的额外项来自 $H_k(0)=0$。表格按可能的消失阶分类，未假定每个阶都能在给定系统中实现。

## 3. 如果预先指定层数，source 什么时候会失败

固定 $c>0$，$L_T=\max(1,\lfloor cT^\beta\rfloor)$，$0<\beta<1$。物理输出非恒零时，定义
$$
\Lambda=\limsup_{T\to\infty}
\frac{\log\|r_T^{(L_T)}\|}{L_T\log(T/L_T)} .
$$
只要 $\Lambda>0$ 就有无界误差子序列，任意固定有限容差均会被反复超过。$\Lambda=1$ 达到绝对路径和允许的最高对数尺度。实际坏槽可以随调度改变。

| 对每个指定初相与分量 | 本轮保证 | 证明 |
|---|---|---|
| $1/2<\beta<1$ | $\Lambda=1$，新增 $(1/2,2/3]$ | [末次越过调度](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/crossing/last_crossing_v01.md) |
| $0<\beta<\beta_r$，$\beta_r=1/[1+(r+1)(r+2)/2]$ | $(1-2\beta)/(1-\beta)\le\Lambda\le1$ | [频率分组与取整平台](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/source/clustered_plateaus_v01.md) |
| $0<\beta<1/2$ 且满足低幂稿式 (3) 的频率间隙 | 同一正下界，允许间隙之下仍有极小频差 | [间隙条件](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/source/clustered_plateaus_v01.md) |

$r$ 是轨道闭包的连续环面维数。秩二得到 $\beta<1/7$，秩三得到 $\beta<1/11$。秩一保留旧的 $\beta<1/3$，比上表一般公式更强。有限闭包、实际等距系统等旧结论继续适用。物理输出恒零时误差恒零。

高幂证明把正权重路径按选点计数最后一次越过给定深度的时刻分组。这样保留了真实带符号残差，也绕开了从邻近层数猜测指定层数的困难。对任意 $0<\beta<1$，如果 $\Lambda<1$，则每个标量物理入口都必须在充分小的正 $x$ 上满足 $|R_h(x)|\le C\exp[-a x^{-\beta/(1-\beta)}]$。这是该路线留下的具体判据。一次零点或无穷多个孤立零点都不足以给出这种全区间上界。

## 4. matched row 怎样同时容纳实际度量和频率共振

把产生同一时间频率的字符合并，以实际活跃频率及其逆的最短组合次数计长度。$D(k)$ 是长度不超过 $k$ 的非平凡字符对应的最大逆频差，至少取 1。数字越大就越难靠有限前缀平均掉相近频率。

| 已固定的几何 | 全部 $T,L\to\infty$ 的充分条件 | $L\to\infty$ 且 $L=O((\log T)^d)$，$d>0$ 固定 |
|---|---|---|
| 任意正定 $G$，任意共振关系，允许有限分量 | $\log\log(e+D(k))=o(\sqrt{k})$ | $\log\log\log(e^e+D(k))=o(\sqrt{k})$ |
| 分离椭圆族或稿中指定的双圆耦合族 | 上式右端放宽到 $o(k)$ | 上式右端放宽到 $o(k)$ |

特别地，只要 $\log D(k)=O(k)$，在第一行就能保证全部联合路径的末槽误差趋零。允许的增长还可以更快。阈值依赖同一固定系统。缺少这个充分条件时，保留旧判据和未决状态。

[有序传播稿](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) 只对实际物理驱动做有限频率近似，式 (9) 控制积分中段。旧的深层、低频与外段估计各有分工。[满环面稿](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/frame/complex_orbit_v01.md) 利用复轨道上的高斯加权延拓给出近似误差 $Ce^{-b\sqrt K}$。[一般共振稿](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) 保留多项式关系及重数，在平移极限中证明同一误差界。两稿的应用范围重叠，计数时不重复计算系统。解析输入的具体定理、出处与使用位置见各自正文。

## 5. 固定立方频率例，误差能降多快

[精细包络证明](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/spectral/log_envelope_v01.md) · [旧谱边界与无零点证书](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/../Bspectral_edge/physical_spectral_edge_v01.md)

取 $\rho=\sqrt[3]{2}$，两频率 $2\pi(\rho^j-1)$，$j=1,2$。实际两平面的度量主块为 $2I_2$，交叉块为 $\mathrm{diag}(3/4,1/4)$。令 $E_c(T)$ 为后半段窗口 $[\lceil T/2\rceil,T]$ 上各自采用 $\lfloor c\log t\rfloor$ 层时的最大物理误差，$H_T=\log\log T/\log\log\log T$。以下对第一坐标绝对值及双输出欧氏范数均成立。
$$
 E_c(T)\le C_c(\log T)^{-1/2}\exp(-b\sqrt{H_T}),\qquad
 \limsup_T(\log T)\exp(aH_T)E_c(T)=\infty\quad(a>\tfrac12\log(9/2)).
$$
第一式对所有充分晚的窗口成立。第二式沿子序列限制可能的衰减速度。合在一起，
$$
 \frac12\le\liminf_{T\to\infty}\frac{-\log E_c(T)}{\log\log T}\le1 .
$$
核心是将谱分成倍频段。若靠近零特征值的谱质量衰减太快，逆算子作用后的函数可在旧证书的无零点区域中解析延拓，但复方向上的真实余弦标签无界，产生矛盾。第一输出的逆谱矩发散由三阶推进到所有严格大于二的阶。二阶端点与精确衰减指数仍待确定。

## 6. A 线的临界算术族

[临界族证明及几何分类](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/arithmetic/critical_primitive_v01.md) 使用 $N$ 表示已用标签数，$D_N$ 表示估计算子与真实可见投影之间的 Hilbert–Schmidt 距离，$V$ 是该投影的范数。此处 $L$ 是原 A 卡的读出范数上限。施加算术约束前，有可实现独立频率对的充要条件是
$$
 d\ge2,\quad L^2\ge d/g_+,\quad
 [d\ge4\ \text{或}\ (g_-<g_+\ \text{且}\ L^2>d/g_+)] .
$$
若频率可行内域含半径 $2^{1-m}$ 的闭方块，方块位于 $(0,1)^2$，整数 $m\ge4$，取 $\sigma=2$、$0<\kappa\le 2^{-6(52+4m)-34}$。允许两半径都固定。每个充分大的整数 $N$ 有
$$
 \sup_{V>0}D_N^2/V^2\asymp\sup D_N^2
 \asymp \frac{1}{N}\left(\frac{\log N}{\log\log N}\right)^4 .
$$
例如 $d\ge4$ 且读出下界满足时可取 $m=4$，给出 $2^{-442}$ 的充分常数，未主张它是最大值。取上确界的族成员允许随 $N$ 改变。固定根式问题仍单独保留。

## 7. 未闭合项与核验边界

| 原题 | 第一处仍缺的结论 |
|---|---|
| A-L2.3 | 固定根式的普通端点、谷底指数 $[3/2,2]$ 的精确值以及未覆盖的族常数 |
| B3.3-paths | 扣除旧域后，source 在 $\beta_r\le\beta\le1/2$ 的剩余指定初相，matched row 在判据外的指定调度 |
| B3.3-universal | 极端小除数下仍缺无条件联合尾，或同一合法固定系统的一条明确坏路径 |
| BP.2 | 未覆盖增长区的同轨道有序强迫差及声称紧性所需的物理下界 |
| B3.4 | 全尾、首达、给定层分列后，贴近固定点误差等未匹配容差与路径 |
| B3.6 | 指定立方频率例的匹配包络与其余同精度必要深度 |
| I0.1–I0.3 | 等六个数学父题完成后，对七卷作终审、最终同步与归档复算 |

本轮保留旧稿字节。交叉块证明的一个分支应读成 $P-M\le P+M$，原上界有效。满环面稿的系数平方和与模平方积分是范数平方。复算包含 350 个组合恒等式、840 个后缀上界、800 个周期系统暂态恒等式、17 个 Hermite 阶数和旧无零点证书。证明的无限量词由数学论证与审查承担。
