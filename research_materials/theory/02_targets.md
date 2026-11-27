# 02｜目标与归一化

← [01｜动力学与状态表示](01_representation.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [03｜可实现性与周期失配](03_compatibility.md) →

CKD 的深度固定点把历史信息汇成什么预测？沿因果方程逐行展开，会得到一个在线投影过程，其第 $t$ 步处理的目标是

$$
h_t=\kappa_tc_ty_t.
$$

**source 校正取 $c_t=1/\kappa_t$，使有效目标回到 $y_t$；正的 row 缩放保留固定点。** raw 与 source 都执行正交 Kaczmarz 投影，它们使用的目标约束与预测读出由同一个公式确定。

本页先从因果方程导出这条目标公式，再比较归一化对固定点和有限层计算的影响，最后给出深度迭代的优化刻画。返回 [CKD 研究总纲](../README.md)。


## 1. 对象与条件：特征、因果权重和可见目标

固定前缀长度 $T<\infty$。输入 $p_t$ 的特征是 $\phi_t=\phi(p_t)\in\mathcal H$，核与自核为

$$
K(p_t,p_s)=\langle\phi_t,\phi_s\rangle,
\qquad
\kappa_t=K(p_t,p_t)=\lVert\phi_t\rVert^2>0.
$$

$K$ 是实半正定核，完整 Gram 矩阵因此对称半正定。施加因果掩码后，记

$$
H_{t,s}=\mathbf1_{s\le t}K(p_t,p_s),
\qquad
D_\kappa=\operatorname{diag}(\kappa_1,\ldots,\kappa_T).
$$

$H$ 是施加因果掩码后的下三角矩阵，一般不对称。它的每个对角元严格为正，因此无论完整 Gram 矩阵是否秩亏，$H$ 都可逆。

取正标度 $d_t,c_t>0$，令

$$
D_d=\operatorname{diag}(d_t),\quad
D_c=\operatorname{diag}(c_t),\quad
A=D_dHD_c.
$$

其中 $d_t$ 是行标度，$c_s$ 是源位置的列标度。分量形式为

$$
A_{t,s}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s.
$$

目标 $y_t\in\mathbb R^d$；在二阶预测中是 $x_{t+1}$。位置 $t$ 可读取的目标是 $y_s$、$s<t$；核和中的 $s\le t$ 则保留自位置预测值。因此预测项包含对角，目标项严格位于对角下方。

以下固定点公式适用于任意目标序列。需要预测预算时，再加入原目标可实现条件 $y_t=W_g\phi_t$；研究缩放目标失配时，也会明确使用这一条件。


<a name="tar-01"></a>

## 2. TAR-01｜因果方程给出唯一固定点

### 陈述

令 $V^\ell,Y\in\mathbb R^{T\times d}$ 的第 $t$ 行分别为 $(v_t^\ell)^\top,y_t^\top$，$D_A=\operatorname{diag}(A_{t,t})$。原稿深度更新等价于

$$
V^{\ell+1}
=V^\ell-\eta\bigl(AV^\ell-(A-D_A)Y\bigr).
$$

对 $\eta\ne0$，固定点唯一，满足

$$
AV^*=(A-D_A)Y,
\qquad
V^*=A^{-1}(A-D_A)Y.
$$

令残差矩阵 $R=Y-V^*$，则

$$
H D_cR=D_\kappa D_cY,
$$

从而

$$
R=D_c^{-1}H^{-1}D_\kappa D_cY,
\qquad
V^*=Y-D_c^{-1}H^{-1}D_\kappa D_cY.
$$

闭式中的行标度 $D_d$ 已经消去，因而所有正行缩放都对应同一个固定点。证明只需展开因果索引，再利用下三角矩阵的可逆性。


<a name="tar-01-proof-1"></a>

<details>
<summary>TAR-01 证明：对角目标排除与三角回代</summary>


逐行展开原更新：

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}A_{t,s}v_s^\ell
+\eta\sum_{s<t}A_{t,s}y_s.
$$

第一组和是 $(AV^\ell)_t$，第二组和是 $((A-D_A)Y)_t$，所以得到矩阵式。由于 $A-D_A$ 严格下三角，第 $t$ 行只读取过去目标，最后一行目标 $y_T$ 也被排除。

