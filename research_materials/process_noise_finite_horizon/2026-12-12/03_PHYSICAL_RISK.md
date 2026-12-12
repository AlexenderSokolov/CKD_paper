# 有限时域过程噪声：物理风险、局部证书与同初态鲁棒性

**日期：2026-12-12。范围：P3。状态：FH-R1–FH-R7 均给出解析证明，已完成作者自查，独立数学复核已通过，见 reviews/P2_P3_independent_review.md。所有时域有限；没有以数值检查替代证明。**

## 0. 合同、来源与三个不同的风险

沿用 [模型规范](../../../docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md) 的同一真实轨迹、固定 \(G_\tau\)、固定未知 \(Q\)、指定目标 \(W_g\)、单位在线增益 source 和严格过去时序。全部特征从实际受扰状态计算。学习输入是 [source 能量稿](02_SOURCE_ENERGY.md) 的 FH-L1–FH-L7；状态输入是规范 B1/B2/B5，本稿对高概率转换所需的鞅步骤也给出完整证明。旧无噪结论只在其原协议内引用，不移植独立重启的二阶闭合。

设

\[
a_0=\frac d{1-\tau^2},\quad h_t=\|z_t\|_G^2,\quad
\kappa_t=e^{h_t},\quad
S_n=\sum_{s\le n}\frac{\|\xi_s\|^2}{\kappa_s},\quad
V_n=\sum_{s\le n}\sigma_s^2.
\]

向量使用欧氏范数，状态使用 \(G\)-范数，算子使用 HS 范数；算子范数单独标记。初态满足 \(\|z_1\|_G\le r_0\)。B-PATH 指确定幅度合同 \(\|\xi_t\|\le b_t\)；B-MDS 另加条件零均值和条件向量总能量界 \(s_t^2\le\sigma_t^2\le b_t^2\)；V-MDS 去掉确定幅度界而保留后两项。令

\[
R_H^{\rm qry}=r_0+\sum_{s<H}b_s,\qquad
K_H=e^{(R_H^{\rm qry})^2}.
\tag{R.0}
\]

本稿区分

\[
\mathcal A_H=\frac1H\sum_{t\le H}\|e_t\|^2
\quad\text{（路径上的平均干净误差）},
\]
\[
\mathcal C_H=\frac1H\sum_{t\le H}
\mathbb E[\|r_t\|^2\mid\mathcal F_t^-]
\quad\text{（原过滤下的平均条件风险）},
\]
\[
\mathcal Y_H=\frac1H\sum_{t\le H}\|r_t\|^2
\quad\text{（路径上的实际下一状态平方误差）}.
\tag{R.1}
\]

主模型 R3 是 \(\mathbb E\mathcal Y_H\)。在 MDS 下，FH-L3 给出
\(\mathcal C_H=\mathcal A_H+H^{-1}\sum_t s_t^2\)，以及
\(\mathbb E\mathcal Y_H=\mathbb E\mathcal A_H+H^{-1}\sum_t\mathbb E s_t^2\)。\(\mathcal C_H\) 与实现误差 \(\mathcal Y_H\) 不是同一个随机量。

## 1. FH-R1：有界扰动的物理平均基线

**定理 FH-R1。** 对每个有限 \(H\ge1\)，在 B-PATH 下逐路径成立

\[
\boxed{
\mathcal A_H
\le\frac{K_H}{H}(a_0+S_{H-1})
\le\frac{e^{(r_0+\sum_{s<H}b_s)^2}}H
\left(\frac d{1-\tau^2}+\sum_{s<H}b_s^2\right).}
\tag{R.2}
\]

在 B-MDS 下，另有更紧的期望噪声尺度

\[
\boxed{
\mathbb E\mathcal A_H
\le\frac{K_H}H
\left(a_0+\sum_{s<H}\mathbb E\frac{s_s^2}{\kappa_s}\right)
\le\frac{K_H}H(a_0+V_{H-1}),}
\tag{R.3}
\]
\[
\boxed{
\frac1H\sum_{t\le H}\mathbb E s_t^2
\le\mathbb E\mathcal Y_H
\le\frac{K_H}H(a_0+V_{H-1})+\frac{V_H}H.}
\tag{R.4}
\]

**证明。** \(C^\top GC=G\)、\(J^\top GJ=I\) 分别使 \(C\) 为 \(G\)-等距和 \(J\) 为从欧氏输出到 \(G\)-状态的等距嵌入。对真实状态递推反复应用三角不等式，得

\[
\|z_t\|_G\le r_0+\sum_{s<t}\|\xi_s\|
\le R_H^{\rm qry},\qquad t\le H.
\]

