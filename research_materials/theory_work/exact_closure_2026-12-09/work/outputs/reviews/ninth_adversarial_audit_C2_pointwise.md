# C2.6 固定物理目标的径向谱及上包络对抗审查

审查者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，角色 adversarial_audit。受审稿作者为 cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。审查者未参与受审命题的推导。实际 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c，注册表实测 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

**子结论 PASS，C2.6 父合同保持 PARTIAL。** 绑定原题 b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2 及受审正文 ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60。对全部固定偶数 $p\ge2$、$R>0$ 和非零真实一次目标，审查通过全大整数上界 $a_N/a_0=O(M_N^{p+1}/N)$、上界同阶可达子序列、谱隙子序列上归一化趋零、全大整数下界 $a_N/a_0\gtrsim M_N^{p-1}/N$。其中 $M_N=\log N/\log\log N$，常数依赖固定 $p,R$。匹配的精确下包络仍待证明。

## 对象及径向范数压力点

实际标签为 $BZ$，实际 $w=G^{1/2}Z$ 的分布是均匀球，$W_g=BG^{-1/2}\pi_1$，零初值、单位增益、独立单行重启。旋转提升使同一 $\mathcal T$ 与共轭作用交换，单位一次向量互相可达。线性地对实际物理一次行的秩一外积求和，得 $a_N=a_0 h_{p,R}(N)$。$a_0=0$ 时过程零。方向归约只改变证明的表示，物理标签和算子都由原模型固定。

Fischer 内积中乘 $\|w\|^2$ 的伴随为拉普拉斯算子。对 $\psi_i=(e\cdot w)\|w\|^{2i}$，直接求导给 $\Delta\psi_i=4i(i+d)\psi_{i-1}$，其中 $p=2d$。迭代伴随性给 $\|\psi_i\|^2=4^i i!(d+1)_i$。齐次次数不同而正交。一次角分量沿同一 $e$ 的闭空间约化 $\mathsf C$。对齐次次数 $r$ 的测试张量，角平均 $\int(v\cdot\omega)^r(e\cdot\omega)\,d\sigma$ 在偶 $r$ 为零，在奇 $r$ 由对 $\int(v\cdot\omega)^{r+1}d\sigma$ 求方向导数给 $(e\cdot v)\|v\|^{r-1}$ 的倍数。有限向量上成立，再以协方差有界性延拓。$u=\|w\|^2/R^2$ 的密度为 $du^{d-1}$，角平方平均 $1/p$，故实际径向矩阵系数为 $(R^2/2)c_ic_j\int_0^1 u^{i+j+d}e^{-R^2u}\,du$。矩阵确实来自真实归一化 Fock 特征。

## 可逆性、相邻谱隙与实际目标权重

首一正交多项式 $P_j$ 的根在 $(0,1)$，否则以内部变号根的乘积作低次测试，与严格正权正交矛盾。于是 $|[u^i]P_j|\le\binom ji$。同时 $(d+1)_j/(d+1)_i\ge j!/i!$ 给 $c_j/c_i\le (R^2/2)^{j-i}i!/j!$。三项递推系数 $b_i=\langle uP_i,P_i\rangle/h_i$ 与 $a_i=h_i/h_{i-1}$ 都在 $[0,1]$，后一上界由首一试向量 $uP_{i-1}$ 得到。逆换基的次数亏损计数至多 $[z^{j-i}](1+z+z^2)^j\le\binom{2j}{j-i}$。若 $r=j-i$，则
$$
\frac{i!}{j!}\binom{2j}{r}
=\frac1{r!}\prod_{\ell=0}^{r-1}\frac{2j-\ell}{j-\ell}
\le\frac{4^r}{r!}.
$$
因子非减，前 $r$ 项几何平均至多前 $j$ 项几何平均，其全积 $\binom{2j}{j}\le4^j$。于是 $U,U^{-1}$ 的两边 Schur 行列和界分别为 $e^{R^2/2},e^{2R^2}$。它们在有限序列上互逆，再由连续性延拓。这里无须假定高阶换基接近恒等矩阵。

$U^*\mathsf C U=\operatorname{diag}\Lambda$。以首一多项式最小范数性比较 $u^d e^{-R^2u}$ 和 $u^d$，范数平方相差介于 $e^{-R^2}$ 至 1。后者的 $h_j^{(0)}=[(2j+d+1)\binom{2j+d}{j}^2]^{-1}$ 可由冻结依赖的 Rodrigues 分部积分和首项系数复得。其相邻比为固定正上下界，乘 $c_{j+1}^2/c_j^2$ 得 $\Lambda_{j+1}/\Lambda_j\asymp(j+1)^{-2}$。尾项最终严格下降并小于所有有限前缀项，故排序不移动足够大的索引。由有界可逆同余的极小极大界，$\lambda_j\asymp\Lambda_j$，进而 $\lambda_{j+1}/\lambda_j\asymp j^{-2}$、$-\log\lambda_j=2j\log j+O(j)$。相邻常数虽可依赖 $R,p$，取 $j$ 足够大后仍给严格分离。

