# 固定 A1 根式 AR(2) 的对数时间低谷引理

## 结论

固定原 A1 根式 AR(2) 的一个允许轨道及其物理读出，沿用 $D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$、$V=\|W_g\Pi_S\|_{\rm HS}$ 和 $M_N=\log N/\log\log N$。若 $V=0$，则 $D_N=0$。若 $V>0$，对任意 $\eta>0$，存在 $C_\eta<\infty$ 和整数 $L_\eta$，使得对每个整数 $L\ge L_\eta$，都存在整数 $N\in[L,L^2)$ 满足

$$
\frac{ND_N^2}{V^2}\le C_\eta\,\frac{M_N^{3+\eta}}{\log M_N}.
$$

$C_\eta,L_\eta$ 可依赖固定轨道、物理读出和 $\eta$，与 $L,N$ 无关。特别地，固定任一 $0<\eta<1$ 并在互不相交、趋于无穷的窗口中选取 $N$，得到严格递增的子序列 $N_j$，其上 $N_jD_{N_j}^2/(V^2M_{N_j}^4)\to0$。

## 已知输入与记号

沿用[两频全谱尾](A_L2_two_frequency_target_tail_remainders.md)式 (1)–(4)、(8) 的 $\zeta_k=e^{2\pi i k\cdot\alpha}$、原 Bessel 谱质量 $p_k$、完整外盘零点 $z_k$ 和 $\delta_k=|z_k|^2-1>0$。设 $E=\{0,\pm e_1,\pm e_2\}$，保持真实物理分子

$$
B_{\rm phys}(z)=\sum_{a\in E}\frac{v_a}{1-z\bar\zeta_a},
\qquad V^2=\sum_{a\in E}\frac{\|v_a\|^2}{p_a}.
$$

记 $S(N)=\sum_{\|k\|_\infty\ge K_*}\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2$，其中 $K_*$ 是全谱公式的固定阈值。对该固定轨道，全谱公式给出 $D_N^2=(1+o(1))S(N)$、$|z_k-\zeta_k|\le Cp_k$，以及主谱

$$
\mathcal J_N=\{k:p_k<N^{-4/5},\ \|k\|_\infty\le8M_N\}.
$$

充分大 $N$ 时 $\mathcal J_N$ 只含 $\|k\|_\infty\ge K_*$ 的索引，且主谱外的非负谱和为 $o(V^2N^{-2})$。

写 $d(Q)=\min_{0<\|h\|_\infty\le Q}\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}$。使用[原 A1 代数端点](A_L2_A1_algebraic_endpoint.md)式 (4) 论证中的有效三次下界 $d(Q)\ge cQ^{-3}$，以及该式之后使用的代数频距：对每个 $\epsilon>0$，存在 $c_\epsilon>0$，使所有整数 $Q\ge1$ 满足 $d(Q)\ge c_\epsilon Q^{-2-\epsilon}$。后者是 Schmidt 子空间定理的代数线性形式推论：$1,\alpha_1,\alpha_2$ 都是代数数，三次频距排除了任何有理线性关系；取最接近 $-h\cdot\alpha$ 的整数常数项，其绝对值为 $O_\alpha(\|h\|_\infty)$，即可将线性形式下界写成上述频距形式。$c_\epsilon$ 只需对固定频率和所选 $\epsilon$ 成立。

## 证明

**1. 用一个谱壳覆盖整个对数时间窗口。** 取足够大的整数 $L$，写 $T=\log L$、$R=M_{L^2}$、$Q=\lceil16R\rceil$。令

$$
\mathcal U_L=\{k:\|k\|_\infty\ge K_*,\ p_k<L^{-4/5},\ \|k\|_\infty\le8R\}.
$$

由于 $M_N$ 对充分大的 $N$ 递增，$\mathcal U_L$ 包含每个 $L\le N<L^2$ 的 $\mathcal J_N$。所有物理索引 $a\in E$ 的质量 $p_a$ 固定为正，故充分大 $L$ 时 $\mathcal U_L\cap E=\varnothing$。两不同壳内索引的差，以及壳内索引与物理索引的差，其无穷范数均不超过 $Q$。因此，对应的原角点弦距至少为 $4d(Q)$。把每个 $z_k$ 归一化到单位圆，弦位移至多 $2|z_k-\zeta_k|\le 2Cp_k$。对整个 $\mathcal U_L$，该误差一致为 $O(L^{-4/5})=o(d(Q))$，其中最后一步用 $d(Q)\ge cQ^{-3}$ 和 $Q=O(\log L)$。于是归一化后的角点彼此之间、以及它们到每个物理角点的弦距，都至少为 $c_0d(Q)$，其中 $c_0>0$ 与 $L$ 无关。