因此 \(1\le\kappa_t\le K_H\)。逐项以 \(K_H\) 乘归一化误差，再用 FH-L2 的严格过去预算，得
\(H\mathcal A_H\le K_H\mathcal N_H\le K_H(a_0+S_{H-1})\)。\(\kappa_s\ge1\) 和幅度界给出 (R.2)。\(K_H\) 是确定常数，所以可在期望外使用；结合 FH-L2 的期望式得到 (R.3)。FH-L3 的风险分解及 \(s_t^2\le\sigma_t^2\) 给 (R.4)。证毕。

**时序。** \(K_H\) 和干净误差预算只需要 \(s<H\) 的创新幅度。\(b_H\) 或 \(\sigma_H^2\) 不进入第 \(H\) 次更新前的干净预测界；\(\sigma_H^2\) 进入真实下一状态风险上界。

**结论强度。** (R.2) 是有限 \(H\) 的上界，不能仅看分母 \(H\) 就称为对固定幅度噪声的 \(H^{-1}\) 速率；其分子也随 \(H\) 变化。

## 2. FH-R2：同一受扰状态上的零预测基准与有效区域

**命题 FH-R2。** 将零预测器应用于完全相同的实际查询状态，定义它的干净平均误差

\[
\mathcal Z_H=\frac1H\sum_{t\le H}\|Bz_t\|^2.
\tag{R.5}
\]

则逐路径有

\[
\mathcal Z_H\le\frac1{H(1-\tau^2)}\sum_{t\le H}h_t.
\tag{R.6}
\]

在 V-MDS 下，

\[
\boxed{
\mathbb E\mathcal Z_H
\le\frac1{1-\tau^2}
\left(r_0^2+\frac1H\sum_{s<H}(H-s)\sigma_s^2\right).}
\tag{R.7}
\]

它的实际下一状态风险为
\(\mathbb E\mathcal Z_H+H^{-1}\sum_t\mathbb E s_t^2\)。因此 source 与零预测器的实际风险差，等于二者干净风险的差；当前创新项对二者相同。

**证明。** 能量稿 (L.1) 给
\(BG^{-1}B^\top=(1-\tau^2)^{-1}I_d\)，所以
\(\|Bz\|\le(1-\tau^2)^{-1/2}\|z\|_G\)，得到 (R.6)。状态递推的平方展开为

\[
h_{t+1}=h_t+2\langle J^\top GCz_t,\xi_t\rangle+\|\xi_t\|^2.
\]

原过滤下的条件零均值消去交叉项，故
\(\mathbb E h_t=\mathbb E h_1+\sum_{s<t}\mathbb E s_s^2\le r_0^2+V_{t-1}\)。将此式代入 (R.6)，交换有限求和次序即得 (R.7)。以零预测器代入 FH-L3 的任意预测器版本得到最后的风险分解。证毕。

**如何判断保证是否有判别力。** 若某个逐路径有效上界 \(U_H\) 满足 \(U_H<\mathcal Z_H\)，则它认证 source 的平均干净误差优于零预测。只把 source 的上界与零预测器的另一个上界比较，不能证明优劣。如果 \(U_H\ge\mathcal Z_H\)，结论只是该上界尚不能认证改进；也不能因此断言 source 更差。\(B\) 不提供给算法，所以 \(\mathcal Z_H\) 是评价器指标，除非有独立合法的基准信息。

**参数区域。** 对给定目标均方精度 \(\varepsilon^2\)，(R.2) 认证误差不超过该目标的充分条件是

\[
e^{(r_0+\sum_{s<H}b_s)^2}
\left(\frac d{1-\tau^2}+\sum_{s<H}b_s^2\right)
\le H\varepsilon^2.
\tag{R.8}
\]

期望版本将括号中的扰动能量和换为 \(V_{H-1}\)，但仍需 B-MDS 的确定核上界。若 \(b_s=b\)，左端含
\(e^{(r_0+(H-1)b)^2}[d/(1-\tau^2)+(H-1)b^2]\)，通常会很快失去判别力。下一节的概率式和 FH-R4 的实际前缀证书给出不同改进方向。

\(d\) 已进入目标能量 \(a_0\)。\(b_s^2\) 与 \(\sigma_s^2\) 是向量总平方能量，不能再无理由乘一个 \(d\)；若从每坐标方差出发，必须先求和为 \(\sigma_s^2\)。\(r_0\) 是实际 \(G\)-几何下的初态尺度，进入实际指数核。对 \(\tau\) 做族一致声明时，应固定 \(|\tau|\le\tau_{\max}<1\)；否则保留 \((1-\tau^2)^{-1}\) 的显式依赖。核指数使用规范中已经固定的状态尺度，本稿没有逐状态重归一化。

