# 03｜可实现性与周期失配

← [02｜目标与归一化](02_targets.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [04｜预测误差预算](04_prediction.md) →

raw CKD 在有限周期上的长期预测，由一个相容性问题决定：**缩放目标 $h_i=\kappa_i y_i$ 是否保留了周期特征之间的全部线性关系？** 保留这些关系时，稳态预测残差为零；破坏其中任意关系时，残差收敛到一个非零周期。

本页从原稿的三周期 $9/7$ 例进入这一问题，随后给出评价空间判据、周期残差的精确公式和实例级上下界。仿射核上的两个例子展示同一判据的不同结果：三周期残差为零，六周期残差交替为 $\pm4/5$。

研究对象固定为给定核、给定目标与给定访问顺序的有限周期。后半部分再用精确反例说明普适正下界与非周期推广的范围。返回 [CKD 研究总纲](../README.md)。


## 1. 研究对象：raw 预测残差与周期稳态

由 [02｜目标与归一化](02_targets.md) 的原 Lemma 1，raw CKD 的深度固定点等价于以下隐式时间递推：

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_t},
\qquad
r_t=y_t-\frac{W_{t-1}\phi_t}{\kappa_t},
\qquad
W_t=W_{t-1}+r_t\phi_t^*,
\qquad W_0=0.
$$

定义缩放约束目标 $h_t=\kappa_ty_t$，以及约束残差

$$
\delta_t=h_t-W_{t-1}\phi_t=\kappa_tr_t.
$$

**$9/7$、$\pm4/5$ 和本页稳态公式均以 $r_t$ 为预测残差，单位与原目标相同。** 约束残差由 $r_t$ 乘对应相位的 $\kappa_t$ 得到，即 $\delta_t=\kappa_tr_t$；平方和、加权均值和下界常数随之换算。

周期为 $P$ 时，长期行为按相位描述：

$$
r_{kP+i}\longrightarrow r_i^\infty,
\qquad i=1,\ldots,P.
$$

“周期稳态残差为零”指每个 $r_i^\infty=0$。零初始化仍可能带来瞬态：固定点首位置的预测是零，非零首目标就会产生初始残差。

分析先在每个有限前缀上求解 CKD 固定点，再利用前缀一致性把对应的隐式 $W_t$ 沿时间接起来。周期重复来自数据轨迹；周期稳态描述这些固定点预测在反复访问各相位时的长期行为。


<a name="cmp-01"></a>

## 2. CMP-01｜原稿 $9/7$ 反例的完整结构

### 2.1 数据、核与算法

取标量二阶递推

$$
x_0=1,\qquad x_1=2,\qquad x_{t+1}=-x_t-x_{t-1}.
$$

轨迹按 $1,2,-3$ 重复，自核为 $\kappa_t=\lVert p_t\rVert^2$。一个周期的 pair、目标与自核为

| 相位 | pair $p_t$ | $(y_t,\kappa_t,h_t)$ |
|---|---|---|
| 1 | $a=(2,1)$ | $(-3,5,-15)$ |
| 2 | $b=(-3,2)$ | $(1,13,13)$ |
| 3 | $c=(1,-3)$ | $(2,10,20)$ |

使用 $K(p,q)=p^\top q$ 和 raw CKD。原目标由行向量 $B=(-1,-1)$ 精确表示。三个特征满足 $a+b+c=0$，但三个缩放目标相加为 $18$，所以不存在单个线性泛函同时满足 $wa=-15,wb=13,wc=20$。

这条特征关系给出了缩放目标失配的直接见证。要计算残差幅度，接下来证明周期映射收敛，再将稳态净更新为零代入逐周期恒等式。

### 2.2 结论

原稿 **Proposition 2, A bounded AR(2) counterexample** 断言：

1. 对每个固定前缀，选择深度步长 $\eta=1/13$，raw 深度迭代收敛到唯一固定点。
2. 其固定点预测残差满足

$$
4r_{3m+2}+10r_{3m+3}=18,\qquad m\ge0.
$$

3. 沿时间的残差具有精确极限

$$
\lim_{t\to\infty}r_t=\frac97.
$$


<a name="cmp-01-proof-1"></a>

<details>
<summary>CMP-01 完整证明：深度收敛、逐周期恒等式与精确极限</summary>


先核对内积：

$$
a^\top b=-4,\qquad a^\top c=-1,\qquad b^\top c=-9.
$$

对任意有限前缀，因果 raw 矩阵的对角按 $5,13,10$ 重复。深度误差矩阵 $I-A/13$ 下三角，其特征值只来自

$$
\frac8{13},\quad0,\quad\frac3{13}.
$$

谱半径严格小于一，所以每个固定前缀的深度迭代都收敛到其唯一固定点。以下残差分析直接针对这个解。

接着令 $w$ 为一轮周期开始前的行参数，$\rho_i=r_{3m+i}$。raw 时间更新每步加 $\rho_ip_i^\top$。由更新前预测定义依次得到

$$
\begin{aligned}
wa&=-15-5\rho_1,\\
wb&=13+4\rho_1-13\rho_2,\\
wc&=20+\rho_1+9\rho_2-10\rho_3.
\end{aligned}
$$

