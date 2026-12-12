# 输入准备与层运算全部允许下溢时的完整精度条件

更新：2026-12-12。本稿将输入、矩阵向量、点积、分数、指数函数、分母、除法和缓存系数的下溢一起纳入精度条件，给出闭式的有效位数与指数范围选择。与 [02](02_roundoff_and_range.md)、[03](03_SOURCE_STRUCTURAL_PRECISION.md) 一起构成完整计算保障。

## 1. 数制与准备路径

沿用 [02](02_roundoff_and_range.md) 的直接核准备和固定顺序求和，采用单调的 round-to-nearest 舍入。每次基本运算及字段存储满足
$$
\mathrm{fl}(x)=x(1+\delta)+\eta,\qquad
|\delta|\le u,\quad |\eta|\le\lambda,\quad u=2^{-p}.
$$
指数函数另满足明确合同
$$
\operatorname{exp}_p(x)=e^x(1+\delta_{\exp})+\eta_{\exp},
\quad |\delta_{\exp}|\le c_{\exp}u,\quad
|\eta_{\exp}|\le\lambda_{\exp}.
$$
这里的 exp 合同包含该函数自身的实现误差；不能从基本加乘的误差模型自动推导一个未指定 exp 例程的函数误差。

所有运算仍须避免 overflow。第 T 标签占位、第 1 行空和、source 对角 1 均直接赋值为精确常数。记
$$
m=2d,\quad B_z=\max_t\|z_t\|_\infty,\quad
G_1=\sum_{i,j}|G_{ij}|,\quad \gamma_n=\frac{nu}{1-nu}.
$$
选用理想权重的已知共同界
$$
0<q_-\le q_{ts}\le q_+,\qquad q_-\le1\le q_+.
$$
例如 G-状态半径≤R 时，可取 \(q_-=e^{-2R^2}\)、\(q_+=e^{R^2/4}\)。

## 2. 输入存储与 score 误差

定义
$$
\epsilon_z=uB_z+\lambda,\qquad
\bar B=(1+u)B_z+\lambda,\qquad
\bar G_1=(1+u)G_1+m^2\lambda.
$$
它们分别控制坐标输入误差、已存状态幅值和已存 G 的逐项绝对和。

### 2.1 字段准备误差

对理想双线性式与已存字段的精确双线性式，
$$
\left|\bar z_t^\top\bar G\bar z_s-z_t^\top Gz_s\right|
\le
G_1\epsilon_z(B_z+\bar B)+
\bar B^2(uG_1+m^2\lambda).
$$
因此真实 source score 与已存字段精确 score 的误差不超过
$$
\boxed{\beta_{\rm in}
=2\left[G_1\epsilon_z(B_z+\bar B)
+\bar B^2(uG_1+m^2\lambda)\right].}
\tag{1}
$$

证明：先在固定理想 G 下依次替换两个 z，再替换 G；相应三项为
\(G_1\epsilon_z B_z\)、\(G_1\bar B\epsilon_z\) 和
\(\bar B^2\sum|\bar G-G|\)。score 包含两个双线性式，所以乘 2。不要求已存 \(\bar G\) 自身保持正定。

如果主文选择几何字段合同，相应的两个几何界为：
$$
h_x\le\|G^{1/2}\|_2\sqrt m\,(uB_z+\lambda),
$$
$$
h_G=\|G^{-1/2}(\bar G-G)G^{-1/2}\|_2
\le\|G^{-1}\|_2(uG_1+m\lambda).
$$
后式的绝对项是 mλ，不是 m²λ，因为全 1 矩阵的谱范数为 m；式 (1) 使用逐项和，因而相应出现 m²λ。两种范数不能混用。

### 2.2 已存字段上的 matvec、dot 与 score 减法

设 \(2mu<1\)，并令
$$
a_m=2m\lambda(1+\gamma_m),\qquad
H_b=\bar B^2\bar G_1,
$$
$$
\boxed{
E_{\rm dot}=\gamma_{2m}H_b+
a_m[1+m\bar B(1+\gamma_m)].
}
\tag{2}
$$
对指定的“先 \(\bar G\bar z_s\)，后与 \(\bar z_t\) 点积”路径，
$$
|\hat h_{ts}-\bar z_t^\top\bar G\bar z_s|\le E_{\rm dot}.
$$

证明：单次长度 m dot 的乘法及非平凡加法绝对舍入共不超过 2m 次，故
$$
|\mathrm{dot}_{fl}(a,b)-a^\top b|
\le\gamma_m\sum_i|a_ib_i|+a_m.
$$
先对 matvec 每行使用此式，再对外层 dot 使用，得
$$
[(1+\gamma_m)^2-1]H_b+
a_m[1+m\bar B(1+\gamma_m)].
$$
由 \((1+\gamma_m)^2\le1+\gamma_{2m}\) 即得 (2)。

