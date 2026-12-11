# Q1｜混合法向源的两阶降阶公式与实际系数符号

作者 @cobalt，v01，待非作者同版复核。固定实际混合核、真实 $x=1$ 与四个反射块。混合法向源的系数恰为原 Gram 在第 $n-2$ 阶的翻转块项，加上一个乘 $1/n$ 的固定密度矩。实际条件计数均值与确定二次根的差至多 $(n-1)/(55n)$。当 $n\ge21$ 且两个边际频率比例位于 $[1/4,3/4]$ 时，混合法向系数的符号由块奇偶确定。把混合法向与径向合在一起，每个系数始终至少为径向系数的 $61/189$。

## 1. 原层系数与两个精确分量

以下 $n=2k+1$ 指单个 Fock 层。固定块 $(u,v)$ 与 Bernstein 指标 $(i,j)$。记 $R=2i+u$、$C=2j+v$，$D^{uv}_{k,ij}=A^{uv}_{k,i,j}$ 为原实际层系数。对齐次单项式的四个计数 $Z_{00},Z_{01},Z_{10},Z_{11}$，在两个边际计数 $(R,C)$ 上条件化，其权重正比于 $\prod_{a,b}\lambda_{ab}^{Z_{ab}}/Z_{ab}!$。写 $J=Z_{11}$。令
$$
 \theta=\frac{\lambda_{00}\lambda_{11}}{\lambda_{10}\lambda_{01}}
        =\frac{55}{63},\qquad \delta=1-\theta=\frac8{63}.
$$
所有允许计数中，$J$ 的权重正比于
$$
 \binom R J\binom{n-R}{C-J}\theta^J.
 \tag{1}
$$
这使用原混合核的四个系数。定义 $\widetilde u=1-u$、$\widetilde v=1-v$、$i'=i+u-1$、$j'=j+v-1$。

在输入相位写 $X=1-s$、$T=1-t$。对给定 Bernstein 指标，令 $\mu_{k,ij}=\int B B_{k,i}B_{k,j}\,d\nu\,d\nu$，并记 $\overline X,\overline T$ 为该正权重归一后的两个均值。由于 $B=e^{3/2}e^{-s}e^{-2t}$，两轴独立。用[切向分解](../cobalt_source_tangent_exact_v01/README.md)中的白化方向 $w_{\phi\psi}$ 和权重 $f'_u f'_v/\lambda_{uv}$。在单项式上，$f_u f'_u f'_a/f_a=(-1)^{u+1}(a-X)$，另一轴同式。把乘积按四个计数求和，得到
$$
 f^{\rm mix}_{k,ij}
 =\frac{(-1)^{u+v}D^{uv}_{k,ij}\mu_{k,ij}}{\lambda_{uv}}
 \left\{\mathbb E J-\frac{RC}{n}
       +n\left(\overline X-\frac Rn\right)\left(\overline T-\frac Cn\right)\right\}.
 \tag{2}
$$
这里 $f^{\rm mix}$ 采用原未乘 $e^{-4}$ 的有限 Gram 右端记法。等式先在角函数非零处逐项相除核对，再由多项式连续性延至端点。

实际倾斜 Beta 权重给出式 (2) 的第二项。记 $\omega_0(s)=s$、$\omega_1(s)=1-s$，定义
$$
 P_0(s)=3-2s,\quad P_1(s)=2s-1,\qquad
 Q_0(t)=5-4t,\quad Q_1(t)=4t-3 .
$$
对 $e^{h x}x^{a-1}(1-x)^{b-1}$ 的归一分布分部积分，得
$(a+b)\mathbb E x=a+h\mathbb E[x(1-x)]$。在 $\phi$ 轴用 $a=i+1/2$、$b=k-i+1/2$、$h=1$，在 $\psi$ 轴用相应 $j$ 及 $h=2$。因此
$$
 n(\overline X-R/n)=\mathbb E[\omega_u(s)P_u(s)],\qquad
 n(\overline T-C/n)=\mathbb E[\omega_v(t)Q_v(t)] .
 \tag{3}
$$
两轴独立，故式 (2) 中这部分等于
$$
 \frac{(-1)^{u+v}}{n\lambda_{uv}}D^{uv}_{k,ij}
 \int B B_{k,i}B_{k,j}P_u(s)Q_v(t)\,d\nu_u(s)d\nu_v(t).
 \tag{4}
$$
这是固定密度 $B P_u Q_v$ 的实际合成层乘 $1/n$。

为提取式 (2) 的第一项，相邻概率比给
$$
 \mathbb E[J(n-R-C+J)]=\theta\,\mathbb E[(R-J)(C-J)] .
$$
乘以 $D^{uv}_{k,ij}$ 后，$\mathbb E[(R-J)(C-J)]$ 对应从第 $n$ 阶单项式中分别选一个 $10$ 和 $01$ 因子。故
$$
 D^{uv}_{k,ij}\left(\mathbb E J-\frac{RC}{n}\right)
 =-\frac{\lambda_{10}\lambda_{01}-\lambda_{00}\lambda_{11}}{n}
   D^{\widetilde u\widetilde v}_{k-1,i'j'}
 =-\frac2n D^{\widetilde u\widetilde v}_{k-1,i'j'}.
 \tag{5}
