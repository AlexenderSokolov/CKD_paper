# A2 覆盖计数稿 v01：非作者逐式审阅

审阅日期：2026-12-11。审阅者：非作者 Codex 席，chat_18a433b9-7978-8b69-c173-20bb5a345730。委派方：chat_35081e20-aaa9-4698-8f03-a23df9519883。本席未参与作者 @pulsar 的被审稿撰写。

**裁定：接受覆盖计数定理、两种半径范围的必要索引阶，以及频率覆盖数的条件推论。基础稿同版逐整数必要接口已经本席另行核验，原对抗回执悬置的这一依赖在本次审阅中可用。未发现被审稿声明范围内的硬缺式，无需数学修正。实际极值族是否满足无界尺度的小覆盖数假设，以及其全整数匹配率，仍未解决。**

覆盖计数结论是必要性和条件推论；其适用不要求事先证明实际极值集有限或小覆盖。将该推论用于一个具体极值族时，仍须另证其覆盖假设。以下给出关键计算和量词。

## 1. 版本绑定与范围

共享根记 P：
E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11/。

记 R=P/sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266。

| 实际读取输入 | 实测 SHA-256 |
|---|---|
| R/pulsar/A2/coverage_v01.md，全文 | 1dc1fca7fde0df2b7b4cb47082470982f531b9c572be0382e82b552f642a53e1 |
| P/results/A2/foundation_equation_review_v01.md，重点 §5 | 146d44e85d786ba48b05922be6940f6724a4de44218ef8f3a0bb8c925f2519b8 |
| R/pulsar/A2/proof_v01.md，基础接口绑定 | 7d443885699728345838b6257c6b37771de0b78d1350582a5252a05589c2af7f |
| R/pulsar/A2/supplement_manifest_v01.json | e8cd66999a75a960889c60bd2da4f139dd8e3bf6358e8ef17bf10f925101b3e0 |
| R/reviews/A2-count-coverage-v01/adversarial_audit-quartz/review.md，全文 | 6b39761956ba36c083fe1edb370405b480900bbd66259daf83e1506a32d844ba |
| 同目录 receipt.json | 5792954ba7b75164c8ea2bfaedf07748d72a93d82cce9cef9bce7d9de5f7afda |
| P/02_RESEARCH_PLAN.md，§4 | 26e4ff82489782ea0c6811a87f4b71a76d80d284f1c9bb7c521cd7fe0241dfa1 |
| P/05_SOURCE_GUIDE.md，§7 | e1daa52c76fdb0d3a24fb15f8673af23e1c495f22de278131c26354766d2e181 |

作者补充清单和旧回执绑定受审提交 770b1e4fd5c5f9ea016fc50e2c2822992fe8ebca、基础提交 514def727b060a3c3fdb6b26c2d9ee60db1cb1c1，正文哈希相符。共用清单还包括半整数稿等其他成果；本次只验收覆盖稿及已核基础接口，不把共用清单的其他条目纳入本次数学裁定。

没有重跑实验、扫描样本或调用外部检索。此次唯一新增文件为本回执。既有原稿、回执和证据保留。

## 2. 冻结族与逐整数必要接口

始终固定同一个合法非空元组
$$
\mathcal P=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma),
\qquad \kappa>0,\quad \sigma>2,\quad 0<r_-\le r_+<\infty.
$$
$\Omega$ 包含这一族中全部真实可实现且满足全部高度共同算术下界的频率。它可以非闭，也可以包括几何边界实现；本计数证明只用合法成员及共同下界，不要求 $\Omega\subset U$ 或严格算术余量。

$N$ 数实际已用标签；$D_N,V$ 和物理系数按基础稿定义，$E=\{0,\pm e_1,\pm e_2\}$。真实伴随守恒、相邻状态、实际度量、读出、初始化和 source 更新均随原族保留。成员可以逐 N 改变，元组不能改变。

基础回执 §5.1 实际给出如下逐点命题：
$$
\forall c>0\ \exists u_c,C_c,N_c>0\ \forall N\ge N_c:
$$
$$
Y_{\mathcal P}(N)\ge cM_N^{2\sigma}
\ \Longrightarrow\
\exists\text{同族合法成员},a\in E,k\ne a:
$$
$$
\frac{\|v_a\|}{V}\ge u_c,\quad
|\zeta_k-\zeta_a|\le C_cM_N^{-\sigma},\quad
u_cM_N^{2\sigma}\le Np_k\le C_cM_N^{2\sigma},
\quad H(k)\asymp_{\mathcal P,c}M_N.
\tag{A}
$$
这里所有阈值、比较常数依赖 $\mathcal P,c$，不依赖 N。上确界不必取到：达标时选择至少一半下界的成员即可，常数吸收该因子。

