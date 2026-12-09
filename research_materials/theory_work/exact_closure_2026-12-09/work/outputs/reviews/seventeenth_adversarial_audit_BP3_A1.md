# 第十七轮独立对抗审查：BP.3 与 A-L2.3

**三份子结果均为 PASS；BP.3 与 A-L2.3 的冻结父题仍开放。**

- **BP.3 失谐输入：**在固定实际度量 \(G=\operatorname{diag}(2,1)\)、\(0\le T\beta\le C_0\) 内，真实矩阵幂的末槽尾界及四相位全深度拼接成立。
- **BP.3 物理标签：**在同一有界缩放失谐域内，对实际 \(G\) 属于任一预先固定的正定紧集的真实下一槽标签，source 在线末槽误差和 matched row 全深度求解尾均通过。
- **A-L2.3 固定 A1 根式轨道：**上对数指数 \(4\) 与临界峰值常数的盒距归约均通过。该轨道的二次盒距是否有正下界，以及其尖锐下包络，仍未判定。

审稿人 `chat_5673da1d-f6a8-8830-fb11-0135f1321fbc`，未参与三份稿件写作或推导。BP.3 两份稿件作者为 @prism；A1 补证作者为 @quartz，Director 参与提出证明路线。本回执据冻结合同和解析证明判定；引用稿中的数值诊断不作定理证据。

## 冻结合同与实际 SHA-256

注册表按键排序、紧凑 JSON、UTF-8 重新计算题条目哈希。BP.3 §6.3 要分开认证 source 物理门槛和 matched row 求解尾，并覆盖原域的短长深度接桥；A-L2.3 §10 要分开比较固定真实轨道与固定参数族，保留实际物理目标、全部时标量词及同域匹配要求。

