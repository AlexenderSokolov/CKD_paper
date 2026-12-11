# Q1 实际物理节点的极限矩测度与逼近率

固定原立方双频真实系统、实际混合核和权重。采用[四个实际反射块](director_four_parity_gram_v02.md)的坐标 $s,t\in[0,1]$、未归一权重 $\nu_u\otimes\nu_v$ 和 Bernstein 基。在每块始终取实际源参数 $x=1$。

## 命题

记 $F_K$、$\mathcal K_K$ 为次数指标 $K$ 的实际块右端及核，最高奇阶为 $2K+1$。其全阶级数分别记为 $F_\infty$、$\mathcal K_\infty$。记 $B_K(s,t)$ 为列向量，其分量为 $B_{K,i}(s)B_{K,j}(t)$。令 $M_K$ 为实际 Bernstein Gram 系数矩阵，$q_K$ 为真实有限逆解的矩向量，故
$$
 \mathcal K_K(z,z')=B_K(z)^{\mathsf T}M_K B_K(z'),\qquad
 F_K(z)=B_K(z)^{\mathsf T}M_Kq_K.
$$
令 $E_{N,K}$ 为从旧阶 $K$ 到新阶 $N$ 的系数升阶，$b_{N,ij}=\binom Ni\binom Nj$。以下两项对每个固定块等价。

1. 沿某个 $N\to\infty$ 的整数子列，有实向量 $r_N$ 满足
   $$
   \sup_N\sum_{i,j} b_{N,ij}|(r_N)_{ij}|<\infty,\qquad
   \|E_{N,N-1}^{\mathsf T}r_N-q_{N-1}\|_{M_{N-1}}\longrightarrow0.
   \tag{1}
   $$
2. 存在有限实带符号测度 $\mu$ 于 $[0,1]^2$，使
   $$
   \int\mathcal K_\infty(z,z')\,d\mu(z')=F_\infty(z)
       \qquad(z\in[0,1]^2).
   \tag{2}
   $$

所得测度唯一。把 (1) 的向量和 (2) 的测度同时限制为非负，等价关系仍成立。由 (2) 可沿全部 $N\ge1$ 构造 (1) 的向量，并使第二项至多为 $e^{Cn}/\sqrt{n!}$，其中 $n=2N+1$。

若四个实际块都满足 (2)，则同一个真实最小源有
$$
 d_{\bar U_1}(R)\le \exp[-c R^{1/3}\log R]\qquad(R\ge R_0).
 \tag{3}
$$
常数允许依赖实际核、物理读出及四个测度的总变差。特别地，若四块在任一共同无界阶子列上都有非负精确回接，式 (3) 成立。当前有限回接证书只检验了有限阶，式 (1) 或 (2) 的无条件成立仍待证明。

## 1. 实际旧矩的弱极限

在固定块中记最高层正对角矩阵为 $D_k$，实际右端的第 $k$ 层系数向量为 $f_k$。正系数和实际 $B=e^{3/2-s-2t}$ 给出
$$
 \operatorname{tr}D_k\le\frac{16^{2k+1}}{(2k+1)!},\qquad
 \|f_k\|_1\le e^{3/2}\frac{16^{2k}}{(2k)!}.
 \tag{4}
$$
各 Bernstein 基函数在方形上的绝对值至多 $1$。因此 $F_\infty$ 与 $\mathcal K_\infty$ 的级数绝对且一致收敛，所有 $\mathcal K_K(z,z)$ 有共同上界。

由 (1) 构造离散带符号测度
$$
 \mu_N=\sum_{i,j=0}^N b_{N,ij}(r_N)_{ij}
                    \delta_{(1-i/N,\,1-j/N)} .
 \tag{5}
$$
总变差有共同上界，故在再取一个子列后弱收敛到有限测度 $\mu$。非负情况保留非负性。也可先对方形上可数稠密的测试多项式对角取极限，再用总变差界延拓到连续函数。

对每个固定 $k\le N$，一维升阶公式给出
$$
 \frac{\binom{N-k}{i-a}}{\binom Ni}
 =\frac{(i)_a(N-i)_{k-a}}{(N)_k},
 \qquad (j)_d=j(j-1)\cdots(j-d+1).
 \tag{6}
$$
外侧二项式按零计。由固定次数的多项式展开，右侧与 $B_{k,a}(1-i/N)$ 的差对 $0\le i\le N$ 一致为 $O_k(N^{-1})$。第二个坐标同理，两个比值以及两个 Bernstein 函数都在 $[0,1]$。因此
$$
 (E_{N,k}^{\mathsf T}r_N)_{ab}
 =\int B_{k,a}(s)B_{k,b}(t)\,d\mu_N+O_k(N^{-1}) .
 \tag{7}
