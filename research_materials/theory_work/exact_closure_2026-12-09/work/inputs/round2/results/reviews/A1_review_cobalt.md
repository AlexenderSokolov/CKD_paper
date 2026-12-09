# A1 两频可见率的独立逐式复核

**PLAN-A1 通过。** 核对者 @cobalt，受审作者 Director。受审提交 **606bd20e92739fdca7ea589795f8b636857c9abe**，Git blob **88ab11c7cce0c8a8e6209919c1fd1609c40be00b**，正文 SHA-256 **f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a**。共享稿与所列 blob 字节一致。本人撰写过原单频稿，本次签核限于两频物理谱像、窗口、截断界的两频应用及选参。Herr–Weber 的等距和系数公式采用原单频稿已有的非作者复核，并在下面核对其本域假设。[受审 A1](../A_L1_L2/A1_two_frequency_rate.md) · [单频原稿的独立审查](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/reviews/C-L2-RATE-review-prism.md)

## (A1.1)–(A1.2) 的物理谱和等距

**通过。** 在同一实际白化度量下，$w_{n+1}\cdot w_{l+1}-R^2=\sum_{i=1}^2 x_i(\cos(2\pi(n-l)\alpha_i)-1)$。故归一化指数核的 Gram 是两条圆周 Bessel 展开的乘积。每个 $p_k$ 严格为正，取 $n=l$ 得 $\sum_kp_k=1$。若 $\zeta_k=\zeta_l$，则 $(k-l)\cdot\alpha$ 为整数，与 (A1.1) 在 $k\ne l$ 时矛盾。即使原子在圆周上稠密，该可数原子测度仍与圆周长度测度奇异。以 $\zeta^n$ 与实特征 $\nu_{n+1}$ 的 Gram 相等定义等距。对每个原子，稿中 Cesàro 多项式逐点趋于其指示函数且模至多 1，故在 $L^2(\mu)$ 中收敛。有限原子支撑函数稠密，等距延拓后满射。

取内积对第一变量线性。对 $\theta=2\pi n\alpha_i$，$(a_i+i b_i)e^{-i\theta}+(a_i-i b_i)e^{i\theta}=2(a_i\cos\theta+b_i\sin\theta)$。所以 $+{\bf e}_i$ 的 $+i b_i$ 分量必须配 $\zeta_{{\bf e}_i}^{-n}$，在定义的负指数约定下符号正确。固定实算子 $D=BG^{-1/2}$ 后，$\sum_k v_k\zeta_k^{-n}=e^{-R^2/2}y_{n+1}$，正负配对使其为实。第 $j$ 个实际目标行的谱像因而满足

$$
\langle f_j,e_n\rangle_{L^2(\mu)}
=\sum_k (v_k)_j\zeta_k^{-n}
=\langle\Pi_S W_g^*u_j,\nu_{n+1}\rangle .
$$

密性给 $f(\zeta_k)=v_k/p_k$，所以 $V^2=\sum_k\|v_k\|^2/p_k$。这里只用了固定系统的真实标签与实际核。复化计算逐实输出行进行，保持其原范数。

## 系数尾与截断分子

**通过。** 右乘投影的伴随按 $P_N\cdots P_1$ 顺序作用于各目标行。谱映射后依序访问 $e_0,\ldots,e_{N-1}$。第 $n$ 个 Kaczmarz 系数 $c_n$ 的三角关系为

$$
c_n=\langle f_j,e_n\rangle-\sum_{s<n}c_s\int\bar\zeta^{\,n-s}\,d\mu .
$$

故这些系数的生成函数为 $C_\mu f_j/C_\mu1$。本域 $\mu$ 是奇异概率测度，$f_j\in L^2(\mu)$。等距给 Parseval 总系数能量，前 $N$ 次实际投影恰移去前 $N$ 个系数的能量。因此 $D_N^2=\sum_j\sum_{n\ge N}|c_{j,n}|^2$，对截断后再归一化的奇异概率测度同理成立。

当 $K\ge1$ 时保留全部目标支撑。以未归一化子测度书写，共同分子为 $C_\mu f=C_{\mu_{\rm in}}f$。改用 $\widehat\mu_K$ 时分子、分母都同乘 $P_K^{-1}$，故 $F-F_K=-F_K V_\mu{\bf1}_{\rm tail}$。原概率测度的等距给 $\|V_\mu{\bf1}_{\rm tail}\|_{H^2}=\sqrt{\tau_K}$。盘内有 $\operatorname{Re}A\ge P_K/2$。远原子的权重比至多 $4/\rho_K$，近原子通过 $B_k=A-(A-B_k)$ 得至多 $1+4/\rho_K$。因 $\rho_K\ge4d_K$，用 $H=\sum_k\|v_k\|/p_k$ 可得乘子范数上界 $H(1+d_K^{-1})$。对有限输出的向量值 $H^2$ 乘标量尾函数，该乘子界保持原常数。

