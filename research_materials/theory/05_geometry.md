# 05｜二阶共享几何

← [04｜预测误差预算](04_prediction.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [06｜预测与算子恢复](06_recovery.md) →

一个二阶递推可以在同一套几何下保持能量，即使它的 companion 矩阵在欧氏内积下并不正交。本页刻画这样的共享度量族，并把几何结构转换成对整个族一致的预测预算。

核心是 $G_\tau$：它由 $d,\tau$ 决定。系统成员的未知矩阵 $Q$ 可以变化，而度量、指数核和表示范数的常数保持一致。


## 从二阶递推寻找共同能量

考虑实向量递推

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad
x_t\in\mathbb R^d,\qquad d\ge1.
$$

令

$$
p_t=\begin{pmatrix}x_t\\x_{t-1}\end{pmatrix},
\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix},
\qquad p_{t+1}=Cp_t.
$$

我们希望在保留二阶递推结构的同时，找到对整族系统共同适用的守恒能量。为此考虑固定参数 $\tau$ 下的块度量

$$
G_\tau=
\begin{pmatrix}
I_d&\tau I_d\\
\tau I_d&I_d
\end{pmatrix},
\qquad -1<\tau<1.
$$

这里固定 $d,\tau$，再让未知 $Q$ 遍历 $O(d)$；“共享”指整族系统都使用这一个 $G_\tau$。


<a name="geo-01"></a>

## GEO-01｜欧氏正交会消去第一 lag

对实方阵 $A_1,A_2$，

$$
C^\top C=I_{2d}
\quad\Longleftrightarrow\quad
A_1=0,\qquad A_2\in O(d).
$$

直接要求 companion 矩阵欧氏正交，会把第一 lag 系数固定为零。选择合适的状态空间内积，才能容纳两条 lag 同时作用的等距系统。


<a name="geo-01-proof-1"></a>

<details>
<summary>完整证明：companion 矩阵的欧氏正交条件</summary>


直接相乘：

$$
C^\top C=
\begin{pmatrix}
A_1^\top A_1+I_d&A_1^\top A_2\\
A_2^\top A_1&A_2^\top A_2
\end{pmatrix}.
$$

若它等于 $I_{2d}$，左上块给出 $A_1^\top A_1=0$。由于

$$
\operatorname{tr}(A_1^\top A_1)=\lVert A_1\rVert_F^2,
$$

必有 $A_1=0$；右下块则给出 $A_2^\top A_2=I_d$。反之，代入 $A_1=0$ 和 $A_2^\top A_2=I_d$，四个块分别为 $I_d,0,0,I_d$，结论成立。


</details>



<a name="geo-02"></a>

## GEO-02｜块度量给出正定能量与有界轨迹

$G_\tau$ 的两个特征值是 $1+\tau$ 与 $1-\tau$，各有重数 $d$，所以 $|\tau|<1$ 恰好保证正定性。它给出与欧氏范数等价的能量；若 $C^\top G_\tau C=G_\tau$，轨迹便保持该能量，因而有界。

证明沿当前状态与上一状态的和、差方向分解二次型，再用 $G_\tau^{1/2}$ 把系统变换成欧氏正交系统。


<a name="geo-02-proof-1"></a>

<details>
<summary>完整计算：正定性、逆矩阵、范数等价与白化</summary>


对 $p=(a,b)\in\mathbb R^{2d}$，

$$
p^\top G_\tau p
=\lVert a\rVert^2+\lVert b\rVert^2+2\tau a^\top b.
$$

用和、差方向分解，

$$
p^\top G_\tau p
=\frac{1+\tau}{2}\lVert a+b\rVert^2
+\frac{1-\tau}{2}\lVert a-b\rVert^2.
$$

因此两个特征值为 $1+\tau$ 与 $1-\tau$，各有重数 $d$，并有

$$
G_\tau\succ0
\quad\Longleftrightarrow\quad
\lvert\tau\rvert<1.
$$

在这一范围，

$$
G_\tau^{-1}
=\frac1{1-\tau^2}
\begin{pmatrix}
I_d&-\tau I_d\\
-\tau I_d&I_d
\end{pmatrix},
$$