固定点要求 $\eta(AV^*-(A-D_A)Y)=0$。由于 $\eta\ne0$，等价于上述线性系统。$A$ 下三角且 $A_{t,t}=d_t\kappa_tc_t>0$，因此可逆，解唯一。

用 $R=Y-V^*$，有

$$
AR=AY-AV^*=D_AY.
$$

又 $D_A=D_dD_\kappa D_c$ 且 $A=D_dHD_c$，左乘 $D_d^{-1}$ 得

$$
HD_cR=D_\kappa D_cY.
$$

再依次左乘 $H^{-1}$、$D_c^{-1}$ 得到闭式。矩阵乘法次序决定这个结果，其中 $H^{-1}$ 与 $D_\kappa$ 或 $D_c$ 一般不可交换。

逐行也可写成

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(p_t,p_s)c_s(y_s-v_s^*).
$$

第一位置的右端为空，故 $v_1^*=0$；以后每一行由过去残差确定。这与 [01｜动力学与状态表示](01_representation.md) 的 REP-03 一致。


</details>


### source 的单位对角形式

未做行缩放的 source 权重记为 $L$，其对角为 $1$。上述因果更新因此写成

$$
V^{\ell+1}=V^\ell-\eta LV^\ell+\eta(L-I)Y,
\qquad L_{t,t}=1.
$$

预测项与目标项分别使用 $L$ 和 $L-I$，对应自位置预测与严格历史目标。


<a name="tar-02"></a>

## 3. TAR-02｜原 Lemma 1：固定点插值的有效目标

### 完整陈述

沿用第 1 节条件，定义更新前预测残差

$$
r_t=y_t-v_t^*,
\qquad
W_t=\sum_{s\le t}c_sr_s\phi_s^*,
\qquad W_0=0.
$$

这里 $\phi_s^*:\mathcal H\to\mathbb R$ 是与 $\phi_s$ 对应的线性泛函，$c_sr_s\phi_s^*$ 是从 $\mathcal H$ 到输出空间的秩一算子。则

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},
\qquad
h_t=\kappa_tc_ty_t,
$$

并且

$$
W_t
=W_{t-1}
+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

因此固定点诱导的隐式在线算法依次处理约束 $W\phi_t=h_t$。这是原稿 **Lemma 1, The fixed-point interpolation target**（lem:target）。推导的关键是把第 $t$ 行历史残差和识别为 $W_{t-1}\phi_t$。


<a name="tar-02-proof-1"></a>

<details>
<summary>TAR-02 完整证明：从固定点方程导出在线投影</summary>


第 $t$ 行固定点方程除以 $d_t$ 后为

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(p_t,p_s)c_sr_s.
$$

由核表示和 $W_{t-1}$ 定义，右端正好是 $W_{t-1}\phi_t$，故

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t}.
$$

从 $h_t=\kappa_tc_ty_t$ 中减去 $W_{t-1}\phi_t$：

$$
h_t-W_{t-1}\phi_t
=\kappa_tc_t(y_t-v_t^*)
=\kappa_tc_tr_t.
$$

又定义直接给出 $W_t-W_{t-1}=c_tr_t\phi_t^*$，代入即可得到

$$
W_t-W_{t-1}
=\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

正自核、正标度、核特征和因果方程保证每一步更新都定义良好。共同插值算子是否存在，决定这些逐步约束在长期访问时能否相容。


</details>


### 从当前约束到长期预测

第 $t$ 次隐式更新把 $W_{t-1}$ 投影到当前约束集合 $W\phi_t=h_t$。全部约束若有共同插值算子，就可以相对于该算子分析误差；周期约束彼此不相容时，更新则可能进入带有非零预测残差的周期。这个长期问题由 [03｜可实现性与周期失配](03_compatibility.md) 的评价空间判据处理。

这里有两种初始化。$V^0$ 初始化深度迭代；唯一的有限前缀固定点由因果方程决定。$W_0=0$ 则来自本引理中残差和的定义。给在线规则另设非零 $W_0$，相当于加入先验项；CMP-03 会在周期张成空间中分析一般初始化的长期影响。


<a name="tar-03"></a>

## 4. TAR-03｜raw 与 source 都是正交 Kaczmarz

### 4.1 共同的投影形式

对任意非零 $\phi_t$，考虑 Hilbert–Schmidt 算子空间中的仿射集合

$$
\mathcal C_t(h_t)=\{W:W\phi_t=h_t\}.
$$

