# P4｜有限时域过程噪声的有限层与有限精度桥梁

**日期：2026-12-12。版本：执行证明稿 v1。状态：下列 FH-C1–FH-C11 均给出证明；已作作者逐式核对，独立复核状态由项目审阅文件记录。本文件不把数值试验当作证明，也不声称某个未认证的硬件指数例程已满足函数误差合同。**

## 0. 范围、来源和误差对象

本稿服从 [模型规范](../../../docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md)。固定任意查询位置 $1\le T\le H<\infty$，只使用同一条真实过程轨迹的 $z_1,\ldots,z_T$ 和 $y_1,\ldots,y_{T-1}$：

\[
z_{t+1}=Cz_t+J\xi_t,\quad y_t=Bz_t+\xi_t,\quad
K_{ts}=e^{z_t^\top Gz_s},\quad \kappa_t=K_{tt},\quad
q_{ts}=K_{ts}/\kappa_s.
\]

这里 $G=G_\tau\succ0$、$W_g\phi_G(z)=Bz$、$a_0=\|W_g\|_{\rm HS}^2=d/(1-\tau^2)$，在线增益 $\omega_t=1$。有限前缀层步长为 $\eta=1$。除概率接口和条件风险外，本稿所有代数、传播和精度结论对**任意已实现的有限过程轨迹**成立，不要求创新独立、零均值或无噪。

记 $Y_s=y_s\ (s<T)$、$Y_T=0$，其中最后一项是直接写入的精确零，占位符从不充当真实标签。定义

\[
D=\operatorname{diag}(\sqrt{\kappa_1},\ldots,\sqrt{\kappa_T}),\quad
\Gamma=D^{-1}K D^{-1},\quad H_T=\operatorname{tril}(\Gamma),\quad
N_T=H_T-I,
\]

\[
U=D^{-1}Y,\quad X=D^{-1}V,\quad
\|V\|_\kappa=\|D^{-1}V\|_F.
\]

输出向量使用 Euclidean 范数，矩阵使用标明的谱范数或 Frobenius 范数，算子使用 Hilbert–Schmidt 范数。$\mathbf e_t$ 表示 $\mathbb R^T$ 的第 $t$ 个标准基，与后文的干净预测误差 $e_t$ 区别；$P_{<T}$ 是把最后一行置零、保留其余行的对角掩码。$D,H_T,N_T$ 仅为分析记号，不改变实际指数核，也不要求实现存储无限维特征。

另记 $\mathsf Q=DH_TD^{-1}$ 为下三角 source 系数矩阵，其严格过去元素为 $q_{ts}$、对角为 $1$；$\bar{\mathsf Q}$ 使用实际缓存的相应系数。它们与未知物理正交矩阵 $Q$ 不是同一对象。

四个比较对象严格分开：

1. $V^*$：理想核、真实已见标签的 source 固定点；
2. $V^L$：同一理想数据的精确算术同步层；
3. $\bar V^L$：使用**实际缓存的** $\bar q_{ts},\bar Y_s$ 执行精确算术同步层；$\bar q$ 包含状态/度量存储、score 计算、指数函数、最终类型转换的全部实际准备结果；
4. $\widehat V^{L,p}$：使用完全相同缓存、规定算术图的实际计算。

特别地，$\bar q_{ts}$ 一般不等于 $\exp(\bar z_t^\top\bar G\bar z_s-\bar z_s^\top\bar G\bar z_s)$。用后一个表达式代替实际缓存会漏计 score/exp/转换误差。局部计算缺陷一律记作 $\delta_\ell^{\rm comp}$ 或 $c$，物理创新只记作 $\xi_t$。

不同精度的运行读取同一封存物理前缀，不在各个 $p$ 下重新模拟过程。若物理生成器本身只有近似结果，必须单列生成偏差并明确所比较的前缀；它不自动等于本稿的算法舍入项。实际使用高精度运算近似 $V^L$ 或 $\bar V^L$ 时，也应保留各自的参考误差：有认证半径 $\varepsilon_{\rm ref}$ 才能把它加入误差证书，单纯两档精度吻合只构成经验收敛检查。

主要来源是 [无噪统一稿 C0–C9](../../../evidence/CKD_Noiseless_Unified_2026-12-12.md)，特别是 NUM-01–07、C.24–C.42；其固定原始提交为 `fcf87735d7104f99476d8081290d318a2044ff94`。本稿完成旧计划审计中尚未完成的带噪残差替换，并重写其量词、范围和可执行预算。模型规范 M6.B3/B6 是统计接口；下面也给出所需接口的短证明，使计算结论可独立核查。

## 1. FH-C1：三角固定点、Gram 稳定性和 $T-1$ 层精确到达

**假设与量词。** 对任意上述固定前缀及任意有限已见标签，令 $V^0=0$。精确 source 覆写为

\[
V_t^{\ell+1}=\sum_{s<t}q_{ts}(Y_s-V_s^\ell),\qquad
X^{\ell+1}=N_T(U-X^\ell).
\tag{FH-C1.1}
\]

它有唯一固定点

\[
H_TX^*=N_TU,\qquad X^*=(I-H_T^{-1})U,
\tag{FH-C1.2}
\]

且

\[
\boxed{X^L=X^*\quad\text{对全部 }L\ge T-1.}
\tag{FH-C1.3}
\]

这个固定点逐行等于在线 source 的更新前预测 $v_t^*=W_{t-1}\phi_t$。进一步，允许 Gram 矩阵奇异，仍有

\[
\boxed{\|H_T^{-1}\|_2\le2,\qquad
\|I-H_T^{-1}\|_2\le1,\qquad
\|\mathbf e_t^\top H_T^{-1}\|_2\le\sqrt2.}
\tag{FH-C1.4}
\]

因而 $\|V^*\|_\kappa\le\|Y\|_\kappa$。任意候选输出 $\widetilde V$ 的归一化三角残差

\[
b=H_TD^{-1}\widetilde V-N_TU
\]

给出末槽证书

\[
\boxed{\|\widetilde v_T-v_T^*\|\le\sqrt{2\kappa_T}\,\|b\|_F.}
\tag{FH-C1.5}
\]

若 $b$ 用有限精度求值，其认证计算误差必须另加到右侧的残差半径。

**证明。** $H_T$ 为单位下三角，故唯一可逆。$N_T^T=0$，从零初值展开

\[
X^L=\sum_{j=1}^{L}(-1)^{j-1}N_T^jU,
\]

其中 $j\ge T$ 项全为零；固定点的有限 Neumann 展开是同一个和至 $j=T-1$，得到 (FH-C1.3)。这里不能仅从迭代矩阵幂为零说“$T-1$ 层”：减少一层还使用了零初值和强迫项本身含 $N_T$。逐行展开在线更新得

\[
W_{t-1}\phi_t=\sum_{s<t}\frac{K_{ts}}{\kappa_s}
(y_s-W_{s-1}\phi_s),
\]

与唯一三角解一致。

指数核的真实 Gram 满足 $\Gamma\succeq0$、$\Gamma_{tt}=1$，所以 $H_T+H_T^\top=I+\Gamma\succeq I$。对任意 $x$，$2\langle H_Tx,x\rangle\ge\|x\|^2$，从而 $\|H_Tx\|\ge\|x\|/2$。记 $J_T=H_T^{-1}$、$F_T=I-J_T$，则

\[
I-F_TF_T^\top=J_T\Gamma J_T^\top\succeq0.
\]

