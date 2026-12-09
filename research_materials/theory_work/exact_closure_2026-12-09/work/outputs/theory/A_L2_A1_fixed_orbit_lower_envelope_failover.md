# A-L2.3｜固定真实 A1 轨道：低谷的全整数下界与可达上界

原题 SHA-256：`545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。接续作者稿，新增结论待独立复核。

## 命题与状态

固定 A1 的真实两频守恒实值 AR(2)、相邻状态 $Z_t=(x_t,x_{t-1})$、实际 $G$、原指数 Fock 核及物理读出 $W_g=BG^{-1/2}\pi_1$。source 仍为零初值、单位增益、先预测再揭晓、单轨单遍，$N$ 为已经使用的标签数。记 $D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$、$V=\|W_g\Pi_S\|_{\rm HS}$。若 $V=0$，误差恒零。以下取 $V>0$，记 $Y_N=ND_N^2/V^2$、$M_N=\log N/\log\log N$。

1. **全整数下界。** 对冻结合同中任一固定参数组 $\mathcal P$，存在只依赖该组的 $c>0,N_0$，使每一条合法 $V>0$ 轨道在每个整数 $N\ge N_0$ 上满足
   $$
   Y_N\ \ge\ c\,\frac{M_N}{\log M_N}.
   \tag{1}
   $$
   证明逐条使用各自的实际物理分子，不改变轨道、初态或读出。
2. **原根式轨道。** 对 A1 §5 的固定实例 $\alpha=(\sqrt2-1,2-\sqrt3)$，仍使用原实际 $B$，有
   $$
   \frac{Y_N}{M_N/\log M_N}\longrightarrow+\infty,
   \qquad
   1\ \le\ \liminf_{N\to\infty}\frac{\log Y_N}{\log M_N}\ \le\ 2,
   \qquad
   \limsup_{N\to\infty}\frac{\log Y_N}{\log M_N}=4.
   \tag{2}
   $$
   式 (2) 的第一个断言及下极限的下侧由本文证明；低谷的可达上侧沿用并核对 cobalt 的对数时间窗界。对每个 $\epsilon>0$，每个充分大的相应时间块至少一半调和权落在 $Y_N\lesssim_\epsilon M_N^{2+\epsilon}/(\log M_N)^2$ 的整数上。§4 用原误差给出一条同时满足所有这些渐近上界的可计算整数子序列。

**证明状态：严格子定理。** 原 A1 的匹配低包络、精确下对数指数及 $O(M_N^4/N)$ 临界上界仍未判定。

**冻结依赖（实读文件 SHA-256）。**

- [A 卡 §10](../../tasks/A_L1_L2_ALL_REMAINING.md)：`a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`；[A1 §§1–2、5](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)：`f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。
- [真实全谱尾](A_L2_two_frequency_target_tail_remainders.md)式 (1)–(4)、(7)–(9)：`ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301`；[逐式](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.md)与[对抗](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.md)复核分别为 `a3eb75e62d2409df12dea2d8b05a755d7ad485f6403a2f0c2838403d7f7f974f`、`7cfdab73d7b4b4950d83a4a1203d38305393e19e15ffdf1006e953c4123caea4`。
- [cobalt 固定轨道时间窗](A_L2_fixed_orbit_log_time_valleys.md)：`67fb3506c9dc58f07ba62d59450d8f26e7eb31ff6a28d152836b9dc1120b07f4`；[A1 临界盒距](A_L2_A1_algebraic_endpoint.md)：`fe8a2560febeaabc06be238cfc7955f852eb21db692205cb6e3cc7e51aa60487`；[已有平衡质量带](../checks/A_L2_balanced_mass_lower_bound.md)：`db192c711e5a9f4a3e7c0b47ef697ff4a87c0baf4c3dc3e594a1bca955473e0a`。

下界路线是：先用真实分母背景与物理分子在同一个极点处的展开得到单原子下界；再固定给定 $N$，让一个圆周网格的分母同时决定所需谱质量和总阶壳数；最后用全谱式 (7) 合并不同壳的真实贡献。已有平衡质量带下界避开物理极点，给原 A1 的 $M_N/(\log M_N)^8$ 下界；这里直接进入非零物理极点，其径向收缩允许使用更大的 Bessel 质量。

