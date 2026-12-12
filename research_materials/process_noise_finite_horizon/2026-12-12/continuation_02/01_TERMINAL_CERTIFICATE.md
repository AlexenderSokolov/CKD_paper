# T1｜有限前缀的末槽表达与可观测预测证书

**日期：2026-12-12。状态：作者证明稿，待独立复核。** 本稿中的定理均附解析证明；作者侧代数检查不等于非作者复核。范围仅为同一连续受扰轨迹、第 $H$ 次更新前的预测、实际指数 Fock 核、单位在线增益及 $W_0=0$。没有新增训练、抽样、独立重启或长期覆盖假设。

本稿继承 [状态与核定义](../01_STATE_KERNEL.md) 和 [source 能量稿](../02_SOURCE_ENERGY.md) 的模型及有序右乘积，重新证明本稿所需结论。与 [有限层和有限精度桥梁](../04_PRECISION_BRIDGE.md) 的连接只在已另行认证计算误差后使用。上述来源说明对象的继承关系，不替代下文证明。

## 0. 固定模型、维度与可见信息

固定 $d\ge1$、有限整数 $H\ge1$、$n:=H-1$、已知 $|\tau|<1$ 和一个固定但未知的 $Q\in O(d)$。令

$$
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\qquad
A=\tau(Q-I_d),\qquad B=[A\ \ Q],
$$

$$
C=\begin{pmatrix}A&Q\\I_d&0\end{pmatrix},\qquad
J=\binom{I_d}{0},\qquad
z_t=\binom{x_t}{x_{t-1}},\qquad
z_{t+1}=Cz_t+J\xi_t,\qquad
y_t=x_{t+1}=Bz_t+\xi_t.
\tag{TC.0}
$$

这里 $G,C\in\mathbb R^{2d\times2d}$、$B\in\mathbb R^{d\times2d}$、$J\in\mathbb R^{2d\times d}$、$z_t\in\mathbb R^{2d}$，而 $x_t,y_t,\xi_t\in\mathbb R^d$。向量范数默认为欧氏范数；$\|z\|_G=(z^\top Gz)^{1/2}$。$\|\cdot\|_{\rm op}$ 为诱导算子范数，$\|T\|_{\rm HS}^2=\sum_j\|Te_j\|^2$ 为任一正交基下的 Hilbert–Schmidt 范数平方。所有空间和内积均为实数；星号表示 Hilbert 空间伴随，有限实矩阵的伴随就是转置。

信息顺序为

$$
\mathcal F_t^-\subseteq\mathcal F_t\subseteq\mathcal F_{t+1}^-.
$$

$z_t$ 在 $\mathcal F_t^-$ 可测，$y_t,\xi_t$ 在 $\mathcal F_t$ 可测。先看见 $z_t$ 并预测，再揭晓 $y_t$，最后更新。可继承确定初始界 $\|z_1\|_G\le r_0<\infty$；下文路径证书实际上只需要所给前缀中的状态、创新均有限。

主合同 **B-MDS** 为：给定确定且已知的 $0\le b_t<\infty$，

$$
\|\xi_t\|\le b_t\quad\text{几乎处处},\qquad
\mathbb E[\xi_t\mid\mathcal F_t^-]=0.
\tag{TC.1}
$$

可以同时保留已知总条件方差界
$s_t^2:=\mathbb E[\|\xi_t\|^2\mid\mathcal F_t^-]\le\sigma_t^2\le b_t^2$。
只保留幅度条件而不要求条件零均值时，记为 **B-PATH**。下文的代数恒等式适用于任意有限创新；可观测幅度证书只用 B-PATH。条件零均值仅用于将 $\mu_t:=Bz_t$ 解释为真实下一状态的条件均值及 §8 的条件风险说明。

令 $R_G:=G^{1/2}$ 为对称正定平方根。实际特征空间和特征为

$$
\mathcal H:=\bigoplus_{k=0}^{\infty}\operatorname{Sym}^k(\mathbb R^{2d}),\qquad
\phi_G(z):=\bigoplus_{k=0}^{\infty}\frac{(R_Gz)^{\otimes k}}{\sqrt{k!}},
\qquad \phi_t:=\phi_G(z_t).
\tag{TC.2}
$$

$k=0$ 块是实数 $1$，$\pi_1:\mathcal H\to\mathbb R^{2d}$ 读取一次块。对任意有限 $z,w$，张量内积和指数级数给出

$$
\langle\phi_G(z),\phi_G(w)\rangle
=\sum_{k=0}^{\infty}\frac{(z^\top Gw)^k}{k!}=e^{z^\top Gw},
\qquad
\|\phi_G(z)\|^2=e^{\|z\|_G^2}<\infty.
$$

因此特征确实属于 $\mathcal H$，并且

$$
K_{ts}:=\langle\phi_t,\phi_s\rangle=e^{z_t^\top Gz_s},\qquad
\kappa_t:=K_{tt}=e^{\|z_t\|_G^2}\ge1,\qquad
\pi_1\phi_t=R_Gz_t.
\tag{TC.3}
$$

指定物理目标为

$$
W_g:=BR_G^{-1}\pi_1:\mathcal H\to\mathbb R^d,
\qquad W_g\phi_t=Bz_t=\mu_t.
\tag{TC.4}
$$

