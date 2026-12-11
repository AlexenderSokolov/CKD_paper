# S1 常数型秩一系统在固定比例前缀区间内的源残差

## 命题

固定[已审的秩一常数型有限因子系统](rank_one_finite_factor_extension_v01.md)。闭包为 $X=\mathbb T\times\mathbb Z/p$，其中 $p$ 固定，真实步进 $(\omega,s)$ 生成整个闭包，$\omega$ 为常数型。保持真实守恒 AR(2)、实际 $G$、非恒零物理读出、每前缀零初始化、单位增益和严格过去的 $T-1$ 个标签。给定固定 $c>0$、$0<\beta<1$，令 $L_T=\max(1,\lfloor c T^\beta\rfloor)$。

存在 $H>1$、$C_1>0$ 和整数 $N_0$，对每个 $N\ge N_0$ 及每个预先指定的原初相 $v\in X$，存在整数 $N<T\le\lfloor HN\rfloor$ 满足
$$
 \|r_T^{(L_T)}(v)\|_2
 \ge e^{-C_1 L_T}\left(\frac{T}{L_T}\right)^{L_T}.
\tag{1}
$$
$H,N_0$ 可依固定实际系统及 $c,\beta$，与 $v,N$ 无关。相位保持固定，区间内满足 (1) 的位置可依赖该相位。特别地，同一有限比例区间内的归一化对数误差最大值一致趋于一。

## 1. 一个相位一致的真实入口下界

选固定实物理方向使实际标量标记 $h=e^{-\|w\|^2/2} e\cdot y$ 在 $X$ 上非恒零。定义 $a_j(v)=\Lambda_j(v)(h)$。已审有限因子定理表明，每个 $v$ 至少有一个有限阶 $a_j(v)\ne0$。这些 $a_j$ 在各圆周分量连续，$X$ 紧。开集 $\{|a_j|>0\}$ 的有限子覆盖给整数 $m\ge0$ 和 $a_*>0$，使
$$
 \min_{v\in X}\max_{0\le j\le m}|a_j(v)|\ge a_*.
\tag{2}
$$
取 $m+1$ 个不同的 $\rho_i\in[1,2]$。其 Vandermonde 矩阵可逆，故固定 $C_V<\infty$ 使任意系数向量 $u$ 满足
$$
 \max_j |u_j|\le C_V\max_i \left|\sum_{j=0}^m \rho_i^j u_j\right|.
$$
令 $u_j=x^j a_j(v)$，其中 $0<x<1$，则 (2) 给 $\max_j|u_j|\ge a_*x^m$。有限因子定理的真实正轴余项在全部 $v$ 上为 $\big|R_h(v,t)-\sum_{j=0}^m t^j a_j(v)\big|\le C t^{m+1}$，此处取固定截断阶。对 $t=\rho_i x$ 代入该余项并缩小正轴阈值，得
$$
 \max_{0\le i\le m}|R_h(v,\rho_i x)|\ge c_* x^m
 \qquad(v\in X,\ 0<x\le x_*),
\tag{3}
$$
其中 $c_*=a_* /(2C_V)>0$。全部相位共用这一组缩放点。

## 2. 保留前缀质量的真实 last-crossing 界

以下使用冻结 S1-02 §§3–5，其中 $A_B(d,x)$、$B_B(d,x)$ 表示截至第 $B$ 个过去标签的无标记与真实物理标记乘积。设 $b=\min_{X^2}k>0$ 为实际 Gaussian 相对核下界。对第 $i>N$ 个 crossing 的正后缀权重 $P_i(x)$，任何 $[1,i-1]$ 的前缀子集均能接到以 $i$ 为首个强制后缀位置的无标记乘积中。因此
$$
 A_B(d,x)\ge x P_i(x)A_{i-1}(v_i,x),\qquad
 A_{i-1}(v_i,x)\ge(1+b x)^{i-1}.
\tag{4}
$$
第二式是对每个前缀子集逐项以 $b$ 控制所选边再求和。第一式不要求后缀约束对无标记前缀成立，因为 $A_B$ 包含全部子集。

选固定 $\kappa>0$，使 $2(e-1)\kappa/b\le c/8$，并置 $x_N=\kappa N^{-(1-\beta)}$。对充分大的 $N$ 和任意 $t\in[x_N,2x_N]$，有 $(e-1)Nt/b\le L_N/4$。在冻结的有符号 last-crossing 等式中把第 $N$ 槽取作分组起点，保持完整商 $B_B/(1+t)$。由冻结余项界 (6)，先固定 $N,t$，再令 $B\to\infty$，未分组项在除以 $A_B$ 后至多 $C_2 e^{-a L_N}$。这里 $C_2,a>0$ 可对全部原相位统一，因为相对核下界和标记上界统一，且 $L_B=o(B)$。