且

$$
(1-\lvert\tau\rvert)\lVert p\rVert^2
\le p^\top G_\tau p
\le(1+\lvert\tau\rvert)\lVert p\rVert^2.
$$

令 $R_\tau=G_\tau^{1/2}$ 为对称正定平方根，则 $\lVert R_\tau p\rVert^2=p^\top G_\tau p$。这套状态空间几何同时度量当前状态、上一状态及二者的交叉项。

若 $C^\top G_\tau C=G_\tau$，则白化后的矩阵

$$
O=R_\tau C R_\tau^{-1}
$$

满足

$$
O^\top O
=R_\tau^{-1}C^\top G_\tau C R_\tau^{-1}=I_{2d}.
$$

因此这个 $C$ 与欧氏正交矩阵相似。也可直接迭代等距恒等式得到

$$
p_t^\top G_\tau p_t=p_1^\top G_\tau p_1,
$$

再由范数等价推出该轨迹有界。


</details>



<a name="geo-03"></a>

## GEO-03｜共享度量恰好刻画一个正交参数族

固定 $d\ge1$、$\lvert\tau\rvert<1$。则

$$
C^\top G_\tau C=G_\tau
\quad\Longleftrightarrow\quad
A_2=Q\in O(d),\qquad A_1=\tau(Q-I_d).
$$


<a name="geo-03-proof-1"></a>

<details>
<summary>完整证明：必要方向与四个块的充分方向</summary>


先计算

$$
G_\tau C=
\begin{pmatrix}
A_1+\tau I_d&A_2\\
\tau A_1+I_d&\tau A_2
\end{pmatrix}.
$$

再左乘 $C^\top$，得到

$$
C^\top G_\tau C=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d
&(A_1^\top+\tau I_d)A_2\\
A_2^\top(A_1+\tau I_d)
&A_2^\top A_2
\end{pmatrix}.
$$

**必要方向。** 假设该矩阵等于 $G_\tau$。右下块给出

$$
A_2^\top A_2=I_d.
$$

因为 $A_2$ 是方阵，它可逆且 $A_2^{-1}=A_2^\top$。记 $Q=A_2\in O(d)$。右上块满足

$$
(A_1^\top+\tau I_d)Q=\tau I_d.
$$

右乘 $Q^\top$，

$$
A_1^\top+\tau I_d=\tau Q^\top,
$$

再转置即得 $A_1=\tau(Q-I_d)$。右下块同时给出了 $A_2$ 的可逆性。

**充分方向。** 设 $A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$。

右下块为 $Q^\top Q=I_d$；右上块为

$$
(\tau(Q^\top-I_d)+\tau I_d)Q=\tau Q^\top Q=\tau I_d.
$$

左下块是它的转置，亦为 $\tau I_d$。左上块可直接展开。其超出 $I_d$ 的部分为

$$
\begin{aligned}
A_1^\top A_1+\tau(A_1^\top+A_1)
&=\tau^2(Q^\top-I_d)(Q-I_d)
+\tau^2(Q^\top+Q-2I_d)\\
&=\tau^2(2I_d-Q^\top-Q)
+\tau^2(Q^\top+Q-2I_d)\\
&=0.
\end{aligned}
$$

故左上块恰为 $I_d$，四块均与 $G_\tau$ 相同，充分方向成立。证明完毕。


</details>


### 共享度量下的系统族

固定 $\tau$ 后，成员为

$$
C_Q=
\begin{pmatrix}
\tau(Q-I_d)&Q\\
I_d&0
\end{pmatrix},
\qquad Q\in O(d).
$$

$G_\tau$ 不依赖 $Q$。当 $\tau\ne0$ 且 $Q\ne I_d$，$A_1,A_2$ 都非零，族内因此包含两条 lag 同时作用的系统。

在 $\tau\ne0$ 时，两个系数成比例的条件为

$$
\exists c\in\mathbb R:\ A_1=cA_2
\quad\Longleftrightarrow\quad Q\in\{I_d,-I_d\}.
$$


