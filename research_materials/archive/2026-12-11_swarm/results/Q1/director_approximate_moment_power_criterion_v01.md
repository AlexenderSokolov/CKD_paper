# Q1 近似 Bernstein 矩的全预算正幂判据

固定原立方双频、实际混合核、真实物理读出、Haar 概率和未归一物理预算权重。采用[四个实际反射块](director_four_parity_gram_v02.md)及真实源节点 $x=1$。令 $n=2N+1$。在块 $(u,v)$ 中，$M_N^{uv}$ 是实际 Bernstein Gram 系数矩阵，$v_N(1)$ 是共同实际右端，$q_N^{uv}=(M_N^{uv})^{-1}v_N(1)$。未归一 Bernstein 基的常数系数为 $b_{N,ij}=\binom Ni\binom Nj$。对四块任意实试验矩 $r=(r^{uv})$ 写
$$
 T_N(r)=\max_{u,v}\sum_{i,j}b_{N,ij}|r^{uv}_{ij}|,\qquad
 \eta_N(r)=\max_{u,v}\|r^{uv}-q_N^{uv}\|_{M_N^{uv}}.
 \tag{1}
$$
其中 $\|x\|_M^2=x^{\mathsf T}Mx$，$\eta_N$ 直接度量实际头部 Fock 误差。

## 命题

在同一个实际系统中，以下条件等价。

1. 存在 $\gamma>0$，对所有充分大的实预算 $R$ 有 $d_{\bar U_1}(R)\le C R^{-\gamma}$。
2. 存在 $A,\delta>0$，在每个充分大奇阶 $n=2N+1$，均可给出四块试验矩 $r_N$，使
   $$
     T_N(r_N)\le e^{A n},\qquad \eta_N(r_N)\le e^{-\delta n}.
     \tag{2}
   $$
3. 式 (2) 在某个共同无界阶序列上成立，且相邻奇阶的比有共同上界。

第二项可由第一项反向构造，第三项足以推出第一项。试验矩允许任意符号，其 Gram 误差允许非零。命题将实际正幂率化为有限 Gram 能量范数和带权总变差的可行性问题。式 (2) 对实际四块的成立性仍待证明。

## 1. Fock 头部的精确能量

保持原实际闭特征空间 $\mathcal F$。写 $E h=\int\Phi(w)h\,dm_{\rm Haar}$、$E_{\le n}=\Pi_{\le n}E$。原 Fock 源为 $U'=\int B\,\partial_a\Phi\,dm_{\rm Haar}$，实际最小源为 $\bar U_1=e^{-4}\Pi_{\mathcal F}U'$，且 $P^*g=e^{-4}E(e^4bg)$。

分别在四块中，用真实权重 $\nu_u\otimes\nu_v$ 重造唯一的双次数至多 $N$ 的多项式 $p_N(r^{uv})$，使其 Bernstein 矩等于 $r^{uv}$。存在唯一性来自 Bernstein 基张成和实际权重的正内积。令 $H_N(r)$ 为这些多项式按原反射相位系数组合的 Haar 密度。四块读出系数记为 $\gamma_{uv}$，依次为
$\cos\alpha_1,-\cos\alpha_1,-\sin\alpha_1,-\sin\alpha_1$，顺序 $00,11,10,01$。四个系数固定且都非零。区别两种范数时用 $\|\,\cdot\,\|_2$ 表示 Haar 密度范数，保留 $\mathcal H$ 为原实际预算空间。

同块 $2k+1$ 次的 Fock 坐标由矩 $E_{N,k}^{\mathsf T}r^{uv}$ 乘实际单项式的平方根权重给出。平方系数按原边际指数归组即为 $D_k^{uv}$，且
$M_N^{uv}=\sum_{k=0}^N E_{N,k}D_k^{uv}E_{N,k}^{\mathsf T}$。
不同反射块的 Fock 坐标互不重叠。因此
$$
 \|E_{\le n}(H_N(r)-H_N(q_N))\|^2
  =\sum_{u,v}\gamma_{uv}^2\|r^{uv}-q_N^{uv}\|_{M_N^{uv}}^2
  \le2\eta_N(r)^2 .
 \tag{3}
$$
原实际全阶 Gram 方程给 $U'_{\le n}-E_{\le n}H_N(q_N)\perp\mathcal F$，因为这个头部差的实际轨道评价为零。它同时与 $E_{\le n}$ 在原奇 Fourier 球上的有限维值域正交，所以 $E_{\le n}H_N(q_N)$ 是 $U'_{\le n}$ 在该值域的正交投影。这两个正交关系使用的是同一个实际有限解。