故 $\|F_T\|\le1$。$J_T$ 单位下三角，$F_T$ 严格下三角，同行对角与严格过去部分正交，给 $\|\mathbf e_t^\top J_T\|^2=1+\|\mathbf e_t^\top F_T\|^2\le2$。最后 $D^{-1}(\widetilde V-V^*)=J_Tb$，即得证书。证毕。

**边界。** $T=1$ 时 $V^0=V^*=0$，不需要读取任何标签、计算任何指数权重或执行一层。若初值任意，一般只可保证 $T$ 层。上述证明不涉及轨迹时间独立性。

## 2. FH-C2：实际严格过去覆写的有限稳定化

固定所有缓存 $\bar q,\bar Y$，对每个输出坐标采用

\[
\widehat r_s^\ell=\operatorname{fl}(\bar Y_s-\widehat V_s^\ell),\qquad
\widehat V_t^{\ell+1}
=\operatorname{seqsum}_{s=1}^{t-1}
\operatorname{fl}(\bar q_{ts}\widehat r_s^\ell).
\tag{FH-C2.1}
\]

要求：所有缓存静态；$\bar q_{tt}=1$ 直接精确赋值；首行直接写零；全零初值；每层所有行读取完整旧快照；来源按固定顺序 $1,\ldots,t-1$ 累加；每次运算有限且确定。残差可在每层预先缓存，或在各行重复计算，只要其类型、舍入和表达式完全相同。

**结论。** 第 $t$ 行自第 $t-1$ 层起逐位稳定，并等于用相同缓存、同一行公式与同一顺序执行的浮点顺序前代。因此

\[
\boxed{\widehat V^{L,p}=\widehat V^{\rm forward,p}
\quad\text{逐位相同，对全部 }L\ge T-1.}
\tag{FH-C2.2}
\]

同一结论对实际缓存的精确算术 $\bar V^L$ 成立。准备权重是否仍为某个 Gram 核、是否有下溢为零，不影响这个稳定化结论；这些问题影响准确度合同。

**证明。** 第 1 行从初始即为同一精确零。若前 $t-1$ 行在各自的 $s-1$ 层后已稳定，则从层 $t-2$ 起，第 $t$ 行将读到与前代完全相同的静态输入；在下一层按完全相同确定运算得到同一位模式，以后也相同。对 $t$ 归纳。证明没有使用舍入误差很小。有限性由 FH-C8 的独立范围条件保证，不能从“最终结果不大”代替验证。证毕。

**不适用对象。** 对保留旧自槽并执行两头相减的算术图，浮点代数不等价，不能调用本定理；其独立合同见 §10。

## 3. FH-C3：带噪残差与标签幅度接口

令 $E_t=W_g-W_t$、$e_t=E_{t-1}\phi_t$、$r_t=y_t-v_t^*=e_t+\xi_t$，以及

\[
S_n=\sum_{s=1}^{n}\frac{\|\xi_s\|^2}{\kappa_s},\qquad
A_T=\sqrt{a_0+S_{T-1}}+\sqrt{S_{T-1}}.
\tag{FH-C3.1}
\]

在本稿后文 $A_T$ 即题设的 $A_{\rm noise}$。则逐路径

\[
\boxed{\left\|P_{<T}(U-X^*)\right\|_F
=\left(\sum_{s<T}\frac{\|r_s\|^2}{\kappa_s}\right)^{1/2}
\le A_T,}
\tag{FH-C3.2}
\]

\[
\boxed{\|U\|_F\le U_T^\sharp:=\sqrt{(T-1)a_0}+\sqrt{S_{T-1}}.}
\tag{FH-C3.3}
\]

**证明。** 记 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$（与能量稿一致），则

\[
E_t=E_{t-1}P_t-\xi_t\phi_t^*/\kappa_t.
\]

两项在 Hilbert–Schmidt 内积中正交，因 $P_t\phi_t=0$，所以

\[
\|E_t\|_{\rm HS}^2
=\|E_{t-1}\|_{\rm HS}^2-\|e_t\|^2/\kappa_t
+\|\xi_t\|^2/\kappa_t.
\]

求和到 $T-1$ 得 $ \sum_{s<T}\|e_s\|^2/\kappa_s\le a_0+S_{T-1}$。对序列空间中的 $r=e+\xi$ 使用三角不等式即得 (FH-C3.2)。另有 $\|\mu_s\|/\sqrt{\kappa_s}\le\|W_g\|_{\rm HS}=\sqrt{a_0}$，对标签序列 $y=\mu+\xi$ 再用三角不等式即得 (FH-C3.3)。证毕。

注意 $Y_T=0$ 对应的人工残差为 $-v_T^*$，不属于真实已见残差，不能一起塞入 (FH-C3.2)。对于 $T=1$，过去残差实际为零；$A_T=\sqrt{a_0}$ 只是一个无需使用的保守界。

## 4. FH-C4：带噪强端点扰动定理

**假设。** 对各输出坐标 $i=1,\ldots,d$，近似终点满足

\[
(H_T+\Delta_i)\widehat X_i
=(N_T+\Delta_i)(U_i+e_{Y,i})+c_i,
\tag{FH-C4.1}
\]

其中 $\Delta_i$ 严格下三角，$\|\Delta_i\|_2\le h<1/2$，$(e_{Y,i})_T=0$，$ \sum_i\|e_{Y,i}\|^2\le\nu_Y^2$，$ \sum_i\|c_i\|^2\le\nu_{\rm abs}^2$。$c_i$ 只表示计算的加性缺陷，不是物理创新。

**结论。** 对任意已实现轨迹，

\[
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}\left[
\sqrt{\frac{2}{1-2h}}(hA_T+\nu_{\rm abs})
+\sqrt{\frac{1+2h}{1-2h}}\nu_Y\right].}
\tag{FH-C4.2}
\]

特别地，$h\le1/4$ 时，

\[
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}(2hA_T+\sqrt3\,\nu_Y+2\nu_{\rm abs}).}
\tag{FH-C4.3}
\]

**证明。** 令 $J_i=(H_T+\Delta_i)^{-1}$、$\alpha=1-2h>0$。由于

\[
(H_T+\Delta_i)+(H_T+\Delta_i)^\top\succeq\alpha I,
\]

有 $\|J_i\|\le2/\alpha$，且左右分别乘 $J_i,J_i^\top$ 得

\[
J_i+J_i^\top\succeq\alpha J_iJ_i^\top.
\]

$J_i$ 仍单位下三角。取第 $t$ 个对角元，得到 $\|\mathbf e_t^\top J_i\|^2\le2/\alpha$，同时 $\|\mathbf e_t^\top(I-J_i)\|^2\le2/\alpha-1$。

令 $w=P_{<T}(U-X^*)$。所有严格下三角 $\Delta_i$ 的最后一列为零。把 (FH-C4.1) 与精确固定点方程相减，准确得到

\[
\widehat X_i-X_i^*
=J_i\Delta_iw_i+(I-J_i)e_{Y,i}+J_ic_i.
\tag{FH-C4.4}
\]

取末行，先对 $i$ 平方求和，再对三类误差使用 Minkowski 不等式和 (FH-C3.2)，得到 (FH-C4.2)。没有引入额外的 $\sqrt d$，因为 $\nu_Y,\nu_{\rm abs},A_T$ 已是所有坐标的整体半径。$h\le1/4$ 时两个行范数因子分别不超过 $2,\sqrt3$。证毕。

