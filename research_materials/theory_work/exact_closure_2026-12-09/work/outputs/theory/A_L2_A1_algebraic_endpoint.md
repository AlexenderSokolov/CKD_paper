# A-L2.3｜固定 A1 根式轨道的对数峰值与临界端点

作者 @quartz。Director 提出采用 Schmidt 子空间定理并核查临界盒距的路线。本补证待两位非作者按哈希复核。原题 SHA-256：`545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。

## 对象与结论

固定 [A1 §5 的真实两频实例](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)，其频率为 $\alpha=(\sqrt2-1,2-\sqrt3)$。保持相邻状态、实际 $G$、同一 Fock 核和物理 $W_g=BG^{-1/2}\pi_1$，以及原单轨、单遍、零初值、单位 source 增益。$N$ 为已用标签数，$D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$，$V=D_0>0$。记

$$
M_N=\frac{\log N}{\log\log N},\qquad
d(Q)=\min_{0<\|h\|_\infty\le Q}\|h\cdot\alpha\|_{\mathbb R/\mathbb Z},\qquad
\lambda=\liminf_{Q\to\infty}Q^2d(Q),\quad Q\in\mathbb Z_{\ge1}.
$$

对每个 $\eta>0$，全体充分大整数 $N$ 上有 $ND_N^2/V^2\le C_\eta M_N^{4+\eta}$。存在无界递增整数列使 $ND_N^2/V^2\ge cM_N^4$，因此

$$
\limsup_{N\to\infty}\frac{\log(ND_N^2/V^2)}{\log M_N}=4.
\tag{1}
$$

精确临界上界可归约到同一固定频率的盒距：

$$
\limsup_{N\to\infty}\frac{ND_N^2}{V^2 M_N^4}\asymp\lambda^{-2},
\qquad
D_N^2=O(M_N^4/N)
\quad\Longleftrightarrow\quad
\inf_{Q\in\mathbb Z_{\ge1}}Q^2d(Q)>0.
\tag{2}
$$

第一式的两个比较常数均为固定正数，约定 $\lambda=0$ 时右侧为 $+\infty$。本补证确定上对数指数并证明临界归约。$\lambda$ 是否严格为正、固定轨道的低包络，均未判定。

## 冻结依赖

- [A1 两频实例及有效三次频距](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)，SHA-256 `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。该实例有 $\|h\cdot\alpha\|\ge7^{-3}\|h\|_\infty^{-3}$；目标分子非零，例如 $Bz_t=x_t$ 在首个非零状态上的标签非零。
- [两频真实全谱尾](A_L2_two_frequency_target_tail_remainders.md)，SHA-256 `ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301`；[逐式复核](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.json)及[对抗复核](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.json)。下文引用其式 (1)–(4)、(7)–(9)。
- Yann Bugeaud, *Distribution Modulo One and Diophantine Approximation* (2012), [Theorem E.10，书页 249、PDF 第 267 页](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=267)。只用无有限素点条件的实数版本。

## 1. Schmidt 子空间定理给出每个 $2+\epsilon$ 的固定频距

在 $\mathbb Q(\sqrt2,\sqrt3)$ 中翻转 $\sqrt2$ 或 $\sqrt3$ 的符号，各自保持另一根式不变。对一个有理线性关系减去其翻号式，依次排除两根式的系数，再排除常数项。因此 $1,\alpha_1,\alpha_2$ 在 $\mathbb Q$ 上线性无关，且均为实代数数。记 $L(x)=x_0+\alpha_1 x_1+\alpha_2 x_2$，$H(x)=\max_i|x_i|$。