不以轨道上另一种更小范数的延拓替代 $W_g$。理想 source 在揭晓历史标签后按

$$
W_0=0,\qquad v_t^*=W_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{(y_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t}
\tag{TC.5}
$$

更新。$W_t:\mathcal H\to\mathbb R^d$ 是有限秩算子；所有更新和预测均良定。第 $H$ 次预测只执行 $t\le n$ 的更新；不需要 $y_H$ 或 $W_H$。定义干净末槽误差

$$
e_H:=\mu_H-v_H^*=Bz_H-W_n\phi_H.
\tag{TC.6}
$$

已知 $\tau,G,(b_s)_{s\le n}$ 后，预测前可用的数据是
$z_1,\ldots,z_H$ 和 $y_1,\ldots,y_n$。可用信息生成的 $\sigma$ 代数
$\mathcal O_H:=\sigma(z_1,\ldots,z_H,y_1,\ldots,y_n)$ 包含于 $\mathcal F_H^-$。
精确状态序列已经包含过去标签，因为 $y_s=x_{s+1}$ 是 $z_{s+1}$ 的第一块；这一事实没有增加到第 $H$ 个标签。未知固定参数在概率论中作为常数处理，并不表示算法可以读取它；下文另行逐式检查证书表达式不含 $Q,B$ 或实现创新值。

## 1. FH-TC1｜物理目标的精确算子常数

**定理。** 对 §0 的整个正交系统族，令 $c_\tau:=(1-\tau^2)^{-1/2}$。则

$$
G^{-1}=\frac1{1-\tau^2}
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix},
\qquad
BG^{-1}B^\top=c_\tau^2 I_d,
\tag{TC.7}
$$

$$
\boxed{\|BR_G^{-1}\|_{\rm op}=\|W_g\|_{\rm op}=c_\tau,
\qquad \|W_g\|_{\rm HS}^2=dc_\tau^2.}
\tag{TC.8}
$$

特别地，$\|Bz\|\le c_\tau\|z\|_G$ 对所有 $z\in\mathbb R^{2d}$ 成立，且这是相对于 $G$ 范数的精确诱导算子常数。

**证明。** 对 $z=(u,v)$，

$$
z^\top Gz=\frac{1+\tau}{2}\|u+v\|^2+
\frac{1-\tau}{2}\|u-v\|^2.
$$

$|\tau|<1$ 使两系数均正，故 $G\succ0$；分块相乘验证 (TC.7) 的逆矩阵。由 $QQ^\top=I_d$，

$$
AA^\top=\tau^2(2I_d-Q-Q^\top),\qquad
AQ^\top+QA^\top=\tau(2I_d-Q-Q^\top).
$$

于是

$$
(1-\tau^2)BG^{-1}B^\top
=AA^\top+QQ^\top-\tau(AQ^\top+QA^\top)=I_d.
$$

令 $M:=BR_G^{-1}$，则 $MM^\top=c_\tau^2I_d$。所以 $M$ 的所有 $d$ 个非零奇异值均为 $c_\tau$，其算子范数为 $c_\tau$，Hilbert–Schmidt 范数平方为 $dc_\tau^2$。$\pi_1$ 在一次块上是恒等、在其余正交块上为零，且 $\pi_1\pi_1^*=I_{2d}$，故 $W_gW_g^*=MM^\top$，得到 (TC.8)。最后将 $Bz=M(R_Gz)$ 代入算子范数界。证毕。

常数不依赖未知 $Q$，但不对 $|\tau|\uparrow1$ 一致有界。若要对参数族统一报告有限常数，须另给 $|\tau|\le\tau_{\max}<1$。

## 2. FH-TC2｜历史标签权重、特征残留与逆向投影能量

令

$$
\nu_t:=\phi_t/\sqrt{\kappa_t},\qquad
P_t:=I-\nu_t\nu_t^*,\qquad
\mathcal P_{a:b}:=P_aP_{a+1}\cdots P_b,
\qquad \mathcal P_{a:b}:=I\quad(a>b).
\tag{TC.9}
$$

$P_t$ 是 $\mathcal H$ 上的正交投影。乘积按升序写在算子的右侧；作用于列向量时，最右边的 $P_b$ 最先作用。伴随为
$\mathcal P_{a:b}^*=P_b\cdots P_a$；不假设不同 $P_t$ 交换。

**定理。** 对任意有限前缀及其历史标签，定义实数权重、特征残留和去除能量

$$
\boxed{\vartheta_{s,H}:=
\frac{\nu_s^*\mathcal P_{s+1:n}\phi_H}{\sqrt{\kappa_s}},
\quad 1\le s\le n,\qquad
R_H^\phi:=\mathcal P_{1:n}\phi_H,}
\tag{TC.10}
$$

$$
\mathcal D_H:=\sum_{s=1}^n\kappa_s\vartheta_{s,H}^2.
$$

则有

$$
\boxed{v_H^*=\sum_{s=1}^n\vartheta_{s,H}y_s,\qquad
R_H^\phi=\phi_H-\sum_{s=1}^n\vartheta_{s,H}\phi_s,}
\tag{TC.11}
$$

