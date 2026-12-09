# 06｜预测与算子恢复

← [05｜二阶共享几何](05_geometry.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [07｜Attention 实现与深度](07_realization.md) →

预测残差只检查当前到来的特征方向，算子恢复则要求误差在相关空间中整体消失。两者的差别可以在一个前两输入已经满秩的 AR(2) 轨迹上精确算出。

本页分三个阅读模块：先看具体反例，再看周期投影与指数 RKHS 的空间结构，最后看持续激励怎样提供恢复条件。抽象预算见 [04｜预测误差预算](04_prediction.md)，共享几何见 [05｜二阶共享几何](05_geometry.md)。


## 本页的恢复对象

| 对象 | 定义及所在空间 | 关注的问题 |
|---|---|---|
| 沿轨迹的一步预测 | $r_t=y_t-W_{t-1}\phi_t$，更新前残差 | 当前到来的方向上，预测是否趋准？ |
| 线性特征中的参数行 $W_*$ | 具体 AR(2) 中 $W_*=(6/5,-1/5)\in\mathbb R^{1\times2}$ | 即使历史数据已满秩，单遍 source 投影是否收敛到这两个系数？ |
| 物理递推矩阵 $B_Q$ | $\mathbb R^{2d}\to\mathbb R^d$，$B_Q=[\tau(Q-I_d)\ \ Q]$ | 递推系数能否由数据辨识或由指定估计器恢复？ |
| 指定的完整 RKHS 算子 $W_g$ | $\mathcal H\to\mathbb R^d$，通常取 $B_QG_\tau^{-1/2}\pi_1$ | 在线算子是否在 HS 范数下恢复这个全空间算子？ |
| 特征张成上的作用 | $W_g$ 限制在 $V=\overline{\mathrm{span}}\{\phi_t\}$ 上 | 观察过的特征方向究竟能决定多少算子信息？ |

## 模块一｜满秩数据上的预测与恢复分离


<a name="rec-01"></a>

### REC-01｜前两输入已经确定参数的 AR(2) 轨迹

考虑标量递推

$$
x_0=\frac3{10},\qquad x_1=1,\qquad
x_{t+1}=\frac65x_t-\frac15x_{t-1},
$$

$$
p_t=(x_t,x_{t-1})^\top,\quad
\phi_t=p_t,\quad
\kappa_t=\lVert p_t\rVert^2,\quad
y_t=x_{t+1},\quad
W_*=(6/5,-1/5),\quad W_0=0.
$$

使用 source 更新

$$
r_t=y_t-W_{t-1}p_t,\qquad
W_t=W_{t-1}+\frac{r_t}{\kappa_t}p_t^\top,
\qquad E_t=W_*-W_t.
$$

**闭式与可辨识性。**

$$
x_t=\frac{47}{40}-\frac78\,5^{-t}\quad(t\ge0),
$$

$$
\frac{109}{100}\le\kappa_t<\frac{2209}{800},
\qquad
\det[p_1\ p_2]=\frac{329}{500}\ne0.
$$

目标精确可实现，且前两个输入已经足以在无噪线性模型内唯一确定 $W_*$。REC-02/03 将计算同一数据上单遍在线投影的极限。


<a name="rec-01-proof-1"></a>

<details>
<summary>完整核对：闭式、边界与满秩</summary>


令 $c=47/40,b=7/8,\rho=1/5$。$x_t=c-b\rho^t$ 满足

$$
x_0=c-b=3/10,\qquad x_1=c-b/5=1.
$$

并且

$$
(1+\rho)(c-b\rho^t)-\rho(c-b\rho^{t-1})
=c-b\rho^{t+1},
$$

所以它满足所给递推，初值唯一性给出闭式。由 $0<\rho<1$，$x_t$ 严格递增，且

$$
0<3/10\le x_t<c,\qquad
x_t-x_{t-1}=\frac7{10}5^{-(t-1)}.
$$

于是 $\kappa_t=x_t^2+x_{t-1}^2$ 严格递增，首值 $1+9/100=109/100$，上界为 $2c^2=2209/800$。精确可实现性是递推本身：

$$
W_*p_t=(6/5)x_t-(1/5)x_{t-1}=x_{t+1}=y_t.
$$

最后，

$$
p_1=(1,3/10)^\top,\qquad p_2=(57/50,1)^\top,
$$

$$
\det[p_1\ p_2]
=1-\frac3{10}\frac{57}{50}=\frac{329}{500}\ne0.
$$

若两个参数行在这两点上给相同标签，其差乘这个可逆矩阵为零，因此参数行相同。这给出无噪线性模型中的批处理可辨识性。


</details>


本例的 $A_2=-1/5$，采用通常线性特征预算，$\lVert W_*\rVert^2=37/25$。


<a name="rec-02"></a>

### REC-02｜角乘积留下严格正的算子误差

PRED-01 的误差接口给出

$$
u_t=p_t/\sqrt{\kappa_t},\quad
P_t=I-u_tu_t^\top,\quad
E_t=E_0P_1\cdots P_t.
$$

误差 $E_t\in\mathbb R^{1\times2}$ 按时间顺序右乘投影。

取固定正交单位基

$$
v=\frac{(1,1)^\top}{\sqrt2},\qquad
w=\frac{(1,-1)^\top}{\sqrt2}.
$$

定义

$$
\alpha_t=p_t^\top v,\quad \beta_t=p_t^\top w,\quad
n_t=\sqrt{\kappa_t},\quad
k_t=\alpha_t/n_t,\quad s_t=\beta_t/n_t,
$$

$$
u_t=k_tv+s_tw,\qquad
k_t=\cos\theta_t,\quad s_t=\sin\theta_t.
$$

由轨迹闭式，$0<\beta_t<\alpha_t$，$\theta_t\in(0,\pi/4)$ 严格递减到0。令 $\delta_t=\theta_{t+1}-\theta_t$，则

$$
\lVert E_t\rVert_2
=\frac{28\sqrt{109}}{545}
\prod_{j=1}^{t-1}\cos\delta_j,
$$

而无穷乘积收敛到严格正数。因此

$$
\lambda:=\lim_{t\to\infty}\lVert E_t\rVert_2
=\frac{28\sqrt{109}}{545}\prod_{j\ge1}\cos\delta_j>0.
$$


<a name="rec-02-proof-1"></a>

<details>
<summary>完整证明：角度控制、乘积公式与正性</summary>


由 REC-01，

$$
\alpha_t=\frac{x_t+x_{t-1}}{\sqrt2},\qquad
\beta_t=\frac{x_t-x_{t-1}}{\sqrt2}
=\frac7{10\sqrt2}5^{-(t-1)}.
$$

$\alpha_t$ 严格增大而 $\beta_t$ 严格减小，所以 $\theta_t=\arctan(\beta_t/\alpha_t)$ 严格递减到0。又

$$
0<\theta_t\le\tan\theta_t
=\frac{\beta_t}{\alpha_t}
\le\frac7{13}5^{-(t-1)}.
$$

因此

$$
\lvert\delta_t\rvert<\theta_t,\qquad
\sum_{t\ge1}\delta_t^2
\le\frac{49}{169}\sum_{t\ge1}25^{-(t-1)}
=\frac{1225}{4056}<\infty.
$$

每次更新后 $E_tu_t=0$。在二维，令 $z_t$ 为 $u_t$ 的一个单位法向，则 $P_t=z_tz_t^\top$；$E_t$ 是沿 $z_t^\top$ 的行向量。把它再右投影到 $u_{t+1}^\perp$，长度恰乘

$$
\lvert z_t^\top z_{t+1}\rvert
=\lvert u_t^\top u_{t+1}\rvert
=\cos\delta_t.
$$

最后一式为正，因为 $\lvert\delta_t\rvert<\pi/4$。归纳得到有限乘积式。首步的精确值在 REC-03 计算，为 $\lVert E_1\rVert_2=28\sqrt{109}/545$。

为证明无穷乘积严格正，令 $a_t=1-\cos\delta_t$。有

$$
0\le a_t\le\delta_t^2/2,\qquad
a_t<1-\frac{\sqrt2}{2}<\frac12.
$$

故 $\sum_ta_t<\infty$。在 $0\le a\le1/2$ 上，$-\log(1-a)\le2a$，所以 $\sum_t-\log(\cos\delta_t)<\infty$。部分乘积单调不增且被正数

$$
\exp\!\left(-2\sum_ta_t\right)
$$

从下界住，故极限存在且严格正。证明完毕。

乘积中的余弦可直接由数据计算：

$$
\cos\delta_t
=\frac{p_{t+1}^\top p_t}{\sqrt{\kappa_{t+1}\kappa_t}}
=\frac{x_{t+1}x_t+x_tx_{t-1}}
{\sqrt{\kappa_{t+1}\kappa_t}}.
$$

这给出可直接由轨迹计算的精确乘积表示。


</details>


另一方面，目标精确可实现且自核有界，所以 [04｜预测误差预算](04_prediction.md) 已给出

$$
r_t\longrightarrow0.
$$

因此，更新前预测残差趋零，而参数误差趋于严格正数：预测一致性并不推出该在线算法的参数恢复。更新后的 $W_tp_t=y_t$ 则记录每一步投影恰好满足当前约束。


<a name="rec-03"></a>

### REC-03｜误差极限的下界与可计算夹逼

用同一单位基定义

$$
a_t:=E_tv,\qquad b_t:=E_tw,\qquad
E_t=a_tv^\top+b_tw^\top.
$$

这里 $b_t$ 是误差在单位方向 $w$ 上的标量坐标。它满足

$$
\lVert E_t\rVert_2\ge b_t\ge b_1
=\frac{364}{545\sqrt2}>0\qquad(t\ge1),
$$

$$
b_t\uparrow\lambda,\qquad
a_t\longrightarrow0,\qquad
E_t\longrightarrow\lambda w^\top,
$$

以及

$$
b_t\le\lambda\le\lVert E_t\rVert_2,\qquad
0\le\lVert E_t\rVert_2-b_t\le11.4\,25^{-t}.
$$

源包保存的高精度计算给出

$$
\lambda=0.487148824464937867947365430250639933\ldots.
$$

这一十进制值来自既有高精度证书；下面的解析夹逼给出可复核的误差界。


<a name="rec-03-proof-1"></a>

<details>
<summary>完整证明：首步、正下界、单调性和可复核误差界</summary>


由 $E_t=E_{t-1}P_t$，

$$
\begin{aligned}
a_t&=s_t^2a_{t-1}-k_ts_tb_{t-1},\\
b_t&=k_t^2b_{t-1}-k_ts_ta_{t-1}.
\end{aligned}
$$

初值为 $a_0=1/\sqrt2$、$b_0=7/(5\sqrt2)$；首方向满足

$$
k_1^2=169/218,\quad k_1s_1=91/218,\quad s_1^2=49/218.
$$

逐项代入得到

$$
a_1=-\frac{196}{545\sqrt2},\qquad
b_1=\frac{364}{545\sqrt2},\qquad
\lVert E_1\rVert_2=\frac{28\sqrt{109}}{545}.
$$

下面证明该下界对后续 $b_t$ 持续成立。记 $\rho=1/5$。由 $\beta_t=\rho\beta_{t-1}$、$n_t$ 严格递增，

$$
\frac{s_t}{s_{t-1}}=\rho\frac{n_{t-1}}{n_t}<\rho,
\qquad k_t\ge k_1.
$$

下面归纳证明

$$
a_t<0,\qquad b_t\ge b_1,\qquad
\lvert a_t\rvert\ge k_ts_tb_1.
$$

首步前两条已由精确值得到，第三条等价于

$$
k_1s_1(b_0-b_1)\ge s_1^2a_0.
$$

代入 $b_0-b_1=399/(545\sqrt2)$，只需 $91\cdot399/545\ge49$，成立。假设三个结论对 $t-1$ 成立，则递推式使 $a_t$ 的两项都为负，并给出 $\lvert a_t\rvert\ge k_ts_tb_1$。同时

$$
\begin{aligned}
b_t-b_1
&\ge k_t^2b_1+k_ts_tk_{t-1}s_{t-1}b_1-b_1\\
&=s_tb_1(k_tk_{t-1}s_{t-1}-s_t)\\
&\ge s_ts_{t-1}b_1(k_1^2-\rho)>0,
\end{aligned}
$$

因为 $k_1^2=169/218>1/5$。归纳完成，从而得到全程严格正的下界。

为得到 $b_t$ 严格递增，使用

$$
b_{t+1}-b_t
=-s_{t+1}^2b_t+k_{t+1}s_{t+1}\lvert a_t\rvert
\ge s_{t+1}s_t(k_1^2b_1-\rho b_t).
$$

投影能量非增给出 $b_t\le\lVert E_t\rVert_2\le\lVert E_0\rVert_2=\sqrt{37}/5$。而精确常数满足

$$
(k_1^2b_1)^2=\frac{473027282}{3528954025}
>\frac{37}{625}
=(\rho\lVert E_0\rVert_2)^2.
$$

故上式严格为正。$b_t$ 递增且有界，因此有极限。

再由坐标递推和 Cauchy–Schwarz，

$$
\lvert a_t\rvert
\le s_t\lVert E_{t-1}\rVert_2
\le\frac{7\sqrt{37}}{65}\,5^{-(t-1)}.
$$

所以 $a_t\to0$。结合 $\lVert E_t\rVert_2^2=a_t^2+b_t^2$，得 $b_t\to\lambda$，且行向量极限是 $\lambda w^\top$。

最后，

$$
\lVert E_t\rVert_2-b_t
=\frac{a_t^2}{\lVert E_t\rVert_2+b_t}
\le\frac{a_t^2}{2b_1}
\le11.4\,25^{-t}.
$$

其中最后一个常数来自

$$
\frac{25}{2b_1}\left(\frac{7\sqrt{37}}{65}\right)^2<11.4.
$$

因为 $b_t\uparrow\lambda$、$\lVert E_t\rVert_2\downarrow\lambda$，上述两数是可计算的上下夹逼。以精确有理坐标计算到 $t=60$，区间宽度至多 $11.4\,25^{-60}$。


</details>


$364/(545\sqrt2)$ 是 $b_t=|E_tw|$ 的可达到下界，在首步取等；作为 $\lVert E_t\rVert_2$ 的界，它是非锐的。误差范数的下确界为 $\lambda$，每个有限 $t$ 都大于 $\lambda$。极限 $\lambda w^\top$ 保持 $1\times2$ 行向量的维度。

## 模块二｜周期投影与 RKHS 的可观察空间


<a name="rec-04"></a>

### REC-04｜从头周期时，投影积的极限可显式确定

回到一般 Hilbert 特征空间，采用 source 更新、精确可实现目标 $y_t=W_g\phi_t$、$W_0=0$、$\kappa_t>0$。令

$$
\nu_t=\phi_t/\sqrt{\kappa_t},\qquad
P_t=I-\nu_t\nu_t^*,\qquad
Q_N=P_1P_2\cdots P_N.
$$

本节用 $Q_N$ 表示投影积。由预算证明，

$$
W_g-W_N=W_gQ_N.
$$

**周期极限。** 若特征序列从 $t=1$ 起以有限周期 P 重复，令

$$
V=\operatorname{span}\{\phi_1,\ldots,\phi_P\},\qquad
A=P_1\cdots P_P.
$$

则 $V$ 有限维，

$$
\rho:=\lVert A|_V\rVert_{\mathrm{op}}<1,
$$

并且

$$
\lVert Q_N-P_{V^\perp}\rVert_{\mathrm{op}}
\le \rho^{\lfloor N/P\rfloor}.
$$

因此

$$
W_N\longrightarrow W_gP_V\quad\text{于 HS 范数}.
$$

对严格正定指数核的 $P$ 个相异周期状态，$\dim V=P$。一般情形的证明使用一个周期内的方向张成有限维 $V$。


<a name="rec-04-proof-1"></a>

<details>
<summary>完整证明与乘序核对</summary>


每个 $P_t$ 在 $V^\perp$ 上恒为恒等，并保持 V 不变。因此 $A$ 在 $V^\perp$ 上为恒等，在 V 上为压缩。

为证明 V 上严格压缩，先看反向乘积

$$
B=P_PP_{P-1}\cdots P_1=A^*.
$$

若某个单位 $v\in V$ 满足 $\lVert Bv\rVert=1$，令 $z_0=v$、$z_j=P_jz_{j-1}$。因为每一步都是正交投影，

$$
1=\lVert z_P\rVert\le\lVert z_{P-1}\rVert\le\cdots\le\lVert z_0\rVert=1,
$$

所以每一步都取等。投影的等号条件是

$$
\lVert P_jz\rVert=\lVert z\rVert
\quad\Longleftrightarrow\quad
z\perp\nu_j.
$$

故先有 $z_1=z_0$、$v\perp\nu_1$；再逐步得到 $z_j=v$ 且 $v\perp\nu_j$ 对每个 j 成立。于是 $v\in V\cap V^\perp=\{0\}$，与单位长度矛盾。

V 有限维，单位球紧，算子范数可以取到，因此 $\lVert B|_V\rVert<1$。A 与 B 在 V 上互为伴随，故范数相同，得到 $\rho<1$。这也将列向量的逐步左乘与 $Q_N$ 的时间乘序对应起来。

写 $N=kP+r$，$0\le r<P$。由从头周期性，

$$
Q_N=A^kP_1\cdots P_r.
$$

在 $V^\perp$ 上它就是恒等；在 V 上的范数不超过 $\rho^k$。相对于正交分解 $\mathcal H=V\oplus V^\perp$，这正是所述算子范数界。

最后，

$$
\lVert W_gQ_N-W_gP_{V^\perp}\rVert_{\mathrm{HS}}
\le\lVert W_g\rVert_{\mathrm{HS}}
\lVert Q_N-P_{V^\perp}\rVert_{\mathrm{op}}
\longrightarrow0.
$$

因为 $W_N=W_g-W_gQ_N$，得到 $W_N\to W_gP_V$。证明完毕。


</details>


若序列经过一段前缀后才进入周期，采用尾部开始时的误差和尾部张成空间，即可表述相应的周期问题。


<a name="rec-05"></a>

### REC-05｜周期缺口由目标的伴随值域决定

在 REC-04 的条件下，或另有足够强的假设保证

$$
W_gQ_N\longrightarrow W_gP_{V^\perp}
\quad\text{于 HS 范数},
$$

预算剩余量满足

$$
\Delta=\lim_N\lVert W_g-W_N\rVert_{\mathrm{HS}}^2
=\lVert W_g(I-P_V)\rVert_{\mathrm{HS}}^2.
$$

**恢复判据为**

$$
\Delta=0
\quad\Longleftrightarrow\quad
\operatorname{ran}(W_g^*)\subseteq V
\quad\Longleftrightarrow\quad
V^\perp\subseteq\ker W_g.
$$

在本节的极限条件下，对共享几何表示 $W_g=B_QR_\tau^{-1}\pi_1$，令 $H_1$ 为一次特征块、$c_V=\lVert P_V|_{H_1}\rVert_{\mathrm{op}}$，则 $\Delta\ge(1-c_V^2)\lVert W_g\rVert_{\mathrm{HS}}^2$；由于 $H_1$ 有限维，$c_V<1$ 当且仅当 $V\cap H_1=\{0\}$。


<a name="rec-05-proof-1"></a>

<details>
<summary>完整证明：判据、压缩矩阵与角度下界</summary>


缺口公式来自 REC-04 的 HS 收敛与范数连续性。该范数为零，当且仅当 $W_gP_{V^\perp}=0$，亦即 $V^\perp\subseteq\ker W_g$。又

$$
(\ker W_g)^\perp=\overline{\operatorname{ran}(W_g^*)}.
$$

本项目输出有限维，$W_g^*$ 的值域有限维且闭。对上述包含关系取正交补，即得到 $\operatorname{ran}(W_g^*)\subseteq V$。

对于 [05｜二阶共享几何](05_geometry.md) 的表示 $W_g=B_QR_\tau^{-1}\pi_1$，令 $\iota_1$ 为一次块的嵌入，并定义

$$
M=R_\tau^{-1}B_Q^\top B_QR_\tau^{-1},
\qquad
C_V=\pi_1P_V\iota_1.
$$

二者均为 $2d\times2d$ 矩阵，$M\succeq0$，$0\preceq C_V\preceq I_{2d}$。由有限秩循环迹，

$$
\begin{aligned}
\Delta
&=\operatorname{tr}(P_{V^\perp}W_g^*W_gP_{V^\perp})\\
&=\operatorname{tr}(M\,\pi_1P_{V^\perp}\iota_1)\\
&=\operatorname{tr}\big(M(I_{2d}-C_V)\big).
\end{aligned}
$$

设 $c_V=\lVert P_V|_{H_1}\rVert_{\mathrm{op}}$，则 $c_V^2=\lambda_{\max}(C_V)$，从而

$$
\Delta\ge(1-c_V^2)\operatorname{tr}M
=(1-c_V^2)\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

由于 $H_1$ 有限维，$c_V$ 在其单位球上取到。因此 $c_V=1$ 当且仅当存在单位 $w\in H_1$ 使 $\lVert P_Vw\rVert=1$，而正交投影取等当且仅当 $w\in V$。故

$$
c_V<1\quad\Longleftrightarrow\quad V\cap H_1=\{0\}.
$$

这给出本节极限条件下的空间分离与定量缺口。


</details>



<a name="rec-05-proof-2"></a>

<details>
<summary>完整说明：恢复所需的值域与一次块的区别</summary>


$B_Q:\mathbb R^{2d}\to\mathbb R^d$ 行满秩 $d$，核有 $d$ 维；因此 $M$ 是秩 $d$ 的 $2d\times2d$ 半正定矩阵。

恢复判据考察 $d$ 维的 $\operatorname{ran}(W_g^*)$ 与 $V$ 的包含关系。在抽象有限维例子 $\mathcal H=H_1=\mathbb R^2$、$W_g=(1,0)$、$V=\operatorname{span}\{e_1\}$ 中，

$$
W_g(I-P_V)=0,\qquad
\operatorname{ran}(W_g^*)\subseteq V,\qquad
H_1\not\subseteq V.
$$

这个例子说明目标所用的值域已经被观察到，即使整个一次块尚未包含在 $V$ 中，仍可恢复该目标。


</details>



<a name="rec-06"></a>

### REC-06｜指数 RKHS 中的有限点与二次曲面

**候选命题；对称 Fock 实现与坐标整理待审签。** 点积指数核中的特征包含所有次数的齐次块。有限点集或满足特定二次方程的轨迹，其特征闭张成与纯一次块分离。下面分别给出有限指数和与消失多项式两条完整论证。

#### 特征空间与坐标

取 $G\succ0$、$R=G^{1/2}$，核为

$$
K(p,q)=e^{p^\top Gq}.
$$

采用对称 Fock 实现，或等价的特征闭张成实现：

$$
\mathcal H=\bigoplus_{m\ge0}\mathrm{Sym}^m(\mathbb R^{2d}),
\qquad
\phi(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}}.
$$