## 1. 同一物理极点对径向量与分子的作用

沿用 $\zeta_k=e^{2\pi i k\cdot\alpha}$、$K=\|k\|_\infty$、$E=\{0,\pm\mathbf e_1,\pm\mathbf e_2\}$、$s_i=r_i^2/2$、
$$
p_k=e^{-2(s_1+s_2)}I_{|k_1|}(2s_1)I_{|k_2|}(2s_2),\qquad
B_{\rm phys}(z)=\sum_{a\in E}\frac{v_a}{1-z\bar\zeta_a},
\qquad V^2=\sum_{a\in E}\frac{\|v_a\|^2}{p_a}.
$$
取一个 $\|v_a\|^2/p_a\ge V^2/5$ 的实际非零系数。$p_a$ 有组内共同正下界，所以 $\|v_a\|/V$ 也有共同正下界。令 $z_k$ 为全谱稿的外盘零点、$\delta_k=|z_k|^2-1$，并记 $t_k=|1-\zeta_k\bar\zeta_a|$、$\tau_R=\sum_{\|\ell\|_\infty>R}p_\ell$。给任意固定 $\gamma>0,C_0>0$，在 $t_k\le C_0 K^{-\gamma}$ 的索引上，当 $K\to\infty$，
$$
\delta_k=(1+o(1))\,\frac{p_k t_k^2}{p_a^2},
\qquad
\frac{\delta_k\|B_{\rm phys}(z_k)\|^2}{V^2}
=(1+o(1))\,p_k\,\frac{\|v_a\|^2}{p_a^2V^2}.
\tag{3}
$$
这里的误差对固定参数组及上述选择的 $a$ 一致。

确切地说，全谱式 (4) 的盒内背景
$$
b_k=\sum_{\ell\in[-6K,6K]^2\cap\mathbb Z^2,\ \ell\ne k}
\frac{p_\ell}{1-\zeta_k\bar\zeta_\ell}
$$
可扣出 $\ell=a$。令 $J=\lfloor\log K\rfloor$。对 $\|\ell\|_\infty\le J,\ \ell\ne a$，共同频距给 $|\zeta_a-\zeta_\ell|\ge c(J+1)^{-\sigma}$；$t_k=o((J+1)^{-\sigma})$，故这些项合计 $O((J+1)^\sigma)$。对余下的 $\ell\ne k$，$0<\|\ell-k\|_\infty\le7K$，贡献至多 $C K^\sigma\sum_{\|\ell\|_\infty>J}p_\ell=o(1)$，最后一步用全谱式 (3) 的阶乘尾。因此 $b_k=p_a/(1-\zeta_k\bar\zeta_a)+O((J+1)^\sigma)$，相对误差趋零。代入全谱式 (4)，并用 $p_k+\tau_{6K}\to0$，得 (3) 第一式。

又有 $|z_k-\zeta_k|=O(p_k)=o(t_k)$，因为共同频距给 $t_k\ge c(K+1)^{-\sigma}$。其余物理极点与 $\zeta_a$ 有共同正分离，故其分式向量和为 $O(V)$；$a$ 项的模为 $(1+o(1))\|v_a\|/t_k$，它压过 $O(V)$。这证明 (3) 第二式。若 $N p_k t_k^2\le C_1$，则 $N\delta_k$ 有组内共同上界，$(1+\delta_k)^{-N}\ge e^{-N\delta_k}$。故对任何由这种大索引组成的集合 $\mathcal K$，全谱式 (7) 给
$$
D_N^2/V^2\ \ge\ c\sum_{k\in\mathcal K}p_k.
\tag{4}
$$
式 (4) 同时计入所选的外盘零点，不需要把其中一项当成全尾。

## 2. 给定 $N$：同一网格在多张总阶壳上命中物理极点