$$
\boxed{\mathcal D_H=\kappa_H-\|R_H^\phi\|^2\in[0,\kappa_H].}
\tag{TC.12}
$$

权重只取决于 $G,z_1,\ldots,z_H$，不需要实现创新、物理参数 $Q,B$ 或任何未来标签。

**证明：source 展开。** 从 (TC.5) 整理得

$$
W_t=W_{t-1}P_t+\frac{y_t\phi_t^*}{\kappa_t}
=W_{t-1}P_t+\frac{y_t\nu_t^*}{\sqrt{\kappa_t}}.
\tag{TC.13}
$$

初值为零。每次归纳右乘最新的 $P_t$，对 $0\le t\le n$ 得

$$
W_t=\sum_{s=1}^t\frac{y_s\nu_s^*}{\sqrt{\kappa_s}}
\mathcal P_{s+1:t}.
\tag{TC.14}
$$

$t=0$ 为空和。将 $t=n$ 的公式作用于 $\phi_H$，即得 (TC.11) 的预测式。

**证明：真正的逆向应用顺序。** 置 $u_H=\phi_H$，依次对
$s=n,n-1,\ldots,1$ 定义

$$
u_s=P_su_{s+1}.
$$

于是 $u_{s+1}=\mathcal P_{s+1:n}\phi_H$，$u_1=R_H^\phi$。由 (TC.10)，

$$
u_{s+1}-u_s
=\nu_s\langle\nu_s,u_{s+1}\rangle
=\vartheta_{s,H}\phi_s.
\tag{TC.15}
$$

对 $s$ 求和就得到特征残留式。每一步 $u_s\perp\nu_s$，所以该步的正交分解给

$$
\|u_{s+1}\|^2-\|u_s\|^2
=|\langle\nu_s,u_{s+1}\rangle|^2
=\kappa_s\vartheta_{s,H}^2.
\tag{TC.16}
$$

从 $s=1$ 到 $n$ 求和，左右两端分别望远镜相消，得到 (TC.12)。全程没有交换投影。所有系数由实际特征内积决定，且 (TC.3) 把这些内积写成已知 $G$ 与可见状态的函数。证毕。

**两点顺序检查。** 当 $H=3$ 时，

$$
\vartheta_{2,3}=\frac{K_{32}}{\kappa_2},\qquad
\vartheta_{1,3}=\frac{K_{31}}{\kappa_1}
-\frac{K_{21}}{\kappa_1}\frac{K_{32}}{\kappa_2},\qquad
R_3^\phi=P_1P_2\phi_3.
\tag{TC.17}
$$

先作用 $P_2$，再作用 $P_1$。$R_H^\phi$ 一般不是对历史跨度的正交投影残差；后作用的投影可能重新引入此前方向分量。相应地，$\mathcal D_H$ 是各步去除能量之和，一般不等于
$\|\sum_s\vartheta_{s,H}\phi_s\|^2$。权重可能带负号，不宣称是概率或凸组合权重。

## 3. FH-TC3｜物理重构缺陷与预测前可观测证书

定义状态重构缺陷和合同噪声项

$$
\zeta_H:=z_H-\sum_{s=1}^n\vartheta_{s,H}z_s\in\mathbb R^{2d},
\qquad
N_H^{(1)}:=\sum_{s=1}^n|\vartheta_{s,H}|b_s.
\tag{TC.18}
$$

**定理。** 对任意有限创新，有精确恒等式

$$
\boxed{\pi_1R_H^\phi=R_G\zeta_H,\qquad
e_H=B\zeta_H-\sum_{s=1}^n\vartheta_{s,H}\xi_s.}
\tag{TC.19}
$$

若已实现的历史创新满足 $\|\xi_s\|\le b_s$，则

$$
\boxed{\|e_H\|\le C_H:=
\frac{\|\zeta_H\|_G}{\sqrt{1-\tau^2}}
+\sum_{s=1}^n|\vartheta_{s,H}|b_s.}
\tag{TC.20}
$$

在 B-PATH、从而在 B-MDS 下，(TC.20) 几乎处处成立。$C_H$ 是揭晓 $y_H$ 之前可计算的 $\mathcal O_H$-可测量；其输入只需 $\tau,G,z_1,\ldots,z_H,b_1,\ldots,b_n$。预测 $v_H^*$ 本身还使用 $n=H-1$ 个已见标签。

**证明。** 对 (TC.11) 的特征残留式施加线性映射 $\pi_1$，利用 $\pi_1\phi_s=R_Gz_s$，得到第一条恒等式。再把 $y_s=Bz_s+\xi_s$ 代入同式的预测表达：

$$
Bz_H-v_H^*
=Bz_H-\sum_{s=1}^n\vartheta_{s,H}(Bz_s+\xi_s)
=B\zeta_H-\sum_{s=1}^n\vartheta_{s,H}\xi_s.
$$

三角不等式及 FH-TC1 给出

$$
\|e_H\|\le c_\tau\|\zeta_H\|_G
+\sum_{s=1}^n|\vartheta_{s,H}|\,\|\xi_s\|
\le C_H.
$$