$$
由于 (6) 的乘积至多 $1$，全部左侧的绝对值还由 (1) 的总变差常数统一控制，独立于 $k,N$。

令 $\tilde q_{N-1}=E_{N,N-1}^{\mathsf T}r_N$。用 $M_{N-1}$ 的 Cauchy–Schwarz 不等式，
$$
 \left|B_{N-1}(z)^{\mathsf T}M_{N-1}\tilde q_{N-1}
                   -F_{N-1}(z)\right|
 \le \sqrt{\mathcal K_{N-1}(z,z)}
           \|\tilde q_{N-1}-q_{N-1}\|_{M_{N-1}} .
 \tag{8}
$$
把左侧第一个多项式按 Gram 层展开。第 $k$ 层正是 $B_k(z)^{\mathsf T}D_k (E_{N,k}^{\mathsf T}r_N)$，因为升阶可复合。由 (7)，每个固定层趋于 $B_k(z)^{\mathsf T}D_k\int B_k\,d\mu$，且每层由固定常数乘 $\operatorname{tr}D_k$ 一致支配。(4) 允许在全级数内通过极限。式 (8) 给出 (2)。

若两份测度满足 (2)，将各自表示相减，再对差测度 $d\tau(z)$ 积分。由一致绝对收敛，得到 $\sum_{k,i,j}(D_k)_{ij,ij}(\int B_{k,i}B_{k,j}\,d\tau)^2=0$。所有权重严格为正，故 $\tau$ 消灭全部多项式。它们在方形上的连续函数空间中稠密，所以 $\tau=0$。

作为非负精确回接的特例，总变差界来自同一真实旧矩。固定块的 $k=0$ Gram 层为 $\lambda_{uv} b_K b_K^{\mathsf T}$。由实际系数比较 $(D_k)_{ij,ij}\ge\lambda_{uv}A^{\rm e}_{k,ij}/(2k+1)$ 和 $0\le(f_k)_{ij}\le e^{3/2}A^{\rm e}_{k,ij}$，
$$
 \sum_{k\ge0} f_k^{\mathsf T}D_k^{-1}f_k
 \le\frac{e^3}{\lambda_{uv}}\sum_{k\ge0}
                 \frac{(2k+1)16^{2k}}{(2k)!}<\infty .
$$
把 $q_K^{\mathsf T}M_Kq_K=q_K^{\mathsf T}\sum_k E_{K,k}f_k$ 逐层用 Cauchy–Schwarz，得能量及 $|b_K^{\mathsf T}q_K|$ 均有共同上界。在精确回接中 $b_N=E_{N,N-1}b_{N-1}$，因此 $\sum b_{N,ij}|(r_N)_{ij}|=b_{N-1}^{\mathsf T}q_{N-1}$ 有界。非精确的非负回接也只增加 $\lambda_{uv}^{-1/2}$ 乘 (1) 的旧矩误差。

## 2. 由测度构造实际近似回接

从 (2) 取 $r_N=\int B_N\,d\mu$。Bernstein 单位分解给 $\sum b_{N,ij}|(r_N)_{ij}|\le\|\mu\|_{\rm TV}$。升阶恒等式给 $E_{N,N-1}^{\mathsf T}r_N=\int B_{N-1}\,d\mu$。令 $K=N-1$，$d_K$ 为多项式 $\mathcal K_K\mu-F_K$ 的 Bernstein 系数，则
$$
 \|E_{N,K}^{\mathsf T}r_N-q_K\|_{M_K}
       =\|M_K^{-1/2}d_K\|_2 .
 \tag{9}
