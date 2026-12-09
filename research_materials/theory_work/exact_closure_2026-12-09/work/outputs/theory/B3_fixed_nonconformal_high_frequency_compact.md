# B3.6｜固定非保角双频的高频简化引理

## 结论与范围

在一个固定的实际双频系统上，取实际 Haar 算子 $\mathcal A$、实际标签 $y$，令 $\mu$ 为 $u=\mathcal A^{-1/2}y$ 关于 $\mathcal A$ 的谱测度。记 $\mu_k=\mu((2^{-k-1},2^{-k}])$，$W_k=(1+k)/\log(e+k)$。若该旋转满足指数为 $\sigma$ 的多项式小除数界，则有以下两条充分条件：

1. $\sum_{k\ge0}W_k^{2\sigma}\mu_k<\infty$ 推出[一般度量强迫稿 (11)](B3_matchedrow_general_metric_forcing.md) 所需的实际 $B(v)$ 平方积分尾趋零。
2. 较弱的 $W_k^{2\sigma}\mu_k\to0$ 已足以使同稿 (10) 的高频部分趋零，对层数 $L$ 一致。该条件等价于下面的实际算子岭正则增量判据 (6)，不必求特征向量。

两条均是严格简化引理。下文的固定实例有严格正的保角与反保角交叉分量，小除数可取 $\sigma=2$，故所需权重是 $W_k^4$。尚未证明该实例的真实 $\mu$ 满足任一条件。[跨块稿第 70–76 行](B3_general_metric_cross_block.md#3-真实初值高频积分与下一个缺口)所指出的谱尾缺口因而缩小为 (6)，仍未闭合。证明不分固定总次数，也不使用参考核的源向量。

## 固定系统与实际半阶源

取 $\rho=\sqrt[3]{2}$、$\alpha=2\pi(\rho-1,\rho^2-1)$，令 $\theta_t=(t-1)\alpha$、$x_t=(\cos\theta_{t,1},\cos\theta_{t,2})$。真实递推是 $x_{t+1,j}=2\cos(\alpha_j)x_{t,j}-x_{t-1,j}$，初态由同一公式给出。令 $z_t=(x_t,x_{t-1})$，标签为 $y_t=x_{t+1}$。在 $z(\theta)$ 的两平面坐标 $v_j(\theta)=(\cos\theta_j,\sin\theta_j)$ 中指定实际度量：对角块均为 $2I_2$，交叉块为 $\tfrac12 I_2+\tfrac14\operatorname{diag}(1,-1)$，另一块是其转置。每个 $\sin\alpha_j\ne0$，故两平面坐标到实际相邻状态的映射可逆，拉回给出固定 $G\succ0$；交叉块范数 $3/4<2$ 给出正定性。实际核的指数含有 $\tfrac12\cos(\theta_1-\varphi_2)$ 和 $\tfrac14\cos(\theta_1+\varphi_2)$，以及交换平面后的两项。实际标签按分量证明即可。

由 $1,\rho,\rho^2$ 的有理独立性，闭包是 $\mathbb T^2$。对 $h=(h_1,h_2)\in\mathbb Z^2\setminus\{0\}$，选择整数 $n$ 使 $h_1\rho+h_2\rho^2-n$ 的绝对值等于 $h\cdot\alpha/(2\pi)$ 到最近整数的距离。这个非零代数整数的范数绝对值至少为 1，另两个共轭的绝对值均至多 $C(1+|h|_1)$。由单位圆上的弦长估计，$\lambda_h=e^{ih\cdot\alpha}$ 满足 $|1-\lambda_h|\ge c(1+|h|_1)^{-2}$。以下推导保留一般 $\sigma$，适用于同样的四维双频设置、任意固定正定实际度量和满足该小除数界的稠密旋转。

记 $m$ 为 Haar 概率测度，$w(\theta)=G^{1/2}z(\theta)$，$\Phi_\theta=(w(\theta)^{\otimes n}/\sqrt{n!})_{n\ge0}$ 为实际对称 Fock 特征。沿用一般度量强迫稿的 $\xi_\varphi^2=\|\Phi_\varphi\|^{-2}$、$q_G(\theta,\varphi)=\xi_\varphi^2\langle\Phi_\varphi,\Phi_\theta\rangle$、$d_G(\theta)=\int q_G(\theta,\varphi)\,dm(\varphi)$。在实际详细平衡空间 $\mathcal H=L^2(d_G\xi^2\,dm)$ 中，令 $P a=d_G^{-1}\langle a,\Phi_\theta\rangle$。则 $P^*F=\int\Phi_\varphi \xi_\varphi^2 F(\varphi)\,dm(\varphi)$，$\mathcal A=PP^*$。详细平衡与行和为 1 给出 $0\le\mathcal A\le I$：正性来自因子分解，收缩性来自逐行 Jensen 不等式及 $d_G\xi^2\,dm$ 的不变性。$P$ 的像稠密，因为每个 Fourier 角色是实际白化坐标的有限多项式，而 $d_G$ 正且有界、有界离零。因此 $\mathcal A$ 无核。

对每个物理读出分量，写 $y(\theta)=\ell\cdot w(\theta)$。令对称 Fock 空间的创建算子 $C_\ell$ 从第 $n$ 阶到第 $n+1$ 阶等于 $\sqrt{n+1}\operatorname{Sym}(\ell\otimes\cdot)$，令

$$
a_y=\int \xi_\varphi^2\, C_\ell\Phi_\varphi\,dm(\varphi).
$$

若 $R=\sup_\varphi\|w(\varphi)\|$，则 $\|C_\ell\Phi_\varphi\|^2\le\|\ell\|^2\sum_{n\ge0}(n+1)R^{2n}/n!<\infty$，该积分在实际 Fock 空间内存在。逐阶配对得 $\langle C_\ell\Phi_\varphi,\Phi_\theta\rangle=y(\theta)\langle\Phi_\varphi,\Phi_\theta\rangle$，即 $Pa_y=y$。写极分解 $P=\mathcal A^{1/2}U$，于是 $u=Ua_y=\mathcal A^{-1/2}y$，$\mu(S)=\|E_{\mathcal A}(S)u\|_{\mathcal H}^2$。在本例没有静态分量；乘以 $d_G$ 给出到高频稿 §4 加权空间的等距，因此这是该稿式 (6) 对应的真实源谱测度。

## 证明

**1. 实际强迫的截断只损失 $K^\sigma$。** 令 $p=-1/2+iv$，$F_p=(I+p\mathcal A)^{-1}y$，$R_p=d_G F_p$。由 $P(P^*P)=\mathcal A P$，

$$
R_p(\theta)=\langle (I+pP^*P)^{-1}a_y,\Phi_\theta\rangle .
$$

$0\le P^*P\le I$ 给出括号内向量的范数至多 $2\|a_y\|$，与 $v$ 无关。$w$ 的 Fourier 角色均在 $|h|_1\le1$ 内，因此第 $n$ 阶 Fock 项的角色均在 $|h|_1\le n$ 内。令 $\Pi_K$ 截取 $|h|_1\le K$。逐阶估计并用阶乘下界，得到对任意固定 $s$，

$$
\|(I-\Pi_K)R_p\|_{H^s(m)}
\le C_s\sum_{n>K}(1+n)^s R^n/\sqrt{n!}
\le C_s e^{-cK\log(K+2)} .
\tag{1}
$$

这里截断的是 $R_p=d_G F_p$；$F_p$ 自身含行分母的倒数，无需对它假设阶乘 Fourier 尾。

对一般度量强迫稿 (3) 定义角色求和泛函
$$
\mathcal G_\theta f=\sum_{h\ne0}\widehat f(h)
\frac{1-\lambda_h e^{ih\cdot\theta}}{1-\lambda_h}.
$$
在 $s>\sigma+1$ 时，Cauchy–Schwarz 和二环面角色计数给出 $\sup_\theta|\mathcal G_\theta f|\le C_s\|f\|_{H^s}$。若 $f$ 支撑在平移角色盒 $l+\{|h|_1\le K\}$，则有较强的 $\sup_\theta|\mathcal G_\theta f|\le C(1+K+|l|_1)^\sigma\|f\|_2$。事实上，盒内互异相位及其与 1 的距离都有间隔下界 $\delta=c'(1+K+|l|_1)^{-\sigma}$；前者对角色差应用小除数界。以到 1 的弧距排序时，第 $j$ 个非平凡相位的距离至少 $c''j\delta$，因为两侧每段长度 $r$ 的弧至多容纳 $O(1+r/\delta)$ 个点，且最近点离 1 至少 $\delta$。故盒内 $\sum_{h\ne0}|1-\lambda_h|^{-2}\le C\delta^{-2}\sum_{j\ge1}j^{-2}$；再作 Cauchy–Schwarz 即得。

式 (3) 的实际分子为
$$
b_p(\theta)=(\mathcal A F_p)(\theta)\,\mathcal G_\theta(q_G(\theta,\cdot))
-\mathcal G_\theta\big([q_G(\theta,\cdot)/d_G]R_p\big).
$$
第一项由 $C\|F_p\|_{\mathcal H}$ 控制，因为核平滑且 $\mathcal A:L^2(m)\to L^\infty(m)$ 有界。第二项对 $\Pi_K R_p$ 将固定乘子 $q_G(\theta,\cdot)/d_G$ 作 Fourier 展开：第 $l$ 项移到上述平移盒，乘子的 Fourier 系数关于 $\theta$ 一致在权 $(1+|l|_1)^\sigma$ 下绝对可和。这是因为 $d_G$ 正且实解析，固定核在紧致相位上光滑。对 $(I-\Pi_K)R_p$ 用固定乘子的 $H^s$ 有界性和 (1)。$\|R_p\|_2\le C\|F_p\|_{\mathcal H}$，故
$$
B(v)=\|b_p\|_\infty
\le C(1+K)^\sigma\|F_p\|_{\mathcal H}+C e^{-cK\log(K+2)} .
\tag{2}
$$
取 $K=\lceil A\log|v|/\log\log|v|\rceil$，$A$ 固定充分大，便可把余项压到 $C|v|^{-2}$。

**2. 谱壳给出显式平方积分尾。** 谱定理给出
$$
\|F_p\|_{\mathcal H}^2=\int_{(0,1]}
\frac{\lambda}{(1-\lambda/2)^2+v^2\lambda^2}\,d\mu(\lambda).
$$
对 $2^j\le |v|\le 2^{j+1}$，将 $(0,1]$ 分成定义 $\mu_k$ 的谱壳。由于 $1/2\le1-\lambda/2\le1$，被积式乘 $|v|$ 后在第 $k$ 壳与 $2^{-|j-k|}$ 双边可比，常数一致。因此
$$
|v|\|F_p\|_{\mathcal H}^2\asymp D_j,\qquad
D_j=\sum_{k\ge0}2^{-|j-k|}\mu_k .
\tag{3}
$$
由 (2)–(3)，对足够大的整数 $J$，
$$
\int_{|v|\ge 2^J} B(v)^2\,dv
\le C\sum_{j\ge J}W_j^{2\sigma}D_j+C2^{-3J}.
\tag{4}
$$
由于 $W_j$ 递增，且在 $j\ge k$ 时 $W_j/W_k\le (1+j)/(1+k)$，故 $W_j/W_k\le 1+|j-k|$。在全和上交换非负求和，得到 $\sum_jW_j^{2\sigma}D_j\le C\sum_kW_k^{2\sigma}\mu_k$。低频有界，故第一条充分条件成立。该条件可等价写成 $\int W(\log_2(1/\lambda))^{2\sigma}\,d\mu(\lambda)<\infty$，其中 $W(t)=(1+t)/\log(e+t)$。

**3. 式 (10) 只需局部谱壳判据。** 同一个权重比界给出
$$
W_j^{2\sigma}D_j\to0
\quad\Longleftrightarrow\quad
W_k^{2\sigma}\mu_k\to0 .
\tag{5}
$$
必要性取 $k=j$；充分性把加权谱壳序列延为在负整数上为零，与可和序列 $C2^{-|n|}(1+|n|)^{2\sigma}$ 卷积，再用支配收敛。由 (2)–(3)，(5) 推出 $\sup_{|v|\ge V}|v|^{1/2}B(v)\to0$。按一般度量强迫稿 (10)–(11)，在 $|v|\ge K_0\sqrt T$ 上 $\|H_{T-1}(v)\|\le C\sqrt{T}B(v)$，且 $Z_T\asymp T$。将 (10) 的高频部分界为
$$
C\sup_{|v|\ge K_0\sqrt T}\bigl(|v|^{1/2}B(v)\bigr)
\;\cdot\int_{\mathbb R}\frac{\sqrt T\,|v|^{-1/2}}{\sqrt{T^2+v^2}}\,dv .
$$
变量代换 $v=Tx$ 后，右侧积分是与 $T$ 无关的有限常数：原点为 $|x|^{-1/2}$，无穷远为 $|x|^{-3/2}$。因此高频部分对所有层系数一致趋零。这里保留了 (10) 的分母，(5) 不要求 (4) 右侧可和。例如抽象谱壳质量 $\mu_k=W_k^{-2\sigma}/(1+k)$ 在 $\sigma>0$ 时总质量有限，满足 (5)，却不满足第一条条件；这个例子仅说明两种判据的差别。一般度量强迫稿的低频估计沿用原有效小除数条件。

**4. 等价的实际岭正则判据。** 在 $\mathcal H$ 中置 $\mathcal R(r)=\langle y,(\mathcal A+rI)^{-1}y\rangle$，$r>0$。由于 $y=\mathcal A^{1/2}u$，
$$
\mathcal R(r/2)-\mathcal R(r)
=\int_{(0,1]}\frac{\lambda r/2}{(\lambda+r/2)(\lambda+r)}\,d\mu(\lambda).
$$
核在 $r=2^{-j}$ 时与 (3) 使用的 $2^{-|j-k|}$ 在每个第 $k$ 谱壳双边可比。故固定实例的高频问题可归约到充分条件
$$
\boxed{\displaystyle
W_j^4\big[\mathcal R(2^{-j-1})-\mathcal R(2^{-j})\big]\ \longrightarrow\ 0 .}
\tag{6}
$$
相应的加权增量可和性保证实际平方积分尾。该表达式只含实际 $\mathcal A$ 与真实 $y$，避免直接施加无界的 $\mathcal A^{-1/2}$。

## 尚缺的估计

上面的创建算子表示证明 $\mu$ 有限，因此未加权的岭正则增量趋零。它还没有控制 (6) 中的增长权重。与[高频稿 (6)–(7)](B3_general_metric_resolvent_high_frequency.md#4-物理目标的对数谱尾与高频积分)相比，本引理只需相邻尺度上的真实谱质量趋零得足够快；若该稿的累计低谱伸缩指数界能在此系统上成立，当然会推出两条条件。当前结果未建立这两个实际谱判据，也未断言该固定系统的任意联合路径收敛。