对任意 $\epsilon>0$，条件 $|L(x)|<H(x)^{-2-\epsilon/2}$ 只有有限个非零整数解。为说明从「有限个子空间」到「有限个点」的步骤，取任一正维有理子空间 $U\subset\mathbb Q^3$，设 $r=\dim U$。若 $r\ge2$，从原坐标中选 $r$ 个投影坐标 $y$，使 $U\to\mathbb Q^r$ 为同构。原整数点的 $y$ 为整数，且 $\|y\|_\infty\le H(x)$。把限制在 $U$ 上的 $L$ 写成 $y$ 的实代数线性式；它非零，可选 $r-1$ 个 $y$ 坐标与其组成独立线性式。乘积的模小于

$$
H(x)^{r-1-2-\epsilon/2}\le H(x)^{-\epsilon/2}\le\|y\|_\infty^{-\epsilon/2}.
$$

以 $S=\varnothing$ 应用 Theorem E.10，解落在有限个更低维有理子空间。逐次降维；在有理直线上，$L$ 对非零方向向量的值非零，故沿直线 $|L(x)|$ 随 $H(x)$ 线性增长，只有有限个解。初始取 $U=\mathbb Q^3$ 即得所述有限性。

给定 $h\ne0$，令 $m$ 为 $h\cdot\alpha$ 的最近整数，取 $x=(-m,h_1,h_2)$。若 $Q=\|h\|_\infty$，则 $Q\le H(x)\le C Q$。充分大 $Q$ 时，$\|h\cdot\alpha\|<Q^{-2-\epsilon}$ 会推出 $|L(x)|<H(x)^{-2-\epsilon/2}$，故只有有限个这样的 $h$。其余有限高度的距离均正，于是存在 $\kappa_\epsilon>0$ 使

$$
\|h\cdot\alpha\|\ge\kappa_\epsilon\|h\|_\infty^{-2-\epsilon}\quad(h\ne0),
\qquad d(Q)\ge\kappa_\epsilon Q^{-2-\epsilon}.
\tag{3}
$$

Theorem E.10 不给上述例外子空间的有效高度界，所以这条论证不提供有效的 $\kappa_\epsilon$ 或最终时间阈值。A1 的有效三次频距继续可用。

## 2. 用实际盒距控制全整数平方尾

沿用全谱稿的完整外盘简单零点 $z_k$、谱质量 $p_k$、径向量 $\delta_k=|z_k|^2-1$ 及物理分子 $B_{\rm phys}$。先用已知的有效三次频距应用全谱估计。其式 (8) 把主谱限制在 $p_k<N^{-4/5}$、$\|k\|_\infty\le8M_N$；谱和在主谱外为 $o(V^2N^{-2})$。取 $Q_N=\lceil16M_N\rceil$，覆盖所有主谱角点的差频以及它们与五个物理支撑角点的差频。足够大 $N$ 时，主谱不含这五个索引。

原角点任意上述一对的弦距至少 $4d(Q_N)$。全谱稿式 (4) 给主谱零点位移 $O(N^{-4/5})=o(d(Q_N))$，最后一步用有效三次频距。在单位圆上归一化外盘零点后，弦距仍至少 $c\,d(Q_N)$。对给定物理极点，从它向两个方向分别按短弧排序，任一侧第 $j$ 个零点的弧距至少 $cj d(Q_N)$。外盘点到该单位圆物理点的距离至少为对应的弦距，因为 $|r e^{it}-1|^2=(r-1)^2+r|e^{it}-1|^2$，$r\ge1$。对五项分式作 Cauchy–Schwarz，再用 $\sum_{j\ge1}j^{-2}<\infty$，得到

$$
\sum_{\rm 主谱}\|B_{\rm phys}(z_k)\|^2\le C V^2 d(Q_N)^{-2}.
$$

每项权重满足 $\delta(1+\delta)^{-N}\le 1/N$：令 $t=(1+\delta)^{-1}$，该函数为 $(1-t)t^{N-1}$，在 $0\le t\le1$ 上取最大值即可。加回谱外小余量，再用全谱稿式 (2) 的真实尾等价，给出

$$
\frac{ND_N^2}{V^2}\le C d(\lceil16M_N\rceil)^{-2}\qquad(N\text{ 充分大}).
\tag{4}
$$