TAR-02 的更新是从 $W_{t-1}$ 到这个集合的正交投影。多输出时，各输出行共同满足指定向量值。证明把任意可行修正分解为沿 $\phi_t$ 的最小修正和一个正交分量。


<a name="tar-03-proof-1"></a>

<details>
<summary>TAR-03 证明：可行修正与正交最小范数性质</summary>


令 $\delta_t=h_t-W_{t-1}\phi_t$。取

$$
U_0=\frac{\delta_t}{\kappa_t}\phi_t^*.
$$

因为 $\phi_t^*\phi_t=\kappa_t$，有 $U_0\phi_t=\delta_t$，所以 $W_{t-1}+U_0$ 满足当前约束。

任意另一修正 $U$ 若同样满足 $U\phi_t=\delta_t$，可写成 $U=U_0+Z$，其中 $Z\phi_t=0$。Hilbert–Schmidt 内积满足

$$
\langle U_0,Z\rangle_{\mathrm{HS}}
=\frac{\langle\delta_t,Z\phi_t\rangle}{\kappa_t}=0.
$$

于是

$$
\lVert U\rVert_{\mathrm{HS}}^2
=\lVert U_0\rVert_{\mathrm{HS}}^2+\lVert Z\rVert_{\mathrm{HS}}^2
\ge\lVert U_0\rVert_{\mathrm{HS}}^2.
$$

最小修正唯一地在 $Z=0$ 时取得，这就证明了正交投影性质。有限维时，它是 Frobenius 内积下的最小范数修正。


</details>


### 4.2 两个算法投影到不同的约束

**raw：** $c_t=1$，约束为 $W\phi_t=\kappa_ty_t$。更新前读出为 $v_t^*=W_{t-1}\phi_t/\kappa_t$，参数更新为 $W_t=W_{t-1}+r_t\phi_t^*$。

**source：** $c_t=1/\kappa_t$，约束为 $W\phi_t=y_t$。更新前读出为 $v_t^*=W_{t-1}\phi_t$，参数更新为 $W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$。

raw 投影到缩放目标，source 投影到原目标；各自的读出和参数更新共同定义了对应的预测器。

若原目标有表示 $y_t=W_g\phi_t$，source 的误差相对于 $W_g$ 作齐次投影。raw 的相应形式则包含缩放目标产生的附加驱动。


<a name="tar-03-proof-2"></a>

<details>
<summary>以原目标为参照的误差递推</summary>


设原目标有表示 $y_t=W_g\phi_t$。对 source，误差 $E_t=W_g-W_t$ 满足齐次投影递推 $E_t=E_{t-1}P_t$，这是预测预算的起点。对 raw，若仍以同一个 $W_g$ 为参照，则

$$
P_t=I-\frac{\phi_t\phi_t^*}{\kappa_t},
\qquad
E_t=E_{t-1}P_t
+\left(\frac1{\kappa_t}-1\right)y_t\phi_t^*.
$$

这项附加驱动记录了 raw 的缩放目标相对于 $W_g$ 的偏差。若缩放目标有共同表示 $W_h$，相对于 $W_h$ 便得到齐次投影式。能量分析因此以各自约束的共同表示为参照。


</details>


### 4.3 预测残差与约束残差差一个尺度

统一记

$$
\delta_t=h_t-W_{t-1}\phi_t.
$$

则

$$
\delta_t=\kappa_tc_tr_t.
$$

raw 中 $\delta_t=\kappa_tr_t$；source 中 $\delta_t=r_t$。后续周期闭式统一以原目标单位下的 $r_t$ 为预测残差；约束残差则记为 $\delta_t$。这两种单位决定平方误差、加权预算和下界中的尺度。

因果预测先用 $W_{t-1}$ 读出，再以 $y_t$ 评价残差。读取目标并完成更新后，恒等式 $W_t\phi_t=h_t$ 验证的是当前投影约束。两项检查分别对应预测质量和更新正确性。


<a name="tar-04"></a>

## 5. TAR-04｜source/row 四格与两组固定点

定义在行和为正的情形下

$$
S_t=\sum_{s\le t}K(p_t,p_s),
\qquad
\widetilde S_t=\sum_{s\le t}\frac{K(p_t,p_s)}{\kappa_s}.
$$

这两种行和给出四种权重。raw 的行归一化对角为 $\kappa_t/S_t$，source 的对应对角为 $1/\widetilde S_t$。

