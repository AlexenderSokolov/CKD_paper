# L1 原单位预测与相对一致性

I0.1 规范工作稿。对象、访问和记号见[共同合同](00_OBJECTS_AND_PROTOCOLS.md)。下文使用自然单轨、零初值、单位 source 增益，预测发生在当前标签揭晓之前。历史 A0 与本轮 R0.3 提供共同结论，A3 按注册子题给出真实标量族的判定。版本与采用状态见[定理索引](06_THEOREM_MAP.md)。

## 加权预算、绝对误差与相对阈值

对每个 $N\ge1$，$E_{t-1}P_t$ 和 $(E_{t-1}\nu_t)\nu_t^*$ 具有正交定义域分量，故
$$
\sum_{t=1}^N\frac{\|r_t\|_2^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2 .
$$
在实际 $G$ 下若 $\kappa_t\le\kappa_{\max}<\infty$，则原单位残差序列平方可和，$\|r_t\|_2\to0$，且 $\frac1N\sum_{t\le N}\|r_t\|_2^2\le\kappa_{\max}\|W_g\|_{\rm HS}^2/N$。固定 Schur 稳定的 $C_{\rm sys}$ 和有界的实际轨道均能给出自核上界。该预算控制累积与平均量，末步速率需额外论证。R0.3 的抽象 $\nu_t=e_t,\ W_ge_t=1/t$ 显示平方可和与绝对和有限有严格差别。见 [A0 E06](../../inputs/round2/results/A_L1_L2/A0_errata.md)及 [R0.3](../baseline/L1_CANONICAL_ERRATUM.md)。

置 $I_y=\{t:\|y_t\|_2>0\}$。$I_y$ 无界时，相对一致性要求对每个 $\varepsilon>0$，足够靠后的所有 $t\in I_y$ 都有 $\|r_t\|_2<\varepsilon\|y_t\|_2$。若这些标签最终有共同正下界，绝对一致蕴含相对一致。$I_y$ 有限时保留有限比值与零标签点的绝对误差，报告相对渐近指标不适用。真实二周期族 $A_1=0,A_2=1$、初始 $(1,-1)$ 有 $|y_t|=1$。两单位 Fock 方向的内积 $e^{-4g_*}$ 给出每两步的可见投影收缩，绝对与相对残差均趋零。见 [R0.3](../baseline/L1_CANONICAL_ERRATUM.md)及 [A3.5](../theory/A3_boundaries_and_contracts.md)。

## A3 的真实族及衰减、边界答案

固定 $A_1=1+\lambda,\ A_2=-\lambda,\ z_1=(\lambda,1),\ G=g_*I_2,\ g_*=2\log2/5$。对每个 $\lambda>0$，$q_t=\lambda^{t-1}$，$a_\lambda=g_*(1+\lambda^2)$，$z_t=q_t(\lambda,1)$，$y_t=\lambda^{t+1}$。A3.1 在全父域有原单位和归一化的同一个三角递推
$$
\begin{aligned}
r_t&=\lambda^{t+1}-\sum_{s<t}r_s e^{a_\lambda(q_t q_s-q_s^2)},\\
d_t&=b_t-\sum_{s<t}e^{-a_\lambda(q_t-q_s)^2/2}d_s,\qquad
b_t=e^{-a_\lambda q_t^2/2}y_t,\quad d_t=e^{-a_\lambda q_t^2/2}r_t .
\end{aligned}
$$
首槽 $r_1=\lambda^2$，相对误差为 $|d_t|/b_t$。证明逐列展开实际更新并除以自核平方根。见 [A3.1](../theory/A3.md)。

对 $0<\lambda<1$，A3.2–A3.3 给出全域绝对一致与全域相对失效。先由残差函数导数和符号归纳得 $|r_t|\le J_\lambda(1-\lambda)\lambda^{t-2}$（$t\ge2$），其中 $J_\lambda$ 为证明中的显式导数界。再取可认证系数
$$
C_\lambda=\lambda^2-a_\lambda\sum_{s\ge1}r_s q_s e^{-a_\lambda q_s^2},\qquad
\lambda^2(1-a_\lambda)\le C_\lambda\le J_\lambda .
$$
$a_\lambda<1$ 保证 $C_\lambda>0$，级数尾可由几何界控制。Taylor 余项给
$$
\lim_{t\to\infty}\frac{|r_t|}{|y_t|}
 =\frac{1-\lambda}{\lambda}\frac{C_\lambda}{\lambda^2}>0 .
$$
这个极限沿全部标签位置成立，$\lambda=1/2$ 是同协议的真实反例。相对成功参数集为空。证据见[衰减证明](../theory/A3_decay_and_boundary.md)、[逐式审查](../reviews/sixth_equation_audit_A3_decay_current.md)与[对抗审查](../reviews/sixth_adversarial_audit_A3_decay_current.md)。

A3.5 在 $\lambda=1$ 给出常值标签 $1$ 和 $r_t=0$（$t\ge2$）。$\lambda=0$ 的自然延拓产生全零标签和全零残差。$\lambda\downarrow0$ 时，衰减域的相对误差极限乘以 $\lambda$ 趋于 $1-g_*e^{-g_*}>0$。$\lambda\uparrow1$ 的左侧有对 $t\ge2$ 的一致趋零。两侧在每个固定 $t\ge2$ 的导数为 $1-a_1$，其中 $a_1=2g_*$。扩张域的 $r_2=0$ 恰在 $a_\lambda=\log\lambda/(\lambda-1)$ 的唯一交点，该交点在 $(709/500,71/50)$，且其长时绝对与相对误差都发散。A3.5 的边界答案按其已审量词使用，近一侧的联合时间极限仍取决于 A3.4。见[边界和读出量词](../theory/A3_boundaries_and_contracts.md)、[逐式审查](../reviews/sixth_equation_audit_A3_boundaries.md)与[对抗审查](../reviews/sixth_adversarial_audit_A3_boundaries.md)。

固定特征比较时，置 $v_t=P_1\cdots P_{t-1}\phi_t$。对每个固定有限输出 HS 读出 $W$，$Wv_t\to0$ 的全读出命题等价于 $v_t\rightharpoonup0$。单位 HS 球上 $\sup_{\|W\|_{\rm HS}\le1}\|Wv_t\|=\|v_t\|$，一致趋零等价于强收敛。真实 AR(2) 的读出 $W_g$ 由生成该轨道的 $B$ 决定。见 [A3.5](../theory/A3_boundaries_and_contracts.md)。

## A3.4 的开放范围

整题要求给出同一 A3 家族全部 $\lambda>1$ 上的绝对和相对成功集合。局部审稿记录保留 $\lambda\ge(1+\sqrt5)/2$ 的结论，其中唯一双成功根位于 $(1743/1000,1744/1000)$。第九档 $[\mu_9,\mu_8)$ 已通过静态对抗审查和完整独立逐式复算：五个主根均为简单根，且各自的次主迹严格离零；左端并列点由 $U(\mu_9)<0$ 覆盖。整档的原单位与相对误差都发散。见[第九档证书](../theory/A3_expanding_two_scale_separation.md#5-k9-整段的五个主根与次主系数)与[分段复算](../reviews/A3_k9_segmented_recompute.md)。

在剩余的 $1<\lambda<\mu_9$，已双审的带符号缩减表明，若真实 $U=0$ 的候选满足 $|X_m|>R_m$，则可排除共零；这个严格下界仍未证明。并列参数若仍通过相对匹配，原单位误差另查交替常数。A4 的 $D_N$ 下界属于 L2。见[根隔离](../theory/A3_expanding_root_isolation.md)、[带符号缩减](../theory/A3_near_one_signed_separation.md)与[原题工作表](../integration/I0_COVERAGE.md)。
