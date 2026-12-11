# Q1 实际源单节点稳定回接 v01 非作者逐式复核

**裁定。接受本回执所绑定的 v01。** 对实际 $x=1$、$n=2N+1$、$N\ge1$ 的四个反射块，非精确回接的式 (1)、(4)–(5) 成立。若四块在全部充分大指定二倍奇阶满足式 (2)，则原物理最小源在全部充分大实预算上满足式 (3)，包括 $\beta=0$ 的超幂界。未发现硬缺式。建议在命题首页明写 $N\ge1$，因为 $n=1$ 的基例没有前阶。式 (2) 的无限阶证据仍待证明。

审阅席 chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23，未参与受审稿推导。正文和六个直接输入的实测哈希均与冻结绑定相同。以下公式号及行号指表内受审 v01。

## 1. 实际节点、相邻阶和变分误差

实际节点 $x=1$ 对应未衰减的真实 $B=e^{-r}$。 四块稿 v02 式 (4)–(6) 给块测度 $\nu_u\otimes\nu_v$ 上的奇次 Gram 和同一偶次右端 $F_{n,1}$。设 $q_N=\int\mathcal B_N p_N\,d(\nu_u\otimes\nu_v)$ 为未归一 Bernstein 矩，则块方程按 Bernstein 系数恰为 $M_Nq_N=v_N$。$f_k$ 的系数是实际偶次核系数乘以真实 $B$ 的 **arcsine 概率矩**，在乘上物理读出之前形成。响应及范数才用对应的 Jacobi 块测度。全程对 $N$ 和 $N-1$ 都取同一个 $x=1$。

每个低层的 Bernstein 升阶算子可组合。由此得第 7–9、42 行的 $M_N=D+EAE^{\mathsf T}$、$v_N=f_N+Ev_{N-1}=Dw+EAq_{N-1}$，且 $b_N=Eb_{N-1}$。在 $N\ge1$，$A,D$ 正定。将 $\mathcal J(r)$ 展开，二次矩阵为 $M_N$、线性项为 $-2r^{\mathsf T}v_N$，所以对任意实 $r$，包括 $E^{\mathsf T}r\ne q_{N-1}$，有
$$
 \mathcal J(r)-\mathcal J(q_N)=(r-q_N)^{\mathsf T}M_N(r-q_N)\ge0 .
$$
从 $\mathcal J(q_N)\ge\|q_N-w\|_D^2$ 得
$$
 \|q_N-w\|_D\le
 \left(\|r-w\|_D^2+\|E^{\mathsf T}r-q_{N-1}\|_A^2\right)^{1/2}
 \le \|r-w\|_D+\varepsilon_N(r),
$$
即式 (4)，误差使用旧 Gram 的平方能量范数。

## 2. 有符号质量、最高新层与真实范数

第 54–66 行的旧矩有符号质量界有效。选取真实核多项式的 $\lambda_{uv}X^uZ^v$ 项给
$(D_k)_{ij,ij}\ge\lambda A^{\rm e}_{k,ij}/(2k+1)$。又 $0\le f_{k,ij}\le B_{\max} A^{\rm e}_{k,ij}$ 且 $\mathcal P(1,1)=16$，所以逐层的 $D_k^{-1}$ 能量和由 $C_\lambda$ 控制。其级数是 $\cosh(16)+16\sinh(16)$ 乘 $B_{\max}^2/\lambda$，为固定有限数。令 $z=q_K^{\mathsf T}M_Kq_K=q_K^{\mathsf T}v_K\ge0$。将右端写成按层的
$\langle D_k^{1/2}E_{K,k}^{\mathsf T}q_K,D_k^{-1/2}f_k\rangle$ 后应用 Cauchy–Schwarz，得 $z\le\sqrt{z C_\lambda}$。因此 $z\le C_\lambda$。第零层为 $\lambda b_Kb_K^{\mathsf T}$，遂有 $|b_K^{\mathsf T}q_K|\le Z=\sqrt{C_\lambda/\lambda}$，只控制有符号总质量。