核内积是已知参数与状态的连续函数；§5 将权重具体写成有限单位三角系统的唯一解。因此权重、$\zeta_H$ 和 $C_H$ 都是可见数据的可测函数。公式中既没有 $Q,B$，也没有实现值 $\xi_s$。有限个历史幅度条件同时成立的事件具有概率 $1$，在该事件上逐路径应用上述证明即得概率断言。证毕。

这个证书是**给定当前前缀之后、当前标签揭晓之前**的证书。它允许通过已看见的状态反映过去创新的影响；它不把未知实现创新作为输入。证明中的 $B\zeta_H$、$e_H$ 以及 $\sum_s\vartheta_{s,H}\xi_s$ 可以由知道真实系统的评价器计算，但不是本证书的可用输入。

### 3.1 FH-TC3G｜固定缺陷向量的更紧族内几何界

对任意固定 $\zeta=(u,v)\in\mathbb R^{2d}$，定义可观测的标量函数

$$
D_\tau(\zeta):=\|v+\tau u\|+|\tau|\,\|u\|.
\tag{TC.20a}
$$

**推论。** 固定 $\zeta$ 而让 $Q$ 遍历整个 $O(d)$ 时，

$$
\boxed{\sup_{Q\in O(d)}
\|[\tau(Q-I_d)\ \ Q]\zeta\|
=D_\tau(\zeta)\le c_\tau\|\zeta\|_G.}
\tag{TC.20b}
$$

因此在 FH-TC3 的条件下，有更紧的预测前可观测证书

$$
\boxed{\|e_H\|\le C_H^{\rm geom}:=
D_\tau(\zeta_H)+N_H^{(1)}\le C_H.}
\tag{TC.20c}
$$

**证明。** 置 $w=v+\tau u$、$a=\tau u$。直接展开得

$$
[\tau(Q-I_d)\ \ Q]\zeta=Qw-a.
$$

因为 $Q$ 正交，三角不等式给出
$\|Qw-a\|\le\|w\|+\|a\|=D_\tau(\zeta)$。若 $w=0$ 或 $a=0$，任意 $Q$ 均达到该上界。若两者都非零，可以选择正交 $Q$ 使
$Qw=-\|w\|a/\|a\|$，此时也达到上界。为明确覆盖 $d=1$，令单位向量
$p=w/\|w\|$、$q=-a/\|a\|$：若 $p=q$ 取 $Q=I_d$；否则置
$h=(p-q)/\|p-q\|$ 并取 $Q=I_d-2hh^\top$。它满足 $Q^\top Q=I_d$，且
$2h(h^\top p)=p-q$，故 $Qp=q$。这证明包括零向量、$\tau=0$ 和 $d=1$ 在内的精确上确界。

FH-TC1 对每个 $Q$ 都给出 $\|B\zeta\|\le c_\tau\|\zeta\|_G$。对这个不等式取 $Q$ 的上确界，得到 (TC.20b) 的最后一步。最后把
$\|B\zeta_H\|\le D_\tau(\zeta_H)$ 用于 (TC.19) 的三角不等式，并用历史幅度界，得到 (TC.20c)。证毕。

这里的等号是**固定缺陷向量、在无额外约束的整个正交系统族上**的几何上确界。实际已观测历史可能限制可行的 $Q$；改变 $Q$ 时，原轨迹和由轨迹形成的 $\zeta_H$ 通常也会改变。因此不宣称这个族内上确界在给定整段观测数据之后仍可达到，也不宣称 $C_H^{\rm geom}$ 对含历史创新的完整误差最优。它只作为对实际未知 $Q$ 必然有效、输入仍完全可见的改进上界。

## 4. FH-TC4｜加权 Cauchy 版本及其相对松紧

定义

$$
S_n:=\sum_{s=1}^n\frac{\|\xi_s\|^2}{\kappa_s},\qquad
\overline S_n:=\sum_{s=1}^n\frac{b_s^2}{\kappa_s}.
\tag{TC.21}
$$

$S_n$ 是使用实现创新的评价量，$\overline S_n$ 才是这里的可观测合同上界。

**定理。** 对任意有限创新，

$$
\left\|\sum_{s=1}^n\vartheta_{s,H}\xi_s\right\|
\le\sum_{s=1}^n|\vartheta_{s,H}|\,\|\xi_s\|
\le\sqrt{S_n}\sqrt{\kappa_H-\|R_H^\phi\|^2}.
\tag{TC.22}
$$

在历史幅度合同下，另一个可观测证书是

$$
C_H^{(2)}:=c_\tau\|\zeta_H\|_G+
\sqrt{\overline S_n}\sqrt{\mathcal D_H},\qquad
\boxed{\|e_H\|\le C_H\le C_H^{(2)}.}
\tag{TC.23}
$$

**证明。** 第一项用三角不等式。对实数序列
$\sqrt{\kappa_s}|\vartheta_{s,H}|$ 和 $\|\xi_s\|/\sqrt{\kappa_s}$ 应用 Cauchy–Schwarz，得

$$
\sum_s|\vartheta_{s,H}|\,\|\xi_s\|
\le\left(\sum_s\kappa_s\vartheta_{s,H}^2\right)^{1/2}
\left(\sum_s\frac{\|\xi_s\|^2}{\kappa_s}\right)^{1/2}.
$$

