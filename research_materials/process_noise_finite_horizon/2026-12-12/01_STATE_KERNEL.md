# P1｜真实过程噪声的状态传播、核尺度与概率合同

**日期：2026-12-12｜版本：v1.0｜数学状态：FH-S1–FH-S7 均附完整证明；作者逐式核对完成；独立复核通过，具体版本与后续记号核对见 reviews/P1_independent_review.md。**

本文处理一条真实连续轨迹，保持原来的共享守恒系统族、固定几何及实际指数核。创新改变下一状态，并通过下一状态改变未来特征。所有统计结论以准确观测和精确算术为前提；算法学习误差与计算误差由其他分稿承接。本稿没有把自然轨迹替换为独立重启，也没有使用 IID 二阶闭合。

## 1. 对象、信息、范数与来源

固定整数 $d\ge1$、整数时域 $H\ge1$、$|\tau|<1$ 及一个固定的 $Q\in O(d)$。$Q$ 是未知系统参数，不是预测器的输入。定义

$$
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\qquad
A_1=\tau(Q-I_d),\quad A_2=Q,\quad B=[A_1\ A_2],
$$

$$
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix},\qquad
J=\begin{pmatrix}I_d\\0\end{pmatrix},\qquad
z_t=(x_t,x_{t-1}),\qquad z_{t+1}=Cz_t+J\xi_t\quad(1\le t\le H).
$$

向量未加下标的范数和内积均为欧氏范数、欧氏内积；$\|z\|_G=(z^\top Gz)^{1/2}$，$\langle z,w\rangle_G=z^\top Gw$。$\|\cdot\|_{\rm op}$ 为欧氏诱导算子范数。令

$$
h_t=\|z_t\|_G^2,\qquad K_{ts}=e^{z_t^\top Gz_s},\qquad
\kappa_t=e^{h_t},\qquad q_{ts}=\frac{K_{ts}}{\kappa_s}
=e^{z_t^\top Gz_s-\|z_s\|_G^2}.
$$

初始信息为 $\mathcal F_0:=\mathcal F_1^-$，$z_1$ 对其可测且 $\|z_1\|_G\le r_0$ 几乎处处，其中 $r_0$ 为确定的有限数。信息满足

$$
\mathcal F_t^-\subseteq\mathcal F_t\subseteq\mathcal F_{t+1}^-,
$$

且 $z_t$ 对 $\mathcal F_t^-$ 可测，$\xi_t$ 对 $\mathcal F_t$ 可测。本稿将 $Q$ 作为固定参数处理，未通过扩大条件信息来假定额外的条件零均值性质。

三个合同如下，所有预算均为确定数。

| 合同 | 对 $1\le t\le H$ 的假设 | 可使用的结论 |
| --- | --- | --- |
| B-PATH | $\|\xi_t\|\le b_t<\infty$ 几乎处处；不假定均值 | 逐路径传播、能量、半径与核范围 |
| V-MDS | $\mathbb E[\xi_t\mid\mathcal F_t^-]=0$，$s_t^2:=\mathbb E[\|\xi_t\|^2\mid\mathcal F_t^-]\le\sigma_t^2<\infty$ | 状态二阶矩、平方可积鞅及方差型最大值界 |
| B-MDS | 同时满足以上两种条件，且 $\sigma_t^2\le b_t^2$ | 全部以上结论及 FH-S5 的指数置信界 |

这里 $\sigma_t^2$ 控制整个 $d$ 维创新的总平方能量，不是单个坐标的方差。记

$$
L_n^b:=\sum_{s=1}^n b_s,\qquad
\mathsf B_n:=\sum_{s=1}^n b_s^2,\qquad
V_n:=\sum_{s=1}^n\sigma_s^2,
\qquad L_0^b=\mathsf B_0=V_0=0.
$$

每个定理中的概率断言均为：对每个固定的 $d,\tau,Q,H$ 以及每个满足相应合同的过程分布，断言成立。常数不依赖 $Q$，所以这些是全正交系统族上的统一概率上界；它们不声称存在一个对所有 $Q$ 的耦合同时成立的样本事件。关于全部时域同时成立的断言另见 FH-S6。

**来源定位。** 系统、核及信息合同来自 [本阶段规范 M1–M3、M6 B1–B2/B5](../../../docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md)。共享几何来自 [无噪统一稿 F.7，F-GEO1/F-GEO2](../../../evidence/CKD_Noiseless_Unified_2026-12-12.md)；该稿固定来源提交为 `fcf87735d7104f99476d8081290d318a2044ff94`。旧 [噪声准备稿 §5](../../../evidence/CKD_Noise_Preparation_2026-12-12.md) 明确提出过程状态与指数核矩问题。以下证明在本稿内闭合；FH-S5–FH-S7 是本次执行新增的结果与边界论证。引用旧稿的作用是说明继承关系，不替代本稿证明。

## 2. FH-S1｜等距提升、创新注入与精确轨迹展开

**假设与范围。** 使用第 1 节的固定系统；本定理对任意有限创新向量序列成立，不要求概率合同。索引范围为 $1\le t\le H+1$。

**结论。** $G\succ0$，且

$$
\begin{aligned}
G^{-1}&=\frac1{1-\tau^2}
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix},\\
(1-|\tau|)\|z\|^2&\le\|z\|_G^2\le(1+|\tau|)\|z\|^2,\\
C^\top GC&=G,\qquad J^\top GJ=I_d.
\end{aligned}
\tag{FH-S1.1}
$$

因此 $C$ 可逆，$\|C^kz\|_G=\|z\|_G$ 对所有整数 $k$ 成立，$\|Jv\|_G=\|v\|$。精确轨迹为

$$
\boxed{z_t=C^{t-1}z_1+\sum_{s=1}^{t-1}C^{t-1-s}J\xi_s.}
\tag{FH-S1.2}
$$

