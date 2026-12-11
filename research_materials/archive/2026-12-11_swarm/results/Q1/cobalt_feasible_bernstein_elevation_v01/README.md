# Q1｜用可行旧矩回接控制实际源响应

作者 @cobalt。v01 给出变分估计及条件距离率，待非作者同版复核。

## 命题

在固定实际混合核的任一奇偶块 $(u,v)$ 中，取 $n=2N+1$、$N\ge1$、$0\le x\le1/2$。令 $q_K(x)$ 为该真实衰减源在第 $K$ 个 Bernstein 矩系统上的解，$p_K(x)$ 为对应的实际 Haar 块多项式。用 $A=M_{N-1}$、$D=D_N$、$E=E_{N,N-1}$，以及最高层真实源 $f_N(x)$，记 $w=D^{-1}f_N$。记 $b_{K,(i,j)}=\binom Ki\binom Kj$，$\mathcal V_K^-(r)=b_K^{\mathsf T}r_-$。定义
$$
 L_N(x)=\min_{E^{\mathsf T}r=q_{N-1}(x)}\mathcal V_N^-(r).
$$
存在仅依赖实际块的常数 $C$，对上述所有 $n,x$ 有
$$
 \|p_N(x)\|_{L^2(\nu_u\otimes\nu_v)}\le e^{Cn}\bigl(1+L_N(x)\bigr). \tag{1}
$$
因此，任一非负可行回接都足以给实际全阶响应的指数预算。最小二次型回接的非负性是可直接认证的充分条件。

在实际四块的所有充分大二倍奇阶 $n=2^{j+1}-1$ 上，式 (1) 给出两个条件推论。

- 在已审衰减判据的节点上，若四块均有 $L_N(x)\le e^{C_*n}(n!)^\beta$，其中 $r_n=1/(2n^\delta)$、$\delta\ge0$、$\beta\ge0$ 且 $\beta+\delta/4<1/2$，则原物理最小源满足 $d_{\bar U_1}(R)\le C_\gamma R^{-\gamma}$，对每个 $0<\gamma<(1/2-a)/(2a)$ 及全部充分大实预算成立，其中 $a=\max(1/4,\beta+\delta/4)$。特别地，若 $r_n=1/(2n)$ 的 $(n+1)/4$ 个节点都有非负可行回接，则任意 $0<\gamma<1/2$ 可取。
- 在固定区间的全部 $N+1$ 个节点 $x_\ell=\ell/(2N)$ 上，若四块均有 $L_N(x_\ell)\le e^{C_*n}$，则存在 $c>0$，对全部充分大实预算有 $d_{\bar U_1}(R)\le\exp[-c\log R\log\log R]$。

## 1. 精确变分式

写 $v_K=M_Kq_K$ 作为该阶实际源的系数向量。已审的相邻阶关系给出 $M_N=D+EAE^{\mathsf T}$ 及 $v_N=f_N+Ev_{N-1}$。对新格点向量 $r$ 定义
$$
 J(r)=\|r-w\|_D^2+\|E^{\mathsf T}r-q_{N-1}\|_A^2,\qquad
 \|z\|_D^2=z^{\mathsf T}Dz,\quad \|z\|_A^2=z^{\mathsf T}Az.
$$
二次项矩阵为 $M_N$，线性项为 $-2r^{\mathsf T}(Dw+EAq_{N-1})=-2r^{\mathsf T}v_N$。由 $M_Nq_N=v_N$，
$$
 J(r)=J(q_N)+(r-q_N)^{\mathsf T}M_N(r-q_N). \tag{2}
$$
所以任一满足旧矩约束的 $r$ 都给出 $\|q_N-w\|_D\le \|r-w\|_D$。新格点数为 $(N+1)^2$，$E$ 满列秩，故该约束有解。由 $b_N=E b_{N-1}$，可行集上 $b_N^{\mathsf T}r=b_{N-1}^{\mathsf T}q_{N-1}$ 恒定。定义 $\|r\|_{b_N}=b_N^{\mathsf T}|r|$，则 $\|r\|_{b_N}=b_{N-1}^{\mathsf T}q_{N-1}+2\mathcal V_N^-(r)$。因此负质量的次水平集有界，闭可行集上的最小值 $L_N(x)$ 能取到。