## 3. FH-R3：仅条件方差合同的高概率物理界

**定理 FH-R3。** 设 V-MDS 成立。固定 \(\alpha,\beta\in(0,1)\) 且 \(\alpha+\beta<1\)，定义

\[
R_\alpha=r_0+\sqrt{V_{H-1}/\alpha},\qquad
U_{H,\alpha,\beta}
=\frac{e^{R_\alpha^2}}H
\left(a_0+\frac{V_{H-1}}\beta\right).
\tag{R.9}
\]

则至少以概率 \(1-\alpha-\beta\)，同时有

\[
\boxed{\mathcal A_H\le U_{H,\alpha,\beta},\qquad
\mathcal C_H\le U_{H,\alpha,\beta}+V_H/H.}
\tag{R.10}
\]

如果另外取 \(\gamma\in(0,1)\)、\(\alpha+\beta+\gamma<1\)，则至少以概率 \(1-\alpha-\beta-\gamma\)，路径上的实现误差满足

\[
\boxed{\sqrt{\mathcal Y_H}
\le\sqrt{U_{H,\alpha,\beta}}+
\sqrt{V_H/(\gamma H)}.}
\tag{R.11}
\]

零方差预算的情形按相应创新几乎处处为零处理；尤其 \(H=1\) 时 \(V_0=0\)，查询状态事件与过去能量事件都必然成立。

**证明：先分别建立两个事件。** 令
\(R=G^{1/2}\)、\(O=RCR^{-1}\)、\(D=RJ\)。由共享几何，\(O^\top O=I\)、\(D^\top D=I\)。真实状态展开给

\[
Rz_t=O^{t-1}(Rz_1+M_{t-1}),\qquad
M_n=\sum_{s=1}^nO^{-s}D\xi_s.
\tag{R.12}
\]

在此证明中补记 \(\mathcal F_0:=\mathcal F_1^-\)。相对于揭晓后过滤，\((M_n)\) 是平方可积鞅：对更早的揭晓后信息，条件零均值由 \(\mathcal F_{s-1}\subseteq\mathcal F_s^-\) 和塔式法则得到。不同增量的期望内积为零，而且 \(O^{-s}D\) 等距，故

\[
\mathbb E\|M_n\|^2=\sum_{s\le n}\mathbb E\|\xi_s\|^2\le V_n.
\tag{R.13}
\]

为完整说明最大值界，固定 \(N=H-1\)、\(u>0\)，令 \(\theta\) 为 \(0\le n\le N\) 中首次 \(\|M_n\|\ge u\) 的时刻，未命中时为 \(\infty\)。事件 \(\{\theta=n\}\) 对第 \(n\) 步揭晓后信息可测。鞅平方范数的条件分解给
\(\mathbb E[\|M_N\|^2\mid\mathcal F_n]\ge\|M_n\|^2\)。逐个命中事件求和，得到

\[
u^2\Pr\{\max_{n\le N}\|M_n\|\ge u\}
\le\mathbb E[\|M_N\|^2\mathbf1_{\{\theta\le N\}}]
\le V_N.
\tag{R.14}
\]

这只是有限鞅的最大值证明，没有停止或修改学习算法。取 \(u=\sqrt{V_{H-1}/\alpha}\)，再对 (R.12) 用三角不等式，得到状态事件

\[
\Omega_R=\{\max_{t\le H}\|z_t\|_G\le R_\alpha\},
\qquad \Pr(\Omega_R)\ge1-\alpha.
\tag{R.15}
\]

另一方面，FH-L2 已在原概率空间上证明 \(\mathbb E S_{H-1}\le V_{H-1}\)。Markov 不等式独立地给出能量事件

\[
\Omega_S=\{S_{H-1}\le V_{H-1}/\beta\},
\qquad \Pr(\Omega_S)\ge1-\beta.
\tag{R.16}
\]

这里“独立地建立”不表示两个事件概率独立。对交集只使用并集上界：
\(\Pr(\Omega_R\cap\Omega_S)\ge1-\alpha-\beta\)。

**在交集上应用逐路径式。** 在 \(\Omega_R\cap\Omega_S\) 上，\(\max_t\kappa_t\le e^{R_\alpha^2}\)，故 FH-L2 给

\[
H\mathcal A_H\le e^{R_\alpha^2}(a_0+S_{H-1})
\le e^{R_\alpha^2}(a_0+V_{H-1}/\beta).
\]