$H_1\cong\mathbb R^{2d}$ 是使用普通欧氏内积的一次块，其特征分量为 $Rp$。线性函数

$$
\ell_b(p)=b^\top p
$$

在一次块中的表示向量是 $R^{-1}b$。若以线性函数的系数为坐标，相应 RKHS 内积由 $G^{-1}$ 给出。

#### 有限个相异点

若 V 是有限个相异点的核特征张成，则

$$
V\cap H_1=\{0\}.
$$


<a name="rec-06-proof-1"></a>

<details>
<summary>完整核心论证：有限指数和不能表示非零线性函数</summary>


设 $v\in V\cap H_1$，写 $v=\sum_{i=1}^{P}c_i\phi(p_i)$。作为函数，

$$
\langle v,\phi(q)\rangle
=\sum_{i=1}^{P}c_i e^{p_i^\top Gq}
=b^\top q
$$

对所有 q 成立，其中 $b$ 对应一次块中的线性函数。

选择方向 z，使所有非零 $Gp_i$ 在 z 上的投影非零且两两不同；排除有限个超平面即可做到。沿 $q=sz$，得到有限指数和等于一次多项式。对 s 求两次导数：

$$
\sum_i c_i\lambda_i^2e^{\lambda_is}=0,
\qquad \lambda_i=p_i^\top Gz.
$$