最高新层 $w=D^{-1}f_N\ge0$。逐项的 $\lambda/n$ 系数比较给 $w_{ij}\le (n/\lambda)\int B\,B_{N,i}B_{N,j}\,d\nu\,d\nu$。乘以 $\binom Ni\binom Nj$ 求和，使用真实单位分解，得到
$$
 \|w\|_{b_N}=b_N^{\mathsf T}w
 \le (n/\lambda)\int B\,d\nu\,d\nu\le nB_{\max}/\lambda .
$$
这里 $x=1$ 直接给线性于 $n$ 的上界，适用的是相邻阶回执式 (4)。再写 $e=E^{\mathsf T}r-q_{N-1}$，由 $A\succeq\lambda b_{N-1}b_{N-1}^{\mathsf T}$ 得 $|b_{N-1}^{\mathsf T}e|\le\lambda^{-1/2}\|e\|_A$。结合 $b_N=Eb_{N-1}$ 及精确恒等式 $\|r\|_{b_N}=b_N^{\mathsf T}r+2\mathcal V_N^-(r)$，验证式 (5)，包括有符号质量为负的情形。

第 76 行的两个极值界正确。对允许的边际次数 $a=2i+u$、$b=2j+v$，可在 $n$ 次的四格计数中取交格 $\min(a,b)$，其余依边际及总阶补齐，全部非负。相应单项至少为 $(5/2)^n/n!$。系数非负且总和 $16^n/n!$ 给上极值。由 $b_N\ge1$ 得 $\|r-w\|_D\le\sqrt{d_{\max}}\|r-w\|_{b_N}$，并用 $d_{\min}^{-1/2}$ 将 (4) 换至 $\ell^2$，即得第 78–81 行。特别是非精确回接的直接误差因子为 $d_{\min}^{-1/2}\le (2/5)^{n/2}\sqrt{n!}$。实际带权 Jacobi 矩反演给 $\|p_N\|_{L^2(\nu_u\otimes\nu_v)}\le2(N+1)16^N\|q_N\|_2$。其指数常数保持同一个 Haar 块范数。将比例 $\sqrt{d_{\max}/d_{\min}}\le(32/5)^{n/2}$ 和线性因子吸收进 $e^{Cn}$，给式 (1)。

**阶数边界。** $N=1$ 时旧块 $M_0$ 是正标量，$E$ 为四个 $1$ 的列，所有公式有效。$N=0$、$n=1$ 可由 $M_0=\lambda$、$v_0=\int B\,d\nu\,d\nu$ 直接求得 $q_0=v_0/\lambda$，块质量为 $1/4$，故 $p_0=4q_0$。因此只需在命题第 5 行补写“$n=2N+1,\ N\ge1$”，以使回接量的定义域明确。全预算推论只使用充分大的指定阶。

## 3. 真实物理匹配、完整尾与全部大预算

