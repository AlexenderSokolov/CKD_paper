# 第十七轮逐式复核｜BP.3 与固定 A1 根式轨道

- **BP.3 四阶失谐商：PASS。** 在 $G=\operatorname{diag}(2,1)$、$0\le T\beta\le C_0$ 下，全深度真实末槽尾界与四相位拼接通过。稿内未见实质缺口。
- **BP.3 物理标签补证：PASS。** 在同一有界失谐族、任一预先固定的正定度量紧集以及统一有界的读出内，source 固定点末槽误差与 matched row 全深度求解误差分别通过。稿内未见实质缺口。
- **A-L2.3 固定 A1 根式轨道：PASS。** 上对数指数等于 4；临界归一化上极限与 $\lambda^{-2}$ 的双向比较成立。$\lambda>0$ 尚未判定，固定轨道的尖锐低包络仍开放。

两个冻结父题均为 **NEEDS_REVISION（保持开放）**。逐式审稿人 `chat_4cbbd330-a4f1-0634-2203-bda398af51f2` 未参与三份稿件及其所用证明的写作。BP.3 两稿作者为 @prism（`chat_571d1e08-03b9-45c8-b927-e8bd49a2360d`）；A1 端点稿作者为 @quartz（`chat_0d5643c9-f354-4eee-b085-c30986c72233`），Director（`chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`）参与证明路线。以下结论来自解析复核。

## 冻结合约与实读版本

注册条目的 SHA-256 按排序键、紧凑 UTF-8 JSON 重算，条目内的摘录分别与冻结任务卡 §6.3、§10 原文匹配。BP.3 为 `3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`，A-L2.3 为 `545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。下列为实际文件字节 SHA-256，三个受审稿均匹配指定版本。

- [冻结清单](../../PACKAGE_MANIFEST.json) `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`；[问题注册表](../../plan/04_QUESTION_REGISTER.json) `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`；[复核规则](../../plan/03_REVIEW_AND_CLOSURE.md) `d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a`。
- BP.3：[冻结任务卡](../../tasks/B_DEPTH_ALL_REMAINING.md) `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6`；[调和权尾稿](../theory/B_PROPAGATION_JOINT_DETUNING_HARMONIC_TAIL.md) `24e801b1a042f03f3e448198fdafc65d46d46bc008baa34105cdfa15b83d3079`；[物理补证](../theory/B_PROPAGATION_JOINT_DETUNING_PHYSICAL.md) `d277f6c8e1f47252122971e40dc1a73abc8997b33d55dbac45b2937c7ff8638d`。
- BP.3 证明依赖：[第一层](../theory/B_PROPAGATION_JOINT_DETUNING_FIRST_LAYER.md) `7d078823647343f7b04dcdccd361d7685cdc3c4d2b32157cb858bf364a26798a`；[固定层](../theory/B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md) `c95481fdfee0e3234846ba49a565a61409fe30b3ce0bd975047ce87845d2e7ca`；[固定点](../theory/B_PROPAGATION_JOINT_DETUNING_FIXED_POINT.md) `5134bc75a85e30d5ab199330e53a9c824f03346353fc6396eee2bd7634a34ced`；[长深度有限前缀证书及协议](../theory/B_PROPAGATION_LONG_DEPTH.md) `6c6a70ba8d1a63c56878e34fa697fc27e945de853d686723250fdffecb6b115a`；[父题登记主稿](../theory/B_SOURCE_MATCHEDROW.md) `0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b`。
- BP.3 [固定层前审正文](fourteenth_equation_audit_BP3_fixed_detuning.md) `4359b9148dea37a8b73e9aa4578e37619eceae7b6102f65fa138d58f9313b84b`；[前审回执](fourteenth_equation_audit_BP3_fixed_detuning.json) `95961c7d72ac8eecd22c2369fd2a3429d22b9758f8cb56c63c241f462c12e990`。
- A-L2.3：[冻结任务卡](../../tasks/A_L1_L2_ALL_REMAINING.md) `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`；[端点稿](../theory/A_L2_A1_algebraic_endpoint.md) `fe8a2560febeaabc06be238cfc7955f852eb21db692205cb6e3cc7e51aa60487`；[A1 真实轨道](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`；[全谱真 Hardy 尾](../theory/A_L2_two_frequency_target_tail_remainders.md) `ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301`。
- 全谱前审：[逐式正文](twelfth_equation_audit_A_L2_3_full_spectrum.md) `a3eb75e62d2409df12dea2d8b05a755d7ad485f6403a2f0c2838403d7f7f974f` 与[回执](twelfth_equation_audit_A_L2_3_full_spectrum.json) `9f13217e00e1046d5e0cb7fecda34914fa41abeb66ecb0c5de99ffc1741b2279`；[对抗正文](twelfth_adversarial_audit_A_L2_3_full_spectrum.md) `7cfdab73d7b4b4950d83a4a1203d38305393e19e15ffdf1006e953c4123caea4` 与[回执](twelfth_adversarial_audit_A_L2_3_full_spectrum.json) `3552ba57286c3e584a5d1c35c93d5f8cb5dafbd99c33715cddaa194898098008`。
- A1 引用的外部定理：[Bugeaud (2012), Theorem E.10](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=267)，书页 249、PDF 第 267 页；实读 PDF 的 SHA-256 `21c2fb56d4872cd234c625450e88aad46cb4131dd88326f32b8540e0defb880e`。
- A1 所列量词对照，未作为端点证明前提：[原冻结 $\sigma=3$ 族](../theory/A_L2_frozen_sigma3_all_integer_envelope.md) `0c4a5bfad0de04d1f44d5cd702f53d7e979f7e7d545cee31903939fdcc6d7098`；[另一固定轨道的峰值见证](../theory/A_L2_sigma_gt_two_arithmetic_failover.md) `176ccfb22e4c24362ab18a51451b52afab13ff87d707eda8a3ffa341f1cf40ff`。