FH-TC2 将第一个平方和识别为 $\mathcal D_H$，证明 (TC.22)。用 $b_s$ 代替 $\|\xi_s\|$ 作同一证明，得到
$N_H^{(1)}\le\sqrt{\mathcal D_H\overline S_n}$；加上相同偏差项即为 (TC.23)。证毕。

因此在拥有相同逐点幅度界时，直接的 $\ell_1$ 合同噪声项至少与这个 Cauchy 版本一样紧。Cauchy 版本的价值在于把传播能量和创新预算分开表示；它不支持把 $S_n$ 误标为可观测量，也不要求任何噪声交叉项消失。

## 5. FH-TC5｜仅用有限核数据的精确实现

当 $n\ge1$ 时，令 $\mathbf y,\mathbf r\in\mathbb R^{n\times d}$ 的第 $s$ 行分别为 $y_s^\top$ 和 $r_s^\top$，其中
$r_s:=y_s-v_s^*$。定义单位下三角矩阵 $L\in\mathbb R^{n\times n}$ 与查询列向量 $q\in\mathbb R^n$：

$$
L_{ts}:=
\begin{cases}
K_{ts}/\kappa_s,&s<t,\\
1,&s=t,\\
0,&s>t,
\end{cases}
\qquad
q_s:=K_{Hs}/\kappa_s.
\tag{TC.24}
$$

**定理。** 不要求历史 Gram 矩阵可逆，仍有

$$
\boxed{\mathbf r=L^{-1}\mathbf y,\qquad
\vartheta_H=L^{-\top}q,\qquad
v_H^{*\top}=q^\top\mathbf r=\vartheta_H^\top\mathbf y,}
\tag{TC.25}
$$

其中 $\vartheta_H=(\vartheta_{1,H},\ldots,\vartheta_{n,H})^\top$ 正是 (TC.10) 的权重。其后向代入为

$$
\boxed{\vartheta_{s,H}=\frac{K_{Hs}}{\kappa_s}
-\sum_{t=s+1}^n\frac{K_{ts}}{\kappa_s}\vartheta_{t,H},
\qquad s=n,n-1,\ldots,1.}
\tag{TC.26}
$$

**证明。** (TC.5) 也可以写成增量式
$W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$。从零初值求和，

$$
W_{t-1}=\sum_{s<t}\frac{r_s\phi_s^*}{\kappa_s},\qquad
v_t^*=\sum_{s<t}\frac{K_{ts}}{\kappa_s}r_s.
$$

于是 $r_t=y_t-v_t^*$ 等价于 $L\mathbf r=\mathbf y$。$L$ 单位下三角，可逐行唯一求解；其可逆性不依赖 Gram 矩阵的严格正定性。末槽公式为 $v_H^{*\top}=q^\top\mathbf r$，故系数列为 $L^{-\top}q$。

为直接核对这个列向量与非交换投影定义一致，由 (TC.15) 的后缀求和，

$$
u_{s+1}=\phi_H-\sum_{t=s+1}^n\vartheta_{t,H}\phi_t.
$$

以 $\phi_s^*/\kappa_s$ 作用于两边，利用
$\vartheta_{s,H}=\phi_s^*u_{s+1}/\kappa_s$，得到 (TC.26)。这就是 $L^\top\vartheta_H=q$ 的逐行后向代入；唯一性保证两种定义相同。证毕。

因此可以在有限维中完成证书：计算历史与查询核值，后向求解 $\vartheta_H$，形成 $\zeta_H$，再求 (TC.20)。不需要显式存储无限维 Fock 特征。若要另外报告残留范数，用 $K^{\rm hist}=(K_{ts})_{t,s\le n}$ 和 $k=(K_{Hs})_{s\le n}$ 有

$$
\|R_H^\phi\|^2
=\kappa_H-2\vartheta_H^\top k+
\vartheta_H^\top K^{\rm hist}\vartheta_H
=\kappa_H-\sum_{s=1}^n\kappa_s\vartheta_{s,H}^2.
\tag{TC.27}
$$

第一式直接展开 (TC.11) 的范数，第二式是 (TC.12)。精确值非负；浮点相减出现的负值不能被解释成数学上的负残留能量。实际证书的数值认证见 §8。

### 5.1 归一化等价式与逆算子范数

令

$$
D:=\operatorname{diag}(\sqrt{\kappa_1},\ldots,\sqrt{\kappa_n}),\qquad
\Gamma:=D^{-1}K^{\rm hist}D^{-1},\qquad
\mathsf T:=\operatorname{tril}(\Gamma),
$$

$$
\gamma_s:=\frac{K_{Hs}}{\sqrt{\kappa_H\kappa_s}},\qquad
w_H:=\frac{D\vartheta_H}{\sqrt{\kappa_H}}.
\tag{TC.28}
$$

由实际指数核，

$$
\Gamma_{ts}=e^{-\|z_t-z_s\|_G^2/2}\in(0,1],\qquad
\gamma_s=e^{-\|z_H-z_s\|_G^2/2}\in(0,1].
\tag{TC.29}
$$

这是原 source 的代数等价计算，不更换实际核或更新规则。分块逐项核对得

