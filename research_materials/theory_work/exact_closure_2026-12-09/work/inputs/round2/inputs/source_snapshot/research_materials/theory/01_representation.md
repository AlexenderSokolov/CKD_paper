# 01｜动力学与状态表示

← [CKD 研究总纲](../README.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [02｜目标与归一化](02_targets.md) →

二阶递推可以通过状态拼接写成一阶系统。CKD 的研究从这里继续：**给定同一条拼接轨迹，核、归一化和因果更新怎样决定预测结果？**

本页先说明拼接表示，再定义可用的历史信息与 CKD 更新。核心结论是：同一标量权重下，direct 预测与 lifted 预测的第一块在每一层完全相同；正对角的因果系统则给出唯一、前缀一致的固定点。这两个接口把后续的目标分析和预测理论接到同一套算法上。

返回 [CKD 研究总纲](../README.md)。


## 1. 研究对象：时间阶数、状态与核特征

### 1.1 时间阶数、状态维数和特征维数

统一令 $x_t\in\mathbb R^d$。二阶线性递推是

$$
x_{t+1}=A_1x_t+A_2x_{t-1},
\qquad A_1,A_2\in\mathbb R^{d\times d}.
$$

“阶数为二”描述右端使用了 $t$ 和 $t-1$ 两个时刻；“状态维数为 $d$”描述同一时刻有多少个坐标。拼接后

$$
p_t=\begin{pmatrix}x_t\\x_{t-1}\end{pmatrix}\in\mathbb R^{2d}.
$$

当 $d=1$ 时，拼接状态是二维；当每一步有 $d$ 个坐标时，拼接状态有 $2d$ 个坐标。核随后把这个状态映到特征空间，例如仿射特征 $(1,p_t)$ 或指数核的无限维特征。时间阶数、拼接维数和特征维数分别描述这三个环节。


<a name="page-detail-01"></a>

<details>
<summary>维数示例：标量、向量与有限阶递推</summary>


| 例子 | 时间阶数 | 每步状态维数 | 拼接或自然状态维数 |
|---|---|---|---|
| 标量 $x_{t+1}=-x_t-x_{t-1}$ | 二阶 | $d=1$ | $p_t\in\mathbb R^2$ |
| 向量 $x_{t+1}=A_1x_t+A_2x_{t-1}$，$d=4$ | 二阶 | $d=4$ | $p_t\in\mathbb R^8$ |
| 向量 $x_{t+1}=Mx_t$，$x_t\in\mathbb R^2$ | 一阶 | $d=2$ | 自然状态已在 $\mathbb R^2$ |
| 标量 AR($p$) | $p$ 阶 | $d=1$ | 拼接状态在 $\mathbb R^p$ |
| 二阶标量配仿射核 | 二阶 | $d=1$ | 状态二维，特征三维 |


</details>


本文以给定递推及其拼接表示为对象。特定初值可能让轨迹落在更小的不变子空间，退化系数也可能降低最小实现阶数。若要进一步确定最小阶数，就需要结合系数、定义域和允许的初始历史，检查两个滞后是否都发挥作用。

### 1.2 同一个线性目标可以使用不同核特征

数据可以来自线性递推，但算法使用非线性特征。设

$$
B=[\,A_1\ \ A_2\,]\in\mathbb R^{d\times2d},
\qquad y_t=x_{t+1}=Bp_t.
$$

使用线性核时，$\phi(p)=p$，目标表示矩阵就是 $B$。使用仿射核时，$\phi(p)=(1,p)$，目标表示为 $(0,B)$。使用度量指数核时，目标可以只作用在指数特征的 degree-one 分量，其余分量的系数取零。三种选择都可能表示同一个线性目标，但它们的自核 $\kappa_t=\lVert\phi_t\rVert^2$、周期评价矩阵的秩和 CKD 权重不同。

状态拼接提供递推所需的历史，核特征决定哪些目标能由一个线性算子表示。对 raw CKD，这项检查落在实际约束 $\kappa_ty_t$ 上：原目标 $y_t$ 与缩放目标的可实现性都影响预测分析。[02｜目标与归一化](02_targets.md) 的 TAR-02 将给出这个有效目标，[03｜可实现性与周期失配](03_compatibility.md) 再用特征关系判断其相容性。


<a name="rep-01"></a>

## 2. REP-01｜状态拼接精确重写动力学

### 结论

给定确定性的二阶递推

$$
x_{t+1}=g(x_t,x_{t-1}),\qquad x_0,x_1\in\mathbb R^d,
$$

定义 $z_t=(x_t,x_{t-1})$，则

$$
z_{t+1}=F(z_t),
\qquad
F(a,b)=(g(a,b),a).
$$

原序列与从 $z_1=(x_1,x_0)$ 出发的拼接序列一一对应。在线性情形，

$$
z_{t+1}=Cz_t,\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
$$

这个等价只依赖递推定义与初始历史。证明的思路是逐块检查：第一块执行原更新，第二块保存上一时刻的状态。


<a name="rep-01-proof-1"></a>

<details>
<summary>REP-01 证明：正向构造、反向恢复与有限阶推广</summary>


从满足原递推的序列出发，直接计算

$$
z_{t+1}=(x_{t+1},x_t)
=(g(x_t,x_{t-1}),x_t)
=F(z_t).
$$

反过来，从初值 $z_1=(x_1,x_0)$ 迭代 $F$。写 $z_t=(a_t,b_t)$，则更新的第二块满足 $b_{t+1}=a_t$。由初值和归纳，$a_t=x_t$、$b_t=x_{t-1}$；第一块满足 $a_{t+1}=g(a_t,b_t)$，正好恢复原递推。拼接状态恰好保留原递推所需的历史，全部坐标都由同一条观测序列确定。

在线性情形，把两个块写成矩阵乘法便得到 companion 矩阵 $C$。其第一块输出是 $Bz_t$，第二块只是把当前状态移到历史槽中。

对于有限阶

$$
x_{t+1}=\sum_{j=1}^pA_jx_{t-j+1},
\qquad
\zeta_t=(x_t,x_{t-1},\ldots,x_{t-p+1}),
$$

拼接空间为 $\mathbb R^{pd}$；第一块行是 $[A_1\ \cdots\ A_p]$，其余块行在次对角位置放置 $I_d$，把历史逐格后移。相同归纳证明给出一阶表示。这就给出了有限阶递推的一阶表示。采用某个核分析学习时，接下来应在这个拼接空间中核验该核及其收敛条件。


</details>


### 从表示进入学习问题

在拼接空间应用 CKD 保证，需要进一步给定核表示、表示范数、几何结构，以及深度与上下文的关系。原稿追踪的是其中一个具体机制：自核沿轨迹变化时，raw CKD 的有效目标随位置缩放，缩放后的目标可能失去线性可实现性。

例如，$x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$ 的三周期轨迹，在齐次线性核下具有唯一的深度固定点，而该固定点的预测残差趋于 $9/7$。它把表示、求解和预测三个问题放在同一个可手算实例中，完整证明见 [03｜可实现性与周期失配](03_compatibility.md)。

同一三周期改用仿射核后，常数特征使三个周期点的评价矩阵满秩，raw 的周期稳态预测残差为零。这个对照紧接 $9/7$ 例说明：核决定有效目标的评价空间。结论的范围是该有限周期上的约束。

## 3. 因果更新：用已经观察到的目标预测下一步

原稿从 $t=1$ 开始预测。初始观测为 $x_0,x_1$；位置 $t$ 的输入是 $p_t=(x_t,x_{t-1})$，待预测目标是 $y_t=x_{t+1}$。对任意 $s<t$，$y_s=x_{s+1}$ 已经出现在当前上下文中；而 $y_t$ 尚未观察到。

因此 direct CKD 写成

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}A_{t,s}
\bigl(v_s^\ell-\mathbf1_{s<t}y_s\bigr),
\qquad v_t^\ell\in\mathbb R^d.
$$