例如第二式中，在读出 $b$ 前参数已经加了 $\rho_1a^\top$，所以 $13(1-\rho_2)=wb+\rho_1a^\top b=wb-4\rho_1$。第三式同理同时扣除前两次更新。

三式相加，左端为 $w(a+b+c)=0$；$\rho_1$ 的系数抵消，得到

$$
4\rho_2+10\rho_3=18.
$$

于是每个三位置块至少有一个残差的绝对值不小于 $18/(4+10)=9/7$，已经排除了残差趋零。

为取得精确极限，写

$$
P_i=I-\frac{p_ip_i^\top}{\kappa_i}.
$$

列参数的一步映射为 $w_{\mathrm{col,new}}=P_iw_{\mathrm{col,old}}+y_ip_i$；完整周期的线性部分为 $P_3P_2P_1$。在二维中 $P_1,P_2$ 是到两条直线的正交投影，因此

$$
\lVert P_3P_2P_1\rVert
\le\lVert P_2P_1\rVert
=\frac{\lvert a^\top b\rvert}{\lVert a\rVert\lVert b\rVert}
=\frac4{\sqrt{65}}<1.
$$

周期映射是严格仿射压缩，有唯一周期起点，任意初始化的周期起点都收敛到它；每个相位残差因而有极限。

在稳态，一个周期的净参数更新为零：

$$
\rho_1a+\rho_2b+\rho_3c=0.
$$

$a,b$ 线性无关，且 $c=-a-b$，故唯一的特征关系是等系数关系，得到 $\rho_1=\rho_2=\rho_3=\rho$。再代入 $4\rho_2+10\rho_3=18$，得到 $14\rho=18$，即 $\rho=9/7$。三个相位的极限相同，故整个残差序列收敛到 $9/7$。


</details>


### 2.3 从实例中抽出的机制

这个反例使用指定的齐次线性核，允许负的非对角核值。状态拼接和 direct/lifted 等价仍成立，两种算法在共同权重下共享同一残差。指数核的有限周期性质将在 CMP-06 中单独讨论。

决定本例失败的是 $a+b+c=0$ 与缩放目标关系之间的冲突。下一节把这项检查推广到任意有限周期的特征关系。


<a name="cmp-02"></a>

## 3. CMP-02｜有限周期的评价空间相容性

### 3.1 设定与维度

本节假设特征和目标按同一有限周期重复。对确定性递推产生的周期 pair，目标随 pair 一同重复。具体设 $p_{t+P}=p_t$ 从起点开始成立，$\phi_i\ne0$，$i=1,\ldots,P$。令

$$
V_P=\operatorname{span}\{\phi_1,\ldots,\phi_P\},
\qquad n=\dim V_P\le P.
$$

即使原 RKHS 无限维，$V_P$ 仍有限维。在 $V_P$ 选取正交坐标，令评价矩阵

$$
\Phi\in\mathbb R^{P\times n},
\qquad \Phi_{i,:}=\phi_i^\top.
$$

令周期 Gram 矩阵 $\Gamma=\Phi\Phi^\top$，$D=\operatorname{diag}(\kappa_1,\ldots,\kappa_P)$。堆叠目标为 $\mathbf y,\mathbf h\in\mathbb R^{P\times d}$，第 $i$ 行分别为 $y_i^\top,h_i^\top$，其中

$$
\mathbf h=D\mathbf y.
$$

定义评价算子

$$
\mathrm{Ev}_P(W)=
\begin{pmatrix}(W\phi_1)^\top\\ \vdots\\(W\phi_P)^\top\end{pmatrix}
=\Phi W^\top.
$$

评价算子的值域位于 $\mathbb R^{P\times d}$，用于容纳周期目标矩阵 $\mathbf h$；$V_P$ 则是特征 Hilbert 空间中的有限张成。相容性在前一个空间中判断。

令左零空间及其基为

$$
N=\ker\Phi^\top
=\left\{z\in\mathbb R^P:\sum_{i=1}^Pz_i\phi_i=0\right\},
\qquad Z\in\mathbb R^{P\times m},
\qquad m=P-n.
$$

需要范数公式时，取 $Z^\top Z=I_m$；只判断相容性时，任意满列秩基都可以。

### 3.2 相容性的四个等价条件

下列条件等价：

1. 存在共同线性算子 $W_h$，使 $W_h\phi_i=h_i$ 对所有相位成立。
2. $\mathbf h\in\operatorname{ran}\mathrm{Ev}_P$。
3. $Z^\top\mathbf h=0$。
4. 对每个特征关系 $\sum_i z_i\phi_i=0$，都有 $\sum_i z_i\kappa_i y_i=0$。

若另有原目标精确表示 $y_i=B\phi_i$，$B\in\mathbb R^{d\times n}$，则记

$$
Q_\kappa=Z^\top D\Phi,
$$

上述条件也等价于

$$
Q_\kappa B^\top=0.
$$

判据把问题化为一次左零空间计算：特征的每条线性关系，都应由缩放目标以相同系数保留。证明使用 $\operatorname{col}\Phi$ 与 $\ker\Phi^\top$ 的正交关系。


<a name="cmp-02-proof-1"></a>

<details>
<summary>CMP-02 完整证明：特征关系必须被目标关系保留</summary>


在所选坐标中，$\mathrm{Ev}_P(W)=\Phi W^\top$。因此评价算子的值域是每个输出列都属于 $\operatorname{col}\Phi$ 的矩阵集合。有限维线性代数给出