最后一次 score 减法给
$$
\boxed{
\beta_{\rm ar}
=2(1+u)E_{\rm dot}+2uH_b+\lambda.
}
\tag{3}
$$
因为两个 h 的误差合计≤2E_dot，精确已存 score 幅值≤2H_b；减法的相对和绝对误差分别再贡献
\(u(2H_b+2E_{\rm dot})\) 和 λ。

于是完整 score 误差有显式界
$$
\boxed{\beta_\sigma=\beta_{\rm in}+\beta_{\rm ar}.}
\tag{4}
$$

### 2.3 exp 与 source 权重

包含 exp 的绝对下溢后，
$$
\boxed{
\rho_q=
e^{\beta_\sigma}(1+c_{\exp}u)-1+
\frac{\lambda_{\exp}}{q_-}
}
\tag{5}
$$
满足 \(|\bar q_{ts}-q_{ts}|\le\rho_q q_{ts}\)。这一步允许实际 exp 下溢；只有在所选精度使 \(\rho_q<1\) 时，才进一步保证每个 \(\bar q_{ts}>0\)。对角仍强制为 1。

## 3. 共同分母、除法与缓存 b

从精确 1 开始累加 t−1 个已存非负权重，令
$$
\boxed{
\theta_Z=
\rho_q+\gamma_T(1+\rho_q)
+(T-1)\lambda(1+\gamma_T).
}
\tag{6}
$$
则 \(|\bar Z_t-Z_t|\le\theta_ZZ_t\)。更紧的逐行式将最后一项换为
\((t-1)\lambda(1+\gamma_{t-1})/Z_t\)，同时前面的 gamma 也可换成 gamma_{t−1}。

证明：存储权重误差≤\(\rho_q(Z_t-1)\)；正和相对误差≤
\(\gamma_T[1+(1+\rho_q)(Z_t-1)]\)，另有至多 T−1 个绝对加法误差，每个后续因子≤\(1+\gamma_T\)。最后利用 \(Z_t\ge1\)。

当 \(\theta_Z<1\) 时，定义
$$
a_{\min}=\frac{q_-}{Tq_+},
$$
$$
\boxed{
\rho_A=
\frac{(1+\rho_q)(1+u)}{1-\theta_Z}-1
+\frac{\lambda}{a_{\min}}.
}
\tag{7}
$$
则 \(|\bar a_{ts}-a_{ts}|\le\rho_Aa_{ts}\)，包括对角。因为 \(Z_t\le Tq_+\)，故 \(a_{ts}\ge a_{\min}\)；最后的除法绝对误差 λ 转成相对量时至多为 λ/a_min。

对 \(b_t=1-a_{tt}\)、\(\bar b_t=\mathrm{fl}(1-\bar a_{tt})\)，
$$
\boxed{|\bar b_t-b_t|\le\rho_A+u+\lambda.}
\tag{8}
$$
实际 round-to-nearest 的单调性仍保证 \(\bar Z_t\ge1\)、\(0\le\bar a_{tt}\le1\)、\(0\le\bar b_t\le1\)，即使某些结果是 subnormal。第一行单独写零。因此此前局部舍入分析使用的 \(\|\operatorname{diag}\bar b\|\le1\) 不变。

## 4. 标签误差和修改后的局部合同

令 \(D=\operatorname{diag}(\kappa_t^{-1/2})\)、\(U=DY\)，其中 Y_T=0。记
$$
L_Y=\left(d\sum_{s<T}\kappa_s^{-1}\right)^{1/2},\qquad
L_T=\sqrt{dT/\kappa_-}.
$$
字段存储给
$$
\boxed{e_Y=\|D(\bar Y-Y)\|_F\le u\|U\|_F+\lambda L_Y.}
\tag{9}
$$

matched-row 仍用
$$
B_A=\left(\sum_{t=1}^T t/Z_t^2\right)^{1/2},\qquad
\gamma=\gamma_{T+1}.
$$
完整局部缺陷满足
$$
\boxed{\|\delta_\ell\|_F
\le\eta_p\|\widehat X^\ell\|_F+\zeta_p+\nu_{\rm layer},}
\tag{10}
$$
其中
$$
\boxed{
\eta_p=(\rho_A+u+\lambda)+\rho_AB_A
+\gamma[1+(1+\rho_A)B_A],
}
\tag{11}
$$
$$
\boxed{
\zeta_p=B_A[\rho_A+\gamma(1+\rho_A)]\|U\|_F
+(1+\gamma)(1+\rho_A)B_Ae_Y,
}
\tag{12}
$$
$$
\boxed{
\nu_{\rm layer}
=\lambda(1+\gamma)[1+\rho_A+2T]L_T.
}
\tag{13}
$$