<a name="geo-03-proof-2"></a>

<details>
<summary>完整证明：两个 lag 系数何时成比例</summary>


证明直接来自 $\tau(Q-I_d)=cQ$，即 $(\tau-c)Q=\tau I_d$。因 $\tau\ne0$，必有 $c\ne\tau$，所以 Q 是标量倍数的单位阵；再用 Q 正交，标量只能为正负1。反向分别取 $c=0$ 与 $c=2\tau$。当 $\tau=0$ 时，任何 $Q$ 都有 $A_1=0=0A_2$。在 $d=1$ 时，$O(1)=\{1,-1\}$，所以该成比例条件对全族成立。


</details>


对原稿三周期例 $A_1=A_2=-1$，可取 $\tau=1/2$。其 pair state 的 $G_{1/2}$ 能量恒为7；因此度量线性核的自核恒为7。raw 规则仍投影到缩放目标，但缩放变成常数，可由 $7W_g$ 表示。这个例子展示了不变度量怎样把自核变成常数，实例定义见 [09｜实例与反例](../experiments/cases.md)。


<a name="geo-04"></a>

## GEO-04｜等距缺陷由一个矩阵控制

在已经满足

$$
A_1=\tau(A_2-I_d)
$$

的子族内，令 $D=A_2^\top A_2-I_d$，则

$$
C^\top G_\tau C-G_\tau
=
\begin{pmatrix}\tau I_d\\I_d\end{pmatrix}
D
\begin{pmatrix}\tau I_d&I_d\end{pmatrix}
=
\begin{pmatrix}
\tau^2D&\tau D\\
\tau D&D
\end{pmatrix}.
$$

在这条系数关系下，$A_2$ 偏离正交的矩阵 $D$ 决定整个等距缺陷。公式通过逐块展开得到，为进一步分析近似守恒系统提供了一个明确的代数量。


<a name="geo-04-proof-1"></a>

<details>
<summary>完整计算：等距缺陷的四个块</summary>


右下块直接是 $D$。右上块为

$$
(\tau(A_2^\top-I_d)+\tau I_d)A_2-\tau I_d
=\tau(A_2^\top A_2-I_d)=\tau D.
$$

左下块由转置得到 $\tau D$。左上块减去 $I_d$ 后，

$$
\begin{aligned}
&\tau^2(A_2^\top-I_d)(A_2-I_d)
+\tau^2(A_2^\top+A_2-2I_d)\\
&\hspace{1cm}=\tau^2(A_2^\top A_2-I_d)=\tau^2D.
\end{aligned}
$$

四块合并即得恒等式。


</details>



<a name="geo-05"></a>

## GEO-05｜整族的公共对称不变型是一维的

固定 $\tau\in(-1,1)$。若对称矩阵 $H\in\mathbb R^{2d\times2d}$ 对**每个** $Q\in O(d)$ 都满足

$$
C_Q^\top H C_Q=H,
$$

则

$$
H=\rho G_\tau,\qquad \rho\in\mathbb R.
$$

若还要求 $H\succ0$，则必须 $\rho>0$。因此公共对称不变型空间是一维的；公共正定度量只差一个正标量。


<a name="geo-05-proof-1"></a>

<details>
<summary>完整证明与单个系统的反例</summary>


写

$$
H=\begin{pmatrix}S&T\\T^\top&U\end{pmatrix},
$$

其中 $S,U$ 对称。

**第一步：使用 $Q=I_d$。** 此时 $C_I$ 交换两块，

$$
C_I=\begin{pmatrix}0&I_d\\I_d&0\end{pmatrix},
\qquad
C_I^\top H C_I=
\begin{pmatrix}U&T^\top\\T&S\end{pmatrix}.
$$

与 $H$ 相等给出 $U=S$、$T=T^\top$。

**第二步：使用所有 $Q$ 的右下块。** 一般 $C_Q^\top H C_Q$ 的右下块为 $Q^\top S Q$，所以

$$
Q^\top S Q=S\qquad\text{对所有 }Q\in O(d).
$$

