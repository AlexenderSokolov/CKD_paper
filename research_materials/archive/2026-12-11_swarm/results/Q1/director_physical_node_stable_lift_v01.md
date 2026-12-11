# Q1 实际源单节点的稳定回接判据

## 命题

沿用冻结实际立方双频系统、混合核、物理权重、余弦与正弦扇区，以及[实际四反射块](director_four_parity_gram_v02.md)。只取真实物理源参数 $x=1$。令 $n=2N+1$，在一个固定块中记 $q_K$ 为该实际源的第 $K$ 阶 Bernstein 矩，$p_N$ 为实际 $L^2$ 多项式响应。使用已审相邻阶关系的记号
$$
 A=M_{N-1},\qquad D=D_N,\qquad E=E_{N,N-1},\qquad
 w=D^{-1} f_N,\qquad
 M_N=D+EAE^{\mathsf T}.
$$
其中 $D$ 在本文是 Bernstein 对角 Gram 层，$f_N$ 是最高层实际右端。令 $b_K$ 为常数的未归一 Bernstein 系数，$\mathcal V_N^-(r)=b_N^{\mathsf T}r_-$。对任意实试验向量 $r$，设
$$
 \varepsilon_N(r)=\|E^{\mathsf T}r-q_{N-1}\|_A,\qquad \|z\|_A^2=z^{\mathsf T}Az.
$$
则存在与 $n,r$ 无关的实际核常数 $C$，使
$$
 \|p_N\|_{L^2(\nu_u\otimes\nu_v)}
 \le e^{Cn}\left(1+\mathcal V_N^-(r)+\sqrt{n!}\ \varepsilon_N(r)\right).
\tag{1}
$$

若对同一个固定 $\beta\in[0,1/2)$，四个实际块在所有充分大二倍奇阶 $n=2^{j+1}-1$ 上能各自构造 $r$ 使
$$
 \mathcal V_N^-(r)\le e^{C_* n}(n!)^\beta,\qquad
 \varepsilon_N(r)\le e^{C_* n}(n!)^{\beta-1/2},
\tag{2}
$$
则对同一真实最小源及全部充分大实预算，
$$
\begin{cases}
 d_{\bar U_1}(R)\le C_\gamma R^{-\gamma}
   & 0<\beta<1/2,\quad 0<\gamma<\dfrac{1/2-\beta}{2\beta},\\[6pt]
 d_{\bar U_1}(R)\le \exp[-c\log R\log\log R]
   & \beta=0 .
\end{cases}
\tag{3}
$$
这里的假设只涉及实际 $x=1$。如果每个所需阶和块都有一个非负精确回接，即 $r\ge0$、$E^{\mathsf T}r=q_{N-1}$，便满足第二种情形。全阶的 (2) 仍需证明。

## 1. 不要求精确可行的变分比较

写 $v_K=M_Kq_K$ 表示该阶实际右端。相邻阶的真实关系为 $v_N=Dw+EAq_{N-1}$。对任意 $r$，定义
$$
 \mathcal J(r)=\|r-w\|_D^2+\|E^{\mathsf T}r-q_{N-1}\|_A^2 .
$$
其 Hessian 除以二为 $M_N$，最小点是 $q_N=M_N^{-1}v_N$。直接配方得
$\mathcal J(r)=\mathcal J(q_N)+(r-q_N)^{\mathsf T}M_N(r-q_N)$。因此
$$
 \|q_N-w\|_D\le\|r-w\|_D+\varepsilon_N(r).
\tag{4}
$$
下面用同一实际源保留质量常数。

设块的第零 Gram 系数为 $\lambda=\lambda_{uv}>0$，令 $B_{\max}=e^{3/2}$。实际偶次右端和奇次 Gram 展开给
$$
 M_K=\sum_{k\le K}E_{K,k}D_kE_{K,k}^{\mathsf T},
 \qquad v_K=\sum_{k\le K}E_{K,k}f_k .
$$
$0\le (f_k)_{ij}\le B_{\max}A^{\rm e}_{k,i,j}$。在实际核多项式上再乘一次，从同奇偶的一个非负项取下界，得 $(D_k)_{ij,ij}\ge\lambda A^{\rm e}_{k,i,j}/(2k+1)$。系数总和给 $\sum_{ij}A^{\rm e}_{k,i,j}\le16^{2k}/(2k)!$。故
$$
 \sum_{k\le K} f_k^{\mathsf T}D_k^{-1}f_k
 \le \frac{B_{\max}^2}{\lambda}
       \sum_{k\ge0}\frac{(2k+1)16^{2k}}{(2k)!}
 =:C_\lambda<\infty .
$$
把 $q_K^{\mathsf T}v_K$ 按层用 Cauchy–Schwarz，得 $q_K^{\mathsf T}M_Kq_K\le C_\lambda$。第零层为 $\lambda b_K b_K^{\mathsf T}$，于是 $|b_K^{\mathsf T}q_K|\le (C_\lambda/\lambda)^{1/2}=:Z$。从[已审的直接项质量界](bernstein_elevation_response_independent_review_v01.md)取 $x=1$，有 $w\ge0$ 且 $\|w\|_{b_N}=O(n)$。这里 $\|r\|_{b_N}=b_N^{\mathsf T}|r|$。