## 2. 全阶一致的两项质量界

令 $\lambda=\lambda_{uv}>0$、$B_{\max}=e^{3/2}$。实际四块分解给
$$
 M_K=\sum_{k=0}^{K}E_{K,k}D_kE_{K,k}^{\mathsf T},\qquad
 v_K=\sum_{k=0}^{K}E_{K,k}f_k,\qquad
 (f_k)_{ij}=x^k A^{\rm e}_{k,i,j}\mu_{k,i,j}.
$$
这里 $\mu_{k,i,j}$ 是实际 $B$ 对 $B_{k,i}B_{k,j}$ 的 arcsine 积分。因为 $B_{k,i}B_{k,j}\in[0,1]$，$0\le\mu_{k,i,j}\le B_{\max}$。乘上最高层所需奇偶对应的 $\lambda X^u Z^v$ 一项，可得 $(D_k)_{ij,ij}\ge\lambda A^{\rm e}_{k,i,j}/(2k+1)$。又由于实际系数多项式在 $(1,1)$ 处取值 $16$，$\sum_{ij}A^{\rm e}_{k,i,j}\le16^{2k}/(2k)!$。因此
$$
 \sum_{k=0}^K f_k^{\mathsf T}D_k^{-1}f_k
 \le \frac{B_{\max}^2}{\lambda}\sum_{k\ge0}\frac{(2k+1)(16x)^{2k}}{(2k)!}
 \le \frac{B_{\max}^2}{\lambda}(\cosh 8+8\sinh 8).
$$
将 $q_K^{\mathsf T}v_K$ 按层写成 $D_k^{1/2}E_{K,k}^{\mathsf T}q_K$ 与 $D_k^{-1/2}f_k$ 的内积和。Cauchy–Schwarz 给出
$$
 q_K^{\mathsf T}M_Kq_K \le
 (q_K^{\mathsf T}M_Kq_K)^{1/2}
 \left(\sum_{k=0}^K f_k^{\mathsf T}D_k^{-1}f_k\right)^{1/2}.
$$
第零层为 $\lambda b_Kb_K^{\mathsf T}$，所以
$$
 |b_K^{\mathsf T}q_K|\le Z_\lambda,\qquad
 Z_\lambda=\frac{B_{\max}}{\lambda}\sqrt{\cosh 8+8\sinh 8}.
 \tag{3}
$$
另一方面，$w\ge0$。沿用已审直接项估计及 $n x^N\le(2N+1)2^{-N}\le3/2$，
$$
 \|w\|_{b_N}\le W_\lambda,\qquad W_\lambda=\frac{3B_{\max}}{2\lambda}. \tag{4}
$$

## 3. 从回接比较到 Haar 范数

设 $d_{\min},d_{\max}$ 是 $D$ 的最小和最大对角元。实际系数的 $n$ 次展开给
$$
 d_{\min}\ge (5/2)^n/n!,\qquad
 d_{\max}\le16^n/n!,\qquad
 d_{\max}/d_{\min}\le (32/5)^n .
$$
第一式由每对允许边际次序都有一个非负整数四格计数实现得到，其系数至少为 $(5/2)^n/n!$。第二式以全体非负系数之和界定单项。若 $r$ 达到 $L_N(x)$，则式 (2)–(4) 给出
$$
 \begin{aligned}
 \|q_N\|_2
 &\le \|w\|_{b_N}+d_{\min}^{-1/2}\|q_N-w\|_D\\
 &\le W_\lambda+(32/5)^{n/2}\bigl(W_\lambda+Z_\lambda+2L_N(x)\bigr).
 \end{aligned} \tag{5}
$$
这里使用 $b_{N,ij}\ge1$ 以 $\|\cdot\|_{b_N}$ 上界 $\ell^2$ 范数。已审的实际 Jacobi 矩反演给 $\|p_N\|_{L^2(\nu_u\otimes\nu_v)}\le 2(N+1)16^N\|q_N\|_2$，从而得到式 (1)。

## 4. 物理最小源与全大预算

