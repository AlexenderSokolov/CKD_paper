# 第三部分｜有限计算、误差传播与计算精度

```mermaid
flowchart TD
  N0["同一固定前缀"]
  N1["Gram 与层传播"]
  N2["指定算术图"]
  N3["误差反馈闭合"]
  N4["深度、位数、数值范围"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
  N3 --> N4
```


## C0. 目标、对象和统一记号

**目标：把每一步计算误差变成实际末槽的输出误差界，再反解层数、有效位数和指数范围。**

真实系统和标签保持无噪。对同一个前缀定义

$$
\mathcal E_{\rm learn}(T)=\|v_T^*-y_T\|,\quad
\mathcal E_{\rm depth}(T,L)=\|v_T^L-v_T^*\|,\quad
\mathcal E_{\rm num}(T,L,p)=\|\widehat v_T^L-v_T^L\|.
$$

于是

$$
\boxed{\|\widehat v_T^L-y_T\|
\le\mathcal E_{\rm learn}(T)+\mathcal E_{\rm depth}(T,L)+\mathcal E_{\rm num}(T,L,p).}
\tag{C.1}
$$

三项均在**相同前缀、相同实际末槽、相同物理输出单位**下定义。source 严格过去覆写进入稳定深度尾后，可把后两项合为相对固定点的数值误差。

```mermaid
flowchart TD
  A["系统、核、前缀与已见标签"] --> B["精确固定点"]
  B --> C["有限层求解"]
  C --> D["有限精度输出"]
  E["L1–L4 的信息条件"] --> B
  F["传播定理与层数"] --> C
  G["字段、运算和数制条件"] --> D
  B --> H["真实末槽总误差"]
  C --> H
  D --> H
```

统一记号：

$$
K_T=[K(z_t,z_s)]_{t,s\le T},\quad
D_{\kappa,T}=\operatorname{diag}(\sqrt{\kappa_t}),\quad
\Gamma_T=D_{\kappa,T}^{-1}K_TD_{\kappa,T}^{-1},\quad
H_T=\operatorname{tril}(\Gamma_T),
$$

$$
\mathsf Q_T=\operatorname{tril}(K_T)\operatorname{diag}(\kappa_t)^{-1}
=D_{\kappa,T}H_TD_{\kappa,T}^{-1},\qquad N_T=H_T-I.
$$

$N_T$ 是带下标的严格下三角矩阵；无下标 $N$ 始终为新标签数。定义

$$
\|X\|_\kappa=\|D_{\kappa,T}^{-1}X\|_F,\quad
U=D_{\kappa,T}^{-1}Y,\quad X^\ell=D_{\kappa,T}^{-1}V^\ell.
$$

$Y_s=y_s$ 对 $s<T$，$Y_T=0$ 为计算占位。真实残差预算只对 $s<T$ 使用。归一化只用于分析；物理输出界最后乘回 $\sqrt{\kappa_T}$。

以下采用已知尺度界 $0<\kappa_-\le\min_{t\le T}\kappa_t$、$\kappa_+\ge\max_{t\le T}\kappa_t$；固定前缀时可直接取最小值和最大值。白化矩阵为 $R=G^{1/2}$，白化状态为 $w_t=Rz_t$。

本部分来源为固定提交的精度专题 [数值专题00–06](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_precision_2026-12-12/00_README.md)。原文的重名符号在此按用途更名。$A_g=\|W_g\|_{\rm HS}=\sqrt{a_0}$ 专指目标规模；$C$ 保留给物理伴随矩阵。

## C1. 因果 Gram 结构与固定点稳定性

### 命题 NUM-01：逆范数、预测映射与末行证书

若 $K_T$ 对称半正定且 $\kappa_t>0$，则

$$
H_T+H_T^*=I+\Gamma_T\succeq I,
$$

$$
\boxed{\|H_T^{-1}\|_2\le2,\quad
\|I-H_T^{-1}\|_2\le1,\quad
\|e_t^*H_T^{-1}\|_2\le\sqrt2.}
\tag{C.2}
$$

允许 Gram 矩阵奇异；本命题亦允许核值有符号。

**证明。** 对任意 $x$，

$$
2\operatorname{Re}\langle H_Tx,x\rangle
=\|x\|^2+\langle\Gamma_Tx,x\rangle\ge\|x\|^2.
$$

Cauchy–Schwarz 给 $\|H_Tx\|\ge\|x\|/2$。令 $J_T=H_T^{-1}$、$F_T=I-J_T$，则

$$
I-F_TF_T^*=J_T\Gamma_TJ_T^*\succeq0.
$$

因此 $\|F_T\|\le1$。$J_T$ 为单位下三角，$F_T$ 严格下三角，同一行的单位对角与严格过去部分正交，故

$$
\|e_t^*J_T\|^2=1+\|e_t^*F_T\|^2\le2.
$$

证毕。

source 的精确固定点满足下式；若全部行分母 $Z_t\ne0$，matched row(source) 也有同一固定点。C3 的正核假设保证这一分母条件。

$$
H_TX^*=(H_T-I)U,\quad X^*=F_TU,\quad
\boxed{\|V^*\|_\kappa\le\|Y\|_\kappa.}
\tag{C.3}
$$