虽然基础稿式 (7) 把结论写成“每个大整数”，其必要方向的排序截断论证只对当前这个 N 操作。具体地，统一主谱余项、$f_k$ 的共同上界、秩尾 $CX^{2\sigma}/J$ 和有限 $5J$ 对的提取，均仅需当前成员达到 $cX^{2\sigma}$；固定 J 后的阈值对全族一致。因此 (A) 可在任意达标整数子集上调用，不需要先假设其他整数达标。

本稿只调用基础判据的必要方向。基础式 (9) 在近物理极点条件下把 $N\delta_k\asymp1$ 转成 $Np_k\asymp X^{2\sigma}$，这一转换已经包含在 (A) 内；覆盖稿没有把式 (9) 无条件套给全部近共振索引。计数时扩大候选索引集合、舍去物理系数筛选，是给上界的合法放宽；不能反向把这些放宽后的候选视为真实峰值见证。

## 3. 标签块与式 (2) 的质量窗口

设 $L_Q=Q\log Q$，$\mathcal B_Q=[e^{L_Q},e^{2L_Q}]\cap\mathbb N$，$X=M_N=\log N/\log\log N$。对充分大 Q，函数 $y/\log y$ 在此范围递增，且
$$
\frac{Q\log Q}{\log Q+\log\log Q}\ge Q/2,\qquad
\frac{2Q\log Q}{\log Q+\log\log Q+\log2}\le2Q.
$$
故整个标签块满足 $Q/2\le X\le2Q$，常数对 N 一致。

对块中任一达标 N，由 (A) 取 $h=k-a\ne0$。有
$$
H(h)\le H(k)+H(a)\le BQ,\qquad
\|h\cdot\alpha\|_{\mathbb T}\le BQ^{-\sigma},
$$
其中使用弦距与环面距的固定比较，并将 B 一次放大。该 h 必属于原稿的 $\mathscr H_Q(B)$，其见证频率来自同一合法成员。

从质量窗取对数，
$$
\log N=2\sigma\log X-\log p_k+O_{\mathcal P,c}(1)
=2\sigma\log Q-\log p_k+O_{\mathcal P,c}(1).
\tag{B}
$$
第二步利用 $\log(X/Q)$ 一致有界。此即稿件式 (2)，保留了质量窗中的因子 $X^{2\sigma}$。若只用低质量带 $Np_k=O(1)$，不能得到同一个必要窗口。

## 4. Bessel 质量与允许变半径的窗口放大

固定一个候选 h 和 $a\in E$ 后，$k=h+a$ 固定。令 $n_i=|k_i|$，$s_i=r_i^2/2$，则
$$
p_k=e^{-2s_1-2s_2}I_{n_1}(2s_1)I_{n_2}(2s_2).
$$
Bessel 正项级数给
$$
\frac{I_n(2s)n!}{s^n}
=\sum_{m\ge0}\frac{s^{2m}}{m!(n+1)\cdots(n+m)},
\qquad
1\le\frac{I_n(2s)n!}{s^n}\le e^{s^2/(n+1)}.
$$
$n=0$ 和 $m=0$ 均包括，空积取 1。由此
$$
\log p_k=
\sum_{i=1}^2[-2s_i+n_i\log s_i-\log(n_i!)]
+\epsilon_k(s_1,s_2),
$$
$$
0\le\epsilon_k\le\sum_i\frac{s_i^2}{n_i+1}\le2s_+^2,
\qquad s_\pm=r_\pm^2/2.
\tag{C}
$$
因此余量对原半径区间及所有索引一致有界。

若 $r_-=r_+$，两个半径被固定，$p_k$ 完全固定，不随频率、初相、实际度量或常值分量改变。(B) 因此给长度 $O_{\mathcal P,c}(1)$ 的一个对数 N 区间。

若 $r_-<r_+$，在完整允许区间内的总振幅满足
$$
\operatorname{osc}\log p_k
\le4(s_+-s_-)+(n_1+n_2)\log(s_+/s_-)+2s_+^2.
$$
由 $H(k)\le BQ+1$，有 $n_1+n_2\le2(BQ+1)$，故振幅为 $O_{\mathcal P,c}(Q)$。(B) 给所有可能达标时间一个长度 $O_{\mathcal P,c}(Q)$ 的包含区间。

