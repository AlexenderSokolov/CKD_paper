# 有限时域过程噪声：指数状态势与 source 联合期望风险

**日期：2026-12-12。任务：J1。状态：完整解析证明与非作者逐式复核均已通过；最终版本哈希及审阅范围见 reviews/J1_J2_independent_review.md。**

本文继续同一条真实受扰 CKD 轨迹上的有限时域问题。保留共享几何、实际指数核、指定目标、单位在线增益 source、准确观测与精确算术；不替换核，不重启轨迹，不改变训练协议。新的结论是一个事前期望物理风险界：把指数状态势与 source 剩余能量放在同一个条件期望中，处理它们对过去创新的共同依赖。

继承对象分别见 [状态与核](../01_STATE_KERNEL.md)、[source 能量](../02_SOURCE_ENERGY.md)、[物理风险](../03_PHYSICAL_RISK.md)。本稿重新给出所用定义、能量恒等式与全部新增概率证明，引用只说明与旧稿的接口。计划及范围见 [00_PLAN.md](00_PLAN.md)。

## 1. 模型、信息、主合同和 source 能量

### 1.1 固定系统与旋转状态

固定整数 $d\ge1$、有限整数 $H\ge1$、$|\tau|<1$ 和一个固定的 $Q\in O(d)$。令 $m=2d$，并定义

$$
G=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\qquad
B=[\tau(Q-I_d)\ \ Q],\qquad
C=\begin{pmatrix}\tau(Q-I_d)&Q\\I_d&0\end{pmatrix},\qquad
J=\binom{I_d}{0}.
\tag{J.1}
$$

同一条实际轨迹满足

$$
z_t=(x_t,x_{t-1}),\qquad z_{t+1}=Cz_t+J\xi_t,\qquad
y_t=x_{t+1}=Bz_t+\xi_t.
\tag{J.2}
$$

直接分块相乘给出

$$
G\succ0,\qquad C^\top GC=G,\qquad J^\top GJ=I_d,
\qquad BG^{-1}B^\top=\frac{I_d}{1-\tau^2}.
\tag{J.3}
$$

例如 $G$ 在和、差子空间上的特征值为 $1+\tau$、$1-\tau$，且
$G^{-1}=(1-\tau^2)^{-1}\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix}$，可直接核对最后一式。
写 $R=G^{1/2}$，并令

$$
O=RCR^{-1},\qquad D_t=O^{-t}RJ,\qquad
w_t=O^{-(t-1)}Rz_t.
\tag{J.4}
$$

由 (J.3)，$O$ 正交、$D_t^\top D_t=I_d$，于是

$$
w_{t+1}=w_t+\Delta_t,\qquad \Delta_t=D_t\xi_t,
\qquad \|\Delta_t\|=\|\xi_t\|,
\qquad h_t:=\|z_t\|_G^2=\|w_t\|^2.
\tag{J.5}
$$

所有向量范数为欧氏范数，$\|z\|_G^2=z^\top Gz$；$\|\cdot\|_{\rm op}$、$\|\cdot\|_{\rm HS}$ 分别表示算子范数与 Hilbert–Schmidt 范数。$\preceq$ 为实对称矩阵的半正定序。所有矩阵平方根均为唯一的半正定平方根。

### 1.2 信息与条件线性 MGF 代理

沿用原过滤

$$
\mathcal F_t^-\subseteq\mathcal F_t\subseteq\mathcal F_{t+1}^-,
\qquad \mathcal F_0:=\mathcal F_1^-.
\tag{J.6}
$$

$z_t,W_{t-1}$ 对 $\mathcal F_t^-$ 可测，$\xi_t$ 对 $\mathcal F_t$ 可测。初态可以是确定向量，也可以是 $\mathcal F_0$ 可测的随机向量；正式定理假设

$$
\|w_1\|=\|z_1\|_G\le r_0<\infty\quad\text{几乎处处},
\tag{J.7}
$$

其中 $r_0$ 是确定常数。不要求初态与后续创新独立。

主合同为 B-MDS：对相关的 $1\le t\le H$，有确定幅度 $b_t\ge0$，使

$$
\|\xi_t\|\le b_t,\qquad
\mathbb E[\xi_t\mid\mathcal F_t^-]=0.
\tag{J.8}
$$

若另外给出确定条件总能量预算，则记

$$
s_t^2:=\mathbb E[\|\xi_t\|^2\mid\mathcal F_t^-]
\le\sigma_t^2\le b_t^2,\qquad V_H=\sum_{t=1}^H\sigma_t^2.
\tag{J.9}
$$

$b_t^2$ 和 $\sigma_t^2$ 是整个 $d$ 维创新的平方能量，不是每坐标方差。

为利用状态的方向信息，给定确定的对称半正定矩阵
$\Gamma_t\in\mathbb R^{m\times m}$，$1\le t<H$，满足对每个确定 $\theta\in\mathbb R^m$，

$$
\boxed{
\mathbb E[\exp(\theta^\top\Delta_t)\mid\mathcal F_t^-]
\le\exp\!\left(\frac12\theta^\top\Gamma_t\theta\right).}
\tag{J.10}
$$

$\Gamma_t$ 称为**条件线性 MGF 代理**，不将它默认识别为真实协方差。它可以依赖固定系统参数 $Q$，但不能依赖此时尚未揭晓的随机创新或事后选择的轨迹。系统的块矩阵名称不改为 $\Gamma_t$。后文不假设不同 $\Gamma_t$ 相互交换。

本稿在 (J.8) 的主合同内证明 (J.10) 的通用选择；已另行证明的更紧分布代理也可以使用。依赖未知 $Q$ 的 $D_t,\Gamma_t,w_t$ 是分析端坐标与常数，不是预测器额外获得的信息。

