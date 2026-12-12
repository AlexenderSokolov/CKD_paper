# 有限时域过程噪声：source 能量、因果预算与恢复条件

**日期：2026-12-12。范围：P2，并提供 P3/P4 的学习接口。状态：下列结论已给出完整解析证明并完成作者自查；独立数学复核已通过，见 reviews/P2_P3_independent_review.md。未以实验替代证明。**

本稿只研究同一系统的一条真实受扰轨迹、有限整数时域 \(H\ge1\)、精确观测、精确算术和单位在线增益 source。\(\eta\) 是层步长，不是本稿的在线增益。未来输入由过去创新产生；不采用独立重启假设。

## 0. 来源、对象与量词

- **[SPEC]** [本轮模型规范](../../../docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md)，M1–M7，固定本稿的系统、目标、时序和噪声合同。
- **[OLD-N]** [旧噪声准备稿](../../../evidence/CKD_Noise_Preparation_2026-12-12.md)，N.2–N.4 提供一般增益和单位增益的一步代数起点；N.5 的独立重启闭合不用于本稿。
- **[OLD-0]** [无噪统一稿](../../../evidence/CKD_Noiseless_Unified_2026-12-12.md)，F.3–F.5、R0–R2 提供固定 Fock 表示、指定目标及无噪投影分解。本稿重新证明实际需要的有限时域结论。

固定 \(d\ge1\)、\(|\tau|<1\)、\(Q\in O(d)\)，令

\[
G=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\quad
B=[\tau(Q-I)\ \ Q],\quad
C=\begin{pmatrix}\tau(Q-I)&Q\\I&0\end{pmatrix},\quad
J=\binom I0.
\]

真实轨迹为

\[
z_t=(x_t,x_{t-1}),\qquad z_{t+1}=Cz_t+J\xi_t,\qquad
y_t=x_{t+1}=Bz_t+\xi_t,\quad 1\le t\le H.
\]

写 \(R=G^{1/2}\)。在实对称 Fock 空间
\(\mathcal H=\bigoplus_{k\ge0}\operatorname{Sym}^k(\mathbb R^{2d})\) 中，

\[
\phi_G(z)=\bigoplus_{k\ge0}\frac{(Rz)^{\otimes k}}{\sqrt{k!}},\quad
\langle\phi_G(z),\phi_G(q)\rangle=e^{z^\top Gq},\quad
\kappa_t=\|\phi_t\|^2=e^{\|z_t\|_G^2}\ge1.
\]

\(\pi_1\) 读取一次块。指定目标及其能量为

\[
W_g=BR^{-1}\pi_1,\qquad W_g\phi_t=\mu_t:=Bz_t,
\qquad a_0=\|W_g\|_{\rm HS}^2=\frac d{1-\tau^2}.
\tag{L.0}
\]

这里不以轨道上更小范数的延拓替换 \(W_g\)。上述常数可直接核对：

\[
G^{-1}=\frac1{1-\tau^2}
\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix},\qquad
BG^{-1}B^\top=\frac1{1-\tau^2}I_d.
\tag{L.1}
\]

故同时有 \(\|BR^{-1}\|_{\rm op}=(1-\tau^2)^{-1/2}\)。Fock 级数的范数平方为 \(e^{\|Rz\|^2}\)，一次块为 \(Rz\)，所以特征、表示及 HS 范数公式均良定。所有输出向量使用欧氏范数，算子使用 Hilbert–Schmidt 范数；\(\|\cdot\|_{\rm op}\) 单独标明。

时序满足 \(\mathcal F_t^-\subseteq\mathcal F_t\subseteq\mathcal F_{t+1}^-\)，\(z_t,W_{t-1}\) 对 \(\mathcal F_t^-\) 可测。先预测，再揭晓 \(y_t\)，最后更新：