这证明旧 NUM-07 的全部线性代数保持不变，原证明使用“所有标签由 $W_g$ 实现”的唯一位置须替换为 FH-C3，原 $A_g$ 必须变为 $A_T$。

## 5. FH-C5：实际准备误差与实际算术误差分别入账

记 $\mathfrak b_T=\sqrt{T(T-1)/2}$。假定实际缓存满足

\[
\left|\frac{\bar q_{ts}}{q_{ts}}-1\right|\le\rho_q\quad(s<t),
\qquad\bar q_{tt}=1,\qquad
\|D^{-1}(\bar Y-Y)\|_F\le\nu_Y.
\tag{FH-C5.1}
\]

数制采用确定的 round-to-nearest，精确可表示数再次舍入保持原值。基本算术及字段存储满足含全部下溢的合同

\[
\operatorname{fl}(x)=x(1+\delta)+\eta_{\rm abs},\quad
|\delta|\le u=2^{-p},\quad|\eta_{\rm abs}|\le\lambda_{\rm fp},
\quad\gamma_j=\frac{ju}{1-ju}.
\tag{FH-C5.2}
\]

要求 $(T+1)u<1$。设

\[
h_{\rm pre}=\mathfrak b_T\rho_q,\quad
h_{\rm op}=\mathfrak b_T(1+\rho_q)\gamma_{T+1},\quad
h=h_{\rm pre}+h_{\rm op}<1/2,
\tag{FH-C5.3}
\]

\[
\nu_{\rm abs}
=\lambda_{\rm fp}(1+\gamma_{T+1})(3+\rho_q)
\sqrt{\frac d{\kappa_-}\frac{T(T-1)(2T-1)}6}.
\tag{FH-C5.4}
\]

则 FH-C4 控制同图前代及全部 $L\ge T-1$ 的**总数值误差**。同时定义

\[
B_{\rm pre}=\frac{A_T+2\nu_Y}{1-2h_{\rm pre}}.
\]

准备和运算分别满足

\[
\boxed{\|\bar v_T^L-v_T^L\|
\le E_{\rm pre}:=\sqrt{\kappa_T}
\left[\sqrt{\frac2{1-2h_{\rm pre}}}\,h_{\rm pre}A_T
+\sqrt{\frac{1+2h_{\rm pre}}{1-2h_{\rm pre}}}\,\nu_Y\right],}
\tag{FH-C5.5}
\]

\[
\boxed{\|\widehat v_T^{L,p}-\bar v_T^L\|
\le E_{\rm op}:=\sqrt{\kappa_T}\sqrt{\frac2{1-2h}}
(h_{\rm op}B_{\rm pre}+\nu_{\rm abs}),\qquad L\ge T-1.}
\tag{FH-C5.6}
\]

**证明：有效系数与下溢计数。** 在稳定前代的一行一个坐标中，把每个真实差值 $ \bar Y_{si}-\widehat V_{si}$ 到最终顺序和的乘性舍入展开。每条路径至多经过 $T+1$ 次舍入，因此其乘性因子与 $1$ 的差不超过 $\gamma_{T+1}$。该坐标的有效下三角系数为 $\bar q_{ts}(1+\theta_{tsi})$，其中 $|\theta_{tsi}|\le\gamma_{T+1}$。

归一化后理想系数为 $\Gamma_{ts}$，且 $|\Gamma_{ts}|\le1$。准备扰动逐项不超过 $ \rho_q|\Gamma_{ts}|$，运算扰动逐项不超过 $ (1+\rho_q)\gamma_{T+1}|\Gamma_{ts}|$。以 Frobenius 范数控制谱范数，即得 (FH-C5.3)。有效系数可依赖实际数据和坐标，不要求各坐标拥有同一 $\Delta_i$。

令 $m=t-1$。每个差值的绝对误差最多为 $\lambda_{\rm fp}$，它还会乘以 $|\bar q_{ts}|$；每个乘法、加法各最多贡献一次 $\lambda_{\rm fp}$。所以一行一个坐标的物理加性余项至多

\[
\lambda_{\rm fp}(1+\gamma_{T+1})\left(\sum_{s<t}|\bar q_{ts}|+2m\right).
\]

归一化后，用 $ q_{ts}/\sqrt{\kappa_t}=\Gamma_{ts}/\sqrt{\kappa_s}$ 和 $ \kappa_t\ge\kappa_-$ 得每坐标至多 $ \lambda_{\rm fp}(1+\gamma_{T+1})(3+\rho_q)m/\sqrt{\kappa_-}$。对 $t,i$ 平方求和即得 (FH-C5.4)。这里所有 subtract、multiply、seqsum 的绝对下溢均已计入。

**证明：分账。** 令 $\Delta_{\rm pre}=D^{-1}(\bar{\mathsf Q}-\mathsf Q)D$，$A_{\rm pre}=H_T+\Delta_{\rm pre}$。精确准备终点满足 $A_{\rm pre}\bar X=(A_{\rm pre}-I)(U+e_Y)$，所以 FH-C4 取 $c=0,h=h_{\rm pre}$ 给 (FH-C5.5)。在前 $T-1$ 行，准备后的精确残差 $\bar w=P_{<T}(U+e_Y-\bar X)$ 满足下面的主块方程；此处下标 $<T$ 在方阵上取前 $T-1$ 阶主块，在向量/输出数组上取前 $T-1$ 行：

\[
(A_{\rm pre})_{<T}(\bar w-w)_{<T}
=(e_Y)_{<T}-(\Delta_{\rm pre})_{<T}w_{<T}.
\]

利用逆范数 $2/(1-2h_{\rm pre})$，得到 $ \|\bar w\|_F\le[A_T+2\nu_Y]/(1-2h_{\rm pre})=B_{\rm pre}$。

把实际方程与**实际缓存的精确方程**相减，

\[
\widehat X_i-\bar X_i
=(H_T+\Delta_{\rm pre}+\Delta_{{\rm op},i})^{-1}
(\Delta_{{\rm op},i}\bar w_i+c_i).
\]

其末行逆范数由总 $h$ 控制，得到 (FH-C5.6)。FH-C2 保证这些前代方程覆盖全部稳定深度尾。证毕。

**使用方式。** 若要分别报告准备/运算预算，要求 $E_{\rm pre}\le\varepsilon_{\rm pre}$、$E_{\rm op}\le\varepsilon_{\rm op}$，并令两预算之和不超过 $\varepsilon_{\rm num}$。若只需要总数值界，直接使用更紧的 FH-C4；不要把 FH-C4 的总界再与准备界相加。物理 $\xi_s$ 只通过真实输入及 $A_T,U_T^\sharp$ 进入；它不属于 $e_Y,c,\delta_\ell^{\rm comp}$。

## 6. FH-C6：字段、score 和指数函数的完整准备合同

以下给出一个可核查的准备图。若实际实现使用另一个准备图，FH-C5 仍可用，但必须另给 (FH-C5.1) 的有效证明，不能自动照抄本节的运算计数。

令 $n=2d$、$B_z\ge\max_{t\le T}\|z_t\|_\infty$、$G_1=\sum_{ij}|G_{ij}|$。先存储 $\bar z,\bar G,\bar Y$，固定顺序计算