$$
\operatorname{col}\Phi=(\ker\Phi^\top)^\perp=N^\perp.
$$

故 $\mathbf h$ 可实现，当且仅当它的每一列都与 $N$ 正交，即 $Z^\top\mathbf h=0$。由于 $Z$ 的列张成所有特征关系，该条件等价于每个 $\sum_i z_i\phi_i=0$ 都导出 $\sum_i z_ih_i=0$。代入 $h_i=\kappa_i y_i$ 即得第四条。

若 $\mathbf y=\Phi B^\top$，则

$$
Z^\top\mathbf h=Z^\top D\Phi B^\top=Q_\kappa B^\top.
$$

对任意常数 $\bar\kappa$，又有

$$
Q_\kappa=Z^\top(D-\bar\kappa I)\Phi,
$$

因为 $Z^\top\Phi=0$。所以判据看的是自核偏差与特征关系、目标方向共同产生的分量，而不只是自核的最大值和最小值。


</details>


### 3.3 自核、秩与目标方向各自起什么作用

在原目标精确可实现的条件下，常自核 $\kappa_i\equiv\kappa$ 使 $W_h=\kappa W_g$ 直接插值缩放目标。因此，**变动自核是失配的必要条件；实际失配还由 $Z^\top\mathbf h$ 决定。**

失配还要求 $\operatorname{rank}\Phi<P$。满行秩的评价空间覆盖全部周期目标；秩亏时，则通过 $Z^\top\mathbf h$ 检查具体目标是否保留所有特征关系。

对状态空间线性特征 $p_i\in\mathbb R^{2d}$，$P>2d$ 足以保证特征相关。特征若只张成更低维子空间，较短周期也可相关。只有在 $\operatorname{rank}\Phi=2d$ 时，秩条件 $\operatorname{rank}\Phi<P$ 才等价于 $P>2d$。


<a name="cmp-03"></a>

## 4. CMP-03｜周期稳态与 raw 预测残差的精确公式

### 4.1 顺序进入哪个矩阵

定义严格下三角 Gram 部分

$$
J_{i,j}=
\begin{cases}
\langle\phi_j,\phi_i\rangle,&j<i,\\
0,&j\ge i,
\end{cases}
\qquad M=D+J.
$$

这里 $J$ 表示周期 Gram 的严格下三角部分，$M$ 的对角为 $\kappa_i>0$。$J$ 记录周期内的访问次序，完整 Gram 矩阵则为 $\Gamma=D+J+J^\top$。source 权重矩阵继续使用 $L$。

取 $Z$ 为 $N$ 的正交基，定义

$$
M_N=Z^\top MZ.
$$

若 $m>0$，$M_N$ 可逆。raw 预测残差的稳态堆叠矩阵满足

$$
\boxed{\ \mathbf r^\infty
=Z\bigl(Z^\top(D+J)Z\bigr)^{-1}Z^\top\mathbf h.\ }
$$

若 $N=\{0\}$，公式按 $\mathbf r^\infty=0$ 解释；以下涉及 $M_N$ 奇异值的界限于 $m>0$。约束残差由同一预测残差换算：

$$
\boldsymbol\delta^\infty=D\mathbf r^\infty.
$$

### 4.2 为什么会收敛到这个周期

一个完整周期的投影积在周期特征张成空间上严格压缩，因此得到唯一的稳态可见分量。稳态的净参数更新为零，再与逐相位读出方程联立，就给出上面的残差公式。


<a name="cmp-03-proof-1"></a>

<details>
<summary>CMP-03 完整证明：投影积严格压缩、稳态闭合与尺度</summary>


令 $\nu_i=\phi_i/\sqrt{\kappa_i}$，$P_i=I-\nu_i\nu_i^*$。raw 更新可写成

$$
W_i=W_{i-1}P_i+y_i\phi_i^*.
$$

一个周期后，

$$
W_P=W_0A+C,
\qquad
A=P_1P_2\cdots P_P,
\qquad
C=\sum_{i=1}^P y_i\phi_i^*P_{i+1}\cdots P_P.
$$

这里 $W$ 是行作用算子，因而按时间顺序在右边乘 $P_1,\ldots,P_P$。若转成列向量检验，乘积顺序反过来：$A^*=P_P\cdots P_1$。以下压缩证明使用列向量形式，避免混淆。

每个 $P_i$ 保持 $V_P$，并在 $V_P^\perp$ 上等于恒等映射。对任意 $z$，

$$
\lVert P_i z\rVert^2
=\lVert z\rVert^2-\lvert\langle z,\nu_i\rangle\rvert^2.
$$

假设某个单位 $z\in V_P$ 满足 $\lVert A^*z\rVert=1$。依次作用 $P_1,\ldots,P_P$，每步范数不增；首尾范数相同迫使每步取等。第一步取等说明 $z\perp\nu_1$，因此第一步没有改变 $z$；继续归纳，$z$ 与全部 $\nu_i$ 正交，且始终不变。因为这些向量张成 $V_P$，只能 $z=0$，矛盾。

有限维单位球紧，因此

$$
\rho=\lVert A|_{V_P}\rVert
=\lVert A^*|_{V_P}\rVert<1.
$$