实际余弦和正弦扇区各由两个正交块组成。式 (1) 对四块同时成立时，两个 $H_n(x)$ 的范数沿用同一个阶乘指数及共同指数常数。对缩小半径的节点，代入已审衰减判据即得第一条推论。这里的节点是 $x_{\ell,n}=\ell r_n/q$，$q=(n-3)/4$，$\ell=0,\ldots,q$。

对固定区间的 $N+1$ 个节点，由式 (1) 和假设可知 $\max_\ell\|H_n(x_\ell)\|\le e^{C_2n}$。两个扇区的 $H_n(x)$ 都是次数至多 $N$ 的向量值多项式。在 $x=1$ 使用 Lagrange 插值，每项分子的 $N$ 个因子绝对值均不超过 $1$，第 $\ell$ 项分母的绝对值为 $(2N)^{-N}\ell!(N-\ell)!$。求和得到放大率至多 $(4N)^N/N!\le (4e)^N$，故 $\|H_n(1)\|\le e^{C_3n}$。

按已审匹配与完整尾公式，取原实际物理密度 $g_n=e^{-4}H_n(1)/b$，按真实相位合并两扇区。前 $n$ 层的 Fock 匹配误差投影为零。从第 $n$ 层以后，令 $\nu=11/2$，合成与源尾分别由
$$
 \|H_n(1)\|\sqrt{\sum_{j>n}\frac{\nu^j}{j!}},\qquad
 5\sqrt{\sum_{j>n}\frac{j^2\nu^{j-1}}{j!}}
$$
控制。两级数的相邻项比对充分大 $n$ 一致小于 $1/2$。结合 Stirling 公式和上述指数预算，存在 $C_0\ge1,C_1$ 使 $\|g_n\|\le e^{C_0 n}$，且 $\|\bar U_1-P^*g_n\|\le\exp[-\tfrac12n\log n+C_1n]$。给定充分大实预算 $R$，选最大的指定二倍奇阶 $n\le \log R/C_0$。其下一阶为 $2n+1$，故 $n\ge\log R/(3C_0)$ 对大 $R$ 成立。此时 $g_n$ 符合预算，且 $\log n\ge\tfrac12\log\log R$，所以例如 $c=1/(24C_0)$ 适用于全部充分大实预算。$\square$

## 证据与首个未证估计

对 $n=3,5$、四块和 $x=0,1/2$ 的 16 个实际矩阵实例，用有理 Taylor 右端复算式 (2)。每个实例校核一个固定测试向量和最小二次型回接。解析式 (1) 的范围不依赖这批数值。

运行 997a8892 在 $n=7,15,31$、四块以及 $x=0,1/(2n),1/2$ 的 36 个点上给出非负的最小二次型回接。这 36 个点中，最小的对照旧格点加权下界为 $5.0653315810562\times10^{-7}$。终端日志 SHA-256 为 362aed7520b8e264ca370aa052d2c318a314a2ae6eed067eb5c973c8253c8ba4，检查器提交为 68497705953fedfeaf6e7472509e250c9854d3ed。全阶条件仍需在四块和所有指定节点证明真实旧矩的低负质量可行回接。正的旧矩本身可有线性增长的最坏回接代价，见[精确最坏代价](../cobalt_bernstein_lift_cost_v01/README.md)。

| 直接输入 | 实测 SHA-256 |
|---|---|
| [实际四块 Gram 和源](../director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [实际 Jacobi 矩反演复核](../jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [相邻阶实际回接](../cobalt_bernstein_elevation_response_v01.md) | eaba0c911ace2fa4ada39aab5e4653b45198a6aede86b118c270e06e5e88b2f8 |
| [相邻阶回接复核](../bernstein_elevation_response_independent_review_v01.md) | 46e2fe290b84ea03917213cd5ddafb8ff5f951cc602731572d1893a0823b9854 |
| [衰减判据](../cobalt_attenuated_source_nodes_v01.md) | f418f359aa8905bd922223da737b2c14325d67505925d891157ee4fd537130ad |
| [衰减判据复核](../attenuated_source_nodes_independent_review_v01.md) | 66c486599a8e4741e0c14c4a30d53255c2567f4267f952a1096ace7dbf4279cf |
| [完整 Fock 尾与物理读出](../cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