两个索引条件对应信息流的两个部分：$s\le t$ 保留自位置预测值 $A_{t,t}v_t^\ell$；$s<t$ 只读取已经观察到的历史目标。若目标和也包含对角项 $A_{t,t}y_t$，当前位置便会提前读到待预测的答案。

对于长度为 $T$ 的前缀，令 $V^\ell$ 的第 $t$ 行为 $(v_t^\ell)^\top$，$Y$ 的第 $t$ 行为 $y_t^\top$，并令 $D_A=\operatorname{diag}(A_{11},\ldots,A_{TT})$。正确矩阵式是

$$
V^{\ell+1}=V^\ell-\eta\bigl(AV^\ell-(A-D_A)Y\bigr).
$$

矩阵 $A-D_A$ 严格下三角：第 $t$ 行只读取 $s<t$ 的目标，$Y$ 的最后一行也随之被排除。这个矩阵形式统一表达了每个位置可见的历史。prepared-token 的移位目标头按同一信息结构构造，详见 [07｜Attention 实现与深度](07_realization.md)。

lifted CKD 使用整块目标 $z_{s+1}=(x_{s+1},x_s)$，同样限于 $s<t$。在当前位置，第二块已经可见，第一块仍是待预测值；逐项检查这两个块的数据索引，就能核验实现的因果性。