取对角元为 $\pm1$ 的符号矩阵。对任何 $i\ne j$，可令两个符号相反，从而迫使 $S_{ij}=0$。再取交换坐标的置换矩阵，迫使所有对角元相等。因此 $S=\rho I_d$。

**第三步：使用右上块。** 代入 $A_1=\tau(Q-I_d)$、$A_2=Q$、$S=\rho I_d$，该块的等式为

$$
\rho\tau(Q^\top-I_d)Q+TQ=T.
$$

利用 $Q^\top Q=I_d$，等价于

$$
(T-\rho\tau I_d)(Q-I_d)=0
\qquad\text{对所有 }Q\in O(d).
$$

明确取 $Q=-I_d$，则 $Q-I_d=-2I_d$ 可逆，得到 $T=\rho\tau I_d$。故 $H=\rho G_\tau$。反之，由 GEO-03，任意标量倍数都对整个族不变。正定性由 GEO-02 给出 $\rho>0$。

**单个系统的情形。** 当 $d=1,Q=1$ 时，$C_Q$ 只是交换矩阵。每个

$$
H=\begin{pmatrix}a&b\\b&a\end{pmatrix}
$$

都满足 $C_Q^\top H C_Q=H$；当 $a>\lvert b\rvert$ 时它还是正定的。其中有与固定 $G_\tau$ 不成比例的度量；因此一维性来自整个 $O(d)$ 族的共同约束。


</details>



<a name="geo-06"></a>

## GEO-06｜目标表示的范数与 Q 无关

设

$$
B_Q=[\tau(Q-I_d)\ \ Q]\in\mathbb R^{d\times2d},
\qquad Q\in O(d).
$$

**矩阵恒等式。**

$$
B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2}.
$$

对点积指数核

$$
K_G(p,q)=e^{p^\top G_\tau q},
$$

取对称 Fock 特征实现

$$
\phi_G(p)=\bigoplus_{m\ge0}\frac{(R_\tau p)^{\otimes m}}{\sqrt{m!}},
\qquad R_\tau=G_\tau^{1/2},
$$

并令 $\pi_1$ 为一次分量投影，则

$$
W_g=B_QR_\tau^{-1}\pi_1
$$

满足

$$
W_g\phi_G(p)=B_Qp,\qquad
\lVert W_g\rVert_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
$$

目标算子随 $Q$ 变化，而表示范数在整族上相同。一次特征块提供目标表示，矩阵恒等式给出其范数。


<a name="geo-06-proof-1"></a>

<details>
<summary>完整证明：矩阵恒等式与一次特征表示</summary>


由 GEO-02 的逆矩阵，

$$
\begin{aligned}
B_QG_\tau^{-1}
&=\frac1{1-\tau^2}
[\tau(Q-I_d)\ \ Q]
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix}\\
&=\frac1{1-\tau^2}
[-\tau I_d\ \ (1-\tau^2)Q+\tau^2I_d].
\end{aligned}
$$

右乘

$$
B_Q^\top=
\begin{pmatrix}
\tau(Q^\top-I_d)\\Q^\top
\end{pmatrix}
$$

后，分子为

$$
\begin{aligned}
&-\tau^2(Q^\top-I_d)
+\big((1-\tau^2)Q+\tau^2I_d\big)Q^\top\\
&=-\tau^2Q^\top+\tau^2I_d
+(1-\tau^2)I_d+\tau^2Q^\top=I_d.
\end{aligned}
$$

故矩阵恒等式成立。

特征内积满足

$$
\langle\phi_G(p),\phi_G(q)\rangle
=\sum_{m\ge0}\frac{(p^\top G_\tau q)^m}{m!}
=e^{p^\top G_\tau q}.
$$

一次块是 $R_\tau p$。$W_g$ 只在该块非零，所以

$$
W_g\phi_G(p)=B_QR_\tau^{-1}R_\tau p=B_Qp.
$$

它只作用在 $2d$ 维一次块上，因此为有限秩 HS 算子，且

