# Q1｜位置加权差分保证实际 Bernstein 回接

作者 @cobalt。v01 给出全阶局部权重判据，待非作者同版复核。

## 命题

沿用[实际 Jacobi 归一化](../cobalt_haar_lift_smoothness_v01/README.md)。在四个实际块中固定 $(u,v)$，取 $N\ge3$、$n=2N+1$，对旧矩 $m$ 写 $s_{ab}=m_{ab}/(m^0_{u,a}m^0_{v,b})$。令 $D=N+1$，对奇偶 $u$ 定义
$$
 \zeta_u=N/2-u,\qquad \omega_u(a)=\frac{|a-\zeta_u|+\sqrt D}{D}.
$$
以各差分模板的起点作为权重位置，记
$$
 \eta_1=\max_{a,b}\frac{|\Delta_1s_{ab}|}{\omega_u(a)},\qquad
 \eta_2=\max_{a,b}\frac{|\Delta_2s_{ab}|}{\omega_v(b)},\qquad
 \eta_{12}=\max_{a,b}\frac{|\Delta_1\Delta_2s_{ab}|}{\omega_u(a)\omega_v(b)} .
$$
两种相邻回接均满足
$$
 \min_{i,j}\frac{r_{ij}}{t^0_{u,i}t^0_{v,j}}
 \ge \min_{a,b}s_{ab}
     -C(\eta_1+\eta_2)-C^2\eta_{12}. \tag{1}
$$
其中从中间格点向两侧求解的回接可取 $C=5/2$，Haar 回接可取 $C=15$。两种回接均严格保留旧矩 $E^{\mathsf T}r=m$。

如果实际物理 $x=1$ 的四块旧矩在所有充分大指定二倍奇阶上满足统一 $\min s\ge\mu>0$，且三个 $\eta$ 都趋于零，则两种回接从某一阶起均非负。由可行回接的变分界可推出原物理最小源的全大预算结论 $d_{\bar U_1}(R)\le\exp[-c\log R\log\log R]$。当 $a$ 与 $\zeta_u$ 相距 $O(\sqrt N)$ 时，$\omega_u(a)$ 有 $N^{-1/2}$ 尺度。当该距离与 $N$ 同阶时，权重有常数量级。所以同一个判据允许不同位置采用不同的差分尺度。

## 1. 一维位置加权递推

在奇偶 $u$ 的一维问题，写 $h_i=r_i/t^0_{u,i}$、$s_a=m_a/m^0_{u,a}$。旧矩约束为
$$
 \lambda_a h_a+(1-\lambda_a)h_{a+1}=s_a,\qquad
 \lambda_a=\frac{N+1/2-a-u}{D}.
$$
置 $j=\lfloor\zeta_u\rfloor+1$，则 $0\le j\le N-1$。将 $s_N=s_{N-1}$，从 $h_j^\circ=s_j$ 出发，向两侧解上述方程。这定义线性算子 $\mathcal C_u:s\mapsto h^\circ$。令 $P$ 为末项复制延拓。两侧的误差 $e_i=h_i^\circ-(Ps)_i$ 满足
$$
 e_{a+1}=-\rho_a e_a+s_a-s_{a+1}\quad(a\ge j),\qquad
 e_a=-\rho_a e_{a+1}-\rho_a(s_{a+1}-s_a)\quad(a<j),
$$
其中 $\rho_a=\min(\lambda_a,1-\lambda_a)/\max(\lambda_a,1-\lambda_a)$。写 $\tau_a=2|a-\zeta_u|/D$，则 $\rho_a=(1-\tau_a)/(1+\tau_a)$，且 $1-\rho_a\ge\tau_a$。因此
$$
 \omega_u(a)\le\tfrac12(1-\rho_a)+D^{-1/2}.
$$
设 $\eta=\max_a|s_{a+1}-s_a|/\omega_u(a)$，包括最后一条为零的差分。沿任一方向迭代，在一个给定终点的误差上，用 $\rho_a$ 的外侧乘积 $P_a$ 给每项加权。左侧误差项额外乘的 $\rho_a$ 可用 $1$ 上界。于是
$$
 |e_i|\le\eta\left(\tfrac12\sum_a P_a(1-\rho_a)
                         +D^{-1/2}\sum_a P_a\right).