式 (2) 的四块估计代入 (1) 给各自的 $e^{C'n}(n!)^\beta$ 范数。余弦用 $00,11$ 的差，正弦用 $10,01$ 的和，块等距且两项正交，所以合成的 $H_n(1)$ 仍有同指数。对一个真实读出 $Y=a^{\mathsf T}w$，取
$U'=\int B\,\partial_a\Phi(w)\,dm$、$E h=\int\Phi(w)h\,dm$。对每个 Fock 层 $j$，方向导数的配对给 $Y\,C_{j-1}B$，奇偶使 $j$ 偶数的层为零。因此 $x=1$ 的真实方程正是有限头部匹配。头部评价的全部可能模式在所匹配的奇 Fourier 扇区内，其他模式由字长与反射对称性消失。因此头部残量在所有实际轨道特征上的配对为零，经真实闭特征空间投影后消失。

沿用物理权重 $b=e^{-\|w\|^2}$、Haar 行分母 $d$，取 $g_n=e^{-4}H_n(1)/b$。它满足 $P^*g_n=e^{-4}E H_n(1)$，预算平方为 $e^{-8}\int(d/b)|H_n(1)|^2dm\le e^{-1}\|H_n(1)\|_2^2$，因为 $d\le e^{3/2}$、$b\ge e^{-11/2}$。真实最小源是 $e^{-4}\Pi_{\mathcal F}U'$，所以在同一个 $g_n$ 上只需控制完整 Fock 尾。$\|\Phi_j(w)\|\le\nu^{j/2}/\sqrt{j!}$，$\|\partial_a\Phi_j(w)\|\le j\nu^{(j-1)/2}/\sqrt{j!}$，其中 $\nu=11/2$、两方向的 $\|a\|\le1$。再用 $B\le e^{3/2}<5$，得到第 90–91 行的两个尾上界。求和包括所有 $j>n$，也就控制了实际奇尾。这两个平方级数的首项和几何余项给尾范数 $\exp[-\tfrac12 n\log n+O(n)]$。原读出按其固定余弦、正弦系数合并，真实反射使两扇区的预算及误差正交。因此式 (6) 同时保留原物理预算和同一实际源残差，未使用权重的 Taylor 近似。

对 $0<\beta<1/2$，设 $\sigma=1/2-\beta$。给定 $0<\gamma<\sigma/(2\beta)$，取 $a>\beta$ 且 $2a\gamma<\sigma$。预算包络 $\widetilde R_n=\exp(a n\log(n+2))$ 最终超过 $\|g_n\|$。指定阶的下一项是 $2n+1$，所以 $\log\widetilde R_{2n+1}=2a n\log n+O(n)$。对于 $\widetilde R_n\le R<\widetilde R_{2n+1}$，式 (6) 的残差至多为 $C_\gamma\widetilde R_{2n+1}^{-\gamma}\le C_\gamma R^{-\gamma}$。这一步解释了所给指数的因子 $2$，并覆盖每个充分大实预算。

对 $\beta=0$，取 $C_0\ge1$ 使 $\|g_n\|\le e^{C_0n}$ 最终成立。最大可用阶 $n\le\log R/C_0$ 满足 $2n+1>\log R/C_0$，故充分大 $R$ 时 $n\ge(\log R)/(3C_0)$。尾界最终为 $e^{-n\log n/4}$ 或更小，且 $\log n\ge\frac12\log\log R$。于是式 (3) 的第二支可取 $c=1/(24C_0)$。若有全序列的非负精确回接，$\varepsilon_N(r)=\mathcal V_N^-(r)=0$，即可调用这条条件推论。

## 4. 有限证据、未闭合条件与绑定

第 105 行提到的有限比较只涵盖所列阶、四块和两个 $x$。这些记录没有进入数学推导，先前实验未重跑。首个开放输入是对 **全部充分大的指定二倍奇阶、四块及真实 $x=1$** 证明满足式 (2) 的回接存在。尤其非负精确回接的全阶存在性未由有限例子决定。这里接受的是从该假设到实际预算距离率的条件判据。

| 实读文件 | SHA-256 | 使用范围 |
| --- | --- | --- |
| [director_physical_node_stable_lift_v01.md](director_physical_node_stable_lift_v01.md) | `0a38324307f02eab2ade3c0afb1c00babca86d5b3d0fe013b39ab1b8b5caea92` | 本次直接审阅 |
| [director_four_parity_gram_v02.md](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` | 实际块核、实际共同右端、两扇区 |
| [cobalt_bernstein_elevation_response_v01.md](cobalt_bernstein_elevation_response_v01.md) | `eaba0c911ace2fa4ada39aab5e4653b45198a6aede86b118c270e06e5e88b2f8` | 同一参数的相邻阶恒等式 |
| [bernstein_elevation_response_independent_review_v01.md](bernstein_elevation_response_independent_review_v01.md) | `46e2fe290b84ea03917213cd5ddafb8ff5f951cc602731572d1893a0823b9854` | 相邻阶及新基准质量的已审范围 |
| [jacobi_uniform_source_independent_review_v01.md](jacobi_uniform_source_independent_review_v01.md) | `fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e` | 真实 Jacobi 范数换算 |
| [cobalt_fock_budget_v01/method_v01.md](cobalt_fock_budget_v01/method_v01.md) | `a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512` | 实际物理预算、匹配及完整尾 |
| [cobalt_feasible_bernstein_elevation_v01/README.md](cobalt_feasible_bernstein_elevation_v01/README.md) | `bedf995a0e3c10f26702799f35c52d67074dfe126c2f8ace3e64e0c4489b26e8` | 精确可行情形的变分接口 |