周期仿射映射在 $V_P$ 支持的算子分量上严格压缩，具有唯一不动点；任意初值的该分量以周期数的几何速率收敛。$V_P^\perp$ 分量不被更新，也不被 $\phi_i$ 读出。故每个相位的预测残差有唯一极限，且与初值的不可见分量无关。

现在在周期稳态写 $W_P=W_0$。求和更新得

$$
0=\sum_{i=1}^P r_i^\infty\phi_i^*.
$$

逐输出坐标看，$\mathbf r^\infty$ 的每一列都属于 $N$，所以可写 $\mathbf r^\infty=Z\Theta$。

令 $u_i=W_0\phi_i$，并将其堆叠成 $\mathbf u\in\operatorname{ran}\mathrm{Ev}_P$。在相位 $i$ 预测之前，

$$
W_{i-1}\phi_i
=u_i+\sum_{j<i}\langle\phi_j,\phi_i\rangle r_j^\infty.
$$

又 $\kappa_i r_i^\infty=h_i-W_{i-1}\phi_i$，所以

$$
(D+J)\mathbf r^\infty=\mathbf h-\mathbf u.
$$

左乘 $Z^\top$，利用 $Z^\top\mathbf u=0$，得到

$$
M_N\Theta=Z^\top\mathbf h.
$$

$M_N$ 的可逆性来自其对称部分。由 $\Gamma=D+J+J^\top$ 及 $\Gamma Z=0$，

$$
M_N+M_N^\top
=Z^\top(D+\Gamma)Z
=Z^\top DZ\succ0.
$$

若 $M_Na=0$，则

$$
0=a^\top M_Na
=\tfrac12a^\top Z^\top DZa,
$$

严格正定性迫使 $a=0$，故可逆。于是 $\Theta=M_N^{-1}Z^\top\mathbf h$，代回得到精确公式。

最后，该公式给出

$$
\mathbf r^\infty=0
\iff Z^\top\mathbf h=0
\iff \mathbf h\in\operatorname{ran}\mathrm{Ev}_P.
$$

这将周期稳态预测成功与缩放目标相容性严格连接。全过程用的是更新前预测残差；若换成 $\delta_i^\infty$，须另乘 $D$。


</details>


### 4.3 这个公式为何包含访问顺序

同时重排输入和目标，保留评价空间的相容性，因此“零或非零”的结论保持不变。具体残差通过 $J$ 记录访问次序；任意置换可能改变各相位残差及其范数。

循环平移同一周期相当于重命名相位，稳态过程按相位对应；一般置换则改变访问顺序。这两种操作在有限周期分析中分别处理。


<a name="cmp-04"></a>

## 5. CMP-04｜由失配距离计算残差上下界

在 $m>0$ 时定义

$$
\varepsilon_{\mathrm{mis}}
=\operatorname{dist}_F(\mathbf h,\operatorname{ran}\mathrm{Ev}_P)
=\lVert Z^\top\mathbf h\rVert_F.
$$

由 CMP-03，

$$
\frac{\varepsilon_{\mathrm{mis}}}{\sigma_{\max}(M_N)}
\le\lVert\mathbf r^\infty\rVert_F
\le\frac{\varepsilon_{\mathrm{mis}}}{\sigma_{\min}(M_N)}.
$$

于是

$$
\max_i\lVert r_i^\infty\rVert
\ge
\frac{\varepsilon_{\mathrm{mis}}}
{\sqrt P\,\sigma_{\max}(M_N)}.
$$

当且仅当实际目标失配时，右端严格为正。这个下界直接把失配距离换算为至少一个相位的残差幅度；双边估计来自 $M_N^{-1}$ 的奇异值。


<a name="cmp-04-proof-1"></a>

<details>
<summary>CMP-04 完整证明：奇异值界与目标方向</summary>


$Z$ 的列正交，故

$$
\lVert\mathbf r^\infty\rVert_F
=\lVert M_N^{-1}Z^\top\mathbf h\rVert_F.
$$

对 $M_N^{-1}$ 应用最大、最小奇异值界，即得到双边不等式。再用 $\lVert\mathbf r^\infty\rVert_F\le\sqrt P\max_i\lVert r_i^\infty\rVert$ 得到单相位下界。

当原目标 $\mathbf y=\Phi B^\top$ 时，失配量为

$$
\varepsilon_{\mathrm{mis}}=\lVert Q_\kappa B^\top\rVert_F.
$$

即使 $B\ne0$、$Q_\kappa\ne0$，$B^\top$ 的各列也可能位于 $\ker Q_\kappa$，使实际失配为零。因此只知道 $\lVert B\rVert$ 不足以给严格正下界。

若 $Q_\kappa\ne0$ 且 $B\ne0$，可定义

$$
\alpha_B=
\frac{\lVert\Pi_{\operatorname{row}(Q_\kappa)}B^\top\rVert_F}
{\lVert B\rVert_F}.
$$

将每个目标方向正交分解到 $\operatorname{row}(Q_\kappa)$ 和 $\ker Q_\kappa$，可得

$$
\varepsilon_{\mathrm{mis}}
\ge\sigma_{\min}^{+}(Q_\kappa)\alpha_B\lVert B\rVert_F.
$$

这条形式保留了目标沿失配方向的分量。$Q_\kappa=0$ 或 $B=0$ 时，实际失配为零，单独按零失配处理。


