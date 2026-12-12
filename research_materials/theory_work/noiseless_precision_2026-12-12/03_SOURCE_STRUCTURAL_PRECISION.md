# Source CKD：一般结构稳定性、终点前向误差与充分计算精度

更新：2026-12-12。本稿补齐“核与输入准备 → 实际运算 → 最终预测”的一般条件性证明。真实系统和标签无噪声；以下扰动全部来自有限精度的表示与计算。

**主要结论。** 对明确的严格过去覆写实现，在零初值、静态核和确定性行运算下，所有 $L\ge T-1$ 的计算结果都等于同一浮点前代结果。对这个结果可以直接证明

$$
\|\widehat v_T-v_T^*\|
\le \sqrt{\kappa_T}
\left[\sqrt{\frac2{1-2h}}(hA+\nu_{\rm abs})
+\sqrt{\frac{1+2h}{1-2h}}\,\nu_Y\right].
\tag{S0}
$$

$h$ 是准备与算术共同造成的归一化系数扰动；$\nu_Y$ 是已见标签的数值表示误差；$\nu_{\rm abs}$ 是下溢等绝对运算误差的总量；$A$ 是真实目标的有限能量范数。下面给出每项定义、完整证明和可直接选择的有效位数。

## 1. 对象和四种误差量

固定真实二阶系统

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad
z_t=(x_t,x_{t-1}),\qquad y_t=Bz_t,\quad B=[A_1\ A_2],\quad G\succ0.
$$

使用指数核 $K_{ts}=\exp(z_t^\top Gz_s)$，自核 $\kappa_t=K_{tt}$，以及 source 权重

$$
Q_{ts}=\mathbf1_{s\le t}\frac{K_{ts}}{\kappa_s},\qquad Q_{tt}=1.
$$

$Y$ 的前 $T-1$ 行是已见真实标签，最后一行为零占位。精确固定点 $V^*$ 满足

$$
QV^*=(Q-I)Y.
$$

预测第 $t$ 个位置只读取 $s<t$ 的标签。特别地，计算末槽不使用未知的 $y_T$。

令

$$
D=\operatorname{diag}(\kappa_t^{-1/2}),\quad
R_{ts}=\frac{K_{ts}}{\sqrt{\kappa_t\kappa_s}},\quad
H=DQD^{-1}=\operatorname{tril}R,\quad N=H-I,\quad U=DY.
$$

$R$ 是对称半正定矩阵，$R_{tt}=1$，并且

$$
R_{ts}=\exp\left(-\tfrac12\|G^{1/2}(z_t-z_s)\|^2\right)\in(0,1].
$$

本文中值数组使用 Frobenius 范数；时间系数矩阵使用诱导 $2$ 范数。$D$ 只用于分析，无需在算法中计算。

真实标签由同一个有限 HS 算子实现：

$$
W_g=BG^{-1/2}\pi_1,\qquad
A=\|W_g\|_{\rm HS}=\sqrt{\operatorname{tr}(BG^{-1}B^\top)}.
$$

设 $P_{<T}=\operatorname{diag}(1,\ldots,1,0)$。已有 source 能量恒等式给出

$$
w=P_{<T}(U-DV^*),\qquad
\boxed{\|w\|_F^2=\sum_{s<T}\frac{\|y_s-v_s^*\|^2}{\kappa_s}\le A^2.}
\tag{S1}
$$

这里明确只取前 $T-1$ 个真实残差。零占位的末槽不进入能量预算。

最终实际预测分成

$$
\|\widehat v_T-y_T\|
\le \underbrace{\|v_T^*-y_T\|}_{\mathcal E_{\rm learn}(T)}
+\underbrace{\|\widehat v_T-v_T^*\|}_{\mathcal E_{\rm num}}.
\tag{S2}
$$

本稿控制第二项。对 $L<T-1$ 的输出，另用 [一般传播定理](01_GENERAL_PROPAGATION.md) 加上有限层求解误差。

## 2. 因果 Gram 结构：固定点的普遍条件界

### 引理 S1

令 $J=H^{-1}$、$F=I-J$，则

$$
\boxed{\|J\|_2\le2,\quad \|F\|_2\le1,\quad
\|e_t^\top J\|_2\le\sqrt2,\quad \|e_t^\top F\|_2\le1.}
\tag{S3}
$$

