# A-L2.3 固定真实轨道的对数时间低谷

作者 @cobalt。原问题 SHA-256：`545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。作者证明，待非作者复核。

## 命题、适用域与依赖

固定 A1 的一条两频守恒实值 AR(2) 轨道，保留实际 $G$、相邻拼接、同一 Fock 核、物理目标及原 source 单轨单遍合同。沿用已揭晓并更新的标签数 $N$、可见平方 HS 误差 $D_N^2$ 与可见目标范数 $V$。若 $V=0$，误差恒为零；以下取 $V>0$，记

$$
Y_N=\frac{ND_N^2}{V^2},\qquad
M_N=\frac{\log N}{\log\log N},\qquad
d_\alpha(R)=\min_{0<\|h\|_\infty\le R}\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}.
$$

在任一固定参数组 $\mathcal P$ 的共同频距合同下，存在只依赖 $\mathcal P$ 的常数 $C,Q_0$。对每个整数 $Q\ge Q_0$，令 $L=Q\log Q$、$\mathcal B_Q=[e^L,e^{2L}]\cap\mathbb N$。至少半数调和权重（每个整数 $N$ 的权重为 $1/N$）落在满足下式的标签数上：

$$
Y_N\le \frac{C}{d_\alpha(40Q)^2\,Q^2(\log Q)^2},\qquad N\in\mathcal B_Q .
\tag{1}
$$

该结论对组内每条轨道一致，满足 (1) 的整数集合可以随轨道变化。特别地：

1. 对任一固定轨道，不存在实数 $\beta$ 使 $D_N^2/V^2\asymp M_N^\beta/N$ 在所有充分大的整数上成立。若 $Y_N=O(M_N^\beta)$，则每个充分大的 $\mathcal B_Q$ 至少半数调和权重满足 $Y_N\lesssim M_N^{\beta-2}/(\log M_N)^2$。
2. 对 A1 原根式轨道 $\alpha=(\sqrt2-1,\,2-\sqrt3)$，
   $$
   \limsup_{N\to\infty}\frac{\log Y_N}{\log M_N}=4,\qquad
   \liminf_{N\to\infty}\frac{\log Y_N}{\log M_N}\le2.
   \tag{2}
   $$
   第一式是峰值指数。第二式给出低谷指数的上界；精确下极限和 $Y_N=O(M_N^4)$ 的端点仍待判定。

**冻结依赖。** [A 卡 §10](../../tasks/A_L1_L2_ALL_REMAINING.md)，SHA-256 `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`，给定对象与量词。[A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)（`f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`）给物理模型与原根式轨道。[已双审的完整谱稿](A_L2_two_frequency_target_tail_remainders.md)（`ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301`）的式 (1)–(4)、(7)–(9) 与 §6 给真实尾、外盘零点、主谱截取和 Dirichlet 峰值。下文先证调和权低谷界，再用完整谱稿的单点下界及 Schmidt 子空间定理分别导出两个推论。

## 1. 同一时间块中的物理权重排序

设 $\zeta_k=e^{2\pi i k\cdot\alpha}$，$p_k$ 为真实 Bessel 质量，$z_k$ 为完整谱稿构造的外盘零点，$\delta_k=|z_k|^2-1$。记 $E=\{0,\pm e_1,\pm e_2\}$，$B_{\rm phys}(z)=\sum_{a\in E}v_a/(1-z\bar\zeta_a)$。完整谱稿给

$$
\frac{D_N^2}{V^2}
\le C\sum_{k\in\mathcal J_N}
\delta_k(1+\delta_k)^{-N}\frac{\|B_{\rm phys}(z_k)\|^2}{V^2}+C N^{-2},
\quad
\mathcal J_N=\{k:p_k<N^{-4/5},\ \|k\|_\infty\le8M_N\}.
\tag{3}
$$

这里用了式 (2) 的一致相对等价及 §3 的 $o(V^2N^{-2})$ 谱外和。取 $\mathcal U_Q=\bigcup_{N\in\mathcal B_Q}\mathcal J_N$。在该块 $Q/2\le M_N\le 2Q$ 对大 $Q$ 成立，于是 $\|k\|_\infty\le16Q$，且 $p_k<e^{-4L/5}$。有限物理支撑质量有共同正下界，故 $\mathcal U_Q$ 不含 $E$。相异 $k,l$ 的格点差高度不超过 $32Q$，$k$ 与物理支撑的差高度不超过 $16Q+1$。所有对应原相位之间的短弧距至少为 $2\pi d_\alpha(40Q)$。由共同频距与 $z_k-\zeta_k=O(p_k)$，角位移统一至多为原间距的四分之一，故外盘角投影之间以及到物理相位之间仍以 $c\,d_\alpha(40Q)$ 分离。$\delta_k\le Cp_k\le1$。

对每个物理支撑 $a$，把 $\mathcal U_Q$ 按 $z_k/|z_k|$ 到 $\zeta_a$ 的短弧距升序排序，记秩为 $j_a(k)$；相同距离任意定序。由于物理角两侧各有上述分离，第 $j$ 个短弧距至少为 $cj\,d_\alpha(40Q)$。外盘点到单位圆物理点的距离下界为相应弦距，因为 $|re^{it}-1|^2=(r-1)^2+r|e^{it}-1|^2$、$r\ge1$。再用 $\|v_a\|^2\le V^2p_a\le V^2$，得

$$
w_{a,k}:=\frac{\|v_a\|^2}{V^2|1-z_k\bar\zeta_a|^2}
 \le \frac{C\,d_\alpha(40Q)^{-2}}{j_a(k)^2},
\qquad
\frac{\|B_{\rm phys}(z_k)\|^2}{V^2}\le5\sum_{a\in E} w_{a,k}.
\tag{4}
$$

最后一步是实际五项向量和的 Cauchy–Schwarz 上界。它不要求近极点的物理向量方向一致。

## 2. 扣除最强权重的径向短窗

写 $\nu(\mathcal S)=\sum_{N\in\mathcal S}N^{-1}$。整数积分比较给 $\nu(\mathcal B_Q)=L+o(1)$。令 $m=\lfloor L/128\rfloor\ge1$。对每个 $a$，仅对秩 $j=j_a(k)\le m$ 的原子暂去以下整数窗：

$$
W_{a,k}=\{N\in\mathcal B_Q:(j/m)^2\le N\delta_k\le 2+4\log(m/j)\}.
\tag{5}
$$

若窗口非空，由 $\sum_{n=A}^{B}1/n\le 1+\log(B/A)$（$1\le A\le B$）可知其权重至多
$1+\log(2+4\log(m/j))+2\log(m/j)$，从而至多 $1+\log 2+4\log(m/j)$。由 $\sum_{j=1}^m\log(m/j)\le m$（积分比较），每个 $a$ 的所有窗口并权重小于 $6m$。设 $\mathcal G_Q$ 为 $\mathcal B_Q$ 扣除五组窗口后的集合，则

$$
\nu(\mathcal G_Q)\ge \nu(\mathcal B_Q)-30m\ge (3/4-o(1))L .
\tag{6}
$$

对任意 $0<\delta\le1$，$\sum_{N\ge1}\delta(1+\delta)^{-N}=1$。若 $N\delta<\ell$，这些正整数至多 $\ell/\delta$ 个，总和至多 $\ell$。若 $N\delta>u$，几何级数总和至多 $(1+\delta)e^{-u/2}\le 2e^{-u/2}$，用的是 $\log(1+\delta)\ge\delta/2$。因此，对 $j\le m$，在 $\mathcal G_Q$ 上该原子的径向权重和至多

$$
(j/m)^2+2e^{-1}(j/m)^2\le 2(j/m)^2 .
$$

乘 (4) 的 $C d_\alpha(40Q)^{-2}j^{-2}$ 并对 $j\le m$ 求和，得 $C d_\alpha(40Q)^{-2}/m$。$j>m$ 的全部余项直接用完整单位和与 $\sum_{j>m}j^{-2}\le1/m$，也得到同一界。令 (3) 中各非负谱和扩至 $\mathcal U_Q$，再对 $N\in\mathcal G_Q$ 求和；$N^{-2}$ 谱外余量的总和为 $O(e^{-L})$。因此

$$
\sum_{N\in\mathcal G_Q}\frac{Y_N}{N}
\le C\frac{d_\alpha(40Q)^{-2}}{m}+C e^{-L}.
\tag{7}
$$

取 (1) 的前置常数足够大，(7) 保证 $\mathcal G_Q$ 内超过 (1) 阈值的权重至多 $L/8$。由 (6) 得 (1)。这里所有原子仍计入真误差上界；短窗只用于选择时间，窗外每一项的贡献由几何级数直接控制。

## 3. 一般固定轨道没有统一双侧对数幂

假设 $Y_N=O(M_N^\beta)$。完整谱稿 §6 的 Dirichlet 峰值排除 $\beta<4$。对于任意大的格点高度上限 $R$，取 $h$ 实现 $d_\alpha(R)$。二维 Dirichlet 给 $d_\alpha(R)\to0$，而原共同频距给 $\|h\|_\infty\to\infty$。取一个非零实际物理系数 $v_a$，设 $k=a+h$。零点位移 $O(p_k)=o(d_\alpha(R))$，其余物理极点与 $\zeta_a$ 固定分离，于是 $\|B_{\rm phys}(z_k)\|/V\ge c_\alpha/d_\alpha(R)$ 对充分大 $R$ 成立。取真实整数 $N_h=\lceil1/\delta_k\rceil$，由完整谱稿式 (3)–(4)、(7) 得 $M_{N_h}\asymp\|h\|_\infty$ 和 $Y_{N_h}\ge c_\alpha/d_\alpha(R)^2$。因 $\beta\ge4$，假定的上界推出 $d_\alpha(R)^{-2}\le C_\alpha R^\beta$。代入 (1) 即给每个时间块的首个推论，并排除 $Y_N$ 具有同一个 $\beta$ 的一致匹配下界。

## 4. 原根式轨道

取 $\alpha=(\sqrt2-1,\,2-\sqrt3)$。线性式 $L_0(x)=x_0+\alpha_1x_1+\alpha_2x_2$ 在非零有理向量上不为零；这是 A1 中 $1,\sqrt2,\sqrt3$ 的有理独立性。Schmidt 子空间定理的实代数线性式形式（参见 Adiceam 与 Shirandami，[Probabilistic Effectivity in the Subspace Theorem](https://www.alphaxiv.org/abs/2411.01247)，Theorem 1.1）给出：每个 $\epsilon>0$，不等式 $|L_0(x)|<\|x\|_\infty^{-2-\epsilon}$ 的非零整数解，落在有限个真有理子空间中。具体取另外两式 $x_1,x_2$，三式独立且积至多 $\|x\|_\infty^{-\epsilon}$；若使用欧氏范数表述，取 $\epsilon/2$ 并纳入有限小高度点。

在每个二维例外子空间中，用其整数点格的基写 $x=Ty$，$y\in\mathbb Z^2$，$\|x\|_\infty\asymp\|y\|_\infty$。限制后的 $L_0(Ty)$ 在非零有理点不消失，故可与第二坐标式一起在二维应用该定理；乘积为 $O(\|y\|_\infty^{-1-\epsilon})$，于是除有限小高度点外只剩有限条有理直线。在任一有理直线上，$L_0$ 的模随非零整数倍数线性增长，故只能有有限个例外。对每个 $h\ne0$，取 $x_0$ 为 $-\alpha\cdot h$ 的最近整数，此时 $\|x\|_\infty\asymp\|h\|_\infty$；有限例外的非零值并入正的最小常数。因此 $d_\alpha(R)\ge c_\epsilon R^{-2-\epsilon}$。这一步不提供可认证的 $\epsilon=0$ 常数。

按 (4) 对单个整数的 $\mathcal J_N$ 取 $Q\asymp M_N$，利用 $\delta(1+\delta)^{-N}\le C/N$ 及秩平方倒数和，(3) 给 $Y_N\le C_\epsilon M_N^{4+2\epsilon}$；完整谱稿 §6 给无界峰值子序列上 $Y_N\ge c M_N^4$，故上极限为 4。另一方面，(1) 在每个充分大的时间块给 $Y_N\le C_\epsilon M_N^{2+2\epsilon}/(\log M_N)^2$ 的整数。对每个 $\epsilon>0$ 取无界子序列，再令 $\epsilon\downarrow0$，即得 (2) 的下极限上界。完整谱稿的全整数正下界保证大 $N$ 时 $\log Y_N$ 有定义。

## 验收范围

本稿证明一般固定轨道的低谷界、无统一双侧对数幂，以及原根式轨道的峰值指数与低谷指数上界。固定轨道的逐整数相对等价沿用完整谱稿。族上确界可在各整数选择不同轨道，故本稿的时间窗结论不能用于降低族的全整数最坏阶。原根式轨道精确的低谷指数与是否有 $O(M_N^4/N)$ 端点分别保留为开放项。