与原来正常准备合同相比，只需更新 \(\rho_q,\theta_Z,\rho_A,e_Y\)，在 b 系数误差中加 λ，并保留层 underflow 项。没有遗漏 Z、a 或 b 的准备下溢。

于是全部准备与层运算允许下溢时，只要
$$
\eta_pG<1,
$$
同一小增益结论为
$$
\boxed{
\|\widehat V_T^L-V_T^L\|
\le\sqrt{\kappa_T}\,
\frac{G_{\rm out}[\eta_pR_L+\zeta_p+\nu_{\rm layer}]}
{1-\eta_pG}.
}
\tag{14}
$$
式 (1)–(14) 都是给定 u、λ、λ_exp 后可以直接代入的显式充分不等式，适合保留实际数制较小的绝对下溢尺度。

source 终点的相应有效系数预算可取
$$
h=(T-1)[\rho_q+\gamma_{T+1}(1+\rho_q)]
$$
（gamma_T 也足够；这里保守与强终点合同统一），层加性预算可取
$$
\nu_{\rm src}=\lambda(1+\gamma_{T+1})
[(1+\rho_q)(T-1)q_++2T]L_T.
$$
将其与 (9) 代入已复核的 masked-residual 强终点式：
$$
\boxed{
\|\widehat V_T^\dagger-V_T^*\|
\le\sqrt{\kappa_T}
\left[
\sqrt{\frac2{1-2h}}(hA+\nu_{\rm src})
+\sqrt{\frac{1+2h}{1-2h}}\,e_Y
\right],\quad h<1/2,
}
\tag{15}
$$
其中 \(A=\|W_g\|_{\rm HS}\)，能量只用于
\(P_{<T}D(Y-V^*)\)。全部 L≥T−1 均适用。

## 5. 一个完全闭式的 p、最小指数选择

下面给出较保守但直接的选择，避免只留下隐式“增大精度直到满足”条件。固定
$$
\boxed{\lambda\le u,\qquad\lambda_{\exp}\le u.}
\tag{16}
$$
对于最小 normal 为 \(2^{e_{\min}}\) 的 p 位渐进下溢数制，
\(\lambda=2^{e_{\min}-p}\)，所以 **e_min≤0 保证基本运算的 λ≤u**；指数例程另满足 λ_exp≤u，或采用更强的 λ_exp≤λ 合同。这里允许所有准备 cancellation 结果进入 subnormal；绝没有再假定它们为 normal。若 exp 的绝对函数误差合同另有更大的 λ_exp，须将其配置到 (16)，或直接使用 §2–4 的一般式。

定义仅依赖输入尺度、维度的常数
$$
B_0=2B_z+1,\qquad G_0=2G_1+m^2,
$$
$$
C_{\rm in}=
G_1(B_z+1)(B_z+B_0)+B_0^2(G_1+m^2),
$$
$$
C_{\rm dot}=4m[B_0^2G_0+1+2mB_0],
$$
$$
C_\sigma=2C_{\rm in}+4C_{\rm dot}+2B_0^2G_0+1,
$$
$$
\boxed{
C_q^{\rm all}=2C_\sigma+2c_{\exp}+q_-^{-1}.
}
\tag{17}
$$
若 \(u\le1/(4m)\)、\(C_\sigma u\le1/2\)，则 (1)–(5) 给
$$
\beta_\sigma\le C_\sigma u,\qquad
\rho_q\le C_q^{\rm all}u.
$$
证明：\(\bar B\le B_0,\bar G_1\le G_0\)，
\(\epsilon_z\le u(B_z+1)\)；
\(\gamma_{2m}\le4mu\)、\(a_m\le4mu\)。
故 \(E_{\rm dot}\le C_{\rm dot}u\)。
把这些代入 (1)、(3) 得 C_sigma。最后使用
\(e^x-1\le2x,e^x\le2\)（0≤x≤1/2）及 λ_exp≤u 得 (17)。

继续定义
$$
C_Z^{\rm all}=C_q^{\rm all}+6T,\qquad
C_A^{\rm all}=4C_q^{\rm all}+12T+4+a_{\min}^{-1}.
\tag{18}
$$
在 \(\rho_q\le1\)、\(\gamma_T\le1\) 下，
$$
\theta_Z\le C_Z^{\rm all}u.
$$
再要求 \(C_Z^{\rm all}u\le1/2\)，则
$$
\rho_A\le C_A^{\rm all}u.
$$
这些常数依次覆盖正和绝对误差和 division 的 λ/a_min；它们不依赖 p、e_min 或 L。

### 5.1 matched-row 的闭式选择