## BP.3｜四阶失谐商

**实际轨道、(2)–(4) 的有限端点。** 取 $m=4\lceil T/4\rceil$。保留真实整行分母 $Z_t$，上左前缀在相似、三角求逆和矩阵幂下均封闭。由 $d^0_t\xi_t^0=4^{-1}\sum_k\langle \nu_t^0,\nu_k^0\rangle\xi_k^0$，四相位对称核具有特征值 1 的正向量；用这个向量加权的二次型给 $S^0\preceq I$。真实状态与周期状态差 $O(t/m)$；核差逐槽相加并补上最多三个相位的未满周期，得到 $Z_t-td_t^0=O(1+t^2/m)$。分母下界给 (2)。

式 (3) 来自 $2\Re\langle\Delta_t,h_t\rangle=\|h_t\|^2-\|h_{t-1}\|^2+\|\Delta_t\|^2$；$h_{s-1}=0$，尾端系数是 $(\omega_m-\omega_{m+1})+\omega_{m+1}=\omega_m$。对 $F_t(h)=\langle B_t h,h\rangle$，第二次分部求和恰为
$$
\gamma_sF_s(h_s)-\gamma_mF_{m+1}(h_m)
+\sum_{t=s+1}^m\{\gamma_t[F_t(h_t)-F_t(h_{t-1})]+(\gamma_t-\gamma_{t-1})F_t(h_{t-1})\}.
$$
首项和增量平方项耗用至多 $(J/s)D_1$；交叉项耗用 $\tfrac14D_1$，换成 $t-1$ 的权后剩余系数至多 $4J^2\omega_{t-1}/(t-1)^2$。权差产生 $3J/t^2+JD/(sm)$；末项由 $\omega_{m+1}\ge\omega_m/4\ge J\gamma_m$ 支付。扣除 $S^0$ 与 (2) 的误差后，权差尚有 $D/2-E-JD/s\ge1$，所以 (4) 的 $\tfrac12D_1$ 和 $\sum\omega_t\|h_t\|^2/m$ 均留下。单槽尾块 $m=s$ 时内和为空，首尾项仍给相同推导。

**(5)–(6) 的增长深度常数。** 在 $t\ge\varepsilon m$，$Z_t^{-1}\le(q_-\varepsilon m)^{-1}$；沿收缩迭代累加 (4) 得 (5)。早段是因果压缩，其 $\|BV^k x\|_w^2$ 在该段至多 $4$ 倍输入早段平方范数，故为 $O(\varepsilon m)$（没有落入早段的槽时为零）。用 (5) 选一个 $k\le j$，再以 $BV=VB$ 和收缩把估计传给 $j$。$\varepsilon=(j+1)^{-1/2}$ 给 $\sqrt m(j+1)^{-1/4}$。首部维数固定，绝对值三角矩阵的 Neumann 和由正的统一对角枢轴控制；首尾交叉块的平方和由 $\sum_t t^{-2}$ 控制。矩阵幂的有序卷积继承统一 $\ell^2$ 界，首部输入只贡献 $O(1)$，遂得到 (6)。$j=0$、以及 $j$ 大到早段为空，均符合估计。