选符号 $\varepsilon\in\{1,-1\}$，令 $\beta=\alpha_1-\varepsilon\alpha_2$；第 $m$ 张壳的索引取 $k=(j,\varepsilon(m-j))$。$j$ 连续时，相位步长恒为 $\beta$。实数的 $\|u\|$ 表示到最近整数的距离。设 $q$ 有互素近似分子 $u$ 满足 $|\beta-u/q|\le q^{-2}$。任何 $q$ 个连续候选相位与某个平移的等距 $q$ 点网格逐点相差至多 $1/q$，故能命中任意给定角的 $3/(2q)$ 邻域（圆周按周长 1）。取该角为实际 $\zeta_a$，则命中点的弦距 $t_k\le3\pi/q$。

写 $X=M_N$。本节允许任一上述分母 $q$，只要求
$$
c_0 X^\eta\le q\le X^{1/4}
\tag{5}
$$
对某个固定 $c_0,\eta>0$ 成立。给定 $q$，目标谱质量为 $P=q^2/N$。令 $s=s_1+s_2$、$\theta=s_1/s$。第 $m$ 张壳的 Bessel 首项质量为
$$
f_m(j)=e^{-2s}\frac{s_1^j s_2^{m-j}}{j!(m-j)!}
=e^{-2s}\frac{s^m}{m!}\binom mj\theta^j(1-\theta)^{m-j};
\qquad U_m=\max_j f_m(j).
$$
Bessel 级数给 $1\le I_d(2s_i)/(s_i^d/d!)\le e^{s_i^2/(d+1)}$，因为 $d!/(d+b)!\le(d+1)^{-b}$。以下只用两个阶数均与 $m$ 同阶的候选，因此实际 $p_k/f_m(j)=1+O(1/m)$。

二项概率的最大值介于 $1/(m+1)$ 和 1。下一阶二项分布是前一阶同参数分布与 Bernoulli 分布的卷积，故最大值比介于 $\max(\theta,1-\theta)$ 和 1：上界由每项为凸组合，下界由前一阶众数及其右邻分别提供两项下界。于是
$$
-\log U_m=m\log m+O(m),\qquad
\frac{c}{m+1}\le\frac{U_{m+1}}{U_m}\le\frac{C}{m+1}.
$$
取最大 $m_*$ 使 $U_{m_*}\ge P$。由 $U_{m_*+1}<P\le U_{m_*}$ 和 $\log(1/P)=\log N-O(\log X)$，有 $m_*/X\to1$，对 (5) 的 $q$ 一致。令
$$
H=\left\lfloor \frac{m_*}{q^2\log m_*}\right\rfloor
$$
并考察 $m=m_*-H+1,\ldots,m_*$。由 (5)，$H\to\infty$、$H=o(m_*)$。逐壳质量比给 $0\le\log(U_m/P)\le C H\log m_*$，逐壳计算时包括从 $m_*$ 到 $m_*+1$ 的最后一步。

壳内取众数 $j_m=\lfloor(m+1)\theta\rfloor$，向右移动。相邻首项比为
$$
R_m(j)=\frac{f_m(j+1)}{f_m(j)}
=\frac{\theta(m-j)}{(1-\theta)(j+1)},\qquad
1-R_m(j)=\frac{j+1-(m+1)\theta}{(1-\theta)(j+1)}.
$$
冻结振幅使 $\theta$ 与两端一致分离。令 $j=j_m+b$，在 $0\le b\le C' m/q+q$ 内，分母与 $m$ 同阶，分子在 $(b,b+1]$，且 $1/2\le R_m(j)\le1$ 对大 $N$ 成立。由 $1-R\le-\log R\le2(1-R)$，累积对数减幅在走 $d$ 步时至少 $c\,d(d-1)/m$。取 $d=\lceil C'm/q\rceil$ 并使固定 $C'$ 足够大，因为 $H\log m_*\le m_*/q^2$，减幅足以覆盖 $\log(U_m/P)$。所以首个满足 $f_m(j)\le P$ 的 $j$ 距众数至多 $d$；若相等发生于众数，从众数开始。自此取 $q$ 个连续候选，每一步对数减幅以及首次过线幅度至多 $C(1/q+q/m)=O(1/q)$，其中 $q^2\le m$。跨过这段总减幅至多固定常数。由 Bessel 比较，得到各候选的实际质量
$$
c_2\,q^2/N\ \le\ p_k\ \le\ C_2\,q^2/N,
\tag{6}
$$
常数可取组内统一且与分母无关。这里两个阶数均与 $m$ 同阶，因 $d+q=o(m)$。