取对称正定平方根 $R=G^{1/2}$，定义

$$
O=RCR^{-1},\qquad D=RJ,\qquad
M_n=\sum_{s=1}^nO^{-s}D\xi_s,
\quad M_0=0.
$$

则 $O^\top O=I_{2d}$、$D^\top D=I_d$，并有逐路径恒等式

$$
\boxed{Rz_{n+1}=O^n(Rz_1+M_n),\qquad
\|z_{n+1}\|_G=\|Rz_1+M_n\|,\quad 0\le n\le H.}
\tag{FH-S1.3}
$$

$O,D,M_n$ 是证明中的坐标与辅助随机量；依赖未知 $Q$ 的旋转和创新实现值不进入预测器。后面的可使用半径仅依赖已声明的 $d,r_0$ 与创新预算。

**证明。** 对 $z=(u,v)$，

$$
z^\top Gz=\frac{1+\tau}{2}\|u+v\|^2+
\frac{1-\tau}{2}\|u-v\|^2.
$$

两系数均为正，和、差子空间的特征值分别为 $1+\tau$、$1-\tau$，各重数 $d$，故得正定性和范数等价。分块相乘验证给出的逆矩阵。

再直接计算

$$
C^\top GC=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d&(A_1^\top+\tau I_d)Q\\
Q^\top(A_1+\tau I_d)&Q^\top Q
\end{pmatrix}.
$$

由 $A_1=\tau(Q-I_d)$，右上块为 $\tau Q^\top Q=\tau I_d$，右下块为 $I_d$，左下块为右上块的转置。左上块超过 $I_d$ 的部分是

$$
\tau^2(2I_d-Q^\top-Q)+\tau^2(Q^\top+Q-2I_d)=0.
$$

所以 $C^\top GC=G$。另一方面，

$$
J^\top GJ=(I_d,0)
\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix}
\begin{pmatrix}I_d\\0\end{pmatrix}=I_d.
$$

若 $Cz=0$，则 $\|z\|_G^2=\|Cz\|_G^2=0$，故 $z=0$；方阵 $C$ 可逆。对正幂迭代等距等式，对逆矩阵将 $z=C^{-1}w$ 代入，即得所有整数幂的等距性。

在 $t=1$ 时，式 (FH-S1.2) 的和为空，右侧正是 $z_1$。若该式对 $t$ 成立，则

$$
Cz_t+J\xi_t=C^tz_1+
\sum_{s=1}^{t-1}C^{t-s}J\xi_s+C^0J\xi_t,
$$

这正是 $t+1$ 的公式。归纳至 $t=H+1$ 得

$$
z_{H+1}=C^Hz_1+\sum_{s=1}^HC^{H-s}J\xi_s.
$$

最后，$O^\top O=R^{-1}C^\top GCR^{-1}=I$，$D^\top D=J^\top GJ=I$。将轨迹展开左乘 $R$，再提出 $O^n$，得到

$$
Rz_{n+1}=O^nRz_1+\sum_{s=1}^nO^{n-s}D\xi_s
=O^n\left(Rz_1+\sum_{s=1}^nO^{-s}D\xi_s\right).
$$

正交矩阵保持欧氏范数，得到 (FH-S1.3)。证毕。

**来源与审阅状态。** 几何部分重证无噪 F.7；受扰展开与旋转表示落实规范 M6 B1/B5。完整证明已写出；未依赖数值实验。

## 3. FH-S2｜路径能量交叉项与条件期望注入

**假设与范围。** 固定系统及有限创新给逐路径部分；V-MDS 或 B-MDS 另外给期望部分。$1\le t\le H$，累计式允许 $t=H+1$。

**结论。** 令

$$
g_t:=J^\top GCz_t=Q(\tau x_t+x_{t-1}).
$$

则

$$
\boxed{h_{t+1}=h_t+2\langle\xi_t,g_t\rangle+\|\xi_t\|^2,\qquad
\|g_t\|\le\sqrt{h_t}.}
\tag{FH-S2.1}
$$

完整的累计路径展开为

$$
\begin{aligned}
h_t={}&h_1+\sum_{s<t}\|\xi_s\|^2
 +2\sum_{s<t}\left\langle J^\top GC^sz_1,\xi_s\right\rangle\\
&+2\sum_{1\le s<u<t}
\left\langle J^\top GC^{u-s}J\xi_s,\xi_u\right\rangle.
\end{aligned}
\tag{FH-S2.2}
$$

在 V-MDS 或 B-MDS 下，所有状态平方可积，且

$$
\boxed{\mathbb E[h_{t+1}\mid\mathcal F_t^-]=h_t+s_t^2,}
\tag{FH-S2.3}
$$

$$
\boxed{\mathbb E h_t=\mathbb E h_1+
\sum_{s<t}\mathbb E\|\xi_s\|^2\le r_0^2+V_{t-1}.}
\tag{FH-S2.4}
$$

更精细地，

$$
\mathbb E[h_t\mid\mathcal F_0]
=h_1+\sum_{s<t}\mathbb E[s_s^2\mid\mathcal F_0]
\le h_1+V_{t-1}.
\tag{FH-S2.5}
$$

**证明。** 展开 $\|Cz_t+J\xi_t\|_G^2$，使用 FH-S1 的两个等距等式，得到

$$
h_{t+1}=h_t+2\xi_t^\top J^\top GCz_t+\|\xi_t\|^2.
$$

由 $GC$ 的第一块行为 $(A_1+\tau I_d,Q)$，且 $A_1+\tau I_d=\tau Q$，得到 $g_t$ 的显式形式。又 $g_t=D^\top ORz_t$，$D^\top$ 的算子范数为 $1$，所以 $\|g_t\|\le\|Rz_t\|=\sqrt{h_t}$。

将 (FH-S1.2) 中各项的平方和交叉项全部展开。各创新项的平方为 $\|\xi_s\|^2$。初始项与第 $s$ 个创新的内积为

