# A3.4：真实 $U=0$ 候选上的带符号缩减

**结论。** 原正权前向行在第三尺度上有两个系数严格并列，交替化后符号相反，无法从单个最大权重推出分离。利用真实 $U=0$ 消去反向尾后，可以提取带符号的主项：次主迹 $V_\infty$ 由实际前向差 $V_m-d_mV_{m-1}$ 加小余项给出；式 (D) 的差 $e^{\xi_{m+1}}D_m$ 又与 $V_\infty$ 相差一个更晚起算的余项。这两个估计适用于所有充分高的 $k$，包括并列点。尚缺真实前向差的统一严格下界，未判定共零。

## 1. 原正权行的精确并列

沿用[两级仿射消去稿](A3_expanding_two_scale_separation.md)式 (1)–(7)及[共零必要界](A3_near_one_common_zero_analytic.md)式 (A)–(D) 的符号。轨道仍为 $A_1=1+\lambda$、$A_2=-\lambda$、$G=(2\log2/5)I_2$、$Z_1=(\lambda,1)$，原标签 $y_t=\lambda^{t+1}$，原单位残差 $r_t$，绝对误差 $|r_t|$，相对误差 $|r_t|/y_t$。沿用档位 $\lambda^k<1+\lambda\le\lambda^{k+1}$。记
$$
L_s=\xi_s+\zeta_s=C(\lambda^3-\lambda)(q_s^2-1),\qquad
\delta_s=\zeta_s-\zeta_{s-1}=C(\lambda-1)(\lambda^2-1)q_s^2,\quad
d_s=e^{-\delta_s}
$$
（$\delta_s,d_s$ 用于 $s\ge2$）。固定截止 $m$，沿用 $w_s=e^{\zeta_s-\zeta_{m-1}}V_s$。

原前向行写成
$$
\sum_{s=1}^t(-1)^{t-s}e^{-\Delta_{ts}}u_s=(-1)^{t-1}f_t ,
$$
其中 $\Delta_{tt}=\Delta_{t,t-1}=0$。代入 $u_s=e^{-L_s+\zeta_{m-1}}w_s$，该行的正权指数（略去共同因子）为
$$
\Delta_{ts}+L_s
=C\!\left[q_t^2-(1+\lambda)q_tq_s+\lambda^3q_s^2-(\lambda^3-\lambda)\right].
$$
配方后，依赖 $s$ 的部分恰是 $C\lambda^3(q_s-Q_t)^2$，其中 $Q_t=(1+\lambda)q_t/(2\lambda^3)=(q_{t-2}+q_{t-3})/2$。对 $t\ge4$，$q_s$ 严格递增，$t-2,t-3$ 是距离 $Q_t$ 最近且同距的两槽，其他槽严格更远。除以这两个最大正权后，前向行的最大权重贡献恰为 $w_{t-2}-w_{t-3}$。这个并列对所有 $\lambda>1$ 都成立，与滞后档的端点无关；增大截止不会把这两个权重分开。要取得定号，必须比较实际前向值。

## 2. 在 $U=0$ 上提取反向尾的带符号主项

设 $0<h=\log\lambda\le1/10$、$m\ge3$，且原稿的截止条件 $\eta,\kappa\le1/4$ 成立。只在这一节取真实 $U=0$。记
$$
N_m=\frac{\max_{1\le s\le m}|V_s|+F_{m+1}}{1-\kappa_{m+1}},\qquad
\theta_b=e^{-2h\delta_b},\qquad
\varepsilon_b=10(b+2)\theta_b.
$$
由第二尺度差分的累加收缩式，$\sup_{s\ge1}|V_s|\le N_m$：从 $V_m$ 起累加，绝对源项总和为 $F_{m+1}$，非主线性项的绝对行和总计至多 $\kappa_{m+1}$，并把固定前缀纳入上确界。真实 $U=0$ 尾是此收缩解。

对任一 $b\ge m$，若 $\theta_b\le1/2$，则
$$
\left|\sum_{j\ge b+1}(V_j-V_{j-1})+d_bV_{b-1}\right|
\le F_{b+1}+\varepsilon_b d_b N_m. \tag{1}
$$
此处提取的是整个差分尾中带负号的项，保留其实际系数与实际前向值。

**证明。** 原稿式 (1) 在 $U=0$ 时乘以 $e^{\xi_j}$，移去 $(n,s)=(j+1,j-1)$ 的主项后，得到
$$
V_j-V_{j-1}
=e^{\xi_j}g_j+
\sum_{\substack{n>j,\ s\le n-2\\(n,s)\ne(j+1,j-1)}}
 (-1)^{n-s}e^{-B_{jns}}V_s,\qquad
B_{jns}=\Delta_{ns}+\xi_s-\xi_j .
$$
$(n,s)=(j+1,j-2)$ 的符号为负，而且
$B_{j,j+1,j-2}=C\lambda(q_j-q_{j-2})(q_j-\lambda q_{j-2})=\delta_{j-1}$。
同行中，$n=j+1,\ s\le j-3$ 时，第一个因子 $q_j-q_s$ 随 $s$ 减小而增大；第二个因子相对 $s=j-2$ 时至少增加至 $1+\lambda^{-1}$ 倍。因此 $B_{j,j+1,s}\ge(1+\lambda^{-1})\delta_{j-1}\ge\lambda^3\delta_{j-1}$，最后一步用 $\lambda<9/8$。