- [注册表](../../plan/04_QUESTION_REGISTER.json)：`54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。
- BP.3 条目：`3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`；[B 任务卡](../../tasks/B_DEPTH_ALL_REMAINING.md)：`a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6`。
- A-L2.3 条目：`545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`；[A 任务卡](../../tasks/A_L1_L2_ALL_REMAINING.md)：`a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`。
- [冻结清单](../../PACKAGE_MANIFEST.json)：`e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`；[复核规则](../../plan/03_REVIEW_AND_CLOSURE.md)：`d172afbb700ff39225106165d7922f42ba3e2f483cc7f6888c9ea12ce267454a`。

## 1. BP.3：失谐商全深度尾界 — PASS

[调和权稿](../theory/B_PROPAGATION_JOINT_DETUNING_HARMONIC_TAIL.md) 的实际 SHA-256 为 `24e801b1a042f03f3e448198fdafc65d46d46bc008baa34105cdfa15b83d3079`。证明依赖的实际版本：

- [第一层及真实轨道](../theory/B_PROPAGATION_JOINT_DETUNING_FIRST_LAYER.md)：`7d078823647343f7b04dcdccd361d7685cdc3c4d2b32157cb858bf364a26798a`。
- [四相位固定层](../theory/B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md)：`c95481fdfee0e3234846ba49a565a61409fe30b3ce0bd975047ce87845d2e7ca`。
- [离散固定点](../theory/B_PROPAGATION_JOINT_DETUNING_FIXED_POINT.md)：`5134bc75a85e30d5ab199330e53a9c824f03346353fc6396eee2bd7634a34ced`。
- [精确四周期边界](../theory/B_PROPAGATION_PERIODIC_RAMP_LIMIT.md)：`c9a129f648f80b87a7a11ea3805a030e016fe04185dfa23eef135d86d03cf2fe`。

**式 (3)–(4)：有限收缩需要两端都支付。** 从 \(2\operatorname{Re}\langle\Delta_t,h_t\rangle=\|h_t\|^2-\|h_{t-1}\|^2+\|\Delta_t\|^2\) 得 (3)，首端 \(h_{s-1}=0\)，末端必须保留 \(+\omega_{m+1}\|h_m\|^2\)。对 \(B_t-B_{t+1}\) 再相减，末端为 \(-\gamma_m\langle B_{m+1}h_m,h_m\rangle\)，无论其符号，均由 \(\omega_{m+1}\ge\omega_m/4\ge J\gamma_m\) 支付。首端 \(h_s=\Delta_s\) 与其余增量平方一起至多占 \((J/s)D_1\le D_1/4\)，Young 交叉项再占 \(D_1/4\)。权差支出后仍有 \(a-1-(E+3J+4J^2)\ge1\) 以及 \(D/2-E-JD/s\ge1\)。后一余量来自折扣，正是 (4) 中 \(m^{-1}\sum\omega_t\|h_t\|^2\) 的来源。卷积转移到全矩阵时，固定首块的绝对值矩阵幂可和，头到尾的每列平方可和；两处都保留实际 \(Z_t\)。

**式 (5)–(6)：任意深度的常数统一。** 耗散沿迭代求和控制晚槽，早槽压缩仍为同一权下的因果收缩，初值逐槽有界给早段平方范数 \(O(\varepsilon m)\)。先在 \(0,\ldots,j\) 选出晚段小的一层，再把该层的全范数经 \(BV=VB\) 传到第 \(j\) 层。取 \(\varepsilon=(j+1)^{-1/2}\)，得到 \(O(\sqrt m(j+1)^{-1/4}+1)\)。\(j=0\) 时阈值为 \(m\)，晚段仍包含末槽；当 \(\varepsilon m<s\) 时早段为空，估计也成立。此处没有先固定 \(j\)，也不需要对 \(j\) 取上限。

**式 (9)：使用实际 \(c=m\beta\)，无需假定失谐离极限只有 \(O(m^{-1})\)。** 在 \(t=4n+r+1\) 的实际相位中，\(r\pi/2-cu_n-r\beta\) 相对连续相位只差 \(-r\beta\)；\(\tan\beta,\sec\beta\) 带来的差连同前两阶导数在 \(c\in[0,2C_0]\) 上都是 \(O(m^{-1})\)。相邻完整块的核差为 \((4/m)\partial_u B_c+O(m^{-2})\)；四项指数右端与 \(4e^{-4icu_n}\mathbf 1\) 相差 \(O(m^{-1})\)。缺去的局部区间长 \(O(m^{-1})\)，故代入 Volterra 解的残量同阶。四相位归一 Gram 一致正定；令 \(F=I-H=L^{-1}\Gamma\)，则 \(\Gamma-H^*\Gamma H=F^*(L+L^*-\Gamma)F=F^*F\)。该恒等式给出统一严格收缩；相邻能量范数比为 \(1+O(m^{-1})\)。对 \(O(m^{-1})\) 历史耦合先展开几何递推，再用离散 Gronwall；驱动项 \(\rho^n+m^{-1}\) 在全 \(m/4\) 块上的总和是 \(O(1)\)，故剩余卷积为 \(O(m^{-1})\)。首块允许 \(O(1)\) 偏差，不能直接用端点的 \(O(m^{-1})\) 误差覆盖全前缀。\(c=0\) 时指数和直接为 \(t-1\)，上述估计无除零。

**式 (10)：逐个处理末槽误差。** 两个预像的右端均含 \(\operatorname{diag}(d_c)\)，在零处消失；对角连续核可逆，第二类 Volterra 迭代和逐次求导给统一光滑性。每相位 Riemann 和的绝对误差为 \(O(m^{-1})\)，除以实际分母的下界 \(4tq_-/m\) 得 \(O(1/t)\)，而 \(t=1\) 直接由有界行平均处理。由此 \(d_t,e_t=O(1/t)\)。(10) 的首项经一次 (6) 和一次末行 \(\ell^2\) 界，第二项经幂界与同一末行估计。第三项不能用 \(\|e\|_2=O(1)\) 直接声称末槽趋零：截断到 \(k=\lfloor\sqrt T\rfloor\)，利用 \(\widetilde Q+\widetilde Q^*=I+\operatorname{Gram}(\nu)\) 得 \(\|\widetilde Q^{-1}\|\le2\)，首段精确写成 \(\widetilde A u\)，其中 \(\|u\|_2=O(\sqrt k)\)。首段末槽 \(O(\sqrt{k/T})\)，尾段 \(O(k^{-1/2})\)，合为 \(O(T^{-1/4})\)。

**四相位拼接。** 延长到 \(m\) 不改变原第 \(T\) 槽，\(m-T\le3\) 且相位取 \(r=(T-1)\bmod4\)。沿任意 \(T\beta\to c\) 的固定相位列，固定 \(j\) 的收敛可用固定层归纳（\(m\beta\to c\)，取样点趋于 1）；固定点随 \(c\) 连续。先控制有限个 \(j<J\)，再用实际与连续两个尾界 \(O((J+1)^{-1/4})\) 及有限尺寸项控制 \(j\ge J\)，最后令 \(J\to\infty\)。因此四个相位各有全整数深度的一致响应极限，取幅度上确界合法；即使相位交替或 \(T\beta\) 不收敛，式 (1) 仍保证每条 \(j(T)\to\infty\) 路径的实际瞬态趋零。

**首个实质缺口：**在该子结果内未发现。对父题，失谐商本身不提供 source 的物理门槛；下节物理稿补上有界 \(T\beta\) 内的一段。若 \(T\beta\to\infty\)，这里的 \(O(t/m)\) 比较常数及固定折扣选择失去所需的一致性，不能用本证明判定。

## 2. BP.3：实际正定度量紧集内的物理残差 — PASS

[物理稿](../theory/B_PROPAGATION_JOINT_DETUNING_PHYSICAL.md) 的实际 SHA-256 为 `d277f6c8e1f47252122971e40dc1a73abc8997b33d55dbac45b2937c7ff8638d`。直接使用上节同版调和权稿和[有限前缀求解证书](../theory/B_PROPAGATION_LONG_DEPTH.md)（`6c6a70ba8d1a63c56878e34fa697fc27e945de853d686723250fdffecb6b115a`）的式 (1)、(3)–(4) 及其深度阈值。

**对象及统一性。** 原合同的标签是 \(y_t=Bz_t=x_{t+1}\)，\(B=(2\cos\alpha,-1)\)，确实属于稿件的有界固定读出；其它固定线性 \(B\) 只是同一估计的推广，不计入父题覆盖。每条轨道内部 \(B,G,\beta\) 固定。取 \(0<g_-I\preceq G\preceq g_+I\) 覆盖给定紧集。状态有界后，核正下界、自核、相似矩阵、Lipschitz 常数及 \(J,E\) 都可用共同常数；四周期平均 \(S^0\preceq I\) 的正权 Schur 证明逐个 \(G\) 成立，依然保留真实 \(Z_t\)。一致 Gram 下界也可直接量化：在四相位未白化单位向量 \(z_r\) 上，令 \(\ell_r(w)=z_r^\top G^{-1/2}w\)，二次多项式 \((\ell_r^2+\ell_r)/2\) 在四个 \(G^{1/2}z_j\) 上恰为 \(\mathbf1_{j=r}\)。乘上目标相位的 Fock 归一化补偿得到与四个 \(\nu_j\) 对偶的向量，平方范数至多 \(e^{g_+}(1/(4g_-)+1/(2g_-^2))\)。因此最小 Gram 特征值至少是此上界的四倍的倒数。若把 \(G=0\) 加入，精确四周期的实际 \(y_t=-x_{t-1}\) 给出 \(|r_t^*|=|y_t-y_{t-1}|=1\)（\(t\ge2\)），表明正定边界不能省略；该例在声明域外。

**source：块差分及有效门槛。** 在线先预测后更新给 \(Qr^*=y\)。块行相减的近邻项确为 \(B_{n,n-1}-L_{n-1}\)；同一相位相隔四槽只转 \(-4\beta\)，故 \(y_n-y_{n-1}=O(m^{-1})\)，所有历史块行差也是 \(O(m^{-1})\)。四维单位下三角 \(L_n\) 的逆一致有界。近邻传播相差 \(O(m^{-1})\) 于 \(\Gamma\) 能量下的严格收缩 \(I-\operatorname{tril}(\Gamma)^{-1}\Gamma\)，其能量换度比为 \(1+O(m^{-1})\)。首块由因果回代有界，几何展开与 Gronwall 给 \(\|r_t^*\|=O(m^{-1}+\rho^{\lfloor(t-1)/4\rfloor})\)。取 \(k=\lceil a_0\log(2+T)\rceil\)，截去的几何尾和全前缀 \(m^{-1}\) 部分的 \(\ell^2\) 范数均为 \(O(T^{-1/2})\)。首段用 \(\widetilde Q^{-1}Z\) 转成 \(\widetilde A\) 像，预像范数由 \(\sum t^2\rho^{2\lfloor(t-1)/4\rfloor}<\infty\) 及 \(k^{3/2}/m=O(1)\) 控制。故 \(\sup_L\|[U^Lr^*]_T\|=O(T^{-1/2})\)。

**matched row：两次 Volterra 预像及全后续层。** 冻结递推给 \(r^{(L)}-r^*=U^L(y-r^*)\)，零层也成立。物理剖面 \(Y\) 与实际 \(y\) 逐槽相差 \(O(m^{-1})\)。依次对 \(\operatorname{diag}(d_c)Y\) 和 \(\operatorname{diag}(d_c)g_1\) 求解第一类积分式；两个右端在 \(u=0\) 都为零，因而微分后的第二类解积分回去不丢常数。共同 Gram 下界保证两次求逆均匀有界，光滑核和右端保证所需的统一导数。实际分母的 Riemann 估计使 \(D_\xi y=\widetilde A^2 z+\widetilde A d+e\)，其中 \(z\) 逐槽有界而 \(d_t,e_t=O(1/t)\)。按上节的末槽截断得物理齐次项 \(O((L+1)^{-1/4}+T^{-1/4})\)，与 source 固定点传播合并给稿件式 (1)。因果性涵盖所有末槽相位。由 \(T\rho^{\lfloor(T-1)/4\rfloor}\) 有统一上界，source 充分门槛可取 \(\max(T_*,\lceil C_S/(\varepsilon-\delta)\rceil)\)；同时 \(T,L\) 均达到稿中 \((2C/\delta)^4\) 的充分规模后，所有后续层满足求解容差。常数可以用上述显式 Gram 下界、紧域核导数上界及几何和估计取保守证书；稿中未给数值最小整数。较短前缀的求解证书仍需单独满足 source 物理容差，才能保证总误差。源算法的有限层则用 \(I-Q\)，不能将 matched row 的任意联合层结论移给它。

**首个实质缺口：**在该子结果内未发现。**BP.3 父题仍开放**：对固定 \(\beta>0\)，当 \(T\) 无界时终会离开 \(T\beta\le C_0\)；一般固定非周期、非守恒实际 \(G\) 的有效 source 门槛，以及原系统域内未覆盖的短长深度接桥，尚不能由这一物理稿推出。

## 3. A-L2.3：固定 A1 根式轨道的临界端点 — PASS

[A1 根式轨道补证](../theory/A_L2_A1_algebraic_endpoint.md) 的实际 SHA-256 为 `fe8a2560febeaabc06be238cfc7955f852eb21db692205cb6e3cc7e51aa60487`。证明依赖的实际版本：

- [A1 固定真实轨道、物理谱像及有效三次频距](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)：`f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。
- [全谱真尾](../theory/A_L2_two_frequency_target_tail_remainders.md)：`ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301`。其原 [同域上界](../theory/A_L2_SHARPNESS.md)：`b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5`；[单频小弧和冻结原子估计](../theory/A2_single_frequency_endpoint_upper.md)：`fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4`。
- 全谱稿同版本审查：[逐式 JSON](twelfth_equation_audit_A_L2_3_full_spectrum.json) `9f13217e00e1046d5e0cb7fecda34914fa41abeb66ecb0c5de99ffc1741b2279`、[正文](twelfth_equation_audit_A_L2_3_full_spectrum.md) `a3eb75e62d2409df12dea2d8b05a755d7ad485f6403a2f0c2838403d7f7f974f`；[对抗 JSON](twelfth_adversarial_audit_A_L2_3_full_spectrum.json) `3552ba57286c3e584a5d1c35c93d5f8cb5dafbd99c33715cddaa194898098008`、[正文](twelfth_adversarial_audit_A_L2_3_full_spectrum.md) `7cfdab73d7b4b4950d83a4a1203d38305393e19e15ffdf1006e953c4123caea4`。对全谱式 (2) 的局部通过与当时的父题未闭合兼容。
- Bugeaud 2012，[Theorem E.10，书页 249／PDF 页 267](https://staff.dc.uba.ar/becher/aa/Bugeaud2012.pdf#page=267)：实取 PDF 字节 SHA-256 `21c2fb56d4872cd234c625450e88aad46cb4131dd88326f32b8540e0defb880e`；已核原文的实代数系数、独立线性形式和有限真有理子空间结论。
- 仅作范围对照：[固定 \(\sigma=3\) 族全整数结果](../theory/A_L2_frozen_sigma3_all_integer_envelope.md) `0c4a5bfad0de04d1f44d5cd702f53d7e979f7e7d545cee31903939fdcc6d7098`，及[另一条固定轨道的三次小除数见证](../theory/A_L2_sigma_gt_two_arithmetic_failover.md) `176ccfb22e4c24362ab18a51451b52afab13ff87d707eda8a3ffa341f1cf40ff`。

**式 (3)：固定频率的小除数。** 两个独立根式翻号排除非零有理关系。在任一正维有理子空间内，选使投影同构的原坐标 \(y\)，并以 \(L|_U\) 替换其中一个系数非零的坐标式，得到 \(r\) 个独立实代数线性式。整数投影不增高度，乘积至多 \(H^{r-3-\epsilon/2}\le \|y\|_\infty^{-\epsilon/2}\)，可用 \(S=\varnothing\) 的 E.10；逐次降维到有理直线后，非零线性值随高度线性增长，故只剩有限点。最近整数给 \(Q\le H\le C Q\)，先留出 \(\epsilon/2\) 的指数余量，再吸收有限例外，得到每个 \(\epsilon>0\) 的 (3)。这一步不给 \(\epsilon=0\) 或 \(\epsilon\downarrow0\) 的统一常数；有效三次下界由同一固定轨道的非零代数整数范数另行提供。

**式 (4)：全整数上侧。** 对 \(Q_N=\lceil16M_N\rceil\)，主谱两索引之间及主谱对物理支撑的差均在该盒内。实际三次下界给 \(d(Q_N)\gtrsim M_N^{-3}\)，所以主谱全部实际外盘零点的角位移 \(O(N^{-4/5})\) 一起可忽略。以任一物理极点为原点，正负短弧分别排序，第 \(j\) 个角距至少 \(c j d(Q_N)\)。半径大于 1 只增大到单位圆物理极点的距离；五项分子用 Cauchy–Schwarz 后按 \(\sum j^{-2}\) 求和，故无额外点数损失。全谱稿的质量与径向界以有效 \(\sigma=3\) 应用，主谱外余量为 \(o(V^2N^{-2})\)；主谱权重 \(\delta(1+\delta)^{-N}\le1/N\)。用全谱真尾相对等价加回余量，确得 \(ND_N^2/V^2\le C\,d(Q_N)^{-2}\)。

**式 (5)–(6)：下侧落在实际物理极点。** 作者稿第 37 行的例示把 \(Bz_t\) 写为 \(x_t\)；冻结合同实际为 \(x_{t+1}\)。直接代入 \(z_1=((1,1)^\top,0)\) 得 \(Bz_1=(2\cos(2\pi\alpha_1),2\cos(2\pi\alpha_2))^\top\ne0\)，故实际 \(V>0\)，至少一个固定 \(v_a\ne0\)；该笔误不影响下界。取实现 \(d(Q)\) 的 \(h_Q\)，循环鸽巢给 \(d(Q)\le (Q+1)^{-2}\)。无整数关系排除有界高度的重复见证，所以 \(K_Q=\|a+h_Q\|_\infty\to\infty\)，且 \(K_Q\le Q+1\)。实际零点位移 \(O(p_{k_Q})=o(d(Q))\) 依赖 \(\|h_Q\|_\infty\le K_Q+1\) 下的三次频距，因而即使最小差频远小于平均间距，也不被位移抹掉。近极点项为 \(\gtrsim \|v_a\|/d(Q)\)，其他有限项有界，不能相消。取 \(N_Q=\lceil1/\delta_{k_Q}\rceil\)，有 \(N_Q\delta_{k_Q}\ge1\) 且 \((1+\delta_{k_Q})^{-N_Q}\ge e^{-2}\)（充分大 \(Q\)）；阶乘质量与径向界给 \(M_{N_Q}\asymp K_Q\)。在反射点 \(w=1/\bar z_{k_Q}\) 的归一 Hardy 取值平方为 \(\delta_{k_Q}(1+\delta_{k_Q})^{-N_Q}\|B_{\rm phys}(z_{k_Q})\|^2\)，由单点取值界得到 (6)，不必对分子作非零的全谱下界。

**区分指数、临界常数和低包络。** \((3)+(4)\) 给每个 \(\eta>0\) 的全大整数 \(4+\eta\) 上界；\((6)\) 与鸽巢界给无界峰值子序列的 \(4\) 下界，因此上对数指数为 \(4\)。当 \(\lambda>0\)，\(Q_N/M_N\to16\) 与 \(\liminf_Q Q^2d(Q)\) 给临界上侧；沿实现 \(\lambda\) 的子序列用 (6) 给下侧，只需 \(M_{N_Q}\le C(Q+1)\)，不需 \(K_Q\asymp Q\)。\(N_Q\) 可从任何无界 \(Q\) 子序列再抽成严格递增；当 \(\lambda=0\) 时归一化峰值 limsup 为 \(+\infty\)。因有限盒距离皆正，\(\lambda>0\) 等价于 \(\inf_Q Q^2d(Q)>0\)，也等价于临界 \(O(M_N^4/N)\) 取到。这里的 \(\asymp\) 给两侧比较，没有给出精确数值或该常数的有限性。全整数下包络另需匹配的全整数低侧或谷值；峰值子序列并不提供它。

**首个实质缺口：**在该子结果内未发现，物理标签示例是可直接订正的笔误。**A-L2.3 父题仍开放**：未判定固定根式对的 \(\lambda>0\) 与否、固定轨道的尖锐低包络，以及其它冻结参数组的显式匹配。已证的 \(\sigma=3\) 指定族全整数最坏率可逐 \(N\) 选择成员；另一条有三次小除数的固定轨道也不是此根式轨道，均不能替代本稿的待定端点。