## 盒大小、质量和 (A1.3)

**通过。** 盒内差分的最大范数至多 $2K$，所以模一间距下界确为 $d_K=\kappa(2K)^{-\sigma}$。任意窗口起点的相位只引入单位模因子，几何和的非对角项至多 $1/(2d_K)$。写 $D_K^{\rm box}=(2K+1)^2$ 后，有 $\sum_{k\ne l}|a_k||a_l|=(\sum_k|a_k|)^2-\sum_k|a_k|^2\le(D_K^{\rm box}-1)\sum_k|a_k|^2$。因此窗长 $m_K=\lceil(D_K^{\rm box}-1)/d_K\rceil$ 足以使非对角项总亏量至多对角项的一半。由 $\widehat p_k=p_k/P_K\ge p_k\ge\underline p_K$，窗 Gram 和至少为 $m_K\underline p_K I/2$。

复 Hilbert 空间中，对每个单位初值，能量损失等于各次修正的模平方和 $\Delta$。对第 $j$ 个方向以三角不等式界初始内积，得 $(1+\sqrt{j-1})\sqrt\Delta$。平方求和的 $c_m\le m(m+1)\le2m^2$，故窗内范数收缩因子至多 $\sqrt{1-\underline p_K/(4m_K)}\le e^{-\underline p_K/(8m_K)}$。截断初始范数为 $V/\sqrt{P_K}$，前 $\lfloor N/m_K\rfloor$ 个整窗用这个因子，余步投影收缩。结合 $P_K\ge p_0$，得到 (A1.3) 的第一项。

Bessel 首项下界在每个盒坐标上给 $\min(1,s_i)^K/K!$，相乘正是 $\underline p_K$ 中两次阶乘损失。盒外是两个坐标尾的并集，各归一化边缘的质量为 1。对每个坐标在 $K+1+j$ 阶用 $(K+1+j)!\ge(K+1)!j!$ 求和，得到 $\bar\tau_K$ 中一次阶乘的尾界及各自因子 2。这与前节的乘子估计合出 (A1.3) 的第二项，包含 $N=0$ 的边界。

## (A1.4)、指数与同一真实系统

**通过。** $V=0$ 或 $\varepsilon\ge V$ 时可取 $N=0$。否则 $\bar\tau_K$ 的阶乘衰减压过 $1+d_K^{-1}$ 的多项式增长，可先选 $K\ge1$ 使第二项严格小于 $\varepsilon/2$。此时 $\log(2V/(\varepsilon\sqrt{p_0}))>0$，按 (A1.4) 取够整窗，第一项至多 $\varepsilon/2$。原 source 依旧在顺次揭晓一条标签后更新一次，故这个充分整数计 $N=M$，谱截断不消耗额外标签。

取 $u=1/2-\eta/2$、$K=\lfloor u\log N/\log\log N\rfloor$。由 Stirling 得 $\underline p_K=N^{-2u+o(1)}$、$\bar\tau_K\le N^{-u+o(1)}$，而 $m_K^2$ 和 $(1+d_K^{-1})^2$ 是 $N^{o(1)}$。当 $N\ge2m_K$，盒内指数的绝对值至少 $\underline p_K N/(16m_K^2)=N^{\eta+o(1)}$。盒外项平方为 $O(N^{-u+o(1)})$。由 $u>1/2-\eta$ 得 $D_N^2=O_\eta(N^{-1/2+\eta})$，而 $D_N=O_\eta(N^{-1/4+\eta/2})$。两者均为同一物理目标在 $S$ 上的可见误差界。

稿末例在重排滞后坐标后有 $C_i=\begin{psmallmatrix}2c_i&-1\\1&0\end{psmallmatrix}$、$G_i=\begin{psmallmatrix}1&-c_i\\-c_i&1\end{psmallmatrix}$，$c_i=\cos(2\pi\alpha_i)$。直接相乘给 $C_i^\top G_i C_i=G_i$。两角均在 $(0,\pi)$，故 $|c_i|<1$、$G_i\succ0$，初始 $(1,0)^\top$ 的白化半径恰为 1。对最近整数所给的 $z=a+b\sqrt2+c\sqrt3$，四共轭之积等于

$$
(a^2+2b^2-3c^2)^2-8a^2b^2 .
$$

四共轭均非零。有 $bc\ne0$ 时任一共轭为零会在平方后使 $\sqrt6$ 有理。单根情形同样由其无理性排除。三个其余共轭的模至多 $(1/2+2\sqrt2+2\sqrt3)\|h\|_\infty<7\|h\|_\infty$。非零整数范数遂给 (A1.1) 的 $\kappa=7^{-3}$、$\sigma=3$。该例因此在同一合法二阶轨道、实际度量和真实物理标签下满足全部条件。[两频任务卡](../../plan/TASK_A_L1_L2_BOUNDARIES.md)