$$
\left\langle C^{t-1}z_1,C^{t-1-s}J\xi_s\right\rangle_G
=\left\langle C^sz_1,J\xi_s\right\rangle_G,
$$

其中共同的幂次通过等距性消去。同理，第 $s$、$u$ 个创新在 $s<u$ 时的内积为

$$
\left\langle C^{u-s}J\xi_s,J\xi_u\right\rangle_G.
$$

这给出 (FH-S2.2)，没有在路径上删去任何交叉项。

在 V-MDS 下，$\mathbb E\|\xi_t\|^2\le\sigma_t^2$。初态有界，FH-S1 的有限和及 Cauchy–Schwarz 不等式保证每个 $z_t$ 平方可积。因此 $\langle\xi_t,g_t\rangle$ 可积，$g_t$ 对 $\mathcal F_t^-$ 可测，且

$$
\mathbb E[\langle\xi_t,g_t\rangle\mid\mathcal F_t^-]
=\left\langle\mathbb E[\xi_t\mid\mathcal F_t^-],g_t\right\rangle=0.
$$

对 (FH-S2.1) 取条件期望即得 (FH-S2.3)。取全期望并迭代得到 (FH-S2.4)；每一步再对 $\mathcal F_0$ 取条件期望得到 (FH-S2.5)。B-MDS 是 V-MDS 的子情形。证毕。

**解释边界。** 注入系数恰好是 $1$，没有额外的 $\tau$ 因子。$\mathbb E h_t$ 非减并不使 $h_t$ 逐路径非减；交叉项可能使状态能量下降。期望能量界不蕴含 $\mathbb E e^{h_t}\le e^{\mathbb E h_t}$；指数函数的凸性给出相反方向的 Jensen 不等式。FH-S7 给出有限时域反例。

**来源与审阅状态。** 规范 M6 B1 的完整证明；初始交叉项与创新间交叉项在本次执行中显式保留。已作者核对，待独立复核。

## 4. FH-S3｜确定性的查询半径、末端半径及全部范围接口

**假设与范围。** B-PATH，因而也适用于 B-MDS。定义逐位置半径 $\rho_t=r_0+L_{t-1}^b$，$1\le t\le H+1$。

**结论。** 几乎处处同时有

$$
\|z_t\|_G\le\rho_t,
\qquad
R_H^{\rm qry}:=r_0+L_{H-1}^b,
\qquad R_H^{\rm end}:=r_0+L_H^b,
$$

$$
\boxed{\max_{1\le t\le H}\|z_t\|_G\le R_H^{\rm qry},\qquad
\|z_{H+1}\|_G\le R_H^{\rm end}.}
\tag{FH-S3.1}
$$

以下范围对任意确定或已实现的公共半径 $R_*$ 都成立：只要 $\max_{t\le H}\|z_t\|_G\le R_*$，则

$$
\begin{aligned}
1&\le\kappa_t\le e^{R_*^2}=:K(R_*), &t&\le H,\\
e^{-R_*^2}&\le K_{ts}\le e^{R_*^2}, &s,t&\le H,\\
e^{-2R_*^2}&\le q_{ts}\le e^{R_*^2/4}, &1\le s&\le t\le H,\\
q_{tt}&=1.&&
\end{aligned}
\tag{FH-S3.2}
$$

有逐位置尺度时，更精细的指数界为

$$
-\rho_t\rho_s-\rho_s^2\le\log q_{ts}\le\frac{\rho_t^2}{4}.
\tag{FH-S3.3}
$$

欧氏与物理输出接口为

$$
\begin{aligned}
\|z_t\|&\le\frac{\rho_t}{\sqrt{1-|\tau|}},\\
\|x_t\|,\ \|x_{t-1}\|&\le\frac{\rho_t}{\sqrt{1-\tau^2}},\\
\|\mu_t\|=\|Bz_t\|&\le\frac{\rho_t}{\sqrt{1-\tau^2}},\qquad
\|y_t\|=\|x_{t+1}\|\le\frac{\rho_t}{\sqrt{1-\tau^2}}+b_t.
\end{aligned}
\tag{FH-S3.4}
$$

前两行对 $t\le H+1$ 成立，最后一行对 $t\le H$ 成立。式 (FH-S3.2)–(FH-S3.4) 中的确定半径也可替换为后面高概率事件上的半径；必须保留该事件和置信水平。

**证明。** 由精确展开、三角不等式和等距性，

$$
\|z_t\|_G\le\|C^{t-1}z_1\|_G+
\sum_{s<t}\|C^{t-1-s}J\xi_s\|_G
=\|z_1\|_G+\sum_{s<t}\|\xi_s\|\le\rho_t.
$$

由于 $b_s\ge0$，对查询位置取最大值只用到 $s<H$；末端状态则使用 $s\le H$。这给出 (FH-S3.1)。

写 $u=Rz_t,v=Rz_s$。Cauchy–Schwarz 给 $|u^\top v|\le R_*^2$，而 $0\le\|u\|^2\le R_*^2$，得到自核和原核范围。对 source 权重，

$$
u^\top v-\|v\|^2\ge-\|u\|\|v\|-\|v\|^2\ge-2R_*^2,
$$

并且完成平方给出

$$
u^\top v-\|v\|^2=\frac{\|u\|^2}{4}-\left\|v-\frac u2\right\|^2
\le\frac{R_*^2}{4}.
$$

指数函数单调，得到 (FH-S3.2)，保留各位置半径则得到 (FH-S3.3)。在 $s=t$ 时定义直接给 $q_{tt}=1$。这些界是半径信息下的普适界，不声称上、下端同时由同一合法轨迹达到。

欧氏拼接状态界来自 FH-S1 的最小特征值。对单个块，可直接完成平方：