不同指数的函数线性无关：在 $s=0$ 连续求导，可得到 Vandermonde 线性系统。因此所有 $\lambda_i\ne0$ 的 $c_i$ 为零。若点集中包含原点，剩下的至多是一个常数项。回到原来的多维函数恒等式，常数函数等于 $b^\top q$ 对所有 q 成立，只能 $b=0$ 且该常数为零。故 $v=0$。

重复点先合并；原点对应常数项。证明使用点积指数核的函数结构，在线性核中全部特征本身位于一次块。


</details>


#### 二次曲面判据

设

$$
V=\overline{\operatorname{span}}\{\phi(p_t):t\ge1\}.
$$

若存在次数不超过2的多项式 q，使

$$
q(p_t)=0\quad\text{对每个 }t,\qquad q(0)\ne0,
$$

则

$$
V\cap H_1=\{0\}.
$$


<a name="rec-06-proof-2"></a>

<details>
<summary>完整候选证明：在一致 R 坐标中构造正交多项式</summary>


任取非零 $b\in\mathbb R^{2d}$，考察一次函数 $\ell_b(p)=b^\top p$。构造

$$
f(p)=q(p)\ell_b(p).
$$

它是次数不超过3的多项式，因而在此指数 RKHS 中有有限个非零齐次特征块。又因 $q(p_t)=0$，