FH-L3 的 \(\mathcal C_H=\mathcal A_H+H^{-1}\sum_t s_t^2\) 已在原过滤下成立；将这个随机变量恒等式在交集上取值，再用 \(\sum_t s_t^2\le V_H\)，得 (R.10)。从未声称 \(\mathbb E[\xi_t\mid\mathcal F_t^-,\Omega_R\cap\Omega_S]=0\)。

最后，\(U_H^{\rm noise}:=\sum_{t\le H}\|\xi_t\|^2\) 的期望不超过 \(V_H\)。第三个 Markov 事件 \(U_H^{\rm noise}\le V_H/\gamma\) 的失败概率至多为 \(\gamma\)。有限直和空间中的三角不等式给
\(\sqrt{\mathcal Y_H}\le\sqrt{\mathcal A_H}+\sqrt{U_H^{\rm noise}/H}\)，再取三个事件的交集，即得 (R.11)。证毕。

**未得到的结论。** (R.10) 不是无条件 \(\mathbb E\mathcal A_H\) 上界。有限二阶矩不保证 \(e^{h_t}\) 的期望，更不保证 \(e^{h_t}\|E_{t-1}\|^2\) 的联合期望；FH-R6 给出本系统族内的有限两步反例。

**B-MDS 的更强半径接口。** [状态与核稿 FH-S5](01_STATE_KERNEL.md) 已证明可用的半径

\[
\bar R_H(\alpha)=r_0+\min\left\{
\sum_{s<H}b_s,\ \sqrt{V_{H-1}/\alpha},\quad
\frac87\sqrt{2\left(\sum_{s<H}b_s^2\right)
\left(2d\log5+\log(1/\alpha)\right)}\right\}.
\tag{R.16a}
\]

它控制全部查询状态的事件概率至少为 \(1-\alpha\)；三个确定候选针对同一个旋转鞅最大值，取最小值无需再加三份失败概率。将该半径代入同一逐路径预算，并用确定的 \(S_{H-1}\le\sum_{s<H}b_s^2\)，得到至少以概率 \(1-\alpha\) 成立的

\[
\mathcal A_H\le\frac{e^{\bar R_H(\alpha)^2}}H
\left(a_0+\sum_{s<H}b_s^2\right).
\tag{R.16b}
\]

若另取能量事件 (R.16)，可将括号中的能量和换为
\(\min\{\sum_{s<H}b_s^2,V_{H-1}/\beta\}\)，置信度为 \(1-\alpha-\beta\)。这是主合同下对 FH-R3 的改进接口；V-MDS 的原证明不需要有界创新或球面网论证。

## 4. FH-R4：按噪声注入时间分配的实际核证书

本节改进将整个归一化预算统一乘以最坏 \(K_H\) 的步骤，仍使用原指数核和原 source。

对已实现的查询前缀定义后缀自核最大值

\[
m_t=\max_{t\le u\le H}\kappa_u\quad(1\le t\le H),
\qquad
L_{s,H}=\frac{m_{s+1}}{\kappa_s}\quad(s<H).
\tag{R.17}
\]

**定理 FH-R4。** 对任意已实现的有限路径，

\[
\boxed{
H\mathcal A_H\le
a_0\max_{t\le H}\kappa_t
+\sum_{s<H}\frac{\max_{s<t\le H}\kappa_t}{\kappa_s}\|\xi_s\|^2.}
\tag{R.18}
\]

在 B-PATH 下，定义只含已观测状态和声明幅度界的证书

\[
\boxed{
F_H=a_0\max_{t\le H}\kappa_t
+\sum_{s<H}\frac{\max_{s<t\le H}\kappa_t}{\kappa_s}\,b_s^2.}
\tag{R.19}
\]

则逐路径 \(\mathcal A_H\le F_H/H\)。该证书在第 \(H\) 个标签揭晓前即可从 \(z_1,\ldots,z_H\)、已知 \(d,\tau\) 和声明的 \(b_s\) 计算；不使用未知 \(B,Q\) 或创新实现值。并且

\[
F_H\le K_H\left(a_0+\sum_{s<H}b_s^2\right).
\tag{R.20}
\]

**证明。** 使用能量稿中的 \(a_t,n_t,i_t\)，并令
\(c_t=a_{t-1}-n_t=\|E_{t-1}P_t\|_{\rm HS}^2\ge0\)。单位增益能量式是
\(a_t=c_t+i_t\)：先用更新前能量支付 \(n_t\)，再注入 \(i_t\)。由于 \(\kappa_t\le m_t\)，

\[
H\mathcal A_H=\sum_{t=1}^H\kappa_t n_t
\le\sum_{t=1}^H m_t n_t.
\]

将 \(n_t=a_{t-1}-c_t\) 及 \(a_s=c_s+i_s\) 代入右端并重排有限和，得到精确式