$$
\begin{aligned}
\lVert W_g\rVert_{\mathrm{HS}}^2
&=\lVert B_QR_\tau^{-1}\rVert_F^2\\
&=\operatorname{tr}(B_QR_\tau^{-1}R_\tau^{-\top}B_Q^\top)\\
&=\operatorname{tr}(B_QG_\tau^{-1}B_Q^\top)
=\frac{d}{1-\tau^2}.
\end{aligned}
$$

证明完毕。


</details>


这里使用点积指数核 $e^{p^\top Gq}$ 的对称 Fock 表示。完整 RKHS 的空间结构与一次块坐标约定见 [06｜预测与算子恢复](06_recovery.md)。


<a name="geo-07"></a>

## GEO-07｜输入尺度决定两条具体预测预算

设 $p_1\ne0$，记

$$
s_\tau=\sqrt{p_1^\top G_\tau p_1}>0,\qquad
\bar p_t=p_t/s_\tau,\qquad
\bar y_t=y_t/s_\tau.
$$

由 GEO-03，

$$
p_t^\top G_\tau p_t=s_\tau^2,\qquad
\bar p_t^\top G_\tau\bar p_t=1.
$$

两者使用同一核函数 $K_G(p,q)=e^{p^\top G_\tau q}$，但在不同尺度的输入上运行 source CKD，因而得到不同的核矩阵和在线算子。

从 $W_0=0$ 出发，两种输入尺度分别给出

$$
\sum_{t\ge1}\lVert r_t\rVert^2\le e^{s_\tau^2}\frac{d}{1-\tau^2},
\qquad
\sum_{t\ge1}\lVert\bar r_t\rVert^2\le e\frac{d}{1-\tau^2}.
$$

两条残差均趋零。归一化算法再换回物理单位后，其误差预算为 $s_\tau^2ed/(1-\tau^2)$。这些常数对 $Q$ 一致，来自共同能量和 GEO-06 的表示范数。


<a name="geo-07-proof-1"></a>

<details>
<summary>完整计算：原尺度、单位能量与物理单位的预算</summary>


### 原尺度轨迹 U

令 $y_t=B_Qp_t$、$W_0=0$，预测和残差记为 $v_t^*,r_t$。自核恒为 $e^{s_\tau^2}$。使用 GEO-06 与 [04｜预测误差预算](04_prediction.md) 的 PRED-01/02：

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{e^{s_\tau^2}}
=\frac{d}{1-\tau^2}
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert r_t\rVert^2
\le e^{s_\tau^2}\frac{d}{1-\tau^2},
\qquad r_t\longrightarrow0.
$$

### 单位能量轨迹 S

输入 $\bar p_t$，标签 $\bar y_t=B_Q\bar p_t$，预测、残差和在线算子记作 $\bar v_t^*,\bar r_t,\bar W_t$。自核恒为 $e$；同一个表示算子 $W_g=B_QR_\tau^{-1}\pi_1$ 仍满足 $W_g\phi_G(\bar p_t)=\bar y_t$。因此

$$
\sum_{t=1}^{N}\frac{\lVert\bar r_t\rVert^2}{e}
=\frac{d}{1-\tau^2}
-\lVert W_g-\bar W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert\bar r_t\rVert^2
\le e\frac{d}{1-\tau^2},
\qquad\bar r_t\longrightarrow0.
$$

若将这一条归一化算法的输出换回物理单位，误差为

$$
\varepsilon_t:=y_t-s_\tau\bar v_t^*
=s_\tau\bar r_t,
\qquad
\sum_{t\ge1}\lVert\varepsilon_t\rVert^2
\le s_\tau^2e\frac{d}{1-\tau^2}.
$$

物理单位下的 $\varepsilon_t$ 对应归一化算法的输出。


</details>



<a name="geo-07-proof-2"></a>

<details>
<summary>完整计算：权重缩放关系与精确反例</summary>


对因果位置 $j\le t$，原尺度与单位能量 source 权重分别为

$$
L_{t,j}
=e^{p_t^\top G_\tau p_j-s_\tau^2},
\qquad
\bar L_{t,j}
=e^{\bar p_t^\top G_\tau\bar p_j-1}.
$$