$$
\|z\|_G^2=\|v+\tau u\|^2+(1-\tau^2)\|u\|^2
=\|u+\tau v\|^2+(1-\tau^2)\|v\|^2.
$$

故两块分别不超过 $\|z\|_G/\sqrt{1-\tau^2}$。对干净输出，利用显式逆矩阵计算

$$
\begin{aligned}
BG^{-1}B^\top
&=\frac{A_1A_1^\top+QQ^\top-\tau A_1Q^\top-\tau QA_1^\top}{1-\tau^2}\\
&=\frac{I_d}{1-\tau^2},
\end{aligned}
$$

因为 $A_1A_1^\top=\tau^2(2I-Q-Q^\top)$，两个减项之和正好抵消该项。因此 $\|BG^{-1/2}\|_{\rm op}=1/\sqrt{1-\tau^2}$，得到 $\|Bz_t\|$ 的界。$y_t=Bz_t+\xi_t$ 的三角不等式给最后一项。证毕。

**$\tau$ 的统一性。** 上述 $G$ 半径及核范围对固定的 $G$ 初始半径 $r_0$ 不含额外 $\tau$ 因子。如果最初给定的是欧氏初态界 $\|z_1\|\le r_E$，可代入 $r_0=\sqrt{1+|\tau|}\,r_E$。在 $|\tau|\le\tau_{\max}<1$ 的族上，欧氏拼接状态和单块/输出的分母分别可统一换为 $\sqrt{1-\tau_{\max}}$、$\sqrt{1-\tau_{\max}^2}$；没有在 $|\tau|\uparrow1$ 时仍保持有界的统一欧氏转换常数。

**来源与审阅状态。** 规范 M6 B2 的查询/末端和 source 范围已完整证明；单块及输出的精确 $\tau$ 常数由本稿代数计算。作者核对完成，待独立复核。

## 5. FH-S4｜仅条件方差下的旋转鞅与同时状态界

**假设与范围。** V-MDS；$0\le n\le H$ 为事先指定的整数，$0<\alpha<1$。不假定独立性、幅度有界或指数矩。

**结论。** FH-S1 定义的 $(M_n,\mathcal F_n)$ 是平方可积鞅，并且

$$
\mathbb E\|M_n\|^2=\sum_{s=1}^n\mathbb E\|\xi_s\|^2\le V_n.
\tag{FH-S4.1}
$$

对 $u>0$ 有

$$
\boxed{\Pr\left\{\max_{0\le k\le n}\|M_k\|\ge u\right\}
\le\frac{V_n}{u^2}.}
\tag{FH-S4.2}
$$

因此

$$
\boxed{\Pr\left\{\max_{1\le t\le n+1}\|z_t\|_G
\le r_0+\sqrt{V_n/\alpha}\right\}\ge1-\alpha.}
\tag{FH-S4.3}
$$

特别地，查询半径与末端半径分别可取

$$
R_H^{\rm qry,V}(\alpha)=r_0+\sqrt{V_{H-1}/\alpha},\qquad
R_H^{\rm end,V}(\alpha)=r_0+\sqrt{V_H/\alpha}.
\tag{FH-S4.4}
$$

每个半径单独具有置信度至少 $1-\alpha$；要用各自半径在同一事件上同时控制查询与末端，可分配 $\alpha_{\rm qry}+\alpha_{\rm end}\le\alpha$ 后取交集。只需一个共同的较大半径时，直接令 $n=H$ 可在一个概率至少 $1-\alpha$ 的事件上控制全部 $z_1,\ldots,z_{H+1}$。

**证明。** 令 $\Delta_s=O^{-s}D\xi_s$。矩阵 $O,D$ 固定，$\Delta_s$ 对 $\mathcal F_s$ 可测。由于 $O$ 正交且 $D^\top D=I$，有 $\|\Delta_s\|=\|\xi_s\|$。由塔式性质及 $\mathcal F_{s-1}\subseteq\mathcal F_s^-$，

$$
\mathbb E[\Delta_s\mid\mathcal F_{s-1}]
=O^{-s}D\,\mathbb E[\mathbb E[\xi_s\mid\mathcal F_s^-]\mid\mathcal F_{s-1}]=0.
$$

有限个平方可积增量的和平方可积，所以 $M_n$ 为平方可积鞅。对 $s<u$，$\Delta_s$ 对 $\mathcal F_{u-1}$ 可测，因而

$$
\mathbb E\langle\Delta_s,\Delta_u\rangle
=\mathbb E\left\langle\Delta_s,
\mathbb E[\Delta_u\mid\mathcal F_{u-1}]\right\rangle=0.
$$

展开平方得到 (FH-S4.1)。同样的条件展开给

$$
\mathbb E[\|M_{k+1}\|^2\mid\mathcal F_k]
=\|M_k\|^2+\mathbb E[\|\Delta_{k+1}\|^2\mid\mathcal F_k]
\ge\|M_k\|^2.
$$

所以 $X_k:=\|M_k\|^2$ 为非负次鞅。下面直接证明所用的最大值不等式。对 $1\le k\le n$，令 $A_k$ 为 $X_k$ 第一次达到或超过 $u^2$ 的事件。$A_k\in\mathcal F_k$，各 $A_k$ 两两不交。次鞅性质经迭代给 $\mathbb E[X_n\mid\mathcal F_k]\ge X_k$，故

$$
\mathbb E[X_n\mathbf1_{A_k}]
=\mathbb E[\mathbb E[X_n\mid\mathcal F_k]\mathbf1_{A_k}]
\ge\mathbb E[X_k\mathbf1_{A_k}]\ge u^2\Pr(A_k).
$$

求和并使用 $X_n\ge0$，得到

$$
V_n\ge\mathbb E X_n\ge
u^2\Pr\{\max_{k\le n}X_k\ge u^2\},
$$

即 (FH-S4.2)。如果 $V_n>0$，代入 $u=\sqrt{V_n/\alpha}$，再用