$$
L=D\mathsf T D^{-1},\qquad
\boxed{\mathsf T^\top w_H=\gamma,\quad
\vartheta_H=\sqrt{\kappa_H}D^{-1}w_H,\quad
v_H^{*\top}=\sqrt{\kappa_H}w_H^\top D^{-1}\mathbf y,}
\tag{TC.30}
$$

$$
\boxed{\|w_H\|^2=1-\frac{\|R_H^\phi\|^2}{\kappa_H}\le1,
\qquad \|\mathsf T^{-1}\|_2\le2.}
\tag{TC.31}
$$

第一条范数恒等式由 (TC.12) 和 $w_H$ 的定义得到。为证明逆范数界，$\Gamma$ 是单位特征 $\nu_s$ 的 Gram 矩阵，故 $\Gamma\succeq0$ 且对角为 $1$。从而

$$
\mathsf T+\mathsf T^\top=I+\Gamma\succeq I.
$$

对任意 $a\in\mathbb R^n$，
$2a^\top\mathsf Ta\ge\|a\|^2$。Cauchy–Schwarz 给出
$\|\mathsf Ta\|\ge\|a\|/2$，故 $\|\mathsf T^{-1}\|_2\le2$。
最后，(TC.30) 从 $L^\top\vartheta_H=q$、$q=\sqrt{\kappa_H}D^{-1}\gamma$ 和 $L=D\mathsf T D^{-1}$ 得出，预测式来自 (TC.25)。这完成全部归一化声明的证明。

这一逆范数界并不是维度无关的条件数界，也不认证浮点指数、最后尺度恢复、后向代入或 $\zeta_H$ 的消去误差。归一化后的核条目有界有助于实际计算，但是否已经获得严格数值上界仍需单独的计算误差合同。

### 5.2 因果执行顺序

在时刻 $s$，先用 $z_s$ 和已见的 $y_1,\ldots,y_{s-1}$ 得到 $v_s^*$；只有揭晓 $y_s$ 后才形成 $r_s$ 并更新。查询 $H$ 时，全部 $z_1,\ldots,z_H$ 已可见，才可形成整个 $q$ 并求解 $L^\top\vartheta_H=q$。后向求权重是对已经可见前缀的确定运算，没有读取 $y_H$。

相反，对较早时刻 $s<H$，$\vartheta_{s,H}$ 一般不可由 $\mathcal F_s^-$ 中的信息决定：它使用查询 $z_H$ 和后缀 $z_{s+1},\ldots,z_n$，这些状态含有 $\xi_s$ 及更晚的创新。末槽可见性与早先时间的可预测性是不同条件；不得把末槽权重当成时刻 $s$ 的可预测鞅系数。

## 6. FH-TC6｜MDS 不使末槽加权创新自动正交

**命题。** 即使创新相互独立且满足 B-MDS，也可能有

$$
\mathbb E\big[\vartheta_{s,H}\vartheta_{t,H}
\langle\xi_s,\xi_t\rangle\big]\ne0\qquad(s\ne t).
\tag{TC.32}
$$

因此不能仅凭 MDS 条件在 $\|\sum_s\vartheta_{s,H}\xi_s\|^2$ 的期望展开中删去所有交叉项。

**证明，族内有限反例。** 取 $d=1,\tau=0,Q=1,H=3,z_1=(0,0)$。令 $\xi_1,\xi_2$ 独立且各以概率 $1/2$ 取 $b,-b$，其中 $b>0$；令 $\xi_3=0$。以自然揭晓顺序构造过滤，则这是 B-MDS，幅度界为 $(b,b,0)$。递推给出

$$
z_2=(\xi_1,0),\qquad z_3=(\xi_2,\xi_1),\qquad
\kappa_1=1,\quad\kappa_2=e^{b^2}.
$$

由 (TC.17)，

$$
\vartheta_{2,3}=e^{\xi_1\xi_2-b^2},\qquad
\vartheta_{1,3}=1-\vartheta_{2,3}.
$$

当 $\xi_1\xi_2=b^2$ 时，$\vartheta_{2,3}=1$，交叉乘积为零；当 $\xi_1\xi_2=-b^2$ 时，$\vartheta_{2,3}=e^{-2b^2}$。这两个事件各有概率 $1/2$，所以

$$
\mathbb E[\vartheta_{1,3}\vartheta_{2,3}\xi_1\xi_2]
=-\frac{b^2}{2}e^{-2b^2}(1-e^{-2b^2})<0.
\tag{TC.33}
$$

这已经反驳一般的交叉项消失断言。例子没有独立重启，只是同一系统的一条三槽自然过程。证毕。

FH-TC2 的能量恒等式和 FH-TC4 的噪声上界完全是逐路径论证，不依赖被这个例子否定的消项规则。

## 7. FH-TC7｜一次物理块相对于通用特征界的改进

定义使用同一幅度噪声项的两个特征界

$$
C_H^{\rm feat,op}:=c_\tau\|R_H^\phi\|+N_H^{(1)},\qquad
C_H^{\rm feat,HS}:=\sqrt d\,c_\tau\|R_H^\phi\|+N_H^{(1)}.
\tag{TC.34}
$$

**定理。** 对历史幅度合同下的每条前缀，

$$
\boxed{\|e_H\|\le C_H^{\rm geom}\le C_H\le C_H^{\rm feat,op}\le C_H^{\rm feat,HS}.}
\tag{TC.35}
$$

