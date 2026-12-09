# B3.4 真实非恒定 source 的近终止界与线性临界深度

作者 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本稿待两位非作者复核。原问题 SHA-256 为 e3d939ad00a496b2f8b7da0af90dd1dab65b2b2b2e2aa8966f617de9ab03456d。本稿只研究原 source 的物理末槽，在同一真实系统上给充分与必要深度。matched row 使用自己的不动点传播和必要性证据。

| 依赖 | SHA-256 |
| --- | --- |
| [冻结注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [B 卡 §7.4](../../tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |
| [B3 主入口](B3.md) | a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac |
| [原常值见证和真实路径展开](../checks/B3_source_necessity.md) | 76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e |

## 对象及三个结论

固定一个冻结域内的真实实值 AR(2)、初态和实际 $G\succ0$。$z_t=(x_t,x_{t-1})$，$y_t=x_{t+1}=Bz_t$，$W_g=BG^{-1/2}\pi_1$。特征 $\phi_t$ 由同一指数 Fock 核给出，$K_{ts}=\langle\phi_t,\phi_s\rangle=\exp(z_t^\top Gz_s)$。原 source 零初值、单位增益、严格先预测再揭晓，末槽 $T$ 有 $T-1$ 个已揭晓真标签，层数为非负整数 $L$。写 $r_T^{(L)}=y_T-v_T^{(L)}$，$r_T^*=y_T-v_T^*$。以下范数都是原物理 Euclidean 范数，未按标签归一化。令
$$
R=\sup_t z_t^\top Gz_t,\qquad
d_*=\inf_{t\ge2}\|z_t-z_{t-1}\|_G.
$$

1. 对任意上述固定轨道和实际度量，只要有活动的非恒定有限频分量，就有 $d_*>0$。给定 $0<\eta<1/2$ 且 $H(\eta)<(d_*^2/2)(1-2\eta)$，其中 $H$ 是二元熵，有
   $$
   \sup_{L\ge\lceil(1-\eta)(T-2)\rceil}\|r_T^{(L)}-r_T^*\|
   \le C\exp\{-[d_*^2(1-2\eta)/2-H(\eta)](T-2)\}
   \quad(T\ge3).
   \tag{1}
   $$
   故该区间全路径物理恢复。允许多频、共振、直流混合和实际 $G$ 非守恒。上界常数只依赖固定物理系统、实际 $G$ 和所声明的 $\eta$。

2. 设实际轨道有一个标签坐标恒为 $b>0$，另有至少一个活动的非恒定分量。若 $R<\log2$，则在同一固定系统上，对所有整数路径 $1\le L(T)=o(T)$，$\|r_T^{(L(T))}\|\to\infty$。因而正固定层、任意固定正斜率的对数层、以及任意固定 $c>0,0<\beta<1$ 的 $L(T)=\max(1,\lfloor cT^\beta\rfloor)$ 都失败。结论在实际 $G$ 非守恒时同样成立。$L=0$ 的该坐标残差为 $b$。

3. 在第 2 条的同一物理域中进一步要求实际 $G$ 在活动轨道上守恒，使 $Q_{t,t-g}=q_g$ 只依赖正滞后 $g$。定义 $F(s)=\sum_{g\ge1}q_g s^g$，$0<s<1$。对每个先固定 $0<c<1$，唯一取 $s_c$ 满足 $s_c F'(s_c)/F(s_c)=1/c$，并记
   $$
   \Lambda(c)=c\log F(s_c)-\log s_c .
   \tag{2}
   $$
   存在唯一 $c_*\in(0,1)$ 使 $\Lambda(c_*)=0$。对同一个固定真实系统，$L(T)=\max(1,\lfloor cT\rfloor)$ 的物理残差当 $0<c<c_*$ 时发散，当 $c_*\le c<1$ 时趋零。临界等号的实际瞬态有与 $T^{-1/2}$ 同阶的双边界。$c\ge1$ 时由 $T-1$ 终止界收敛。这个分类适用于真实守恒单频与多频的直流混合子域，常数依赖固定实际 $G$、轨道、$b$ 及固定 $c$。不声称同一常数对 $c$ 连续一致。一般实际 $G$ 的线性临界等号及无直流轨道的带符号下界留作原题未配对子项。

## 真实层递推与路径积

记下三角 $Q_{ts}=\mathbf1_{s\le t}K_{ts}/K_{ss}$、$H_0=Q-I$。源层使用严格历史标签头和含对角预测头，所以
$$
v^{(L+1)}=v^{(L)}+H_0 y-Qv^{(L)},\quad
Qv^*=H_0y,\quad
r^{(L)}=r^*+(-1)^L H_0^L v^*.
\tag{3}
$$
首槽 $v_1^*=0$。对固定点，$v_t^*=\sum_{s<t}Q_{ts}(y_s-v_s^*)$ 正是实际逐标签在线投影的预测。把Fock 特征空间中的真物理读出与实际在线估计之差逐步右乘单位特征的正交补投影，平方范数损失恰为 $\|r_t^*\|^2/K_{tt}$。因此 $\sum_t\|r_t^*\|^2 e^{-z_t^\top Gz_t}\le\|W_g\|_{\rm HS}^2$，由 $R<\infty$ 得 $r_t^*\to0$ 且 $v_t^*$ 有界。这个定性结论不自行给一般实际 $G$ 的有效尾起点。

对 $0\le L\le T-2$，展开 $(H_0^L v^*)_T$，终点 1 的路径消失。其余路径由 $T>i_1>\cdots>i_L\ge2$ 唯一表示，空路径取终点 $T$。令 $i_0=T$，$a_t=z_t^\top Gz_t$。对每条路径，实际非交换的矩阵乘序已经体现在严格索引顺序内，标量权重为
$$
\prod_{k=1}^LQ_{i_{k-1},i_k}
=\exp\!\left[\tfrac12\!\left(a_T-a_{i_L}
             -\sum_{k=1}^L\|z_{i_{k-1}}-z_{i_k}\|_G^2\right)\right].
\tag{4}
$$
该式由展开两点平方距离并望远镜相消得到，对任意实际 $G$ 成立。$L\ge T-1$ 时因果性与首槽零预测使整个瞬态为零。

## 非恒定轨道的充分深度

在实际活动的有限频表示中，可在参考坐标将各不同旋转和实 $\pm1$ 模态置于正交块。该参考范数下，逐次状态差的平方为固定和，旋转项含 $2r_j^2(1-\cos\omega_j)$，负一项含 $4r_-^2$。至少一个非恒定活动项便使和为正。参考范数与实际 $G$ 范数在有限维活动跨度上等价，故 $d_*>0$。精确共振不改变这项逐块恒等式。

设 $n=T-2$，$s=n-L$。每个大于 1 的路径间隔至少消耗一个未选槽，区间互不重叠，至多 $s$ 个这样的间隔。因此至少 $(L-s)_+$ 个相邻边各扣掉平方距离 $d_*^2$。用 (4) 及 $\|v_s^*\|\le C$ 得
$$
\|r_T^{(L)}-r_T^*\|\le C e^{-d_*^2 (L-s)_+/2}\binom{n}{s}.
$$
若 $L\ge\lceil(1-\eta)n\rceil$ 且 $L\le n$，则 $s/n\le\eta$、$L-s\ge(1-2\eta)n$，并有 $\binom ns\le e^{nH(s/n)}\le e^{nH(\eta)}$。二项式熵界由二项定理在成功概率 $s/n$ 的单项概率至多 1 得出，$s=0$ 取 $H(0)=0$。更深层瞬态已经为零，得到 (1)。当所有活动频率恒定时 $d_*=0$，前序纯常值的精确二项式首达独立保留。

## 真实直流坐标使路径同号

上述条件下的直流坐标始终是实际 $Bz_t$ 的同一坐标 $b$。为估计这一坐标的在线残差，只在能量比较中用常数 Fock 级的同标签插值 $b e_0$。实际学习器、物理 $W_g$ 和输出目标没有改变。因为 $\langle b e_0,\phi_t\rangle=b$，对该坐标的真实投影，首步后的平方比较能量恰为 $b^2(1-e^{-a_1})$，随后非增。柯西–施瓦茨给全 $t\ge2$
$$
|r_{t,\rm dc}^*|\le b\sqrt{e^R-1}<b,\qquad
 v_{t,\rm dc}^*\ge b(1-\sqrt{e^R-1})=:b_->0 .
\tag{5}
$$
该不等式控制真实物理坐标，没有用任意 Fock 目标定义误差。

对每条路径，$\|z_{i_{k-1}}-z_{i_k}\|_G\le2\sqrt R$，由 (4) 得路径积至少 $e^{-R/2-2RL}$。式 (5) 与同号路径于是给
$$
|(r_T^{(L)}-r_T^*)_{\rm dc}|
\ge b_- e^{-R/2-2RL}\binom{T-2}{L}
\quad(0\le L\le T-2).
\tag{6}
$$
若 $1\le L=o(T)$，由 $\binom nL=\prod_{i=0}^{L-1}(n-i)/(L-i)\ge(n/L)^L$，右侧趋于无穷。真实 $r_T^*$ 有界，所以发生实际物理发散。合法固定实例可取 $x_t=(b,a_1\cos((t-1)\omega_1),\ldots,a_m\cos((t-1)\omega_m))$。第一坐标用 $A_{1,0}=0,A_{2,0}=1$ 及相等初值；其它对角坐标用 $A_{1,j}=2\cos\omega_j,A_{2,j}=-1$，固定 $0<\omega_j<\pi$ 与非零 $a_j$。在任意指定的实际正定 $G$ 下可先固定充分小的正幅，使 $R<\log2$，之后所有 $T,L$ 保持同一系统、同一 $G$、同一幅。旋转与直流的实际标签来自同一个 $B$。

## 守恒轨道的临界斜率

实际守恒表示下 $q_g=\exp(-\|z_{t}-z_{t-g}\|_G^2/2)$，$0<q_{\min}\le q_g\le1$，$q_1<1$。对于 $n=T-2$，按总滞后写路径积和
$$
\mathcal P(n,L)=\sum_{\substack{g_i\ge1\\\sum_{i=1}^L g_i\le n}}\prod_{i=1}^L q_{g_i}.
$$
数学上 $\mathcal P(n,0)=1$。原物理瞬态有标量下界 $b_-\mathcal P(n,L)$（取直流坐标）和向量上界 $C\mathcal P(n,L)$（取 $\sup_t\|v_t^*\|$）。相同 $\mathcal P$ 同时承载两端证据。

令随机正整数 $X$ 在固定 $0<s<1$ 下取概率 $q_g s^g/F(s)$。其均值 $\mu(s)=s F'(s)/F(s)$ 对 $\log s$ 的导数是严格正的方差，从正概率 $g=1,2$ 即可得非退化。$\mu(s)\to1$ 当 $s\downarrow0$，由 $q_{\min}>0$ 得 $\mu(s)\to\infty$ 当 $s\uparrow1$。故 $s_c$ 存在且唯一。指数 (2) 是
$$
\Lambda(c)=\inf_{0<s<1}[c\log F(s)-\log s] .
$$
从一阶最优条件得 $\Lambda'(c)=\log F(s_c)$。$s_c$ 严格随 $c$ 下降，故 $\Lambda$ 严格凹。比较 $q_{\min}s/(1-s)\le F(s)\le s/(1-s)$ 得 $\Lambda(c)\ge H(c)+c\log q_{\min}>0$ 对充分小的正 $c$，且 $\lim_{c\downarrow0}\Lambda(c)=0$。当 $c\uparrow1$，$s_c\downarrow0$，由 $F(s)=q_1s+O(s^2)$ 和 $\mu(s)-1\asymp s$，得 $(1-c)|\log s_c|\to0$ 及 $\Lambda(c)\to\log q_1<0$。连续性、严格凹性以及导数从正到负（$F(s_c)$ 从无穷降至零）给唯一 $c_*$ 与两侧严格符号。

令 $X_1,\ldots,X_L$ 在 $s_c$ 下独立，$S_L=\sum X_i$。精确重加权给
$$
\mathcal P(n,L)=F(s_c)^L s_c^{-n}
           \sum_{d\ge0} s_c^d\,\Pr(S_L=n-d).
\tag{7}
$$
分布的特征函数为 $\varphi$。因正概率 $g=1,2$ 和整数支撑，远离 $2\pi\mathbb Z$ 时 $|\varphi|<1$。小角用指数尾给三阶 Taylor，$e^{-i\mu\theta}\varphi(\theta)=1-\tfrac12\operatorname{Var}(X)\theta^2+O(|\theta|^3)$。在傅里叶反演积分中分小角和补弧，小角由 $e^{-cL\theta^2}$ 控制、补弧由 $r^L$ 控制，得 $\sup_m\Pr(S_L=m)\le C_c/\sqrt L$。若 $|n-L\mu|$ 有界，在小角用 $u=\sqrt L\theta$ 并支配收敛，得到 $\sqrt L\Pr(S_L=n)\to(2\pi\operatorname{Var}(X))^{-1/2}>0$。没有用均匀性假定跨越不同 $c$。

对 $L=\max(1,\lfloor cT\rfloor)$，$n-L\mu$ 有界。式 (7) 的 $d=0$ 给下界，加权几何和与统一概率上界给同阶上界。取整和 $n=T-2$ 只带来有界正因子，所以
$$
\mathcal P(T-2,\max(1,\lfloor cT\rfloor))
\asymp T^{-1/2}\exp(T\Lambda(c)).
\tag{8}
$$
上节的实际瞬态两侧和真实 $r_T^*\to0$ 完成临界边界分类。纯常值时 $q_1=1$，第 3 条的内部根论证不适用，实际首达仍取 $T-1$。对于登记的正容差，有效算术输入时可先按 $0<s_c<1$ 用严格区间夹住 $\mu(s_c)$ 的根。$F$ 与 $sF'$ 的余项用 $q_g\le1$ 的几何项逐一外包，比较 $\Lambda(c)$ 时只采用严格区间；临界等号的结论来自 (8) 本身。有限整数层使用 (1)、(3) 或 (7) 的实际有限和，已通过同一轨道的真 $r_T^*$ 预留容差后方可转为充分终止整数。

这份稿件覆盖 B3.4 的 source 边界、以及 B3.3 已登记的部分指定路径。共同类上完全匹配的 matched-row 物理必要性、以及一般实际 $G$ 和无直流轨道的全域分类仍见各自原问题。