由 $p_t=s_\tau\bar p_t$，

$$
L_{t,j}=(\bar L_{t,j})^{s_\tau^2}.
$$

输入缩放因此转化为权重的逐项幂。第一位置预测为零，第二位置给出

$$
r_2=y_2-L_{2,1}y_1,
\qquad
s_\tau\bar r_2=y_2-\bar L_{2,1}y_1,
$$

所以

$$
r_2-s_\tau\bar r_2=(\bar L_{2,1}-L_{2,1})y_1.
$$

只要权重不同且 $y_1\ne0$，两种残差便不同。

R02 的具体反例取 $d=1,\tau=1/2,Q=-1,p_1=(2,0)$。此时 $s_\tau=2$，

$$
p_2=(-2,2),\qquad
p_1^\top G_\tau p_2=-2,\qquad
y_1=-2,\quad y_2=0.
$$

于是

$$
L_{2,1}=e^{-6},\qquad \bar L_{2,1}=e^{-3/2},
$$

$$
r_2=2e^{-6},\qquad s_\tau\bar r_2=2e^{-3/2}.
$$

这给出了两条残差不同的精确例子；各自仍满足相应预算。实例入口为 [09｜实例与反例](../experiments/cases.md)。


</details>



<a name="geo-08"></a>

## GEO-08｜从几何预算连接到深度 T 的网络

对单位能量轨迹，exact prepared tokens、source-only 指数头和步长 $1$ 组成一层显式 CKD 更新。长度为 $T$ 的前缀重复这层规则 $T$ 次，得到

$$
v_T^{(T)}=v_T^*,\qquad
\lVert v_T^{(T)}-\bar x_{T+1}\rVert
=\lVert\bar r_T\rVert\longrightarrow0.
$$

共享几何给出有界自核，表示范数给出残差预算，下三角幂零性把固定点结论接到深度为 $T$ 的网络。完整双头构造见 [07｜Attention 实现与深度](07_realization.md)。


<a name="geo-08-proof-1"></a>

<details>
<summary>完整依赖证明：几何、预算、双头实现与幂零</summary>


Corollary 2 由以下四个环节连接起来。

1. **几何环节**：GEO-03 使单位能量轨迹的指数自核恒为 $e$。
2. **表示与预算环节**：GEO-06 提供精确 HS 表示；PRED-01/02 给出 $\bar r_T\to0$。
3. **实现环节**：[07｜Attention 实现与深度](07_realization.md) 的两个显式指数头，在 exact prepared tokens 下实现一次 source CKD 更新。其参数依赖 $d,\tau$，不需要把未知 Q 作为网络权重输入。
4. **深度环节**：长度 T 的 source-only 矩阵 L 为单位下三角；步长1时，$I-L$ 严格下三角，故 $(I-L)^T=0$，T 层精确到达该前缀的固定点。

正确的深度系统是

$$
Lv^*=(L-I)\widehat y,\qquad
v^{(\ell+1)}=v^{(\ell)}-
\big(Lv^{(\ell)}-(L-I)\widehat y\big).
$$

严格下三角右端 $(L-I)\widehat y$ 保证位置 $t$ 只使用已经观察到的标签。

在上述条件下，

$$
v_T^{(T)}=v_T^*,\qquad
\lVert v_T^{(T)}-\bar x_{T+1}\rVert
=\lVert\bar r_T\rVert\longrightarrow0.
$$

这条结论沿 $\ell=T$ 取极限：每个前缀长度 $T$ 使用 $T$ 层构造，由预测残差归零得到下一状态预测一致性。

分母匹配的 row-softmax 保留固定点，并产生另一条深度迭代；其收敛条件与读出定义见 [07｜Attention 实现与深度](07_realization.md)。


</details>


## 共享几何与完整 RKHS 恢复

共享几何也限定了轨迹所在的集合：

$$
C^\top G_\tau C=G_\tau
\quad\Longrightarrow\quad
\{p_t\}\subseteq
\{p:p^\top G_\tau p-s_\tau^2=0\}.
$$