其中 $C_H\le C_H^{\rm feat,op}$ 可以严格；即使 $d=1$ 且已有历史标签，也可能严格。

**证明。** 前两个不等式来自 FH-TC3G。由 (TC.19)，
$\|\zeta_H\|_G=\|\pi_1R_H^\phi\|\le\|R_H^\phi\|$，因为 Fock 分块是正交直和。再用 $d\ge1$ 得到其余比较。两个通用特征界本身也可从

$$
e_H=W_gR_H^\phi-\sum_s\vartheta_{s,H}\xi_s
$$

和
$\|W_gR_H^\phi\|\le\|W_g\|_{\rm op}\|R_H^\phi\|
\le\|W_g\|_{\rm HS}\|R_H^\phi\|$
直接得到。最后一项正是对查询方向使用通用 Hilbert–Schmidt 目标范数的界。

只要 $R_H^\phi$ 有非零的一次块之外分量，
$\|\pi_1R_H^\phi\|<\|R_H^\phi\|$，故同一噪声项下 $C_H<C_H^{\rm feat,op}$。一个有历史标签的族内例子是
$d=1,\tau=0,Q=1,H=2,z_1=(a,0)$、$a\ne0$，并令全部创新为零、合同幅度也为零。此时

$$
z_2=(0,a),\quad \kappa_1=\kappa_2=e^{a^2},\quad
\vartheta_{1,2}=e^{-a^2},\quad
\zeta_2=(-ae^{-a^2},a).
$$

$R_2^\phi$ 的零次块为 $1-e^{-a^2}\ne0$，故比较严格。具体地，

$$
C_2=|a|\sqrt{1+e^{-2a^2}},\qquad
C_2^{\rm feat,op}=C_2^{\rm feat,HS}
=\sqrt{e^{a^2}-e^{-a^2}}>C_2.
\tag{TC.36}
$$

这些表达分别来自 $\zeta_2$ 的欧氏范数和 (TC.12)；严格性已由正交块说明，无需额外不等式猜测。证毕。

物理改进只说明此单次预测的初始目标项仅使用 $W_g$ 所作用的一次块。它没有删除 $W_n$ 在高阶块上的更新，也没有推出完整算子误差 $\|W_g-W_n\|_{\rm HS}$ 同时很小。

## 8. FH-TC8｜有限层、有限算术输出的证书继承

**推论。** 令 $\widehat v_H$ 是只用同一可见前缀形成的实际输出。假设另有已经证明的计算误差证书

$$
\|\widehat v_H-v_H^*\|\le\delta_H^{\rm comp}.
\tag{TC.37}
$$

若该前缀满足历史幅度合同，则

$$
\boxed{\|Bz_H-\widehat v_H\|\le C_H^{\rm geom}+\delta_H^{\rm comp}
\le C_H+\delta_H^{\rm comp}.}
\tag{TC.38}
$$

若计算实现提供的是 $C_H$ 的已认证上界 $\overline C_H$，则可进一步使用
$\overline C_H+\delta_H^{\rm comp}$。

**证明。** 分解
$Bz_H-\widehat v_H=(Bz_H-v_H^*)+(v_H^*-\widehat v_H)$，应用三角不等式、FH-TC3G、FH-TC3 和 (TC.37)。若 $C_H\le\overline C_H$，再代入即可；同样可用 $C_H^{\rm geom}$ 的已认证上界。证毕。

$\delta_H^{\rm comp}$ 必须对应相同真实前缀、相同已见标签和相同 source 目标。它可以来自另行核验的有限层、准备误差及算术合同；本推论不自动核验那些假设。过程创新已经包含在 $C_H$ 所控制的学习误差内，不应再次当作舍入项添加。普通浮点计算出的 $\widehat C_H$ 也不自动是严格上界；若要把数值当证书，须认证权重、重构缺陷、范数和求和的计算误差，或直接给出 $C_H\le\overline C_H$ 的验证。

**真实标签和条件均值的区别。** (TC.20)、(TC.38) 控制 $Bz_H$ 的预测误差。若要控制尚未揭晓的真实 $y_H$，由 $y_H=Bz_H+\xi_H$ 另得

$$
\|y_H-v_H^*\|\le C_H+b_H
$$

在当前幅度合同下成立。在 B-MDS 下，以原 $\mathcal F_H^-$ 条件化，$e_H$ 可测而 $\mathbb E[\xi_H\mid\mathcal F_H^-]=0$，展开平方可得

$$
\mathbb E[\|y_H-v_H^*\|^2\mid\mathcal F_H^-]
=\|e_H\|^2+s_H^2\le C_H^2+\sigma_H^2.
\tag{TC.39}
$$

若只提供幅度界，可用 $b_H^2$ 替代 $\sigma_H^2$。若不使用确定初始界，可先在 $\mathcal F_H^-$-可测事件 $\{\|e_H\|\le m\}$ 上展开条件平方，再让 $m\to\infty$，以非负条件期望理解同一等式。这里消去的是当前创新与当前已知误差的一步交叉项；它与 §6 中无效的历史加权交叉项消去不同。当前 $\xi_H$ 从未进入 $v_H^*$、$\vartheta_H$、$\zeta_H$ 或 $C_H$。使用 $C_H^{\rm geom}$ 可得到对应的更紧标签和条件风险上界。