$$
\max_{t\le n+1}\|z_t\|_G
\le\|Rz_1\|+\max_{k\le n}\|M_k\|
\le r_0+\max_{k\le n}\|M_k\|
$$

得到 (FH-S4.3)。如果 $V_n=0$，各 $\mathbb E\|\xi_s\|^2=0$，所以所有 $s\le n$ 的创新均几乎处处为零；结论以概率 $1$ 成立。$n=0$ 时同样成立。证毕。

**事件的合法使用。** 在 (FH-S4.3) 的事件上，可逐路径应用 FH-S3 的核范围。该事件通常依赖未来创新；不把它加进 $\mathcal F_t^-$ 后继续无条件沿用原 MDS 条件。与其他事件联用时，应先使用已证明的路径不等式，再取事件交集及概率并集界。

**来源与审阅状态。** 规范 M6 B5 的完整自包含证明。鞅构造和最大值不等式已逐式写出，待独立复核。

## 6. FH-S5｜主合同下更强的有限时域置信界

**假设与范围。** B-MDS；$0\le n\le H$ 为事先指定整数，$0<\alpha<1$。无需额外的次高斯假设。记

$$
\Lambda_d(\alpha):=2d\log5+\log(1/\alpha),\qquad
U_n(\alpha):=\frac87\sqrt{2\mathsf B_n\Lambda_d(\alpha)}.
$$

**结论。** 当 $\mathsf B_n>0$ 时，对任意 $u>0$，

$$
\boxed{\Pr\left\{\max_{0\le k\le n}\|M_k\|\ge u\right\}
\le\min\left\{1,\,5^{2d}\exp\left(-\frac{49u^2}{128\mathsf B_n}\right)\right\}.}
\tag{FH-S5.1}
$$

因此

$$
\boxed{\Pr\left\{\max_{1\le t\le n+1}\|z_t\|_G
\le r_0+U_n(\alpha)\right\}\ge1-\alpha.}
\tag{FH-S5.2}
$$

当 $\mathsf B_n=0$ 时，$U_n=0$，(FH-S5.2) 以概率 $1$ 成立。查询状态可使用

$$
\boxed{R_H^{\rm qry,B}(\alpha)=r_0+
\min\left\{L_{H-1}^b,\ \sqrt{V_{H-1}/\alpha},\ U_{H-1}(\alpha)\right\}.}
\tag{FH-S5.3}
$$

该半径同时控制全部 $1\le t\le H$，置信度至少 $1-\alpha$。末端半径将其中 $H-1$ 换成 $H$。三个候选都是事先确定的数，选最小值不增加概率成本：对应的事件均具有形式 $\max_{k\le n}\|M_k\|\le c$，故相互嵌套；也可事先直接选出最小的一个候选并使用对应证明。

在该查询事件上有

$$
\kappa_t\le K_H^B(\alpha):=\exp\big((R_H^{\rm qry,B}(\alpha))^2\big),\qquad
e^{-2(R_H^{\rm qry,B})^2}\le q_{ts}\le e^{(R_H^{\rm qry,B})^2/4}.
\tag{FH-S5.4}
$$

这些是对实际指数核与实际 source 权重的范围，没有改变核、截断状态或重新归一化特征。

### 6.1 标量条件指数界

设随机变量 $X$ 满足 $|X|\le b$、$\mathbb E[X\mid\mathcal G]=0$，$b$ 为确定数。若 $b=0$ 则 $X=0$。若 $b>0$，指数函数的凸性给出区间端点之间的弦界

$$
e^{\lambda X}\le\frac{b+X}{2b}e^{\lambda b}
+\frac{b-X}{2b}e^{-\lambda b}.
$$

对 $\mathcal G$ 取条件期望后，右侧变为 $\cosh(\lambda b)$。又对每个 $j\ge0$，$(2j)!\ge2^jj!$，于是从幂级数逐项比较得到

$$
\cosh v=\sum_{j=0}^\infty\frac{v^{2j}}{(2j)!}
\le\sum_{j=0}^\infty\frac{(v^2/2)^j}{j!}=e^{v^2/2}.
$$

因此对任意实数 $\lambda$，

$$
\mathbb E[e^{\lambda X}\mid\mathcal G]\le e^{\lambda^2b^2/2}.
\tag{FH-S5.5}
$$

### 6.2 固定方向的最大值界

固定欧氏单位向量 $v\in\mathbb R^{2d}$，令 $Y_k=\langle v,M_k\rangle$。其增量 $X_s=\langle v,O^{-s}D\xi_s\rangle$ 满足 $|X_s|\le b_s$ 及对 $\mathcal F_{s-1}$ 的条件零均值。因此 (FH-S5.5) 给出非负超鞅

$$
Z_k=\exp\left(\lambda Y_k-\frac{\lambda^2}{2}\mathsf B_k\right),
\qquad \lambda>0,\quad Z_0=1.
$$

为不依赖未证明的可选停止定理，直接说明所需的有界停止性质。任取取值于 $\{0,\ldots,n\}$ 的停止时间 $T$，有

$$
Z_T=Z_0+\sum_{k=1}^n\mathbf1_{\{T\ge k\}}(Z_k-Z_{k-1}).
$$

因 $\{T\ge k\}\in\mathcal F_{k-1}$，每项期望不大于零，所以 $\mathbb E Z_T\le1$。取 $T$ 为 $Y_k$ 首次达到或超过 $a>0$ 的时刻与 $n$ 的最小值。在发生越界的事件上，$\mathsf B_T\le\mathsf B_n$，所以

$$
Z_T\ge\exp\left(\lambda a-\frac{\lambda^2}{2}\mathsf B_n\right).
$$

于是

$$
\Pr\{\max_{k\le n}Y_k\ge a\}
\le\exp\left(-\lambda a+\frac{\lambda^2}{2}\mathsf B_n\right).
$$