对每张壳，从这 $q$ 个连续候选中取命中真实 $\zeta_a$ 的一个 $k$。这些 $k$ 来自不同总阶，故互异；$K\asymp X$、$t_k\le3\pi/q$，满足 (3) 的多项式贴近假设，且 $N p_k t_k^2\le 9\pi^2 C_2$。式 (4) 因此给
$$
Y_N\ \ge\ c\,Hq^2\ \ge\ c'\,\frac{X}{\log X}.
\tag{7}
$$

**每个大 $N$ 至少有一个合法网格。** 用 $T=\lfloor X^{1/4}\rfloor$ 个等分区间对 $0,\beta,\ldots,T\beta$ 取差并约分，得互素 $u,q$、$1\le q\le T$、$|\beta-u/q|\le1/(qT)\le q^{-2}$。共同频距应用于 $(q,-\varepsilon q)$，推出 $\kappa q^{-\sigma}\le\|q\beta\|\le1/T$；故 (5) 取 $\eta=1/(4\sigma)$、适当的共同 $c_0$。这证明 (1)。

## 3. 多个网格的贡献与原实际读出

若多个分母满足 (5)，选按递增排列且相邻之比至少 $A>\sqrt{C_2/c_2}$ 的分母，则由 (6) 知其 Bessel 质量带互不相交，即便各自的总阶壳重叠，命中的索引也互异。仍用同一个物理极点和同一次式 (4)，每个分母贡献至少 $c X/\log X$。令 $H_\beta(X)$ 为区间 $[X^{1/8},X^{1/4}]$ 内可如此选出的最大收敛分母数（只计 $\beta$ 的普通连分数），则
$$
Y_N\ \ge\ c\,\bigl(1+H_\beta(M_N)\bigr)\frac{M_N}{\log M_N}.
\tag{8}
$$
这里把单网格 (7) 和多网格界取最大，再调整常数；不要求单网格与多网格的质量带互斥。

**原 A1。** 取 $\varepsilon=1$，$\beta=\sqrt2+\sqrt3-3$ 为代数无理数。对每个 $\rho>0$，有 $\|q\beta\|\ge c_\rho q^{-1-\rho}$。可直接用 [A1 临界盒距稿 §1](A_L2_A1_algebraic_endpoint.md) 所引实代数子空间定理的二维形式：对实代数独立线性式 $(q\beta-u,q)$，若 $|q\beta-u|<q^{-1-\rho}$，乘积小于 $q^{-\rho}$；取最近整数 $u$ 时高度与 $q$ 同阶，故除有限小解外可应用指数 $\rho/2$ 的乘积条件。例外落在有限条有理直线上，第一线性式在任何非零有理方向不消失，沿线增长仅容许有限解。并入有限例外即得所需常数。

连分数收敛分母满足 $q_{j+2}\ge 2q_j$、$|\beta-u_j/q_j|<1/(q_j q_{j+1})$。结合上式得 $q_{j+1}\le C_\rho q_j^{1+\rho}$。因此区间 $[X^{1/8},X^{1/4}]$ 中的收敛分母数趋于无穷：若沿无界 $X$ 列至多有 $b$ 个，则从最后一个低于 $X^{1/8}$ 的分母起，至多 $b+1$ 步便越过 $X^{1/4}$；取固定 $\rho>0$ 使 $(1+\rho)^{b+1}<2$，迭代上界得分母最多是常数乘 $X^{(1+\rho)^{b+1}/8}$，矛盾。由 $q_{j+2}\ge2q_j$，间隔固定的指标取分母便达到比例 $A$，故 $H_\beta(X)\to\infty$。这个结论不提供有效增长速度。