**证明。** 由三角截取及单位对角，

$$
H+H^\top=I+R\succeq I.
$$

左右乘 $J,J^\top$ 得

$$
J+J^\top=JJ^\top+JRJ^\top.
$$

因此

$$
FF^\top=I-JRJ^\top\preceq I,
$$

所以 $\|F\|_2\le1$，再由 $J=I-F$ 得 $\|J\|_2\le2$。由于 $J$ 的对角为 $1$，取上述恒等式的第 $t$ 个对角元素得

$$
2=\|e_t^\top J\|_2^2+(JRJ^\top)_{tt}\ge\|e_t^\top J\|_2^2.
$$

$F$ 严格下三角，其行平方范数等于对应 $J$ 行平方范数减 $1$，得到最后一个界。证毕。

由此，$DV^*=FU$，所以固定核下标签到预测的归一化映射是收缩。任意近似解的归一化方程残差

$$
b=HD\widehat V-NU
$$

还给出后验输出界

$$
\boxed{\|\widehat v_T-v_T^*\|\le\sqrt{2\kappa_T}\,\|b\|_F.}
\tag{S4}
$$

这些结论适用于任意有限的半正定核 Gram 矩阵和正自核，不需要 Gram 矩阵严格正定。

## 3. 允许逐输出坐标不同的有效系数

浮点运算在不同输出坐标会发生不同的舍入。以下定理直接保留这一点。

对第 $i$ 个输出坐标，设计算结果精确满足

$$
(H+E_i)\widehat X_i=(N+E_i)(U_i+e_i)+\xi_i,
\qquad \widehat X=D\widehat V.
\tag{S5}
$$

假设每个 $E_i$ 严格下三角，并有共同上界

$$
\|E_i\|_2\le h<\tfrac12,\qquad
\sum_i\|e_i\|_2^2\le\nu_Y^2,\quad (e_i)_T=0,\qquad
\sum_i\|\xi_i\|_2^2\le\nu_{\rm abs}^2.
$$

### 定理 S2：一般终点前向误差

在以上条件下，式 (S0) 成立。特别地，$h\le1/4$ 时有

$$
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}\left(2hA+\sqrt3\,\nu_Y+2\nu_{\rm abs}\right).}
\tag{S6}
$$

**证明。** 记 $J_i=(H+E_i)^{-1}$，$\alpha=1-2h>0$。有

$$
(H+E_i)+(H+E_i)^\top\succeq\alpha I.
$$

所以

$$
J_i+J_i^\top\succeq\alpha J_iJ_i^\top.
$$

$J_i$ 仍为单位下三角矩阵，取对角元素给

$$
\|e_T^\top J_i\|_2\le\sqrt{2/\alpha},\qquad
\|e_T^\top(I-J_i)\|_2\le\sqrt{2/\alpha-1}.
\tag{S7}
$$

将理想和受扰方程相减，有精确恒等式

$$
\widehat X_i-X_i^*
=J_iE_iw_i+(I-J_i)e_i+J_i\xi_i.
\tag{S8}
$$

这里 $E_i(U_i-X_i^*)=E_iw_i$，因为 $E_i$ 最后一列为零。对每一项先取末行，再对输出坐标取 Euclidean 范数，应用 Minkowski 不等式：

$$
\left(\sum_i|e_T^\top J_iE_iw_i|^2\right)^{1/2}
\le\sqrt{2/\alpha}\,h\left(\sum_i\|w_i\|^2\right)^{1/2}
\le\sqrt{2/\alpha}\,hA.
$$

其余两项分别至多 $\sqrt{2/\alpha-1}\nu_Y$ 与 $\sqrt{2/\alpha}\nu_{\rm abs}$。最后乘物理读出尺度 $\sqrt{\kappa_T}$，即得 (S0)。(S6) 使用 $\alpha\ge1/2$。证毕。

**用途。** $E_i$ 可以同时包含输入字段、核计算和最终行运算误差。有效矩阵不必仍然是一个精确 Gram 矩阵；原理想核的 Gram 结构和扰动半径已经足够。

## 4. 从输入、度量和指数例程得到核误差