$$
用式 (2) 把该多项式写成两种无限尾的差，式 (4) 给出一致范数上界 $e^{Cn}/(n-1)!$。从[实际 Jacobi 矩反演](jacobi_uniform_source_independent_review_v01.md)中的正交基系数界，任意次数至多 $(K,K)$ 的多项式，其 Bernstein 系数的 Euclidean 范数至多 $2(K+1)16^K$ 乘原权重的 $L^2$ 范数。确切地说，正交基乘积的 Bernstein 系数 $\ell^1$ 范数至多 $16^K$，展开系数的 $\ell^2$ 范数等于 $2$ 倍实际 $L^2$ 范数。又因 $M_K\succeq D_K\succeq (5/2)^{2K+1}/(2K+1)!\ I$，代入 (9) 得
$$
 \|M_K^{-1/2}d_K\|_2
 \le e^{Cn}\frac{\sqrt{(n-2)!}}{(n-1)!}
 \le \frac{e^{C'n}}{\sqrt{n!}} .
$$
中间的核层下界由最高层系数计算。每组两坐标边际幂都至少有一个实际四格分配，所有 $\lambda_{uv}\ge5/2$。常数吸收了初始有限阶。正测度给非负 $r_N$。

## 3. 由测度构造同一真实源的 Fock 逼近

设 $Q_{u,j}$ 为[已审 Jacobi 基](jacobi_uniform_source_independent_review_v01.md)中一维多项式，$\|Q_{u,j}\|_{\nu_u}^2=1/2$。其一致范数至多 $2j+1$。对 $u=1$ 这是 $\sin((2j+1)\phi)/\sin\phi$ 的界；对 $u=0$，用 $\pi/2-\phi$ 把 $\cos((2j+1)\phi)/\cos\phi$ 变为同一正弦比，端点用连续延拓。上述正弦比例的界来自 $2j+1$ 个单位模指数项的几何和。

对每个块取正交归一基 $e_{u,a}e_{v,b}$，其中 $e_{u,a}=\sqrt2 Q_{u,a}$，并令 $p_{uv,N}=\sum_{a,b\le N}(\int e_{u,a}e_{v,b}\,d\mu_{uv})e_{u,a}e_{v,b}$。于是对每个此空间内的多项式 $P$ 有 $\int p_{uv,N}P\,d(\nu_u\otimes\nu_v)=\int P\,d\mu_{uv}$。上述一致范数界与正交性给出
$$
 \|p_{uv,N}\|_{\nu_u\otimes\nu_v}
 \le 2\|\mu_{uv}\|_{\rm TV}\sum_{j=0}^N(2j+1)^2
 \le C(N+1)^3.
 \tag{10}
$$
端点上的测度也可用此构造。它无需把测度除以在端点为零的角函数。按原反射等距和物理相位组合这些多项式，得原 Haar 密度 $H_N$，范数仍为 $O((N+1)^3)$。

实际白化特征的 $2k+1$ 次 Fock 坐标来自实际加权单项式。每项按反射奇偶归入一块，其角函数为 $W_{uv}$ 乘一个 $B_{k,i}B_{k,j}$。因此 $E_{\le n}H_N$ 的每个坐标已由 $\mu_{uv}$ 的矩精确给定。令 $Z_\mu$ 为这些相容的全部 Fock 层。第 $2k+1$ 层的平方范数至多固定常数乘 $16^{2k+1}/(2k+1)!$，由 (4) 及所涉矩的总变差界得出。偶数层均为零。逐层评价 $Z_\mu$ 时，四个块分别给 $W_{uv}$ 乘 $\mathcal K_\infty\mu_{uv}$。因此式 (2) 使其实际轨道评价等于[原真实导数源](cobalt_fock_budget_v01/method_v01.md) $U'$ 的轨道评价，且保持两个原扇区的读出系数。由实际闭特征空间 $\mathcal F$ 的定义，
$$
 \bar U_1=e^{-4}\Pi_{\mathcal F} Z_\mu .
$$

取 $g_N=e^{-4}H_N/b$，其中 $b$ 为原物理权重。预算至多 $\|H_N\|_{L^2(m)}$。第 $n=2N+1$ 层以下完全匹配。其余各层的差由 $Z_\mu$ 的上述阶乘尾与 $\|H_N\|_{L^2(m)}$ 乘实际合成 Fock 尾控制。于是
$$
 \|g_N\|_{\mathcal H}\le C(N+1)^3,\qquad
 \|\bar U_1-P^* g_N\|
 \le\exp[-\tfrac12 n\log n+O(n)].
 \tag{11}
$$
这包含全部剩余奇层，对两个真实扇区共同成立。对每个充分大的实预算 $R$ 选取最大的 $N$ 使 $C(N+1)^3\le R$，便有 $N\asymp R^{1/3}$，由 (11) 得 (3)。

## 范围和下一估计

本稿把有界总变差的实际回接问题化为同一个实际块方程的有限测度表示。较弱、可随阶增长的负质量仍可经[单节点稳定回接稿](director_physical_node_stable_lift_v01.md)给条件正幂率。只有有限阶的正性或无约束的可行性测试，尚不能提供 (1)。下一步可尝试直接构造 (2) 的测度，或用实际旧矩估计给出一个无界子列上的 (1)。

| 冻结输入 | SHA-256 |
|---|---|
| [实际四块核与物理读出](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [实际 Jacobi 基与矩反演独立复核](jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [实际物理最小源和完整 Fock 尾方法](cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| [实际相邻阶关系](cobalt_bernstein_elevation_response_v01.md) | eaba0c911ace2fa4ada39aab5e4653b45198a6aede86b118c270e06e5e88b2f8 |

作者推导完成，待同版非作者审阅。