对权 $u^d e^{-\rho u}$ 的首一多项式逐式微分正交条件，得 $\partial_\rho P_i=a_iP_{i-1}$。端点符号交替。用三项递推在零点的等式，$a_i|P_{i-1}(0)|/|P_i(0)|<b_i\le1$，故 $\log|P_i(0)|$ 关于 $\rho$ 的下降速率小于 1。结合 Jacobi 常数项和范数，$|P_i(0)|^2/h_i\asymp (i+1)^{p+1}$，且权比较常数与 $i$ 无关。写 $t_i=\langle g,Ue_i\rangle=c_iP_i(0)$，得 $t_i^2\asymp\Lambda_i(i+1)^{p+1}$。

设 $\mathsf M=U^*U$，单位径向特征向量为 $v_j$，$y=U^{-1}v_j$。广义方程 $\Lambda y=\lambda_j\mathsf M y$ 中 $\|U\|^{-1}\le\|y\|\le\|U^{-1}\|$。前块用 $\min_{i<j}\Lambda_i=\Lambda_{j-1}$（大 $j$）反解，得 $\|y_{<j}\|\le\lambda_j\|\mathsf M\|\|y\|/\Lambda_{j-1}=O(j^{-2})\|y\|$。后块的 $\mathsf M_{hh}-\Lambda_h/\lambda_j$ 保有正下界 $\|U^{-1}\|^{-2}/2$（大 $j$），其逆可消去整个后块，给 $\|y_{>j}\|\le C(|y_j|+\|y_{<j}\|)$。由此 $\|y\|\le C'|y_j|+O(j^{-2})\|y\|$。吸收后有 $0<c\le |y_j|\le C$，不依赖特征向量的相位。

前块第 $i$ 坐标还满足 $|y_i|\le \lambda_j\|\mathsf M\|\|y\|/\Lambda_i$。选固定起点使 $\Lambda_{i+1}/\Lambda_i\le1/4$，反向几何求和对 $\sum_{i<j}\Lambda_i^{-1/2}$ 给 $O(\Lambda_{j-1}^{-1/2})$，有限项并入同一常数。乘 $j^{(p+1)/2}\lambda_j$ 得前块权重和至多 $C|t_j|/j$。后块的 $\sum_{i>j}\Lambda_i(i+1)^{p+1}$ 也以从 $j+1$ 开始的首项几何控制。以 $\|y\|$ 乘其平方根给 $C|t_j|/j$。两个边界和同时为 $o(|t_j|)$，中央项的相位相消最多损失这两项。因此 $\big|\langle g,v_j\rangle\big|^2\asymp\lambda_j j^{p+1}$。这里只用一个约化方向块；其他角块的可能谱重合不改变该初始物理行的谱测度。

## 带符号转移的合法比较和谱隙吸收

实际 $\xi_n(D)=\operatorname{tr}(Q_n\mathbf1_D(\mathsf C))$ 是正测度。展开 $PQP$，与谱投影配对，两个交叉项的和恰为 $-2s\xi_n(ds)$；只让谱投影和 $\mathsf C$ 交换。补偿的正测度 $\eta_n$ 的质量为 $d_n=\int f_n\,d\mu=a_n-a_{n+1}$。于是 $\xi_{n+1}=(1-2s)\xi_n+\eta_n$ 为精确有符号分解。在 $s>1/2$，该有符号项非正；由于 $\xi_n$ 自身为正，逐步的测度不等式 $\xi_{n+1}\le e^{-2s}\xi_n+\eta_n$ 仍成立。迭代只乘正的 $e^{-2s}$，无需迭代负乘子的序关系。对低谱集 $D\subset[0,1/2)$ 可另行用原非负乘子写文末精确注入展开。

设 $P=p+1$，选 $j$ 使 $\lambda_j\ge1/N>\lambda_{j+1}$。由相邻谱尺度，$j\asymp M_N$。在均值上界量 $B_N=\langle g,e^{-2N\mathsf C}g\rangle$ 中，$N\lambda_i e^{-2N\lambda_i}\le C/(N\lambda_i)$ 及反向几何和给 $i\le j$ 的 $N B_N$ 贡献至多 $C(j+1)^P/(N\lambda_j)$。对 $i>j$ 用前向几何和给至多 $C(j+1)^P N\lambda_{j+1}$。故全整数上界量为 $O(M_N^P/N)$。初始物理行逐行用方向对称性求和后给 $a_0B_N$，而非把后续 $Q_n$ 限制在一次角块。