对 last-crossing 等式中已分组项使用 (4)，并用冻结物理对应式 $|C_{i-1,L_i}(v_i)|\le\|r_i^{(L_i)}(v)\|_2$。得
$$
 \frac{|R_h(v,t)|}{1+t}
 \le C_2 e^{-a L_N}
   +\sum_{i>N}(1+b t)^{-(i-1)}t^{L_i}\|r_i^{(L_i)}(v)\|_2 .
\tag{5}
$$
这一步也可先界每个有限 $B$ 的正项和再放宽至无限和。下面的远尾估计给该和收敛且与 $B$ 无关。式 (5) 始终保留原轨道的过去因子与第 $i$ 槽的实际深度。

## 3. 固定比例区间中的大残差

源递推的有限路径上界对所有原相位一致。由于 $L_i=o(i)$，存在 $C_3\ge1$，对全部充分大的 $i$ 有
$$
 \|r_i^{(L_i)}(v)\|_2\le \left(C_3\,\frac{i}{L_i}\right)^{L_i}.
\tag{6}
$$
可直接由深度 $\ell$ 的至多 $\binom{i-1}{\ell}$ 条路径、固定核及标记上界得到。对 $\ell\le L_i$，函数 $\ell\log(e i/\ell)$ 单调增加，故深度求和的 $L_i+1$ 因子可吸入固定指数基数。

记 $z_i=ti/L_i$。对足够小的 $t>0$，有 $(1+b t)^{-(i-1)}\le 2 e^{-b t i/2}$。由 $L_i\le(c+1)i^\beta$，在 $i>HN$ 和 $t\ge x_N$ 时，
$$
 z_i\ge \kappa H^{1-\beta}/(c+1).
$$
选固定 $H>1$ 足够大，使这个下界之后的全部 $z$ 都满足 $\log(C_3 z)\le b z/4$。由 (6)，(5) 在 $i>\lfloor HN\rfloor$ 的尾部至多
$$
 2\sum_{i>HN}e^{-b t i/4}
 \le C_4 t^{-1}e^{-b t HN/4}
 =O\!\left(N^{1-\beta}e^{-b\kappa HN^\beta/4}\right).
\tag{7}
$$
常数取对 $t\in[x_N,2x_N]$ 和 $v$ 一致。

假设某个 $N,v$ 的区间 $N<i\le\lfloor HN\rfloor$ 全不满足 (1)。取 $C_1=\log(2/b)+2$。对区间内所有 $i$，(5) 的第 $i$ 项至多
$$
 2 \exp\!\big[L_i(\log z_i-C_1-b z_i/2)\big]\le 2 e^{-3L_i},
$$
因为 $\sup_{z>0}(\log z-bz/2)=\log(2/b)-1$。因此这个有限段的总贡献至多 $2HN e^{-3L_N}$。结合 (5) 和 (7)，中段、远尾和原未分组项的和为 $o(x_N^m)$，且对相位和允许的 $t$ 一致。这与 (3) 在某个 $t=\rho_i x_N$ 上给出的下界矛盾。于是对所有充分大的 $N$ 和每个 $v$，区间内存在 (1) 的真实前缀。将 (1) 和 (6) 各除以 $L_T\log(T/L_T)$，得到所述相位一致的区间最大值极限。

## 边界与冻结输入

本证明沿用常数型秩一有限因子的已审定理，从固定物理标记的有限阶非零系数得到相位一致的区间下界。$T$ 仍可能依赖 $v$。原定理的算术、物理核和 source 协议均保留。

| 冻结输入 | SHA-256 |
|---|---|
| [有限因子推广的实际入口](rank_one_finite_factor_extension_v01.md) | 010119044e03c59bb2bb98b450143d2dd4dda351fbf06fc8a87859a86eace184 |
| [同版独立验收](finite_factor_scoped_acceptance_v01.json) | 478e8cf4bec7e37763a63bc9a17e69015a281ee62db11f2327c22d5da211b9e3 |
| [真实 last-crossing §§2–5](../../sources/background/04_S1_HALF_POWER.txt) | 48b2abd1f4cceeaa145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f |

作者推导完成，待同版非作者复核。