在 A1 的原 $x_1=(1,1)^\top,x_0=0,r_1=r_2=1$ 上，若 $\vartheta_i=2\pi\alpha_i$，实际标签第 $i$ 坐标为 $x_{n+2,i}=\sin((n+2)\vartheta_i)/\sin\vartheta_i$。由原 A1 的负指数展开，分子第 $i$ 坐标恰为
$$
 B_{{\rm phys},i}(z)=e^{-1}\frac{2\cos\vartheta_i-z}{1-2z\cos\vartheta_i+z^2}.
$$
这由求和 $\sum_{n\ge0}e^{-1}x_{n+2,i}z^n$ 得到。$v_0=0$，四个旋转极点的系数非零（$\|v_{\pm\mathbf e_i}\|=e^{-1}/(2\sin\vartheta_i)$）。可用其中一个满足 §1 选择条件的实际极点。物理分子的常值极点并未用于下界，也未替换原读出。式 (8) 给 (2) 第一式及下对数指数至少 1。

**其他固定轨道。** 式 (8) 取决于所选实际 $\alpha_1\pm\alpha_2$ 的分母。若该方向有有界相邻分母比，区间内有 $\gtrsim\log X$ 个分母；用同样的固定指标间隔取样，得该固定轨道每个大整数上 $Y_N\ge c M_N$。这在原冻结组内可实现：令 $\xi=(\sqrt{17}-1)/10$、$\alpha=(x,1-\xi-x)$，$x\in[3/10,5/12]$，两坐标均在 $[1/4,5/12]$。对 $n\ge1$ 取 $u$ 为 $n\xi$ 的最近整数，由非零整数 $|(10u+n)^2-17n^2|\ge1$ 和 $|10u+n+n\sqrt{17}|\le(2\sqrt{17}+5)n$，得 $\|n\xi\|\ge1/(140n)$。因此和频 $\beta=1-\xi$ 有有界相邻分母比，并满足对角方向的共同三次频距。

其余方向沿 $x$ 的斜率为非零整数。按 [固定三次峰值稿](A_L2_sigma_gt_two_arithmetic_failover.md) §§2–3（`176ccfb22e4c24362ab18a51451b52af87d707eda8a3ffa341f1cf40ff`）的正负配对计数，用 $\kappa_0=2/343$ 排除的总长至多 $8\kappa_0\sum_{H\ge1}H^{-2}<32/343<7/60$。故可固定一个合法 $x$，沿用该稿的块伴随实现、实际守恒 $G$、原半径 1 和实际 $BZ_t$，得到全整数 $Y_N\ge cM_N$ 的真实两频轨道。该稿原先的固定三次峰值见证具有峰值指数 6，原 A1 为 4；目前未判定这几个固定轨道的低谷指数是否不同。按 $N$ 选择成员的[族最坏率](A_L2_frozen_sigma3_all_integer_envelope.md)（`0c4a5bfad0de04d1f44d5cd702f53d7e979f7e7d545cee31903939fdcc6d7098`）有独立量词。

## 4. 可达低谷与精确低包络的首个量化缺口

核对 [cobalt 时间窗稿](A_L2_fixed_orbit_log_time_valleys.md) §§1–2：取 $\mathcal B_Q=[e^L,e^{2L}]\cap\mathbb N$、$L=Q\log Q$、$d=d_\alpha(40Q)$，其中 $d_\alpha(R)=\min_{0<\|h\|_\infty\le R}\|h\cdot\alpha\|$。并起时间块内的主谱，排序后的单物理项平方权至多 $C V^2 d^{-2}j^{-2}$，因为零点对原角的阶乘级位移一致小于共同频距。真实五项向量和只在取上界时用 Cauchy–Schwarz。针对对数时间，径向核有精确单位积分的整数版本：
$$
\sum_{N\ge1}\frac{N\delta_k(1+\delta_k)^{-N}}N=1.
$$
因此未筛时间的整块平均上界是 $O(d^{-2}/L)$。cobalt 进一步扣去前 $m=\lfloor L/128\rfloor$ 个秩的径向短窗：对秩 $j\le m$，窗外核积分至多 $2(j/m)^2$，扣除的总调和权至多 $30m$；后续秩全积分，用 $\sum_{j>m}j^{-2}\le1/m$。于是块内调和权至少一半的整数满足 $Y_N\le C d^{-2}/L^2$。全谱式 (2)、§3 给谱外平方余量 $o(V^2 N^{-2})$，其在 $\sum Y_N/N$ 中总量为 $o(e^{-L})$；移除时间窗时没有移除该时间的谱贡献。

