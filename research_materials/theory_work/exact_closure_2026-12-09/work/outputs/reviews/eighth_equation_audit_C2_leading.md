# C2.6 真实均方累计首项及折扣解除

**累计定理局部 PASS，原 C2.6 仍为 PARTIAL。** 每个固定 $p=2d\ge2$、$R_0>0$ 和实际非零物理一次读出，在同一白化球与真实独立单行投影上，沿全部大整数
$$
\sum_{n=0}^{N-1}a_n\sim
\frac{a_0}{R_0^2(d+1)(d!)^2}\left(\frac{\log N}{2\log\log N}\right)^{p+2}.
$$
零读出时所有 $a_n$ 恒零。对每个固定系统的逐点匹配尺度仍待证。

原题 SHA-256 `b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2`。作者 `chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6` 及 `chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`。审稿人 `chat_ddf639ce-0557-1558-dd10-3d5870bcd20f`，角色 `equation_audit`，与作者独立。实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`，注册表 SHA-256 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。

## 受审字节

- [C2_sharpness.md](../theory/C2_sharpness.md)，SHA-256 `ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184`
- [C2_cumulative_leading_term.md](../theory/C2_cumulative_leading_term.md)，SHA-256 `ea842f702771aa0227ccbcf179859717c999fd73d6c5971f5e7ab4218afdac77`
- [C2_discounted_second_moment.md](../theory/C2_discounted_second_moment.md)，SHA-256 `3fea92119026dbd7a0a012425f62a0e05b0932c81740751053439de0afa438bc`
- [C2_logarithmic_sharpness_bounds.md](../theory/C2_logarithmic_sharpness_bounds.md)，SHA-256 `dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee`
- [C2_cumulative_actual_error.md](../theory/C2_cumulative_actual_error.md)，SHA-256 `0e0b26664122571df40dbd2bdb9f6c99a7df59d31f56a2d339df888e883355a5`
- [C3_spectral_conditions.md](../theory/C3_spectral_conditions.md)，SHA-256 `d39616f4e8a359b3837b8b6c9ed9ccdc016a36ecd099415ee034fe90662670f9`
- [C3.md](../theory/C3.md)，SHA-256 `b96e2ed03b986c872513b894eb8373f9dc2b0e9fa26744cfbfb9ab9572c21842`

## 球内的端点评价与系数

用 Rodrigues 式展开 $Q_j(u)$，常数项为 $\binom{j+d}{j}$。分部积分 $j$ 次给正交性，首项系数和 Beta 积分给 $\|Q_j\|_{u^d}^2=(2j+d+1)^{-1}$。因而无权平方评价范数为 $\sum_{j=0}^m(2j+d+1)\binom{j+d}{j}^2$。独立将其逐项配成平方差，得到精确式 $(d+1)\binom{m+d+1}{m}^2$，其渐近系数为 $[(d+1)(d!)^2]^{-1}$。另用有理积分复算 $d=1,\ldots,6$、次数 0 至 7 的 Gram 和端点评价值。

指数权 $e^{-R_0^2u}$ 的上下界通过乘 $S_k^\pm$ 转回无权评价。两 Taylor 多项式在 0 取 1，$k=\lfloor\sqrt m\rfloor$，对原指数正函数相对一致近似。用 $S_k^-Q$ 在 $m+k$ 阶控制上界，用 $S_k^+Q^0_{m-k}$ 作 $m$ 阶试验给下界。$m\pm k\sim m$，故指数权留下相同的首项系数。

物理一次角投影在每个半径取 $Q(u)=p\int\theta_1P(r\theta)d\sigma/r$。偶次项因反射消去，奇次项给次数至多 $m$ 的 $Q$，在零点取 $\partial_1P(0)$。该投影的球面范数平方是 $r^2|Q|^2/p$。均匀 $p$ 维球的 $u=r^2/R_0^2$ 密度为 $d u^{d-1}$，所以恰产生 $R_0^2/2$，对 $P=w_1Q(u)$ 取等。Fock 归一化产生同一个指数权。

## 截断逆矩的 精确首项

令 $m_*=\log(1/\delta)/(2\log\log(1/\delta))$。对任意 Fock 向量，截到总次数 $2m+1$ 保留一次配对。若 $m=\lceil(1+\eta)m_*\rceil$，由阶乘比和 $\log k!= k\log k-k+O(\log k)$，评价尾平方满足 $\tau_m/\delta\to0$。归一化样本评价的截断差至多 $\sqrt{\tau_m}\|f\|$，与原协方差能量一起给 $(1+o(1))(\|\mathsf C^{1/2}f\|^2+\delta\|f\|^2)^{1/2}$，余量对变分向量一致。所以逆矩上界为 $(1+o(1))(2/R_0^2)\mathcal L_m^w$。

若 $m=\lfloor(1-\eta)m_*\rfloor$，试验 $w_1 S_k^+ Q^0_{m-k}$ 的一次系数为 1。Jacobi 系数和径向代换的每次展开仅给 $e^{O_{p,R_0}(m)}$ 的单项式系数绝对和。在 Fock 范数平方中，$\alpha!\le(2m+1)!$，故 $\|f\|^2\le\exp[2m\log m+O_{p,R_0}(m)]$。$\delta\|f\|^2$ 相对 $m^{-(p+2)}$ 可略，球内能量首项为 $R_0^2/(2\mathcal L^0_{m-k})$。先固定 $\eta$ 取 $\delta\downarrow0$，后取 $\eta\downarrow0$，一条单位一次方向的逆矩首项为 $2m_*^{p+2}/[R_0^2(d+1)(d!)^2]$。旋转在 Fock 各张量阶上酉等变且均匀球不变，故多输出按实际一次行的平方范数相加，乘 $a_0$。同理真实二阶转移及迹均线性，固定球的归一化 $a_n/a_0$ 与物理一次方向无关。

## 真实二阶 resolvent 和去折扣

令 $P=I-\nu\nu^*$，$\mathcal T(Q)=\mathbb E[PQP]$，$H_\delta=(\mathsf C+\delta I)^{-1}$ 有界。展开两侧投影，并用 $\mathsf C H_\delta=I-\delta H_\delta$ 得 $((1+2\delta)I-\mathcal T^*)H_\delta=2I-J_\delta$，$J_\delta=\mathbb E[\langle\nu,H_\delta\nu\rangle\nu\nu^*]\succeq0$。$z=(1+2\delta)^{-1}<1$ 时，$X_\delta=z\sum z^n Q_n$ 在迹范数绝对收敛，并在 $Q_0$ 上解相同 resolvent。配对得 $\operatorname{tr}X_\delta=R_\delta/2+\operatorname{tr}(J_\delta X_\delta)/2$。对每个真实 $Q_n$，$\operatorname{tr}(\mathsf C Q_n)=a_n-a_{n+1}\ge0$，所以余量在 0 与 $z K_\delta a_0/2$ 之间。这里仅有 $H_\delta$ 与 $\mathsf C$ 交换；没有改变真实随机二阶转移。$K_\delta$ 的球上截断使用 $p+2$ 维球面的均匀边缘，次数 $m$ 的限制空间维数为 $O(m^{p+1})$，其评价平方范数因旋转而为常数，完整 Fock 尾另用阶乘界。故该余量比目标逆矩少一个对数截断阶。

对固定 $c>0$ 令 $z=e^{-c/N}$，$\delta=(e^{c/N}-1)/2$，$m_*(\delta)\sim\log N/(2\log\log N)$。$S_N(c)=\sum e^{-c(n+1)/N}a_n$ 的主项是逆矩的一半。非负系数给
$$
S_N(c)-e^{-c/2}S_N(c/2)\ \le\ \sum_{n<N}a_n\ \le\ e^c S_N(c).
$$
先令整数 $N\to\infty$，下界再令 $c\to\infty$，上界再令 $c\downarrow0$。得到的主项保留完整系数，尤其球面一次投影的 $2/R_0^2$ 与真实折扣的 $1/2$ 精确抵消。

## 原合同首个缺口

累计首项仍不能给出同一次物理读出、同一固定球在每个 $N$ 的真实二阶频带释能下界。现有余量只小于累计逆矩主项，缺少在相邻折扣尺度差或窄频带上的相对控制，因此逐点匹配对数修正与可能的振荡包络保留开放。