\[
\widehat g_s=\operatorname{fl}(\bar G\bar z_s),\quad
\widehat h_{ts}=\operatorname{fl}(\bar z_t^\top\widehat g_s),\quad
\widehat\sigma_{ts}=\operatorname{fl}(\widehat h_{ts}-\widehat h_{ss}),\quad
\bar q_{ts}=\operatorname{exp}_p(\widehat\sigma_{ts}).
\tag{FH-C6.1}
\]

指数例程（包括写入缓存的最终转换）另满足

\[
\operatorname{exp}_p(x)=e^x(1+\delta_{\exp})+\eta_{\exp},\quad
|\delta_{\exp}|\le c_{\exp}u,\quad |\eta_{\exp}|\le\lambda_{\exp}.
\tag{FH-C6.2}
\]

基本加乘误差不能推出一个未知 exp 例程的函数误差。FMA、并行归约、BLAS、混合精度或多次转换改变了图时，应使用其真实计数；单独测得 mp80/mp160 输出吻合不等于认证该合同。

假设 $2nu<1$，定义以下全部可计算量：

\[
\epsilon_z=uB_z+\lambda_{\rm fp},\quad
\bar B=(1+u)B_z+\lambda_{\rm fp},\quad
\bar G_1=(1+u)G_1+n^2\lambda_{\rm fp},
\]

\[
\beta_{\rm in}=2\{G_1\epsilon_z(B_z+\bar B)
+\bar B^2(uG_1+n^2\lambda_{\rm fp})\},
\]

\[
\alpha_{\rm dot}=2n\lambda_{\rm fp}(1+\gamma_n),\quad H_b=\bar B^2\bar G_1,
\quad E_{\rm dot}=\gamma_{2n}H_b+\alpha_{\rm dot}[1+n\bar B(1+\gamma_n)],
\]

\[
\beta_{\rm ar}=2(1+u)E_{\rm dot}+2uH_b+\lambda_{\rm fp},
\qquad\beta_\sigma=\beta_{\rm in}+\beta_{\rm ar}.
\]

若 $0<q_-\le q_{ts}\le q_+$，则可取

\[
\boxed{\rho_q=e^{\beta_\sigma}(1+c_{\exp}u)-1+
\lambda_{\exp}/q_-,\qquad
\nu_Y=u\|U\|_F+\lambda_{\rm fp} L_Y,\quad
L_Y=\left(d\sum_{s<T}\kappa_s^{-1}\right)^{1/2}.}
\tag{FH-C6.3}
\]

**证明。** 固定真实 $G$，依次替换两个状态，再替换 $G$，一项双线性式的变化至多 $ G_1\epsilon_z(B_z+\bar B)+\bar B^2(uG_1+n^2\lambda_{\rm fp})$。score 有两项，故给 $\beta_{\rm in}$。长度 $n$ 的固定顺序点积误差满足

\[
|\operatorname{dot}_{\rm fl}(a,b)-a^\top b|
\le\gamma_n\sum_j|a_jb_j|+2n\lambda_{\rm fp}(1+\gamma_n).
\]

先逐行用于 matvec，再用于外层 dot，乘性因子由 $(1+\gamma_n)^2\le1+\gamma_{2n}$ 合并，加性项逐项累积即为 $E_{\rm dot}$。最后 score 减法给 $\beta_{\rm ar}$。若 $|\widehat\sigma-\sigma|\le\beta_\sigma$，指数的乘性变化与例程误差合并，再将指数绝对误差除以 $q_-$，即得 $\rho_q$。标签存储逐坐标使用 (FH-C5.2)，在加权 Frobenius 范数下三角不等式给 $\nu_Y$。证明允许所有阶段下溢，不要求存储后的 $\bar G$ 仍正定。证毕。

**实现侧的直接充分判据。** 对给定 $p,\lambda_{\rm fp},\lambda_{\exp},c_{\exp}$，先计算本节的 $\rho_q,\nu_Y$，再算 FH-C5 的 $h,\nu_{\rm abs}$。若 $2nu<1,(T+1)u<1,h\le1/4$，且

\[
\sqrt{\kappa_+}(2hA^\sharp+\sqrt3\,\nu_Y+2\nu_{\rm abs})
\le\varepsilon_{\rm num},
\tag{FH-C6.4}
\]

同时满足 FH-C8 范围条件，则 source 的全部 $L\ge T-1$ 满足总数值容差。其中 $A^\sharp\ge A_T$、$\|U\|_F$ 可换成已知 $U^\sharp$。这是硬件 fp32/fp64 可直接代入的充分条件；失败表示该界未认证该配置，不证明实际输出必然失准。

## 7. FH-C7：显式的 $p(T,R,b,a_0,\varepsilon_{\rm num})$ 充分选择

以下闭式条件比保留硬件实际下溢尺度的 FH-C6.4 更保守，但没有未定义的“足够大”。取 $T\ge2$，所有参数界事先固定。设

\[
\lambda_{\rm fp}\le u,\quad\lambda_{\exp}\le u,\quad
B_0=2B_z+1,\quad G_0=2G_1+n^2,
\]

\[
C_{\rm in}=G_1(B_z+1)(B_z+B_0)+B_0^2(G_1+n^2),
\]

\[
C_{\rm dot}=4n[B_0^2G_0+1+2nB_0],\quad
C_\sigma=2C_{\rm in}+4C_{\rm dot}+2B_0^2G_0+1,
\]

\[
C_q=2C_\sigma+2c_{\exp}+q_-^{-1},\qquad
C_h=(T-1)[C_q+4(T+1)],
\]

\[
L_\kappa=\sqrt{dT/\kappa_-},\quad
C_{\rm abs}=4[(T-1)q_++T]L_\kappa,
\]

\[
K_{\rm src}=\max\{2,4n,2C_\sigma,2c_{\exp},2C_q,2(T+1)\}.
\]

任意 $A^\sharp\ge A_T, U^\sharp\ge\|U\|_F, L_Y^\sharp\ge L_Y$，充分选择

\[
\boxed{
p\ge\left\lceil\log_2\max\left\{
K_{\rm src},\quad 4C_h,\quad
\frac{\sqrt{\kappa_+}
[2C_hA^\sharp+2C_{\rm abs}+\sqrt3(U^\sharp+L_Y^\sharp)]}
{\varepsilon_{\rm num}}
\right\}\right\rceil.
}
\tag{FH-C7.1}
\]

加上 FH-C8 的最大范围条件，它保证同图前代和全部 $L\ge T-1$ 的 $ \|\widehat v_T^{L,p}-v_T^*\|\le\varepsilon_{\rm num}$。

**证明。** $u\le1/K_{\rm src}$ 给 $\bar B\le B_0,\bar G_1\le G_0$、$\gamma_{2n}\le4nu$、$\alpha_{\rm dot}\le4nu$，因此 $ \beta_\sigma\le C_\sigma u\le1/2$。用 $e^x-1\le2x,e^x\le2\ (0\le x\le1/2)$，得 $ \rho_q\le C_qu\le1/2$。又 $ \gamma_{T+1}\le2(T+1)u\le1$，$ \mathfrak b_T\le T-1$，故

\[
h\le(T-1)[\rho_q+(1+\rho_q)\gamma_{T+1}]
\le C_hu\le1/4.
\]

对加性项也可用稍粗而简单的行界

\[
\nu_{\rm abs}\le
\lambda_{\rm fp}(1+\gamma_{T+1})
[(1+\rho_q)(T-1)q_++2T]L_\kappa
\le C_{\rm abs}u.
\]