\[
v_t^*=W_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{(y_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t},\qquad W_0=0.
\tag{L.2}
\]

定义

\[
E_t=W_g-W_t,\quad e_t=\mu_t-v_t^*=E_{t-1}\phi_t,\quad
r_t=y_t-v_t^*=e_t+\xi_t,
\]
\[
a_t=\|E_t\|_{\rm HS}^2,\quad
n_t=\frac{\|e_t\|^2}{\kappa_t},\quad
i_t=\frac{\|\xi_t\|^2}{\kappa_t},\quad
\mathcal N_n=\sum_{t=1}^n n_t,\quad S_n=\sum_{t=1}^n i_t,
\quad \mathcal N_0=S_0=0.
\tag{L.3}
\]

下文每个逐路径命题适用于任意已实现的有限向量创新，不要求无偏、有界或独立。概率命题另注明 B-MDS 或 V-MDS：
\(\mathbb E[\xi_t\mid\mathcal F_t^-]=0\)，
\(s_t^2=\mathbb E[\|\xi_t\|^2\mid\mathcal F_t^-]\le\sigma_t^2\)，
\(V_n=\sum_{s\le n}\sigma_s^2\)。\(s_t^2,\sigma_t^2\) 是整个 \(d\) 维向量的总能量，不是每坐标方差。

## 1. FH-L1：单位增益的逐路径能量与同槽拟合

**定理 FH-L1。** 对上述任意有限已实现轨迹和每个 \(1\le t\le H\)，令

\[
\nu_t=\phi_t/\sqrt{\kappa_t},\qquad P_t=I-\nu_t\nu_t^*.
\]

则

\[
E_t=E_{t-1}P_t-\frac{\xi_t\nu_t^*}{\sqrt{\kappa_t}},
\qquad
\boxed{a_t=a_{t-1}-n_t+i_t.}
\tag{L.4}
\]

因此对每个 \(0\le n\le H\)，

\[
\boxed{a_n+\mathcal N_n=a_0+S_n.}
\tag{L.5}
\]

此外，\(n_t\le a_{t-1}\)，\(a_t\le a_0+S_t\)，并且

\[
W_t\phi_t=y_t,\qquad E_t\phi_t=-\xi_t.
\tag{L.6}
\]

**证明。** 由 \(e_t=E_{t-1}\phi_t\) 直接代入更新，得 (L.4) 的算子式。\(P_t\) 和 \(\nu_t\nu_t^*\) 为互补正交投影，故

\[
\|E_{t-1}P_t\|_{\rm HS}^2
=a_{t-1}-\|E_{t-1}\nu_t\|^2=a_{t-1}-n_t.
\]

\(E_{t-1}P_t\nu_t=0\)，所以它与 \(\xi_t\nu_t^*/\sqrt{\kappa_t}\) 的 HS 内积逐路径等于零；后者的 HS 范数平方为 \(i_t\)。这证明能量式，没有使用条件均值或噪声交叉项的平均消失。对 \(t\) 求和得 (L.5)。不等式 \(n_t\le a_{t-1}\) 来自单位方向上的作用不超过 HS 范数；其余能量上界由非负性得出。更新式乘以 \(\phi_t\) 即得 (L.6)。证毕。

**时序解释。** (L.6) 是揭晓标签并更新后的当前样本拟合。在线预测误差是更新前的 \(e_t\) 或 \(r_t\)，不能用 (L.6) 将该步预测误差置零。

**增益边界。** 若改成在线增益 \(\omega_t\)，直接展开得到

\[
a_t=a_{t-1}-\omega_t(2-\omega_t)n_t
-2\omega_t(1-\omega_t)\frac{\langle e_t,\xi_t\rangle}{\kappa_t}
+\omega_t^2 i_t.
\tag{L.7}
\]

因此本稿的逐路径无交叉项能量和后续资源分配证明使用 \(\omega_t=1\)；不能仅因层实现取 \(\eta=1\) 就替换在线算法。

**来源与状态。** [OLD-N] N.4 的有限轨迹直接证明；证明已展开，适用范围比 MDS 更宽。

## 2. FH-L2：严格过去预算及归一化期望

**定理 FH-L2。** 对所有有限 \(H\ge1\)，逐路径成立

\[
\boxed{\mathcal N_H\le a_0+S_{H-1}.}
\tag{L.8}
\]

更准确地，令 \(c_H=\|E_{H-1}P_H\|_{\rm HS}^2\)，则

\[
\boxed{\mathcal N_H=a_0+S_{H-1}-c_H.}
\tag{L.9}
\]

对任一位置 \(t\)，亦有 \(n_t\le a_0+S_{t-1}-\mathcal N_{t-1}\)。在 V-MDS（故也在 B-MDS）下，各归一化量可积，且

\[
\mathbb E[a_t\mid\mathcal F_t^-]
=a_{t-1}-n_t+\frac{s_t^2}{\kappa_t},
\tag{L.10}
\]
\[
\boxed{
\mathbb E\mathcal N_H
\le a_0+\sum_{s<H}\mathbb E\frac{s_s^2}{\kappa_s}
\le a_0+V_{H-1}.}
\tag{L.11}
\]

相应的更新至 \(H\) 的精确期望恒等式为

\[
\mathbb E a_H+\mathbb E\mathcal N_H
=a_0+\sum_{s\le H}\mathbb E\frac{s_s^2}{\kappa_s}.
\tag{L.12}
\]

**证明。** 只将 (L.5) 求和至 \(H-1\)：
\(a_{H-1}+\mathcal N_{H-1}=a_0+S_{H-1}\)。再用
\(n_H=a_{H-1}-c_H\)，即得 (L.9) 和 (L.8)。这一证明没有使用 \(\xi_H\)，也不需要执行第 \(H\) 次更新。

在 V-MDS 下，\(\mathbb E i_t\le\mathbb E\|\xi_t\|^2\le\sigma_t^2\)。由 \(a_t\le a_0+S_t\) 和 (L.5)，全部 \(a_t,n_t,S_t\) 可积。对 (L.4) 在原 \(\mathcal F_t^-\) 下取条件期望，使用 \(\kappa_t\) 的可测性得 (L.10)；对 (L.8)、(L.5) 取期望及塔式法则即得 (L.11)–(L.12)。证毕。

**条件使用的精确边界。** 因单位增益已逐路径消去了交叉项，(L.10)–(L.12) 实际只需要条件二阶矩上界及相应可测性；条件零均值用于将 \(\mu_t\) 解释为条件均值，以及下一节的真实预测风险分解。这里没有使用当前输入与过去误差独立。

**\(H=1\)。** \(v_1^*=0\)，\(\mathcal N_1=\|Bz_1\|^2/\kappa_1\le a_0\)。任意改变 \(\xi_1\) 都不改变首个预测、首个干净误差或此预算；它会改变 \(r_1\)、\(W_1\) 和下一状态。

**来源与状态。** [SPEC] B3 的严格过去式在此证明；(L.9) 给出精确剩余项。期望结论已核对可积性与条件信息。

## 3. FH-L3：真实下一状态风险与创新项

**定理 FH-L3。** 在 B-MDS 或 V-MDS 下，对每个 \(t\le H\)，

\[
\boxed{\mathbb E[\|r_t\|^2\mid\mathcal F_t^-]
=\|e_t\|^2+s_t^2.}
\tag{L.13}
\]

更一般地，任何 \(\mathcal F_t^-\)-可测的有限向量预测 \(f_t\) 满足

\[
\mathbb E[\|y_t-f_t\|^2\mid\mathcal F_t^-]
=\|\mu_t-f_t\|^2+s_t^2\ge s_t^2.
\tag{L.14}
\]

所以令 \(\mathcal A_H=H^{-1}\sum_{t\le H}\|e_t\|^2\)，有

\[
\frac1H\sum_{t\le H}\mathbb E\|r_t\|^2
=\mathbb E\mathcal A_H+
\frac1H\sum_{t\le H}\mathbb E s_t^2.
\tag{L.15}
\]

在 V-MDS 下，(L.15) 按非负扩展期望理解；左端和 \(\mathbb E\mathcal A_H\) 可能为无穷。

**证明。** 在 \(\mathcal F_t^-\) 下，\(e_t\) 为已知有限向量，创新的条件二阶矩有限。若物理误差尚未证明无条件可积，先在可测事件 \(\{\|e_t\|\le m\}\) 上展开；该事件内各项可积，最后令整数 \(m\) 增大覆盖整个样本空间。展开 \(\|e_t+\xi_t\|^2\)，中间项为
\(2\langle e_t,\mathbb E[\xi_t\mid\mathcal F_t^-]\rangle=0\)，得 (L.13)。以 \(\mu_t-f_t\) 代替 \(e_t\) 得 (L.14)。对非负条件风险用塔式法则，再作有限求和得 (L.15)。该证明不需要先假定无条件物理误差可积。证毕。

**噪声底的含义。** 不可预测的当前创新能量 \(s_t^2\) 是真实下一状态平方风险的加性项；只有在另外给出正的下界时，才能得到正的数值风险下界。单有 \(s_t^2\le\sigma_t^2\) 不保证非零噪声底。此结论不为干净条件均值误差 \(\|e_t\|^2\) 提供普遍正下界。若每坐标条件方差为 \(v_t\) 且条件均值为零，则 \(s_t^2=dv_t\)，而不是 \(v_t\)。

**来源与状态。** [SPEC] B4 与 [OLD-N] N.1 的原过滤证明；噪声底只用于实际下一状态风险。

## 4. FH-L4：已见标签的实际残差半径

**定理 FH-L4。** 对任意末槽查询 \(1\le T\le H\)，仅将 \(s<T\) 的已揭晓标签用于算法。定义

\[
\mathcal R_T^{\rm obs}
=\left(\sum_{s<T}\frac{\|r_s\|^2}{\kappa_s}\right)^{1/2}.
\]

则逐路径有

\[
\boxed{
\mathcal R_T^{\rm obs}
\le\sqrt{a_0+S_{T-1}}+\sqrt{S_{T-1}}.}
\tag{L.16}
\]

\(T=1\) 时实际半径为零。\(T\ge2\) 时还可使用较紧的

\[
\mathcal R_T^{\rm obs}
\le\sqrt{\mathcal N_{T-1}}+\sqrt{S_{T-1}}
\le\sqrt{a_0+S_{T-2}}+\sqrt{S_{T-1}}.
\tag{L.17}
\]

若有确定幅度界 \(\|\xi_s\|\le b_s\)，可将每个 \(S_n\) 替换为 \(\sum_{s\le n}b_s^2\)。在 MDS 下，另有

\[
\mathbb E(\mathcal R_T^{\rm obs})^2
=\mathbb E\mathcal N_{T-1}+\mathbb E S_{T-1}
\le a_0+V_{T-2}+V_{T-1}\quad(T\ge2),
\tag{L.18}
\]

从而也不超过 \(a_0+2V_{T-1}\)。

**证明。** 在有限直和空间 \((\mathbb R^d)^{T-1}\) 中，对向量列
\((e_s/\sqrt{\kappa_s})_{s<T}\) 和
\((\xi_s/\sqrt{\kappa_s})_{s<T}\) 用三角不等式，得 (L.17) 的第一步。再用 (L.5) 的非负剩余项或 (L.8)，分别得到 (L.16)、(L.17)。幅度版本使用 \(\kappa_s\ge1\)。MDS 下，逐步对 (L.13) 除以可测的 \(\kappa_s\)，再求和和取期望；所有归一化项已由 FH-L2 保证可积，故得到 (L.18)。证毕。

**P4 接口。** (L.16) 是实际已观测标签残差半径，替换无噪计算证明中相应的 \(\sqrt{a_0}\)。它不自动核验有限层、准备误差、算术舍入、指数范围或数值算法的其他假设。过程创新已经进入该前缀，不能再在算法舍入项中重复加一次。

**来源与状态。** [SPEC] B6；完整有限直和证明，且明确 \(T-1\) 标签计数。

## 5. FH-L5：非齐次乘积与真实联合二阶过程

记有序右乘积

\[
\mathcal P_{a:b}=P_aP_{a+1}\cdots P_b,
\qquad\mathcal P_{a:b}=I\quad(a>b).
\]

**定理 FH-L5。** 对每个有限 \(0\le n\le H\)，逐路径有

\[
\boxed{
E_n=W_g\mathcal P_{1:n}
-\sum_{s=1}^n\frac{\xi_s}{\sqrt{\kappa_s}}
\nu_s^*\mathcal P_{s+1:n}.}
\tag{L.19}
\]

在 V-MDS 下，令 \(\Xi_t=\mathbb E[E_t^*E_t]\)，这是正迹类算子。则

\[
\mathbb E[E_t^*E_t\mid\mathcal F_t^-]
=P_tE_{t-1}^*E_{t-1}P_t+
\frac{s_t^2}{\kappa_t}\nu_t\nu_t^*,
\tag{L.20}
\]
\[
\boxed{\Xi_t=
\mathbb E[P_tE_{t-1}^*E_{t-1}P_t]
+\mathbb E\left[\frac{s_t^2}{\kappa_t}\nu_t\nu_t^*\right].}
\tag{L.21}
\]

**证明。** 对 (L.4) 的算子式作有限归纳，每次右乘当前 \(P_t\)，即得 (L.19)；伴随乘积的真实次序为反序 \(P_n\cdots P_a\)。展开
\((E_{t-1}P_t-\xi_t\nu_t^*/\sqrt{\kappa_t})^*
(E_{t-1}P_t-\xi_t\nu_t^*/\sqrt{\kappa_t})\)。其中两个算子交叉项在 \(\mathcal F_t^-\) 下因 \(\mathbb E[\xi_t\mid\mathcal F_t^-]=0\) 消失；噪声平方项为
\(\|\xi_t\|^2\nu_t\nu_t^*/\kappa_t\)。FH-L2 给出
\(\mathbb E\|E_t\|_{\rm HS}^2<\infty\)，故这些期望可按迹类范数定义。交叉项的可积性也由 Cauchy–Schwarz 得到。取无条件期望得 (L.21)。证毕。

**依赖审计。** (L.21) 的第一项保留 \(P_t\) 与 \(E_{t-1}\) 的联合分布。\(z_t\) 包含 \(\xi_1,\ldots,\xi_{t-1}\)，而 \(E_{t-1}\) 也依赖这些创新，因而不能把第一项改成对固定 \(\Xi_{t-1}\) 的 IID 映射。类似地，(L.19) 中 \(\mathcal P_{s+1:n}\) 含未来输入，它依赖 \(\xi_s\)；不能把展开中不同噪声注入项宣称为相互正交的鞅增量。只有 (L.20) 的本步条件平均消去交叉项已获证明。

**来源与状态。** [OLD-0] R0 的齐次乘积经直接归纳变为 (L.19)；[OLD-N] N.5 之前的条件二阶式适用，本稿不使用其 IID 闭合。

## 6. FH-L6：有限方向证书、静态缺口与完整目标

对闭子空间 \(F\subseteq\mathcal H\)，定义有限时域的偏差项及真实噪声传播项

\[
\beta_n(F)=\|W_g\mathcal P_{1:n}\Pi_F\|_{\rm HS},
\]
\[
\gamma_n(F)=
\left\|\sum_{s\le n}\frac{\xi_s}{\sqrt{\kappa_s}}
\nu_s^*\mathcal P_{s+1:n}\Pi_F\right\|_{\rm HS},
\]
\[
\Gamma_n(F)=\sum_{s\le n}\frac{\|\xi_s\|}{\sqrt{\kappa_s}}
\|\Pi_F\mathcal P_{s+1:n}^*\nu_s\|.
\tag{L.22}
\]

**定理 FH-L6。** 对每条已实现路径、每个 \(n\le H\) 及任意闭子空间 \(F\)，

\[
\boxed{\|E_n\Pi_F\|_{\rm HS}
\le\beta_n(F)+\gamma_n(F)
\le\sqrt{a_0}\|\mathcal P_{1:n}\Pi_F\|_{\rm op}+\Gamma_n(F).}
\tag{L.23}
\]

若闭空间 \(S\) 包含本前缀全部 \(\nu_1,\ldots,\nu_n\)，则无论标签如何，

\[
\boxed{\|E_n\|_{\rm HS}^2
=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
+\|E_n\Pi_S\|_{\rm HS}^2.}
\tag{L.24}
\]

因此令 \(\Delta_{\rm stat}(S)=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2\)，得到充分的完整目标精度证书

\[
\Delta_{\rm stat}(S)+[\beta_n(S)+\Gamma_n(S)]^2\le\varepsilon^2
\quad\Longrightarrow\quad\|E_n\|_{\rm HS}\le\varepsilon.
\tag{L.25}
\]

另一方面，对 \(1\le n\le H\)，当前带噪约束的完整拟合给出必要障碍

\[
\boxed{\|E_n\|_{\rm HS}^2\ge\frac{\|\xi_n\|^2}{\kappa_n}.}
\tag{L.26}
\]

MDS 下其期望至少为 \(\mathbb E[s_n^2/\kappa_n]\)。例如若另有 \(\kappa_n\le K\) 和 \(s_n^2\ge\underline s^2>0\) 几乎处处，则
\(\mathbb E\|E_n\|_{\rm HS}^2\ge\underline s^2/K\)。

**证明。** (L.23) 由 (L.19)、三角不等式、秩一算子的 HS 范数，以及
\(\|AB\|_{\rm HS}\le\|A\|_{\rm HS}\|B\|_{\rm op}\) 得出。每次更新增量的定义域方向为 \(\nu_s\in S\)，故 \(W_n\Pi_{S^\perp}=0\)，于是
\(E_n\Pi_{S^\perp}=W_g\Pi_{S^\perp}\)。将 \(\mathcal H\) 的正交基按 \(S\oplus S^\perp\) 分解，对 HS 范数平方求和得 (L.24)；代入 (L.23) 得 (L.25)。由 (L.6)，\(E_n\nu_n=-\xi_n/\sqrt{\kappa_n}\)，单位方向的误差不超过完整 HS 范数，故得 (L.26)。期望版本再使用 \(\kappa_n\) 对 \(\mathcal F_n^-\) 的可测性。证毕。

**可验证性与边界。**

- 若给出有限维 \(F\) 的正交基及其与实际特征的内积，方向乘积范数和传播系数可由这些有限 Gram 数据计算；取 \(F\) 为已访问特征的跨度时，原特征 Gram 数据即已足够。创新幅度可用合同上界 \(b_s\) 代替。\(W_g\)、\(\xi_s\) 的实现值若用于更紧的事后证书，只属于评价器信息，不能进入预测器。
- \(S\) 可在逐路径命题中取已实现的有限跨度；该选择不等于已经证明固定观察协议的长期目标覆盖。它可能具有非零静态缺口。
- 即便只关心一次块上的方向误差，也不能据此忽略更新产生的高阶块误差；完整 HS 目标需控制整个定义域。
- 有限个投影在无限维 \(\mathcal H\) 上的乘积算子范数仍为 1，因为它在有限访问跨度的正交补上是恒等。完整目标的有效偏差控制必须针对 \(W_g\) 的行目标，而不能假设全空间一致收缩。
- (L.26) 是更新后完整算子的障碍，不能移作更新前干净预测的普遍噪声底。

**来源与状态。** [OLD-0] R2 的静态正交分解保留；含噪偏差、传播证书和单位增益必要障碍由本稿直接证明。没有宣告自然轨迹完整恢复。

## 7. FH-L7：一个明确的有限窗口激励条件

**定理 FH-L7（条件性有限维方向恢复）。** 固定一条长度 \(n\) 的已实现前缀。设所有 \(\nu_s\) 属于同一有限维空间 \(F\)，取整数 \(1\le m\le n\)。假设每个完全包含于此前缀的连续 \(m\) 步窗口满足

\[
\sum_{s=a}^{a+m-1}\nu_s\nu_s^*\succeq\lambda\Pi_F
\quad\text{在 }F\text{ 上},\qquad \lambda>0.
\tag{L.27}
\]

令

\[
\rho=\sqrt{1-\frac{2\lambda}{m(m+1)}}\in[0,1).
\]

则

\[
\boxed{
\|E_n\Pi_F\|_{\rm HS}
\le\sqrt{a_0}\rho^{\lfloor n/m\rfloor}
+\sum_{s=1}^n\frac{\|\xi_s\|}{\sqrt{\kappa_s}}
\rho^{\lfloor(n-s)/m\rfloor}.}
\tag{L.28}
\]

采用 \(\rho^0=1\)，包括 \(\rho=0\) 的情况。将右端平方并加上 \(\Delta_{\rm stat}(F)\)，可得完整目标的条件上界。幅度合同下可将每个噪声项换为 \(b_s\)；其最后一项仍为未被后续投影消去的新创新。

**证明。** 在任一窗口内取 \(u_0\in F\)，按真实伴随顺序设
\(u_j=P_{a+j-1}u_{j-1}\)，
\(d_j=\langle\nu_{a+j-1},u_{j-1}\rangle\)。正交投影给

\[
\Delta:=\|u_0\|^2-\|u_m\|^2=\sum_{j=1}^m|d_j|^2,
\qquad
u_0=u_{j-1}+\sum_{k<j}d_k\nu_{a+k-1}.
\]

于是
\(\langle\nu_{a+j-1},u_0\rangle
=d_j+\sum_{k<j}\langle\nu_{a+j-1},\nu_{a+k-1}\rangle d_k\)。
该下三角矩阵的每个条目绝对值不超过 1，Frobenius 范数平方不超过 \(m(m+1)/2\)。因此

\[
\lambda\|u_0\|^2
\le\sum_{j=1}^m|\langle\nu_{a+j-1},u_0\rangle|^2
\le\frac{m(m+1)}2\Delta.
\]

窗口的范数收缩至多为 \(\rho\)。各 \(P_s\) 保持 \(F\)，且其余不满窗口的乘积非扩张；将任何后缀分割成完整窗口和一个余段，得
\(\|\mathcal P_{a:b}|_F\|_{\rm op}\le\rho^{\lfloor(b-a+1)/m\rfloor}\)。右乘积与伴随乘积的算子范数相同。将此界代入 (L.23)，即得 (L.28)。证毕。

**此命题解决了什么。** 它明确给出“实际访问方向在每个窗口覆盖有限空间”时，初始误差怎样衰减、每次噪声怎样经后续投影传播。它是逐路径条件命题；没有证明自然受扰 CKD 轨迹满足 (L.27)，也没有用 MDS 假设删除噪声传播的交叉项。对全部 Fock 目标，还需静态缺口小。持续单位增益噪声的最后注入项不因增加过去窗口而消失。

## 8. 原 L1–L4 在本模型中的有限时域转化

| 目标层级 | 无噪结论的原结构 | 本轮已经证明的有限 \(H\) 转化 | 不能省略的条件或仍开放内容 |
| --- | --- | --- | --- |
| **L1：更新前预测** | 纯耗散能量、归一化平方和预算；有界自核转物理平均 | FH-L1/L2：每步注入 \(i_t\)，\(\mathcal N_H\le a_0+S_{H-1}\)；FH-L3 将真实下一状态风险分成干净误差和当前创新 | 持续噪声下没有由此得到无限时域平方可和；物理误差还需实际核尺度。平均界不是末步率。 |
| **L2：可见方向恢复** | 固定可见空间的静态/动态分解，齐次投影乘积；无噪守恒轨道的特定谱结构 | FH-L5/L6：静态分解仍精确，动态项变为非齐次乘积；FH-L7 给明确窗口激励下的有限方向界 | 含噪可见误差一般不单调；受扰轨迹不再自动具有原无噪平稳纯点谱结构。实际方向覆盖与噪声传播须另证。 |
| **L3：指定完整算子** | IID 单行重启的覆盖与消去；恢复预先指定 \(W_g\) | FH-L6：静态缺口、目标相关偏差和噪声传播给完整精度的有限证书；(L.26) 给单位增益最新噪声障碍 | 单条真实过程轨迹不是 IID 重启。需要 \(\Delta_{\rm stat}\) 小、实际乘积消去目标及噪声传播小；本稿未证明该族上的完整带噪恢复。 |
| **L4：标签数与速度** | 特定重启分布下的真实双侧二阶算子、低谱条件及速率 | FH-L5 给未解耦的联合二阶递推；FH-L7 在明确窗口条件下给出随 \(n,m,\lambda\) 变化的有限上界 | 要反解统一标签数，必须建立自然轨迹的可验证激励常数、核尺度和噪声累积规律。不能套用旧 IID 的固定二阶映射或其低谱速率。 |

这张表保留已有无噪成果的适用协议与状态，只改变本轮过程噪声任务的执行目标；没有否定或重新归类历史无噪结论。

## 9. 四个解析核验案例与审阅记录

1. **\(H=1\)，无过去标签。** FH-L2 已给出 \(v_1^*=0\)、\(\mathcal N_1\le a_0\)；FH-L4 的实际残差半径为零。首个当前创新只在揭晓后进入 \(W_1\)。
2. **全无噪退化。** 若 \(\xi_s=0\) 对所有相关位置成立，则 \(S_n=0\)，(L.5) 变为 \(a_n+\mathcal N_n=a_0\)，(L.19) 变为纯投影乘积，(L.16) 给 \(\sqrt{a_0}\) 半径。这些是原无噪公式的同对象退化。
3. **仅一次非零创新 \(\xi_j\)。** \(z_t\)、\(v_t^*\)、\(e_t\) 在 \(t\le j\) 都不受其实现值影响；\(z_{j+1}=Cz_j+J\xi_j\) 开始改变未来特征。对 \(H>j\)，预算增加 \(\|\xi_j\|^2/\kappa_j\)。在 (L.19) 中，\(s=j\) 的直接注入和所有后续 \(P_t\) 的改变均被保留，不能只在旧无噪特征序列上改一条标签。
4. **任意已实现标签。** 给定任意有限非零特征和有限标签，可代数地设 \(\xi_s=y_s-W_g\phi_s\)，FH-L1/L2/L4/L5 的逐路径式仍成立；它们不需要标签独立或统计可实现性。但若声称来自本轮物理过程，还必须满足这些标签生成后续真实状态的递推。未满足 MDS 时，不使用 FH-L3 的条件均值解释。

**本稿审阅清单。** 已在证明中逐项核对：更新前与更新后区分；\(H\) 次预测仅用 \(H-1\) 个过去标签；噪声向量总能量；条件期望的可测性与可积性；反序伴随乘积；原联合二阶项；有限方向与完整 HS 目标的区别。统一稿另记录与状态稿、物理风险稿及 P4 数值残差接口的符号交叉检查。没有使用实验结论或假设未来事件上的条件均值仍为零。