给定任意近似输出 $\widehat V$，定义归一化三角残差

$$
b=H_TD_{\kappa,T}^{-1}\widehat V-(H_T-I)U.
$$

由 $D_{\kappa,T}^{-1}(\widehat V-V^*)=J_Tb$ 得

$$
\boxed{\|\widehat v_T-v_T^*\|\le\sqrt{2\kappa_T}\|b\|_F.}
\tag{C.4}
$$

若残差本身用浮点计算，把其认证误差加进 $\|b\|$ 的上界。同一核下，已见标签的归一化变化经过固定点预测映射至多保持原幅度。

## C2. 任意逐层缺陷的传播

在同一个旧状态上比较实际层映射和理想层映射，把全部差异记为 $\delta_\ell$。它可包含字段、核、分母、权重和本层算术误差，也可依赖当前计算状态。令 $d^\ell=\widehat V^\ell-V^\ell$，用波浪号表示左乘 $D_{\kappa,T}^{-1}$。逐层代入给

$$
\widetilde d^{\ell+1}
=\widetilde{\mathsf M}_T\widetilde d^\ell+\widetilde\delta_\ell,
$$

$$
\boxed{\widetilde d^L=\widetilde{\mathsf M}_T^L\widetilde d^0
+\sum_{\ell=0}^{L-1}\widetilde{\mathsf M}_T^{L-1-\ell}\widetilde\delta_\ell.}
\tag{C.5}
$$

无需误差独立、零均值或符号随机。

### 命题 NUM-02：source 的有限路径界

source 单位步长有 $\widetilde{\mathsf M}_T=-N_T$。设
$\varrho=\max_{s<t}|(\Gamma_T)_{ts}|\le1$；$T=1$ 时取 $\varrho=0$。对 $0\le k<T$，其中 $k=0$ 的右侧约定为 $1$，

$$
\|\widetilde{\mathsf M}_T^k\|_2
\le\varrho^k\binom{T-1}{k},\qquad
\widetilde{\mathsf M}_T^T=0.
\tag{C.6}
$$

**证明。** 矩阵幂的各项对应长度 $k$ 的严格因果路径。每条路径乘积至多 $\varrho^k$，每一行及每一列的路径数至多 $\binom{T-1}{k}$。使用
$\|M\|_2\le\sqrt{\|M\|_1\|M\|_\infty}$。

零初值且 $\|\delta_\ell\|_\kappa\le\delta$ 时，

$$
\|d_T^L\|\le\sqrt{\kappa_T}\,\mathfrak G^{\rm src}_{T,L}\delta,\quad
\mathfrak G^{\rm src}_{T,L}
=\sum_{k=0}^{\min(L-1,T-1)}\varrho^k\binom{T-1}{k}
\le(1+\varrho)^{T-1}.
\tag{C.7}
$$

$L=0$ 时该空和定义为 $0$。这是任意缺陷的通用界。确定性严格过去覆写还能使用 C6 的更强终点结构。

## C3. matched row(source) 的全深度传播

本节另假设全部核值严格为正。令

$$
Z_t=\sum_{s\le t}(\mathsf Q_T)_{ts}\ge1,\quad
D_{Z,T}=\operatorname{diag}(Z_t),\quad Z_*=\max_tZ_t,
$$

$$
\mathsf A_T=D_{Z,T}^{-1}\mathsf Q_T,\quad
\widetilde{\mathsf M}_T=I-D_{Z,T}^{-1}H_T.
$$

正头、负头采用共同分母；单位质量边界槽与负头对角匹配。定义

$$
\mathfrak r_T=1+\frac1{4Z_*},\quad \beta_T=\frac{\mathfrak r_T}{1+\mathfrak r_T},\quad
\mathfrak P_T=\prod_{j=2}^{T-1}(1-\beta_T/Z_j)^{-1},
$$

$$
c_T^{\rm out}=\frac{20}{9}\mathfrak P_T
\left(\sum_{s=1}^TZ_s^2\right)^{1/2},\qquad
c_T^{\rm state}=\sqrt T\,c_T^{\rm out}.
\tag{C.8}
$$

空积为 $1$；$T=1$ 时实际输出恒为零。

### 定理 NUM-03：全部矩阵幂与累计增益

对所有 $k\ge0$，

$$
\boxed{\|e_T^*\widetilde{\mathsf M}_T^k\|_2
\le c_T^{\rm out}\mathfrak r_T^{-k},\quad
\|\widetilde{\mathsf M}_T^k\|_2
\le c_T^{\rm state}\mathfrak r_T^{-k}.}
\tag{C.9}
$$

全深度累计增益为

$$
\mathfrak G_T=c_T^{\rm state}(4Z_*+1),\quad
\mathfrak G_T^{\rm out}=c_T^{\rm out}(4Z_*+1).
\tag{C.10}
$$

任意局部缺陷满足

$$
\|d_T^L\|\le\sqrt{\kappa_T}c_T^{\rm out}
\left[\mathfrak r_T^{-L}\|d^0\|_\kappa+
\sum_{\ell=0}^{L-1}\mathfrak r_T^{-(L-1-\ell)}\|\delta_\ell\|_\kappa\right].
\tag{C.11}
$$

零初值、每层缺陷至多 $\delta$ 时，