标签项满足 $ \nu_Y\le u(U^\sharp+L_Y^\sharp)$。代入 FH-C4.3，正是 (FH-C7.1)。证毕。

### 7.1 有界过程合同中的全部参数代入

若 $\|z_1\|_G\le r_0$、$\|\xi_s\|\le b_s$，取

\[
R_T=r_0+\sum_{s<T}b_s,\quad
S^\sharp_T=\sum_{s<T}b_s^2,
\]

\[
\kappa_-=1,\quad\kappa_+=e^{R_T^2},\quad
q_-=e^{-2R_T^2},\quad q_+=e^{R_T^2/4},
\]

\[
B_z=\frac{R_T}{\sqrt{1-|\tau|}},\quad
G_1=2d(1+|\tau|),\quad
A^\sharp=\sqrt{a_0+S_T^\sharp}+\sqrt{S_T^\sharp},
\]

\[
U^\sharp=\sqrt{(T-1)a_0}+\sqrt{S_T^\sharp},\quad
L_Y^\sharp=\sqrt{d(T-1)}.
\tag{FH-C7.2}
\]

状态半径由 $C$ 的 $G$-等距性、$J^\top GJ=I$ 和三角不等式得到。核范围由 $ z_t^\top Gz_s-\|z_s\|_G^2\ge-2R_T^2$ 以及 $ z_t^\top Gz_s-\|z_s\|_G^2=\|G^{1/2}z_t\|^2/4-\|G^{1/2}z_s-G^{1/2}z_t/2\|^2\le R_T^2/4$ 得到。其余由 FH-C3。统一保证全部 $T\le H$ 可将本节 $T,R_T,S_T^\sharp$ 全部替换为 $H,R_H,S_H^\sharp$，其中 $S_H^\sharp=\sum_{s<H}b_s^2$。

若常数幅度为 $b$，就是 $R_T=r_0+(T-1)b$、$S_T^\sharp=(T-1)b^2$。因此旧固定尺度结论 $p_{\rm src}=2\log_2T+\log_2(1/\varepsilon_{\rm num})+O(1)$ 不可当作本过程的统一 $H\to\infty$ 结论：$q_-^{-1}=e^{2R_T^2}$、$\sqrt{\kappa_+}=e^{R_T^2/2}$ 已显式进入常数。

实际 $S_{T-1}$ 可用于评价器的逐路径证书，但未知创新实现值不送入预测器。事前选择硬件精度使用 $b_s$ 给出的上界，或下面固定置信水平的上界。

### 7.2 仅条件方差控制时的概率接口

在 V-MDS 下，设 $V_{H-1}=\sum_{s<H}\sigma_s^2$，取 $\alpha_R,\alpha_S>0$、$\alpha_R+\alpha_S<1$。状态最大值界和 Markov 不等式给事件

\[
\mathcal E=\left\{\max_{t\le H}\|z_t\|_G
\le r_0+\sqrt{V_{H-1}/\alpha_R},\quad
S_{H-1}\le V_{H-1}/\alpha_S\right\},
\]

\[
\Pr(\mathcal E)\ge1-\alpha_R-\alpha_S.
\tag{FH-C7.3}
\]

第二项用 $\kappa_s\ge1$、$\mathbb E\sum_{s<H}\|\xi_s\|^2\le V_{H-1}$。第一项可由旋转坐标下鞅 $M_n=\sum_{s\le n}O^{-s}G^{1/2}J\xi_s$ 的非负次鞅 $\|M_n\|^2$ 最大不等式直接得到；其末时二阶矩不超过 $V_{H-1}$。在参数公式中代入这两个确定上界，计算保证在 $\mathcal E$ 上同时成立。这是先证明逐路径结论、再取事件交集，不把全局未来状态事件加入条件信息后重新使用零均值。事件外未控制的指数核尾部不能被省略后宣称无条件期望精度。

## 8. FH-C8：前代范围、同步暂态范围和指数范围

有效位数、最小指数和最大指数是三个不同条件。以下范围同时覆盖舍入前的精确中间量和舍入后的存储值；指数函数内部运算安全仍属于 (FH-C6.2) 的例程合同。

### 8.1 最小指数

对渐进下溢二进制数制，若最小 normal 数为 $2^{e_{\min}}$，可以取 $ \lambda_{\rm fp}=2^{e_{\min}-p}$。给定所需 $ \lambda_{\rm fp}\le\lambda_{\rm req}$，充分选择

\[
e_{\min}\le\lfloor p+\log_2\lambda_{\rm req}\rfloor.
\tag{FH-C8.1}
\]

闭式 FH-C7 使用 $\lambda_{\rm fp}\le u$，故 $e_{\min}\le0$ 已足够；exp 仍单独要求 $\lambda_{\exp}\le u$。若采用 flush-to-zero，不能继续使用渐进下溢的 $\lambda_{\rm fp}$，必须使用该模式真实的绝对误差上界重新代入 FH-C6。若 $\rho_q\ge1$，稳定化仍可能成立，但本稿小扰动精度判据没有通过。

### 8.2 前代的残差与数值范围

在 FH-C5 的条件下定义

\[
\boxed{B_{\rm res}=
\frac{A_T+2\nu_Y+2\nu_{\rm abs}}{1-2h}.}
\tag{FH-C8.2}
\]

对每个已完成的严格过去前代前缀，其**尚未再次舍入的**准备标签残差 $ P_{<T}(U+e_Y-\widehat X)$ 的整体范数不超过 $B_{\rm res}$。再次执行差值舍入后的残差范数不超过 $ R_{\rm rnd}=(1+u)B_{\rm res}+\lambda_{\rm fp} L_\kappa$。若 $u\le1/2$、$\rho_q\le1$、$\gamma_{T+1}\le1$，可以取

\[
\boxed{
M_{\rm fwd}=4\sqrt{\kappa_+}\left[
\|U\|_F+\nu_Y+B_{\rm res}
+(1+\gamma_{T+1})(1+\rho_q)\sqrt T\,R_{\rm rnd}
\right]+4T\lambda_{\rm fp}.
}
\tag{FH-C8.3}
\]

**证明。** 在任一已完成前缀上，令 $\widehat w=U+e_Y-\widehat X$（只保留已揭晓过去行）。其方程为 $ (H+\Delta_i)\widehat w_i=U_i+e_{Y,i}-c_i$。减去 $Hw=U$，用逆范数 $2/(1-2h)$ 得

\[
\|\widehat w\|_F
\le A_T+\frac2{1-2h}(hA_T+\nu_Y+\nu_{\rm abs})
=B_{\rm res}.
\]

主子矩阵的谱范数和误差半径都不大于全矩阵界，所以同一常数覆盖每个前缀。差值再舍入给 $R_{\rm rnd}$。一行任一坐标的绝对乘积和满足

\[
\sum_{s<t}|\bar q_{ts}\widehat r_{si}|
\le(1+\rho_q)\sqrt{\kappa_t}
\sum_{s<t}|\Gamma_{ts}|\frac{|\widehat r_{si}|}{\sqrt{\kappa_s}}
\le(1+\rho_q)\sqrt{\kappa_+T}\,R_{\rm rnd}.
\]

部分顺序和使用同一个绝对和上界，再计入乘加的相对因子和绝对误差；输入、差值、输出由 $\|U\|_F+\nu_Y+B_{\rm res}$ 覆盖。常数 $4$ 提供舍入前中间量的余量，得到 (FH-C8.3)。这里没有使用未完成的第 $t$ 行残差来约束它自己的计算。证毕。