\[
\begin{aligned}
\sum_{t=1}^H m_t n_t
={}&m_1a_0+\sum_{s=1}^{H-1}m_{s+1}i_s\\
&+\sum_{s=1}^{H-1}(m_{s+1}-m_s)c_s-m_Hc_H.
\end{aligned}
\tag{R.21}
\]

后缀最大值非增，故最后两项非正；代入 \(i_s=\|\xi_s\|^2/\kappa_s\) 得 (R.18)。幅度合同给 (R.19)。最后用 \(m_1,m_{s+1}\le K_H\)、\(\kappa_s\ge1\) 得 (R.20)。证毕。

**为什么严格使用后缀 \(s<t\)。** 第 \(s\) 个创新只在第 \(s\) 次预测完成后注入，不能为已经发生的第 \(s\) 次干净预测付费。这也是 (R.18) 不含 \(\xi_H\) 的原因。\(H=1\) 时和为空，证书为 \(a_0\kappa_1\)。

**局部增长条件。** 若对实际前缀另有

\[
\max_{s<t\le H}(h_t-h_s)\le g_s\quad(s<H),
\tag{R.22}
\]

则 \(L_{s,H}\le e^{g_s}\)，所以

\[
\mathcal A_H\le\frac1H
\left(a_0\max_{t\le H}\kappa_t+
\sum_{s<H}e^{g_s}\|\xi_s\|^2\right).
\tag{R.23}
\]

这里 \(g_s\) 可为负，表示该次注入之后的全部查询自核更小。若局部核增长受控，噪声项就无需再统一乘全局巨大 \(K_H\)。初始目标能量仍需承担一次绝对自核尺度；本定理没有消除全部指数尺度问题。

**事前与事后。** (R.2) 是从 \(r_0,b_s\) 在运行前即可给出的保守保证。(R.19) 是每个已观测查询前缀的事后证书，并且在其末个当前标签揭晓前有效；它不为更早时刻提供未知未来状态。真实注入版 (R.18) 可由知道系统真值的评价器核对；算法可用版本是 (R.19)。若要对 (R.18) 直接取期望，必须控制核比与创新能量的联合分布，不能用 MDS 假设将二者拆开。

## 5. FH-R5：同一初态、同一系统的无噪轨迹鲁棒性

本节比较两次不同前缀的 source 运行：一条由过程创新驱动，另一条在同一 \(Q,G,z_1\) 下完全无噪。它不是在固定无噪特征上只改标签。

定义

\[
z_t^0=C^{t-1}z_1,\quad y_t^0=Bz_t^0,\quad
\phi_t^0=\phi_G(z_t^0),\quad \kappa_t^0=\kappa_0=e^{\|z_1\|_G^2},
\]

以 \(W_t^0\) 表示使用 \((z_t^0,y_t^0)\) 的零初始化 source；令
\(E_t^0=W_g-W_t^0\)、\(v_t^0=W_{t-1}^0\phi_t^0\)、\(e_t^0=Bz_t^0-v_t^0\)。两条运行都使用同一个事先指定的 \(W_g\)。写

\[
\delta_t=\|z_t-z_t^0\|_G,
\qquad p(u)=\sqrt{1-e^{-u^2}}\le\min(1,u)\quad(u\ge0).
\tag{R.24}
\]

**定理 FH-R5。** 对任意有限已实现过程创新，

\[
\delta_t\le\sum_{s<t}\|\xi_s\|,
\qquad
\|y_t-y_t^0\|\le\frac{\delta_t}{\sqrt{1-\tau^2}}+\|\xi_t\|.
\tag{R.25}
\]

定义

\[
\mathscr D_n=
\sqrt{a_0}\sum_{s=1}^n p(\delta_s)
+\sum_{s=1}^n\frac{\|\xi_s\|}{\sqrt{\kappa_s}},\qquad \mathscr D_0=0,
\tag{R.26}
\]
\[
\Delta_t^\phi=
\sqrt{\kappa_t+\kappa_0
-2\sqrt{\kappa_t\kappa_0}\,e^{-\delta_t^2/2}},
\qquad
\mathscr U_t=\sqrt{\kappa_t}\mathscr D_{t-1}
+\sqrt{a_0}\Delta_t^\phi.
\tag{R.27}
\]

则对 \(0\le n\le H\)、\(1\le t\le H\)，

\[
\boxed{\|E_n-E_n^0\|_{\rm HS}\le\mathscr D_n,\qquad
\|e_t-e_t^0\|\le\mathscr U_t,}
\tag{R.28}
\]
\[
\|v_t^*-v_t^0\|
\le\frac{\delta_t}{\sqrt{1-\tau^2}}+\mathscr U_t.
\tag{R.29}
\]