$$
f(p_t)=0\quad\text{对每个 }t,
$$

所以 f 的表示向量与全部 $\phi(p_t)$ 正交，属于 $V^\perp$。

展开 q 在原点的齐次部分。f 的一次项恰为

$$
q(0)b^\top p.
$$

在上节声明的欧氏 R 坐标中，$\ell_b$ 的一次块为 $R^{-1}b$，f 的一次块为 $q(0)R^{-1}b$。不同齐次块正交，因此

$$
\langle\ell_b,f\rangle_{\mathcal H}
=q(0)\lVert R^{-1}b\rVert^2
=q(0)b^\top G^{-1}b\ne0.
$$

若 $\ell_b$ 的表示向量属于 V，它与 $f\in V^\perp$ 的内积必须为零，矛盾。因此没有任何非零一次块属于 V，即 $V\cap H_1=\{0\}$。


</details>


#### 共享几何给出的二次曲面

[05｜二阶共享几何](05_geometry.md) 的 $C^\top G_\tau C=G_\tau$ 和非零初态给出

$$
q(p)=p^\top G_\tau p-s_\tau^2,\qquad
q(p_t)=0,\qquad q(0)=-s_\tau^2\ne0.
$$

因此上述空间分离论证覆盖该共享几何族的周期、非周期或稠密轨迹。零轨迹另行处理：$V=\operatorname{span}\{\phi(0)\}$ 只含常数方向，同样不含非零一次块。

