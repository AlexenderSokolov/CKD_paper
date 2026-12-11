# Q1 近似实际矩与全预算正幂判据 v01：非作者独立复核

日期：2026-12-11。审阅者：chat_0f057da3-f0c9-a7cb-2340-18e6536a97af，非作者；作者及委派方为主控 chat_35081e20-aaa9-4698-8f03-a23df9519883。

**裁定：独立接受核心三项等价判据及有限凸对偶式。** 实际 Gram 能量、可见源误差到有限值域投影的反向控制、四块真实读出系数和全部大预算量词均成立，未发现核心第一缺式。§5 所引降阶稿的同版独立接受回执在本次审阅时已经存在并已读取，故可采用其有限构造，结合本稿新增的近似 Gram 误差控制接受 (13)–(14) 的条件结论。实际无界尺度上的矩 TV 和误差条件尚未证明，不据这些判据认定实际 Q1 幂率已经成立。

## 1. 实测版本与依赖状态

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11`。正文、全部六项直接依赖及采用的相关回执／方法接口均按本次读取字节重新计算 SHA-256，正文与指定值一致。

| 实际输入（相对共享根） | 实测 SHA-256 |
|---|---|
| results/Q1/director_approximate_moment_power_criterion_v01.md | 9e77b204bf3472835d609d7feba380573b43c0239ad756defbfcb971925213d9 |
| results/Q1/director_four_parity_gram_v02.md | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| results/Q1/jacobi_uniform_source_independent_review_v01.md | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| results/Q1/director_distance_to_haar_v01.md | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| results/Q1/director_weak_moment_measure_v01.md | 46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8 |
| results/Q1/director_normalized_moment_l2_endpoint_v01.md | 3a1f7ad3aecc03a344316a744cd02fa25448314c82f8c7e48757839ec9244e27 |
| results/Q1/bernstein_compressed_moment_lift_v01.md | 5f75ca14b2d630d98a27d07f41c246c8cd8e8314b21efdaa3a5977ec941334a1 |
| results/Q1/bernstein_compressed_moment_lift_independent_review_v01.md | a0417926cacdb3c3dea1c6c20e61590713b0f6adb67cd66f8d1dd3cac4e10816 |
| results/Q1/weak_moment_measure_independent_review_v01.md | ceefc4a287022e69d0f53231c42d18645864d8994d35c60606e7c0a89662378c |
| results/Q1/cobalt_fock_budget_v01/method_v01.md | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |

降阶独立回执实际绑定本稿所引的 `5f75ca…` 版本，接受其有限构造及完整尾界，不把 TV 条件当作已经成立。本次核心 §§1–4 的裁定不依赖降阶构造；§5 的条件推论另行核对。归一化矩原稿仅取同阶弱极限的证明思路，不将其全部 Jacobi 衰减或有限日志作为本次已验结果。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/Q1/bernstein_compressed_moment_lift_independent_review_v01.md" />

以下 L 行号指受审主稿。采用已审四块实际核、Jacobi 矩反演、真实源和物理预算关系，直接复推本稿新增能量、投影、反向构造和对偶步骤。<file path="artifacts/CKD_Research_Handoff_2026-12-11/results/Q1/director_approximate_moment_power_criterion_v01.md" />

## 2. 实际能量、头部投影及式 (6)（L27—L62）

对固定块，任意实矩 $r^{uv}$ 经实际正内积唯一重造多项式 $p_N(r^{uv})$。这是矩映射在等维多项式空间的双射，不要求 $r$ 非负或先有测度表示。低阶 Fock 坐标的真实平方权重按边际指数归组为 $D_k^{uv}$，升阶可复合，故

$$
M_N^{uv}=\sum_{k=0}^NE_{N,k}D_k^{uv}E_{N,k}^{\mathsf T}.
$$

不同块的 Fock 坐标互不重叠。按实际物理系数合成后，式 (3) 的等式严格成立。四系数为 $(\cos\alpha_1,-\cos\alpha_1,-\sin\alpha_1,-\sin\alpha_1)$，平方和为 2，故上界确为 $2\eta_N^2$，不应误写成 $\eta_N^2$。各系数固定非零，反向逐块控制也只损失固定常数。

设 $\mathcal V_n$ 是实际奇 Fourier 球，$\mathcal W_n=E_{\le n}\mathcal V_n$。实际有限解给 $E_{\le n}^*(U'_{\le n}-E_{\le n}H_N(q_N))$ 的全部可能 Fourier 系数为零，评价函数本身又只有该球支撑，故它在轨道上恒零。于是同一个截断差同时满足：

- 对全部实际轨道特征正交，即属于 $\mathcal F^\perp$；
- 对 $\mathcal W_n$ 正交，由有限 Gram 正规方程直接得到。

所以 $E_{\le n}H_N(q_N)$ 是 $U'_{\le n}$ 在 $\mathcal W_n$ 的正交投影。这里没有假定 $\mathcal W_n\subset\mathcal F$，也没有假定次数截断与 $\Pi_{\mathcal F}$ 交换。

Jacobi 反演与 $b_{N,ij}\ge1$ 给

$$
\|H_N(r)\|_2\le e^{Cn}T_N(r).
$$

实际预算使用同一 $g_r=e^{-4}H_N(r)/b$，其范数不超过固定常数乘该 Haar 范数。源尾和合成尾均为原完整 Fock 尾，至多 $e^{Cn}/\sqrt{n!}$ 乘相应密度范数。将精确头部差向 $\mathcal F$ 投影消掉，再把近似头部差用式 (3) 计入，即得

$$
\|g_r\|_{\mathcal H}\le e^{Cn}T_N(r),\qquad
\|\bar U_1-P^*g_r\|
\le C\eta_N(r)+\frac{e^{Cn}}{\sqrt{n!}}(1+T_N(r)).
$$

因此式 (6) 的预算和误差属于同一个实际逼近元。Gram 误差已是头部 Fock 能量，不需再乘 $M_N^{-1}$；原精确 $q_N$ 的密度范数也没有混入该尾界。

## 3. 反向构造的有限值域与可见投影（L70—L104）

### 3.1 式 (7)–(8) 的阶乘相消

对任意 $v\in\mathcal V_n$，先按四块写其实际矩。最高对角层满足 $D_N^{uv}\succeq (5/2)^n/n!\ I$，故 $\|E_{\le n}v\|^2$ 控制全部块矩的平方和乘该因子。结合各块的 Jacobi 矩反演及 Haar 等距，得到

$$
\|v\|_2\le e^{Cn}\sqrt{n!}\|E_{\le n}v\|.
$$

有限合成在该球上单射，因而对每个 $u\in\mathcal W_n$ 可如此选取 $v$。与完整合成尾的 $e^{Cn}/\sqrt{n!}$ 相乘后，确只剩 $e^{Cn}$：

$$
\|E_{>n}v\|+\|Ev\|\le e^{C'n}\|u\|.
$$

该估计仅在有限值域使用，不是对任意 Fock 向量声称稳定逆。

### 3.2 从一个真实 g 取四块矩

实际读出和最小源处于共同反相的实奇分量。将 $g$ 取实部并投影到该分量，利用权重与核的对称性，不增加预算或源误差。令 $h=e^4bg$，则 $P^*g=e^{-4}Eh$，且 $\|h\|_2\le CR$。

将 $h$ 拆成四个实际块，并各除以非零 $\gamma_{uv}$ 后取 $N$ 阶矩。Bernstein 单位分解给每块

$$
\sum_{ij}b_{N,ij}|r^{uv}_{ij}|
\le\int |p^{uv}|\,d(\nu_u\otimes\nu_v)
\le\tfrac12\|p^{uv}\|_{\nu_u\otimes\nu_v}.
$$

因此 $T_N(r)\le C\|h\|_2\le CR$，常数可依赖 $\min|\gamma_{uv}|>0$，不依赖 $N,R$。重造后低阶全部实际矩相同，故 $E_{\le n}H_N(r)=E_{\le n}h\in\mathcal W_n$。这是有限头部相同，不声称原任意 $h$ 等于一个有限 Fourier 多项式。

### 3.3 可见误差如何控制 Gram 误差

令 $z=U'-Eh$。真实距离只给 $\|\Pi_{\mathcal F}z\|\le e^4d_R$，并不直接给 $\|z_{\le n}\|$ 小。正文通过有限值域测试避开了这个问题。对单位 $u=E_{\le n}v\in\mathcal W_n$，精确有

$$
\langle z_{\le n},u\rangle
=\langle\Pi_{\mathcal F}z,Ev\rangle
-\langle z_{>n},E_{>n}v\rangle,
$$

因为 $Ev\in\mathcal F$。源和密度的完整尾控制 $\|z_{>n}\|\le e^{Cn}(1+R)/\sqrt{n!}$，再用式 (8)，给式 (10) 的一致界。取所有单位值域向量的上确界，正是 $z_{\le n}$ 在 $\mathcal W_n$ 的投影范数。

由前节正交投影及式 (9)，该投影为 $E_{\le n}(H_N(q_N)-H_N(r))$。式 (3) 的等式和全部 $\gamma_{uv}\ne0$ 给

$$
\eta_N(r)\le e^{Cn}\left(d_R+\frac{1+R}{\sqrt{n!}}\right).
$$

这是式 (11)。只控制可见误差的确足够，关键是先在有限值域测试，再用完整尾补偿，不能将可见投影与截断擅自交换。

若真实距离有幂率，取 $R=e^{an}$ 且 $a\gamma>C+2$，第一项指数衰减；第二项中的 $e^{an}$ 仍被 $\sqrt{n!}$ 压过。固定 $A>a$ 后吸收预算前因子，得到每个充分大奇阶上共同的 $A,\delta>0$。若下确界为零，可取任意足够小误差的候选；不需要另假定精确最优元已知。

## 4. 全预算量词及精确有限对偶（L66、L108—L120）

式 (2) 在四块共用递增无界序列 $n_j$ 上成立且 $n_{j+1}\le K n_j$ 时，式 (6) 给共同预算包络 $R_j=e^{Bn_j}$、误差 $e^{-dn_j}$，其中 $0<d<\delta$。对每个大实预算 $R_j\le R<R_{j+1}$，有 $n_j\ge\log R/(BK)$，故获得固定正指数 $d/(BK)$。未假定实际最小预算随阶单调，只使用明确单调包络。每个晚奇阶的条件自然包含这样的序列，反向又已得到每个晚奇阶，故三项等价完整。

对一块和任意 TV 上限 $T\ge0$，令 $C_T=\{r:\sum b_{N,ij}|r_{ij}|\le T\}$。用 $M_N^{1/2}$ 化为 Euclidean 最近点，取其支撑方向；在集内时取零方向。相应的原变量约束是 $\|z\|_{M_N}\le1$，不是 $M_N^{-1}$ 范数。其支撑函数为

$$
\sup_{r\in C_T}z^{\mathsf T}M_Nr
=T\max_{ij}|(M_Nz)_{ij}|/b_{N,ij}.
$$

再用 $M_Nq_N=v_N(1)$ 即得式 (12)。可行集及单位球都有限维紧，最小值和最大值均达到；$T=0$、目标落在球内或边界时仍成立。

四块的可行集合是同一 $T$ 下四个独立球的乘积，所以 $\min_r\max_{uv}\|r^{uv}-q_N^{uv}\|_{M_N^{uv}}$ 等于四块各自最小值的最大值。可以同时取各块最优候选，不需增加预算。这里保留实际非恒定右端 $v_N(1)$，没有用常数节点的 $b_N$ 替换。

等价条件中的 $A,\delta$ 和相邻尺度比上界须先固定，对全部后续阶共同有效；有限多个凸问题的可行或小对偶值不能接受这个无限条件。

## 5. 降阶依赖与 (13)–(14) 的条件范围

本次已实际读到降阶同版接受回执，故本节不再处于“上游回执未出”的状态。该上游构造虽以精确矩 $q_N$ 陈述，但其 Bernstein 低次数逆、泛函重造和预算估计都对任意带符号矩线性成立。对本稿任意 $r_N$，同样可在 $1\le m\le\sqrt N/2$ 保留全部 $2m+1$ 阶以下坐标，预算为 $C(m+1)^3T_N(r_N)$。

须重新核查的是近似矩引入的头部误差。先用原精确 $q_N$ 的零轨道评价消除，再加入 $E_{\le n}(H_N(q_N)-H_N(r_N))$，其范数由式 (3) 给 $C\eta_N$。在剩下的中层 $m<k\le N$，升阶系数除以 $b_{N,ij}$ 的比值在 $[0,1]$，所以每个低层矩绝对值至多 $T_N$，对应平方范数至多 $CT_N^2 16^{2k+1}/(2k+1)!$。

中层、降阶合成完整尾、原源 $>n$ 尾三项分别被控制，不需要原精确全阶密度的范数。合并得式 (13)，其中 $\eta_N$ 不经任何有限逆放大，且没有遗漏 $2m+1$ 与 $n$ 之间的层。这个论证不要求 $\Pi_{\mathcal F}$ 保持 Fock 次数。

若共同有界相邻比尺度上 $T_N\le C(N+1)^a$、$\eta_N\le C(N+1)^{-\delta}$，$a,\delta>0$，取 $m=\lceil K_1\log N/\log\log N\rceil$。有

$$
\tfrac12(2m+1)\log(2m+1)=K_1\log N+o(\log N),
$$

所以 $K_1>a+\delta+2$ 足够吸收尾中所有多项式及指数于 $m$ 的因子。$m\le\sqrt N/2$ 最终成立；预算为 $CN^a(\log N/\log\log N)^3$，误差为 $CN^{-\delta}$。

相邻阶比有界使相邻预算包络比也有界。对全大实预算取较低可用阶，$\log N\asymp\log R$，得到原式 (14)：

$$
d(R)\le C R^{-\delta/a}
\left(\frac{\log R}{\log\log R}\right)^{3\delta/a}.
$$

它确实提供每个严格小于 $\delta/a$ 的正幂率；若仅据该式，不能去掉对数因子而接受精确 $O(R^{-\delta/a})$。

当 $a=0$ 且 $\eta_N\to0$，有界 TV 和同阶 Gram 误差足以另取全阶有限带符号测度：将 $b_{N,ij}r_{N,ij}$ 放在反向格点，TV 一致有界；对每个固定低次数的升阶矩，落阶乘比一致趋于该 Bernstein 测试值。与此同时

$$
|\mathcal K_Nr_N-F_N|
\le\sqrt{\mathcal K_N(z,z)}\,\eta_N\longrightarrow0
$$

一致于方形；全核层以阶乘系数和支配。故弱极限解实际 $\mathcal K_\infty\mu=F_\infty$。四块同时取弱收敛子列后，可调用已接受测度定理重造全部阶，给 $\exp[-cR^{1/3}\log R]$。这只使用同阶弱极限部分，不需要采用归一化矩稿的其他待审结论；也不由 TV 有界推出其唯一解有 $L^2$ 密度或精确二阶端点。

以上均为条件结果。共同无界尺度上的实际 TV 增长和 Gram 误差包络依旧是需建立的数学前提。

## 6. 可引用范围与首个未决式

核心判据可独立引用：在原实际四块、$x=1$、同一物理读出与预算下，真实全大预算存在正幂率，当且仅当每个充分大奇阶可找到共同指数 TV 上界和指数 Gram 误差的四块试验矩；也等价于在有界相邻阶比的共同无界序列上具有该性质。式 (3)–(12) 的有限能量、构造和对偶均成立。

§5 可按已绑定的降阶接受接口条件引用式 (13)、(14) 及有界 TV 的有限测度推论。声明范围内第一硬缺式：无。无需数学修正。引用时应保留实际 $v_N(1)$、原未归一块权重、固定非零物理系数、同一共用尺度和全尾量词。

要把判据转成该系统已证明的正幂率，首个尚缺的是实际四块的式 (2)，或 §5 的相应实际矩包络条件。有限阶试验或正性记录均不替代它。原实际半窗和精确端点仍按各自已经接受的条件接口使用，不能从本判据的形式等价自动关闭 Q1。

本次只新增本回执；正文、六项直接依赖和相关回执均保留原字节，没有重跑实验、修改验收记录、提交或发布。