**(7)–(9) 的紧区间一致性。** 用实际 $c=m\beta$ 构建四相位光滑核；块坐标中实际角为 $r\pi/2-cu_n-r\beta$，故完整核与连续核的 $C^2$ 差为统一 $O(m^{-1})$。相邻行差因步长 $4/m$ 将该核差再乘 $O(m^{-1})$；差分右端的四项几何和等于 $4e^{-4icu_n}\mathbf1+O(m^{-1})$。对角和相邻块代入 $f_c$ 后合成 $B_c(u_n,u_n)f_c(u_n)+O(m^{-1})$，其余完整块行差给 $\partial_u B_c$ 的 Riemann 和，缺尾长度 $O(m^{-1})$。四个白化相位互异，Fock 的 0–3 阶投影给 Vandermonde 非退化；Gram 的正定下界在紧集统一。连续积分等式微分后是第二类方程，迭代核的阶乘界保证解及其所需光滑范数统一；零端点的积分等式用两边同时为零恢复。

拉回标准化 Gram 能量，$L=\operatorname{tril}\Gamma$ 且 $L+L^*-\Gamma=I$；将 $H=I-L^{-1}\Gamma$ 代入验证耗散恒等式，$I-H$ 在紧集上一致可逆。块扰动及相邻度量之比均为 $O(m^{-1})$ 量级的小变动，可选固定 $\rho<1$。差分误差中的远历史系数为 $O(m^{-1})$，首块误差有界。展开几何递推后，驱动 $a_n=O(\rho^n+m^{-1})$ 满足 $\sum_{n<m/4}a_n=O(1)$，故离散 Gronwall 的附加项为 $O(m^{-1})$。换到原逐槽时间只差 $O(m^{-1})$，并用 $t\rho^{\lfloor(t-1)/4\rfloor}=O(1)$，得到 (9)。在 $\beta=0$ 时右端差恰为 4，以上常数与极限同样成立。

**(10) 及末槽截断。** 两次预像的右端依次为 $\operatorname{diag}(d_c)f_c$、$\operatorname{diag}(d_c)g_c^{[1]}$，在零处均消失；两边同时除去因子 $u$ 得零端点连续延拓。分相位的分子分母乘 $4/m$ 后各有 $O(m^{-1})$ 网格误差，连续比值有界，真实分母至少 $4tq_-/m$，因此算子误差为 $O(1/t)$，首槽亦成立。代入两次即得 (10)，且 $\|d\|_2=O(1)$。第 $T$ 行范数至多 $(q_-\sqrt T)^{-1}$，与 (6)、交换性及幂界合用，前两项给 $O((j+1)^{-1/4}+T^{-1/2})$。取 $k=\lfloor\sqrt T\rfloor$，后段 $\ell^2$ 尾是 $O(k^{-1/2})$；首段必须通过 $\widetilde A$ 平滑，其预像 $\widetilde Q^{-1}\operatorname{diag}(Z)e_{\le k}$ 的范数是 $O(\sqrt k)$，因为 $\widetilde Q+\widetilde Q^*=I+\operatorname{Gram}(\nu)$ 且 $Z_te_t=O(1)$。两段得到 $O(\sqrt{k/T}+k^{-1/2})$，在真正的第 $T$ 槽合为 $O(T^{-1/4})$。

**任意增长层与四相位拼接。** 上界同时覆盖全部整数 $j\ge0$，因此任意 $j(T)\to\infty$ 都使瞬态消失。对 $T\beta\to c$、$r=(T-1)\bmod4$ 固定的序列，固定层的 Riemann 和证明同样适用于本稿的实角路径；它只需状态一致逼近、分母下界及剔除早段历史的 $O(\delta/\varepsilon)$，无须根为有理点。先逐固定 $j$ 取极限，得到连续尾 $\lvert V_{j,r}(1)-f_{c,r}(1)\rvert\le C(j+1)^{-1/4}$；然后有限个 $j<J$ 取最大、其余用真实和连续两条尾界，最后令 $J\to\infty$，得到全深度一致比较与峰值上确界收敛。四个余类均可取，末槽没有相位平均。相位或 $T\beta$ 若随序列切换，可与相应相位、对应 $c=T\beta$ 的连续剖面比较：否则由有限相位和参数紧致性取反例子列，利用固定层对 $c$ 的连续性及统一尾界即矛盾。不同相位无需共享一个标量峰值。

## BP.3｜实际物理标签