$$
从中间走向终点时，$P_a$ 是位于该项之后的所有比值的乘积，故第一项的未乘系数和恰为 $1$ 减去整段乘积，至多为 $1$。连续 $\ell$ 个位于同一侧的比值乘积至多为 $\exp[-2\ell(\ell-1)/D]$，由 $\log\rho_a\le-4|a-\zeta_u|/D$ 及连续距离之和得到。于是 $\sum P_a\le 2+\sqrt{\pi D/8}\le2\sqrt D$，其中最后一步用 $D\ge4$。合并得到
$$
 \|(\mathcal C_u-P)s\|_\infty\le(5/2)\eta. \tag{2}
$$

## 2. Haar 的最高 Jacobi 修正

令 $c_i=\binom{2N+1}{2i+u}$。从 $t^0_{u,i}h_i^\circ$ 到真正 Haar 回接，加入一个交替项 $(-1)^i\kappa$，使 $\sum_i(-1)^ic_i r_i=0$。由已给出的 Beta 恒等式 $c_i t^0_{u,i}=a_N\binom Ni$ 及 $a_N2^N/(4^N t^0_{u,i})\le4$，
$$
 \frac{|\kappa|}{t^0_{u,i}}
 \le4\left|2^{-N}\sum_{\ell=0}^N(-1)^\ell\binom N\ell h_\ell^\circ\right|.
$$
该交替平均中，$h^\circ-Ps$ 的绝对贡献至多 $(5/2)\eta$。对 $Ps$ 使用 Pascal 公式，其贡献至多 $\max_a|\Delta s_a|/2$。由于 $N\ge3$ 时 $\max_a\omega_u(a)\le1$，后者至多 $\eta/2$。因此 $|\kappa|/t^0_{u,i}\le12\eta$，再加式 (2)，得到归一化 Haar 回接 $\mathcal K_u$ 的
$$
 \|(\mathcal K_u-P)s\|_\infty\le15\eta. \tag{3}
$$

## 3. 张量与物理源

对任一选择 $\mathcal L_u=\mathcal C_u$ 或 $\mathcal K_u$，令 $V_u=\mathcal L_u-P$，两个轴采用同一种构造。展开张量回接，$P\otimes P$ 项保留最小值，两个单向项分别由 $C\eta_1$、$C\eta_2$ 控制。对混合项，固定第一坐标的差分 $\Delta_1 s_{a,b}$。应用第二方向的 $V_v$ 后，这条差分幅值至多 $C\omega_u(a)\eta_{12}$。再对第一方向用同一估计，得到 $C^2\eta_{12}$。实际升阶矩通过乘回正的 $t^0_{u,i}t^0_{v,j}$ 恢复，两轴各满足一维旧矩约束，故其张量满足 $E^{\mathsf T}r=m$。这证明式 (1)。

若在实际四块的所述物理节点 $\eta_1+\eta_2+\eta_{12}\to0$，式 (1) 使 $L_N(1)=0$。在[变分界](../cobalt_feasible_bernstein_elevation_v01/README.md)中把直接项界的 $3/2$ 换成 $n$，把旧矩有符号总质量界的 $8$ 换成 $16$，即可在 $x=1$ 得到同样的 $\|p_N(1)\|\le e^{Cn}$ 指数预算。用两扇区正交合成、完整 Fock 尾与二倍阶预算延拓，得命题中的条件距离率。首个待证输入是实际归一化旧矩在位置权重下的三个全阶差分极限及正下界。$\square$

## 有限证据

在 $N=3,8,15,24,35,63$ 上，$\sqrt{N+1}$ 为整数。用有理数构造两轴回接矩阵，通过它们与 $P$ 的差的右后缀和计算加权差分算子范数。12 个阶与奇偶组合检查了两种线性映射。

运行 f8e97859 在 $x=1$ 上覆盖 20 个实际数组。按各格点和各条差分分别计算的 Haar 下界有 19 个为正，唯一未通过的是第 7 阶块 $11$，直接带符号回接的下界为 $0.39088431358302$。采用全域最大差分的下界在 20 个组合中均为负。第 63 阶四块的局部下界均至少为 $0.23543892133423$，所测三个差分上界的最大位置都在边缘。终端日志 SHA-256 为 eff53b3eed012fc147c206ab51390a0d9ba5118cbd9f36fc980adaba10be0144。

| 输入 | 实测 SHA-256 |
|---|---|
| [Haar 回接差分](../cobalt_haar_lift_smoothness_v01/README.md) | b3d8c5e4d6d37d470a836d0a61b36e5d3ae1fb6c5f5c3fae7ad9d459f8b98a8a |
| [可行回接变分界](../cobalt_feasible_bernstein_elevation_v01/README.md) | bedf995a0e3c10f26702799f35c52d67074dfe126c2f8ace3e64e0c4489b26e8 |