| 规则 | 因果权重 | 对角 | 有效目标 |
|---|---|---|---|
| raw | $H_{t,s}$ | $\kappa_t$ | $\kappa_ty_t$ |
| row(raw) | $H_{t,s}/S_t$ | $\kappa_t/S_t$ | $\kappa_ty_t$ |
| source | $L_{t,s}=H_{t,s}/\kappa_s$ | $1$ | $y_t$ |
| row(source) | $L_{t,s}/\widetilde S_t$ | $1/\widetilde S_t$ | $y_t$ |

当前结论是

$$
\operatorname{FP}(\mathrm{raw})
=\operatorname{FP}(\mathrm{row(raw)}),
\qquad
\operatorname{FP}(\mathrm{source})
=\operatorname{FP}(\mathrm{row(source)}),
$$

其中每组使用同一核、同一目标，行归一化有定义且属于正行缩放。不同组之间的固定点一般不同。


<a name="tar-04-proof-1"></a>

<details>
<summary>TAR-04 证明：两边同步行缩放保留因果方程</summary>


设 $R_d$ 为任意正对角矩阵。对新权重 $\widehat A=R_dA$，有

$$
D_{\widehat A}=R_dD_A,
\qquad
\widehat A-D_{\widehat A}=R_d(A-D_A).
$$

故新固定点方程为

$$
R_dAV=R_d(A-D_A)Y.
$$

左乘 $R_d^{-1}$ 后恰好回到原方程。因此正行缩放保持全部固定点；在当前可逆条件下就是保持同一个唯一固定点。raw 与 row(raw)、source 与 row(source) 分别属于这种关系。

这一等价要求方程两侧同步缩放。对于两个 softmax 头，它对应预测端与目标端使用匹配的行分母；不同分母会改变两侧的相对比例。

有限深度更新分别由 $I-\eta A$ 和 $I-\eta R_dA$ 控制，通常沿不同路径到达共同固定点。


</details>


### 5.1 两位置例子：同一固定点，两条有限层路径

取两个重复的单位自核特征、$y_1=1$，从零初始化并取 $\eta=1$ 时，source 第一步到达 $(0,1)$，row(source) 第一步到达 $(0,1/2)$；两者固定点都是 $(0,1)$。


<a name="tar-04-proof-2"></a>

<details>
<summary>TAR-04 计算：重复单位特征的两位置例子</summary>


取

$$
L=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
\overline L=\begin{pmatrix}1&0\\1/2&1/2\end{pmatrix},
\qquad y_1=1,\quad v^0=0,\quad\eta=1.
$$

source 的第一步为 $(v_1^1,v_2^1)=(0,1)$；row(source) 的第一步为 $(0,1/2)$。两者固定点都为 $(0,1)$，但到达方式不同。这个例子可以由重复的单位自核特征得到，是直接检查矩阵语义的最小算例。

两者对应的有限层预测、终止层数与数值稳定性，由各自的实际矩阵决定。


</details>


### 5.2 列校正为什么一般改变固定点

将 TAR-01 的闭式分别代入 raw 与 source，固定点之差就是自核矩阵与因果逆矩阵的交换子作用于目标。


<a name="tar-04-proof-3"></a>

<details>
<summary>TAR-04 计算：raw 与 source 的固定点之差</summary>


从 TAR-01 得

$$
V^{\mathrm{raw}}=Y-H^{-1}D_\kappa Y,
\qquad
V^{\mathrm{src}}=Y-D_\kappa H^{-1}Y.
$$

于是

$$
V^{\mathrm{src}}-V^{\mathrm{raw}}
=\bigl(H^{-1}D_\kappa-D_\kappa H^{-1}\bigr)Y.
$$


</details>


差别由这个交换子在 $Y$ 上的作用决定。自核恒定时，$D_\kappa$ 是标量倍单位阵，两者固定点相同；自核变化时，具体差值由核耦合与目标共同确定。

在两个位置时，这个关系尤其直观：

$$
v_2^{\mathrm{raw}}=\frac{K(p_2,p_1)}{\kappa_2}y_1,
\qquad
v_2^{\mathrm{src}}=\frac{K(p_2,p_1)}{\kappa_1}y_1.
$$

两个分母分别对应当前自核与源自核，直接显示列校正怎样改变预测。

### 5.3 行归一化的适用条件