对于 $W_g=B_QR_\tau^{-1}\pi_1$，

$$
\{0\}\ne\operatorname{ran}(W_g^*)\subseteq H_1,
$$

因此该值域与 $V$ 的包含条件失败。在 REC-04/05 的周期极限范围内，便得到完整 RKHS 算子的正恢复缺口及角度下界；一般非周期序列的投影积问题由 REC-07 讨论。


<a name="rec-07"></a>

### REC-07｜非周期序列还需要控制投影积

对 source 精确投影，PRED-04 的

$$
\Delta=\lim_N\lVert W_g-W_N\rVert_{\mathrm{HS}}^2
$$

总有定义。空间投影公式需要投影积的相应收敛条件：

$$
\Delta=\lVert W_gP_{V^\perp}\rVert_{\mathrm{HS}}^2.
$$

一个充分条件是：$Q_N^*$ 在 $\operatorname{ran}(W_g^*)$ 上收敛到 $P_{V^\perp}$。若 $(e_j)_{j=1}^d$ 是输出正交基，则

$$
\lVert W_g(Q_N-P_{V^\perp})\rVert_{\mathrm{HS}}^2
=\sum_{j=1}^{d}
\lVert(Q_N^*-P_{V^\perp})W_g^*e_j\rVert_{\mathcal H}^2.
$$

右侧有限项逐项趋零，即得到 REC-05 所需的 HS 收敛。周期算子范数收敛满足这一条件；这里具体控制的是伴随算子在 $\operatorname{ran}(W_g^*)$ 上的作用。

**必要方向仍为 conditional。** R04 T1B 命题6.1 中，从缺口等式反推上述向量收敛，还缺少所需的弱收敛论证。

#### 特征已张满，单遍投影仍可留下正误差

二维慢转方向给出一个精确反例：静态可观察空间为整个平面，而相邻投影损失的总量有限，误差范数留下严格正极限。


<a name="rec-07-proof-1"></a>

<details>
<summary>完整反例：V 满空间时的正误差极限</summary>


取 $\mathcal H=\mathbb R^2$、$\kappa_t=1$、

$$
u_t=(\cos\theta_t,\sin\theta_t)^\top,\qquad
\theta_1=0,\qquad
\theta_{t+1}-\theta_t=2^{-(t+1)},
$$

并取 $W_g=e_2^\top,W_0=0,y_t=W_gu_t$。$u_1,u_2$ 线性无关，故 $V=\mathbb R^2$，投影缺口 $\lVert W_gP_{V^\perp}\rVert^2=0$。

首步误差仍为 $e_2^\top$。二维投影乘积给出

$$
\lVert E_N\rVert^2
=\prod_{t=1}^{N-1}\cos^2(2^{-(t+1)})
\longrightarrow
\prod_{j\ge2}\cos^2(2^{-j})>0.
$$

角增量平方可和，按 REC-02 的对数乘积论证，极限严格正。因此，即使 $V$ 已满且静态投影缺口为零，单遍投影仍可留下正误差。这是一般非周期公式需要额外条件的解析反例。


</details>


#### 指数核点列中的静态缺口与数值总缺口

CE-03 使用 $p_t=(1,2^{-t})$、$G=I_2$ 和目标 $y_t=1$。静态投影缺口为 $1-1/e$；档案中约 $0.7071718$ 的总误差尾值属于有限截断数值结果。


<a name="rec-07-proof-2"></a>

<details>
<summary>完整计算：CE-03 的解析投影与数值协议</summary>


原 T1B 还考察一般点列

$$
p_t=(1,2^{-t}),\qquad G=I_2,\qquad K(p,q)=e^{p^\top q},
$$

目标为第一坐标函数 $y_t=1$。这是一般输入点列，目标算子表示第一坐标函数。它采用独立于 AR(2) 相邻状态与共享几何族的输入设定。

令 $g$ 是表示第一坐标函数的一次块单位向量，$p_\infty=(1,0)$。核特征连续，所以 $\phi(p_\infty)\in V$。又

$$
\langle g,\phi(p_t)\rangle=1,\qquad
\left\langle\frac{\phi(p_\infty)}e,\phi(p_t)\right\rangle=1.
$$

故 $g-\phi(p_\infty)/e\in V^\perp$，而 $\phi(p_\infty)/e\in V$。这给出解析投影：

$$
P_Vg=\frac{\phi(p_\infty)}e,\qquad
\lVert P_Vg\rVert^2=\frac1e,\qquad
\lVert W_gP_{V^\perp}\rVert_{\mathrm{HS}}^2=1-\frac1e.
$$