[已审矩反演](jacobi_uniform_source_independent_review_v01.md)给
$\|p_N(r^{uv})\|_{\nu_u\otimes\nu_v}\le2(N+1)16^N\|r^{uv}\|_{\ell^2}$。
因 $b_{N,ij}\ge1$ 及原物理权重有正上下界，存在固定 $C$ 使
$$
  \|e^{-4}H_N(r)/b\|_{\mathcal H}\le C\|H_N(r)\|_2\le e^{Cn}T_N(r).
  \tag{4}
$$
同时原导数源和原合成算子的完整尾满足
$$
 \|U'_{>n}\|\le\frac{e^{Cn}}{\sqrt{n!}},\qquad
 \|E_{>n}h\|\le\frac{e^{Cn}}{\sqrt{n!}}\|h\|_2 .
 \tag{5}
$$
这些上界来自实际 $11/2$ 的半径平方及原阶乘级数求和，常数可吸收导数因子及初始有限阶。将原精确头部差投影消除，再代入 (3)–(5)，得
$$
 d_{\bar U_1}\big(e^{Cn} T_N(r)\big)
 \le C\eta_N(r)+\frac{e^{Cn}}{\sqrt{n!}}\big(1+T_N(r)\big).
 \tag{6}
$$
常数可以统一增大。此处 $\eta_N$ 直接计入真实残差，无需通过有限逆范数换算。

## 2. 从有限 Gram 误差到所有大预算

假设 (2) 在指定序列 $n_j$ 上成立。式 (6) 给预算包络 $R_j=e^{B n_j}$ 及残差 $e^{-d n_j}$，其中 $B>0$ 固定、$0<d<\delta$，从充分大的 $j$ 起成立。阶乘尾吸收 $e^{(C+A)n_j}$。给任何充分大的 $R$，取 $R_j\le R<R_{j+1}$。若 $n_{j+1}\le K n_j$，则 $n_j\ge \log R/(B K)$，所以 $d_{\bar U_1}(R)\le R^{-d/(BK)}$。这证明第三项推出第一项；第二项显然蕴含第三项。

## 3. 从真实正幂逼近构造近似有限矩

令 $\mathcal W_n=\operatorname{Ran}(E_{\le n}|_{\mathcal V_n})$，其中 $\mathcal V_n$ 是原次数至多 $n$ 的奇 Fourier 球，按实际 Haar 范数计量。若 $u=E_{\le n}v\in\mathcal W_n$、$v\in\mathcal V_n$，则
$$
 \|v\|_2\le e^{C n}\sqrt{n!}\|u\| .
 \tag{7}