代入已证明的 $d_\alpha(R)\ge c_\xi R^{-2-\xi}$（[A1 临界盒距稿](A_L2_A1_algebraic_endpoint.md)式 (3)），并用块内 $M_N\asymp Q$，得到命题的可达上侧。只用 A1 的有效三次频距也能得到该块半数调和权上的 $Y_N\lesssim M_N^4/(\log M_N)^2$。峰值来自全谱稿 §6 的实际物理极点下界，与临界盒距稿给出的 $M_N^{4+\epsilon}$ 全整数上界相配。

**用原 source 误差选择低谷整数。** 取 $Q_j=3^j$（$j\ge1$），块端点恰为整数 $Q_j^{Q_j}$ 和 $Q_j^{2Q_j}$；后一块的左端点大于前一块的右端点。对块内每个 $N$，用 [有限前缀能量恒等式](A_L2_MULTIFREQUENCY.md) §整数与计算输入，取 $Y_N$ 的一个长度至多 1 的有理包围区间。这里用真实的 $b_t=e^{-R^2/2}y_t$、归一化 Gram $g_{ts}=\langle\nu_t,\nu_s\rangle$ 和 $d_t=b_t-\sum_{s<t}g_{ts}d_s$，精确恒等式为 $Y_N=N(1-\sum_{t\le N}\|d_t\|^2/V^2)$。原根式轨道的递推系数、归一化 Gram 与有限物理谱和 $V^2>0$ 均可任意精度包围，有限次区间计算达到所需宽度。令 $N_j$ 为区间上端点最小的整数，平局取最小 $N$。若 $N_*$ 取得真实块最小值，则 $Y_{N_j}\le\min_{N\in\mathcal B_{Q_j}}Y_N+1$，因为 $N_*$ 对应的上端点至多 $Y_{N_*}+1$。所以同一个严格递增整数列对每个 $\epsilon>0$ 均满足 $Y_{N_j}=O_\epsilon(M_{N_j}^{2+\epsilon}/(\log M_{N_j})^2)$；选点过程无需输入子空间定理的常数。该规则是有限可计算性结论，逐块枚举没有可用的复杂度保证。

**首个量化缺口是秩与径向中心的联合分布。** 单靠角分离、$j^{-2}$ 物理权上界和每项单位径向积分，不能普遍改进 $d^{-2}/L^2$。在这些粗约束的抽象模型中，取 $j=1,\ldots,\lceil L\rceil$，置归一化权 $w_j=d^{-2}/j^2$、径向量 $\delta_j=e^{-L-j}$。对任意 $L\le\log N\le2L$，有一项满足 $|\log N-(L+j)|\le1$，于是 $N\delta_j(1+\delta_j)^{-N}\ge e^{-1}e^{-e}$，其贡献至少 $c d^{-2}/L^2$。当 $d=d_\alpha(40Q)\lesssim Q^{-2}$ 时，$\lceil L\rceil$ 个角点也可在单位圆一小弧内按 $d$ 等距排列，数量在 $O(Q^2)$ 内。此配置只证明上述粗估计的局限，不是合法 Bessel 谱反例。

要匹配真实 A1 低谷，需进一步控制同一阶乘质量带内近物理相位的覆盖，或排除与上面抽象配置同级的径向覆盖。现有多壳构造只保证每个网格 $H\asymp M_N/(q^2\log M_N)$ 个可认证的近极点命中；其总贡献量级是 $M_N/\log M_N$，乘以式 (8) 的可分离网格数。它与时间窗上界的差距仍在，亦不回答原盒距临界常数是否严格为正。