$$
\boxed{\|d_T^L\|\le
\sqrt{\kappa_T}\mathfrak G_T^{\rm out}(1-\mathfrak r_T^{-L})\delta.}
\tag{C.12}
$$

**证明。** 令 $\mu_t=1-1/Z_t$，在 $|w|=\mathfrak r_T$ 上研究
$\mathscr R(w)=(I-w\widetilde{\mathsf M}_T)^{-1}$。有
$\mathfrak r_T^2\mu_t<1$，且

$$
d_t(w)=1-\mu_tw,\quad |d_t(w)|^{-1}\le4Z_t/3.
$$

定义

$$
p_t(w)=\frac{w}{Z_td_t(w)},\qquad
a_t(w)=1-p_t(w)=\frac{1-w}{d_t(w)}.
$$

代入 $w=\mathfrak r_Te^{i\theta}$、$x=\cos\theta$，直接求导：

$$
\frac{d}{dx}|a_t(w)|^2
=-\frac{2\mathfrak r_T(1-\mu_t)(1-\mathfrak r_T^2\mu_t)}
{(1+\mathfrak r_T^2\mu_t^2-2\mathfrak r_T\mu_tx)^2}\le0.
$$

故最大值位于 $w=-\mathfrak r_T$，等于 $(1-\beta_T/Z_t)^{-1}$。取单位特征 $f_t$ 使 $(\Gamma_T)_{ts}=f_t^*f_s$。解 resolvent 方程，令 $u_{t-1}=\sum_{s<t}f_sx_s$，得到精确递推

$$
u_t=(I-p_t(w)f_tf_t^*)u_{t-1}+\frac{b_t}{d_t(w)}f_t.
$$

正交投影给 $\|I-p_tf_tf_t^*\|\le\max\{1,|1-p_t|\}$。逐项展开：

$$
|\mathscr R(w)_{ts}|
\le\frac{\mathfrak r_T}{Z_t|d_t(w)||d_s(w)|}
\prod_{j=s+1}^{t-1}(1-\beta_T/Z_j)^{-1}
\le\frac{20}{9}\mathfrak P_TZ_s.
$$

最后一行的 Euclidean 范数给 $c_T^{\rm out}$，全部三角元素的 Frobenius 范数给 $c_T^{\rm state}$。resolvent 在该闭圆盘附近解析，Cauchy 系数公式给 (C.9)。代入 (C.5)，使用
$\sum_{k=0}^{L-1}\mathfrak r_T^{-k}=(4Z_*+1)(1-\mathfrak r_T^{-L})$，得到其余结论。[C-SRC-01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_precision_2026-12-12/01_GENERAL_PROPAGATION.md) 保存全部行列项及更紧的全矩阵常数。

## C4. 核尺度、有限深度及既有精细轨道界

设 $0<q_-\le(\mathsf Q_T)_{ts}\le q_+$ 对所有 $s\le t\le T$ 成立，且 $q_-\le1\le q_+$。则

$$
1+(t-1)q_-\le Z_t\le q_+t,\quad
\mathfrak P_T\le
\left[1+\frac94(T-2)_+q_-\right]^{5/(9q_-)}.
\tag{C.13}
$$

**证明。** 对乘积取对数，用 $\log(1+x)\le x$ 及递减函数的积分比较：

$$
\log\mathfrak P_T\le
\beta_T\sum_{k=1}^{T-2}\frac1{1-\beta_T+kq_-}
\le\frac{\beta_T}{q_-}
\log\left(1+\frac{(T-2)q_-}{1-\beta_T}\right),
$$

再用 $\beta_T\le5/9$。结合
$\sum Z_s^2\le q_+^2T(T+1)(2T+1)/6$，传播常数至多按明确多项式增长。

对指数核，若 $\|Rz_t\|\le R_0$，则

$$
\boxed{1\le\kappa_t\le e^{R_0^2},\quad
q_-=e^{-2R_0^2},\quad q_+=e^{R_0^2/4}.}
\tag{C.14}
$$

上界来自
$w_t^\top w_s-\|w_s\|^2=\|w_t\|^2/4-\|w_s-w_t/2\|^2$。
适用于任意满足半径条件的输入前缀。

### 推论 NUM-04：一般充分深度

零初值时，

$$
\mathcal E_{\rm depth}(T,L)
\le\sqrt{\kappa_T}c_T^{\rm out}\mathfrak r_T^{-L}\|Y\|_\kappa.
$$

给定 $\varepsilon_{\rm depth}>0$，充分选择

$$
\boxed{L\ge\left\lceil
\frac{\log_+(\sqrt{\kappa_T}c_T^{\rm out}\|Y\|_\kappa/\varepsilon_{\rm depth})}
{\log(1+1/(4Z_*))}
\right\rceil.}
\tag{C.15}
$$

$Y=0$ 时分子取零。固定维度、核尺度和目标能量后，
$\|Y\|_\kappa\le A_g\sqrt{T-1}$，因此

$$
L=O\!\left(T[\log T+\log(1/\varepsilon_{\rm depth})]\right).
\tag{C.16}
$$

**较窄轨道类的更细结果同时保留。** 固定紧致有限频真实轨道、任意实际 $G\succ0$，已审深尾定理给