由 $b_N=E b_{N-1}$ 及 $A\succeq\lambda b_{N-1}b_{N-1}^{\mathsf T}$，
$$
 |b_N^{\mathsf T}r|
 \le Z+\lambda^{-1/2}\varepsilon_N(r),\qquad
 \|r\|_{b_N}
 \le Z+\lambda^{-1/2}\varepsilon_N(r)+2\mathcal V_N^-(r).
\tag{5}
$$
$D$ 的最大、最小对角元满足 $d_{\max}\le16^n/n!$、$d_{\min}\ge(5/2)^n/n!$。上界用所有非负项的总和；下界对每对允许的边际整数，取一种四格配置，各核系数不小于 $5/2$。由 $b_{N,ij}\ge1$，(4)–(5) 给
$$
 \|q_N\|_2
 \le \|w\|_{b_N}
    +\sqrt{d_{\max}/d_{\min}}\left(\|r\|_{b_N}+\|w\|_{b_N}\right)
    +d_{\min}^{-1/2}\varepsilon_N(r).
$$
[实际 Jacobi 矩反演的独立复核](jacobi_uniform_source_independent_review_v01.md)给 $\|p_N\|\le2(N+1)16^N\|q_N\|_2$。把固定指数包络中的多项式因子和核常数吸收进 $C$，即得 (1)。在 $\varepsilon_N(r)=0$ 时，这保留了[可行回接的变分比较](cobalt_feasible_bernstein_elevation_v01/README.md)，并把论证直接放在真实物理源处。

## 2. 同一个物理逼近元与全预算

由 (1)–(2)，在每个指定 $n$ 的四个块中，$\|p_N\|\le e^{C'n}(n!)^\beta$。两个真实扇区由正交的反射块组成，所以在实际相位系数组合后，结论仍为 $\|H_n(1)\|\le e^{C''n}(n!)^\beta$。这一步无需令 $x$ 改变。

沿用[精确匹配和完整奇尾](cobalt_fock_budget_v01/method_v01.md)，取 $g_n=e^{-4}H_n(1)/b$，其中 $b$ 是原物理权重。实际 Fock 头部在 $\Phi$ 上的所有真实轨道评价完全匹配，故其差向实际闭特征空间投影后消失。原物理预算至多 $\|H_n(1)\|$。用 $\nu=11/2$，完整尾由合成尾
$\|H_n(1)\|(\sum_{j>n}\nu^j/j!)^{1/2}$ 和源尾
$5(\sum_{j>n} j^2\nu^{j-1}/j!)^{1/2}$ 控制。含实际固定因子与两个扇区正交合并后，
$$
 \log\|g_n\|\le\beta n\log n+O(n),\qquad
 \|\bar U_1-P^*g_n\|\le
 \exp[-(1/2-\beta)n\log n+O(n)] .
\tag{6}
$$

若 $\beta>0$，给定 $\gamma$ 在 (3) 的范围，取固定 $a>\beta$ 使 $2a\gamma<1/2-\beta$。以 $\widetilde R_n=\exp(a n\log(n+2))$ 包络实际预算。对 $\widetilde R_n\le R<\widetilde R_{2n+1}$ 使用第 $n$ 阶的实际 $g_n$。由 $\log\widetilde R_{2n+1}=2a n\log n+O(n)$，式 (6) 给全部大实数预算的正幂界。

若 $\beta=0$，预算最终不超过 $e^{C_0 n}$，取 $C_0\ge1$。给定大 $R$，用最大的指定阶 $n\le \log R/C_0$，其下一阶为 $2n+1$，故 $n\ge\log R/(3C_0)$ 对大 $R$ 成立。此时 (6) 的残差不超过 $\exp(-n\log n/4)$，且 $\log n\ge \tfrac12\log\log R$，从而 $c=1/(24C_0)$ 可用于 (3)。

## 范围和有限证据

运行 b6943110-1037-4325-94a3-d73e568c6545 在 $n=7,15,31,47$ 四块对比了 $x=1$ 的 16 组回接及同样 16 组 $x=1/2$ 对照。实际 Haar 回接、最小二次型回接在这些组合中的负质量上界均为零。此次条件推论只用 $x=1$ 的全阶要求，因此无需借用 $x=1/2$ 的外推。有限证据仍无从确认全部后续二倍奇阶的 (2)。

| 冻结输入 | SHA-256 |
|---|---|
| [实际四块 Gram 与源](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [相邻阶实际回接](cobalt_bernstein_elevation_response_v01.md) | eaba0c911ace2fa4ada39aab5e4653b45198a6aede86b118c270e06e5e88b2f8 |
| [其独立复核](bernstein_elevation_response_independent_review_v01.md) | 46e2fe290b84ea03917213cd5ddafb8ff5f951cc602731572d1893a0823b9854 |
| [实际 Jacobi 反演复核](jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [实际 Fock 尾和预算](cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| [可行回接的变分比较](cobalt_feasible_bernstein_elevation_v01/README.md) | bedf995a0e3c10f26702799f35c52d67074dfe126c2f8ace3e64e0c4489b26e8 |

作者推导完成，待同版非作者复核。