$$
越界和 $k=0$ 的右端为零。这里 $B_{k,i}=\omega_{\widetilde u}B_{k-1,i'}$ 在有效指标上成立，另轴同理。因此式 (2) 的第一项精确为
$$
 \frac{-2(-1)^{u+v}}{n\lambda_{uv}}D^{\widetilde u\widetilde v}_{k-1,i'j'}
 \int B B_{k-1,i'}B_{k-1,j'}\,d\nu_{\widetilde u}d\nu_{\widetilde v}.
 \tag{6}
$$
这只使用原实际翻转块的第 $n-2$ 层及实际输入密度。

## 2. 确定根、误差及中央符号

令 $F(z)=nz-RC+\delta(R-z)(C-z)$，$z_*$ 为可行计数区间 $[\max(0,R+C-n),\min(R,C)]$ 内的根。区间两端的函数值分别非正与非负。可行时 $0\le R+C-2z\le n$，故 $\theta n\le F'(z)\le n$。由式 (5) 前的计数恒等式，
$$
 F(\mathbb EJ)=-\delta\operatorname{Var}J.
$$
方差界为 $\operatorname{Var}J\le\min(R,n-R,C,n-C)/4\le(n-1)/8$。证明可把式 (1) 看作在 $n$ 个有权位置中取 $C$ 个，前 $R$ 个位置重为 $\theta$，其余为 $1$，抽样权重为入选权重之积。对两位置 $a,b$ 的入选指示，协方差为 $w_a w_b(e_{C-2}e_C-e_{C-1}^2)/Z^2$，其中 $e_j$ 为其余位置权重的初等对称和，$Z$ 为归一常数。初等对称和的序列对数凹。它从序列 $(1)$ 逐次与 $(1,w)$ 卷积得到。若 $b_j=a_j+w a_{j-1}$，则 $b_j^2-b_{j-1}b_{j+1}$ 的三个系数为 $a_j^2-a_{j-1}a_{j+1}$、$a_ja_{j-1}-a_{j-2}a_{j+1}$、$a_{j-1}^2-a_{j-2}a_j$，均由邻比递减及区间支撑非负。故不同指示协方差非正，$\operatorname{Var}J$ 与 $\operatorname{Var}(C-J)$ 分别至多 $R/4,(n-R)/4$。交换两个边际再得 $C$ 与 $n-C$ 的界。由中值定理，
$$
 0\le z_*-\mathbb EJ\le \frac{\delta\operatorname{Var}J}{\theta n}
 \le\frac{n-1}{55n}.
 \tag{7}
$$

令 $a=R/n$、$c=C/n$。因为 $(n-R)(n-C)\ge0$，$RC/n$ 在可行区间。该点的$F(z)=\delta n^2 a(1-a)c(1-c)$，故
$$
 \frac{RC}{n}-\mathbb EJ\ge \delta n\,a(1-a)c(1-c).
$$
另一方面，式 (3) 的两多项式 $\omega_uP_u$ 与 $\omega_vQ_v$ 在 $[0,1]$ 上绝对值至多 $9/8$ 与 $25/16$。因此式 (2) 括号第二项的绝对值至多 $225/(128n)$。当 $a,c\in[1/4,3/4]$ 时，第一项至多 $-n/224$。对 $n\ge21$，有 $n/224>225/(128n)$。故实际混合法向系数严格具有符号 $-(-1)^{u+v}$。

## 3. 联合剩余源的逐层比较

径向系数为
$$
 f^{\rm rad}_{k,ij}=\frac{n D^{uv}_{k,ij}\mu_{k,ij}}{\lambda_{uv}}
                     \mathbb E[\omega_u(s)]\mathbb E[\omega_v(t)]>0 .
$$
由第 1 节 Beta 恒等式，$\mathbb E[s]\ge(n-R+u)/(n+3)$、$\mathbb E[t]\ge(n-C+v)/(n+5)$，且 $\mathbb E[1-s]\ge R/(n+1)$、$\mathbb E[1-t]\ge C/(n+1)$。前两式用 $X(1-X)\le1-X$ 及另轴的同一界，后两式用倾斜项非负。

对块 $00$，式 (4) 非负，式 (6) 的负贡献相对径向项至多 $\delta(n+3)(n+5)/n^2$。这里用 $(R-J)(C-J)\le (n-C)(n-R)$。对块 $11$，同一比值至多 $\delta(n+1)^2/n^2$，此时用 $(R-J)(C-J)\le RC$。式 (4) 的负贡献相对径向项至多 $3/n^2$。对块 $01,10$，式 (6) 非负。式 (4) 的负贡献相对径向项分别至多 $3/n^2,5/n^2$。这些界直接来自 $P_u Q_v$ 的相应单侧界。对 $n\ge3$，四块共同的下界比例为 $1-\delta(3+3)(3+5)/3^2=61/189$。在 $n=1$，式 (6) 为零，且式 (2) 的均值偏差乘积带符号后非负。故所有奇层均有
$$
 f^{\rm rad}_{k,ij}+f^{\rm mix}_{k,ij}\ge \frac{61}{189} f^{\rm rad}_{k,ij}.
 \tag{8}
$$
这给的是同一实际剩余源的 Bernstein 右端。原全预算距离率还需估计实际 Gram 逆作用产生的带符号响应。

## 校准与固定输入

用 python -I -B 运行[精确校准](verify_mixed_normal_score.py)，复算奇层 $1,3,\ldots,25$ 的 3276 个条件计数、388 个中央符号守卫和 20 个几何因子恒等式。解析式 (1)–(8) 给出全阶量词。

| 输入 | 实测 SHA-256 |
|:--|:--|
| [实际白化、四块和系数](../director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [真实最小源的切向分解](../cobalt_source_tangent_exact_v01/README.md) | 1cfb7a4c0d30aaf933e00897c273dc760a5aed07ae85788ab7b4dfa887d67d8c |
| [实际物理伴随与读出](../director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