## 9. $H=1$ 的空历史与全部接口

当 $H=1$ 时，$n=0$，不执行任何更新、三角求解或历史标签读取。空和为零，空乘积为恒等，空列向量的范数为零。全部公式具体变成

$$
v_1^*=0,\qquad R_1^\phi=\phi_1,\qquad
\zeta_1=z_1,\qquad
\mathcal D_1=S_0=\overline S_0=N_1^{(1)}=0,
$$

$$
e_1=Bz_1,\qquad
\boxed{\|e_1\|\le C_1=c_\tau\|z_1\|_G.}
\tag{TC.40}
$$

(TC.20c) 同时给出 $\|e_1\|\le C_1^{\rm geom}=D_\tau(z_1)\le C_1$。

(TC.12) 为 $0=\kappa_1-\|\phi_1\|^2$。有限维实现可直接返回这些值；无须实际建立 $0\times0$ 系统。若采用空空间约定，(TC.25)、(TC.30) 同样成立且 $w_1$ 为空向量。改变 $\xi_1$ 不改变上述任何预测前对象。

尤其 $z_1=0$ 时，$C_1=0$，而 $\|R_1^\phi\|=1$ 来自零次 Fock 块；通用特征界仍为正。这也展示了物理一次块证书严格改进的最小边界情形。

## 10. 假设、可计算性与结论状态表

以下状态均为**本文件作者已给出证明，待独立复核**。

| 接口 | 所需假设 | 结论及可计算性 |
| --- | --- | --- |
| FH-TC1 | 固定 $d\ge1,\ \lvert\tau\rvert<1,\ Q\in O(d)$ 和指定 $W_g$ | 精确 $c_\tau$ 与 $dc_\tau^2$；常数无需知道 $Q$ |
| FH-TC2 | 实际 Fock 特征、单位在线增益、$W_0=0$、仅 $H-1$ 个标签 | 标签权重、残留恒等式、逆向投影能量；任意有限创新逐路径成立 |
| FH-TC3 | FH-TC2 加已知历史幅度界 | $C_H$ 在当前标签前可测可算；输入为 $\tau,G$、已见状态和 $b_s$ |
| FH-TC3G | FH-TC3；固定缺陷向量的整个正交族上确界 | $C_H^{\rm geom}\le C_H$；不宣称给定整段历史后的最优性 |
| FH-TC4 | 任意有限创新；可观测版另用幅度界 | 实现 $S_n$ 的评价界与 $\overline S_n$ 合同界分开；直接 $\ell_1$ 版本不更松 |
| FH-TC5 | 同一实际有限 Gram 数据；无需 Gram 可逆 | $L^{-1}\mathbf y$、$L^{-\top}q$、归一化等价式和逆范数界 |
| FH-TC6 | 明确的族内独立有界创新 | 证明 MDS 不足以删去末槽加权历史噪声交叉项 |
| FH-TC7 | 指定物理一次块目标和同一幅度噪声项 | 物理证书不大于通用特征/HS 证书，存在严格例子 |
| FH-TC8 | 另行已认证 $\delta_H^{\rm comp}$；数值证书另需认证上界 | 实际输出继承 $C_H+\delta_H^{\rm comp}$；不自动核验计算合同 |

| 对象 | 当前标签前可用？ | 本稿的使用方式 |
| --- | --- | --- |
| $\tau,G,z_1,\ldots,z_H,b_1,\ldots,b_n$ | 是 | 证书全部输入 |
| $y_1,\ldots,y_n$ | 是 | source 预测；也已包含在连续精确状态历史中 |
| $K,\kappa,\vartheta_H,\zeta_H,\mathcal D_H,C_H,C_H^{\rm geom}$ | 是，按给定公式计算 | 有限前缀可观测量 |
| $Q,B,W_g,\mu_H,e_H$ | 未知系统下不作为可用输入 | 定义证明目标；可由有真实参数的评价器评分 |
| 实现 $\xi_s$、$S_n$、$\lVert\sum_s\vartheta_{s,H}\xi_s\rVert$ | 不由本合同提供 | 证明或 oracle 事后评分；不能冒称证书输入 |
| $y_H,\xi_H$ | 否 | 第 $H$ 次预测后才揭晓或实现；不进入 $C_H$ |

**结论的量词。** 对每个固定有限前缀，只要实际历史创新满足给定幅度合同，就有 (TC.20) 和 (TC.20c)；在主 B-MDS 合同下这一事件概率为 $1$。因此若某个已经可见的前缀满足
$C_H^{\rm geom}+\delta_H^{\rm comp}\le\varepsilon$，就获得该末槽实际输出的干净预测精度保证；原接口 $C_H+\delta_H^{\rm comp}\le\varepsilon$ 同样充分。这没有证明自然轨迹随 $H$ 增长必使 $\zeta_H$ 或 $\sum_s|\vartheta_{s,H}|b_s$ 趋于零，也没有从平均误差小推出末槽误差小，更没有宣告完整算子恢复。额外的长期覆盖、持续创新处理或算法变更不属于本文件。