$$
\|v_T^L-v_T^*\|
\le C_{\rm orb}(1+\log(2+T))
\left(1+\frac1{K_{\rm orb}T}\right)^{-L}.
\tag{C.17}
$$

在 (C.17) 的适用范围内，直接可用的充分整数为

$$
L\ge\left\lceil\frac{\log_+\!\big(C_{\rm orb}(1+\log(2+T))/\varepsilon_{\rm depth}\big)}
{\log(1+1/(K_{\rm orb}T))}\right\rceil.
\tag{C.17a}
$$

固定常数后，其充分量级为 $T[\log\log T+\log(1/\varepsilon_{\rm depth})]$；系数按上式选取。
初值、真实强迫及轨道条件见 [C-DEP-ORB](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md)。(C.15) 覆盖一般有界前缀，(C.17) 使用额外轨道结构。两者均保留为充分计算预算。

## C5. 计算状态与舍入一起闭合

指定实现给局部合同

$$
\|\delta_\ell\|_\kappa\le
\eta_p\|\widehat V^\ell\|_\kappa+\zeta_p.
\tag{C.18}
$$

设理想状态全部层满足 $\|V^\ell\|_\kappa\le\mathcal V$，状态和末槽累计增益为 $\mathfrak G,\mathfrak G^{\rm out}$。

### 定理 NUM-05：显式反馈闭合

若 $\eta_p\mathfrak G<1$，同为零初值时，

$$
\boxed{\|\widehat V^L-V^L\|_\kappa
\le\frac{\mathfrak G(\eta_p\mathcal V+\zeta_p)}
{1-\eta_p\mathfrak G},}
$$

$$
\boxed{\mathcal E_{\rm num}(T,L,p)\le
\sqrt{\kappa_T}
\frac{\mathfrak G^{\rm out}(\eta_p\mathcal V+\zeta_p)}
{1-\eta_p\mathfrak G}.}
\tag{C.19}
$$

实际状态满足

$$
\sup_\ell\|\widehat V^\ell\|_\kappa
\le\frac{\mathcal V+\mathfrak G\zeta_p}
{1-\eta_p\mathfrak G}.
\tag{C.20}
$$

**证明。** 任意有限层区间的最大误差 $E$ 满足
$E\le\mathfrak G[\eta_p(\mathcal V+E)+\zeta_p]$。移项后，将同一闭合缺陷界代入末槽卷积。常数与该区间无关，因此覆盖全部层。

matched row 可取
$\mathcal V=(1+c_T^{\rm state})\|Y\|_\kappa$，
以及 (C.10) 的两种增益。若
$\eta_p\le C_\eta u$、$\zeta_p\le A_{\rm loc}u$、$u=2^{-p}$，充分条件为

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm prep},\,2C_\eta\mathfrak G,\,
\frac{2\sqrt{\kappa_T}\mathfrak G^{\rm out}
(C_\eta\mathcal V+A_{\rm loc})}{\varepsilon_{\rm num}}
\right\}\right\rceil.}
\tag{C.21}
$$

$K_{\rm prep}$ 汇总实际准备与局部算术估计的小量条件，C7 给完整公式。

## C6. source 的结构稳定终点

### 命题 NUM-06：实际浮点的因果稳定化

严格过去覆写实现为

$$
\widehat r_s^\ell=\operatorname{fl}(\bar Y_s-\widehat V_s^\ell),\quad
\widehat V_t^{\ell+1}
=\operatorname{seqsum}_{s<t}\operatorname{fl}(\bar q_{ts}\widehat r_s^\ell).
\tag{C.22}
$$

条件：静态权重和标签、固定来源顺序、每层所有行读同一旧快照、第一行直接写零、零初值、全部运算有限且确定。则第 $t$ 行自层 $t-1$ 起稳定，且

$$
\boxed{L\ge T-1\Longrightarrow
\widehat V^L=\widehat V^{\rm forward}.}
\tag{C.23}
$$

右侧为相同行公式和顺序的前代结果。

**证明。** 第一行从初始为零。第 $t$ 行只读严格过去行；这些行在层 $t-2$ 时已稳定，下一层及以后输入相同。归纳完成。任意初值一般需 $T$ 层。

### 定理 NUM-07：逐坐标有效系数的强终点界

设各输出坐标 $i$ 的实际终点满足

$$
(H_T+\Delta_i)\widehat X_i
=(N_T+\Delta_i)(U_i+e_i)+\xi_i,
$$

其中 $\Delta_i$ 严格下三角，
$\|\Delta_i\|_2\le h<1/2$，
$(e_i)_T=0$，
$\sum_i\|e_i\|^2\le\nu_Y^2$、
$\sum_i\|\xi_i\|^2\le\nu_{\rm abs}^2$。
真实标签由同一个 $W_g$ 实现，$A_g=\|W_g\|_{\rm HS}=\sqrt{a_0}$，source 单位增益、零初值。则

$$
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}\left[
\sqrt{\frac2{1-2h}}(hA_g+\nu_{\rm abs})
+\sqrt{\frac{1+2h}{1-2h}}\nu_Y\right].}
\tag{C.24}
$$

$h\le1/4$ 时，

$$
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}(2hA_g+\sqrt3\,\nu_Y+2\nu_{\rm abs}).}
\tag{C.25}
$$