<a name="rep-02"></a>

## 4. REP-02｜原稿 Theorem 1：direct 与 lifted 逐层等价

### 完整陈述

固定同一条数据序列、同一个因果标量矩阵 $A$、同一步长 $\eta$ 和相同深度。direct 迭代使用上节公式；lifted 迭代使用

$$
u_t^{\ell+1}
=u_t^\ell-\eta\sum_{s\le t}A_{t,s}
\bigl(u_s^\ell-\mathbf1_{s<t}z_{s+1}\bigr),
\qquad u_t^\ell\in\mathbb R^{2d}.
$$

令 $\Pi_x:\mathbb R^{2d}\to\mathbb R^d$ 取第一块。如果每个位置的初始化满足

$$
v_t^0=\Pi_xu_t^0,
$$

则对每个 $t$、每个 $\ell\ge0$，

$$
v_t^\ell=\Pi_xu_t^\ell.
$$

这就是原稿 **Theorem 1, Exact direct–lifted equivalence**（thm:equivalence）。共同的标量权重是关键条件：线性投影能与每项加权更新交换，再由初始化开始逐层归纳。


<a name="rep-02-proof-1"></a>

<details>
<summary>REP-02 完整证明：投影与标量加权更新交换</summary>


由于 $\Pi_x$ 为线性映射，而每个 $A_{t,s}$ 和 $\eta$ 都是标量，将 $\Pi_x$ 作用于 lifted 更新得到

$$
\begin{aligned}
\Pi_xu_t^{\ell+1}
&=\Pi_xu_t^\ell
-\eta\sum_{s\le t}A_{t,s}
\bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}\Pi_xz_{s+1}\bigr)\\
&=\Pi_xu_t^\ell
-\eta\sum_{s\le t}A_{t,s}
\bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}y_s\bigr).
\end{aligned}
$$

第二个等号使用了 $\Pi_xz_{s+1}=x_{s+1}=y_s$。因此 $\Pi_xu^\ell$ 遵循与 direct 输出 $v^\ell$ 完全相同的递推。

在 $\ell=0$ 时，假设保证二者一致。若某一层对所有位置都有 $\Pi_xu_s^\ell=v_s^\ell$，则把它代入上式，右侧逐项等于 direct 的更新，故 $\Pi_xu_t^{\ell+1}=v_t^{\ell+1}$。由深度归纳，结论对所有层成立。

上述证明使用线性投影、共同标量权重和初始化匹配。它适用于任意对角值；正对角将在固定点唯一性中使用。若同一有限前缀上的两套迭代都收敛，对逐层等式取极限，还得到固定点第一块相同。


</details>


