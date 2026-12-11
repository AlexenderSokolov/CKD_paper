# P1｜移轴肩部与连接线的有限界

作者 @quartz。原题 BP.2。冻结对象及原题哈希见 [缺口分析](gap_analysis.md)。

固定一个真实无噪 AR(2)、相邻初态、实际正定 $G$ 和物理读出。沿用缺口稿的 $u_T(p)$、实际分母 $Z_t$、归一化和 $p$ 线向下的取向。对 $1\le R<U$，令 $I_x(R,U)$ 为沿 $\Re p=x$、$R\le|\Im p|\le U$ 的两段向下积分，包含系数因子 $(2\pi i)^{-1}$，被积式为

$$
(1+1/p)^L u_T(p)\,\frac{dp}{p}.
$$

以下估计先取一个物理输出，最后乘有界的 $\xi_T^{-1}$ 并对有限个分量取欧氏范数。对任意整数 $T,L\ge1$，设

$$
\begin{aligned}
E_{T,L}(v)
&=\frac{T}{T+v}\frac{v}{L}\big(e^{L/(2v^2)}-1\big),\\
B_{T,K}(R,U)
&=(\eta_K+e^{-s_K})\log(U/R)\\
&\quad+e^{Cs_K}\left(R^{-1}-U^{-1}
+D(JK)\frac{(U-R)\log(2T)}{T}\right).
\end{aligned}
$$

则有有限肩部比较

$$
|I_{-1/2}(R,U)|
\le C\left[e^{L/(2R^2)} B_{T,K}(R,U)
+ E_{T,L}(R)+E_{T,L}(U)\right].
$$

$C,J$ 只依赖于固定系统和 [joint 式 (6)](../../../continuation_20261209/run08/joint/finite_drive_v01.md) 的预算。$K\ge2$，$s_K=K\log(K+2)$，$D$ 使用合并后的实际角色。

## 推导

三角回代给 $u_T$ 的可能极点为负实数 $-Z_t$，系数因子还在 $p=0$ 有极点。$R\ge1$ 使两矩形避开这些点。Cauchy 变形给原线带符号积分等于移轴带符号积分加上下端连接线，连接线的方向由原线向下确定。

在端连接线 $p=x+iv$，$-1/2\le x\le0$，直接算得

$$
\lvert1+1/p\rvert^{L}
=\left(1+\frac{2x+1}{x^2+v^2}\right)^{L/2}
\le e^{(x+1/2)L/v^2}.
$$

由 [signed linear tail §2 的右条带界](../../../continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md)，在这条线上 $|u_T(p)|\le CT/(T+|p|)$。再用 $|p|\ge|v|$，以 $v>0$ 表示高度的绝对值，单条连接线的模至多

$$
C\frac{T}{T+v}\frac1v\int_{-1/2}^0 e^{(x+1/2)L/v^2}\,dx
=C E_{T,L}(v).
$$

在移轴后的竖段上，取最大系数因子 $e^{L/(2R^2)}$，对 joint 式 (6) 以 $dv/v$ 积分。三个积分分别给 $\log(U/R)$、$R^{-1}-U^{-1}$ 和 $U-R$，得到 $B_{T,K}(R,U)$。

## 与 BP.2 的接口

取 $U=\sqrt L$，可加 [central arc 式 (2)](../../../continuation_20261209/Buniform/central_arc_v01.md) 的内段 $C(1+R^2)/L$，得到齐次系数中心段的有限上界。完整有序 Duhamel 差还需接中段、外段、固定点修正和 Haar 项。对应原增长区间的比较须另行选择 $R,K$ 并控制放大因子。

有限护栏使用固定真实常值系统 $x_0=x_1=1$、$x_{t+1}=x_{t-1}$、$G=I_2$。此时 $A$ 为因果 Cesàro 平均，归回物理尺度的 $u_T(p)=1/(1+p)$。物理系数被积式的原函数为 $-(1+1/p)^L/L$。可用有理端点精确核对四条连接线，并比较省略连接线时的带符号贡献。脚本中的长度 $T=L$ 只是有限护栏的取值。