令 $\|G^{1/2}z_t\|\le R_0$，准备误差满足

$$
\|G^{1/2}(\bar z_t-z_t)\|\le h_x,\qquad
\|G^{-1/2}(\bar G-G)G^{-1/2}\|_2\le h_G.
$$

将 source logit 写成 $a_{ts}=(z_t-z_s)^\top Gz_s$。逐项展开输入和度量的改变，得到

$$
|\bar a_{ts}^{\rm geom}-a_{ts}|
\le4R_0h_x+2h_x^2+2h_G(R_0+h_x)^2.
\tag{S9}
$$

具体地，令 $w_t=G^{1/2}z_t$、$e_t=G^{1/2}(\bar z_t-z_t)$、$F_G=G^{-1/2}(\bar G-G)G^{-1/2}$，差值为

$$
(e_t-e_s)^\top w_s+(w_t-w_s)^\top e_s
+(e_t-e_s)^\top e_s
+(w_t-w_s+e_t-e_s)^\top F_G(w_s+e_s).
$$

分别用 Cauchy–Schwarz 即得 (S9)。

加上 logit 运算的绝对误差 $\beta_{\rm ar}$，令

$$
\beta=4R_0h_x+2h_x^2+2h_G(R_0+h_x)^2+\beta_{\rm ar}.
$$

若指数求值及存储的相对误差至多 $u_{\exp}$，则

$$
\boxed{\left|\frac{\bar q_{ts}}{q_{ts}}-1\right|\le\rho_q,
\qquad \rho_q=e^\beta(1+u_{\exp})-1.}
\tag{S10}
$$

单位对角直接赋值为 $1$。对实际 prepared-token 字段 $a_{ts}=q_t^\top k_s-c_s$，也可以使用

$$
|\Delta a_{ts}|\le\|\Delta q_t\|\|k_s\|+\|q_t\|\|\Delta k_s\|
+\|\Delta q_t\|\|\Delta k_s\|+|\Delta c_s|+\beta_{\rm ar}
$$

作为同一个 $\beta$ 接口。

指数核还给出完全显式的尺度范围：

$$
1\le\kappa_t\le e^{R_0^2},\qquad
e^{-2R_0^2}\le q_{ts}\le e^{R_0^2/4}.
\tag{S11}
$$

上界由 $a_{ts}=\|w_t\|^2/4-\|w_s-w_t/2\|^2$ 得到。

## 5. 实际浮点行公式和有效系数

固定 $u=2^{-p}$，定义 $\gamma_m=mu/(1-mu)$。先准备静态 $\bar q,\bar Y$，然后按固定来源顺序计算

$$
\widehat d_s=\operatorname{fl}(\bar y_s-\widehat v_s),\qquad
\widehat v_t=\operatorname{seqsum}_{s<t}\operatorname{fl}(\bar q_{ts}\widehat d_s).
\tag{S12}
$$

空和精确为零。每个基本运算允许

$$
\operatorname{fl}(a\circ b)=(a\circ b)(1+\delta)+\eta,
\qquad |\delta|\le u,\quad |\eta|\le\lambda.
\tag{S13}
$$

$\lambda=0$ 对应纯相对误差模型；$\lambda>0$ 可以覆盖渐进下溢。

### 引理 S3：实际行计算的精确表示

令 $m=T+1$、$mu<1$。对每个输出坐标，展开顺序求和后，存在严格下三角的有效过去系数，使

$$
\widehat v_{t,i}=\sum_{s<t}\bar q_{ts}(1+\theta_{ts,i})
(\bar y_{s,i}-\widehat v_{s,i})+\xi^{\rm phys}_{t,i},
\qquad |\theta_{ts,i}|\le\gamma_m.
\tag{S14}
$$

**证明。** 每个真实差值在最终和中的乘性系数，是它经历的差值、乘法及后续加法的 $1+\delta$ 之积。路径至多 $T+1$ 次舍入。对任意 $j\le m$，乘积展开给

$$
\left|\prod_{k=1}^j(1+\delta_k)-1\right|
\le(1+u)^j-1\le\frac{ju}{1-ju}\le\gamma_m.
$$

绝对误差项另按它的后续系数展开。第 $t$ 行每坐标有