### 在同一计算上比较两种表示

给定共同权重，直接预测第一块与先预测整块再投影，具有完全相同的输出。这让 direct pair-kernel 和 lifted predictor 可以共用后续的固定点分析。lifted 第二块的性质则由它自己的读出对象决定。

实现这条等式时，要同时匹配输入 $p_t$、特征 $\phi_t$、列校正、步长和初始化投影。标准 softmax 的权重实现与 prepared tokens 见 [07｜Attention 实现与深度](07_realization.md)；目标在特征中的可实现性进入下一页的目标分析。


<a name="rep-03"></a>

## 5. REP-03｜固定点唯一与前缀一致

### 当前陈述

固定前缀长度 $T$，设 $A$ 下三角且 $A_{t,t}>0$，深度步长 $\eta\ne0$。CKD 固定点是

$$
AV^*=(A-D_A)Y
$$

的唯一解。若不同长度前缀上的 $A_{t,s}$ 在共同位置保持相同，则两个前缀的固定点在共同位置也相同。

前缀一致性要求共同位置使用相同权重。原稿的核公式 $A_{t,s}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s$ 在标度由该行可见信息确定时满足这一条件。若标度依赖最终截断长度，应先核验共同位置的权重。


<a name="rep-03-proof-1"></a>

<details>
<summary>REP-03 证明：逐行回代只读取过去</summary>


因为 $A$ 下三角且对角非零，它可逆；固定点唯一。逐行看，第 $t$ 行可改写为

$$
A_{t,t}v_t^*
=\sum_{s<t}A_{t,s}(y_s-v_s^*).
$$

第一行右侧为空和，所以 $v_1^*=0$。已知前 $t-1$ 行的值后，上式唯一确定 $v_t^*$。这给出无需调用一般逆矩阵公式的递归构造。

现取长度 $T'<T$ 的前缀。第一行相同；假设共同前 $t-1$ 行相同，由权重在共同位置相同、历史目标相同，第 $t$ 行回代式也相同，因而固定点相同。对 $t\le T'$ 归纳即可。

逐行回代也给出了固定点的因果构造：第 $t$ 个预测只依赖 $p_1,\ldots,p_t$ 确定的权重与 $y_1,\ldots,y_{t-1}$。得到预测后，再以 $y_t-v_t^*$ 评价误差。


</details>


因此，同一条无限轨迹上各个有限前缀的固定点能够拼成定义一致的预测序列。随后可以分别研究：步长 $\eta$ 使深度迭代怎样到达该解，以及有效目标使这一序列具有怎样的预测误差。

## 6. 从计算等价走向预测与恢复

后续理论依次控制四类对象。

- **表示与精确实现**比较状态表示、direct/lifted 输出和 prepared attention 更新。REP-02 的等式是 $v_t^\ell=\Pi_xu_t^\ell$，条件是共同标量权重与初始化投影；具体两头实现还使用精确特征。
- **固定前缀的深度求解**控制 $v_t^\ell-v_t^*$。它固定 $T$ 后令 $\ell\to\infty$，使用三角结构、对角与步长；特定 source 条件下还可在 $T$ 层精确终止。
- **沿轨道预测一致性**控制 $r_t=y_t-v_t^*$，目标是随 $t\to\infty$ 有 $\lVert r_t\rVert\to0$。所用条件包括目标可实现、自核有界和指定归一化。
- **算子恢复**控制 $E_t=W_g-W_t$，目标是 $\lVert E_t\rVert\to0$，或在指定子空间恢复。恢复范围由激励、投影积和可辨识条件决定。

对于 source-normalized CKD，$r_t=E_{t-1}\phi_t$：预测误差读取算子误差在当前特征方向上的作用。若未来特征集中到越来越窄的方向，历史曾经满秩也可能留下其它方向上的误差。原稿 Theorem 2 给出平方残差预算，[06｜预测与算子恢复](06_recovery.md) 则进一步分析整个算子的恢复。