**证明。** 令 $J_i=(H_T+\Delta_i)^{-1}$、$\alpha=1-2h$。有
$J_i+J_i^*\succeq\alpha J_iJ_i^*$。
$J_i$ 单位下三角，故末行范数至多 $\sqrt{2/\alpha}$，
$I-J_i$ 的末行范数至多 $\sqrt{2/\alpha-1}$。只取真实过去残差

$$
w=P_{<T}(U-X^*),\quad
\|w\|_F^2=\sum_{s<T}\frac{\|y_s-v_s^*\|^2}{\kappa_s}\le A_g^2.
$$

$\Delta_i$ 最后一列为零，受扰方程相减精确给

$$
\widehat X_i-X_i^*
=J_i\Delta_iw_i+(I-J_i)e_i+J_i\xi_i.
$$

逐坐标取末行，平方相加，再用 Minkowski 合并三类误差。共同的行范数界与真实残差预算给 (C.24)，无需额外 $\sqrt d$。证毕。

### 实际算术给出的三个误差半径

令 $\gamma_j=ju/(1-ju)$，对每个实际使用的 $j$ 要求 $ju<1$。若
$|\bar q_{ts}/q_{ts}-1|\le\rho_q$，每个真实差值的乘性路径至多 $T+1$ 次舍入，故

$$
h\le\sqrt{\frac{T(T-1)}2}
[(1+\rho_q)(1+\gamma_{T+1})-1].
\tag{C.26}
$$

每次基本运算附加绝对误差至多 $\lambda$ 时，

$$
\nu_{\rm abs}\le\lambda(1+\gamma_{T+1})(3+\rho_q)
\sqrt{\frac d{\kappa_-}\frac{T(T-1)(2T-1)}6},
\tag{C.27}
$$

$$
\nu_Y\le u\|U\|_F+
\lambda\left(d\sum_{s<T}\kappa_s^{-1}\right)^{1/2}.
\tag{C.28}
$$

逐项展开：差值的绝对误差后续乘 $\bar q_{ts}$；乘法和加法的绝对误差按次数相加；所有后续相对因子以 $1+\gamma_{T+1}$ 控制。准备与算术的乘性误差合并进各坐标 $\Delta_i$。

## C7. 字段、核准备与全部下溢的完整合同

### C7.1 数制和计算图

基本运算与字段存储：

$$
\operatorname{fl}(x)=x(1+\delta)+\eta,\quad
|\delta|\le u,\quad|\eta|\le\lambda,\quad u=2^{-p}.
$$

指数例程另满足

$$
\operatorname{exp}_p(x)=e^x(1+\delta_{\exp})+\eta_{\exp},\quad
|\delta_{\exp}|\le c_{\exp}u,\quad|\eta_{\exp}|\le\lambda_{\exp}.
\tag{C.29}
$$

采用单调 round-to-nearest，准备和运算范围内避免溢出。指数合同包含该函数自身实现误差。先存 $\bar z_t,\bar G,\bar Y$，固定顺序算

$$
\widehat g_s=\operatorname{fl}(\bar G\bar z_s),\quad
h_{ts}=\operatorname{fl}(\bar z_t^\top\widehat g_s),\quad
\widehat\sigma_{ts}=\operatorname{fl}(h_{ts}-h_{ss}),\quad
\bar q_{ts}=\operatorname{exp}_p(\widehat\sigma_{ts}).
$$

直接赋值 $\bar q_{tt}=1$。matched row 从精确 $1$ 加过去权重得 $\bar Z_t$，再算
$\bar a_{ts}=\operatorname{fl}(\bar q_{ts}/\bar Z_t)$、
$\bar b_t=\operatorname{fl}(1-\bar a_{tt})$。
层公式为缓存自项加同一组权重作用于过去差值。第一行单独写零。

### C7.2 给定数制的显式误差

拼接维度为 $n=2d$。令

$$
B_z=\max_t\|z_t\|_\infty,\quad G_1=\sum_{i,j}|G_{ij}|,
$$

$$
\epsilon_z=uB_z+\lambda,\quad
\bar B=(1+u)B_z+\lambda,\quad
\bar G_1=(1+u)G_1+n^2\lambda.
$$

字段误差：

$$
\beta_{\rm in}=2[G_1\epsilon_z(B_z+\bar B)
+\bar B^2(uG_1+n^2\lambda)].
$$

当 $2nu<1$，令

$$
a_n=2n\lambda(1+\gamma_n),\quad H_b=\bar B^2\bar G_1,
$$

$$
E_{\rm dot}=\gamma_{2n}H_b+a_n[1+n\bar B(1+\gamma_n)],
$$

$$
\beta_{\rm ar}=2(1+u)E_{\rm dot}+2uH_b+\lambda,\quad
\beta_\sigma=\beta_{\rm in}+\beta_{\rm ar}.
$$

完整 source 权重误差可取

$$
\boxed{\rho_q=e^{\beta_\sigma}(1+c_{\exp}u)-1+
\lambda_{\exp}/q_-.}
\tag{C.30}
$$