TAR-04 要求行和为正。若还要保证归一化对角位于 $(0,1]$，则使用非负权重条件。指数核满足这两点；一般 PSD 核允许非对角值带符号。


<a name="tar-04-proof-4"></a>

<details>
<summary>TAR-04 计算：带符号核的正行和与零行和</summary>


PSD 核允许非对角核值为负。以线性特征 $p_1=(1,-1)$、$p_2=(-2,1)$ 为例，$\kappa_1=2,\kappa_2=5,K(p_2,p_1)=-3$；第二行 raw 行和为 $2$，虽然为正，但 row(raw) 的第二对角为 $5/2>1$。因此，对角位于 $(0,1]$ 的结论使用非负权重这一附加条件。

若改用 $p_2=(-1,1)$，第二行核和为零，行归一化没有定义。对指数核，因果块中的权重严格为正，行和为正且归一化对角不超过一，与原稿 softmax 的条件一致。


</details>


### 5.4 指数头中的两种归一化

“unnormalized”在原稿中有两个含义，分别对应列与行：$c_s=1$ 表示省去 source 校正，得到 raw 或 row(raw)；指数权重直接求和表示省去行分母，其分数仍可包含 $-\log\kappa_s$，得到 source-only。

原稿 Proposition 1 的无行分母指数头使用 $p_t^\top Gp_s-\log\kappa_s$，权重为 $K(p_t,p_s)/\kappa_s$，属于 source。Corollary 2 在 $\eta=1$ 下的 $T$ 层终止，也使用这个 source-only 矩阵。

row-softmax 实现 TAR-04 时，预测头与目标头需要匹配分母。source-corrected 自分数为零，移位目标头加入零分数、零值边界源后即可匹配。若两个分母不同，两侧受到不同的行缩放，就得到另一条固定点方程。具体构造见 [07｜Attention 实现与深度](07_realization.md)。raw 指数权重的匹配实现还可在允许查询依赖边界分数的设定下研究。


<a name="tar-05"></a>

## 6. TAR-05｜深度方向的 Richardson 迭代

固定前缀，记 $b=(A-D_A)Y$。深度更新是

$$
V^{\ell+1}=V^\ell-\eta(AV^\ell-b).
$$

它是对线性系统 $AV=b$ 的 Richardson 迭代。若 $V^*$ 为解，误差满足

$$
V^{\ell+1}-V^*=(I-\eta A)(V^\ell-V^*).
$$

在每个输出坐标上，向量场 $g(v)=Av-b$ 是某个欧氏标量势函数的梯度，当且仅当 $A$ 对称。因果 $A$ 通常含有非零严格下三角项，因此其深度更新一般属于 Richardson 求解。这里的对象是位置向量 $v$；TAR-03 的正交投影作用于时间方向的算子 $W_t$。

对 source-only 的单位对角下三角矩阵 $L$，当 $L\ne I$ 时，$g(v)=Lv-b$ 在任何固定正定内积下都不是标量势函数的梯度。


<a name="tar-05-proof-1"></a>

<details>
<summary>TAR-05 证明：欧氏梯度判据与固定内积的准确限定</summary>


若存在标量势 $\Psi$ 使 $\nabla\Psi(v)=Av-b$，右端是光滑仿射函数，故 $\Psi$ 有常数 Hessian $A$。Hessian 必须对称，所以 $A=A^\top$。反过来，若 $A=A^\top$，取

$$
\Psi(v)=\frac12v^\top Av-b^\top v
$$

即有 $\nabla\Psi(v)=Av-b$。这证明欧氏判据。

若改用固定正定内积 $\langle u,v\rangle_M=u^\top Mv$，$M\succ0$，则 $g$ 是某个 $M$-梯度的条件是 $MA$ 对称。若存在这样的 $M$，矩阵 $M^{1/2}AM^{-1/2}$ 对称，因此 $A$ 可在实数域对角化。反过来，若 $A=S\Lambda S^{-1}$，$\Lambda$ 为实对角阵，取 $M=S^{-\top}S^{-1}\succ0$，则 $MA=S^{-\top}\Lambda S^{-1}$ 对称。

对 source-only 的 $A=L$，所有特征值均为 $1$。如果它可对角化，便必有 $L=SIS^{-1}=I$。所以当 $L\ne I$ 时，不存在任何固定正定内积使这一个位置空间向量场成为梯度。这个结论的范围是非平凡的单位对角 $L$ 和固定正定内积。随状态改变的度量与更一般的变分表示属于另一个问题。