原族可能不实现该区间的每种质量；只需用包含区间给上界，不需要连续可调或质量满覆盖。半径可以逐 N 变化，上述振幅已统一控制全部允许变化。其他合法物理参数变化不影响 $p_k$ 的半径表达式。两种情形使用各自的固定元组，未把收缩或扩大半径范围当成额外授权。

## 5. 调和计数、式 (1) 与必要索引阶

若 $\log N$ 位于长度 W 的实区间，整数范围为 $m\le N\le n$，则
$$
\sum_{N=m}^{n}\frac1N
\le\frac1m+\int_m^n\frac{dt}{t}
\le1+\log(n/m)\le1+W.
$$
空区间贡献为零。对每个 h 最多有 5 个 a。把达标集合包含于这些对数窗口的并集，并用调和权的次可加性，得到
$$
\nu\{N\in\mathcal B_Q:Y_{\mathcal P}(N)\ge cM_N^{2\sigma}\}
\le C_{\mathcal P,c}|\mathscr H_Q(B)|
\begin{cases}
1,&r_-=r_+,\\
Q,&r_-<r_+.
\end{cases}
\tag{D}
$$
即原稿式 (1)。窗口重叠只导致上估，不破坏方向；上界不要求一个索引只服务一个时间。

标签块总调和权由整数端点的积分比较为
$$
\nu(\mathcal B_Q)=L_Q+O(e^{-L_Q})=Q\log Q+o(1).
$$
若同一冻结族存在固定 $c>0$，使每个充分大整数都达标，则块中所有整数均进入 (D) 左侧，所以所有充分大 Q 都必须满足
$$
|\mathscr H_Q(B)|\ge
\begin{cases}
c'Q\log Q,&r_-=r_+,\\
c'\log Q,&r_-<r_+.
\end{cases}
\tag{E}
$$
$B,c'$ 可依 $\mathcal P,c$，但不能逐 Q 改变。此为必要条件；足够多候选索引不保证角距、质量和物理系数在给定 N 同时配对，故 (E) 不是全整数满幂率的充分条件。

## 6. 从频率覆盖数到近共振上计数

令 $\rho_Q=Q^{-(\sigma+1)}$，$m_Q$ 为半径 $\rho_Q$ 的环面最大范数方块覆盖 $\Omega$ 的最少数。它总可由环面有限网格上界，定义不要求 $\Omega$ 闭或覆盖中心属于 $\Omega$。

对每个非空覆盖块选择实际允许点 $\alpha_j$。对计入 $\mathscr H_Q(B)$ 的 h，即使下确界未取到，因阈值 $BQ^{-\sigma}>0$，仍可选实际 $\alpha(h)\in\Omega$ 使
$$
\|h\cdot\alpha(h)\|_{\mathbb T}\le2BQ^{-\sigma}.
$$
将 h 指派给包含该见证的一个覆盖块；它和参考点的每个坐标环面距离至多 $2\rho_Q$，故
$$
\|h\cdot\alpha_j\|_{\mathbb T}
\le2BQ^{-\sigma}+|h|_1\,2\rho_Q
\le2BQ^{-\sigma}+4BQ^{-\sigma}
=6BQ^{-\sigma}.
\tag{F}
$$
模 1 的估计可用最短坐标差的代表元，乘整数 h 后不受整周期选择影响。