旧包在总次数 $M=10,12,14,16$ 的截断 Fock 特征上各计算 $T=400$ 步，报告尾部误差能量约为 $0.7071718$，而 $1-1/e\approx0.6321206$。总缺口尾值是有限截断、有限时间的数值证据；$1-1/e$ 是上述解析投影量。脚本截断特征后仍用完整自核 $\kappa_t=e^{1+4^{-t}}$ 作分母；完整自核与截断特征的平方范数有差异，因此预算两侧采用浮点容差核对；无限维总缺口的确定还需要截断尾项和有限时间误差证书。具体协议见 [09｜实例与反例](../experiments/cases.md) 的 CASE-GAP-CE03。

对不可观察方向可以直接核对：对任何 $w\in V^\perp$，每个 $P_t$ 都满足 $P_tw=w$，故

$$
Q_Nw=Q_N^*w=w.
$$

同时从零初始化得到的 $W_N$ 在 $V^\perp$ 上恒为零。因此 $V^\perp$ 上的作用保持不变，超过静态投影缺口的部分来自 $V$ 内尚未被算法消除的误差。


</details>


## 模块三｜持续激励何时带来恢复


<a name="rec-08"></a>

### REC-08｜窗口 Gram 与投影积收缩的定量关系

本节首先讨论有限维 $\mathbb R^m$ 中的单位方向 $u_t$，$m\ge2$。记

$$
P_t=I_m-u_tu_t^\top,\qquad
S_T=\sum_{s=1}^{T}u_su_s^\top,
$$

$$
G_{t,L}=\sum_{s=t}^{t+L-1}u_su_s^\top,\qquad
\Phi(t,L)=P_{t+L-1}\cdots P_t.
$$

对行误差 $E_t=E_{t-1}P_t$，准确乘序是

$$
E_{t+L-1}=E_{t-1}\Phi(t,L)^\top.
$$

行误差对应 $\Phi(t,L)^\top$，两种乘序的谱范数相同。

#### 三个条件

**PE-2：长期平均 Gram 正定**

$$
\liminf_{T\to\infty}\lambda_{\min}(S_T/T)>0.
$$

**PE-3：一致滑动窗口 Gram 下界**

$$
\exists L\ge1,\ \exists\mu>0,\ \forall t\ge1:
\quad G_{t,L}\succeq\mu I_m.
$$

**PE-5：一致滑动窗口投影积收缩**

$$
\exists L\ge1,\ \exists\gamma\in(0,1],\ \forall t\ge1:
\quad\lVert\Phi(t,L)\rVert_2\le1-\gamma.
$$

$L,\mu,\gamma$ 对全部窗口起点 $t$ 固定。PE-2 控制长期前缀平均；PE-3/5 控制每个窗口。

**定量恢复结论。** 令

$$
S_L^{\mathrm{aux}}=\sum_{j=0}^{L-1}(1+\sqrt j)^2.
$$

若 PE-3 以 $(L,\mu)$ 成立，则

$$
\lVert\Phi(t,L)\rVert_2
\le q:=\sqrt{1-\mu/S_L^{\mathrm{aux}}}
\le\sqrt{1-\mu/(2L^2)}<1,
$$

并对精确投影误差得到

$$
\lVert E_t\rVert_2
\le q^{\lfloor t/L\rfloor}\lVert E_0\rVert_2.
$$

反之，若 PE-5 以 $(L,\gamma)$ 成立，则

$$
G_{t,L}\succeq
\frac{\gamma^2}{(2^L-1)^2}I_m
\qquad\text{对每个 }t.
$$

因此 PE-3 与 PE-5 在同一固定 $L$ 下定性等价；这里给出的反向常数随 $L$ 指数衰减。


<a name="rec-08-proof-1"></a>

<details>
<summary>完整证明：PE-3 推出窗口收缩与几何恢复</summary>


固定任一窗口，把其方向暂记作 $u_1,\ldots,u_L$。对任意单位 v，令

$$
z_0=v,\quad z_j=P_jz_{j-1},\quad d_j=u_j^\top z_{j-1}.
$$

逐步投影给出

$$
z_j=z_{j-1}-d_ju_j,\qquad
\lVert z_{j-1}\rVert^2-\lVert z_j\rVert^2=d_j^2.
$$

记

$$
\delta=1-\lVert\Phi v\rVert^2=\sum_{j=1}^{L}d_j^2.
$$

于是 $\lvert d_j\rvert\le\sqrt\delta$，且

$$
\lVert v-z_{j-1}\rVert
\le\sum_{i<j}\lvert d_i\rvert
\le\sqrt{j-1}\sqrt\delta.
$$

由 $v^\top u_j=d_j+(v-z_{j-1})^\top u_j$，

$$
\lvert v^\top u_j\rvert
\le(1+\sqrt{j-1})\sqrt\delta.
$$

平方后求和，

$$
v^\top Gv=\sum_{j=1}^{L}(v^\top u_j)^2
\le S_L^{\mathrm{aux}}\,\delta.
$$

PE-3 又给 $v^\top Gv\ge\mu$，故 $\delta\ge\mu/S_L^{\mathrm{aux}}$，即

$$
\lVert\Phi v\rVert^2\le1-\mu/S_L^{\mathrm{aux}}.
$$

对全部单位 v 取上确界，得到 q。常数可用初等界核对：

$$
(1+\sqrt j)^2\le2(1+j),
\qquad
S_L^{\mathrm{aux}}\le L(L+1)\le2L^2.
$$

最后把时间分成长度 L 的连续块。对每块，右乘矩阵是相应 $\Phi^\top$，范数至多 q；余下不足 L 步的投影范数至多1。归纳即得

$$
\lVert E_t\rVert_2\le q^{\lfloor t/L\rfloor}\lVert E_0\rVert_2.
$$

同一范数估计逐输出行适用于有限输出矩阵。结合精确投影误差递推，便得到所述恢复界。证明完毕。


</details>



<a name="rec-08-proof-2"></a>

<details>
<summary>完整证明：PE-5 推出窗口 Gram 下界</summary>


固定窗口与任意单位 v，仍用上述 $z_j,d_j$，并记

$$
\epsilon=v^\top Gv=\sum_{j=1}^{L}(v^\top u_j)^2.
$$

每个 $\lvert v^\top u_j\rvert\le\sqrt\epsilon$。由

$$
z_{j-1}=v-\sum_{i<j}d_iu_i,
$$