### 1.3 实际指数核、指定目标与能量恒等式

在实对称 Fock 空间
$\mathcal H=\bigoplus_{k\ge0}\operatorname{Sym}^k(\mathbb R^m)$ 中定义

$$
\phi_G(z)=\bigoplus_{k\ge0}\frac{(Rz)^{\otimes k}}{\sqrt{k!}},\qquad
\langle\phi_G(z),\phi_G(q)\rangle=e^{z^\top Gq}.
\tag{J.11}
$$

令 $\phi_t=\phi_G(z_t)$、$\kappa_t=\|\phi_t\|^2=e^{h_t}$。
若 $\pi_1$ 读取一次块，指定目标为

$$
W_g=BR^{-1}\pi_1,\qquad W_g\phi_t=\mu_t:=Bz_t,\qquad
a_0:=\|W_g\|_{\rm HS}^2=\frac d{1-\tau^2}.
\tag{J.12}
$$

最后的范数等式由 (J.3) 取迹得到，不以其他更小范数延拓替换 $W_g$。source 使用零初始化和单位在线增益：

$$
v_t^*=W_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{(y_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t},\qquad W_0=0.
\tag{J.13}
$$

写

$$
E_t=W_g-W_t,\quad e_t=\mu_t-v_t^*=E_{t-1}\phi_t,\quad
a_t=\|E_t\|_{\rm HS}^2,\quad
n_t=\frac{\|e_t\|^2}{\kappa_t},\quad
i_t=\frac{\|\xi_t\|^2}{\kappa_t}.
\tag{J.14}
$$

以下逐路径恒等式是联合证明的学习接口：

$$
\boxed{a_t=a_{t-1}-n_t+i_t,\qquad 0\le n_t\le a_{t-1}.}
\tag{J.15}
$$

为完整证明它，令 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$。由更新式，

$$
E_t=E_{t-1}P_t-\frac{\xi_t\nu_t^*}{\sqrt{\kappa_t}}.
$$

两项的 HS 内积为零，因为 $P_t\nu_t=0$。第一项的范数平方为
$a_{t-1}-\|E_{t-1}\nu_t\|^2=a_{t-1}-n_t$，第二项为 $i_t$，得到 (J.15)。
$n_t\le a_{t-1}$ 由单位方向上的作用不超过 HS 范数得到。因此

$$
c_t:=a_{t-1}-n_t\ge0,\qquad a_t=c_t+i_t,
\qquad a_t\le a_0+\sum_{u\le t}b_u^2.
\tag{J.16}
$$

$c_t,a_{t-1},n_t$ 均对 $\mathcal F_t^-$ 可测；$a_t$ 通常不是。定义需要控制的路径平均干净误差

$$
\mathcal A_H=\frac1H\sum_{t=1}^H\|e_t\|^2.
\tag{J.17}
$$

第 $H$ 个干净预测只依赖 $s<H$ 的创新；其风险界不需要执行第 $H$ 次更新。

## 2. 主合同确实提供所需 MGF

**引理 J-L1（有界条件零均值的线性 MGF）。** 在 (J.8) 下，以下两种确定代理都满足 (J.10)：

$$
\boxed{\Gamma_t=b_t^2D_tD_t^\top,\qquad
\text{或较宽的 }\Gamma_t=b_t^2I_m.}
\tag{J.18}
$$

**证明。** 先设一个实随机变量 $X$ 满足 $|X|\le a$、
$\mathbb E[X\mid\mathcal G]=0$，其中 $a\ge0$ 为确定数。$a=0$ 时结论显然。$a>0$ 时，指数函数在区间 $[-a,a]$ 上的弦界给

$$
e^X\le\frac{a+X}{2a}e^a+\frac{a-X}{2a}e^{-a}.
$$

取条件期望得 $\mathbb E[e^X\mid\mathcal G]\le\cosh a$。又
$(2k)!\ge2^kk!$，故逐项比较非负幂级数得到

$$
\cosh a=\sum_{k\ge0}\frac{a^{2k}}{(2k)!}
\le\sum_{k\ge0}\frac{(a^2/2)^k}{k!}=e^{a^2/2}.
$$

现在固定 $\theta$，令 $X=\theta^\top D_t\xi_t$。
其条件均值为零，且
$|X|\le b_t\|D_t^\top\theta\|$，所以

$$
\mathbb E[e^{\theta^\top D_t\xi_t}\mid\mathcal F_t^-]
\le\exp\!\left(\frac{b_t^2}{2}\|D_t^\top\theta\|^2\right).
$$

这证明第一个代理。$D_t^\top D_t=I_d$ 使 $D_tD_t^\top$ 为正交投影，故
$D_tD_t^\top\preceq I_m$，得到第二个代理。证毕。

这一步没有使用创新彼此独立、与过去状态独立或条件高斯性。一般的条件总方差上界 $\sigma_t^2$ 不能无证明地替换 (J.18) 中的 $b_t^2$。

## 3. 高斯积分工具：只引入分析中的辅助积分

**引理 J-L2（矩阵高斯积分）。** 若 $L\succ0$ 为 $m\times m$ 实对称矩阵，$u\in\mathbb R^m$，则

$$
\frac1{(2\pi)^{m/2}}\int_{\mathbb R^m}
\exp\!\left(-\frac12g^\top Lg+u^\top g\right)\,dg
=\det(L)^{-1/2}\exp\!\left(\frac12u^\top L^{-1}u\right).
\tag{J.19}
$$

**证明。** 完成平方：

$$
-\tfrac12g^\top Lg+u^\top g
=-\tfrac12(g-L^{-1}u)^\top L(g-L^{-1}u)
+\tfrac12u^\top L^{-1}u.
$$

对 $L$ 作正交对角化，再逐坐标缩放，积分的 Jacobian 为 $\det(L)^{-1/2}$；其余为标准高斯密度的积分 $1$。证毕。

特别地，若 $g\sim N(0,I_m)$ 只作为积分变量，则
$e^{\|x\|^2}=\mathbb E_g e^{\sqrt2g^\top x}$。

**引理 J-L3（条件线性 MGF 控制非中心二次指数）。** 设 $x$ 对 $\mathcal G$ 可测，随机向量 $Y$ 满足

$$
\mathbb E[e^{\theta^\top Y}\mid\mathcal G]
\le e^{\theta^\top V\theta/2}\quad\text{对每个确定 }\theta,
$$

其中 $V\succeq0$ 为确定矩阵。给定确定 $T\succeq0$，若

$$
L=I_m-2T^{1/2}VT^{1/2}\succ0,
$$

则

$$
\boxed{
\mathbb E[e^{(x+Y)^\top T(x+Y)}\mid\mathcal G]
\le\det(L)^{-1/2}
\exp\!\left(x^\top T^{1/2}L^{-1}T^{1/2}x\right).}
\tag{J.20}
$$

$T,V$ 可以奇异；不要求它们交换。

**证明。** 用辅助标准高斯积分和非负函数的条件 Tonelli 性质，得到

$$
\begin{aligned}
\mathbb E[e^{(x+Y)^\top T(x+Y)}\mid\mathcal G]
&=\mathbb E_g\!\left[
e^{\sqrt2g^\top T^{1/2}x}
\mathbb E[e^{\sqrt2g^\top T^{1/2}Y}\mid\mathcal G]\right]\\
&\le\mathbb E_g
\exp\!\left(\sqrt2g^\top T^{1/2}x+g^\top T^{1/2}VT^{1/2}g\right).
\end{aligned}
$$

在每个给定初始信息的样本上用 (J.19)，取
$u=\sqrt2T^{1/2}x$，即得结论。所有被积函数非负，因此交换积分不需要预先假定未知指数矩有限；右端的正定条件随后给出有限的条件上界。对每个确定参数几乎处处成立的 MGF 不等式，也可由 Tonelli 在参数积分下使用，不需要预设一个覆盖所有实参数的共同零测集。证毕。

这些辅助高斯变量没有被加入真实状态、source 或预测信息。它们仅用于证明指定指数函数的期望上界，不表示把实际创新替换成高斯创新。

## 4. 矩阵指数势及其一步条件超鞅性质

对 $1\le t\le H$ 定义确定的**未来代理和**

$$
\Sigma_t=\sum_{u=t}^{H-1}\Gamma_u,\qquad
K_t=I_m-2\Sigma_t,
\qquad \Sigma_H=0,\quad K_H=I_m.
\tag{J.21}
$$

本节及后面的矩阵定理使用有限时域充分条件

$$
\boxed{K_1=I_m-2\Sigma_1\succ0.}
\tag{J.22}
$$

由于 $0\preceq\Sigma_t\preceq\Sigma_1$，所有 $K_t$ 正定。定义

$$
\boxed{
\Phi_t(w)=\det(K_t)^{-1/2}\exp(w^\top K_t^{-1}w).}
\tag{J.23}
$$

**定理 FH-J1（指数状态势）。** 在第 1 节的假设、(J.10) 与 (J.22) 下，

$$
\Phi_t(w_t)\ge\kappa_t,\qquad \Phi_H(w_H)=\kappa_H,
\tag{J.24}
$$

且对所有 $1\le t<H$，

$$
\boxed{
\mathbb E[\Phi_{t+1}(w_{t+1})\mid\mathcal F_t^-]
\le\Phi_t(w_t).}
\tag{J.25}
$$

因此 $(\Phi_t(w_t),\mathcal F_t^-)_{t=1}^H$ 为可积的非负超鞅。

**证明：首先核验可积性。** 由 (J.5)、(J.7)–(J.8)，

$$
\|w_t\|\le r_0+\sum_{u<t}b_u\le r_0+\sum_{u<H}b_u=:R_H^{\rm qry}.
\tag{J.26}
$$

令 $\epsilon=\lambda_{\min}(K_1)>0$。每个 $K_t$ 的特征值属于 $[\epsilon,1]$，所以

$$
\Phi_t(w_t)\le\epsilon^{-m/2}
\exp\!\left((R_H^{\rm qry})^2/\epsilon\right)<\infty.
\tag{J.27}
$$

这是确定常数；结合 (J.16)，后文涉及的能量与势函数乘积也可积。由 $K_t^{-1}\succeq I_m$、$\det K_t\le1$，得到 (J.24)。

**证明：一步条件比较。** (J.19) 给出精确积分表示

$$
\Phi_t(w)=\mathbb E_g
\exp\!\left(\sqrt2g^\top w+g^\top\Sigma_tg\right),
\qquad g\sim N(0,I_m).
\tag{J.28}
$$

利用 $w_{t+1}=w_t+\Delta_t$、$w_t$ 的预测前可测性、条件 Tonelli 以及 (J.10)，有

$$
\begin{aligned}
\mathbb E[\Phi_{t+1}(w_{t+1})\mid\mathcal F_t^-]
&=\mathbb E_g\!\left[
e^{\sqrt2g^\top w_t+g^\top\Sigma_{t+1}g}
\mathbb E[e^{\sqrt2g^\top\Delta_t}\mid\mathcal F_t^-]\right]\\
&\le\mathbb E_g
e^{\sqrt2g^\top w_t+g^\top(\Sigma_{t+1}+\Gamma_t)g}\\
&=\Phi_t(w_t),
\end{aligned}
$$

因为 $\Sigma_t=\Sigma_{t+1}+\Gamma_t$。此证明仅在标量二次型中相加矩阵，没有交换任何矩阵乘积。证毕。

本定理控制的是一个支配当前自核的可预测状态势。它不声称
$\mathbb E[\max_{t\le H}\kappa_t]\le\Phi_1(w_1)$；下面的联合证明不需要这样一个最大值断言。

## 5. 与 source 剩余能量联合，闭合物理风险

**定理 FH-J2（联合势–能量风险界）。** 在 FH-J1 的假设下，

$$
\boxed{
\mathbb E\!\left[\sum_{t=1}^H\|e_t\|^2\,\middle|\,\mathcal F_0\right]
\le a_0\Phi_1(w_1)
+\sum_{s=1}^{H-1}b_s^2
\mathbb E\!\left[\frac{\Phi_s(w_s)}{\kappa_s}\,\middle|\,\mathcal F_0\right].}
\tag{J.29}
$$

特别地，无条件期望满足

$$
\boxed{
\mathbb E\sum_{t=1}^H\|e_t\|^2
\le a_0\mathbb E\Phi_1(w_1)
+\sum_{s=1}^{H-1}b_s^2\mathbb E\frac{\Phi_s(w_s)}{\kappa_s}.}
\tag{J.30}
$$

所有量都有限。右端没有 $\xi_H,b_H,\Gamma_H$。

**证明。** 暂记 $\Phi_t=\Phi_t(w_t)$。对 $t<H$，由
$a_t=c_t+\|\xi_t\|^2/\kappa_t$、$c_t\ge0$ 且 $c_t,\kappa_t$ 对 $\mathcal F_t^-$ 可测，得到

$$
\begin{aligned}
\mathbb E[a_t\Phi_{t+1}\mid\mathcal F_t^-]
&=c_t\mathbb E[\Phi_{t+1}\mid\mathcal F_t^-]
+\frac1{\kappa_t}
\mathbb E[\|\xi_t\|^2\Phi_{t+1}\mid\mathcal F_t^-]\\
&\le c_t\Phi_t+
\frac{b_t^2}{\kappa_t}\mathbb E[\Phi_{t+1}\mid\mathcal F_t^-]\\
&\le (a_{t-1}-n_t)\Phi_t+b_t^2\frac{\Phi_t}{\kappa_t}.
\end{aligned}
\tag{J.31}
$$

这一步把 $\|\xi_t\|^2$ 用逐路径确定上界控制，保留了它与未来状态势的相关性。
由 $\|e_t\|^2=\kappa_tn_t\le\Phi_tn_t$，

$$
\|e_t\|^2+
\mathbb E[a_t\Phi_{t+1}\mid\mathcal F_t^-]
\le a_{t-1}\Phi_t+b_t^2\frac{\Phi_t}{\kappa_t}.
\tag{J.32}
$$

对 (J.32) 再在 $\mathcal F_0$ 下取条件期望，并对 $t=1,\ldots,H-1$ 求和。中间的联合项逐项抵消，得到

$$
\mathbb E\!\left[
\sum_{t=1}^{H-1}\|e_t\|^2+a_{H-1}\Phi_H
\,\middle|\,\mathcal F_0\right]
\le a_0\Phi_1+
\sum_{s<H}b_s^2\mathbb E[\Phi_s/\kappa_s\mid\mathcal F_0].
$$

最后，$\Phi_H=\kappa_H$ 且 $n_H\le a_{H-1}$，所以
$\|e_H\|^2\le a_{H-1}\Phi_H$。这给出 (J.29)。$H=1$ 时求和为空，直接使用同一终端不等式。再取期望得到 (J.30)。可积性已由 (J.16)、(J.26)–(J.27) 核验。证毕。

**相关性边界。** (J.31) 没有使用
$\mathbb E[a_t\Phi_{t+1}]=\mathbb E a_t\,\mathbb E\Phi_{t+1}$，也没有把
$\mathbb E[\|\xi_t\|^2\Phi_{t+1}\mid\mathcal F_t^-]$
拆成两个条件期望。因此不能仅凭 $s_t^2\le\sigma_t^2$ 就把本定理中的 $b_t^2$ 换成 $\sigma_t^2$。
例如，一个对称随机变量 $X$ 以总概率 $q\in(0,1)$ 取 $\pm b$、否则取 $0$，则

$$
\mathbb E[X^2e^{X^2}]=qb^2e^{b^2}
>qb^2(1-q+qe^{b^2})=\mathbb E[X^2]\,\mathbb E[e^{X^2}]
\quad(b>0).
$$

零均值没有消除这里的能量–指数相关性。本文的确定幅度处理正是为了避免该错误。

**实际下一状态风险。** 定义 $r_t=y_t-v_t^*=e_t+\xi_t$ 与
$\mathcal Y_H=H^{-1}\sum_{t\le H}\|r_t\|^2$。在原 $\mathcal F_t^-$ 下展开平方，因 $e_t$ 可测且创新条件零均值，有

$$
\mathbb E[\|r_t\|^2\mid\mathcal F_t^-]=\|e_t\|^2+s_t^2.
$$

故任何本文给出的 $\mathbb E\mathcal A_H\le U_H$ 都同时给出

$$
\boxed{
\mathbb E\mathcal Y_H
=\mathbb E\mathcal A_H+\frac1H\sum_{t\le H}\mathbb E s_t^2
\le U_H+\frac{V_H}{H}.}
\tag{J.33}
$$

当前第 $H$ 个创新只在这个实际风险的加性项中出现。式 (J.33) 是无条件期望关系，不将路径实现误差与其条件风险当成同一随机量。

## 6. 过去代理给出非交换安全的确定矩阵界

定义**过去代理和**

$$
\Lambda_s=\sum_{u=1}^{s-1}\Gamma_u,\qquad 1\le s\le H.
\tag{J.34}
$$

因此 $\Lambda_1=0$、$\Lambda_s+\Sigma_s=\Sigma_1$。这里的 $\Lambda_s$ 是状态增量代理，不是 source 的 Fock 投影 $P_t$。

**引理 J-L4（过去增量的条件线性 MGF）。** 对每个确定 $\theta\in\mathbb R^m$，

$$
\boxed{
\mathbb E[e^{\theta^\top(w_s-w_1)}\mid\mathcal F_0]
\le e^{\theta^\top\Lambda_s\theta/2}.}
\tag{J.35}
$$

**证明。** $w_s-w_1=\sum_{u<s}\Delta_u$。对最后一个增量在
$\mathcal F_{s-1}^-$ 下取条件期望；此前的增量和对该信息可测，故 (J.10) 给出因子
$e^{\theta^\top\Gamma_{s-1}\theta/2}$。随后用塔式法则条件化到 $\mathcal F_0$，并对更早增量重复。所有代理确定，因子逐个相乘即得 (J.35)。$s=1$ 时两侧均为 $1$。这个归纳没有将随机初态移出条件信息，也没有假设任何独立性。证毕。

对每个 $s$ 定义对称矩阵

$$
\boxed{
\mathcal M_s=I_m-2\Sigma_s
-4\Sigma_s^{1/2}\Lambda_s\Sigma_s^{1/2}.}
\tag{J.36}
$$

进一步定义

$$
\mathcal I_H(x)=\det(K_1)^{-1/2}e^{x^\top K_1^{-1}x},
\tag{J.37}
$$

$$
\mathcal R_s(x)=\det(\mathcal M_s)^{-1/2}
\exp\!\left(2x^\top\Sigma_s^{1/2}\mathcal M_s^{-1}\Sigma_s^{1/2}x\right).
\tag{J.38}
$$

**定理 FH-J3（确定矩阵期望界）。** 在 FH-J1 的假设下，(J.22) 自动保证每个 $\mathcal M_s\succ0$；无需再加一个过去–未来交换条件或额外的矩阵正定阈值。并且

$$
\boxed{
\mathbb E\!\left[\frac{\Phi_s(w_s)}{\kappa_s}\,\middle|\,\mathcal F_0\right]
\le\mathcal R_s(w_1).}
\tag{J.39}
$$

所以

$$
\boxed{
\mathbb E[\mathcal A_H\mid\mathcal F_0]
\le\frac1H\left[a_0\mathcal I_H(w_1)
+\sum_{s<H}b_s^2\mathcal R_s(w_1)\right].}
\tag{J.40}
$$

若 $w_1$ 确定，(J.40) 的右端就是保留初态方向的确定界。对任意满足 (J.7) 的随机初态，令

$$
\overline{\mathcal I}_H(r_0)
=\det(K_1)^{-1/2}
\exp\!\left(\frac{r_0^2}{\lambda_{\min}(K_1)}\right),
\tag{J.41}
$$

$$
\overline{\mathcal R}_s(r_0)
=\det(\mathcal M_s)^{-1/2}
\exp\!\left(2r_0^2\left\|
\Sigma_s^{1/2}\mathcal M_s^{-1}\Sigma_s^{1/2}
\right\|_{\rm op}\right).
\tag{J.42}
$$

则无条件的、确定的初态半径版本为

$$
\boxed{
\mathbb E\mathcal A_H
\le U_H^{\rm mat}(r_0)
:=\frac1H\left[a_0\overline{\mathcal I}_H(r_0)
+\sum_{s<H}b_s^2\overline{\mathcal R}_s(r_0)\right].}
\tag{J.43}
$$

**证明：先证全部分母正定。** 因 $K_1=I_m-2(\Sigma_s+\Lambda_s)$，直接展开得到

$$
\boxed{
\mathcal M_s
=(I_m-2\Sigma_s)^2
+2\Sigma_s^{1/2}K_1\Sigma_s^{1/2}\succ0.}
\tag{J.44}
$$

第一项为正定矩阵的平方，故严格正定；第二项半正定。展开时只用了
$\Sigma_s$ 与它自身的函数交换，没有将 $\Lambda_s$ 穿过 $\Sigma_s$。

**证明：对核比作二次指数积分。** 令

$$
T_s=K_s^{-1}-I_m\succeq0,
\qquad L_s=I_m-2T_s^{1/2}\Lambda_sT_s^{1/2}.
$$

由于 $K_s$ 与 $T_s$ 都是 $\Sigma_s$ 的谱函数，

$$
K_s^{1/2}T_s^{1/2}=(2\Sigma_s)^{1/2},\qquad
K_s^{1/2}L_sK_s^{1/2}=\mathcal M_s.
\tag{J.45}
$$

所以 $L_s\succ0$。又

$$
\frac{\Phi_s(w_s)}{\kappa_s}
=\det(K_s)^{-1/2}\exp(w_s^\top T_sw_s).
$$

将引理 J-L3 应用于条件信息 $\mathcal F_0$、$x=w_1$、
$Y=w_s-w_1$、$V=\Lambda_s$、$T=T_s$，使用 (J.35)，得到

$$
\mathbb E[\Phi_s(w_s)/\kappa_s\mid\mathcal F_0]
\le[\det K_s\det L_s]^{-1/2}
\exp\!\left(w_1^\top T_s^{1/2}L_s^{-1}T_s^{1/2}w_1\right).
$$

由 (J.45)，

$$
\det K_s\det L_s=\det\mathcal M_s,
\qquad
T_s^{1/2}L_s^{-1}T_s^{1/2}
=2\Sigma_s^{1/2}\mathcal M_s^{-1}\Sigma_s^{1/2}.
\tag{J.46}
$$

于是得到 (J.39)。将它代入 (J.29) 并除以 $H$，给出 (J.40)。
最后，对任意半正定矩阵 $A$ 使用
$w_1^\top Aw_1\le r_0^2\|A\|_{\rm op}$，再取期望，得到 (J.41)–(J.43)。证毕。

**矩阵次序与奇异方向。** (J.36) 中的
$\Sigma_s^{1/2}\Lambda_s\Sigma_s^{1/2}$ 不能一般地换成 $\Sigma_s\Lambda_s$；后者甚至不一定对称。(J.45)–(J.46) 同样保留夹乘。证明不取 $\Sigma_s^{-1}$ 或 $\Gamma_t^{-1}$，故秩为 $d$ 的注入代理、零代理和其他奇异情形全部包含在内。

## 7. 真正的一步标量代理：一个平方幅度预算阈值

**定理 FH-J4（$\Gamma_t=v_tI_m$ 的显式标量界）。** 假定存在确定数 $v_t\ge0$，使 (J.10) 对
$\Gamma_t=v_tI_m$ 成立。定义

$$
f_s=\sum_{u=s}^{H-1}v_u,\qquad
p_s=\sum_{u=1}^{s-1}v_u,\qquad
q_H:=\sum_{u=1}^{H-1}v_u=f_s+p_s.
\tag{J.47}
$$

若 $q_H<1/2$，则

$$
\Phi_s(w)=\frac{\exp(\|w\|^2/(1-2f_s))}{(1-2f_s)^d}.
\tag{J.48}
$$

写

$$
\delta_s=1-2f_s-4f_sp_s.
\tag{J.49}
$$

则所有 $\delta_s$ 严格为正，且

$$
\boxed{
\begin{aligned}
\mathbb E[\mathcal A_H\mid\mathcal F_0]
\le\frac1H\Bigg[
&\frac{a_0}{(1-2q_H)^d}
\exp\!\left(\frac{h_1}{1-2q_H}\right)\\
&+\sum_{s<H}\frac{b_s^2}{\delta_s^d}
\exp\!\left(\frac{2f_sh_1}{\delta_s}\right)
\Bigg].
\end{aligned}}
\tag{J.50}
$$

将 $h_1$ 换成 $r_0^2$ 即给确定的无条件界，记为 $U_H^{\rm scalar}(r_0)$。这里的幂为 $d$，因为状态维数是 $m=2d$、高斯行列式幂为 $m/2$。

**证明。** 此时 $\Sigma_s=f_sI_m$、$\Lambda_s=p_sI_m$。
在 FH-J1、FH-J3 中直接代入便得到 (J.48)–(J.50)，并且
$\mathcal M_s=\delta_sI_m$。也可直接验证

$$
\delta_s=(1-2f_s)^2+2f_s(1-2q_H)>0.
\tag{J.51}
$$

若 $f_s=0$，右端第一项为 $1$；若 $f_s>0$，第二项为正。因此一个条件 $q_H<1/2$ 就保证真正标量代理的全部分母。证毕。

**更简洁的单预算版本。** 记 $\mathsf B_{H-1}=\sum_{s<H}b_s^2$。因为

$$
\delta_s-(1-2q_H)=2p_s(1-2f_s)\ge0,\qquad f_s\le q_H,
$$

(J.50) 进一步给出

$$
\boxed{
\mathbb E\mathcal A_H
\le\frac{a_0e^{r_0^2}+\mathsf B_{H-1}}
{H(1-2q_H)^d}
\exp\!\left(\frac{2q_Hr_0^2}{1-2q_H}\right).}
\tag{J.52}
$$

证明只需将每个噪声项的 $\delta_s^{-d}$ 用 $(1-2q_H)^{-d}$ 上界，将
$2f_s/\delta_s$ 用 $2q_H/(1-2q_H)$ 上界，再使用
$r_0^2/(1-2q_H)=r_0^2+2q_Hr_0^2/(1-2q_H)$。

由引理 J-L1，主合同总可以取 $v_t=b_t^2$，从而 $q_H=\mathsf B_{H-1}$。
此时 (J.50)、(J.52) 在

$$
\boxed{\sum_{s<H}b_s^2<\frac12}
\tag{J.53}
$$

的有限时域区域内成立，不需要额外的次高斯假设。若已证明某个固定创新分布有更小的 $v_t$，可缩小 $q_H$，但 source 注入系数仍然是原幅度 $b_s^2$。方向 MGF 代理与向量总能量是两个不同对象。

新的常数依赖幅度平方和，而不是查询半径中的幅度和。这里并未证明它在所有参数下小于旧的确定最坏半径界；特别是 $q_H\uparrow1/2$ 时本界可以很宽。固定非零 $b$ 而持续增加 $H$ 会最终离开 (J.53)，不能从显示的 $H^{-1}$ 因子推断长期衰减率。

## 8. 一般矩阵代理的标量谱包络：只在证明末端替换

矩阵注入方向或二步几何常能给出比逐步 $v_tI_m$ 更小的累计谱上界，但这种累计上界未必满足正确的一步递推。本节明确它的合法使用方式。

**定理 FH-J5（由过去/未来谱包络得到确定标量风险界）。** 保留实际合法的矩阵代理 $\Gamma_t$、它们的和 $\Sigma_s,\Lambda_s$，以及 FH-J1–FH-J3 的定义。假设给定确定非负数 $f_s,p_s$，使

$$
\Sigma_s\preceq f_sI_m,\qquad \Lambda_s\preceq p_sI_m.
\tag{J.54}
$$

取 $p_1=0$，并要求 $f_1<1/2$，从而保证实际矩阵条件 (J.22)。对每个 $s<H$，为使用下面的这一项谱包络，另要求

$$
\boxed{\delta_s^{\rm env}:=1-2f_s-4f_sp_s>0.}
\tag{J.55}
$$

这个条件也蕴含 $f_s<1/2$。则

$$
\boxed{
\mathbb E\!\left[\frac{\Phi_s(w_s)}{\kappa_s}\,\middle|\,\mathcal F_0\right]
\le(\delta_s^{\rm env})^{-d}
\exp\!\left(\frac{2f_sh_1}{\delta_s^{\rm env}}\right).}
\tag{J.56}
$$

因此有确定界

$$
\boxed{
\mathbb E\mathcal A_H\le U_H^{\rm env}(r_0)
:=\frac1H\left[
\frac{a_0e^{r_0^2/(1-2f_1)}}{(1-2f_1)^d}
+\sum_{s<H}\frac{b_s^2e^{2f_sr_0^2/\delta_s^{\rm env}}}
{(\delta_s^{\rm env})^d}\right].}
\tag{J.57}
$$

同一式用 $h_1$ 替换 $r_0^2$，也是对 $\mathcal F_0$ 的条件界。

**证明。** 给定 $s$，先对已经证明合法的实际矩阵势函数作逐点上界。由
$0\preceq\Sigma_s\preceq f_sI_m$，其特征值落在 $[0,f_s]$，故

$$
\det K_s\ge(1-2f_s)^m,\qquad
K_s^{-1}-I_m\preceq\alpha_sI_m,\qquad
\alpha_s:=\frac{2f_s}{1-2f_s}.
$$

于是

$$
\frac{\Phi_s(w_s)}{\kappa_s}
\le(1-2f_s)^{-d}\exp(\alpha_s\|w_s\|^2).
\tag{J.58}
$$

另一方面，(J.35) 和 $\Lambda_s\preceq p_sI_m$ 给出过去增量在
$\mathcal F_0$ 下的标量 MGF 代理 $p_sI_m$。在引理 J-L3 中取
$T=\alpha_sI_m,V=p_sI_m,x=w_1$。其正定条件正好是

$$
1-2\alpha_sp_s
=\frac{\delta_s^{\rm env}}{1-2f_s}>0.
$$

因此

$$
\begin{aligned}
\mathbb E[\Phi_s(w_s)/\kappa_s\mid\mathcal F_0]
&\le(1-2f_s)^{-d}(1-2\alpha_sp_s)^{-d}
\exp\!\left(\frac{\alpha_sh_1}{1-2\alpha_sp_s}\right)\\
&=(\delta_s^{\rm env})^{-d}
\exp\!\left(\frac{2f_sh_1}{\delta_s^{\rm env}}\right),
\end{aligned}
$$

包括 $f_s=0$ 时 $\alpha_s=0$ 的情形。对初始势函数同样用
$\Sigma_1\preceq f_1I_m$ 得到
$\Phi_1(w_1)\le(1-2f_1)^{-d}e^{h_1/(1-2f_1)}$。
代入 FH-J2，最后用 $h_1\le r_0^2$，得到 (J.57)。证毕。

**与 FH-J4 的区别。** 本节的 $f_s,p_s$ 是各自累计矩阵的上界，通常没有
$f_s+p_s=f_1$。所以仅有 $f_1<1/2$，不能由 (J.51) 自动推出全部
$\delta_s^{\rm env}>0$；每一项必须单独核验。若某个谱包络分母不正，只是这一标量替换没有给出有限数值界。在实际 $K_1\succ0$ 时，FH-J3 的精确矩阵 $\mathcal M_s$ 仍由 (J.44) 保证正定。

**谱包络的额外条件确实可能失败。** 取合法系统 $d=1,\tau=0,Q=1,H=3$，并取
$\Gamma_t=vD_tD_t^\top$、$v=0.4$。这时两个注入子空间正交，

$$
\Gamma_1=v\begin{pmatrix}0&0\\0&1\end{pmatrix},\qquad
\Gamma_2=v\begin{pmatrix}1&0\\0&0\end{pmatrix},\qquad
\Sigma_1=vI_2.
$$

因此实际 $K_1=0.2I_2\succ0$。连续一步和两步的最优标量谱上界均为 $v$。
在 $s=2$ 取分别合法的 $f_2=p_2=v=0.4$，却有

$$
\delta_2^{\rm env}=1-2(0.4)-4(0.4)^2=-0.44<0.
$$

实际矩阵夹乘 $\Sigma_2^{1/2}\Lambda_2\Sigma_2^{1/2}=0$，所以
$\mathcal M_2=I_2-2\Gamma_2\succ0$，矩阵界仍适用。
例如取两个独立的对称创新 $\xi_t=\pm\sqrt v$，这些代理即由引理 J-L1 保证合法。
此例只核验谱包络的逻辑边界，没有改变主定理的过程或预测协议。

如果另有证明表明任意连续 $n$ 步的代理和不超过 $c_nI_m$，可以取
$f_s=c_{H-s}$、$p_s=c_{s-1}$ 并按 (J.55) 检查。整个证明仍从真实的矩阵势
$\Phi_s$ 出发，不把 $c_n-c_{n-1}$ 当作合法的一步 MGF 代理，也不声称由
$(1-2c_{H-s})^{-d}\exp(\|w_s\|^2/(1-2c_{H-s}))$ 本身构成超鞅。

## 9. 边界、阈值与信息核验

### 9.1 $H=1$：没有过去创新

此时代理和为空，$\Sigma_1=\Lambda_1=0$、$K_1=\mathcal M_1=I_m$。
所以 $\Phi_1(w_1)=e^{h_1}$，所有注入和为空，得到

$$
\mathbb E\|e_1\|^2\le a_0\mathbb E e^{h_1}\le a_0e^{r_0^2}.
\tag{J.59}
$$

实际上 $v_1^*=0$、$e_1=Bz_1$，而上述不等式正是指定目标的 HS 能量上界。
任意改变当前 $\xi_1$ 都不改变这个干净预测界；实际下一状态风险再加
$\mathbb E s_1^2$。

### 9.2 零创新与末槽创新

若相关创新均为零，并采用相应的零合同 $b_s=0,\Gamma_s=0$，则
$w_t=w_1$、$\kappa_t=e^{h_1}$、$\Phi_t=e^{h_1}$、$\mathcal R_s=1$。
矩阵、标量及包络界都退化为

$$
\boxed{\mathbb E\mathcal A_H\le\frac{a_0\mathbb E e^{h_1}}H
\le\frac{a_0e^{r_0^2}}H.}
\tag{J.60}
$$

确定初态时这就是原共享无噪轨道的恒定自核 source 预算。
若只在第 $H$ 个位置产生创新，全部查询仍与无噪情况相同；上述干净界保持不变，(J.33) 的实际风险再包含第 $H$ 个创新能量。
若实际创新为零但人为保留很宽的正代理和正幅度声明，上界只会保留相应保守性，不能据此声称零预算退化失败。

### 9.3 随机初态与可积性

全部条件结论先在原初始信息 $\mathcal F_0=\mathcal F_1^-$ 下成立，再用确定半径
$r_0$ 得到无条件有限界。因此随机初态无需独立性，确定初态则可以保留
(J.37)–(J.40) 中的实际方向。
若取消 (J.7)，仅有初态有限二阶矩不能保证这些指数常数可积；需要单独验证相应初始指数矩。本稿没有用一个未声明的初态指数矩假设替代 (J.7)。

### 9.4 阈值仅是本构造的充分条件

在有界初态和有限 $b_t$ 的主合同下，任意固定有限 $H$ 都有确定查询半径
(J.26)，而 (J.15) 给出严格过去能量预算。因此即使 (J.22)、(J.53) 或
(J.55) 失败，实际有限时域 source 风险仍由旧的有限最坏半径界控制。
这些阈值不能称为实际风险发散阈值或噪声必要条件。

同一系统族内可直接检验这个区别：取

$$
d=1,\quad\tau=0,\quad Q=1,\quad z_1=(0,0),\quad H=2,
\qquad \xi_1=\pm b\text{ 各概率 }1/2,\quad\xi_2=0.
$$

首步 $e_1=0$、$\kappa_1=1$，更新后 $W_1=\xi_1\phi_G(0)^*$。
第二步 $z_2=(\xi_1,0)$、$\mu_2=0$，且
$\langle\phi_G(0),\phi_G(z_2)\rangle=1$，所以
$v_2^*=\xi_1$、$e_2=-\xi_1$。于是

$$
\mathbb E\mathcal A_2=b^2/2<\infty\quad\text{对每个有限 }b.
\tag{J.61}
$$

合法代理 $\Gamma_1=b^2D_1D_1^\top$ 的非零特征值为 $b^2$，所以本势函数条件要求
$2b^2<1$。当 $b\ge1/\sqrt2$ 时，该充分条件失败而实际风险仍有限。

### 9.5 结论的用途与未覆盖的问题

本稿的右端由初态、有限时域、幅度合同与确定 MGF 代理给出，是事前期望风险界。
它与已实现前缀上的后缀核证书 $F_H/H$ 是不同对象；不能把试验中
$F_H/H$ 的样本均值称为本文的事前理论常数。实际矩阵代理可能依赖固定未知
$Q$，用于分析或知道系统真值的评分端；若需要不含 $Q$ 的统一常数，应使用已经证明的标量代理或谱包络，不能向预测器注入 $Q$ 或创新实现值。

联合望远镜只使用原过滤下的一步条件期望，没有在依赖未来创新的事件上重新假定零均值。
所有干净风险注入项严格到 $s<H$，所有矩阵比较保留正确的乘积次序，所有正式有限期望结论使用确定或确定有界初态。
这些结果没有推出自然受扰轨迹的完整算子恢复、末步误差收敛、无限时域一致性或新训练协议。

## 10. 交付接口与独立复核范围

| 接口 | 可直接使用的公式 | 必须核对的条件 |
| --- | --- | --- |
| 一般 B-MDS 的一步代理 | (J.18) | $b_t$ 是向量范数幅度；使用原 $\mathcal F_t^-$ 的零均值。 |
| 矩阵状态势 | (J.23)、(J.25) | $I_m-2\sum_{s<H}\Gamma_s\succ0$；代理确定。 |
| 联合 source 期望风险 | (J.29)–(J.30) | 单位在线增益；注入使用逐路径 $b_s^2$；严格 $s<H$。 |
| 保留初态方向的矩阵界 | (J.36)–(J.40) | 使用对称夹乘；同一组过去/未来代理。 |
| 随机有界初态的矩阵界 | (J.41)–(J.43) | $\|z_1\|_G\le r_0$；无需初态独立性。 |
| 真正一步标量代理 | (J.47)–(J.52) | $q_H=\sum_{s<H}v_s<1/2$；$f_s+p_s=q_H$。 |
| 主合同的简单选择 | (J.53) | $v_s=b_s^2$ 由本稿自足证明，不是额外分布假设。 |
| 几何累计谱包络 | (J.54)–(J.57) | 单独检查每个 $\delta_s^{\rm env}>0$；不冒充一步超鞅。 |
| 真实下一状态风险 | (J.33) | 在干净风险界上加 $V_H/H$；不要重复计入过去创新。 |

非作者复核已重点检查：(J.31) 的相关性保留、(J.35) 的原过滤与初态条件、
(J.44)–(J.46) 的非交换矩阵代数、标量与包络阈值的区别、$H=1$ 与零噪声退化、有限期望的条件，以及不将充分阈值表述成实际风险的必要阈值。