旧 C.39 的结构因此保留，必须将其 $A_g$ 换成 $A_T$，并同步使用带噪 $\|U\|_F$。

### 8.3 同步层的暂态范围

前代的多项式残差范围不能直接用于未稳定的同步暂态。给出一个独立、较保守但自含的范围：若 $\rho_q\le1$、$\gamma_{T+1}\le1$，令

\[
a=2(1+\rho_q)q_+,\quad
Y_b\ge\|\bar Y\|_{\max},\quad
V_b=(Y_b+3\lambda_{\rm fp})(1+a)^{T-1},
\]

\[
\boxed{M_{\rm sync}
=16[1+T(1+\rho_q)q_+]
(Y_b+V_b+T\lambda_{\rm fp}+\lambda_{\rm fp}).}
\tag{FH-C8.4}
\]

它覆盖零初值的所有同步层，包括稳定化前的差值、乘积和部分和。可以用更细的旧 C.38 代替，但不得用 $M_{\rm fwd}$ 代替同步暂态范围。

**证明。** 有效系数展开及每行绝对缺陷计数给，对任意层、任意坐标，

\[
|\widehat V_t^{\ell+1}|
\le a\sum_{s<t}|\widehat V_s^\ell|
+(t-1)\{aY_b+2\lambda_{\rm fp}[(1+\rho_q)q_++2]\}.
\]

由于 $q_+\ge1$，大括号不超过 $a(Y_b+3\lambda_{\rm fp})$。按行归纳，利用几何级数，得到

\[
\sup_\ell|\widehat V_t^\ell|
\le(Y_b+3\lambda_{\rm fp})[(1+a)^{t-1}-1]\le V_b.
\]

差值由 $2(Y_b+V_b)+\lambda_{\rm fp}$ 控制，乘积再乘缓存系数上界 $(1+\rho_q)q_+$，任一部分和最多 $T-1$ 项，乘加的相对因子至多 $2$。这些逐项上界被 (FH-C8.4) 覆盖。整个论证按行使用严格过去依赖，不需要先假设全深度幅值有界。证毕。

### 8.4 准备范围与避免循环假设

用 FH-C6 的量，设

\[
W_{\max}=(1+\gamma_n)\bar B\bar G_1+\alpha_{\rm dot},\quad
H_{\max}=H_b+E_{\rm dot},\quad
S_{\max}=2(1+u)H_{\max}+\lambda_{\rm fp},
\]

\[
Q_{\max}=q_+e^{\beta_\sigma}(1+c_{\exp}u)+\lambda_{\exp},
\]

\[
\boxed{M_{\rm prep}=4\max\{1,Y_b,\bar B,\bar G_1,
W_{\max},H_{\max},S_{\max},Q_{\max}\}.}
\tag{FH-C8.5}
\]

这里 source 不计算行分母，无需把 row 的 $Z_{\max}$ 加进来。若 $Y_{\max}\ge\|Y\|_{\max}$，可事前取 $Y_b=(1+u)Y_{\max}+\lambda_{\rm fp}$。本过程的已见 $y_s=x_{s+1}$ 已包含在 $z_{s+1}\ (s<T)$ 中，所以在半径 $R_T$ 下可取 $Y_{\max}=B_z$，无需使用当前未揭晓 $y_T$。

准备范围逐项来自绝对点积和界，所以覆盖 matvec/dot 的部分和；指数输出还需外部函数合同。令数制最大有限数为 $F_{\max}$。前代实现充分要求

\[
F_{\max}>\max\{M_{\rm prep},M_{\rm fwd}\};
\]

实际执行同步层则要求 $ F_{\max}>\max\{M_{\rm prep},M_{\rm sync}\}$。采用最大 normal 指数 $e_{\max}$ 的二进制格式，其最大有限数为 $(2-2^{1-p})2^{e_{\max}}$；可直接检查该数值，或保守选 $2^{e_{\max}}>M$。

这些条件用“首次可能溢出之前”的前缀归纳证明：前面有限操作已有合同，推导出的上界同时约束下一步舍入前值且严格小于可表示范围，故所谓首次溢出不能发生。不能先假设没有溢出，再以最终幅值小作为证明。前代与同步层可拥有相同终点和精度保障，却有不同暂态范围与计算代价。

## 9. FH-C9：任意有限层缺陷的传播与反馈闭合

本节补齐非稳定层数以及其他已声明计算图的接口。对相同缓存数据，设精确层为 $ \bar X^{\ell+1}=\bar M\bar X^\ell+\bar b$，实际层在**同一个旧状态**上的运算缺陷为 $ \delta_\ell^{\rm comp}=\widehat X^{\ell+1}-(\bar M\widehat X^\ell+\bar b)$。则对所有有限 $L$，

\[
\boxed{d^L=\bar M^Ld^0+
\sum_{\ell=0}^{L-1}\bar M^{L-1-\ell}\delta_\ell^{\rm comp},
\quad d^\ell=\widehat X^\ell-\bar X^\ell.}
\tag{FH-C9.1}
\]

它由逐层代入归纳得到，不要求缺陷独立、无偏或不依赖状态。

对 source，$\bar M=-\bar N$，若 $ \varrho=\max_{s<t}|\Gamma_{ts}|\le1$，令 $ \bar\varrho=(1+\rho_q)\varrho$。严格因果路径计数给

\[
\|\bar M^k\|_2\le\bar\varrho^k{T-1\choose k}\ (0\le k<T),
\quad \bar M^T=0,
\]

\[
G_L^{\rm src}=\sum_{k=0}^{\min(L-1,T-1)}
\bar\varrho^k{T-1\choose k}.
\tag{FH-C9.2}
\]

证明是每条 $k$ 步路径严格递增，行列中的路径数均至多 ${T-1\choose k}$，再用 $ \|A\|_2\le\sqrt{\|A\|_1\|A\|_\infty}$。零初值且每层 $ \|\delta_\ell^{\rm comp}\|_F\le\delta$ 时，输出运算误差至多 $ \sqrt{\kappa_T}G_L^{\rm src}\delta$。此通用路径界可能很大；它没有推翻 FH-C5 更强的静态终点界。

更一般地，仍假设相同比较初值，即 $d^0=0$。若所有所需层的精确状态满足 $ \|\bar X^\ell\|_F\le\mathcal V$，状态和末行的累计传播增益分别为 $\mathfrak G,\mathfrak G^{\rm out}$，并有局部合同

\[
\|\delta_\ell^{\rm comp}\|_F
\le\eta_p\|\widehat X^\ell\|_F+\zeta_p,
\quad\eta_p\mathfrak G<1,
\]

则

\[
\boxed{\sup_{\ell\le L}\|d^\ell\|_F
\le\frac{\mathfrak G(\eta_p\mathcal V+\zeta_p)}{1-\eta_p\mathfrak G},\qquad
\|d_T^L\|\le
\frac{\mathfrak G^{\rm out}(\eta_p\mathcal V+\zeta_p)}{1-\eta_p\mathfrak G}.}
\tag{FH-C9.3}
\]

物理末槽还需乘 $\sqrt{\kappa_T}$。证明令有限层最大误差为 $E$，从 (FH-C9.1) 得 $ E\le \mathfrak G[\eta_p(\mathcal V+E)+\zeta_p]$，移项，再将同一缺陷界代回末行。若和理想数据比较，把静态准备造成的局部差异也计入该比较的缺陷，不能又加一次同一准备项。