$$
证明是最高实际对角层给 $D_N^{uv}\succeq (5/2)^n/n!\ I$，配合每块的 Bernstein 矩反演和四块 Haar 等距。该不等式只用于头部合成的有限维值域。将 (7) 与完整尾 (5) 相乘，得
$$
 \|E_{>n}v\|\le e^{C n}\|u\|,\qquad \|E v\|\le e^{C'n}\|u\| .
 \tag{8}
$$

给一个实际候选 $g$，$\|g\|_{\mathcal H}\le R$ 且 $\|\bar U_1-P^*g\|\le d_R$。可取实奇对称分量，因为原读出及最小源处于该分量，原权重和核保留该对称性，投影不会增加两项范数。令 $h=e^4 b g$，则 $\|h\|_2\le C R$。将 $h$ 按四个反射块拆开，在各块除以固定的对应 $\gamma_{uv}$，并取所得块函数的 $N$ 阶实际 Bernstein 矩为 $r^{uv}$。 由 Bernstein 单位分解及实际权重的有限质量，
$$
 T_N(r)\le C\|h\|_2\le C R,
 \qquad E_{\le n}H_N(r)=E_{\le n}h.
 \tag{9}
$$

写 $z=U'-E h$。有 $\|\Pi_{\mathcal F}z\|\le e^4d_R$、$\|z_{>n}\|\le e^{Cn}(1+R)/\sqrt{n!}$。对任何单位 $u=E_{\le n}v\in\mathcal W_n$，$E v\in\mathcal F$，由 (8) 得
$$
 \begin{aligned}
 |\langle z_{\le n},u\rangle|
 &\le |\langle \Pi_{\mathcal F}z,E v\rangle|
      +|\langle z_{>n},E_{>n}v\rangle|\\
 &\le e^{C n}\left(d_R+\frac{1+R}{\sqrt{n!}}\right).
 \end{aligned}
 \tag{10}
$$
由第 1 节的有限值域投影关系，$z_{\le n}$ 在 $\mathcal W_n$ 的投影等于
$E_{\le n}(H_N(q_N)-H_N(r))$。按 (3) 的等式且每个固定 $\gamma_{uv}\ne0$，可控其每块能量。故
$$
 \eta_N(r)\le e^{C n}\left(d_R+\frac{1+R}{\sqrt{n!}}\right).
 \tag{11}
$$
若第一项成立，取 $R=e^{a n}$，其中固定 $a$ 足够大，使 $a\gamma>C+2$。每个 $R$ 可取 $d_R\le2C_1R^{-\gamma}$ 的候选，若下确界已经为零亦可取指数小的候选。由 (9) 和 (11)，得到每个充分大阶都满足 (2)，其中 $A>a$、$\delta>0$ 可固定。这完成双向等价。

## 4. 有限凸问题的对偶形式

对一块记
$$
 \epsilon_N(T)=\min_{\sum b_{N,ij}|r_{ij}|\le T}\|r-q_N\|_{M_N}.
$$
这是有限紧凸集在实际正定范数下的距离，且有精确对偶式
$$
 \epsilon_N(T)=
 \max_{\|z\|_{M_N}\le1}
    \left[z^{\mathsf T}v_N(1)
             -T\max_{i,j}\left|\frac{(M_Nz)_{ij}}{b_{N,ij}}\right|\right].
 \tag{12}
$$
证明是以 $M_N^{1/2}$ 把问题变成 Euclidean 距离。若点在可行集外，取其最近点到该点的单位向量作为支撑方向；若在集内，零方向取得零。带权 $\ell^1$ 球的支撑函数为相应的带权无穷范数。四块可独立选候选，公共预算取同一 $T$，误差取四块 $\epsilon_N(T)$ 的最大值。式 (2) 因而也可写成实际有限对偶量对所有晚阶的统一上界。它保留真实 $v_N(1)$，不需要改变源参数或核。

## 5. 多项式 Gram 误差的降阶推论

把[降阶 Bernstein 构造](bernstein_compressed_moment_lift_v01.md)应用于任一 $r_N$，而非只应用于精确矩。取 $m\le\sqrt N/2$，它在 $2m+1$ 层以下精确匹配 $E_{\le n}H_N(r_N)$，Haar 预算至多 $C(m+1)^3T_N(r_N)$。对 $m<k\le N$，实际升阶比不超过 $1$，所以相应第 $2k+1$ 阶合成范数平方至多
$C T_N(r_N)^2 16^{2k+1}/(2k+1)!$。与证明 (6) 相同，先消原精确头部差，再加 (3) 的 Gram 误差及降阶自身的尾，得
$$
 \begin{aligned}
 \|g_{N,m}\|&\le C(m+1)^3T_N(r_N),\\
 \|\bar U_1-P^*g_{N,m}\|
 &\le C\eta_N(r_N)+C(m+1)^3T_N(r_N)
     e^{-\frac12(2m+1)\log(2m+1)+C m}
    +C e^{-\frac12 n\log n+C n}.
 \end{aligned}
 \tag{13}
$$

若在共同有界相邻比的无界尺度上有
$T_N(r_N)\le C(N+1)^a$、$\eta_N(r_N)\le C(N+1)^{-\delta}$，其中 $a>0,\delta>0$，取 $m=\lceil K_1\log N/\log\log N\rceil$，$K_1>a+\delta+2$。充分大时仍有 $m\le\sqrt N/2$，两种尾均小于同阶的 Gram 误差包络。于是该尺度上的预算至多
$C N^a(\log N/\log\log N)^3$，残差至多 $C N^{-\delta}$。相邻预算包络的比有界；给任意大 $R$ 选择包络内最大可用阶，因 $a>0$，其 $\log N$ 与 $\log R$ 同阶。故
$$
 d_{\bar U_1}(R)\le
 C R^{-\delta/a}\left(\frac{\log R}{\log\log R}\right)^{3\delta/a}
 \qquad(R\ \text{充分大}).
 \tag{14}
$$
若 $a=0$ 且 $\eta_N(r_N)\to0$，同阶格点紧性已足以取得四块的[实际有限带符号测度](director_weak_moment_measure_v01.md)。该论证可直接在当阶使用 $M_N$ 误差，进而给已审的 $\exp[-cR^{1/3}\log R]$ 率。两种条件都还需要为实际对象建立无界尺度证据。

| 冻结依赖 | SHA-256 |
|---|---|
| [实际四块核和读出](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [真实 Jacobi 矩反演独立回执](jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [实际因子分解与最小源](director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| [实际极限矩测度](director_weak_moment_measure_v01.md) | 46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8 |
| [实际归一化矩的同阶弱极限](director_normalized_moment_l2_endpoint_v01.md) | 3a1f7ad3aecc03a344316a744cd02fa25448314c82f8c7e48757839ec9244e27 |
| [实际降阶精确矩构造](bernstein_compressed_moment_lift_v01.md) | 5f75ca14b2d630d98a27d07f41c246c8cd8e8314b21efdaa3a5977ec941334a1 |

作者推导完成，待同版非作者复核。