对非零初态，这个二次多项式在原点的值为 $-s_\tau^2\ne0$。REC-06 的指数 RKHS 候选命题（对称 Fock 与坐标整理待审签）利用这一点，得到特征闭张成 $V$ 与一次分量 $H_1$ 的分离：

$$
V\cap H_1=\{0\}.
$$

这一空间论证适用于周期和非周期轨迹；在周期投影积的收敛条件下，它进一步给出精确恢复缺口。完整论证见 [06｜预测与算子恢复](06_recovery.md)。

因此，共享几何同时决定预测预算和完整 RKHS 的可观察空间。物理系数 $B_Q:\mathbb R^{2d}\to\mathbb R^d$ 的可辨识性，以及表示算子 $W_g:\mathcal H\to\mathbb R^d$ 的恢复，分别在相应空间中讨论。


<a name="page-detail-11"></a>

<details>
<summary>参数边界与适用对象</summary>


| 参数或对象 | 数学作用 |
|---|---|
| $\tau=0$ | $G_0=I$，$A_1=0,A_2=Q$；等距刻画和预算仍成立，奇偶子序列按 $x_{t+1}=Qx_{t-1}$ 解耦。 |
| $Q=I_d$ | $A_1=0$，$C$ 交换两块，仍属于共享族。 |
| $p_1=0$ | 原尺度轨迹与标签恒零，指数自核为 $1$；$s_\tau=0$，单位能量归一化无定义。 |
| $\lvert\tau\rvert=1$ | $G_\tau$ 退化；平方根的逆、范数等价和现有预算常数失去适用性。 |
| $\lvert\tau\rvert\to1$ | 度量条件数 $(1+\lvert\tau\rvert)/(1-\lvert\tau\rvert)$ 和表示范数常数增大；它们描述上界中的常数。 |
| 一个固定 $Q$ | 不变型空间可以多维；GEO-05 的一维结论以整个 $O(d)$ 为量词。 |
| 一般 AR(2) | companion 状态表示适用；本页共享度量的系数条件为 $A_1=\tau(Q-I_d),A_2=Q$。 |
| 点积指数核 | 一次特征块给出有限范数的线性目标表示。 |

在 $\tau=1,Q=-I_d$ 的边界，标量特征多项式为 $(\lambda+1)^2$，轨迹可出现带交替符号的线性增长。原稿 Corollary 2 采用 $0<|\tau|<1$；$\tau=0$ 是保留代数结构的退化边界。


</details>



<a name="page-detail-12"></a>

<details>
<summary>版本、证明来源与审签记录</summary>


GEO-01/02 是 companion 与块度量的基础代数；GEO-03 对应原稿 Theorem 3，本页保留四个块的完整证明。GEO-04/05 来自 R01 的 defect 与 G7；GEO-06/07 来自 R01/R02 的表示范数和尺度分析；GEO-08 的实现条件由 [07｜Attention 实现与深度](07_realization.md) 展开。以上已有解析文本与 AI 复核，人类最终审签和文献优先权仍按 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md) 管理。

保留的版本修订包括：P6 的成比例判据采用 $\tau\ne0$；表示范数计算保留 $(1-\tau^2)Q+\tau^2I_d$ 的完整项；深度系统采用 $Lv^*=(L-I)\widehat y$。R01 中 $Lv^*=L\widehat y$ 的旧式留在档案供追溯。全页在实数域使用普通转置；复数版本另需共轭转置与酉矩阵。

- [固定 SHA 的原稿 Theorem 3 / Corollary 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)；[companion geometry 附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
- [R01 C｜共享几何](../provenance/modules/shared-geometry-r01.md)：分块、defect、G7、B1/B2 表示范数；[R02 C｜预算与尺度](../provenance/modules/prediction-budgets-r02.md)：尺度、预算及初始化；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md)：RKHS 空间结构；[R03 A｜证明修正与边界](../provenance/modules/proof-repairs-r03.md)：旧稿修订。
- [原稿及四轮全量材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)；[R04 权威回传包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)。


</details>

---

← [04｜预测误差预算](04_prediction.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [06｜预测与算子恢复](06_recovery.md) →