</details>


自核变化可以进入一个上界。对任意常数 $\bar\kappa$，

$$
\varepsilon_{\mathrm{mis}}
\le
\lVert\kappa-\bar\kappa\mathbf1\rVert_\infty
\lVert\Phi\rVert_2\lVert B\rVert_F.
$$

再结合 $\sigma_{\min}(M_N)$ 就得到稳态残差上界。若一族实例中的其余几何因子一致受控，尤其分母保持正下界，自核趋于常数便给出残差一致趋零。


<a name="cmp-05"></a>

## 6. CMP-05｜同一个仿射核：三周期成功，六周期失败

统一使用

$$
K(p,q)=1+p^\top q,
\qquad
\phi(p)=(1,p)\in\mathbb R^3.
$$

两例共用这一核和同一 raw 读出、更新规则，由轨迹的评价空间与目标关系解释不同结果。

### 6.1 例 A′：原三周期加入常数特征后成功

对原三周期 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，加入常数特征后，评价矩阵行列式为 $21$。它可以插值缩放目标，三个稳态预测残差都为零。


<a name="cmp-05-proof-1"></a>

<details>
<summary>CMP-05 计算：仿射三周期的满秩评价与显式插值</summary>


仍取 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，则

$$
\Phi=
\begin{pmatrix}
1&2&1\\
1&-3&2\\
1&1&-3
\end{pmatrix},
\qquad
\det\Phi=21.
$$

正确原目标行是

$$
B=(0,-1,-1),
\qquad
\mathbf y=(-3,1,2)^\top.
$$

自核与缩放目标为

$$
\kappa=(6,14,11),
\qquad
\mathbf h=(-18,14,22)^\top.
$$

评价矩阵满秩，因此缩放目标可实现；显式插值行是

$$
W_h=(6,-8,-8).
$$

逐行代入得到 $W_h\phi_1=-18$、$W_h\phi_2=14$、$W_h\phi_3=22$。由 CMP-03，raw 的三个稳态预测残差都为零。这给出了自核变化而预测成功的显式实例。

本例 $W_h\ne B$：$W_h$ 表示缩放目标，$B$ 表示原目标，raw 读出再除以 $\kappa$。比较算子系数时，应先采用共同的目标和读出；[06｜预测与算子恢复](06_recovery.md) 的 source 算子恢复问题使用这种一致的表示语义。


</details>


### 6.2 例 B：六周期在仿射核下仍有 $\pm4/5$

改用

$$
x_{t+1}=x_t-x_{t-1},
\qquad (x_0,x_1)=(2,1).
$$

该轨迹有六个 pair：

| 相位 | pair $p_i$ | $(y_i,\kappa_i,h_i)$ | $r_i^\infty$ |
|---|---|---|---|
| 1 | $(1,2)$ | $(-1,6,-6)$ | $-4/5$ |
| 2 | $(-1,1)$ | $(-2,3,-6)$ | $4/5$ |
| 3 | $(-2,-1)$ | $(-1,6,-6)$ | $-4/5$ |
| 4 | $(-1,-2)$ | $(1,6,6)$ | $4/5$ |
| 5 | $(1,-1)$ | $(2,3,6)$ | $-4/5$ |
| 6 | $(2,1)$ | $(1,6,6)$ | $4/5$ |

这里原目标表示为 $B=(0,1,-1)$。六个三维特征张成 $\mathbb R^3$，但 $\operatorname{rank}\Phi=3<6$。取关系系数

$$
z=(-1,1,-1,1,-1,1)^\top,
$$

可核对 $\Phi^\top z=0$，而 $z^\top\mathbf h=12\ne0$，故缩放目标不相容。

精确幅度由下面的周期参数见证给出，再由 CMP-03 的唯一周期极限连接到零初始化。同一实例使用 source 时，预测残差平方和至多为 $12$，并趋于零。


<a name="cmp-05-proof-2"></a>

<details>
<summary>CMP-05 证明：显式周期参数见证给出精确交替残差</summary>


取一轮开始前的 raw 行参数

$$
W_0^\infty=\left(\frac25,\frac{64}{15},-\frac{44}{15}\right).
$$

按 $v_i=W_{i-1}\phi_i/\kappa_i$、$r_i=y_i-v_i$、$W_i=W_{i-1}+r_i\phi_i^\top$ 逐步计算：

| 相位 | 更新前预测 $v_i$ | 残差 $r_i$ | 更新后 $W_i$ |
|---|---|---|---|
| 1 | $-1/5$ | $-4/5$ | $(-2/5,\ 52/15,\ -68/15)$ |
| 2 | $-14/5$ | $4/5$ | $(2/5,\ 8/3,\ -56/15)$ |
| 3 | $-1/5$ | $-4/5$ | $(-2/5,\ 64/15,\ -44/15)$ |
| 4 | $1/5$ | $4/5$ | $(2/5,\ 52/15,\ -68/15)$ |
| 5 | $14/5$ | $-4/5$ | $(-2/5,\ 8/3,\ -56/15)$ |
| 6 | $1/5$ | $4/5$ | $(2/5,\ 64/15,\ -44/15)$ |