$$
|\xi^{\rm phys}_{t,i}|
\le\lambda(1+\gamma_m)\left[\sum_{s<t}|\bar q_{ts}|+2(t-1)\right].
\tag{S15}
$$

差值误差后续乘 $\bar q_{ts}$；乘法与加法误差数量至多 $2(t-1)$；所有后续乘性路径由 $1+\gamma_m$ 控制。这就得到 (S14)–(S15)。证毕。

合并准备和算术的相对系数误差，设

$$
\tau=(1+\rho_q)(1+\gamma_m)-1,\qquad
b_T\ge\||N|\|_2,\qquad h=\tau b_T.
\tag{S16}
$$

可以直接取

$$
\boxed{b_T=\sqrt{T(T-1)/2}.}
\tag{S17}
$$

因为 $|E_i|\le\tau|N|$，所以 $\|E_i\|_2\le h$。指数核 $N$ 非负；式 (S16) 的绝对值写法也适用于其他有符号 Gram 核。

令 $\kappa_{\min}=\min_t\kappa_t$。归一化 (S15) 后有

$$
\boxed{\nu_{\rm abs}\le
\lambda(1+\gamma_m)(3+\rho_q)
\sqrt{\frac d{\kappa_{\min}}\frac{T(T-1)(2T-1)}6}.}
\tag{S18}
$$

这里使用 $\kappa_t^{-1/2}\bar q_{ts}\le(1+\rho_q)\kappa_s^{-1/2}R_{ts}$。标签数值误差是

$$
\nu_Y=\|D(\bar Y-Y)\|_F.
$$

字段按相对误差 $u$ 存储时 $\nu_Y\le u\|U\|_F$；允许标签下溢时可再加 $\lambda\sqrt{d(T-1)/\kappa_{\min}}$。

至此，(S12) 的实际结果满足定理 S2 的全部代数条件，且每个误差半径都已从实际运算得到。

## 6. 为什么同步层在 $T-1$ 层后适用同一个终点定理

同步 source 层使用同一行公式 (S12)，每层读取上一层全部位置的快照，零初始化，静态权重和标签始终复用。

第一行始终为精确零。假设第 $s$ 行从层 $s-1$ 起稳定。第 $t$ 行只读 $s<t$ 的行，因此在层 $t-2$ 时它需要的输入已经全部稳定；层 $t-1$ 及以后计算完全相同的确定性函数，输出相同。逐行归纳即得

$$
\boxed{L\ge T-1\quad\Longrightarrow\quad
\widehat V^L=\widehat V^{\rm forward}.}
\tag{S19}
$$

下溢保持确定性时，结论仍成立。所有中间运算的有限范围条件见第 8 节。故 (S0)、(S6) 对这些同步层的全部深度尾成立。

这条结果对应把 source 的单位对角自项在代数上消去后的覆写实现。保留旧自槽相减的双头实现，使用 [01](01_GENERAL_PROPAGATION.md) 的逐层缺陷传播，以及 [02](02_roundoff_and_range.md) 的状态反馈闭合接口。

## 7. 明确的目标精度和有效位数

### 7.1 准备误差可单独给定时

设分配给数值计算的容差为 $\varepsilon_{\rm num}>0$。一个直接充分条件为

$$
h\le h_0:=\min\left\{\frac14,\frac{\varepsilon_{\rm num}}{6\sqrt{\kappa_{\max}}A}\right\},\quad
\nu_Y\le\frac{\varepsilon_{\rm num}}{3\sqrt{3\kappa_{\max}}},\quad
\nu_{\rm abs}\le\frac{\varepsilon_{\rm num}}{6\sqrt{\kappa_{\max}}}.
\tag{S20}
$$

为满足 $h\le h_0$，可先取

$$
\rho_q\le\frac{h_0}{2b_T},\quad
g_0=\frac{h_0}{2b_T(1+\rho_q)},\quad
u\le\frac{g_0}{(T+1)(1+g_0)}.
$$

因此

$$
\boxed{p\ge\left\lceil\log_2\frac{(T+1)(1+g_0)}{g_0}\right\rceil}
\tag{S21}
$$

是明确的充分有效位数。$A=0$ 时删除含 $1/A$ 的限制；$T=1$ 时算法直接输出零，无过去求和。