对半径 $R$ 均匀球，白化多项式的全支持评价常数可由 $S^{p+1}$ 前 $p$ 坐标的均匀球边缘重推。球面限制多项式的评价平方和因旋转不变而恒定，等于空间维数。以球面等式消去最后变量的平方，维数 $O(D^{p+1})$。次数 $D$ 之后的 Fock 阶乘尾可以取到 $\delta\|f\|^2$，其中 $D=O(M_{1/\delta})$。归一化因子在固定球上两侧有界，故以 $\langle f,(\mathsf C+\delta I)f\rangle$ 作分母的评价对偶给 $K_\delta(w)\le C_{p,R} M_{1/\delta}^{p+1}$。对固定内点，取球内以其为中心的小立方体。一维 Legendre 值满足奇阶为零、偶阶 $|P_{2r}(0)|=\binom{2r}{r}/4^r\le(r+1)^{-1/2}$（相邻比平方比较），所以中心一维归一化评价和为 $O(D+1)$，张量化使内点评价界为 $O_w(D^p)$。用同一尾转回截断逆矩，得到 $K_\delta(w)=O_w(M_{1/\delta}^{p})$。

令 $k=\lfloor3N/4\rfloor$、$H=N-k$。早段 $n<k$ 因 $N-1-n\ge H$ 可用 $e^{-2Hs}\le(1+Hs)^{-1}$。将全半径评价上界积分，并用 $\int\sum_{n<k} f_n\,d\mu\le a_0$，得 $E_N\le C a_0 M_N^P/N$。晚段只需 $\sum_{n\ge k}^{N-1}d_n=a_k-a_N$，于是 $2a_N\le a_k+a_0B_N+E_N$。令 $D(w)=\sum_{n\ge0} f_n(w)$。Tonelli 给 $\int D\,d\mu\le a_0$。边界的体积分布质量为零，$K_{1/H}(w)/M_H^P$ 在内点趋零，且全支持有统一上界，故由 $D(w)$ 支配得 $E_N=o(a_0 M_N^P/N)$。

对 $N$ 用 $N/(a_0M_N^P)$ 归一化，前段误差 $a_k$ 的系数至多 $N/(2k)$，对充分大 $N$ 统一小于任取的 $\rho\in(2/3,1)$。向下递推和有限初段给全大整数的有界归一化上界。对 $\widehat N_j=\lfloor j/\lambda_j\rfloor$ 考察固定比例 $b>0$ 的前缀，其 $N\lambda_j\asymp_b j$、$N\lambda_{j+1}=O_b(j^{-1})$，前述两段 $B_N$ 的归一化界均趋零。逐次下取整在固定次迭代中只产生 $O(1)$ 的索引扰动，仍落在同一谱隙。先固定迭代次数 $m$ 令 $j\to\infty$，再令 $m\to\infty$，残项不超过 $C\rho^m$，所以该谱隙子序列的归一化量趋零。该论证只需要固定次递推的谱隙性质。

## 下界量词及父问题范围

独立性给均值误差 $(I-\mathsf C)^N g$。Jensen 使其平方范数成为真实均方的下界。对 $0<\lambda\le1/2$，$(1-\lambda)^{2/\lambda}\ge1/16$，因此 $\lfloor1/\lambda_j\rfloor$ 序列上的第 $j$ 项给同阶均方下界 $a_N/a_0\gtrsim M_N^P/N$。该序列最终严格递增。对任意足够大的整数 $N$ 仍取 $\lambda_j\ge1/N>\lambda_{j+1}$，由相邻比有 $\lambda_{j+1}\gtrsim1/(Nj^2)$ 且 $(1-\lambda_{j+1})^{2N}\ge1/16$，故 $a_N/a_0\gtrsim M_N^{p-1}/N$。如需覆盖 $M_N$ 已定义的有限初段，可缩小固定常数，因为同一个 Jensen 谱权给每个有限 $N$ 的正下界。上界与可达子序列也推出最优纯幂指数的上确界为 1，且端点未取到。

本回执的下包络缺口定位在谱隙内 $\sum_{n<N}\int f_n(w)\langle\nu(w),\mathbf1_D(\mathsf C)(I-2\mathsf C)^{N-1-n}\nu(w)\rangle\,d\mu(w)$ 的匹配尺度。这里需要控制真实二阶注入的全角分量贡献，现有 $M_N^{p-1}/N$ 与谱隙子序列的 $o(M_N^{p+1}/N)$ 留有间距。本次判定使用解析证明，有限维实例的特征值和谱权数值仅可作相应实例复核。