</details>


### 一个瞬态例子：误差先放大，再精确归零

非正规误差矩阵可以先放大欧氏误差，再在有限步归零。下面的两位置例子依次得到范数 $1,2,0$。


<a name="tar-05-proof-2"></a>

<details>
<summary>TAR-05 计算：两步终止前的误差放大</summary>


取

$$
A=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad\eta=1,
\qquad e^0=\begin{pmatrix}1\\0\end{pmatrix}.
$$

则 $e^1=(0,-2)^\top$，$e^2=0$。误差先从范数 $1$ 放大到 $2$，随后精确归零。原因是误差矩阵可以非正规；谱半径控制渐近行为，不要求每一步在欧氏范数下都是压缩。


</details>


原稿 Proposition 3 的固定前缀收敛判据与 $T$ 层终止见 [07｜Attention 实现与深度](07_realization.md)。深度 Richardson 控制位置空间中的求解误差；隐式时间 Kaczmarz 则以算子空间的投影分析预测。


<a name="tar-06"></a>

## 7. TAR-06｜固定点是强凸可行性损失的唯一最小点

### 当前陈述

对任意可逆 $A$ 和任意 $b$，令

$$
\Phi(V)=\frac12\lVert AV-b\rVert_F^2.
$$

则 $\Phi$ 是强凸函数，其唯一全局最小点是 $V^*=A^{-1}b$，最小值为零。证明来自 $A^\top A$ 的严格正定性。这个刻画给出了固定点的标量目标；实际深度更新方向仍由 TAR-05 的 Richardson 公式给出。


<a name="tar-06-proof-1"></a>

<details>
<summary>TAR-06 完整证明：强凸性、唯一最小点与更新方向</summary>


按每个输出列求导，得到

$$
\nabla\Phi(V)=A^\top(AV-b).
$$

其 Hessian 在每个输出列上都是 $A^\top A$。因为 $A$ 可逆，

$$
u^\top A^\top Au=\lVert Au\rVert^2
\ge\sigma_{\min}(A)^2\lVert u\rVert^2>0
$$

对任何非零 $u$ 成立。因此 $\Phi$ 强凸，有唯一最小点。$V=A^{-1}b$ 使残差为零，所以正是该最小点。

原 CKD 使用 $AV-b$ 作为更新方向，这个损失的梯度下降使用 $A^\top(AV-b)$。两种方向通常不同，其步长和收敛条件应按各自迭代矩阵计算。

更一般地，对任意固定正定 $P$，

$$
\Phi_P(V)=\frac12\operatorname{tr}\bigl((AV-b)^\top P(AV-b)\bigr)
$$

具有同一个唯一最小点，因为 $\Phi_P\ge0$ 且等号当且仅当 $AV=b$。这一整族损失都刻画同一个固定点；算法的更新方向则由所采用的迭代规则决定。


</details>


### 两种损失各自评价什么

$\Phi(V^*)=0$ 表示因果线性方程已经精确满足。预测损失还需要独立评价；下式一般不成立：

$$
\sum_{t=1}^T\lVert y_t-v_t^*\rVert^2=0.
$$

原稿 $9/7$ 例中，每个有限前缀的唯一固定点都使系统可行性损失为零，原目标预测残差却趋于非零常数。可行性损失评价因果方程，预测损失评价固定点输出与未来目标之间的差。

[04｜预测误差预算](04_prediction.md) 的 source 预算 $\sum_t\lVert r_t\rVert^2/\kappa_t$ 累计沿时间出现的预测残差，它连接的是原目标可实现性与长期预测质量。

## 8. 从固定点解到预测结论

有限前缀的因果方程求解的是位置矩阵 $V^*\in\mathbb R^{T\times d}$，正对角下三角结构保证解唯一。共同目标表示求解的是单个算子 $W:\mathcal H\to\mathbb R^d$，要求全部约束 $W\phi_t=h_t$ 同时成立。Lemma 1 用随时间变化的 $W_t$ 将两者连接起来：每一步满足当前约束，更新前读出给出预测。

这也说明两种时间记号的作用。$\ell$ 表示在同一个上下文前缀上增加计算深度；$t$ 表示固定点预测和隐式参数沿数据轨迹前进。每个前缀的深度固定点确定以后，$W_t$ 仍然随新位置更新；周期轨迹上的 $W_t$ 可以收敛到一个按相位变化的周期。