在有界特征轨迹上，算子范数收敛可以控制预测误差。使用一般核时，这里的有界性应落实到 $\lVert\phi_t\rVert$，并同时说明所用范数与恢复子空间。

### 6.1 深度与上下文沿什么路径增长

固定 $T$ 后增加深度 $\ell$，对应同一个有限维下三角系统的求解；增加 $T$，则同时增加历史和系统维数。研究一个随上下文增长的网络族，需要明确给出深度路径 $\ell(T)$。

原稿 Corollary 2 使用一条明确的对角路径：对长度为 $T$ 的上下文使用 $T$ 层，先由 source-only、$\eta=1$ 的幂零性得到 $v_T^{(T)}=v_T^*$，再调用预测残差收敛得到

$$
\lVert v_T^{(T)}-y_T\rVert
=\lVert v_T^*-y_T\rVert\longrightarrow0.
$$

这一推论选择 $\ell(T)=T$。若固定深度并增加上下文，则需要直接控制该路径上的求解误差；固定深度是否预测一致也由总误差决定。相关深度结果见 [07｜Attention 实现与深度](07_realization.md)。

### 6.2 将总误差拆成求解误差与预测误差

对任意有限深度，三角不等式给出

$$
\lVert v_T^\ell-y_T\rVert
\le
\lVert v_T^\ell-v_T^*\rVert
+\lVert v_T^*-y_T\rVert.
$$

第一项衡量计算距离固定点还有多远，第二项衡量固定点本身的预测质量。原稿 $9/7$ 例在第一项趋零后仍保留第二项的非零极限。实验分别记录两项，就能定位误差平台来自层数还是有效目标；研究算子恢复时，再加入对应的算子指标。


<a name="page-detail-05"></a>

<details>
<summary>对象字典：维度、作用空间与表示范数</summary>


| 符号 | 所在空间或维度 | 含义 |
|---|---|---|
| $A_1,A_2$ | $d\times d$ | 真实动力学的两个滞后系数 |
| $B$ | $d\times2d$ | 从拼接状态读出下一状态的第一块行 |
| $C$ | $2d\times2d$ | 真实 companion 动力学 |
| $A$ | $T\times T$ | 沿上下文位置作用的因果 CKD 权重 |
| $K(p,q)$ | 标量 | 核函数；完整 Gram 矩阵对称半正定 |
| $\phi_t,\kappa_t$ | $\mathcal H$、正实数 | 特征和其平方范数 |
| $W_g$ | $\mathcal H\to\mathbb R^d$ | 真目标在所选特征空间中的表示 |
| $W_t$ | $\mathcal H\to\mathbb R^d$ | 固定点分析导出的在线隐式参数 |
| $E_t$ | $\mathcal H\to\mathbb R^d$ | 指定目标表示与在线参数之差 |
| $P_t$ | $\mathcal H\to\mathcal H$ | 正交于当前单位特征的投影 |
| $G_\tau$ | $2d\times2d$ | 共享几何中的状态度量 |
| $Q$ | $d\times d$ | 共享几何族内的正交参数 |

这些对象沿不同空间作用：动力学矩阵 $C$ 作用于状态，CKD 矩阵 $A$ 作用于位置。完整 Gram 矩阵对称半正定；施加因果掩码后的下三角权重通常不对称，其梯度判据见 TAR-05。$W_t$ 是时间方向的隐式参数；在原稿的精确构造中，Transformer 权重可以固定，由输入上下文决定有效在线计算。

本项目输出为有限维 $\mathbb R^d$，因此有界表示算子自动具有有限 Hilbert–Schmidt 范数。有限周期的插值涉及有限张成，整条无限轨迹的预算则要求由同一算子实现全部目标，并统一控制其表示范数。


</details>


## 7. 用例与实验怎样接入这条主线

算子恢复使用另一条轨迹：$x_{t+1}=\frac65x_t-\frac15x_{t-1}$、$(x_0,x_1)=(\frac3{10},1)$。它展示 source 预测正确而算子仍有误差的情形，完整论证见 [06｜预测与算子恢复](06_recovery.md)。比较 raw 与 source 的算子系数时，还要统一目标和读出：source 的 $W_g$ 表示原目标，raw 的参数可能表示缩放目标。