**推导。** 依次替换两个状态字段和度量字段得到 $\beta_{\rm in}$；matvec-dot 的相对误差用
$(1+\gamma_n)^2\le1+\gamma_{2n}$ 合并，绝对误差逐项累积得到 $E_{\rm dot}$；最后减法给 $\beta_{\rm ar}$；指数函数将 score 绝对误差变成乘性误差，指数例程的绝对误差除以 $q_-$。

共同分母和归一化系数：

$$
\theta_Z=\rho_q+\gamma_T(1+\rho_q)
+(T-1)\lambda(1+\gamma_T),
$$

$$
a_{\min}=\frac{q_-}{Tq_+},\quad
\rho_A=\frac{(1+\rho_q)(1+u)}{1-\theta_Z}-1+
\frac{\lambda}{a_{\min}},\quad\theta_Z<1.
\tag{C.31}
$$

从而
$|\bar a_{ts}-a_{ts}|\le\rho_Aa_{ts}$、
$|\bar b_t-b_t|\le\rho_A+u+\lambda$。

令

$$
L_Y=\left(d\sum_{s<T}\kappa_s^{-1}\right)^{1/2},\quad
L_\kappa=\sqrt{dT/\kappa_-},\quad
B_A=\left(\sum_{t=1}^Tt/Z_t^2\right)^{1/2},\quad
\gamma=\gamma_{T+1}.
$$

标签误差 $e_Y\le u\|U\|_F+\lambda L_Y$。matched row 的局部合同为

$$
\|\delta_\ell\|_\kappa\le
\eta_p\|\widehat V^\ell\|_\kappa+\zeta_p+\nu_{\rm layer},
$$

$$
\eta_p=(\rho_A+u+\lambda)+\rho_AB_A+
\gamma[1+(1+\rho_A)B_A],
$$

$$
\zeta_p=B_A[\rho_A+\gamma(1+\rho_A)]\|U\|_F+
(1+\gamma)(1+\rho_A)B_Ae_Y,
$$

$$
\nu_{\rm layer}=\lambda(1+\gamma)(1+\rho_A+2T)L_\kappa.
\tag{C.32}
$$

缓存自项使用绝对系数误差；下溢覆盖准备与层运算。把
$\zeta_p+\nu_{\rm layer}$ 代入 NUM-05 即得给定数制的结果。

### C7.3 完全闭式的有效位数

选择

$$
\lambda\le u,\qquad\lambda_{\exp}\le u.
\tag{C.33}
$$

渐进下溢数制有 $\lambda=2^{e_{\min}-p}$，故 $e_{\min}\le0$ 保证第一项；指数例程单独满足第二项。定义

$$
B_0=2B_z+1,\quad G_0=2G_1+n^2,
$$

$$
C_{\rm in}=G_1(B_z+1)(B_z+B_0)+B_0^2(G_1+n^2),
$$

$$
C_{\rm dot}=4n[B_0^2G_0+1+2nB_0],
$$

$$
C_\sigma=2C_{\rm in}+4C_{\rm dot}+2B_0^2G_0+1,
$$

$$
C_q^{\rm all}=2C_\sigma+2c_{\exp}+q_-^{-1},\quad
C_Z^{\rm all}=C_q^{\rm all}+6T,\quad
C_A^{\rm all}=4C_q^{\rm all}+12T+4+a_{\min}^{-1}.
\tag{C.34}
$$

**matched row。** 令

$$
C_\eta^{\rm all}
=C_A^{\rm all}(1+B_A)+2+2(T+1)(1+2B_A),
$$

$$
A_{\rm loc}
=B_A\{[C_A^{\rm all}+4(T+1)+4]\|U\|_F+4L_Y\}
+4(T+1)L_\kappa,
$$

$$
K_{\rm all}=\max\{2,4n,2C_\sigma,2c_{\exp},
2C_q^{\rm all},2(T+1),2C_Z^{\rm all},C_A^{\rm all}\}.
$$

取 $\mathcal V=(1+c_T^{\rm state})\|U\|_F$。充分选择

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm all},\,2C_\eta^{\rm all}\mathfrak G_T,\,
\frac{2\sqrt{\kappa_T}\mathfrak G_T^{\rm out}
(C_\eta^{\rm all}\mathcal V+A_{\rm loc})}{\varepsilon_{\rm num}}
\right\}\right\rceil}
\tag{C.35}
$$

对全部 $L$ 保证 $\mathcal E_{\rm num}\le\varepsilon_{\rm num}$。

**source 严格过去覆写。** 令

$$
C_h=(T-1)[C_q^{\rm all}+4(T+1)],\quad
C_\xi=4[(T-1)q_++T]L_\kappa,
$$

$$
K_{\rm src}^{\rm all}
=\max\{2,4n,2C_\sigma,2c_{\exp},2C_q^{\rm all},2(T+1)\}.
$$

对全部 $L\ge T-1$，充分选择

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm src}^{\rm all},\,4C_h,\,
\frac{\sqrt{\kappa_T}
[2C_hA_g+2C_\xi+\sqrt3(\|U\|_F+L_Y)]}{\varepsilon_{\rm num}}
\right\}\right\rceil.}
\tag{C.36}
$$

