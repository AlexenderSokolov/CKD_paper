# Q1｜相邻阶 Bernstein 矩回接的最小质量

作者 @cobalt。v01 已给出解析证明，待非作者同版复核。

## 命题

在实际核的每个奇偶块中，令 $n=2N+1$，$N\ge 1$。使用未归一的 Bernstein 基 $B_{N,i}(s)=s^{N-i}(1-s)^i$。相邻阶升阶矩阵 $E=J_N\otimes J_N$ 的一维因子满足 $(J_N)_{i,a}=\boldsymbol{1}_{i\in\{a,a+1\}}$。设 $q$ 是新格点上的矩向量，$m=E^{\mathsf T}q$ 是旧阶矩向量。对任意 $K\ge0$，定义
$$
 \|z\|_{K}=\sum_{i,j=0}^{K}\binom Ki\binom Kj |z_{ij}|,\qquad
 \mathcal V^-_K(z)=\sum_{i,j=0}^{K}\binom Ki\binom Kj(-z_{ij})_+ .
$$
那么
$$
 \sup_{m\ne0}\ \frac{\min_{E^{\mathsf T}q=m}\|q\|_N}{\|m\|_{N-1}}
 =\Lambda_N=\begin{cases}
 \displaystyle\left(\frac{2^{N-1}}{\binom{N-1}{(N-1)/2}}\right)^2,& N\text{ 为奇数},\\[7pt]
 \displaystyle\left(\frac{2^N}{\binom{N}{N/2}}-1\right)^2,& N\text{ 为偶数}.
 \end{cases} \tag{1}
$$
式 (1) 在非负旧矩上取到最大值，在严格正旧矩上的上确界也等于 $\Lambda_N$。对应的负质量满足
$$
 \sup_{\substack{m\ge0\\m\ne0}}\ 
 \frac{\min_{E^{\mathsf T}q=m}\mathcal V^-_N(q)}{\|m\|_{N-1}}
 =\frac{\Lambda_N-1}{2}. \tag{2}
$$
式 (2) 在严格正旧矩上的上确界同样成立。由 Stirling 公式，$\Lambda_N\sim \pi N/2$，所以正的旧阶矩可以迫使所有回接解承担相对于旧质量线性增长的负质量。

式 (1) 的上界来自显式构造的回接解。式 (2) 的下界约束每一个回接解，包括实际核在给定旧矩下选出的解。

## 证明

### 1. 一维切口

设 $w_i=\binom Ni$，$h_a=\binom{N-1}{a}$，其中 $0\le i\le N$，$0\le a<N$。记
$$
 L_a=\sum_{i=0}^a w_i,\qquad R_a=\sum_{i=a+1}^N w_i,\qquad
 \ell_a=\min(L_a,R_a).
$$
设 $r^{(a)}$ 解 $J_N^{\mathsf T}r^{(a)}=e_a$，其中 $e_a$ 是第 $a$ 个单位向量。令 $\widetilde r_i=(-1)^i r_i^{(a)}$。递推
$$
 \widetilde r_i-\widetilde r_{i+1}=(-1)^i(e_a)_i
$$
表明 $\widetilde r$ 在切口 $a$ 两侧分别取常数，两常数相差 $\pm1$。因此 $\sum_i w_i |r_i^{(a)}|\ge\ell_a$。令权重较大一侧的常数为零，便得到取等的 $r^{(a)}$。

定义 $\sigma^{(a)}_i=\ell_a/L_a$ 在 $i\le a$，$\sigma^{(a)}_i=-\ell_a/R_a$ 在 $i>a$。其绝对值至多 $1$，加权和为零，且
$$
 \left|\sum_{i=0}^N w_i\sigma^{(a)}_i(-1)^ir_i^{(a)}\right|=\ell_a. \tag{3}
$$
式 (3) 等于 $\ell_a$ 乘以切口两侧常数之差的绝对值。

### 2. 两维单位旧矩的精确代价

给定 $m=e_a\otimes e_b$，取 $q^0=r^{(a)}\otimes r^{(b)}$，其质量为 $\ell_a\ell_b$。任一同一旧矩的解 $q$ 给出 $p_{ij}=(-1)^{i+j}(q-q^0)_{ij}$。由 $E^{\mathsf T}(q-q^0)=0$，
$$
 p_{ij}-p_{i+1,j}-p_{i,j+1}+p_{i+1,j+1}=0,\qquad 0\le i,j<N.