因此若 \(\mathcal A_H^0=H^{-1}\sum_t\|e_t^0\|^2\)，则

\[
\boxed{
\sqrt{\mathcal A_H}
\le\sqrt{\mathcal A_H^0}
+\left(\frac1H\sum_{t\le H}\mathscr U_t^2\right)^{1/2}
\le\sqrt{\frac{\kappa_0a_0}{H}}
+\left(\frac1H\sum_{t\le H}\mathscr U_t^2\right)^{1/2}.}
\tag{R.30}
\]

**证明：状态与标签都变化。** 真实轨迹与无噪轨迹的差为

\[
z_t-z_t^0=\sum_{s<t}C^{t-1-s}J\xi_s.
\]

由 \(C\) 和 \(J\) 的等距性质得 (R.25) 的第一式；第二式使用
\(y_t-y_t^0=B(z_t-z_t^0)+\xi_t\) 与 (L.1) 的物理算子范数。这一步已同时记录结构标签和当前创新的变化。

**证明：归一化特征的几何。** 仅作为分析记号设
\(\nu(z)=\phi_G(z)e^{-\|z\|_G^2/2}\)；算法仍使用原 \(\kappa\) 和原 source。对任意 \(z,q\)，

\[
\langle\nu(z),\nu(q)\rangle
=e^{-\|z-q\|_G^2/2}.
\tag{R.31}
\]

两个单位向量的秩一正交投影之差，在它们张成的至多二维空间上具有非零特征值
\(\pm\sqrt{1-\langle u,v\rangle^2}\)，其正交补上为零；直接写出该二维矩阵即可验证。因此

\[
\|P_t-P_t^0\|_{\rm op}
=\sqrt{1-e^{-\delta_t^2}}=p(\delta_t).
\tag{R.32}
\]

此外，直接用核内积计算得到
\(\|\phi_t-\phi_t^0\|=\Delta_t^\phi\)。

**证明：算子误差及输出。** FH-L1 给
\(E_t=E_{t-1}P_t-\xi_t\nu_t^*/\sqrt{\kappa_t}\)，
\(E_t^0=E_{t-1}^0P_t^0\)。相减得

\[
E_t-E_t^0=(E_{t-1}-E_{t-1}^0)P_t
+E_{t-1}^0(P_t-P_t^0)
-\xi_t\nu_t^*/\sqrt{\kappa_t}.
\tag{R.33}
\]

无噪能量给 \(\|E_{t-1}^0\|_{\rm HS}\le\sqrt{a_0}\)，而 \(\|P_t\|_{\rm op}\le1\)。对 (R.33) 用三角不等式，再从零差异归纳，得到 (R.28) 的第一式。然后

\[
e_t-e_t^0=(E_{t-1}-E_{t-1}^0)\phi_t
+E_{t-1}^0(\phi_t-\phi_t^0),
\]

给出第二式。(R.29) 再利用
\(v_t^*-v_t^0=B(z_t-z_t^0)-(e_t-e_t^0)\)。在 \((\mathbb R^d)^H\) 中用三角不等式得 (R.30) 第一步；无噪轨迹自核恒为 \(\kappa_0\)，其能量预算给 \(\mathcal A_H^0\le\kappa_0a_0/H\)。证毕。

**完全由幅度合同给出的版本。** 令
\(B_n^{\rm amp}=\sum_{s\le n}b_s\)、\(B_0^{\rm amp}=0\)，
\(R_t=r_0+B_{t-1}^{\rm amp}\)。在半径 \(R_t\) 的白化状态球内，原 Fock 特征满足

\[
\|\phi_G(z)-\phi_G(q)\|
\le e^{R_t^2/2}\sqrt{1+R_t^2}\,\|z-q\|_G.
\tag{R.34}
\]

证明是沿连接 \(Rz,Rq\) 的线段积分导数；由特征级数或核的混合导数直接得
\(\|D\phi(w)[u]\|^2=e^{\|w\|^2}(\|u\|^2+\langle w,u\rangle^2)\)。级数在有界球上的导数范数受收敛的指数级数控制，因此可以逐项求导与积分。将 (R.34) 代入 (R.27)，并用 \(\kappa_s\ge1\)，得到显式界

\[
\boxed{
\mathscr U_t\le e^{R_t^2/2}
\left[
B_{t-1}^{\rm amp}
+\sqrt{a_0}\sum_{s<t}\min(1,B_{s-1}^{\rm amp})
+\sqrt{a_0}\sqrt{1+R_t^2}\,B_{t-1}^{\rm amp}
\right].}
\tag{R.35}
\]