### 7.2 所有字段和算术使用同一精度时

[02 第 3 节](02_roundoff_and_range.md) 已逐项证明下列准备接口。设拼接维度 $m_z=2d$，

$$
B_z=\max_t\|z_t\|_\infty,\quad G_1=\sum_{i,j}|G_{ij}|,
\quad H_{\rm sc}=2B_z^2G_1,\quad n_{\rm sc}=2m_z+4.
$$

若指数例程相对误差至多 $c_{\exp}u$，且

$$
u\le\min\{(2n_{\rm sc})^{-1},(4H_{\rm sc}n_{\rm sc})^{-1},(2c_{\exp})^{-1}\},
$$

则 $\rho_q\le C_qu$；零分母对应的限制删除。其中

$$
C_q=4H_{\rm sc}n_{\rm sc}+2c_{\exp}.
$$

令

$$
C_s=C_q+4(T+1),\quad
\Xi_s=2A b_TC_s+\sqrt3\|U\|_F,
$$

$$
K_s=\max\{2,\,2n_{\rm sc},\,4H_{\rm sc}n_{\rm sc},\,2c_{\exp},\,
C_q,\,2(T+1),\,4b_TC_s\}.
$$

当 $u\le1/K_s$ 时，$\rho_q\le1$、$\gamma_{T+1}\le2(T+1)u$、$h\le b_TC_su\le1/4$，因此

$$
\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}\,[\Xi_su+2\nu_{\rm abs}].
\tag{S22}
$$

先给相对误差一半数值预算，则明确充分选择为

$$
\boxed{p\ge\left\lceil\log_2\max\left\{K_s,
\frac{2\sqrt{\kappa_{\max}}\Xi_s}{\varepsilon_{\rm num}}\right\}\right\rceil,\qquad
\nu_{\rm abs}\le\frac{\varepsilon_{\rm num}}{4\sqrt{\kappa_{\max}}}.}
\tag{S23}
$$

字段下溢允许存在时，将它对 $\nu_Y$ 的附加项也分配进预算。若纯相对模型成立，$\nu_{\rm abs}=0$。

对固定的维度、核尺度、准备常数和 $A>0$，$b_T=O(T)$、$C_s=O(T)$，而 $\|U\|_F\le A\sqrt{T-1}$。在非平凡精度区间，一个充分量级为

$$
\boxed{u=O\left(\frac{\varepsilon_{\rm num}}{\sqrt{\kappa_{\max}}A\,T^2}\right),\qquad
p=2\log_2T+\log_2\frac{\sqrt{\kappa_{\max}}A}{\varepsilon_{\rm num}}+O(1).}
\tag{S24}
$$

这是固定尺度下的充分精度量级。精确的可用数值由 (S23) 给出，常数的尺度依赖保留在 $K_s,\Xi_s$ 中。

全部准备运算也可能下溢时，使用 [06 第 5.2 节](06_PREPARATION_AND_UNDERFLOW.md) 的完整闭式 p 选择；输入存储、核分数、exp 和层计算的绝对误差均已计入。

## 8. 有效位数、下溢底线和上溢范围共同构成计算条件

### 8.1 下溢

将 (S18) 代入 (S20) 或 (S23)，便得到每次运算绝对误差 $\lambda$ 的充分上界。对于最小 normal 指数为 $e_{\min}$ 的二进制渐进下溢格式，可使用 $\lambda=2^{e_{\min}-p}$。因此给定要求 $\lambda\le\lambda_{\rm req}$ 时，取

$$
e_{\min}\le\lfloor p+\log_2\lambda_{\rm req}\rfloor
$$

即足够。核、分母和指数例程的准备误差已包含在 $\rho_q$；其范围和实际误差合同也一并满足。

### 8.2 直接前代的中间幅值

每个已完成的过去前缀适用同样的扰动分析。记

$$
B_{\rm res}=\frac{A+2\nu_Y+2\nu_{\rm abs}}{1-2h}.
$$

则计算后过去残差的归一化范数至多 $B_{\rm res}$。证明来自
$\widehat r-r=J_i(e_i-E_i r_i-\xi_i)$ 及 $\|J_i\|\le2/(1-2h)$，逐坐标合并即可。

计算出的差值向量满足

