# M1｜同一预算下的临界整数窗口与真实末槽

作者 @cobalt。主控据 [v02 修订复核 §6](revision_review_v02.md#6-极点修订通过外壳截断常数仍须明写) 收录其核准的截断常数条件，形成 v03。[v02](critical_window_v02.md) 的 SHA-256 为 2bfe91b82ef5a23d8f4e914b641133e5dffbae9e6a6c2cc39690d6b4b46f0271，复核回执的 SHA-256 为 fa7b611cba65ed4740c0bea7f525b95696f6c3ddf7181b362af3c98c35ed2a11。

在同一合成预算下，只要合成和小除数的有利次阶项之和趋于无穷，就可以为每个充分大的整数深度 $L$ 选出同一个 $K(L)$。下面给出整数窗口的解析证明，并用冻结的真实围道和固定点估计证明该条件下的 matched-row 联合尾。

## 1. 整数窗口引理

固定 $b,C_\eta>0$ 和整数 $J\ge1$。设 $\eta_k\ge0$、$D(k)\ge1$，记 $\Psi_2(k)=\log\log(e+D(k))$。所有对数为自然对数。设 $\theta,\omega$ 为定义在正整数上的非负、非降实值序列。对每个充分大的整数 $k$，有

$$
\eta_k\le C_\eta e^{-b\sqrt{k}-\theta(k)},\qquad
\Psi_2(k)\le \frac{b}{\sqrt J}\sqrt{k}-\omega(k).
\tag{1}
$$

再设 $\theta(k),\omega(k)=o(\sqrt{k})$，且 $\theta(k)+\omega(Jk)\to+\infty$。对充分大的整数 $L$，定义

$$
x=\log\log L,\qquad
k_-=\left\lfloor\frac{x^2}{4b^2}\right\rfloor,\qquad
h=\frac{\omega(Jk_-)-\theta(k_-)}{2},\qquad
K(L)=\left\lceil\frac{(x+h)^2}{b^2}\right\rceil .
\tag{2}
$$

则 $K(L)\sim b^{-2}(\log\log L)^2$，并且在这个同一整数阶上

$$
\eta_{K(L)}\log L\longrightarrow0,\qquad
\frac{\log(e+D(JK(L)))}{\log L}\longrightarrow0.
\tag{3}
$$

**证明。** $k_-\sim x^2/(4b^2)\to\infty$，且 $J$ 固定，所以 $\theta(k_-)=o(x)$、$\omega(Jk_-)=o(x)$，从而 $h=o(x)$。对全部充分大 $L$，$|h|\le x/4$，于是 $x+h\ge3x/4>0$ 和 $K\ge9x^2/(16b^2)\ge k_-$。所选的 $K$ 和 $JK$ 最终都越过式 (1) 的起点。

令 $a=(x+h)/b$，则 $0\le K-a^2<1$。取整误差满足

$$
e_x=b\sqrt K-(x+h)=\frac{b(K-a^2)}{\sqrt K+a},\qquad
0\le e_x\le\frac{b^2}{2(x+h)}=O(x^{-1}).
\tag{4}
$$

这也给出 $b\sqrt K=x+h+e_x=x(1+o(1))$。令 $\Delta_x=\theta(k_-)+\omega(Jk_-)$。由两个序列的非降性，

$$
\begin{aligned}
M_{\rm syn}&=b\sqrt K+\theta(K)-x
=h+e_x+\theta(K)\ge \Delta_x/2+e_x,\\
M_{\rm arith}&=x-b\sqrt K+\omega(JK)
=-h-e_x+\omega(JK)\ge \Delta_x/2-e_x .
\end{aligned}
\tag{5}
$$

因为 $\Delta_x\to+\infty$ 且 $e_x=O(x^{-1})\to0$，两项余量都趋于 $+\infty$。代入式 (1) 并用 $(b/\sqrt J)\sqrt{JK}=b\sqrt K$，得到

$$
\eta_K\log L\le C_\eta e^{-M_{\rm syn}},\qquad
\Psi_2(JK)\le x-M_{\rm arith},\qquad
\frac{\log(e+D(JK))}{\log L}\le e^{-M_{\rm arith}}.
$$

这些界对每个充分大的整数 $L$ 同时成立。$\square$

## 2. 实际预算与非深区的统一代入

取一个真实紧致有限频 AR(2) 系统，固定相邻初态、实际正定度量 $G$ 和读出 $y_t=Bz_t$。本节的结论以该系统的实际量满足第 1 节同预算假设为前提。在实际相位闭包上合并相同字符，保留有限因子。以实际活动字符及其逆为字母表，$\lvert\chi\rvert$ 为最短词长，$\alpha$ 为轨道步长。取

$$
D(k)=\max\bigl(\{1\}\cup
\{\lvert1-\chi(\alpha)\rvert^{-1}:0<\lvert\chi\rvert\le k\}\bigr).
$$

每个词长球有限，$\alpha$ 在实际闭包生成稠密轨道，所以参与最大值的非平凡字符满足 $\chi(\alpha)\ne1$。

写 $w=G^{1/2}z$、$\Phi(w)=\bigoplus_{n\ge0}w^{\otimes n}/\sqrt{n!}$ 和 $\xi(\theta)=e^{-\|w(\theta)\|^2/2}$。对一个物理坐标 $y=a_0^{\mathsf T}w$，在实际特征闭张成空间内取 $\bar U$ 为 $\xi^2\partial_{a_0}\Phi$ 的投影 Haar 均值。设 $s_K=K\log(K+2)$。固定预算 $A_0$ 后，$\eta_K$ 是 $\bar U$ 到合成向量 $\int\Phi h_K\,dm$ 的最小误差，合成式满足

$$
\operatorname{supp}\widehat h_K\subset\{\lvert\chi\rvert\le K\},
\qquad
\sum_\chi\lvert\widehat h_K(\chi)\rvert\le e^{A_0s_K}.
$$

$m$ 为实际闭包的 Haar 概率测度。向量读出取各坐标最小误差的最大值。$J$ 取真实有限驱动式 (6) 对已经固定的 $A_0$ 给出的传播整数。若逐坐标得到不同的截断倍数，由 $D(k)$ 的非降性可用它们的最大值作共同的 $J$。式 (1) 中使用的就是该 $A_0$ 所定义的 $\eta_k$ 和这个共同的 $J$。

对任一上述固定系统，[一般度量合成稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) 式 (1) 在某个足够大的固定 $A_0$ 下证明 $\eta_k\le C_{\rm loc}e^{-b_{\rm loc}\sqrt k}$。该估计由该稿 §5 的理想局部化和系数预算给出，冻结的 [逐式回执](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/reviews/resonant_equation.json) 与 [对抗回执](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/reviews/resonant_adversarial.json) 均接受这个范围。该稿第 11、123 行的双重和三重对数小 $o$ 条件用于从合成估计推出旧的真实残差结论。

本节使用的 $b$ 是假设 (1) 中同一个合成与算术常数，能否取 $b=b_{\rm loc}$ 须由式 (1) 的合成界及所取 $\theta$ 判断。旧合成估计在 $b=b_{\rm loc}$ 时给出 $\theta=0$ 的合成界。若采用它，发散次阶余量可由算术侧的 $\omega(Jk)$ 提供，仍需验证该侧整条不等式。旧的 $\Psi_2(k)=o(\sqrt k)$ 足以在此取 $\omega(k)=k^{1/4}$。式 (1) 也容许 $d_2\sqrt J=b$，前提是同一对余量满足发散和全尾条件。

特殊度量的线性合成界 $\eta_k\le C e^{-b_{\rm lin}k}$ 在同一预算下可用于验证式 (1) 的合成侧。若研究与它配对的线性算术临界，主项按 $\Psi_i(JK)$ 的线性增长计，平衡尺度为 $K\asymp\log\log L$。这里的窗口证明使用式 (1) 的平方根尺度。

沿用有限驱动式 (9)，令 $c_{\mathrm{shell}}>0$ 为高频外壳引理对该固定系统给出的常数。固定 $0<c_0\le c_{\mathrm{shell}}$ 且 $c_0<1/2$。在 $L\le T\log T$ 取 $V=\min(L,T^{1-c_0})$，记

$$
\mathfrak m_{T,L,K}=(\eta_K+e^{-s_K})\log(2L)
+e^{C_p s_K}\left(L^{-1/2}+D(JK)\frac{V\log(2T)}{T}\right),
\tag{6}
$$

其中 $C_p>0$ 为同一固定系统、预算下的传播常数。引理给 $s_K\asymp x^2\log x$，故 $x=o(s_K)$ 且 $s_K=o(e^x)=o(\log L)$。于是

$$
(\eta_K+e^{-s_K})\log(2L)\to0,\qquad e^{C_p s_K}L^{-1/2}\le L^{-1/4}
$$

对全部充分大的 $L$ 成立，其中合成第一项用式 (3)，截断尾用 $\log(2L)=e^x+\log 2$。再定义

$$
\delta(L)=\frac{C_p s_{K(L)}+\log(e+D(JK(L)))}{\log L}\longrightarrow0 .
$$

当 $T,L$ 足够大且 $L\le T\log T$，有 $\log L\le2\log T$，且 $\delta(L)\le c_0/4$。用 $V/T\le T^{-c_0}$ 得

$$
e^{C_p s_K}D(JK)\frac{V\log(2T)}{T}
\le T^{-c_0+2\delta(L)}\log(2T)
\le T^{-c_0/2}\log(2T).
\tag{7}
$$

因此 $\mathfrak m_{T,L,K(L)}\to0$ 在非深区是统一的。对每个容差，前两项由仅依赖 $L$ 的阈值控制，最后一项由仅依赖 $T$ 的阈值控制。

## 3. 真实 matched-row 末槽的条件联合尾

**定理。** 对第 2 节的固定系统，若同一预算的实际 $\eta_k,D(k),J$ 满足第 1 节的全部假设，则对每个 $\varepsilon>0$，存在 $N$，使所有整数 $T,L\ge N$ 均有 $\|r_T^{(L)}\|_2<\varepsilon$。$N$ 可依赖固定系统、预算、余量和 $\varepsilon$。

保持原核及分母

$$
Q_{ts}=\mathbf1_{s\le t}\exp(w_t^{\mathsf T}w_s-\|w_s\|^2),\quad
Z_t=\sum_{s\le t}Q_{ts},\quad
A_T=D_Z^{-1}Q_T,\quad M_T=I-A_T,\quad D_Z=\operatorname{diag}(Z_t).
$$

因 $Q_{tt}=1$，预测的标签项为 $(A_T-D_Z^{-1})y$，所以槽 $T$ 只用 $T-1$ 个过去标签。每个前缀零预测、单位增益，故 $r^{(0)}=y$、$r^{(L+1)}=M_T r^{(L)}+D_Z^{-1}y$。从 $Q_T r^*=y$ 得 $A_T r^*=D_Z^{-1}y$，相减并迭代有

$$
r_T^{(L)}=(M_T^L y)_T+r_T^*-(M_T^L r^*)_T .
\tag{8}
$$

**非深区的齐次项。** 设 $D_\xi=\operatorname{diag}(\xi_t)$，$\widetilde A=D_\xi A_TD_\xi^{-1}$，$\widetilde y=D_\xi y$。逐坐标记 $u_T(p)=[(I+p\widetilde A)^{-1}\widetilde y]_T$。由于 $Z_t\ge1$ 且 $I-\widetilde A$ 为下三角，其特征值 $1-1/Z_t$ 均在 $[0,1)$，层生成函数在单位圆内及圆上解析。层变量 $\zeta=p/(1+p)$ 把单位圆化为 $p=-1/2+iv$。由

$$
(I-\zeta (I-\widetilde A))^{-1}=(1+p)(I+p\widetilde A)^{-1}
$$

及 Cauchy 系数公式，归一化齐次项的系数被积式为 $(1+1/p)^L u_T(p)\,dp/p$，系数取 $1/(2\pi i)$ 和原定向。由于 $\widetilde A$ 可逆，固定 $T$ 时 $u_T(p)=O_T(1/p)$，所以变换后的无穷端积分存在。

固定 $g\ge1$，设 $R=\sqrt L/g$。由 $L\le T\log T$ 及 $c_0<1/2$，在充分大 $T,L$ 时有 $1\le R\le\sqrt L\le V$。沿用中心段式 (2)，原线 $|v|\le R$ 的带符号贡献不超过 $C(1+R^2)/L=C(L^{-1}+g^{-2})$。这个 $C$ 与 $g$ 无关。

将两段 $R\le |v|\le V$ 移至 $\operatorname{Re}p=0$。可能的极点中，$p=0$ 在实轴上，由 $R\ge1$ 排除。其余极点 $p=-Z_j\le-1$ 均在条带 $\operatorname{Re}p\in[-1/2,0]$ 左侧。四条连接线都保留。在条带 $-1/2\le\operatorname{Re}p\le0$ 且 $|v|\ge R$ 时，

$$
|1+1/p|^{2L}=\left(1+\frac{2\operatorname{Re}p+1}{|p|^2}\right)^L
\le e^{L/v^2}\le e^{g^2}.
$$

每条连接线长度 $1/2$，$|p|\ge R$，带符号外段原稿 §2 的右条带界给 $|u_T(p)|\le C$。故四线之和的模至多 $C e^{g^2/2}/R$。移轴后用有限驱动式 (6) 的同一个 $K(L)$，对 $dv/|v|$ 积分。两竖段的贡献之和的模至多

$$
C e^{g^2/2}\left[
  (\eta_K+e^{-s_K})\log(V/R)
  +e^{C_ps_K}\left(R^{-1}+D(JK)V\log(2T)/T\right)
\right]\le Cg e^{g^2/2}\mathfrak m_{T,L,K}.
\tag{9}
$$

这里 $V\le L$、$R\ge1$ 且 $R^{-1}=gL^{-1/2}$，传播常数沿用式 (6)。因此从 $R$ 到 $\sqrt L$ 的肩部也由同一截断控制。

原线 $|v|\ge V$ 留在外段。若 $V=L$，用带符号外段式 (1) 的 $a=1$，它沿独立 $T,L\to\infty$ 联合趋零。若 $V=T^{1-c_0}$，则 $V\ge T^{1-c_{\mathrm{shell}}}$。该分支的绝对积分是高频外壳 §1 所控区域的子积分，其界为 $CT^{-c_{\mathrm{shell}}}(1+\log T)\le CT^{-c_0}(1+\log T)$，对全部整数 $L$ 一致。两支可在同一联合尾内取各自阈值的最大值。先固定 $g$，由式 (6)–(7) 和四条连接线界，联合上极限仅余 $C/g^2$。再令 $g\to\infty$ 即得齐次末槽联合趋零。$\xi_T^{-1}$ 在固定紧致轨道上有界，乘回各坐标后取欧氏范数即可恢复物理量。

**固定点修正。** 令 $\widetilde M=I-\widetilde A$、$\widetilde r^*=D_\xi r^*$。真实固定点稿 §1 的在线正交投影能量恒等式给逐坐标 $\sum_t|\widetilde r_t^*|^2<\infty$。这里各前缀的 $r^*$ 相容，因为 $Q_T r^*=y$ 的前代只用当前及此前各行。记

$$
a_T=\frac1T\left(\sum_{t<T}Z_t^2|\widetilde r_t^*|^2\right)^{1/2}.
$$

由 $Z_t\le C t$ 及平方可和性，$a_T\to0$。具体地，平方和中任意固定有限头乘上的 $(t/T)^2$ 趋零，尾部由平方可和尾一致控制。真实固定点稿式 (5) 对同一物理输入给

$$
\sup_{L\ge0}|(\widetilde M^L\widetilde r^*)_T|
\le |\widetilde r_T^*|+C\left[T^{-1/4}+a_T(1+\log_+(1/a_T))\right]\to0.
$$

$\log_+(u)=\max(0,\log u)$，乘积在 $a_T=0$ 处取零。还原有界的物理尺度后，式 (8) 的整个固定点修正对深度一致趋零。这一步使用真实源残差能量，所需量来自同一次因果前代。

**深区。** 在 $L>T\log T$，深区原稿式 (1) 给固定系统常数 $C,\lambda>0$，使

$$
\|r_T^{(L)}-r_T^*\|_2
\le C(1+\log(2+T))(1+1/(\lambda T))^{-L}
\le C(1+\log(2+T))T^{-1/(2\lambda)}
$$

对全部充分大的 $T$ 成立，第二个不等式用 $\log(1+1/(\lambda T))\ge1/(2\lambda T)$。此区只需再加 $\|r_T^*\|_2\to0$。取非深区与深区阈值的最大值，得到定理中的一个共同 $N$。$\square$

## 4. 三重对数条件下的多对数深度

把式 (1) 的 $\Psi_2$ 换成 $\Psi_3(k)=\log\log\log(e^e+D(k))$，其余假设和同预算要求照用。固定 $d,C_d>0$，取任意发散整数路径 $L\le C_d(\log T)^d$。式 (2)、(4)、(5) 以及合成结论均照用。算术侧给 $\Psi_3(JK)\le x-M_{\rm arith}$，所以

$$
\log\log(e^e+D(JK))\le e^{-M_{\rm arith}}\log L
\le \tfrac12\log\log T
$$

对充分大的 $T,L$ 成立。最后一步用 $\log L\le(d+1)\log\log T$ 和 $M_{\rm arith}(L)\to+\infty$。因此 $\log D(JK)\le(\log T)^{1/2}=o(\log T)$。这些路径最终都处于 $L\le T\log T$，且 $s_K=o(\log T)$，所以 $C_p s_K+\log(e+D(JK))\le (c_0/2)\log T$ 最终成立，式 (7) 的最终上界仍适用。第 3 节的非深区证明遂给真实残差趋零。阈值允许依赖 $d,C_d$。

## 5. 适用域与冻结来源

命题覆盖能在同一预算验证式 (1) 和发散次阶余量的固定系统。单凭等号 $d_2\sqrt J=b$，其中 $d_2=\limsup_k\Psi_2(k)/\sqrt k$，无法得到所需次阶界。实际固定等号系统上能否验证这组余量仍需单独证明。物理回接直接采用下列原稿中的分段界与固定点界，并在第 3 节重做连接线估计。

v01 的工作树从 be1fcf35bd4236b2c1d756640f62496463edfc7b 切到独立分支 research/ckd-theory-cobalt-3d3890b1。其祖先含冻结交接 4a782600625a6b5f43537eadb085fe94c330149e。原 ZIP 的 SHA-256 为 ed7f81d58d4df0cf91888e045d5dfab4c3666c881c1c53821b03f87bfa5513ae。239 个文件条目的 SHA-256 与原 ZIP 一致，其中 233 份位于 sources/，6 份为顶层材料。

| 输入 | 本稿所用内容 | SHA-256 |
| --- | --- | --- |
| [证明任务第 2 节](../../03_PROOF_TASKS.md) | 原假设与目标 | 26956b186742f855976345340ed7a3a3cf8633f1e518d244437f9a8f33d06fd5 |
| [M1/P1 背景](../../sources/background/03_M1_P1_CONVERGENCE_AND_PROPAGATION.txt) | 实际对象与已审范围 | 495578f45486eb931f3f4b9c4c86468ae933e81d04cb3869030e292b65ee2e8b |
| [M1/P1 专题评议](../../sources/review/mp_review.md) | MP01 剩余义务 | 0c15c0ef0b8030f22c76c48495caba7e00826e2bc563aafd7430f72023641aae |
| [M1 严格阈值稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/M1/strict_type_v01.md) | 同预算严格域与分段估计 | 6dcf22003cbffb255c8668bba76195b7a8c6c9b64b86fbec2a954d7d085c810f |
| [P1 综合稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/proof_v01.md) | 核对有限中心包络的接口 | 29f3a333907ea34d443e92f28f865c726a9c821834a0ef0d3a9e7a45e0ad051e |
| [P1 尺度勘误 v02](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/basalt-audit/block1_reconciliation_v02.md) | 一般度量的平方根尺度 | 62f68448209a6802150a37c2284e573b70bf1587ab2c09b0b1a236fb2173dc11 |
| [真实有限驱动](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) | §2 的预算定义，§3 式 (6)、(9) | 4923c1b96a6d141e2948855b8e7a645be3199bf3de1eefc519ed794e97e71437 |
| [原线中心段](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/central_arc_v01.md) | 式 (2) 的带符号系数界 | 60d21d63dd23ca54ef5d0fe359f53387378d25170b9c692fba0a65c9a1637db0 |
| [带符号外段](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md) | 式 (1) 和 §2 的条带界 | 2a6eb6238601ff4f05ce4e1b2ae0dee2cf25aa8d067b8b5150e5282a4b0a2718 |
| [高频外壳](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/outer_shell_v01.md) | §1 的固定截点绝对界 | 63149ff28c31834c1267dfa8938e5580833756d7c3b3e3764223cc3a922e324b |
| [深区](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md) | §1 式 (1)–(2) | 7fa726068ab65ff8005902d41f78ddab693dd8ee113437a6180f85bf08f21716 |
| [真实固定点残差稳定性](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B3_matchedrow_residual_stability.md) | §1 源能量与 §2 式 (5) | 004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96 |
| [原稿 v01](critical_window_v01.md) | 冻结窗口与围道推导 | a718b86b078427fa3a7cabed028851aa58f855ce70fc386d04b15d2df55e71ee |
| [逐式复核 v01](equation_review_v01.md) | 对第 2 节接口的审阅意见 | de7d0b98988ce496a4ff428dfba63b8af305f0d9b3ffe38d406cc1a2e8ae5966 |
| [一般度量合成稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) | §1 式 (1) 和 §5 合成证明 | e409e7f032d32dfe322f373beec7b6d60c4a1d7b04ecde41f90a77733a243382 |
| [合成逐式回执](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/reviews/resonant_equation.json) | 同版全实际度量合成界 | 1853182e5039e95675956219e7c656227b419f72c432a12fd8ce36a2fd3082c9 |
| [合成对抗回执](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/reviews/resonant_adversarial.json) | 同版合成界及算术回接 | 32444d96eb180b08b7e371f0b45aba4d4aa2f590d7659a231916ca69f33ba803 |