这给出固定有限 \(H\) 下随噪声幅度趋零而趋零的明确同初态鲁棒性保证。\(\mathscr U_1=0\)，任一 \(\mathscr U_t\) 只依赖 \(s<t\) 的创新；当前创新不会进入当前更新前的干净误差比较。该界保留了真实特征改变和标签改变，可能随 \(H\) 与状态尺度变大而宽松；未宣称长期一致或最优噪声率。

## 6. FH-R6：族内两步指数放大与有限方差障碍

**命题 FH-R6。** 取合法系统

\[
d=1,\quad Q=1,\quad A_1=0,\quad A_2=1,\quad
|\tau|<1,\quad x_0=x_1=a>0,\quad H=2.
\]

令第一步创新为 \(\xi_1\)，第二步创新为零。记 \(c=(1+\tau)a>0\)。则

\[
z_1=(a,a),\quad z_2=(a+\xi_1,a),\quad
\mu_1=\mu_2=a,
\]
\[
\kappa_1=e^{2(1+\tau)a^2},\qquad
\kappa_2=\kappa_1e^{2c\xi_1+\xi_1^2},\qquad
q_{21}=e^{c\xi_1},
\]
\[
\boxed{v_1^*=0,\quad v_2^*=(a+\xi_1)e^{c\xi_1},\quad
e_2=a-(a+\xi_1)e^{c\xi_1}.}
\tag{R.36}
\]

**有界 MDS 的精确风险。** 若 \(\xi_1=\pm b\) 各以概率 \(1/2\) 出现，\(b\ge0\)，则 B-MDS 成立。写 \(\theta=cb\)，有

\[
\boxed{
\begin{aligned}
\mathbb E e_2^2
={}&a^2-2a[a\cosh\theta+b\sinh\theta]\\
&+(a^2+b^2)\cosh(2\theta)+2ab\sinh(2\theta).
\end{aligned}}
\tag{R.37}
\]

它也满足

\[
\mathbb E e_2^2\ge\frac12[(a+b)e^\theta-a]^2,
\tag{R.38}
\]

而对于固定 \(a,\tau\) 和 \(b\to0\)，

\[
\mathbb E e_2^2=
[1+(1+\tau)a^2]^2b^2+O(b^4).
\tag{R.39}
\]

零预测器在这两个相同受扰查询状态上的干净平均误差恰为 \(\mathcal Z_2=a^2\)，source 的期望平均干净误差为
\((a^2+\mathbb E e_2^2)/2\)。例如只要
\((a+b)e^\theta>(1+\sqrt2)a\)，(R.38) 就认证 source 在该例中比零预测器更差。

**仅有限二阶矩时的无穷物理风险。** 保持同一系统，改取具有密度

\[
f(u)=\frac32(1+|u|)^{-4},\qquad u\in\mathbb R
\tag{R.40}
\]

的 \(\xi_1\)，且 \(\xi_2=0\)。则 \(\mathbb E\xi_1=0\)、\(\mathbb E\xi_1^2=1\)，是合法 V-MDS；但

\[
\boxed{\mathbb E\mathcal N_2\le a_0+1/\kappa_1<\infty,
\qquad\mathbb E e_2^2=\infty.}
\tag{R.41}
\]

**证明。** 本系统满足 \(x_2=a+\xi_1\)、\(x_3=x_1=a\)。直接计算
\(z_2^\top Gz_1-z_1^\top Gz_1=(1+\tau)a\xi_1=c\xi_1\)。第一步更新是
\(W_1=(a+\xi_1)\phi_1^*/\kappa_1\)，故有 (R.36)；自核式同理由二次型展开得到。

对于二点创新，\(\mathbb E v_2^*=a\cosh\theta+b\sinh\theta\)，
\(\mathbb E(v_2^*)^2=(a^2+b^2)\cosh2\theta+2ab\sinh2\theta\)。展开 \(\mathbb E(a-v_2^*)^2\) 得 (R.37)；只保留正创新那一半的非负误差平方得 (R.38)。函数
\(u\mapsto a-(a+u)e^{cu}\) 在零处为零、导数为 \(-(1+ac)\)；对称平均消去奇次项，给出 (R.39)。比较两个平均误差即得零基准结论。

密度 (R.40) 为对称概率密度，直接积分得
\(\mathbb E\xi_1^2=3\int_0^\infty u^2(1+u)^{-4}du=1\)。FH-L2 给 (R.41) 的归一化有限期望。对足够大的正 \(u\)，
\([a-(a+u)e^{cu}]^2\ge\tfrac14(a+u)^2e^{2cu}\)，而其乘以密度后的正半轴积分发散，所以 \(\mathbb E e_2^2=\infty\)。证毕。