第六步回到 $W_0^\infty$，所以这是一条精确周期解。六个特征张成整个 $\mathbb R^3$；由 CMP-03 的严格周期压缩，周期起点唯一，任意初始化都趋向该周期。因此，原始 $W_0=0$ 出发的固定点残差也趋向上述交替值。

对同一轨迹使用 source 校正，目标变回 $y_i=B\phi_i$，自核满足 $\kappa_i\le6$，且 $\lVert B\rVert_F^2=2$。原稿 Theorem 2 因而给出

$$
\sum_{t\ge1}\frac{\lVert r_t^{\mathrm{src}}\rVert^2}{\kappa_t}\le2,
\qquad
\sum_{t\ge1}\lVert r_t^{\mathrm{src}}\rVert^2\le12,
\qquad
r_t^{\mathrm{src}}\to0.
$$

这就在相同仿射核、相同轨迹上给出了 raw 失败与 source 修复的对照。


</details>


### 6.3 三例放在同一张表里

| 案例与核 | 周期 / 特征秩 | 自核 | raw 稳态预测残差 |
|---|---|---|---|
| A：齐次线性 | $P=3$，$n=2$ | $(5,13,10)$ | 全部 $9/7$ |
| A′：仿射 | $P=3$，$n=3$ | $(6,14,11)$ | 全部 $0$ |
| B：仿射 | $P=6$，$n=3$ | $(6,3,6,6,3,6)$ | $-4/5,+4/5$ 交替 |

满行秩使 A′ 可以插值全部周期目标；A 和 B 的秩亏留下特征关系，而对应的 $Z^\top\mathbf h\ne0$ 给出了失配的具体见证。


<a name="cmp-06"></a>

## 7. CMP-06｜严格正定指数核的有限周期边界

若周期中的相异输入点在所选核下产生严格正定 Gram 矩阵，特征向量线性无关，评价算子满射。因此任意缩放目标都可在这些有限点上插值，raw 的周期稳态预测残差为零。

原稿度量指数核

$$
K_G(p,q)=\exp(p^\top Gq),\qquad G\succ0,
$$

在有限组两两相异的点上满足这一严格正定性质。因此，这一指数核在有限周期上可插值任意缩放目标，raw 的稳态预测残差为零。证明由指数特征展开和有限点的多项式插值给出。


<a name="cmp-06-proof-1"></a>

<details>
<summary>CMP-06 证明：指数特征的严格正定性与周期结论</summary>


写 $G=R^\top R$，$R$ 可逆，令 $z_i=Rp_i$。指数核的特征分解为

$$
\phi_G(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}}.
$$

对任意系数 $a_1,\ldots,a_P$，

$$
\sum_{i,j}a_ia_j e^{z_i^\top z_j}
=\sum_{m\ge0}\frac1{m!}
\left\lVert\sum_i a_i z_i^{\otimes m}\right\rVert^2
\ge0.
$$

若左侧为零，每个非负项都为零，因此对任意多项式 $f$ 都有 $\sum_i a_if(z_i)=0$。由于点两两相异，对每个 $j$ 可以选取

$$
f_j(z)=
\prod_{i\ne j}
\frac{\langle z-z_i,z_j-z_i\rangle}
{\lVert z_j-z_i\rVert^2},
$$

它满足 $f_j(z_j)=1$、$f_j(z_i)=0$（$i\ne j$）。于是 $a_j=0$。因此 Gram 二次型仅在零系数处为零，Gram 矩阵严格正定。

严格正定性说明周期特征线性无关，$N=\{0\}$，评价空间覆盖全部有限目标。也可直接用可逆 Gram 矩阵构造插值：每个输出坐标的函数取有限核展开，系数解为 Gram 逆乘该坐标的目标向量，因而有有限范数。

再用 CMP-03，周期稳态 raw 预测残差为零。若非最小周期重复同一输入，只要目标来自同一确定性可实现关系，重复约束一致，可以先合并相同输入；结论仍针对实际有限的相异点集。


</details>


### 有限周期结论的使用范围

这条结论使用固定的有限点集及其周期投影积。推广到点数不断增长或非周期的轨迹时，需要进一步控制插值器的统一范数和访问结构，CMP-08 给出相应边界。

有限上下文还受到瞬态和深度误差影响：病态 Gram 矩阵或较弱周期压缩会延长瞬态，实际有限层的求解误差则按 [07｜Attention 实现与深度](07_realization.md) 分析。因此，指数核的周期实验适合观察条件数、收敛速度和深度误差；低秩核的 $9/7$ 与 $\pm4/5$ 例则展示缩放目标失配。


<a name="cmp-07"></a>

## 8. CMP-07｜两类普适正下界的精确反例

### 8.1 只依赖自核比与 Gram 条件数的正下界

第一类候选要求存在严格正常数 $c$，只依赖 $\max_i\kappa_i/\min_i\kappa_i$ 与周期 Gram 条件数，使所有原目标精确可实现的有限周期实例都满足

$$
\frac1P\sum_{i=1}^P
\frac{\lVert r_i^\infty\rVert^2}{\kappa_i}
\ge c\,\lVert B\rVert_{\mathrm{op}}^2.
$$

仿射三周期 A′ 使这项候选失败：其自核比为 $7/3$，Gram 条件数为 $7$，目标算子非零，稳态残差却为零。


<a name="cmp-07-proof-1"></a>