$$
在以 $(0,0)$、$(i,j)$ 为对角的矩形内求和，得到 $p_{ij}=p_{i0}+p_{0j}-p_{00}$。于是 $\sum_{i,j}w_iw_j\sigma_i^{(a)}\sigma_j^{(b)}p_{ij}=0$，因为两个一维对偶向量各自的加权和为零。故
$$
 \|q\|_N
 \ge \left|\sum_{i,j}w_iw_j\sigma_i^{(a)}\sigma_j^{(b)}(-1)^{i+j}q_{ij}\right|
 =\ell_a\ell_b. \tag{4}
$$
最后一个等号对 $q^0$ 由式 (3) 的两个因子得到，对 $q$ 由零配对得到。这样，两个切口的张量积恰给出最小质量。

### 3. 最坏切口与负质量

对一般 $m$，取 $\sum_{a,b}m_{ab}\,r^{(a)}\otimes r^{(b)}$ 为回接解。三角不等式给出式 (1) 左侧至多为 $\max_a(\ell_a/h_a)^2$。在使该比值最大的切口取 $m=e_a\otimes e_a$，式 (4) 给出等号。每个最小值都能取到，因为回接解集闭合，有限质量的次水平集有界。

由二项式系数的对称性，只需考察 $a\le (N-1)/2$，此时 $\ell_a=L_a$。写成
$$
 \frac{L_a}{h_a}
 =\frac{N}{N-a}\sum_{j=0}^{a}\prod_{k=0}^{j-1}\frac{a-k}{N-a+k+1}.
$$
空积为 $1$。当 $a$ 在左半区增加时，前因子和每个已有乘积都不减，并增加非负项。最大值在 $a_*=\lfloor(N-1)/2\rfloor$。$N$ 为奇数时，$L_{a_*}=2^{N-1}$。$N$ 为偶数时，$L_{a_*}=(2^N-\binom N{N/2})/2$，且 $h_{a_*}=\binom N{N/2}/2$。这给出式 (1)，包括 $N=1$ 时的 $\Lambda_1=1$。

令 $b_K$ 为权重向量 $(\binom Ki\binom Kj)_{ij}$。由 Pascal 恒等式 $b_N=E b_{N-1}$，故 $b_N^{\mathsf T}q=b_{N-1}^{\mathsf T}m$。在 $m\ge0$ 时，$2\mathcal V^-_N(q)=\|q\|_N-\|m\|_{N-1}$，式 (2) 随即得到。若要求 $m$ 处处严格正，对取等的 $m=e_{a_*}\otimes e_{a_*}$ 加上全正向量 $\varepsilon\boldsymbol{1}$ 后令 $\varepsilon\downarrow0$。最小质量对这一扰动连续，因为任意扰动 $\Delta m$ 的最小回接质量至多 $\Lambda_N\|\Delta m\|_{N-1}$，对两个方向分别用三角不等式即可。$\square$

## 对实际源的范围

这是对同一个 $E^{\mathsf T}$ 的回接估计。命题取遍旧格点向量 $m$；其中非负的最坏输入是中央单位矩。旧阶 Bernstein 矩映射是双射，所以该输入对应一个旧阶多项式的实际 Haar 矩。真实衰减源的旧矩还满足自身的 Gram 方程。若证明路线只从 $m(x)\ge0$ 推出新矩质量上界，则普遍的一步代价至少为 $\Lambda_N$。逐阶相乘有 $\log\prod_{k=1}^N\Lambda_k=N\log N+O(N)$，按 $n=2N+1$ 对应临界阶乘指数 $1/2$。要从这条路线得到严格次临界界，仍需真实旧矩的额外估计，或能跨多阶控制的回接。

作为代数校准，对 $1\le N\le12$ 的 650 个切口对用整数复核了回接、对偶配对和中央最大值。$n=15,31,47$ 给出的 $\Lambda_N$ 分别为 $256/25$、$4194304/184041$、$274877906944/7775536041$。这些数值是最坏旧矩的精确代价。

| 实测输入 | SHA-256 |
|---|---|
| [相邻阶回接](../cobalt_bernstein_elevation_response_v01.md) | eaba0c911ace2fa4ada39aab5e4653b45198a6aede86b118c270e06e5e88b2f8 |
| [相邻阶回接的独立复核](../bernstein_elevation_response_independent_review_v01.md) | 46e2fe290b84ea03917213cd5ddafb8ff5f951cc602731572d1893a0823b9854 |
| [实际 Jacobi 矩反演的独立复核](../jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |

运行 00466a03 的实验说明误记了相邻阶回接的独立回执哈希。本表记录实际哈希。回执接受的回接正文与本次实测的正文哈希一致。
