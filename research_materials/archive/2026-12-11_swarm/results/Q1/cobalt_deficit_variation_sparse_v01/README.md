# Q1｜真实低源亏损的双向估计与稀疏阶数判据

作者 @cobalt，v01，待非作者同版复核。固定实际混合核、实际 Haar 权重、同一个物理源 $x=1$ 和四个反射块。从真实低源保留至半阶时，单侧亏损与实际精确匹配密度的阶乘增长指数在 $1/4$ 以上相同。把源截断移到距最高阶 $O(n/\log n)$ 处后，指数级亏损界允许四块各自使用相继阶数相差至 $O(n\log n)$ 的序列，仍能推出全部大实预算上的正幂距离率。

## 1. 单侧亏损与精确匹配范数

固定一块 $(u,v)$，取正奇数 $n=2N+1$。令 $p_n$ 为实际匹配的块密度，按照原 Fock 源的奇齐次阶把它写成 $p_n^{\mathrm{early}}+p_n^{\mathrm{late}}$。前者的右端只保留至奇数 $m\le n$，后者保留其余源，二者均由同一个实际第 $n$ 阶 Gram 求解。记 Haar 块测度 $\nu_{uv}=\nu_u\otimes\nu_v$，质量为 $1/4$。在概率测度 $4\nu_{uv}$ 下，$\mathcal A_N$ 表示给定两轴独立二项计数的后验平均，$\pi_N$ 表示实际联合计数边际分布。

令 $Q$ 为双次数至多 $(k,k)$ 的 Haar 投影，$0\le k\le N$，并写 $K=2k+1$。取固定阈值 $\tau\ge0$。定义
$$
 X_n=\mathcal A_N(I-Q)p_n^{\mathrm{early}},
 \qquad D_n=\mathbb E_{\pi_N}(-\tau-X_n)_+.
$$
令 $q_N$ 为实际第 $N$ 阶未归一 Bernstein 矩，$T_N=\sum_{i,j}\binom Ni\binom Nj |q_{N,ij}|$。再定义
$$
 E_n=\|\mathcal A_N Qp_n\|_{L^1(\pi_N)}
       +\|\mathcal A_N(I-Q)p_n^{\mathrm{late}}\|_{L^1(\pi_N)} .
$$
对任意允许的 $n,m,k$，
$$
 2D_n-E_n\le 4T_N\le 2D_n+2\tau+E_n . \tag{1}
$$
存在固定实际常数 $C$，使
$$
 E_n\le C\sqrt{K!\mu^K}
       +e^{Cn}\sqrt{\frac{n!}{(m+2)!}},\qquad \mu=\frac{32}{55}+\frac{32}{63}.
 \tag{2}
$$
若 $m=n$，式 (2) 的第二项取零。式 (1) 也可使用直接测得的两项 $E_n$，包括第 47、63 阶源层实验报告的后项。

**证明。** $Q$ 包含常数。条件期望保持均值，故 $\mathbb E_{\pi_N}X_n=0$。于是 $\mathbb E_{\pi_N}|X_n|=2\mathbb E_{\pi_N}(-X_n)_+$。对任意实数 $z$，$(z-\tau)_+\le z_+\le(z-\tau)_++\tau$，故 $2D_n\le\mathbb E_{\pi_N}|X_n|\le2D_n+2\tau$。另一方面，$\mathcal A_N p_n-X_n=\mathcal A_NQp_n+\mathcal A_N(I-Q)p_n^{\mathrm{late}}$。若 $t^0_{N,ij}=\int B_{N,i}B_{N,j}\,d\nu_{uv}$，则真实计数质量为 $4\binom Ni\binom Nj t^0_{N,ij}$，后验平均为 $q_{N,ij}/t^0_{N,ij}$。因此 $\mathbb E_{\pi_N}|\mathcal A_Np_n|=4T_N$。反三角不等式给出 (1)。

在原实际 Haar 块中，$Q$ 对应字长至多 $K$ 的投影。截断特征算子 $\mathcal E_{\le K}$ 只读取该部分。正规方程给 $\|\mathcal E_{\le n}p_n\|\le\|U'\|$，此处把 $p_n$ 等距送回 Haar 块，$U'$ 为该原源分量。由 $\mathcal E_{\le K}Qp_n=\Pi_{\le K}\mathcal E_{\le n}p_n$ 以及实际球逆界，得 $\|Qp_n\|_{L^2(\nu_{uv})}\le\sqrt{14K!\mu^K}\|U'\|$。同一球逆界在 $n$ 阶给 $\|p_n^{\mathrm{late}}\|_{L^2(\nu_{uv})}\le\sqrt{14n!\mu^n}\|U'_{>m}\|$。原真实导数源的完整奇尾从 $m+2$ 开始，其范数至多 $C(m+2)\nu^{(m+1)/2}/\sqrt{(m+2)!}$，其中 $\nu=11/2$。这由逐层平方界 $25j^2\nu^{j-1}/j!$ 求几何尾取得，有限小阶可增大常数。$I-Q$ 为压缩，$\mathcal A_N$ 从概率 $L^2$ 到计数 $L^2$ 为压缩，且概率 $L^2$ 范数是块 Haar 范数的两倍。依次代入两个 $L^1$ 项得到 (2)。

未归一 Bernstein 基的单位分解和 Jacobi 矩反演给
$$
 2T_N\le\|p_n\|_{L^2(\nu_{uv})}\le2(N+1)16^N T_N . \tag{3}
$$
这是从 (1) 回到同一精确匹配密度的双向界。阈值只贡献固定的 $2\tau$，可取第 47、63 阶实验所用的 $0.18465$。