当 $\mathsf B_n>0$，取 $\lambda=a/\mathsf B_n$，得到

$$
\Pr\{\max_{k\le n}\langle v,M_k\rangle\ge a\}
\le\exp\left(-\frac{a^2}{2\mathsf B_n}\right).
\tag{FH-S5.6}
$$

### 6.3 有限网覆盖及向量最大值界

在 $\mathbb R^m$ 的单位球面上取一个极大的、两点距离严格大于 $1/2$ 的有限集合 $\mathcal V$。其存在及大小可由装球直接证明：以所选点为中心的半径 $1/4$ 开球互不相交，且全部包含于半径 $5/4$ 的球内。比较 $m$ 维体积给出

$$
|\mathcal V|(1/4)^m\le(5/4)^m,
\qquad |\mathcal V|\le5^m.
$$

逐点添加距离已有集合超过 $1/2$ 的单位向量最多经过 $5^m$ 次，因此必能得到上述极大有限集合；极大性保证每个单位向量距某个网点不超过 $1/2$。若 $w\ne0$，选 $v\in\mathcal V$ 使 $\|v-w/\|w\|\|\le1/2$。两者均为单位向量，所以

$$
\left\langle v,\frac w{\|w\|}\right\rangle
=1-\frac12\left\|v-\frac w{\|w\|}\right\|^2\ge\frac78.
$$

即 $\langle v,w\rangle\ge(7/8)\|w\|$。令 $m=2d$。如果某个 $k\le n$ 满足 $\|M_k\|\ge u$，那么某个固定网点 $v\in\mathcal V$ 满足 $\langle v,M_k\rangle\ge7u/8$。对网点取并集界并代入 (FH-S5.6)，得到

$$
\Pr\{\max_{k\le n}\|M_k\|\ge u\}
\le5^{2d}\exp\left(-\frac{(7u/8)^2}{2\mathsf B_n}\right),
$$

即 (FH-S5.1)。令 $u=U_n(\alpha)$，右侧恰为 $\alpha$；再由 (FH-S1.3) 得 (FH-S5.2)。零预算时所有增量为零。三角不等式还直接给出

$$
\max_{k\le n}\|M_k\|\le\sum_{s=1}^n\|O^{-s}D\xi_s\|
=\sum_{s=1}^n\|\xi_s\|\le L_n^b.
$$

将这一确定性阈值、FH-S4 的阈值及本界对同一个 $\max_{k\le n}\|M_k\|$ 的阈值取最小，得到 (FH-S5.3)。最后应用 FH-S3 的路径范围给 (FH-S5.4)。证毕。

### 6.4 改进的 $H$ 依赖与有效范围

若 $b_s\le b$，写 $n=H-1$。确定性范围的对数自核上界为

$$
\log K_H\le(r_0+nb)^2.
$$

本定理在概率至少 $1-\alpha$ 的事件上将其改进为

$$
\log\max_{t\le H}\kappa_t
\le\left(r_0+\frac87 b\sqrt{2n\Lambda_d(\alpha)}\right)^2
=r_0^2+\frac{16}{7}r_0b\sqrt{2n\Lambda_d(\alpha)}
+\frac{128}{49}nb^2\Lambda_d(\alpha).
\tag{FH-S5.7}
$$

所以固定 $d,\alpha$ 时，创新所致主项从 $H^2b^2$ 降到 $Hb^2$。这是主合同已经支持的有限时域改进，非额外的独立性假设。证明中的 $d$ 因子来自有限网；未宣称该维度依赖最优。方差型半径没有该维度因子，故在某些参数区间会更小。

式 (FH-S5.7) 仍在指数内增长。固定非零 $b$、不断增大的 $H$ 下，它本身不保证物理平均预测误差下降，也不证明固定核尺度。一个明确的尺度受控区间是 $\mathsf B_{H-1}\Lambda_d(\alpha)=O(1)$ 且 $r_0=O(1)$；例如固定 $d,\alpha$，幅度上界随研究时域满足 $b=O(H^{-1/2})$ 时，置信事件上的核范围可保持常数量级。若 $Hb^2\Lambda_d(\alpha)$ 很大，则应如实报告范围膨胀。

**来源与审阅状态。** 本次新增。标量条件指数界、停止论证、有限网及全部常数均在本稿证明；无外部引理依赖。作者核对完成，待独立复核。

## 7. FH-S6｜固定时域结论与全部时域结论的量词

**假设。** FH-S3–FH-S5 本身只假定创新在指定的 $1,\ldots,H$ 上满足合同。以下额外假定存在同一条无限过程，并且相应合同对所有整数 $t\ge1$ 成立，预算序列亦事先指定。

**结论与证明。**

1. **固定 $H$ 的概率声明不自动对全部 $H$ 同时成立。** 为得到明确的共同事件，取 $\alpha_H=\alpha/[H(H+1)]$。由 $\sum_{H\ge1}1/[H(H+1)]=1$，FH-S4 的各查询事件满足

   $$
   \Pr\left\{\text{对全部 }H\ge1,\quad
   \max_{t\le H}\|z_t\|_G
   \le r_0+\sqrt{V_{H-1}H(H+1)/\alpha}\right\}\ge1-\alpha.
   \tag{FH-S6.1}
   $$

   这是对可数失败事件的并集界：失败概率总和不超过 $\sum_H\alpha_H=\alpha$。B-MDS 同理给

   $$
   \Pr\left\{\text{对全部 }H\ge1,\quad
   \max_{t\le H}\|z_t\|_G
   \le r_0+\frac87\sqrt{2\mathsf B_{H-1}
   \left(2d\log5+\log\frac{H(H+1)}\alpha\right)}\right\}\ge1-\alpha.
   \tag{FH-S6.2}
   $$

   该简单处理引入了额外的时域代价，未声称是最优的随时有效边界。