$$
\|D\widehat d\|_F\le (1+u)B_{\rm res}+\lambda\sqrt{dT/\kappa_{\min}}.
$$

因此每一行、每一个输出坐标的全部未舍入乘积绝对值之和至多

$$
\sqrt{\kappa_{\max}}(1+\rho_q)\sqrt T
\left[(1+u)B_{\rm res}+\lambda\sqrt{dT/\kappa_{\min}}\right].
$$

将这个上界记为 $P_t$。逐项展开乘法和加法的绝对误差，所有部分和都由 $(1+\gamma_{T+1})P_t+2T(1+\gamma_{T+1})\lambda$ 控制。下面公式的四倍余量吸收这两类绝对项：其中 $P_t$ 所用的共同上界本身已经至少包含 $T\lambda$。一个同时覆盖标签、输出、差值、乘积与部分和的保守最大幅值是

$$
M_{\rm fwd}=4\sqrt{\kappa_{\max}}\left[\|U\|_F+\nu_Y+B_{\rm res}
+(1+\gamma_{T+1})(1+\rho_q)\sqrt T
\left((1+u)B_{\rm res}+\lambda\sqrt{dT/\kappa_{\min}}\right)\right]+4T\lambda.
\tag{S25}
$$

要求可表示最大有限数大于 $M_{\rm fwd}$，再覆盖已声明的输入和核准备范围，即排除了这一计算路径的溢出。可用“首次可能溢出之前”的有限前缀作归纳，(S25) 在该前缀上已给出界，因而无需循环假设。

### 8.3 同步层的暂态范围

同步层在稳定化前使用不同的因果路径。对全部层使用 [02 第 8.2 节](02_roundoff_and_range.md) 已证明的范围：令 $q_*=\max_{s<t}q_{ts}$、$Y_b=\|\bar Y\|_{\max}$，在 $\rho_q,\gamma_T\le1$ 时取

$$
d_{\rm uf}=4\lambda[(T-1)q_*+T],\qquad
M_{\rm sync}=16(1+Tq_*)(Y_b+d_{\rm uf}+\lambda)(1+4q_*)^{T-1}.
\tag{S26}
$$

可表示最大有限数大于 $M_{\rm sync}$，即可覆盖全部暂态行运算。它的二进制最大指数随 $T$ 至多线性增长；终点所需有效位数由 (S23) 控制。直接前代 (S25) 给出更小的多项式范围。

## 9. 接回无噪收敛与论文叙述

给定总容差 $\varepsilon$，先使用适用的无噪学习结果保证
$\mathcal E_{\rm learn}(T)\le\varepsilon_{\rm learn}$，再按本稿保证数值误差至多 $\varepsilon_{\rm num}$，两者之和不超过 $\varepsilon$。source 同步覆写取 $L\ge T-1$，有限层求解误差为零；前代直接求出同一个精确算术固定点的有限精度近似。

对有界轨迹上的指数核，已有 L1 保证 $\mathcal E_{\rm learn}(T)\to0$。若按本稿选择数值预算 $\varepsilon_{\rm num}(T)\to0$、层数和精度，则实际计算预测同样趋于真实标签。指定某个有限 $T$ 的总误差时，使用适用的逐末槽学习误差界；平均平方预算仍按平均误差对象使用。

**论文中的作用：** 无噪预测理论现在可以接上一个完整的有限精度计算环节：输入字段和核尺度给准备误差；因果 Gram 结构控制固定点敏感度；明确的行算术给有效系数扰动；最后由目标容差确定有效位数和数值范围。

## 来源与证明关系

- [定义、物理目标与在线预算](../2026-11-30/01_definitions_and_baseline.md)：沿用固定对象和 source 能量恒等式。
- [既有有限精度稿](../2026-11-30/03_finite_precision.md)：沿用严格过去覆写、静态字段和同步终止的计算路径。
- [一般传播定理](01_GENERAL_PROPAGATION.md)：任意有限层和任意局部缺陷。
- [舍入与范围](02_roundoff_and_range.md)：准备的 $2m_z+4$ 运算计数、matched-row 以及另一种直接残差闭合证明。
- [推导复核](05_PROOF_REVIEW.md)：本轮逐式推导和交叉审读的具体结论。
