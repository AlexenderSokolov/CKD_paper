# Q1 Bernstein 降阶矩构造 v01 非作者逐式回执

**同版接受有限构造 (1)–(3)、(7)–(19) 及条件率 (4)–(6)。** 在 $1\le m\le\sqrt N/2$ 的整数域上，构造给出实际问题的低阶精确矩、预算和完整 Fock 残差界。两个距离率各自依赖四块共用尺度上的实际 $T_N$ 上界。受审推导无硬缺式。

## 冻结版本与直接输入

下表为本席实测 SHA-256，路径相对本目录。受审稿哈希与委派指定值一致，五项依赖与原稿绑定表一致。

| 文件 | SHA-256 |
| --- | --- |
| [bernstein_compressed_moment_lift_v01.md](bernstein_compressed_moment_lift_v01.md) | `5f75ca14b2d630d98a27d07f41c246c8cd8e8314b21efdaa3a5977ec941334a1` |
| [director_four_parity_gram_v02.md](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` |
| [director_weak_moment_measure_v01.md](director_weak_moment_measure_v01.md) | `46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8` |
| [jacobi_uniform_source_attempt_v01.md](jacobi_uniform_source_attempt_v01.md) | `2509994ada11b57d86b15ba09d971daca175d010688264c0c126cb611b1e1da0` |
| [jacobi_uniform_source_independent_review_v01.md](jacobi_uniform_source_independent_review_v01.md) | `fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e` |
| [cobalt_fock_budget_v01/method_v01.md](cobalt_fock_budget_v01/method_v01.md) | `a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512` |

四块稿给出实际核、Haar 权重及 $x=1$ 的共同右端。Jacobi 稿及其回执提供原权重的多项式规范和比较用的全阶范数界。实际最小源、物理预算和 Fock 尾按预算方法稿核对。弱矩稿用于核对相同的特征坐标及条件率接口。

## (7)–(11) 加权导数、KL 余项和归一化系数

1. 记 Bernstein 坐标为 $s=(1+\cos\theta)/2$。有 $(s')^2=s(1-s)$、$s''=1/2-s$。对 $Q=p\circ s$ 两次用三角 Bernstein 不等式给 $\|Q''\|_\infty\le m^2\|p\|_\infty$，在 $[0,1]$ 上的 Markov 界给 $\|p'\|_\infty\le2m^2\|p\|_\infty$。代入链式公式得到 (7) 的 $2m^2$。
2. 固定 $0<s<1$，$D(y\|s)$ 在 $y=s$ 的零阶和一阶值均为零，二阶导数为 $1/[y(1-y)]$。Taylor 积分余项对 $y\ge s$ 的权重为 $y-t$，对 $y<s$ 翻转积分方向后为 $t-y$。两边均可用 (7) 的绝对值界比较，$y=0,1$ 由连续性包含。将 $\log u\le u-1$ 代入 KL 的两项并化简得 $D(y\|s)\le(y-s)^2/[s(1-s)]$。二项变量 $Y$ 的均值为 $s$、方差为 $s(1-s)/N$，故一阶项抵消并得到 (8)。在 Bernstein 坐标的两个端点，$Y=s$ 确定，误差为零。实际源参数始终为 $x=1$。
3. 二项下降阶乘矩保证 $\mathsf B_N$ 保持 $\mathcal P_m$。$4m^2\le N$ 时，(8) 给出的算子偏差至多 $1/2$，Neumann 级数给 (9)，包含等号边界。(10) 的归一化系数是 $\mathsf B_N^{-1}p$ 在 $1-i/N$ 的值，落点与 $B_{N,i}(s)=s^{N-i}(1-s)^i$ 的编号吻合。对两个变量分别施用该逆，得 (11) 的系数界 $4\|P\|_\infty$。恢复原未归一基时，每个张量系数只乘一次 $b_{N,ij}$，因此 (12) 恰用 (2) 的加权绝对矩和。

## (1)–(3)、(12)–(16) 四块矩与真实预算

四块共同右端为实际 $v_N(1)$。原边际为 $d\nu_u(s)=\omega_u(s)\,ds/[\pi\sqrt{s(1-s)}]$，其中 $\omega_0=s,\ \omega_1=1-s$，各质量 $1/2$。奇倍角商的有限三角和给 $\|Q_{u,a}\|_\infty\le2a+1$，包括端点。于是 $e_{u,a}=\sqrt2\,Q_{u,a}$ 在原边际下正交归一，张量基的最大值至多 $2(2a+1)(2b+1)$。(12) 给每项系数界 $8T_N(2a+1)(2b+1)$。对两下标平方求和并开方得到 $8T_NS_m$，其中 $S_m=\sum_{a=0}^m(2a+1)^2\le4(m+1)^3/3$。(13)–(14) 正是各块在 $\mathcal P_{m,m}$ 内的正交投影及精确矩匹配。

双覆盖推送 Haar 概率。乘 $W_{uv}$ 后，块范数与相应未归一 Jacobi 范数相等。余弦块为 $00-11$，正弦块为 $10+01$，四块正交，且 $\gamma_c=\cos\alpha_1$、$\gamma_s=-\sin\alpha_1$ 满足 $\gamma_c^2+\gamma_s^2=1$，故合并因子至多 $\sqrt2$。以 $\mathfrak m$ 记原 Haar 概率，预算方法稿的物理权重给出
$$
\|g_{N,m}\|_{\mathcal H}^2
=e^{-8}\int (d/b)|H_{N,m}|^2\,d\mathfrak m
\le e^{-1}\|H_{N,m}\|_2^2
$$
其中用了 $d\le e^{3/2}$、$b\ge e^{-11/2}$，从而得到 (3)。

对 $0\le k\le N$，在 $B_{k,a}$ 上乘 $[s+(1-s)]^{N-k}$ 给升阶系数 $\binom{N-k}{i-a}$。由 Vandermonde 恒等式，$\binom Ni=\sum_h\binom kh\binom{N-k}{i-h}$，其 $h=a$ 项给原稿比值位于 $[0,1]$，阶乘形式也一致。对两坐标相乘即得 (16)，含 $k=0,N$ 和越界项按零计的端点。

## (17)–(19) 真实 Fock 残差

在实际白化坐标 $w_{uv}=\sqrt{\lambda_{uv}}\,W_{uv}$ 下，次数 $d$ 的标准 Fock 坐标含系数 $\prod_{uv}\lambda_{uv}^{\eta_{uv}/2}/\sqrt{\eta_{uv}!}$，其中 $\sum_{uv}\eta_{uv}=d$。在 $d=2k+1$ 时，按两角的正弦次数奇偶归到四块，剩余因子恰为 $B_{k,a}B_{k,b}$。同类系数平方和给 $D_k^{uv}$ 对角元。四块求和得到 $(\sum_{uv}\lambda_{uv})^{2k+1}/(2k+1)!=16^{2k+1}/(2k+1)!$。由 (16) 得 (17)，无需估计全阶密度范数。联合半转令偶层合成为零，(14) 保证 $k\le m$ 时全部奇层矩逐坐标保留。

令 $n=2N+1$、$\ell=2m+1$。全阶 Gram 匹配先给出 $Z_N=\Pi_{\le n}(U'-EH_N)$ 在实际轨道上的零评价。该评价的全部可能 Fourier 模都在原奇球内，且两扇区的 Gram 方程覆盖整个支撑，因此 $Z_N\perp\mathcal F$。利用 $\Pi_{\mathcal F}Z_N=0$ 后再代入低层矩匹配，实际残差为
$$
e^{-4}\Pi_{\mathcal F}
\bigl[\Pi_{\ell<d\le n}EH_N+\Pi_{>n}U'-\Pi_{>\ell}EH_{N,m}\bigr].
$$
这里使用的是全阶**截断差的零轨道评价**，因而所需的投影恒等式与 $\Pi_{\mathcal F}$、次数截断的交换性无关。$P^*g_{N,m}=e^{-4}EH_{N,m}$，左端仍为原实际 $\bar U_1=e^{-4}\Pi_{\mathcal F}U'$ 的误差。

实际投影收缩。第一项用 (17) 从 $k=m+1$ 求和至 $N$，延长至无穷得到 $T_NA_m$。构造的合成尾由 Haar 范数及 $\|w\|^2\le\nu=11/2$ 给 $(m+1)^3T_N B_\ell$。真实源尾使用 $\|B\|_\infty\le e^{3/2}$ 及实际方向有界，逐层导数平方界为常数乘 $r^2\nu^{r-1}/r!$，得到 $C_n$。三个级数的起始次数分别为 $\ell+2,\ell+1,n+1$，源尾将偶数层纳入上界也成立。固定基数下的首项比值估计及 Stirling 界给 (19)，源尾多项式因子可吸收进 $C_2n$。

## 全预算延拓与剩余条件

取 $m=\lfloor\sqrt N/2\rfloor$，对充分大整数 $N$ 有 $4m^2\le N$ 和 $\ell\asymp\sqrt N$。多项式或 $\exp(O(\sqrt N))$ 两种 $T_N$ 上包络均可被 (19) 的负主项吸收，给残差 $\exp[-c_0\sqrt N\log N]$。设 $N_j$ 为四块共用的递增无界尺度，令 $\sup_j(N_{j+1}+1)/(N_j+1)<\infty$。

- $T_{N_j}\le C_T(N_j+1)^a$ 时，用 $R_j=C_B(N_j+1)^{a+3/2}$。任取充分大实预算 $R$，用满足 $R_j\le R<R_{j+1}$ 的尺度 $j$ 的构造。相邻预算比有界，二倍尺度的比值是 $2^{a+3/2}$。因此 $\sqrt{N_j}\asymp R^{1/(2a+3)}$、$\log N_j\asymp\log R$，给 (5)，包括 $a=0$ 的 $R^{1/3}\log R$。
- $T_{N_j}\le C_T\exp(C_T\sqrt{N_j+1})$ 时，用 $\widetilde R_j=\exp(A\sqrt{N_j+1})$。相邻**对数预算**比有界，故 $\widetilde R_j\le R<\widetilde R_{j+1}$ 给 $\sqrt{N_j}\asymp\log R$ 与 $\log N_j\asymp\log\log R$，得到 (6)。原稿对这一情形的全阶预算比较也成立。降阶降低按 $N$ 计的预算包络，最终距离率的函数形式与原指数预算推论一致。

原稿关于一般序列的句子可明确写为「四块共用递增无界整数尺度，且 $\sup_j(N_{j+1}+1)/(N_j+1)<\infty$」。若原序列不单调且相邻向上比值有统一上界，取依次创下新高的子列即可，因为每次新高前一项至多为旧纪录，故该子列继承比值上界。

两种率仍分别缺实际 $x=1$ 的有符号矩总变差上界 (2)，即在足以覆盖全部大预算的共同尺度上证明多项式增长或 $\exp(C\sqrt N)$ 增长。真实全阶 TV 仍未证。此裁定依据冻结稿与绑定输入的解析核验。