<details>
<summary>CMP-07 计算：有限条件数下的零残差反例</summary>


这条候选的“所有实例”量词不成立。直接取仿射三周期 A′：

$$
\Gamma=
\begin{pmatrix}
6&-3&0\\
-3&14&-8\\
0&-8&11
\end{pmatrix},
\qquad
\operatorname{spec}(\Gamma)=\{3,7,21\}.
$$

它的自核比为 $7/3$，Gram 条件数为 $7$，均有限；正确 $B=(0,-1,-1)$ 满足 $\lVert B\rVert_{\mathrm{op}}^2=2$，但 $\mathbf r^\infty=0$。候选不等式要求 $0\ge2c(7/3,7)>0$，矛盾。

反例针对的量词是“全部精确可实现实例”，其中包含缩放目标相容的实例。加入实际失配或目标方向条件后，可以使用 CMP-04 的实例级下界。


</details>


### 8.2 即使限制不相容，也没有与实例无关的统一幅度

第二类候选要求存在通用 $c>0$，使每个不相容有限周期实例都满足 $\max_i\lVert r_i^\infty\rVert\ge c\lVert\mathbf h\rVert_\infty$。下面构造始终不相容的有理参数族，其残差相对幅度趋于零，从而否定这项候选。


<a name="cmp-07-proof-2"></a>

<details>
<summary>CMP-07 证明：不相容有理族的残差可以任意小</summary>


取 $P=3$、$b\in\mathbb Q$、$0<b<1$，

$$
\phi_1=(1,0),\quad
\phi_2=(-1/2,b),\quad
\phi_3=(-1/2,-b),
\qquad B=(1,0).
$$

于是

$$
\mathbf y=(1,-1/2,-1/2)^\top,\qquad
\kappa=(1,1/4+b^2,1/4+b^2).
$$

特征左零空间由 $z=(1,1,1)^\top$ 张成。计算

$$
z^\top\mathbf h=\frac34-b^2,
\qquad
z^\top Mz=\frac34+b^2.
$$

第二个等式可由 $z^\top\Gamma z=0$ 和 $M+M^\top=D+\Gamma$ 得出。对于一维零空间，CMP-03 的公式不依赖基是否归一化，直接给出

$$
r_i^\infty=\frac{3/4-b^2}{3/4+b^2},
\qquad i=1,2,3.
$$

取有理 $b$ 趋近 $\sqrt3/2$。因 $\sqrt3/2$ 无理，所取有理点始终有 $b^2\ne3/4$，故每个实例都不相容；同时 $r_i^\infty\to0$。在此范围

$$
\lVert\mathbf h\rVert_\infty=1.
$$

因此任何与实例无关的正 $c$ 最终都会被违反。


</details>


第一例的 Gram 条件数有限，否定“只依赖自核比与条件数、对所有实例严格为正”的候选。第二族在不相容实例内部排除统一幅度，其 Gram 矩阵秩亏，结论限于上述与实例无关的常数。

保留几何因子和实际失配距离后，CMP-04 给出可计算的实例级正下界。


<a name="cmp-08"></a>

## 9. CMP-08｜非周期轨迹上的相容性边界

有限周期的关键是每个相位无限重复：若某个稳态相位残差非零，它会持续出现。因此有

$$
r_t\to0
\iff \mathbf r^\infty=0
\iff \mathbf h\in\operatorname{ran}\mathrm{Ev}_P.
$$

第一项描述时间序列的尾部，第二项描述各相位的稳态极限。零初始化的瞬态仍由第 1 节的读出规则决定。

对一般无限轨迹，早期约束可能再也不出现。全局缩放目标不能被一个共同算子拟合，仍可能不妨碍后来预测残差趋零。


<a name="cmp-08-proof-1"></a>

<details>
<summary>CMP-08 严格反例：一次早期失配不强迫尾部残差非零</summary>


在一般特征序列层面，取 $e=(1,0)$，

$$
\phi_1=2e,\qquad \phi_t=e\ (t\ge2),
\qquad W_g=(1,0).
$$

于是 $y_1=2$、$y_t=1$（$t\ge2$），$\kappa_1=4$、其余自核为 $1$。缩放目标为 $h_1=8$、$h_t=1$（$t\ge2$）。

不存在共同 $W$ 同时插值全部缩放目标：尾部要求 $We=1$，却会使第一位置 $W(2e)=2\ne8$。

从 raw 的 $W_0=0$ 出发，第一步 $r_1=2$，更新后 $W_1=(4,0)$。

第二步 $r_2=1-4=-3$，更新后 $W_2=(1,0)$。

以后所有预测都为 $1$，所以 $r_t=0$ 对 $t\ge3$ 成立。

因此，这个一般特征序列的全局缩放目标不相容，而预测残差从第三步起为零。它给出了特征层面的非周期边界。


</details>


对最终周期轨迹，判据应用于尾部特征、目标和周期张成，早期输入决定进入尾部时的参数初始化。稠密、非周期或近似重复轨迹的长期分析，还需要统一可实现范数、访问结构或其它误差控制。

## 10. 两条修复机制与对应实验

source 把有效目标恢复为 $y_t$。若原目标具有精确的有限 HS 范数表示，它便消除了这里的缩放失配；结合有界特征，[04｜预测误差预算](04_prediction.md) 的预算给出一般轨迹上的预测一致性。