**证明闭合。** matched row 的 $K_{\rm all}$ 条件保证
$\rho_q\le1/2$、$\theta_Z\le1/2$、$\rho_A\le1$ 和所用各 $\gamma$ 有定义，其局部合同变为
$u[C_\eta^{\rm all}\|\widehat V^\ell\|_\kappa+A_{\rm loc}]$；
(C.35) 使反馈分母至少 $1/2$，并满足物理输出容差。
source 的 $K_{\rm src}^{\rm all}$ 条件保证 $\rho_q\le1/2$ 和 $\gamma_{T+1}\le1$；它不计算行分母，无需 $\theta_Z$、$\rho_A$ 条件。另有 $h\le C_hu\le1/4$、
$\nu_{\rm abs}\le C_\xi u$，代入 (C.25) 得 (C.36)。

固定维度、字段和核尺度、目标能量后，充分量级为

$$
\boxed{
p_{\rm row}=O(\log T+\log(1/\varepsilon_{\rm num})),\qquad
p_{\rm src}=2\log_2T+\log_2(1/\varepsilon_{\rm num})+O(1).}
\tag{C.37}
$$

精确引用使用保留全部常数的 (C.35)–(C.36)。$A_g=0$、$T=1$ 等退化情形按原式处理，不对零量取对数。

## C8. 数值范围与保留自槽的双头路径

有效位数控制相对误差，最小指数控制绝对下溢，最大指数控制暂态溢出。

### C8.1 最小指数

给定 $\lambda_{\rm req}$，取
$e_{\min}\le\lfloor p+\log_2\lambda_{\rm req}\rfloor$ 即足够。
使用闭式 (C.35)–(C.36) 时采用 (C.33)；给定硬件可把更小的实际 $\lambda$ 代入一般式。

### C8.2 最大指数

source 同步层：令
$q_*=\max_{s<t}q_{ts}$、$Y_b=\|\bar Y\|_{\max}$、
$d_{\rm uf}=4\lambda[(T-1)q_*+T]$。
在 $\rho_q,\gamma_T\le1$ 时，

$$
M_{\rm sync}=16(1+Tq_*)(Y_b+d_{\rm uf}+\lambda)(1+4q_*)^{T-1}
\tag{C.38}
$$

覆盖全部层的差值、乘积和顺序部分和；由严格下三角非负路径计数证明。所需最大指数可随 $T$ 线性增长。

顺序前代逐前缀使用已完成残差的能量界。令
$B_{\rm res}=(A_g+2\nu_Y+2\nu_{\rm abs})/(1-2h)$，一个充分范围为

$$
\begin{aligned}
M_{\rm fwd}={}&4\sqrt{\kappa_+}\big[
\|U\|_F+\nu_Y+B_{\rm res}\\
&+(1+\gamma_{T+1})(1+\rho_q)\sqrt T
((1+u)B_{\rm res}+\lambda\sqrt{dT/\kappa_-})
\big]+4T\lambda .
\end{aligned}
\tag{C.39}
$$

固定尺度下它随 $T$ 至多多项式增长。

matched row 在 $\rho_A\le1$、$\gamma_{T+1}\le1$ 下，过去系数行和至多 $2$，缓存自项属于 $[0,1]$。将 (C.32) 的全部加性项 $\zeta_p+\nu_{\rm layer}$ 代入 (C.20)，得到归一化状态界

$$
X_{\max}=\frac{\mathcal V+\mathfrak G_T(\zeta_p+\nu_{\rm layer})}{1-\eta_p\mathfrak G_T}.
$$

取

$$
M_{\rm row}=16(Y_b+\sqrt{\kappa_+}X_{\max}+T\lambda).
\tag{C.40}
$$

准备阶段另取

$$
W_{\max}=(1+\gamma_n)\bar B\bar G_1+a_n,\quad
H_{\max}=H_b+E_{\rm dot},\quad
S_{\max}=2(1+u)H_{\max}+\lambda,
$$

$$
Q_{\max}=q_+e^{\beta_\sigma}(1+c_{\exp}u)+\lambda_{\exp},\quad
Z_{\max}^{\rm fl}=(1+\theta_Z)Tq_+,
$$

$$
M_{\rm prep}=4\max\{1,Y_b,\bar B,\bar G_1,
W_{\max},H_{\max},S_{\max},Q_{\max},Z_{\max}^{\rm fl}\}.
\tag{C.41}
$$

最大有限数大于准备范围及相应层范围，指数例程在该范围内履行合同。证明采用“首次可能溢出之前”的前缀归纳，避免循环假设。

### C8.3 保留自槽的 source 双头

另一种实数等价计算图先算标签头、预测头，再算
$\operatorname{fl}(\operatorname{fl}(V-N_{\rm head})+P_{\rm head})$，
或 $\operatorname{fl}(V+\operatorname{fl}(P_{\rm head}-N_{\rm head}))$。
旧自槽参与实际相减，采用其独立算术常数。

设 $(T+3)u<1$。令 $a_T=\sqrt{T(T+1)/2}$、
$b_T=\sqrt{T(T-1)/2}$、
$\gamma=\gamma_{T+3}$。准备相对误差为 $\rho_q$ 时，

$$
\eta_p^{\rm dual}=\rho_qb_T+\gamma[1+(1+\rho_q)a_T],
$$

$$
\zeta_p^{\rm dual}
=b_T[\rho_q+\gamma(1+\rho_q)]\|U\|_F+
(1+\gamma)(1+\rho_q)b_Te_Y.
\tag{C.42}
$$