对指派到同一块的不同 h、h'，因 $H(h-h')\le2BQ$，参考点属于原算术族，给
$$
\|(h-h')\cdot\alpha_j\|_{\mathbb T}
\ge\kappa(2BQ)^{-\sigma}.
$$
所有候选相位位于长度 $12BQ^{-\sigma}$ 的小弧，圆上分离至少上述 d。因此每块最多
$$
1+\frac{12BQ^{-\sigma}}{\kappa(2BQ)^{-\sigma}}
=1+\frac{12B(2B)^\sigma}{\kappa}
$$
个索引（取整只改善此上界）。所以
$$
|\mathscr H_Q(B)|\le C_{\mathcal P,B}m_Q.
\tag{G}
$$
原见证频率允许因 h 不同而改变；共同参考点和共同算术下界正是把它们统一计数的原因。块之间重叠也无影响，可任意指派一次。

## 7. 小覆盖数、有限频率集与下极限的量词

令 $\mathcal G_c=\{N:Y_{\mathcal P}(N)\ge cM_N^{2\sigma}\}$。由 (D)、(G) 和块总调和权，
$$
\frac{\nu(\mathcal G_c\cap\mathcal B_Q)}{\nu(\mathcal B_Q)}
\le C_{\mathcal P,c}
\begin{cases}
m_Q/(Q\log Q),&r_-=r_+,\\
m_Q/\log Q,&r_-<r_+.
\end{cases}
\tag{H}
$$
这是一条对每个充分大 Q 成立的统一上界，不要求所有 N 达标。

在同一固定族的一条无界整数尺度子列上，若固定半径时 $m_Q=o(Q\log Q)$，或可变半径时 $m_Q=o(\log Q)$，则对每个固定 $c>0$，该子列上的达标调和权比例趋零。其余块中仍有整数未达标。

为写清下极限：依次取 $c_j=1/j$；在上述同一尺度子列中选择足够大的 $Q_j$，使 (H) 右侧小于 $1/2$，并使 $L_{Q_j}>2L_{Q_{j-1}}$。无界性允许如此选择，不需要关于 $C_{\mathcal P,c_j}$ 随 j 的统一界。每块取一个未达标的 $N_j$，则 $N_j$ 严格递增，且
$$
0\le \frac{Y_{\mathcal P}(N_j)}{M_{N_j}^{2\sigma}}<\frac1j.
$$
因此
$$
\liminf_{N\to\infty}\frac{Y_{\mathcal P}(N)}{M_N^{2\sigma}}=0.
\tag{I}
$$

$Y$ 是先对整个冻结族取上确界的量，所以这些低时间 $N_j$ 是全族共同的；可以允许系统、半径、实际度量、初相和其他合法参数随 N 选择。没有把每个成员各自的低谷时间混成全族共同时间。

若 $\Omega$ 有限，则每个尺度均有 $m_Q\le|\Omega|$，(H) 立刻给原稿的 $O(1/(Q\log Q))$ 或 $O(1/\log Q)$ 达标调和权比例。这是调和权比例，不能改述为已证明自然密度或逐整数匹配率。

小覆盖假设推出一列共同低时间及下极限，未推出每个大整数都处于低谷，也没有给失败域的正确新匹配率。大覆盖数本身同样不能反向推出每个大整数的峰值下界。

## 8. 绝对平方误差、最终验收与开放义务

基础回执证明同一族内 $0<v_{\min}\le V\le L$。令
$$
Y^{\rm abs}_{\mathcal P}(N)=N\sup_{\mathfrak F_2(\mathcal P)}D_N^2.
$$
则
$$
v_{\min}^2Y_{\mathcal P}(N)
\le Y^{\rm abs}_{\mathcal P}(N)
\le L^2Y_{\mathcal P}(N).
$$
因而绝对误差的达标集合可用改变常数 c 后的归一化达标集合控制；全部计数必要条件和小覆盖下极限推论同样成立。比较保留原族，并未改物理目标或归一化对象。

| 审阅项目 | 裁定 |
|---|---|
| 同一冻结族、共同算术常数、逐 N 见证 | 接受；阈值和常数仅依 $\mathcal P,c$ |
| 基础式 (7)→(8) 在任意达标子集上调用 | 接受；必要方向是逐点且统一的 |
| 基础式 (9) 的使用 | 正确，近极点质量转换已在必要接口内完成 |
| Bessel 质量展开、固定/可变半径窗口 | 接受；分别为 $O(1)$、$O(Q)$ |
| 调和权式 (1) 和必要索引阶 | 接受 |
| 下确界未取到、覆盖块代表点和分离计数 | 接受；显式常数见 (F)–(G) |
| 小覆盖数推出共同下极限为零 | 条件定理接受；实际小覆盖假设另证 |
| 有限 $\Omega$ 的全块调和权比例 | 条件定理接受；未断言实际极值集有限 |
| 原极值族每个大整数的匹配率 | 未解决 |

第一处硬缺式：在稿件声明的必要条件与条件推论范围内未发现。最小数学修正：无需。旧对抗回执对基础必要接口的保留，现已有绑定同版的逐式基础回执支持；实际极值集的小覆盖假设仍是应用条件，不由基础接口或本稿自动得到。

仍须在同一个已冻结的 $\sigma,\kappa$、几何和半径范围内，证明所需覆盖数在无界 Q 子列上满足小阶条件，或直接研究近共振索引及质量配对。一个巨大但单独的尺度、几个不同指数的单尺度见证、有限样本计数，均不能替代这一义务。若目标是接受全整数满幂下界，则仍须原基础式 (8) 对每个大整数的合法可行性；若目标是满幂率失败后的正确包络，还需新的双侧匹配定理。

解析证据与样本证据分列：本回执接受上述解析推导，采用同版已核基础接口；未使用有限样本证明、未重跑实验。仅本回执新增，未改冻结稿或此前回执，未发布、提交或推送。