将 (3) 以 $\epsilon=\eta/2$ 代入即得 $4+\eta$ 的全整数上界。若 $\lambda>0$，由 $Q_N/M_N\to16$ 及 $\liminf_Q Q^2d(Q)=\lambda$，(4) 给 (2) 第一式上侧 $C'\lambda^{-2}$。$\lambda=0$ 时该上侧在扩展实数意义下成立。

## 3. 最小差频触及真实物理极点并给出反向界

在物理分子中固定一个 $v_a\ne0$，其中 $a\in\{0,\pm e_1,\pm e_2\}$。对每个整数 $Q\ge1$ 取实现 $d(Q)$ 的 $h_Q$，令 $k_Q=a+h_Q$、$K_Q=\|k_Q\|_\infty$。把 $(Q+1)^2$ 个格点 $0\le m_1,m_2\le Q$ 的相位在圆周上循环排序，取一对间距最小的相邻点。相位相异，故 $0<d(Q)\le(Q+1)^{-2}$。因此 $K_Q\to\infty$，并且 $K_Q\le Q+1$。

$|\zeta_{k_Q}-\zeta_a|$ 在 $4d(Q)$ 与 $2\pi d(Q)$ 之间。全谱稿式 (3)–(4) 给 $|z_{k_Q}-\zeta_{k_Q}|\le C p_{k_Q}=o(d(Q))$：有效三次频距可用 $\|h_Q\|_\infty\le K_Q+1$ 给出所需多项式下界。其余物理极点固定异于 $\zeta_a$，故其分式和在这一序列上有界。三角不等式给

$$
\|B_{\rm phys}(z_{k_Q})\|\ge c V\,d(Q)^{-1}
\tag{5}
$$

对充分大 $Q$ 成立；$c$ 可依赖该固定轨道的 $\|v_a\|/V>0$。

取 $N_Q=\lceil1/\delta_{k_Q}\rceil$，则 $1\le N_Q\delta_{k_Q}<1+\delta_{k_Q}$，且 $\delta_{k_Q}\to0$。全谱稿式 (3)–(4) 给 $\log N_Q\asymp K_Q\log(K_Q+1)$，故 $M_{N_Q}\asymp K_Q$，特别是 $M_{N_Q}\le C(Q+1)$。由单点 Hardy 核下界（全谱稿式 (7)）及 $(1+\delta_{k_Q})^{-N_Q}\ge e^{-2}$（充分大 $Q$），

$$
\frac{N_Q D_{N_Q}^2}{V^2}\ge c\,d(Q)^{-2},\qquad
\frac{N_Q D_{N_Q}^2}{V^2M_{N_Q}^4}\ge\frac{c'}{(Q^2d(Q))^2}.
\tag{6}
$$

$N_Q\to\infty$，可从任意无界 $Q$ 列中取子列使 $N_Q$ 严格递增。沿实现 $\lambda$ 的子列，(6) 给 (2) 第一式下侧，包括 $\lambda=0$ 时的发散。由于每个有限 $Q$ 的距离严格为正，$\lambda>0$ 当且仅当 $\inf_Q Q^2d(Q)>0$。最后，$d(Q)\le(Q+1)^{-2}$ 代入 (6) 给峰值子序列下界，与每个 $4+\eta$ 的全整数上界合得 (1)。

## 适用范围

式 (1) 是上极限；它与固定轨道全整数低包络是不同量词。式 (2) 的临界上界需要判定该根式对的统一二次盒距，(3) 对每个正 $\epsilon$ 的结论不提供这一判定。本文使用固定 A1 频率、固定 $G$ 和固定物理分子；[允许按 $N$ 选择轨道的原 $\sigma=3$ 比较族](A_L2_frozen_sigma3_all_integer_envelope.md)及[人工三次跳跃固定轨道](A_L2_sigma_gt_two_arithmetic_failover.md)的结果各自独立。