对于 $n\ge j+2$，把 $B_{jns}$ 看作 $q_s$ 的凸二次式，二次系数为 $C\lambda^2$，顶点为 $(1+\lambda)q_n/(2\lambda^2)>q_{n-2}$。它在允许的 $q_s\le q_{n-2}$ 上递减，故
$$
B_{jns}\ge B_{j,n,n-2}\ge\Delta_{n,n-2}
=\lambda^3\lambda^{2(n-j-2)}\delta_{j-1}.
$$
第二个不等式用 $n-2\ge j$，使 $\xi_{n-2}-\xi_j\ge0$。

令 $i=b+1$，$\theta=\theta_b$。从整尾去掉 $(j,n,s)=(i,i+1,i-2)$ 以后，其余权重除以 $d_b$ 的总和不超过
$$
\sum_{\ell\ge1}\theta^\ell
+\theta\sum_{\ell\ge0}(i+\ell-3)\theta^\ell
+\theta\sum_{\ell\ge0}(\ell+1)(i+\ell)\theta^\ell
\ \le\ 10(b+2)\theta .
$$
第一项数更晚各行的负号近槽；第二项数 $n=j+1,\ s\le j-3$；第三项对固定 $n=i+2+\ell$ 数 $i\le j\le n-2$ 和 $1\le s\le n-2$。逐项用 $\lambda^{2\ell}\ge1+2h\ell$、$\lambda^3-1\ge2h$；末式用 $\theta\le1/2$ 和几何级数。各行源项绝对值之和至多 $F_{b+1}$。乘回 $d_b$ 和 $N_m$ 即得 (1)。

## 3. 直接比较式 (D)

定义仅含实际前向相邻值的
$$
X_m=V_m-d_mV_{m-1},\qquad
R_b=F_{b+1}+\varepsilon_b d_b N_m\quad (b=m,m+1).
$$
两次应用 (1)，分别从 $m+1$ 和 $m+2$ 起算，给出
$$
|V_\infty-X_m|\le R_m,\qquad
|V_\infty-e^{\xi_{m+1}}D_m|\le R_{m+1}. \tag{2}
$$
第一式用差分和等于 $V_\infty-V_m$。第二式用 $e^{\xi_{m+1}}D_m=V_{m+1}-d_{m+1}V_m$：式 (D) 的倾斜项精确扣掉了从 $m+2$ 起算的尾和中最大的负号项。因此 $|X_m|>R_m$ 即严格排除共零，且 $V_\infty$ 与 $X_m$ 同号。

若要求直接使原式 (D) 成立，写
$$
\mathcal B_m=e^{-(\zeta_{m+1}-\zeta_{m-1})}
\left[J_{m+1}+K_{m+1}^{[3]}\frac{P_m+B_m}{1-T_m}\right],
$$
其中括号内各量仍取自原式 (D)，在同一截止且 $T_m<1$。由 (2)，一个仅比较实际前向差与显式上界的充分条件是
$$
|X_m|>R_m+R_{m+1}+\mathcal B_m. \tag{3}
$$
式 (3) 保证 $e^{\xi_{m+1}}|D_m|>\mathcal B_m$，等价于所需的 (D)。式 (2) 也给出 $|X_m|\le R_m$ 时的可核查限制；该限制本身不判定 $V_\infty$ 是否为零。

## 4. 统一范围与剩余缺口

给定固定 $p>0$，取首个 $m\ge3$ 满足 $2h\delta_m\ge(p+3)\log(1/h)$。因为 $C$ 有正上下界，$\lambda-1$、$\lambda^2-1$ 与 $h$ 同阶，且 $\delta_{m+1}=\lambda^2\delta_m$，最小性给出 $q_m^2$ 与 $h^{-3}\log(1/h)$ 同阶，故 $m=O(h^{-1}\log(1/h))$。此时 $\varepsilon_m,\varepsilon_{m+1}=o(h^p)$。原稿式 (6) 及共零必要界的第三尺度行和估计适用于这一更晚截止；其中 $h^2q_m^2/24$ 与 $h^{-1}\log(1/h)$ 同阶，故 $\eta,\kappa\le1/4$ 且 $T_m<1$ 对充分小的 $h$ 成立。

此外，对 $b=m,m+1$，原稿式 (7) 的和从 $n=b+2$ 开始，相邻项比至多 $2\lambda\exp[-(\log2)(\lambda^2-1)q_{b+2}^2/5]$，充分小的 $h$ 时低于 $1/2$。因 $\delta_b=O(h^2q_b^2)$，除以 $d_b$ 后仍有 $F_{b+1}/d_b=o(h^p)$：首项乘上 $e^{\delta_b}$ 后的指数至多 $-(\log2)q_{b+2}^2/10$，足以压过标签 $y_{b+2}=\lambda^4q_b$ 和任何固定的 $h$ 负幂。这些界只依赖 $h$，适用于所有充分高的 $k$ 及其并列点。

**第一个未证比较**是：对所有这些真实 $U(\lambda)=0$ 候选，证明 $|V_m-d_mV_{m-1}|>R_m$，或取得足以满足 (3) 的更强下界。现有余项估计控制的是给定前缀的尾误差；正权前向行的严格并列仍允许两个实际槽抵消，也没有给出 $V_{m-1}$ 相对于 $N_m$ 的下界。因此这里得到的是带符号的统一缩减，尚未得到全档分离或真实反例。