**2. 对同一谱壳累加真实分子的平方。** 固定一个物理点 $\zeta_a$，将 $\mathcal U_L$ 中归一化后的角点按相对于 $\zeta_a$ 的有向短弧分到两侧，恰在对径点的角点任选一侧。每一侧第一点到 $\zeta_a$ 的弧距以及后续相邻点的弧距差，均至少为 $c_0d(Q)$，因为各段的弧长不小于对应弦长。因此该侧第 $j$ 点的弧距至少为 $c_0j d(Q)$。弧距至多 $\pi$ 时，对应弦长至少为弧距的 $2/\pi$ 倍；又由 $|r e^{i\theta}-1|^2=(r-1)^2+r|e^{i\theta}-1|^2$，$r\ge1$，外盘点到 $\zeta_a$ 的距离不小于对应的单位圆弦长。对两侧分别使用 $\sum_{j\ge1}j^{-2}<\infty$，得到

$$
\sum_{k\in\mathcal U_L}|1-z_k\bar\zeta_a|^{-2}\le C d(Q)^{-2}.
$$

对真实向量和使用 $\|\sum_{a\in E}u_a\|^2\le |E|\sum_{a\in E}\|u_a\|^2$，再用 $\sum_{a\in E}\|v_a\|^2\le(\max_{a\in E}p_a)V^2$，得到

$$
\sum_{k\in\mathcal U_L}\|B_{\rm phys}(z_k)\|^2\le C V^2 d(Q)^{-2}.
$$

**3. 对数时间积分消去径向权重。** 在 $t\in[T,2T)$ 令 $n(t)=\lfloor e^t\rfloor$，使积分始终对应真实的整数标签数。对任意 $\delta>0$，有

$$
\begin{aligned}
\int_T^{2T} n(t)\delta(1+\delta)^{-n(t)}\,dt
&=\sum_{n=L}^{L^2-1}n\log(1+1/n)\,\delta(1+\delta)^{-n}\\
&\le\sum_{n=1}^{\infty}\delta(1+\delta)^{-n}=1.
\end{aligned}
$$

定义 $r_L=\sup_{n\ge L}n^2\sum_{k\notin\mathcal J_n} E_k(n)/V^2$，其中 $E_k(n)=\delta_k(1+\delta_k)^{-n}\|B_{\rm phys}(z_k)\|^2$，求和仅对全谱索引 $\|k\|_\infty\ge K_*$ 进行。谱外余量给出 $r_L\to0$。由谱项非负及 $\mathcal J_n\subseteq\mathcal U_L$，对所有 $t\in[T,2T)$，

$$
\frac{n(t)S(n(t))}{V^2}
\le\sum_{k\in\mathcal U_L}n(t)\delta_k(1+\delta_k)^{-n(t)}
     \frac{\|B_{\rm phys}(z_k)\|^2}{V^2}+\frac{r_L}{L}.
$$

将此式积分并除以 $T$，再用充分大 $n$ 时成立的 $D_n^2\le 2S(n)$，得到

$$
\frac1T\int_T^{2T}\frac{n(t)D_{n(t)}^2}{V^2}\,dt
\le \frac{C d(Q)^{-2}}{T}+\frac{2r_L}{L}.
$$

每个 $L\le n<L^2$ 在积分中占正长度，故至少有一个整数 $N$ 的值不超过右端。

**4. 由代数频距得到严格低谷。** 给定 $\eta>0$，取 $\epsilon=\eta/2$，则 $d(Q)^{-2}\le C_\eta R^{4+\eta}$。在整个窗口内 $M_N\asymp R$，且 $T\asymp R\log R$：由 $R=2T/\log(2T)$ 可得 $\log R\sim\log(2T)$，而 $M_L=T/\log T$ 与 $R$ 同阶。代入上一步，$2r_L/L$ 可并入 $C_\eta M_N^{3+\eta}/\log M_N$，得证。∎