下一步由 [03｜可实现性与周期失配](03_compatibility.md) 判断缩放目标的共同可实现性。在原目标精确可实现时，常自核使 raw 的缩放目标也可实现；变动自核则需要结合特征关系和目标方向计算。无限非周期轨迹的长期控制还涉及统一表示范数和访问结构。

实验可以按这些对象定位差异：正行缩放保留固定点；列校正改变有效目标；换核改变特征和自核；目标索引决定因果信息；双头分母决定方程两侧的相对比例。source 的理论更新与 attention 分数应同时使用相应读出和因果目标索引。实验安排见 [08｜实验与后续研究](../experiments/README.md)。


<a name="page-detail-12"></a>

<details>
<summary>版本、原稿映射与来源</summary>


### 原稿映射

- **TAR-01**：原 Eq. (7)、Framework 与 R02 A4，包含因果矩阵化、唯一解和残差闭式。
- **TAR-02**：原 Lemma 1（lem:target），给出有效目标和在线递推。
- **TAR-03**：Lemma 1、R04 T3 §6 及独立纠错，给出 raw/source 的正交投影性质。
- **TAR-04**：原稿行缩放说明与 R01 A，整理四种权重、行缩放不变性和列校正差异。
- **TAR-05**：Proposition 3 接口与 R02 A1-P3/P4，区分 Richardson、欧氏梯度和固定内积梯度。
- **TAR-06**：R02 A1-P2，以强凸可行性损失刻画唯一固定点。

当前证明、人工审阅与相对先行工作的增量统一记录于 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。Kaczmarz 与线性代数本身是现有理论；这些编号用于定位它们在 CKD 中承担的作用。

### 历史公式与本次统一

原 Eq. (7) 保留正确的目标对角排除。早期矩阵化写成 $V^{\ell+1}=V^\ell-L(V^\ell-Y)$，得到 $LV=LY$，在 $L$ 可逆时会令 $V=Y$，从而引入当前待预测目标。现统一使用 $AV-(A-D_A)Y$，原错误矩阵式记为 $A(V-Y)$；source 的目标项为 $(L-I)Y$。这项修正保留误差迭代矩阵，却改变固定点，见 [R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)。

raw 的约束是 $W\phi_t=\kappa_ty_t$，source 的约束是 $W\phi_t=y_t$；两者都是正交 Kaczmarz。R04 先行工作材料中关于 raw“非正交”的说法由 TAR-03 覆盖。固定点的强凸最小化刻画由 TAR-06 给出，替换 R01 中“不能最小化任何标量目标”及“只有对称才有凸目标”的过强表述；实际梯度方向仍按 TAR-05 判定。

本页以 $H$ 专指施加因果掩码后的下三角矩阵，完整 Gram 矩阵仍对称半正定。row(raw) 对角统一为 $\kappa_t/S_t$，修正旧表漏掉分子的形式。自核变化对固定点差异和长期残差的影响分别由交换子公式与相容性判据确定。

噪声、近似 token 和有限精度下的鲁棒性，需要指定扰动模型与误差项；本页呈现精确设定中的恒等式。[R01 A｜目标与归一化](../provenance/modules/normalization-r01.md)、[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)、[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) 保留原交付历史，统一来源索引为 [12｜材料与完整来源](../provenance/README.md)。

### 来源

1. [原稿 Framework：Eq. (7)、source 权重与 attention 实现](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex)。
2. [原稿 Main Results：Lemma 1、Theorem 2、Proposition 3](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
3. [原稿 Appendix A.1：匹配的两头构造](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
4. [全量理论与完整证明材料包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)：本页使用“01_按新增定理分组_陈述与完整证明/A1_目标失配与归一化_R01”及“A2_固定点优化表述勘误_R02”的陈述、证明和勘误，按上节纠错读取。
5. [R04 原始结果包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)：`results/T3/statement.md` §6、`proof.md`，以及该包关于 raw Kaczmarz 定位的修正材料。

统一来源索引 [12｜材料与完整来源](../provenance/README.md)；原稿 [10｜原论文与新增成果](../reference/original-paper.md)；原件档案 [R01 A｜目标与归一化](../provenance/modules/normalization-r01.md)、[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)、[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md)。


</details>

---

← [01｜动力学与状态表示](01_representation.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [03｜可实现性与周期失配](03_compatibility.md) →