表示等价的数值实验用于核验实现。比较 direct 与 lifted 第一块时，应匹配 prepared tokens、权重、步长和初始化投影；发现差异后，可沿索引、边界 token、核与归一化逐项定位。

深度实验给出 $T$、$\ell$ 和三角系统固定点基准。预测实验给出递推、核、自核、可实现条件及归一化。算子实验说明比较的是状态空间中的 $B$，还是特征空间中的 $W_g$，并说明表示非唯一时的比较方式。案例参数统一见 [09｜实例与反例](../experiments/cases.md)，证据安排见 [08｜实验与后续研究](../experiments/README.md)。

后续阅读从 [02｜目标与归一化](02_targets.md) 的有效目标 $h_t=\kappa_tc_ty_t$ 开始，经 [03｜可实现性与周期失配](03_compatibility.md) 的相容性进入 [04｜预测误差预算](04_prediction.md) 的预测预算。[05｜二阶共享几何](05_geometry.md) 通过 $C^\top G_\tau C=G_\tau$ 给出共享几何，[07｜Attention 实现与深度](07_realization.md) 把几何、表示范数、attention 实现和深度终止接起来。原稿的对应链条是 Theorem 1 → Lemma 1 → Theorem 2 → Corollary 1 → Theorem 3 → Corollary 2；Proposition 2 提供其中的精确失败实例。


<a name="page-detail-06"></a>

<details>
<summary>版本、原稿映射与来源</summary>


### 原稿映射与版本记录

- **REP-01** 对应 Introduction 的 eq:lift，是标准状态拼接；本页展开正反向构造和有限阶推广。
- **REP-02** 对应 Theorem 1（thm:equivalence），保留共同标量权重、步长与初始化投影条件。
- **REP-03** 对应 Framework 的固定点说明，以稳定编号记录正对角三角系统的唯一性和前缀一致性。

稳定 ID 用于跨页引用，原稿编号用于定位来源。证明、人工审阅与新颖性记录集中在 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。原稿、R01–R04 原件保留历史版本；本页作为统一阅读稿。

本次整理明确区分时间阶数、状态维数与核特征维数，统一保留目标端的严格因果条件 $s<t$，并分别使用“深度求解”“预测一致性”和“算子恢复”描述结论。旧材料中遗漏目标对角排除的矩阵式由 TAR-01 的公式覆盖；误写的 $\sum_{s\le t}A_{t,s}(v_s^\ell-y_s)$ 在 $s=t$ 处读入了未来目标。

原稿 Table 1 的 direct/lifted 与两头误差用于实现核验，Fig. 1 的 raw/source/metric 对照用于分析固定点预测机制。参数训练、噪声、有限精度、近似 token、近似位置识别、模型容量最优性与固定深度的一般预测能力，属于后续需要单独建立对象和证据的研究方向。

### 来源

1. [原稿 Framework：Theorem 1、direct/lifted 与固定点定义](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex)。
2. [原稿 Introduction：有限阶递推与状态拼接](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/01_introduction.tex)。
3. [原稿 Main Results：预测预算、深度、共享几何及其推论](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
4. [全量理论与完整证明材料包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)：原论文源码位于“07_原论文源码_完整”；R02 对固定点和矩阵化的修正在“01_按新增定理分组_陈述与完整证明/A2_固定点优化表述勘误_R02”。
5. [R04 原始结果包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)：有限周期与恢复边界按后续主题页引用，不在本页重做新研究。

原稿入口 [10｜原论文与新增成果](../reference/original-paper.md)；统一来源索引 [12｜材料与完整来源](../provenance/README.md)；相关原件 [R01 A｜目标与归一化](../provenance/modules/normalization-r01.md)、[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md)。


</details>

---

← [CKD 研究总纲](../README.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [02｜目标与归一化](02_targets.md) →