**协议与紧集。** 原 source 在槽 $t$ 预测时只用了 $s<t$ 的单位增益更新 $r^*_s\phi_s^*/K_{ss}$，故 $Qr^*=y$；matched row 从零预测迭代，固定点预测是 $y-r^*$，因此 $r^{(L)}=r^*+U^L(y-r^*)$，零层给 $y$。物理标签是实际固定读出 $Bz_t$，真实下一槽用 $B=(2\cos\alpha,-1)$。给定正定矩阵紧集可固定 $0<g_-\le g_+<\infty$；核、相似及状态的 Lipschitz 界均统一，四相位的加权自保持关系对非对角 $G$ 同样成立。于是调和权稿的 (4)–(6) 对这一紧集适用，无须假设常自核或二维坐标轴互相 $G$ 正交。

**块差分与 source。** 式 (2) 正是当期和上期因果块方程逐项相减；当期对角块保留下三角，前一块出现 $B_{n,n-1}-L_{n-1}$。同相位相隔四槽的状态角差为 $-4\beta$，故 $y_n-y_{n-1}=O(m^{-1})$，历史块差也为 $O(m^{-1})$；首块有限回代有界。在同一连续点 $u_n$ 合并两个局部块后，按同一点相似到 $\Gamma(u_n)$，与 $I-\operatorname{tril}(\Gamma)^{-1}\Gamma$ 的差为 $O(m^{-1})$。Vandermonde 正定下界也对 $G$ 统一：例如对 $M=G^{1/2}R(-cu)$，沿 $M^{-\top}(1,2)^\top$ 的归一方向投影，四个投影是同尺度的 $\pm1,\pm2$，分离至少 $\sqrt{g_-/5}$；Fock 归一因子由 $g_+$ 控制。用同一能量恒等式、几何展开与 Gronwall 得真实源残差 $O(m^{-1}+\rho^{\lfloor(t-1)/4\rfloor})$。在 $k=\lceil a_0\log(2+T)\rceil$ 截取首段，后段的 $\ell^2$ 范数为 $O(T^{-1/2})$；首段经 $\widetilde Q^{-1}\operatorname{diag}(Z)$ 的预像范数至多 $O(1+k^{3/2}/m)$，由 $\sum t^2\rho^{2\lfloor(t-1)/4\rfloor}<\infty$ 得到。故 $\sup_L\|[U^Lr^*]_T\|=O(T^{-1/2})$，包括 $\beta=0$、零读出和 $L=0$。

**两次 Volterra 预像与 matched row。** 物理剖面 $Y$ 由原 $B$ 固定读出，真实取样差为 $O(m^{-1})$。求解时右端依次为 $\operatorname{diag}(d_c)Y$ 与 $\operatorname{diag}(d_c)g_1$，均在零处消失；Gram、Volterra 级数与逐阶微分给两次解所需的一致光滑性。分相位比较行分子、分母后，误差仍为 $O(1/t)$。于是 $D_\xi y=\widetilde A^2 z+\widetilde A d+e$，第一项用 (6) 再乘末槽行范数，第二项用同一个行范数和 $\|d\|_2=O(1)$，第三项用 $\lfloor\sqrt T\rfloor$ 截断。加上 $U^Lr^*$ 的统一界，得到 (1) 第二项。两项相加控制任意 $T,L\to\infty$ 路径，包括所列的对数与正幂增长。

**有效门槛与父题。** 子域上 $\|r_T^*\|\le C_S/T$，按稿中给出的两个 $T$ 门槛和 $L$ 的充分整数门槛可分配 $\varepsilon-\delta$、$\delta$。公式依赖统一常数的上界；若给数值门槛，仍须为指定的紧集提供可认证的常数上界，稿中未列数值。较短前缀的既有证书可认证距固定点的求解误差；此时总误差仍须先核 source 固定点。**冻结父题的首个实质缺口**是超出 $0\le T\beta\le C_0$ 的一般固定真实非周期系统与实际 $G$ 上，同一物理指标的有效 source 门槛及接入 BP.2 的联合深度覆盖。固定非零 $\beta$ 随 $T\to\infty$ 就已离开本次通过的子域。

## A-L2.3｜固定 A1 根式轨道

**真实轨道及 (3)。** A1 §5 取两守恒块 $G_i$，白化半径均为 1，使用原相邻状态、原 Fock 核、物理 $W_g=BG^{-1/2}\pi_1$ 及无回访单位增益 source，误差为可见平方 HS，$V=D_0>0$。$1,\alpha_1,\alpha_2$ 的有理线性无关由 $\sqrt2,\sqrt3$ 的独立翻号给出；四共轭乘积为非零整数给有效的 $7^{-3}\|h\|_\infty^{-3}$。核对了 E.10 的 $m\ge2$、线性式独立、实代数系数及正指数条件。对维数 $r\ge2$ 的有理子空间取 $r$ 个原坐标，限制的 $L$ 与适当的 $r-1$ 个坐标式独立，且 $H^{r-1}|L(x)|<H^{-\epsilon/2}\le\|y\|_\infty^{-\epsilon/2}$；$S=\varnothing$ 时，E.10 每次降到有限个真有理子空间。直线上 $L$ 沿非零有理方向不为零，故只留下有限高度。最近整数满足 $Q\le H\le C Q$，用 $\epsilon/2$ 余量覆盖该常数；有限个剩余距离全正，给对所有非零 $h$ 的 (3)。这一步不产生统一二次常数或有效的 $\kappa_\epsilon$。