有

$$
d_j=v^\top u_j-\sum_{i<j}d_i\,u_i^\top u_j,
\qquad
\lvert d_j\rvert\le\sqrt\epsilon+\sum_{i<j}\lvert d_i\rvert.
$$

令 $D_j=\sum_{i=1}^{j}\lvert d_i\rvert$。则 $D_1\le\sqrt\epsilon$，且

$$
D_j\le2D_{j-1}+\sqrt\epsilon.
$$

归纳得到 $D_L\le(2^L-1)\sqrt\epsilon$。另一方面，

$$
v-\Phi v=\sum_{j=1}^{L}d_ju_j,
$$

因此

$$
\gamma
\le1-\lVert\Phi v\rVert
\le\lVert v-\Phi v\rVert
\le D_L
\le(2^L-1)\sqrt\epsilon.
$$

首个不等式用了 PE-5。于是

$$
v^\top Gv=\epsilon\ge\frac{\gamma^2}{(2^L-1)^2}.
$$

v 任意，故得到矩阵下界，且 L 与原假设相同，常数不依赖窗口起点。证明完毕。


</details>



<a name="rec-08-proof-3"></a>

<details>
<summary>完整说明：窗口维度、平均 Gram 与 AR 应用条件</summary>


若 $L<m$，L 个方向有非零公共正交补，投影积在该方向上是恒等，Gram 也在该方向上为零。因此全空间的 PE-3/PE-5 需要 $L\ge m$。无限维完整 RKHS 的有限窗口 Gram 也具有非零正交补；本节应用于有限维对象或指定的有限维子空间。

PE-3 推出 PE-2：把前 T 个位置分成 $\lfloor T/L\rfloor$ 个完整窗口和一个余段，余段 Gram 半正定，故

$$
S_T\succeq\lfloor T/L\rfloor\mu I_m,
\qquad
\liminf_T\lambda_{\min}(S_T/T)\ge\mu/L>0.
$$

用于 AR 参数恢复时，条件为：无噪精确可实现、与特征范数匹配的 source 归一化、步长 $1$ 的正交投影、目标参数对应所选有限维特征，以及实际轨道满足 PE。轨道条件还取决于初值，例如特殊初值可能只激励一条方向。


</details>



<a name="rec-09"></a>

### REC-09｜平均激励的局限与恢复的其他路径

#### 反例一：平均 Gram 正定，单遍投影仍有正误差

在二维中构造越来越慢的整圈旋转。第 k 块长度为

$$
N_k=8^k,
$$

块内方向依次为

$$
u=(\cos(2\pi j/N_k),\sin(2\pi j/N_k))^\top,
\qquad j=0,\ldots,N_k-1.
$$

这里采用抽象二维特征方向。


<a name="rec-09-proof-1"></a>

<details>
<summary>完整核对：平均下界、窗口退化与不恢复</summary>


对每个 $N>2$，整圈方向满足

$$
\sum_{j=0}^{N-1}u_ju_j^\top=\frac N2I_2.
$$

证明可用 $\cos^2\theta=(1+\cos2\theta)/2$、$\sin^2\theta=(1-\cos2\theta)/2$、$\sin\theta\cos\theta=\sin2\theta/2$，以及 N 次单位根的几何级数和为零。

若 T 落在第 k 块，先前完整块已经贡献

$$
S_T\succeq\frac12\sum_{j<k}N_j\,I_2.
$$

而 $T\le\sum_{j\le k}N_j$，故

$$
\liminf_T\lambda_{\min}(S_T/T)
\ge\lim_{k\to\infty}
\frac{\sum_{j<k}8^j}{2\sum_{j\le k}8^j}
=\frac1{16}>0.
$$

因此 PE-2 成立。

固定任意窗口长度 L。取足够大的 k，使该窗口完全落在第 k 块内。其 L 个方向只跨越宽度 $2\pi(L-1)/N_k$ 的小弧。取弧中点的法向 v，

$$
\lambda_{\min}(G_{t,L})
\le v^\top G_{t,L}v
\le L\sin^2\!\left(\frac{\pi(L-1)}{N_k}\right)
\longrightarrow0.
$$

故不存在统一 $\mu>0$，PE-3 失败，PE-5 也失败。

最后，取初始误差**明确为** $E_0=e_2^\top$，首方向为 $u_1=e_1$。将方向角连续展开，在每个完整块内及其通向下一块的边界，每个角增量为 $2\pi/N_k$。二维右乘投影公式给出

$$
\lVert E_t\rVert_2
=\prod_{s<t}\cos\delta_s,
\qquad
\sum_s\delta_s^2
=4\pi^2\sum_{k\ge1}8^{-k}
=\frac{4\pi^2}{7}.
$$

每个增量至多 $\pi/4$，且 $-\log\cos x\le x^2$ 在该区间成立，所以

$$
\lVert E_t\rVert_2\ge e^{-4\pi^2/7}>0.
$$

因此存在精确可实现投影问题，PE-2 成立却不恢复。若需要具体标签，可取 $W_g=e_2^\top,W_0=0,y_t=W_gu_t$，即可实现这个误差初值。

初始误差选择 $E_0=e_2^\top$ 给出这个存在反例；沿第一观测方向的初始误差则会被首个投影消去。


</details>


#### 反例二：长时间驻留后，累计投影仍然恢复

对 $k=2,3,\ldots$，第 k 块先重复 k 次 $e_1$，再重复 k 次

$$
u_k=\left(\frac{k-1}{k},\frac{\sqrt{2k-1}}{k}\right)^\top.
$$

该向量单位化，且 $e_1^\top u_k=(k-1)/k$。


<a name="rec-09-proof-2"></a>

<details>
<summary>完整核对：长驻留破坏 PE，累计投影仍归零</summary>


任意固定 L 都可放进某个长度至少 L 的全 $e_1$ 驻留段。在该窗口，

$$
G_{t,L}=Le_1e_1^\top,\qquad
\lambda_{\min}(G_{t,L})=0,\qquad
\lVert\Phi(t,L)\rVert_2=1.
$$

所以 PE-3、PE-5 失败。

由于同一方向的正交投影幂等，第 k 块的右乘矩阵为 $M_k=P_{e_1}P_{u_k}$。二维公式给出

$$
\lVert M_k\rVert_2=\lvert e_1^\top u_k\rvert=\frac{k-1}{k}.
$$

因此在第 K 块结束时，对任意初始误差，