2. **总方差预算有限时有更直接的共同半径。** 如果 $V_\infty:=\sum_{s\ge1}\sigma_s^2<\infty$，则

   $$
   \Pr\left\{\sup_{t\ge1}\|z_t\|_G
   \le r_0+\sqrt{V_\infty/\alpha}\right\}\ge1-\alpha.
   \tag{FH-S6.3}
   $$

   对每个有限 $n$，FH-S4 的最大值证明给
   $\Pr\{\max_{k\le n}\|M_k\|>u\}\le V_\infty/u^2$。
   让 $n\to\infty$，越界事件单调增加到 $\{\sup_k\|M_k\|>u\}$，概率连续性保持同一上界；取 $u=\sqrt{V_\infty/\alpha}$ 即得。$V_\infty=0$ 时所有创新为零。

3. **总幅度平方预算有限时同理使用指数置信。** 若 B-MDS 且 $\mathsf B_\infty<\infty$，对 (FH-S5.1) 用相同的单调极限，得到共同半径

   $$
   r_0+\frac87\sqrt{2\mathsf B_\infty\Lambda_d(\alpha)}.
   \tag{FH-S6.4}
   $$

   若只用 B-PATH 但 $L_\infty^b<\infty$，则由三角不等式以概率 $1$ 得到共同半径 $r_0+L_\infty^b$。

以上全部概率半径可在各自共同事件上代入 FH-S3 的核范围。证明没有从某一个固定 $H$ 的事件直接推断所有时域。证毕。

**来源与审阅状态。** 本次新增的量词澄清及直接推论；全部证明已给出，待独立复核。

## 8. FH-S7｜二阶能量不自动控制指数核矩

**假设与范围。** 以下为 V-MDS 内的反例，均取 $d=1,\tau=0,Q=1,z_1=(0,0)$，故 $G=I_2$、$C$ 交换两坐标。选择 $H\ge2$，只让第一个创新可能非零，其后创新为零。此时

$$
z_2=(\xi_1,0),\qquad h_2=\xi_1^2,\qquad\kappa_2=e^{\xi_1^2}.
$$

这些反例不满足非零高斯/重尾创新的确定幅度界，因而不反驳 B-PATH 在固定有限 $H$ 下的确定核上界。

### 8.1 高斯创新的精确阈值

设 $\xi_1\sim N(0,v)$，$v>0$，独立于初始信息。V-MDS 的总条件方差预算为 $v$。对任意 $p>0$，

$$
\boxed{\mathbb E[\kappa_2^p]=
\begin{cases}
(1-2pv)^{-1/2},&2pv<1,\\
+\infty,&2pv\ge1.
\end{cases}}
\tag{FH-S7.1}
$$

**积分证明。** 高斯密度给

$$
\mathbb E e^{p\xi_1^2}
=\frac1{\sqrt{2\pi v}}\int_{\mathbb R}
\exp\left[-\left(\frac1{2v}-p\right)x^2\right]dx.
$$

令 $c=1/(2v)-p$。若 $c\le0$，被积函数对所有 $x$ 至少为 $1$，积分发散。若 $c>0$，令 $I_c=\int_{\mathbb R}e^{-cx^2}dx$。由非负函数的迭代积分及极坐标变换，

$$
I_c^2=\int_{\mathbb R^2}e^{-c(x^2+y^2)}dxdy
=\int_0^{2\pi}\int_0^\infty e^{-cr^2}r\,dr\,d\theta
=\frac\pi c.
$$

所以 $I_c=\sqrt{\pi/c}$，代回得 $(1-2pv)^{-1/2}$。这证明了全部情形。特别是 $v\ge1/2$ 时，$\mathbb E h_2=v<\infty$，但 $\mathbb E\kappa_2=\infty$。即使声明“高斯尾”，仍须验证与实际核指数相配的方差尺度。

### 8.2 任意小的非零方差也不够

给定任何 $\varepsilon>0$。令

$$
Z_4=\sum_{k=1}^\infty k^{-4}<\infty,\qquad
\Pr\{X=k\}=\Pr\{X=-k\}=\frac1{2Z_4k^4}.
$$

该分布对称，$\mathbb E X=0$，且

$$
m_2:=\mathbb E X^2=\frac1{Z_4}\sum_{k=1}^\infty k^{-2}<\infty.
$$

取 $a=\sqrt{\varepsilon/m_2}>0$，令 $\xi_1=aX$，则条件方差恰为 $\varepsilon$，满足 V-MDS。但对每个 $p>0$，

$$
\mathbb E e^{p\xi_1^2}=\frac1{Z_4}
\sum_{k=1}^\infty\frac{e^{pa^2k^2}}{k^4}=\infty,
\tag{FH-S7.2}
$$

因为该级数的非负通项甚至不趋于零：其对数为 $pa^2k^2-4\log k\to+\infty$。因此不存在仅由一个正的有限方差预算推出指数核矩有限的通用结论。

**适用边界。** B-PATH/B-MDS 的固定有限时域确定幅度预算使 $\kappa_t\le e^{(R_H^{\rm qry})^2}$，所以该合同下有限阶自核矩确实有限。V-MDS 仅保证二阶状态量及 FH-S4 的置信事件；它既不自动给指数核矩，也不自动给涉及核与学习误差乘积的无条件期望。即便单独证明了某个核矩有限，对乘积所需的联合矩或 Hölder 条件仍须核验。

**来源与审阅状态。** 对旧噪声准备稿 §5 与规范 M7.2 的边界作出完整反例证明。作者核对完成，待独立复核。

## 9. 四类边界输入的逐式检查

本节给出解析代入检查，不以数值实验替代证明。

### 9.1 零创新：回到共享无噪轨道

若所有 $\xi_s=0$，则 $M_n=0$，$z_t=C^{t-1}z_1$，且

$$
h_t=h_1,\qquad\kappa_t=e^{h_1}\quad(1\le t\le H+1).
$$