**这个例子说明的范围。** 它不是所有轨迹上的普遍干净风险下界，而是同一合法系统族中“过去创新改变未来输入及源核比”的精确敏感性例子。\(b=0\) 时第二步误差为零；第二步当前创新也为零。因此指数放大不是第二步不可预测创新的噪声底。归一化预算可以很小，同时物理误差很大；仅控制状态二阶矩不足以控制指数核加权的物理风险。此处不以另一个核或外部抽象特征例代替原模型。

## 7. FH-R7：末槽预测与完整算子分别核验

**命题 FH-R7。** 对任意有限路径，末槽干净误差满足

\[
\boxed{
\|e_H\|^2\le\kappa_H\|E_{H-1}\|_{\rm HS}^2
=\kappa_H[a_0+S_{H-1}-\mathcal N_{H-1}].}
\tag{R.42}
\]

它没有平均误差的 \(H^{-1}\) 因子。另定义

\[
\chi_{0,H}=\|\mathcal P_{1:H-1}\nu_H\|,\qquad
\chi_{s,H}=|\nu_s^*\mathcal P_{s+1:H-1}\nu_H|\quad(s<H).
\tag{R.43}
\]

每个系数均不超过 1，并且

\[
\boxed{
\|e_H\|\le\sqrt{\kappa_H}
\left[\sqrt{a_0}\chi_{0,H}
+\sum_{s<H}\frac{\|\xi_s\|}{\sqrt{\kappa_s}}\chi_{s,H}\right].}
\tag{R.44}
\]

B-PATH 下用 \(b_s\) 替换 \(\|\xi_s\|\) 后，(R.44) 也是基于当前可见前缀的末槽证书。如果另外证明其右端不超过指定 \(\varepsilon\)，才得到该末槽的精度保证。

**证明。** (R.42) 由算子作用的范数界和 FH-L1 求和到 \(H-1\) 得到。(R.44) 将 FH-L5 的精确非齐次乘积在 \(n=H-1\) 时作用于 \(\phi_H=\sqrt{\kappa_H}\nu_H\)，对初始项使用 \(\|W_g\|_{\rm HS}=\sqrt{a_0}\)，再对噪声项用三角不等式。所有 \(P_t\) 非扩张，故 \(\chi\le1\)。证毕。

**完整算子目标。** 更新至 \(H\) 后的 \(\|E_H\|_{\rm HS}\) 由 FH-L6 的静态缺口、目标相关乘积偏差和噪声传播共同控制；最新注入还满足
\(\|E_H\|_{\rm HS}^2\ge\|\xi_H\|^2/\kappa_H\)。FH-L7 给明确有限窗口激励下的条件界。它们分别约束实际访问的方向、指定完整目标及每次噪声的后续传播，不能由 (R.2) 的平均预测界推出。

## 8. 已闭合接口、条件性结果与开放项

| 项目 | 本稿状态 | 精确边界 |
| --- | --- | --- |
| 有界过程噪声的物理平均及实际风险 | FH-R1 完整证明 | 有限 \(H\)，常数显式依赖状态尺度；期望使用确定核上界。 |
| V-MDS 高概率物理界 | FH-R3 完整证明 | 分别证明状态、能量事件再取交集；没有在未来事件上重用原 MDS 条件。 |
| 比最坏 \(K_H\) 转换更细的界 | FH-R4 完整证明 | 真实注入按后缀自核比付费；幅度版证书可从已观测前缀计算，仍保留初始绝对核尺度。 |
| 同初态无噪对照 | FH-R5 完整有限时域鲁棒性证明 | 同时包含标签漂移、输入特征漂移和算法算子漂移；不是固定特征标签噪声模型。 |
| 物理风险与归一化风险的分离 | FH-R6 族内解析例子 | 有界创新可指数放大；仅有限方差可有无穷无条件物理风险。 |
| 末槽风险 | FH-R7 条件证书已证明 | 未从平均预算声称末槽衰减率；需查询相关的实际投影传播小。 |
| 有限方向与完整算子恢复速度 | FH-L6/L7 条件命题已证明 | 自然受扰轨迹的覆盖、可用窗口常数、目标静态缺口与更细噪声传播仍待证明；未移用 IID L3/L4。 |

**审阅记录。** 已核对 \(H=1\)、严格过去创新索引、\(d\) 维总能量单位、\(\tau\) 端点依赖、零预测基准的比较方向、未来事件不改变原条件期望、同初态比较的特征和标签共同变化，以及族内两步反例的源权重符号。统一稿另记录交叉审阅与实验接口核对；任何后续实验只作为实现核验，不改变这些解析结论的假设。