共享几何通过核改变自核。原三周期取 $G_{1/2}$ 时，$p_t^\top G_{1/2}p_t\equiv7$，raw 缩放目标成为 $7y_t$，由原线性目标的整体缩放表示。source 修改列标度，metric control 使用使自核恒定的几何，两条机制分别见目标公式和 [05｜二阶共享几何](05_geometry.md)。

现有 R03/R04 材料包含 $9/7$ 与 $\pm4/5$ 的精确有理数计算、三角系统固定点核验，以及隐式递推与稳态相位的数值对照。展示时可分别呈现固定点求解、周期残差和有限层瞬态，并统一采用 $r_t$ 的尺度；若使用 $\delta_t$，则按相位乘自核换算。案例参数见 [09｜实例与反例](../experiments/cases.md)，实验安排见 [08｜实验与后续研究](../experiments/README.md)。

指数核的有限周期实验适合测量相容情形下的瞬态、条件数与深度误差。非周期指数核的长期目标失配仍是独立研究范围，长周期实验为有限周期结论提供证据。


<a name="page-detail-11"></a>

<details>
<summary>版本、原稿映射与来源</summary>


### 原稿与研究材料映射

- **CMP-01**：原 Proposition 2、Appendix A.2，含深度收敛、逐周期恒等式和精确 $9/7$ 极限。
- **CMP-02**：R04 T3 定理 1，用评价空间、左零空间和目标方向判断相容性。
- **CMP-03**：R04 T3 定理 2，含周期压缩、稳态闭合和 raw 预测残差公式。
- **CMP-04**：R04 T3 定理 3、3′，给出失配距离的奇异值界与方向依赖。
- **CMP-05**：R03 同核脚本、R04 T3 例 A′/B，含满秩插值和六相位精确参数见证。
- **CMP-06**：R04 T3 满秩推论与原稿指数特征，给出有限相异点的严格正定性及周期结论。
- **CMP-07**：R04 T3 定理 4、`STOP.md`，以两组反例否定不同量词的普适下界。
- **CMP-08**：R04 T3 定理 5，保留周期等价与非周期特征层反例。

证明文本、精确核验、人工审阅及相对文献的增量统一记录于 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。CMP-02 使用经典线性相容性；CMP-03 的增量需结合已有不相容循环 Kaczmarz 理论评价。各稳定 ID 用于引用当前结论。

### 统一记号与历史勘误

例 A′ 的原目标行统一为 $B=(0,-1,-1)$，对应 $\mathbf y=(-3,1,2)^\top$。旧文某些位置写成 $(0,1,-1)$；修正后的 $\lVert B\rVert^2=2$，原下界反例保持成立。

原目标精确可实现时，变动自核是失配的必要条件；充分判据为实际 $Z^\top\mathbf h\ne0$。旧文“也不是必要条件”的措辞由常自核推论覆盖。维数条件统一写成 $\operatorname{rank}\Phi<P$；写成 $P>2d$ 时，另保留 $\operatorname{rank}\Phi=2d$ 条件。

周期公式统一以 $r_i^\infty$ 表示稳态预测残差；旧文 $r\equiv0$ 或 $r_t\equiv0$ 的简写按稳态解释。约束残差为 $\delta_i^\infty=\kappa_i r_i^\infty$，等价地 $r_i^\infty=\delta_i^\infty/\kappa_i$。raw 与 source 都是正交 Kaczmarz。A′ 的 $W_h$ 与 $B$ 分别表示缩放目标和原目标，其系数比较先统一读出语义。

投影积按行算子右乘写为 $P_1\cdots P_P$，列向量使用对应的逆序乘积。周期结论在正文显式使用“特征和目标按同一周期重复”的条件；确定性递推的周期 pair 满足这一要求。CMP-08 的早期失配例保留在一般特征层面。评价空间的类型统一为 $\mathbb R^{P\times d}$ 中的值域；旧写法 $h\in V_P$ 将目标空间与特征空间混在一起，按 CMP-02 的评价算子改写。

[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) 保留原始交付及停止记录；上述勘误用于当前阅读层。相关来源统一见 [12｜材料与完整来源](../provenance/README.md)。

### 来源

1. [原稿 Main Results：Lemma 1、Proposition 2、Theorem 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。
2. [原稿 Appendix A.2：$9/7$ 恒等式与周期压缩证明；A.3：指数特征](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
3. [全量理论与完整证明材料包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)：相关原件位于“01_按新增定理分组_陈述与完整证明/B1_有限周期失配判据与稳态残差_R04”；同核实验脚本位于`03_实验源码与证明核验/matched_affine_counterexample.py`。
4. [R04 原始结果包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)：权威本轮材料为 `results/T3/statement.md`、`proof.md`、`STOP.md`、`limitations.md`、`checks.py`、`counterexamples.py`。本页按上述逐条勘误读取。

原稿入口 [10｜原论文与新增成果](../reference/original-paper.md)；原始 T3 档案 [R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md)；来源索引 [12｜材料与完整来源](../provenance/README.md)；实验与案例分别见 [08｜实验与后续研究](../experiments/README.md)、[09｜实例与反例](../experiments/cases.md)。


</details>

---

← [02｜目标与归一化](02_targets.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [04｜预测误差预算](04_prediction.md) →