层绝对下溢项可取
$\lambda(1+\gamma_{T+3})(4T+2)\sqrt{dT/\kappa_-}$。
使用 source 的有限路径增益，代入 NUM-05 得充分 $p(T,L,\varepsilon)$。
该计算图与严格过去覆写分别保留保障。[双头算术原证明§11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_precision_2026-12-12/02_roundoff_and_range.md) 给完整运算计数。

**双头分支自己的幅值合同。** 取 $B_{\rm src}=(1+\varrho)^{T-1}$，
$\mathcal V_{\rm src}=(1+B_{\rm src})\|U\|_F$。
由 (C.3)、(C.6)，全部理想零初值层均满足
$\|V^\ell\|_\kappa\le\mathcal V_{\rm src}$。
对给定 $L$，令 $\mathfrak G=\mathfrak G^{\rm src}_{T,L}$，并把上述层下溢项记为 $\nu_{\rm dual}$。若
$\eta_p^{\rm dual}\mathfrak G<1$，NUM-05 给
$$
X_{\max}^{\rm dual}
=\frac{\mathcal V_{\rm src}+\mathfrak G(\zeta_p^{\rm dual}+\nu_{\rm dual})}
{1-\eta_p^{\rm dual}\mathfrak G}.
\tag{C.42a}
$$
令 $V_b^{\rm dual}=\sqrt{\kappa_+}X_{\max}^{\rm dual}$、
$q_\diamond=\max\{1,\max_{s<t}q_{ts}\}$；空最大值取零。
若 $\rho_q\le1,\gamma_{T+3}\le1$，则两头绝对顺序和分别不超过
$4Tq_\diamond Y_b+4T\lambda$、
$4Tq_\diamond V_b^{\rm dual}+4T\lambda$。
再计入末尾两次加减，一个保守充分范围为
$$
M_{\rm dual}=64(1+Tq_\diamond)(Y_b+V_b^{\rm dual}+T\lambda).
\tag{C.42b}
$$
这个界由每个头的乘法/加法误差最多放大 $1+\gamma_{T+3}\le2$、以及准备权重至多 $2q_\diamond$ 直接得到。准备范围仍用 (C.41)。双头的范围使用本段的状态反馈界。


## C9. 合成实际预测保障

### 定理 NUM-08：给定容差与实际计算一致性

固定同一 $B,G,W_g$ 和合法观测协议。适用学习定理给
$\mathcal E_{\rm learn}(T)\le\varepsilon_{\rm learn}$。
选择层数与数制满足
$\mathcal E_{\rm depth}\le\varepsilon_{\rm depth}$、
$\mathcal E_{\rm num}\le\varepsilon_{\rm num}$，
并满足指定计算图的准备和范围条件。若三项预算之和≤$\varepsilon$，则

$$
\boxed{\|\widehat v_T^L-y_T\|\le\varepsilon.}
\tag{C.43}
$$

source 严格过去覆写取 $L\ge T-1$，深度项为零。
matched row 可用 (C.15)、(C.35)。
若仅要求渐近一致性，将已有
$\mathcal E_{\rm learn}(T)\to0$
与趋零的深度、数值预算相加即可。

**量词与误差口径。** L1 平方和预算给平均平方率及逐点趋零。反解指定末位的显式 $T(\varepsilon)$ 时，需要适用的逐末位学习界。L2/L4 的算子界可乘查询特征范数转成预测界；随机结论继续保留其均方或概率口径。

### 共享二阶族提供共同计算常数

若 $|\tau|\le\tau_0<1$、$Q\in O(d)$，固定维度与初态能量上界，则

$$
A_2=Q,\quad A_1=\tau(Q-I),\quad G=G_\tau,\quad
A_g^2=\frac d{1-\tau^2}\le\frac d{1-\tau_0^2}.
$$

共享几何同时给状态半径和目标能量上界，从而给整个未知 $Q$ 家族共同的层数、精度及范围条件。

## C10. 原编号与证明对应

| 本稿 | 原证明 | 本稿用途 |
| --- | --- | --- |
| NUM-01 | 01 Lemma 1–2；03 S1、S3–S4 | Gram 结构和后验末槽证书 |
| NUM-02 | 01 §3；02 P4 source | 任意缺陷有限路径 |
| NUM-03 | 01 Theorem 3、§5–6 | 全深度传播及完整 resolvent 证明 |
| NUM-04 | 01 §8；BUNIFORM 深尾 | 一般深度与更细轨道界 |
| NUM-05 | 01 §7；02 P3-row/P4；06 §4–5 | 局部算术与状态反馈 |
| NUM-06 | 02 P6；03 S19；旧 T2-FP-02 | 实际 source 稳定化 |
| NUM-07 | 03 S2、S14–S24；06 式15、22–23 | 准备到终点的完整精度 |
| NUM-08 | 01 式47；02 §9；03 §9 | 实际预测总精度 |
| 双头计算分支 | 02 §11 | 保留自槽的算术图 |
| 完整数制 | 02 §8；03 §8；06 §2–6 | 全部准备/层下溢和最大范围 |

原文与审读记录在证明附件中保留原字节；本文公式使用统一记号。