要求 \(C_A^{\rm all}u\le1\)、\(u\le1/[2(T+1)]\)。设
$$
C_\eta^{\rm all}
=C_A^{\rm all}(1+B_A)+2+
2(T+1)(1+2B_A),
$$
$$
A_{\rm loc}
=B_A\{[C_A^{\rm all}+4(T+1)+4]\|U\|_F+4L_Y\}
+4(T+1)L_T.
\tag{19}
$$
则
$$
\boxed{\|\delta_\ell\|_F
\le u[C_\eta^{\rm all}\|\widehat X^\ell\|_F+A_{\rm loc}].}
\tag{20}
$$
其中 C_eta 的“+2”同时覆盖 u 和 b 准备的 λ；A_loc 的最后一项覆盖所有层基本运算的绝对下溢。

令
$$
K_{\rm all}=\max\{2,4m,2C_\sigma,2c_{\exp},
2C_q^{\rm all},2(T+1),2C_Z^{\rm all},C_A^{\rm all}\}.
$$
若已有精确层幅值 \(R_L\) 和状态/末槽传播增益 G、G_out，则
$$
\boxed{
p\ge\left\lceil\log_2
\max\left\{
K_{\rm all},\,
2C_\eta^{\rm all}G,\,
\frac{2\sqrt{\kappa_T}G_{\rm out}
(C_\eta^{\rm all}R_L+A_{\rm loc})}
{\varepsilon_{\rm num}}
\right\}\right\rceil
}
\tag{21}
$$
连同 (16)，即足以保证误差≤ε_num。全深度可取
\(R_L=(1+B_T)\|U\|_F\) 和已经审查的 G_T、G_out,T。

### 5.2 source 全部深度尾的闭式选择

令
$$
C_h=(T-1)[C_q^{\rm all}+4(T+1)],
$$
$$
C_\xi=4[(T-1)q_++T]L_T.
$$
则 \(h\le C_hu,\ \nu_{\rm src}\le C_\xi u\)。当 \(C_hu\le1/4\) 时，(15) 中两个根式分别≤2 和 √3，故
$$
\boxed{
\|\widehat V_T^L-V_T^*\|
\le\sqrt{\kappa_T}\,u
[2C_hA+2C_\xi+\sqrt3(\|U\|_F+L_Y)],
\qquad L\ge T-1.
}
\tag{22}
$$
一个充分选择为
$$
\boxed{
p\ge\left\lceil\log_2
\max\left\{
K_{\rm src}^{\rm all},\,4C_h,\,
\frac{\sqrt{\kappa_T}
[2C_hA+2C_\xi+\sqrt3(\|U\|_F+L_Y)]}
{\varepsilon_{\rm num}}
\right\}\right\rceil,
}
\tag{23}
$$
其中
$$
K_{\rm src}^{\rm all}
=\max\{2,4m,2C_\sigma,2c_{\exp},2C_q^{\rm all},2(T+1)\}.
$$
T=1 时算法恒为零，直接处理。该式与 L 无关，且没有把末位零占位计入真实能量预算。

式 (21)、(23) 为充分而非最优的数制选择。若希望使用给定硬件 e_min 的更小 λ，使用 §2–4 的一般式通常更紧。

## 6. 最大指数仍单独选择

本补充消除了“准备阶段必须无下溢”的缺口，没有取消 overflow 条件。此前 source/row 层范围界仍可用；准备范围也可完全从本节的量计算：

$$
W_{\max}=(1+\gamma_m)\bar B\bar G_1+a_m,
\qquad H_{\max}=H_b+E_{\rm dot},
$$
$$
S_{\max}=2(1+u)H_{\max}+\lambda,
$$
$$
Q_{\max}=q_+e^{\beta_\sigma}(1+c_{\exp}u)+\lambda_{\exp},
\quad Z_{\max}^{fl}=(1+\theta_Z)Tq_+.
$$
这些分别覆盖 matvec 的输出/部分和、双线性 dot 的输出/部分和、score、exp 输出和分母。输入字段本身另包括 \(\|\bar Y\|_{\max},\bar B,\bar G_1\)，其中标签存储可先验使用 \(\|\bar Y\|_{\max}\le(1+u)\|Y\|_{\max}+\lambda\)。

为包含每次舍入前的中间乘积和加法，一个保守充分准备范围为
$$
R_{\rm prep}=
4\max\{1,\|\bar Y\|_{\max},\bar B,\bar G_1,
W_{\max},H_{\max},S_{\max},Q_{\max},Z_{\max}^{fl}\}.
$$
取最大有限数大于 R_prep 及相应层范围包络，并使用在该输入/输出范围满足已声明函数误差合同的 exp 例程，即完成最大指数条件。exp 例程内部的实现安全性属于其函数合同，不能由外部幅值界替代。

最终的完整数制保证由三项组成：有效位数 (21) 或 (23)、允许准备与层下溢的 (16) 或一般预算、足够的最大指数范围。