### 9.1 row(source) 的实际层数

精确 matched row(source) 使用相同正权重与共同分母 $ Z_t=\sum_{s\le t}q_{ts}\ge1$，其归一化迭代矩阵为 $ M_{\rm row}=I-D_Z^{-1}H_T$。固定点方程仍是 $H_TX=N_TU$，但对角通常非零，不能调用 $T-1$ 层终止。

为给出一个可独立核查的充分层数，令 $ Z_*\ge\max_tZ_t$、$ \rho_0=1-1/Z_*<1$，对 $T\ge2$（正核保证 $Z_*>1$）定义

\[
\mathcal B_k=\sum_{j=0}^{\min(k,T-1)}
{k\choose j}\rho_0^{k-j}\varrho^j{T-1\choose j}.
\tag{FH-C9.4}
\]

则 $ \|M_{\rm row}^k\|\le\mathcal B_k\to0$，因此零初值深度误差满足

\[
\boxed{\|v_T^L-v_T^*\|
\le\sqrt{\kappa_T}\,\mathcal B_L\,U^\sharp.}
\tag{FH-C9.5}
\]

可以选择任一满足右侧不超过 $\varepsilon_{\rm depth}$ 的整数 $L$。这是显式、可计算且必在有限 $L$ 通过的条件。证明将 $M_{\rm row}=D_0+L_0$ 展开成有序词；含 $j$ 个严格下三角因子的词至多 ${k\choose j}$ 个，逐项绝对值由 $ \rho_0^{k-j}|N_T|^j$ 控制，$j\ge T$ 全为零，使用前述路径界即得结论。各项是固定次数多项式乘严格衰减指数，故趋零。误差等于 $-M_{\rm row}^LX^*$，再用 FH-C1 的 $ \|X^*\|\le\|U\|$。

更紧的现成预算是旧 C.8–C.15 的 $c_T^{\rm out},\mathfrak r_T$：它们的证明只用实际正 Gram 与行分母，所以仍可直接使用

\[
L\ge\left\lceil
\frac{\log_+(\sqrt{\kappa_T}c_T^{\rm out}U^\sharp/\varepsilon_{\rm depth})}
{\log(1+1/(4Z_*))}\right\rceil.
\tag{FH-C9.6}
\]

旧 C.31–C.35 的 row 准备/局部反馈公式也原样保留，所有 $ \|U\|,\mathcal V=(1+c_T^{\rm state})\|U\|$ 换成实际带噪标签范数或 $U^\sharp$，所有半径用本前缀参数。row 需要额外检查分母 $ \theta_Z<1$、系数 $ \rho_A$、反馈 $ \eta_p\mathfrak G_T<1$ 和对应范围，不属于 source 的简化条件。

两行反例清楚区分：若 $q=q_{21}>0$、$y_1\ne0$，则 $ v_2^L=qy_1[1-(q/(1+q))^L]$，误差为 $ -qy_1(q/(1+q))^L$，任何有限 $L$ 都未精确终止。旧有特殊无噪有限频轨道的 C.17 深尾条件不因有限过程噪声自动满足。

## 10. 保留自槽双头图：仅使用独立 C.42 合同

若实现先分别算标签头和预测头，再做 $ \operatorname{fl}(\operatorname{fl}(V-N_{\rm head})+P_{\rm head})$ 或另一个明确括号顺序，旧自槽仍参与舍入。即使实数算式可化成严格过去覆写，也不能宣称逐位 $T-1$ 层稳定。

令 $\mathfrak a_T=\sqrt{T(T+1)/2}$、$\mathfrak b_T=\sqrt{T(T-1)/2}$、$ \gamma=\gamma_{T+3}$，要求 $(T+3)u<1$。旧 C.42 给

\[
\eta_p^{\rm dual}=\rho_q\mathfrak b_T+\gamma[1+(1+\rho_q)\mathfrak a_T],
\]

\[
\zeta_p^{\rm dual}
=\mathfrak b_T[\rho_q+\gamma(1+\rho_q)]\|U\|_F
+(1+\gamma)(1+\rho_q)\mathfrak b_T\nu_Y,
\]

加性下溢再加 $ \nu_{\rm dual}=\lambda_{\rm fp}(1+\gamma)(4T+2)L_\kappa$。该公式逐项分析原两头运算图，仍不要求标签无噪；带噪变化是 $ \|U\|_F\le U^\sharp$。取 $ B_{\rm src}=(1+\varrho)^{T-1}$、$ \mathcal V_{\rm src}=(1+B_{\rm src})U^\sharp$，再用 FH-C9/旧 C.42a–b 的反馈及范围合同。它可能比严格过去覆写需要更多有效位数和范围，本稿主 pilot 不把二者混为一个实现。此节只复用旧合同，不引入新的稳定层步长或在线增益。

## 11. FH-C10：同一物理单位下的端点、RMS 和真实下一状态风险

对任何一条轨迹和同一查询位置，三角不等式准确给

\[
\boxed{\|\widehat v_T^{L,p}-\mu_T\|
\le\|v_T^*-\mu_T\|
+\|v_T^L-v_T^*\|
+\|\bar v_T^L-v_T^L\|
+\|\widehat v_T^{L,p}-\bar v_T^L\|.}
\tag{FH-C10.1}
\]

source $L\ge T-1$ 时深度项为零。对末槽目标 $\varepsilon$，先取得适用的末槽学习上界 $\varepsilon_{\rm learn}$，再分配非负预算 $ \varepsilon_{\rm learn}+\varepsilon_{\rm depth}+\varepsilon_{\rm pre}+\varepsilon_{\rm op}\le\varepsilon$，最后用 FH-C5/6/8 检查数值预算。仅有平均学习界不能宣称这个末槽预算已通过。

若目标是 $H$ 次预测的时间平均 RMS，定义 $ \mathcal A_H=H^{-1}\sum_{t\le H}\|\mu_t-v_t^*\|^2$，以及各类误差序列的 RMS 为 $D_H,P_H,C_H$。序列 Hilbert 空间中的 Minkowski 不等式给

\[
\boxed{\left(\frac1H\sum_{t\le H}\|\mu_t-\widehat v_t\|^2\right)^{1/2}
\le\sqrt{\mathcal A_H}+D_H+P_H+C_H.}
\tag{FH-C10.2}
\]

所以平方风险的正确上界是 $ (\sqrt{\mathcal A_H}+D_H+P_H+C_H)^2$，包含交叉项；不能把四个范数预算直接称为平方风险。若只认证总数值 RMS $N_H^{\rm num}$，用 $ P_H+C_H$ 换成 $N_H^{\rm num}$，不要重复相加。

在 B-PATH/B-MDS 的确定范围下，将 FH-C3 的能量恒等式求和到 $H-1$，再用 $\|E_{H-1}\phi_H\|^2/\kappa_H\le\|E_{H-1}\|_{\rm HS}^2$，得到 $\sum_{t\le H}\|e_t\|^2/\kappa_t\le a_0+S_{H-1}$。故 $\mathcal A_H\le\kappa_+(a_0+\sum_{s<H}b_s^2)/H=:B_H^{\rm stat}$。source 使用精确稳定深度，并统一认证数值 RMS 不超过 $\varepsilon_{\rm num}$，则路径平均干净平方误差至多