**(4) 的真实全整数上界。** 以有效三次频距调用全谱稿的 (2)–(4)、(8)，保留 $p_k<N^{-4/5}$、$\|k\|_\infty\le8M_N$ 的主谱，外侧真谱和为 $o(V^2N^{-2})$。$Q_N=\lceil16M_N\rceil$ 覆盖主谱两两差频及与物理支撑的差频；支撑有限且质量严格正，最终不落在主谱。位移 $O(N^{-4/5})=o(d(Q_N))$，因此投回圆周仍保留至少 $c\,d(Q_N)$ 的弦距。沿每个物理极点的两侧短弧排序，第 $j$ 个归一化零点的短弧距至少 $cj\,d(Q_N)$；径向移到盘外不会缩小到该极点的距离。用 $\sum j^{-2}<\infty$ 和五项向量 Cauchy–Schwarz 得分子平方总和 $\lesssim V^2d(Q_N)^{-2}$；径向权 $\delta(1+\delta)^{-N}\le1/N$。加回谱外余量并使用全谱的真实尾等价，即得 (4)。用 $\epsilon=\eta/2$ 得 $4+\eta$，常数可以随固定轨道及 $\eta$ 变化。

**(5) 的实际极点与 (6) 的径向时间尺度。** 真实下一槽标签按 A1 记号为 $BZ_t=x_{t+1}$；端点稿第 37 行把下标写作 $x_t$，是记号误差。首状态 $x_1=(1,1)^\top,\ x_0=0$ 给 $BZ_1=(2\cos(2\pi\alpha_1),2\cos(2\pi\alpha_2))^\top\ne0$，足以确认至少一个实际 $v_a\ne0$。循环鸽巢给 $0<d(Q)\le(Q+1)^{-2}$；其最小化向量的高度必趋于无穷，$k_Q=a+h_Q$ 的高度 $K_Q\le Q+1$。原角弦距在 $4d(Q)$ 和 $2\pi d(Q)$ 间；有效三次频距在实际 $\|h_Q\|_\infty\le K_Q+1$ 上排除阶乘小的零点偏移与差频同阶。因此盘外点到该实际极点的距离仍为 $\asymp d(Q)$。其余潜在极点固定分离，贡献有界，不能抵消所选非零留数的发散，得到 (5)。径距满足 $cp_kK_Q^{-6}\le\delta_k\le Cp_k$；取 $N_Q=\lceil1/\delta_k\rceil$ 后 $N_Q\delta_k\in[1,1+\delta_k)$、$(1+\delta_k)^{-N_Q}\ge e^{-2}$，且 $M_{N_Q}\asymp K_Q$。真实 Hardy 尾的 (7) 单点贡献给 $N_Q D_{N_Q}^2/V^2\gtrsim d(Q)^{-2}$，再用 $M_{N_Q}\lesssim Q$ 得 (6)。允许 $Q$ 远大于实际 $K_Q$ 或不同 $Q$ 重复使用同一原子；$N_Q\to\infty$ 足以抽出严格递增的子列。

**区分三个判定。** Dirichlet 上界与 (6) 给 $M_N^4$ 峰值子列，和 (4) 的任意 $4+\eta$ 上界共同得到 (1) 的上对数指数 4。临界比较必须保留 $Q^2d(Q)$：若 $\lambda>0$，(4) 给 $\limsup_N ND_N^2/(V^2M_N^4)\lesssim\lambda^{-2}$；沿实现 $\lambda$ 的 $Q$ 子列，(6) 给反向界，且 $\lambda=0$ 时该上极限为 $+\infty$。有限高度的距离均正，故 $\lambda>0$ 等价于 $\inf_Q Q^2d(Q)>0$；比较只给常数倍的量级，不给精确的上极限常数。**本稿首个未判定的实质问题**是该固定根式对是否具有统一二次盒距。固定 A1 的尖锐低包络仍开放；允许随 $N$ 选成员的冻结族上确界、另一条三次近共振轨道均不能代入这个固定轨道的极限。**冻结父题仍开放**，这份点态结果未覆盖其余原域要求的显式同域匹配。