$$
\lVert E\rVert_2
\le\lVert E_0\rVert_2\prod_{k=2}^{K}\frac{k-1}{k}
=\frac{\lVert E_0\rVert_2}{K}\longrightarrow0.
$$

块内每一步也不增大误差，故整个序列恢复，而不仅是块端点子列。

PE-2 也失败。在第 K 块结束时，$e_2$ 方向的累计 Gram 贡献为

$$
\sum_{k=2}^{K}k\,\frac{2k-1}{k^2}
=\sum_{k=2}^{K}(2-1/k)\le2K,
$$

总步数为 $\sum_{k=2}^{K}2k=K(K+1)-2$。故沿这些前缀，

$$
\lambda_{\min}(S_T/T)
\le\frac{e_2^\top S_Te_2}{T}
\le\frac{2K}{K(K+1)-2}\longrightarrow0.
$$

从而 PE-2 的正 liminf 也不成立。恢复成立而三种条件均失败，证明它们不是恢复的必要条件。


</details>


这两个构造确定了条件之间的关系：**PE-3 与 PE-5 等价，并为精确投影递推提供充分恢复条件；它们推出 PE-2。PE-2 对恢复不充分，三种 PE 条件也都不是恢复的必要条件。**


<a name="rec-10"></a>

### REC-10｜更强反向常数的研究接口

**PE 更强反向常数：conditional。** R04 P6 的研究接口是：对窗口单位方向构成的单位上三角 T，$T_{ij}=u_i^\top u_j$（$i<j$），若能建立

$$
\lVert T^{-1}\rVert_2\le2,
$$

则其现有结构恒等式可把反向界加强为

$$
\mu\ge\frac{2\gamma-\gamma^2}{4}.
$$

其中一般引理目前有数值支持，完整证明尚待补齐。REC-08 采用已经给出解析证明的常数；其余开放问题集中在页末记录。


<a name="page-detail-16"></a>

<details>
<summary>版本、开放问题、证明来源与审签记录</summary>


REC-01/02/03 来自具体 AR(2) 的解析轨迹、角乘积与误差夹逼；REC-04/05 采用从头周期或明确的 HS 极限条件；REC-06 保持候选状态；REC-07 的有限维反例有解析证明，CE-03 总缺口保持数值状态；REC-08/09 保留 R04 的定量证明与两个存在构造。材料经过 AI 推导与复核，人类最终审签及文献优先权统一见 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。

#### 坐标和版本修订

| 项目 | 本页采用的形式 |
|---|---|
| Fig.12 名称 | 项目内部的 source 算子误差例，对应 $x_0=3/10,x_1=1$；与原稿图号及残差 $9/7$ 的三周期例分别记录。 |
| 单位方向与维度 | $w=(1,-1)/\sqrt2$，$b_t=E_tw$；未单位化方向的量为 $\sqrt2b_t$。极限为 $\lambda w^\top\in\mathbb R^{1\times2}$，旧 $\lambda ww^\top$ 的维度有误。 |
| 下界与夹逼 | $364/(545\sqrt2)$ 是 $b_t$ 的锐下界、误差范数的非锐下界；采用已证明的 $11.4\,25^{-t}$。旧 $2.03\,25^{-t}$ 仍缺解析证明。 |
| 值域判据 | 使用 $\operatorname{ran}(W_g^*)\subseteq V$；$M$ 为秩 $d$ 的半正定矩阵。旧“rank $d$ ⇒ injective”及 $M\succ0$ 已修订。 |
| Fock 空间 | 采用对称 Fock 或特征闭张成。全张量中的反对称分量可对全部 $p^{\otimes m}$ 为零，旧全张量函数表示单射句已修订。 |
| 一次块坐标 | 采用欧氏 $R$ 坐标，$\phi_1(p)=Rp$，线性函数系数 $b$ 的表示为 $R^{-1}b$，配对为 $q(0)b^\top G^{-1}b$；原稿混用的 $G^{-1}b$、$y^\top Gz$ 和 $q(0)\lVert b\rVert^2$ 需按坐标统一。 |
| CE-03 | 一般点列的静态投影缺口 $1-1/e$ 有解析证明；约 $0.7071718$ 的总缺口为有限截断、有限时间输出，分母使用完整自核。 |
| 投影积与初值 | 行误差按时间右乘；慢转反例明确取 $E_0=e_2^\top$。在 $V^\perp$ 上每步及乘积均为恒等。 |
| PE 常数 | 前向采用 R04 的 $2L^2$；早期 $4L^2$ 仍是较松有效界。更强反向常数的引理按 REC-10 保持 conditional。 |

#### 仍待完成的研究接口

T1B 命题 6.1 的必要方向待补弱收敛论证；稠密、等分布共享几何轨迹的投影极限及含 Bessel 函数的缺口表达仍待整理验收。$\lambda$ 已有精确无穷乘积和可计算夹逼，其超越性与初等闭式不存在性未证，PSLQ 检查仅作数值探索。固定深度精确终止与真正下一状态读出的关系由 [07｜Attention 实现与深度](07_realization.md) 的条件性对齐问题继续处理。

物理参数 $B_Q$ 的数据可辨识性与完整 RKHS 表示算子 $W_g$ 的恢复分别表述；raw 的缩放目标接口见 [02｜目标与归一化](02_targets.md)。本页的在线序列对应固定点，有限层输出由 [07｜Attention 实现与深度](07_realization.md) 连接。

- [固定 SHA 的原稿 Main Results](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)；[companion geometry 附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。
- 具体 AR(2)：[R01 B｜算子恢复反例](../provenance/modules/operator-counterexample-r01.md)、[R04 T1C｜算子误差与固定深度](../provenance/modules/operator-depth-r04.md)；周期缺口与 D3：[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md)；PE：[R02 D｜PE 初始推导](../provenance/modules/persistent-excitation-r02.md)、[R04 T1A｜PE 与投影积](../provenance/modules/persistent-excitation-r04.md)；早期修订：[R03 A｜证明修正与边界](../provenance/modules/proof-repairs-r03.md)、[R02 C｜预算与尺度](../provenance/modules/prediction-budgets-r02.md)。
- [原稿及四轮全量材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal)；[R04 权威回传包](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)。数值沿用原有证书和报告，实验协议见 [08｜实验与后续研究](../experiments/README.md)。


</details>

---

← [05｜二阶共享几何](05_geometry.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [07｜Attention 实现与深度](07_realization.md) →