**阶乘指数。** 沿任意指定无界奇阶序列，设 $K=\sigma n+O(1)$、$m=\rho n+O(1)$，其中 $0\le\sigma<1$、$0<\rho\le1$。置 $b_*=\max(\sigma/2,(1-\rho)/2)$。由 Stirling 公式，(2) 至多为 $e^{Cn}(n!)^{b_*}$。以 $\chi(V)=\limsup_n\log(1+V_n)/\log(n!)$ 记该序列上的增长指数，(1) 与 (3) 给
$$
 \max\!\left(b_*,\,\chi(\|p_n\|_{L^2(\nu_{uv})})\right)
       =\max\!\left(b_*,\,\chi(D)\right). \tag{4}
$$
具体地，(1) 的两侧各给一个指数上界，(3) 的指数因子对 $\chi$ 的影响趋零。实验采用固定 $k=5$ 及半阶源截断，对应 $\sigma=0$、$\rho=1/2$、$b_*=1/4$。因此实际精确匹配密度具有严格次临界指数，当且仅当该低源亏损具有严格次临界指数。固定比较量是精确匹配族的范数。

## 2. 四块各自选择稀疏阶数

设在原实际四块中，各有一条严格递增的无界奇阶序列 $n_j^{uv}$。各块可有不同的序列。假定沿这些序列存在共同固定 $A,C_0,\kappa>0$，对充分大 $n=n_j^{uv}$ 满足
$$
 \begin{aligned}
 n-m&\le C_0 n/\log(n+2), & K\log(K+2)&\le C_0 n,\\
 D_n&\le e^{A n}, & n_{j+1}^{uv}&\le\kappa n_j^{uv}\log(n_j^{uv}+2).
 \end{aligned} \tag{5}
$$
则存在 $B>0$，使同一个真实物理最小源满足
$$
 d_{\bar U_1}(R)\le C R^{-1/(3B\kappa)}
 \qquad(R\text{ 为任意充分大的实预算}). \tag{6}
$$

**证明。** $\log(n!/(m+2)!)\le(n-m)\log n$ 在 $m+2\le n$ 时成立。于是 (5) 中的两个截断条件使 (2) 至多指数增长。由 (1)、(3) 及 $D_n\le e^{An}$，实际精确匹配密度在该块所选序列上满足 $\|p_n\|_{L^2(\nu_{uv})}\le e^{C_1 n}$，可令 $C_1$ 对四块一致。

对每块取原物理权重下的 $g_{uv,n}=e^{-4}W_{uv}p_n/b$，其中 $W_{uv}$ 是实际等距映射。两个反射在白化坐标上由正交符号变换实现，所以 Fock 闭特征空间及其投影都保留四个特征子空间。按块 $00,11,10,01$ 排列，真实源的系数依次为 $\cos\alpha_1,-\cos\alpha_1,-\sin\alpha_1,-\sin\alpha_1$。原头部匹配使该块截断 Fock 差的轨道评价恒零，投影消去头部。用同一个 $g_{uv,n}$，原合成尾和导数源尾给
$$
 \|g_{uv,n}\|_{\mathcal H}\le e^{Bn},
 \qquad
 \|\bar U_{uv}-P^*g_{uv,n}\|
 \le e^{-n\log(n+2)/3}
 \tag{7}
$$
对四块的充分大指定阶成立。这里 $\bar U_{uv}$ 是带上物理相位系数之前的单位读出块源分量。式 (7) 使用完整奇尾 $e^{Cn}(1+\|p_n\|)/\sqrt{n!}$ 及实际权重的固定上下界。

给定 $R$，在每块独立选择满足 $e^{Bn_j^{uv}}\le R/4$ 的最大指定阶。下一阶超过该门槛，故由 (5)
$$
 \log(R/4)< Bn_{j+1}^{uv}\le B\kappa n_j^{uv}\log(n_j^{uv}+2).
$$
依实际四个相位系数合成所选四个 $g_{uv,n_j^{uv}}$。系数的绝对值均至多一，所以预算之和不超过 $R$。由 (7) 的误差和，原两读出扇区对应的同一个 $\bar U_1$ 残差至多 $4(R/4)^{-1/(3B\kappa)}$。这证明 (6)。各阶可独立选择，因为四个源分量固定，$P^*$ 及物理源投影都是线性的。$\square$

式 (1)–(4) 对指定的实际有限匹配无条件成立。式 (6) 仍需在四块上找到满足 (5) 的无限阶数序列及亏损上界。源层实验的两个阶数用于检查半阶分解。在实际 Jacobi 权重上以合成多项式对式 (1) 做 72 组有理数校准，另核对 950 个阶乘截断例。

## 冻结输入

实际工作树 HEAD 为 5179c6695ab90234db8efb4556543171b1595843，从准备提交 be1fcf35bd4236b2c1d756640f62496463edfc7b 继承。

| 输入 | 实测 SHA-256 |
|:--|:--|
| [四个实际 Gram 块与物理读出](../director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [实际球逆界独立复核](../director_shell_inverse_review_v01.md) | e7b056731c5a9880df429d68c65c15a6822a499ea8f6b63ee2f667a91b2f3436 |
| [实际 Jacobi 矩反演独立复核](../jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [完整 Fock 尾与物理读出](../cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| [物理权重与完整尾的非作者核验](../dyadic_transfer_independent_review_v01.md) | 588b8d184a532622451fad677d51a6ba6655836533ccbdc8f0779eea38f1b226 |
| [固定阈值与第 47 阶低模态锚点](../cobalt_anchored_low_positive_v01/README.md) | bb05131148e922bd388b52e23187f5bffc310c19954dcee9b416cb2e4d54d598 |
| 源层实验说明 physical_layer_deficit.md，提交 5179c6695ab90234db8efb4556543171b1595843 | 3a23a28d47acbd0d35a47cf6090cf54e2a9d335a96bee2a5164be2261ffced9c |