\[
\boxed{(\sqrt{B_H^{\rm stat}}+\varepsilon_{\rm num})^2.}
\tag{FH-C10.3}
\]

如果这一统计上界已经耗尽目标预算，提高 $p$ 不能使**该充分证书**通过；这表示现有统计上界不够强，不自动证明真实学习误差一定超过目标。当前任务不从该保守界推出长期一致性。

在 B-MDS/V-MDS 下，只要预测实现及其精度选择对 $ \mathcal F_t^-$ 可测且相关二阶矩有限，

\[
\boxed{\mathbb E[\|y_t-\widehat v_t\|^2\mid\mathcal F_t^-]
=\|\mu_t-\widehat v_t\|^2+s_t^2.}
\tag{FH-C10.4}
\]

证明展开 $ y_t-\widehat v_t=(\mu_t-\widehat v_t)+\xi_t$，条件零均值消去交叉项。逐路径交叉项一般不为零。这一分解把当前不可预测创新计一次；过去创新已经包含在学习项和数值敏感度中。由确定的 (FH-C10.3) 可进一步得到平均真实下一状态风险至多 $ (\sqrt{B_H^{\rm stat}}+\varepsilon_{\rm num})^2+V_H/H$。仅在高概率事件上认证的范围不自动给此无条件期望结论。证毕。

## 12. FH-C11：存储与计算量合同

这里按有限维实际数值标量计数，不把分析用的 $D,\Gamma$ 或无限 RKHS 算子当作实现内存。设 $m_T=T(T-1)/2$、$n=2d$。一个明确、无隐藏全矩阵副本的缓存实现使用下列缓冲区：

| 缓冲区 | 标量数 | 用途 |
| --- | ---: | --- |
| 严格过去权重 $\bar q_{ts},s<t$ | $m_T$ | 静态缓存；对角 $1$ 由常量表示 |
| 状态字段 $\bar z_t$ | $nT$ | 当前及过去查询字段 |
| 度量 $\bar G$ | $n^2$ | 若按稀疏结构存储，可进一步减少 |
| 准备临时 $\widehat g_s$ 与 $\widehat h_{ss}$ | $nT+T$ | 准备完权重后可释放 |
| 已见标签 | $d(T-1)$ | 不含当前标签；末槽零为常量 |
| 同步新旧状态 | $2dT$ | 保证全旧快照读取 |
| 每层残差缓存 | $d(T-1)$ | 可选；重复同一残差运算时可省 |
| 单行输出累加器 | $d$ | 固定来源顺序 |

若这些缓冲区同时存在，峰值不超过

\[
\boxed{m_T+2nT+n^2+(4T-1)d+T}
\tag{FH-C11.1}
\]

个数值标量，另加索引和元数据。若实际程序保留完整 $T\times T$ 矩阵、多个 dtype 副本或整段层轨迹，必须如实额外计数，不能仍使用此紧凑布局的常数。每个标量的存储位数包含符号、指数和尾数；不能将内存直接写作“标量数乘 $p$”而漏掉指数范围成本。常见 fp32/fp64 数据负载分别为每标量 4/8 字节，$p=24/53$ 只表示有效位数。

所列准备图需要 $O(n^2T+nT^2)$ 次基本运算和 $m_T$ 次指数调用。缓存残差时每同步层至多 $d(T-1)$ 次差值、$dm_T$ 次乘法、$dm_T$ 次加法，故 $O(dT^2)$；$L=T-1$ 的直接同步模拟共 $O(dT^3)$。采用同图顺序前代时，只需要单状态缓冲和已完成残差，行乘加总计 $O(dT^2)$，得到 FH-C2 证明的同一浮点终点。权重缓存仍为 $O(T^2)$，前代节省的是层计算与状态副本，不是自动消除所有权重内存。

**证明。** 缓冲区表逐项相加即得 (FH-C11.1)。准备计数来自 $T$ 次 $n\times n$ matvec、$m_T+T$ 次长度 $n$ dot 与 $m_T$ 个严格过去指数；层/前代计数逐项数加乘即可。采用不缓存残差的行局部图时，每项再做一次减法，仍为同阶，且 FH-C5 的路径计数已涵盖此情况。浮点同终点来自 FH-C2，不从操作数量估计推断。证毕。

## 13. 旧结论逐条复用表与交付限制

| 旧来源 | 任意已实现过程前缀上的状态 | 必要修改或边界 |
| --- | --- | --- |
| NUM-01 / C.2–C.4 | 原样逐路径保留；FH-C1 给自含证明 | Gram 是真实指数核的 Gram；准备后矩阵不默认仍为 Gram |
| F-DEP2、source $T-1$ 深度 | 原样保留 | 零初值、$\eta=1$、严格过去强迫；任意初值一般 $T$ 层 |
| NUM-02 任意缺陷路径传播 | 原样保留 | 明确与哪个固定数据层映射比较；对缓存矩阵用 $\bar\varrho$ |
| NUM-03 matched row 全深度传播 | 原样逐路径保留 | 正核、共同分母、自项匹配；不是 source 的有限终止 |
| NUM-04 / C.15 一般充分深度 | 保留 | $\|Y\|_\kappa$ 换成真实含噪值或 $U^\sharp$；半径依赖 $H$ |
| C.16/C.37 固定尺度渐近 | 仅在其固定尺度假设下保留 | 不把 $R_H$ 随 $H$ 增长的过程说成固定尺度 |
| C.17 特殊紧致有限频轨道 | 不自动移植 | 过程噪声改变轨道；须另证明原轨道条件 |
| NUM-05 状态反馈闭合 | 原样保留 | 局部常数、理想状态幅值使用新 $U^\sharp,R_H$ |
| NUM-06 浮点有限稳定化 | 原样保留；FH-C2 | 静态缓存、旧快照、固定顺序、精确首零/对角一、有限确定运算 |
| NUM-07 / C.24–25 强端点 | 已完成带噪扩展；FH-C4–5 | $A_g\to A_T$；只用严格过去真实残差 |
| C.26–36 准备与闭式精度 | 算术推导保留；FH-C5–7 | $A_T,U^\sharp,R_H,q_\pm,\kappa_\pm$ 全部重代入；exp 有独立合同 |
| C.38 同步范围 | 结构保留；另给 FH-C8.4 的自含范围 | 使用真实带噪标签幅值；不能用前代范围替代同步暂态 |
| C.39 前代范围 | 已重证；FH-C8.2–3 | 残差半径 $A_g\to A_T$，标签范数同步更新 |
| C.42 保留自槽双头 | 独立合同保留 | 不享有 FH-C2；小增益/范围单独检查 |
| NUM-08 合成输出 | 已扩展为 FH-C10 | 学习/深度/准备/运算同前缀同单位；平方风险有交叉项，当前创新单列 |

**本交付已经完成的数学工作：** 任意已实现过程前缀上的固定点与深度定理、实际确定性有限稳定化、带噪强端点证明、准备/运算分账、显式有效位数与上下范围选择、一般传播与 row 边界、RMS 合成及存储计数。

**仍需由实现或独立审阅提供的证据：** 实际准备图与运算图是否逐项符合声明；指数例程与下溢模式的认证合同；具体 fp32/fp64 实例是否通过充分不等式；独立数学复核的结论。浮点 fixture 或 pilot 的逐位吻合可检验实现与图的一致性，但不替代上述前提，也不将参考精度收敛检查提升为严格误差证书。