查询与末端的精确半径均为 $\|z_1\|_G$，用输入上界时均可取 $r_0$。若合同同时取 $b_s=\sigma_s=0$，所有概率半径均退化为 $r_0$ 且事件概率为 $1$。此时各状态具有相同 $G$ 范数，故更精确地

$$
-2h_1\le\log q_{ts}=z_t^\top Gz_s-h_1\le0,
\qquad e^{-2h_1}\le q_{ts}\le1.
$$

FH-S3 的一般上界仍有效，但在无噪等半径轨道上可用这里的 $1$ 替代 $e^{r_0^2/4}$。这恢复旧共享几何中的恒定自核事实。

### 9.2 $H=1$：首个查询没有过去创新

唯一查询是 $z_1$，故

$$
R_1^{\rm qry}=r_0,\quad V_0=\mathsf B_0=L_0^b=0,\quad
\kappa_1=e^{\|z_1\|_G^2},\quad q_{11}=1.
$$

改变当前创新 $\xi_1$ 不改变 $z_1$、$\kappa_1$ 或此查询的范围。末端则是 $z_2=Cz_1+J\xi_1$，使用 $R_1^{\rm end}=r_0+b_1$ 及 $V_1$。这正是一次预测、一次随后揭晓与更新、一个末端状态的计数。

### 9.3 单次脉冲：发生在末次查询之后的创新不进入查询半径

令 $\xi_k=u$，其余创新为零，$1\le k\le H$。则

$$
z_t=\begin{cases}
C^{t-1}z_1,&t\le k,\\
C^{t-1}z_1+C^{t-1-k}Ju,&t\ge k+1.
\end{cases}
$$

脉冲后能量保持为

$$
h_t=h_1+2\langle J^\top GC^kz_1,u\rangle+\|u\|^2
\quad(t\ge k+1),
$$

因为此后仅作齐次等距推进。若 $z_1=0$，脉冲前能量为零，脉冲后恒为 $\|u\|^2$。当 $k=H$ 时，所有查询 $z_1,\ldots,z_H$ 与无噪轨道相同，只有末端 $z_{H+1}$ 改变；所以查询范围中的 $s<H$ 不能改成必需的 $s\le H$。

### 9.4 任意有界扰动：二次能量增长可出现，能量下降也可出现

首先取 $d=1,\tau=0,Q=1,x_0=x_1=0$，令每次扰动均为常数 $\xi_t=b>0$。递推是 $x_{t+1}=x_{t-1}+b$，直接按奇偶归纳得

$$
x_t=b\lfloor t/2\rfloor,\qquad
h_t=b^2\left(\lfloor t/2\rfloor^2+\lfloor(t-1)/2\rfloor^2\right).
$$

因此 $h_t$ 为 $\Theta(b^2t^2)$，$\kappa_t$ 确实可按 $e^{\Theta(b^2t^2)}$ 增长。该例满足 B-PATH，不满足正幅度时的条件零均值；它说明确定的最坏路径范围并非可以无条件替换成线性能量增长。若改成独立的 $\pm b$ 创新，则满足 B-MDS；前 $H-1$ 次均取 $+b$ 的事件概率为 $2^{-(H-1)}$，在该小概率事件上仍出现同一查询轨道。这也说明高概率改进与逐路径最坏情形并不冲突。

其次仍取 $d=1,\tau=0,Q=1$，但令 $z_1=(0,a)$，$a\ne0$，并选择 $\xi_1=-a$。则

$$
Cz_1=(a,0),\qquad z_2=(0,0),\qquad
h_2-h_1=2(-a)a+a^2=-a^2.
$$

能量由 $a^2$ 降到零。若需要在主合同中看见同一现象，令 $\xi_1=\pm a$ 各以概率 $1/2$ 发生，之后为零；则以概率 $1/2$ 能量下降到零，以概率 $1/2$ 能量上升到 $4a^2$，并且

$$
\mathbb E h_2=2a^2=h_1+\mathbb E\xi_1^2.
$$

所以“条件期望注入非负”与“路径能量可下降”同时成立。

## 10. 下游接口与已证明范围

| 接口 | 确定性/概率条件 | 输出及用途 |
| --- | --- | --- |
| 精确受扰轨迹 | 任意有限创新 | FH-S1；未来输入保留过去创新依赖 |
| 状态能量 | 任意路径；条件均值需 MDS | FH-S2；注入系数 $1$，保留路径交叉项 |
| 查询范围 | B-PATH/B-MDS | $R_H^{\rm qry}=r_0+L_{H-1}^b$，供学习与精度证明 |
| 末端范围 | B-PATH/B-MDS | $R_H^{\rm end}=r_0+L_H^b$，供轨迹与真实标签范围 |
| 方差型置信事件 | V-MDS | FH-S4，查询创新预算为 $V_{H-1}$ |
| 主合同指数置信事件 | B-MDS | FH-S5，查询幅度平方预算为 $\mathsf B_{H-1}$ |
| 核及 source 范围 | 任一已成立的公共查询半径 $R_*$ | $\kappa\in[1,e^{R_*^2}]$，$q\in[e^{-2R_*^2},e^{R_*^2/4}]$，$q_{tt}=1$ |
| 物理量中的 $\tau$ | $|\tau|<1$；统一族需 $\tau_{\max}<1$ | FH-S3.4；拼接状态与单块/输出使用不同的精确常数 |
| 全部时域量词 | 另有无限过程合同 | FH-S6；固定时域概率不自动成为共同事件 |
| 指数矩边界 | V-MDS | FH-S7；高斯也有尺度阈值，任意小方差的重尾可发散 |

本稿完成的是状态、核和概率合同的证明。FH-S5 给出主合同下已证明的更好时域依赖，但没有将仍可能增长的核尺度解释为物理风险一致性，也没有推出末次预测收敛或完整算子恢复。那些结论需要各自的学习预算、激励条件和联合矩条件。
