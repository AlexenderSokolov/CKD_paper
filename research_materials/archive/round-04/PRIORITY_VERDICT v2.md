# Round 04 · T2 · 先行工作矩阵与优先权裁决

2026-11-25。只裁决 C1 / C2 / C3 / BND；未改 `inputs/` 与原稿，未访问 GitHub/Notion。
**证据**：6 篇全文（W1–W6）+ 1 篇勘误 + 3 条 `not-reviewed`。逐条页码/定理号见 `PRIOR_ART_MATRIX.csv` 与 `notes/`。
**标签**：只用 `known / direct_corollary / conditional_extension / potential_increment / unverified`；全文级结论才给前两类；未读全文一律 `not-reviewed` + `unverified`。不以 first/novel/首次 描述本稿结果。

## 0. 裁决

| 主张 | 标签 | 判据 | 处置 |
|---|---|---|---|
| **C1** 目标失配 / 源归一化 | `direct_corollary` | 源归一化 = 恢复 Kaczmarz 的单位回归量假设（H–S p.123；K–M p.75/p.77）；$h_t=\kappa_ty_t$ 是 `lem:target` 的一行代数；$9/7$ 是算例 | 保留为主叙事，但须升级为一般判据（§4） |
| **C2** 二阶共享几何 / 不依赖 $Q$ 的构造 | `direct_corollary`（实现层 `known`；相对 P2 为 `conditional_extension`，取最不利者） | 双头/权重与 $Q$ 无关/$n\ge t$ = P1 Thm 1 p.5、Prop 5 p.9、A.8；$C^\top G_\tau C=G_\tau$ = 经典 $G$-正交伴随矩阵的三行分块计算（W6 §3.4 pp.252–253） | 不单独成 claim；降为几何引理 + 实现细节 |
| **C3** 预测一致 ≠ 算子恢复 | `known` | $E_t=E_{t-1}P_t$ = H–S 式 (1) p.123 取 $x=W_g$；预算恒等式 = K–M p.77；判据 = H–S Thm 1 p.126 的 linear-density 一侧；P1 p.8 已明写定性句 | 保留为边界，但须显式归属 |
| **BND** 有限深度边界 | `direct_corollary` | $(I-L)^\ell\ne0\ (\ell<T)$ 是严格下三角的幂零性；正面形式 = P1 Thm 1 末句 p.5 | 压成 C2 引理的注记 |

标签取**最不利者**：一部分被某文献 `known`、另一部分只被经典结果覆盖时，整条标后者；与不同文献关系不同时（如 C2）亦取更不利者。CSV 逐 (work, claim) 给的是**该文献**的关系，不是整条 claim 的最终标签。

**结论：不保留 3+1。收紧为「1 条独立机制（C1）+ 1 条不计优先权的边界（C3）」——当前独立定理 0 条，候选定理 1 条（§4，未证），正文 claim 2 条。**（本版按 T1REV T2-06 把旧稿的「独立贡献 1 条」改为「0 条独立定理 + 1 条候选」。） 理由：

1. **四项没有一项是独立新定理**：C1 = 删掉 H–S/K–M 标准假设后的后果；C3 = H–S Thm 1/2 取 $x=W_g$；C2 几何 = 经典 $G$-正交群的三行特化；BND = 幂零性。读过 P1（p.5、p.8）与 H–S（p.123、126、129）的审稿人可在 30 分钟内指认其中三条。四项都写成贡献，等于把可被指认的表面扩到最大。
2. **C1 与 C2 是同一机制的两半**：二阶 lifting 使 $\kappa_t$ 变化（问题）；源归一化把目标改回 $y_t$（修复一）；$G_\tau$ 度量使自核恒定（修复二）。合成一条比三条并列更强、更诚实。
3. **C3 的价值在边界**："Kaczmarz 的二分类不把预测一致升级为算子恢复；本文给一个定量实例与正确的载体判据。"这是限制性结论，支撑 C1，不需独立优先权。

唯一可能真正提升 novelty 的是把 C1 升级为**一般目标失配判据**（§4，规范 T3）。

## 1. 证据基础

| 编号 | 工作 | 深度 | 关键位置 |
|---|---|---|---|
| W1 | Sander & Peyré, ICLR 2025（arXiv:2410.03011v2，20 pp.） | 全文 pp.1–10 + 附录定理 | Assump. 1–2 p.4；Thm 1 p.5；Prop 2/3 p.7；Prop 4、Thm 3 p.8；Prop 5 p.9；A.8 pp.17–18 |
| W2 | Sander et al., ICML 2024（arXiv:2402.05787v2；PMLR 235:43235–43254 已核） | 全文 pp.1–9 | Def. 1、Assump. 1 p.4；Prop 3 p.5；Prop 6 p.6 |
| W3 | Haller & Szwarc, Studia 169 (2005) 123–132 | 全文 pp.123–132（含证明） | 式 (1) p.123；能量恒等式 p.124；Thm 1 p.126；Thm 2 p.129；Thm 3 p.130；§4 p.131 |
| W4 | Kwapień & Mycielski, Studia 148 (2001) 75–86 | 全文 pp.75–86（含证明）+ 勘误 p.93 | (1.0)、能量恒等式 p.77；Prop 1 p.79；Thm 2 p.81；Rem. 2 p.83 |
| W5 | Zou, Ren & Liu, arXiv:2605.08587v1 | 全文 pp.1–6 | 式 (2)/(3)、Prop 1 p.3；Thm 1、Prop 2 p.4 |
| W6 | Tisseur & Meerbergen, SIAM Rev. 43 (2001) 235–286 | 全文（52 pp. 期刊版式） | §3.4 pp.252–253；§3.10.2 p.263 |
| W7/W8/W9 | Kaczmarz 1937；Censor et al. 1983；Gohberg et al. 2005 | **not-reviewed** | — |

W4 的 2006 勘误只修正 §4 中 Prop. 2（Banach 情形，p.83）的证明，**不影响** Thm 2（p.81）与 §1 恒等式。W2 的定理位置按 arXiv v2 的 PDF 页；PMLR 起止页已独立核验，但未逐页比对。

**覆盖矩阵**（`●` 全文覆盖，`○` 只覆盖机制/实现/假设的一半，`—` 无对应对象）

| | C1 | C2 | C3 | BND |
|---|---|---|---|---|
| W1 | ○ Prop 2/3 p.7 | ● Thm 1 p.5、Prop 5 p.9、A.8 | ● Prop 4 + p.8 | ● Thm 1 末句 p.5 |
| W2 | — | ○ Prop 3 p.5、Prop 6 p.6、p.3 | — | — |
| W3 | ○ p.123 单位假设 | — | ● 式 (1) p.123、Thm 1/2 | ○ 只到 $n\to\infty$ |
| W4 | ○ p.75/p.77 $f_k(e_k)=1$ | — | ● p.77 恒等式、Thm 2 p.81 | — |
| W5 | ○ Thm 1 p.4 归一化 | — | — | — |
| W6 | — | ○ §3.4 伴随线性化 | — | — |

`○` 表示该文献覆盖 claim 的一部分，不能单凭它给整条 claim 定 `known`，但足以说明"这部分不是新的"。

## 2. 四项主张的六问

### 2.1 C1 — CKD 隐含目标失配与源归一化

**① 已有研究.** P1 在 Assumption 1–2（p.4）把序列限制在 $S^{d-1}$，并明写 "because $\|x_t\|=1$, one has $k(x_t,x_t)=k(x_1,x_1)$ for all $t$"——**自核恒定是假设**。P1 Prop 2（p.7）给 $\eta^\star=1/k(x_1,x_1)$，且 $\eta=1/k(x_1,x_1)$ 时 $u^n_t=u^\star_t$（$n\ge t$）——**自核归一化步长已有**。P1 Prop 3（p.7）给 $x_{t+1}-u^\star_t=k(x_1,x_1)\mu_t$——残差 = 常系数 × 系数，标度问题在 P1 内不可见。W3 p.123 与 W4 p.75/p.77 全篇建立在单位向量 $f_k(e_k)=1$ 上；W5 Thm 1（p.4）把 $\beta_t=\eta_t/\|k_t\|^2$ 刻画为投影/线搜索/归一化 SGD。

**② 假设与结论差别.** P1 要 $\kappa_t\equiv\kappa$；C1 要 $\kappa_t$ 沿轨道变化（二阶 lifting 的后果：$\|p_t\|^2=\|x_t\|^2+\|x_{t-1}\|^2$ 一般不恒定）。P1 给速率；C1 给**负命题**：$\kappa_t$ 变化时未归一化 CKD 拟合 $h_t=\kappa_ty_t$，$h$ 不必线性可实现，残差不趋零。**不是速率变差，是估计量变了**；且 P1 的结论对 $\kappa$ 的整体缩放不变，C1 的现象只在非常数时出现。

**③ 哪些是经典直接推论.** $h_t=\kappa_tc_ty_t$ 与 $v_t^\star=W_{t-1}\phi_t/(\kappa_tc_t)$：一行代数（`lem:target` 证明三行）。"源归一化恢复可实现性"：源归一化恰使 $e_t=\phi_t/\sqrt{\kappa_t}$ 成为单位向量，即 H–S/K–M 的假设——**定义层面的恢复**。"两条轨迹不可用 $s_\tau^2$ 互换"（$L_{t,s}=(L^{(S)}_{t,s})^{s_\tau^2}$）：一行代数。故 `direct_corollary`。

**④ 可能有独立新颖性的部分.** 只有**问题本身**：P1 用单位范数假设删掉了"自核变化"，而 lifting 恰制造它；"P1 框架在 lifted 二阶系统上不闭合"是有价值的诊断，但目前只有 $9/7$ 一个算例。同核 $\pm4/5$ 对照（同一仿射核，raw 残差精确交替 $\mp4/5$，source 收敛到 0）是实证诊断，不是定理。一个技术事实：raw 更新 $W\mapsto W(I-\varphi_t\varphi_t^\ast/\kappa_t)+y_t\varphi_t^\ast$ 是**仿射且非正交**的，$E_t=E_{t-1}P_t$ 与能量恒等式都不成立——这是 raw CKD 落在 Kaczmarz 理论之外的**硬理由**，但目前只被用来"说明不同"，没被用来证定理。

**⑤ 最可能的拒稿理由.** "`lem:target` 是同义反复：未归一化递推的不动点当然拟合对角重标度后的目标。源归一化就是 Kaczmarz 的单位回归量假设（H–S p.123；K–M p.75/p.77），Sander & Peyré 的 Prop 2 已给 $1/\kappa$ 步长。$9/7$ 是标量三周期计算。而且对不相容系统，Kaczmarz 极限是依赖行标度的加权最小二乘解（Censor–Eggermont–Gordon 1983，**本轮 not-reviewed**，只作风险）。"

**⑥ 最小理论补强.** 把 C1 从"例子"升级为"判据"：周期轨道上 $h\in\operatorname{ran}\Phi$ 的充要条件 + 不满足时的显式正下界（依赖 $\kappa$ 的变异度），即 §4。若做不到，最小修补是：(i) 写出"源归一化 = 恢复 Kaczmarz 标准假设"并指出 raw 的仿射非正交性；(ii) 证**唯一性**：所有对角正标度 $c_t$ 中 $c_t\propto1/\kappa_t$ 是使回归量单位化的唯一选择——一行证明，但把叙述从"我们选了归一化"变成"归一化被假设唯一决定"。

### 2.2 C2 — 二阶共享几何与不依赖未知 $Q$ 的构造

**① 已有研究.** P1 p.4："higher-order recursions can be considered by embedding tokens in a higher-dimensional space"——**lifting 已点名**。P1 Thm 1（p.5）：显式权重的一层两头 Transformer，$M_n=M$ 只要 $n\ge t$（$N=id,exp$）；Prop 5（p.9）+ A.8（pp.17–18）：两头分别实现 $\sum_sA_{t,s}u_s$ 与 $\sum_sA_{t,s}x_{s+1}$——**实现层全部已有**。P2 p.3：配对 token $e_t=(0,s_t,s_{t-1})$；Prop 3（p.5）：头间正交、$H\ge d$；Prop 6（p.6）：$H=\delta$ 头、$\Gamma=\lambda^2$、$2\cos\theta R_\theta-I_2=R_{2\theta}$。W6 §3.4（pp.252–253）：伴随线性化；§3.10.2（p.263）：结构保持线性化是经典纲领。

**② 假设与结论差别.** 与 P1：核换成 $e^{p^\top G_\tau q}$，轨道换成 $G_\tau$-单位轨道，结论仍是"显式网络 + 每层一步 + $T$ 层精确"。与 P2：P2 要 $W$ 在**交换**正交族（p.4）并刻画**训练最优解**；C2 允许任意 $Q\in O(d)$（不交换）但只覆盖**等距子族** $A_1=\tau(A_2-I)$，且给显式构造。这是真实差别，代价是族很窄（$\tau=0$ 时 $A_1=0$）。与经典：$C^\top G_\tau C=G_\tau$ 即 $C\in O(G_\tau)$；$G_\tau\succ0$（$|\tau|<1$）时与 $O(2d)$ 共轭、谱在单位圆上——全经典。

**③ 哪些是经典直接推论.** 充要刻画：三行 $2\times2$ 分块乘法（原稿 `eq:block`）。$|\tau|<1\Rightarrow G_\tau\succ0\Rightarrow$ 轨道有界：谱定理。"同一 $G_\tau$ 服务所有 $Q$ ⇒ 核与 $Q$ 无关"：$G_\tau$ 定义里没有 $Q$，近乎同义反复。"权重与 $Q$ 无关"：核与 $Q$ 无关后由 P1 构造自然得到，不是新构造。

**④ 可能有独立新颖性的部分.** 只有**设计原则**："用一族动力学的不变二次型来选核，使自核沿整族恒定"——把 C1 的修复从"逐轨道归一化"提升为"换度量使归一化成为恒等"。作为框架有表达价值；作为定理没有——它是等距群的定义。要变成定理需证非平凡内容（如 $|\tau|<1$ 是存在正定不变二次型的充要条件——其实是 Lyapunov/谱半径的经典结论；或 Q-一致的误差/条件数界）。

**⑤ 最可能的拒稿理由.** "Thm 3 是三行分块乘法；伴随矩阵落在 $G$-正交群是教科书的不定内积/结构保持线性化。Transformer 构造是 Sander & Peyré 的 Thm 1 与 Prop 5。'权重与 $Q$ 无关'成立是因为核被选成与 $Q$ 无关——那是假设，不是结果。限制在 $A_1=\tau(A_2-I)$ 排除了通用二阶递推，'二阶'高估了范围。"

**⑥ 最小理论补强.** 不救 C2 为独立 claim：(1) 几何写成引理并标注经典；(2) 共享度量写成一句设计原则，并给边界（只有等距子族有正定不变二次型）；(3) 若要保留"二阶"的一般性，必须给非等距情形（如 $|\tau|\ge1$ 的轨道增长率）的定量结论。

### 2.3 C3 — 预测一致性与算子恢复的分离

**① 已有研究.** W3 式 (1)（p.123）：$x-x_n=P_n\cdots P_1P_0x$，有效 $\iff$ 乘积强收敛到 0。能量恒等式（p.124）：$\|x\|^2-\lim\|x-x_n\|^2=\sum|\langle x,g_n\rangle|^2$，有效 $\iff\{g_n\}$ 是常数 1 的紧框架。Thm 1（p.126）：有效 $\iff$ 线性稠密 + $U$ 部分等距；Thm 2（p.129）：强有效 $\iff U^\ast U=I$。W4 (1.0) p.77、能量恒等式 p.77、Thm 2 p.81、Rem. 2 p.83。P1 Prop 4（p.8）：$W_t-W=-WP_1\cdots P_t$；p.8 的原句是 "without further assumptions, there is no guarantee that $(W_t-W)\varphi(x)$ converges to $0$ for arbitrary $x$"（只否定对任意 $x$ 的逐点收敛），而 p.7 把 $W_t\to W$ 称为 "a stronger result"（比预测收敛更强）。本版按 T1REV C-02 撤回旧稿的引号引文，不改 `C3 = known` 的标签（由 W3 Thm 1 p.126 支撑）。

**② 假设与结论差别.** 数学结构上**没有差别**：CKD 的 $E_t=E_{t-1}P_t$ 就是 H–S 式 (1)，取 HS 算子空间、$x=W_g$、$e_t=\phi(p_t)/\sqrt{\kappa_t}$。表述上"目标移动"（$r_t=y_t-W_{t-1}p_t$）只是残差写法；因 $y_t=W_g\phi_t$，迭代仍是**对固定元素 $W_g$ 的 Kaczmarz**。$\Delta_{\mathrm{bud}}=0\iff\operatorname{ran}(W_g^\ast)\subseteq V$ 是"在闭张成上一致"的翻译；"周期轨道不恢复"是"$V$ 不线性稠密 + $V\cap H_1=\{0\}$"的推论。**唯一不在 H–S 里的是 $\lambda=0.4871\ldots$ 这个数。**

**③ 哪些是经典直接推论.** 预算恒等式 = K–M p.77（取 $x=W_g$）。判据 = H–S Thm 1 的 linear-density 一侧（p.126；p.123 已说明只需在线性稠密子集上检验）。"残差趋零但算子不恢复" = H–S Thm 1/2 的二分类 + P1 p.8。$\|E_t\|=\|E_1\|\prod|\cos\Delta_s|$ 是秩一投影乘积的初等恒等式。

**④ 可能有独立新颖性的部分.** 显式常数 $\lambda=0.4871488244\ldots$、$364/(545\sqrt2)$ 下界、$E_t\to\lambda w^\top$：一个具体轨道的计算，不是定理；作为定量实例有价值，不构成方法贡献。$V\cap H_1=\{0\}$ 的指数核引理（有限个非零核指数特征不能落在 degree-one sector）：干净的小引理，属经典分析。**没有新机制。**

**⑤ 最可能的拒稿理由.** "这是 Haller–Szwarc Thm 1 在 HS 空间的特化：'有效 vs 强有效'就是'在闭张成上收敛 vs 算子范数收敛'；$\operatorname{ran}(W_g^\ast)\subseteq V$ 说初始误差落在回归量张成里——同义反复。预算恒等式是 Kwapień–Mycielski p.77 的能量恒等式；Sander & Peyré 已说预测收敛不必推出 $W_t\to W$。$\lambda$ 是一个标量算例。没有新定理。"

**⑥ 最小理论补强.** (1) 改成边界命题并显式归属 H–S Thm 1；(2) 若要定理化，加 H–S 没有的定量结论：在角度序列上给出充要恢复判据，如 $\sum_t\sin^2\Delta_t=\infty\iff\|E_t\|\to0$（或其带条件版）——**风险**：投影积文献可能已有，本轮未系统检索，标 `unverified`；(3) 不把 $\lambda$ 写成"发现"，写成"在显式轨道上缺口恰为预算差，数值为…"。

### 2.4 BND — 有限深度精确恢复固定点的边界

**① 已有研究.** P1 Thm 1 末句（p.5）：$M_n(x_{1:t})=M(x_{1:t})$ as long as $n\ge t$（$N=id,exp$）；Prop 2（p.7）：$\eta=1/k(x_1,x_1)$ 时 $u^n_t=u^\star_t$ 只要 $n\ge t$。W3/W4 只讨论 $n\to\infty$。

**② 假设与结论差别.** BND 在真实共享族（$d=1,Q=I,|\tau|<1$、$G_\tau$-单位常值轨道、$v^0=0$、source-only 未归一化指数头）内给逐项公式 $[v^{(\ell)}-v^\star]_T=(-1)^{\ell+1}a\binom{T-2}{\ell}$。P1 是正面陈述；BND 是否定式 + 精确误差。否定式是正面陈述的逆否命题，误差是常值轨道上的组合恒等式。

**③ 哪些是经典直接推论.** "无与 $T$ 无关的深度精确到达"：$I-L$ 严格下三角 ⇒ $(I-L)^\ell\ne0\ (\ell<T)$ ⇒ $\ell$ 层误差 $=(I-L)^\ell(v^0-v^\star)\ne0$。**幂零性的直接推论。** 误差公式是 $L$ 为全 1 下三角时的组合计算。

**④ 可能有独立新颖性的部分.** 几乎没有。$\binom{T-2}{\ell}$ 是漂亮的显式式子，作用是"证明该族精确性确实是深度-$T$"，属验证性结果。唯一可能的升级：一般轨道上 $\ell$ 层误差的下界（用 $(I-L)^\ell$ 的第 $\ell$ 条次对角线）与"哪些子族允许固定深度精确"的刻画——目前没有。

**⑤ 最可能的拒稿理由.** "严格下三角矩阵需要 $T$ 步才变零，这是平凡观察；Sander & Peyré 已给 $n\ge t$。常值轨道 + 全 1 矩阵的二项式系数是习题。"

**⑥ 最小理论补强.** 不补强。压成 C2 引理后的一个注记（一段话 + 一个公式）："$T$ 层精确性是紧的：$\ell<T$ 时存在族内轨道使误差为 $\pm a$。"

## 3. 规范特别任务的四个回答

**(a) 已有 CKD 定理是否覆盖 lifting 后的整个逻辑链？** 没有。P1 p.4 只写"can be considered"，未分析 lifting 后自核是否恒定；其 Assumption 2 三实例都是**等距动力学**（$W,\Omega\in O(d)$），此时 $\|p_t\|$ 恒定。对一般二阶线性递推 $\|p_t\|^2=\|x_t\|^2+\|x_{t-1}\|^2$ 一般不恒定，P1 的定理不能直接搬。这是 C1 的合法落点；但 P1 的缺口是"未分析"，不是"分析错了"。

**(b) $G_\tau$ 共享度量是否经典已知？** 框架经典，具体命题是初等特化。$M^\top GM=G$ 的解构成 $G$-正交群；伴随矩阵落在其中 = 结构保持线性化（W6 §3.4 pp.252–253、§3.10.2 p.263）。具体 $G_\tau$ 与 $A_1=\tau(A_2-I)$ 的刻画是三行分块计算。不能声称新，可写成引理。残留风险：W9 与 Azizov–Iokhvidov 若已给同型命题，则连引理都不必写；本轮 `not-reviewed`，无法排除。

**(c) PE-5 ⇔ PE-3 是否一般投影积理论的直接结果？** **本轮无法判定，标 `unverified`。** H–S Thm 1/2 是定性二分类，没有"窗口 Gram 下界 ↔ 窗口乘积上界"的定量换算。R03 的新证明（$\|\Phi\|\le1-\gamma\Rightarrow G\succeq\gamma^2/(2^L-1)^2I$）在 H–S/K–M 中无对应；但"投影积的角度-压缩"是经典主题，本轮未检索。不能标 `known`，也不能标 `potential_increment`；留在 T1（T2 四项不含 PE）。

**(d) C3 是否只是 2005 投影能量恒等式与有效序列判据的特例？** 基本是。预算恒等式 = K–M p.77；二分类与载体条件 = H–S Thm 1/2；"预测收敛 ⇏ 算子收敛" = P1 p.7（"stronger result"）与 p.8（对任意 $x$ 无逐点保证）的定性提示，不是 P1 的定理；严格的二分类在 W3 Thm 1/2。C3 只剩：(i) 取 $x=W_g$ 的翻译；(ii) 一个轨道的数值 $\lambda$；(iii) $V\cap H_1=\{0\}$ 的小引理。前两项不构成定理。**C3 必须降为边界并显式引用 H–S。**

## 4. 唯一候选命题（未证）：周期轨道上的目标失配定理

> 只给一个。若它不成立或只是加权最小二乘的改写，建议不再增加命题，直接收缩为 §0 的 1+1。

**设定**：$(p_t)$ 为 $P$-周期；$K$ 严格正定；$\kappa_t=K(p_t,p_t)$；$\phi_t=\phi(p_t)$；$V=\operatorname{span}\{\phi_t\}$；$h_t=\kappa_ty_t$；$W_t$ 为 raw 在线迭代的周期稳态。

**关键技术观察.** 源归一化时 $e_t=\phi_t/\sqrt{\kappa_t}$ 单位，$E_t=E_{t-1}P_t$（正交投影），H–S 式 (1) 与 K–M 恒等式逐字适用。raw CKD 则是
$$W_t=W_{t-1}+r_t\varphi_t^\ast,\qquad r_t=y_t-W_{t-1}\varphi_t/\kappa_t,$$
即 $W_t=W_{t-1}(I-\varphi_t\varphi_t^\ast/\kappa_t)+y_t\varphi_t^\ast$：**仿射且非正交**，且
$r_t=E_{t-1}\varphi_t+(1-1/\kappa_t)W_{t-1}\varphi_t\ne E_{t-1}\varphi_t$。所以 raw 没有乘性误差递推、没有预算恒等式；其有限前缀不动点满足三角系统 $\sum_{s\le t}K(p_t,p_s)r_s=\kappa_ty_t=h_t$。**这是 raw CKD 在 Kaczmarz 理论之外的硬理由**，也是 C1 与 C3 的分界。

**要证三件事.** (1) 用周期仿射映射的固定点给出周期平均残差 $\frac1P\sum_t\|r^\ast_t\|^2/\kappa_t$ 的精确表达式（以 $W_g$、$\kappa$-加权 Gram、$h=D_\kappa y$ 表示），不得假定 C3 的预算恒等式成立。(2) 残差为 $0$ $\iff$ $h\in\operatorname{ran}\Phi$（$\Phi=[\phi_1,\dots,\phi_P]$），即 $\kappa_ty_t$ 在 $V$ 上线性可实现；特别地 $y_t=B\varphi_t$ 且 $\kappa_t$ 非常数时残差 $>0$，除非 $B$ 落在由 $\kappa$ 决定的真子空间。(3) 显式下界 $\frac1P\sum_t\|r^\ast_t\|^2/\kappa_t\ge c(\kappa)\|B\|_{\mathrm{op}}^2$，$c(\kappa)$ 只依赖 $\max\kappa/\min\kappa$ 与 $V$ 上 Gram 的条件数，并在 $\pm4/5$ 族上可取到或锐化。

**为什么可能新.** Kaczmarz 理论（H–S、K–M）的更新是正交投影，全部证明依赖 $P_t^2=P_t$；raw CKD 的更新仿射、非正交，"乘性误差递推 + 能量恒等式"整套机器失效。加权 LS 理论（若 W8 确为加权 LS）处理**同一**目标的加权解，不出现"目标被权重缩放 + 更新非正交"这一组合。

**风险（必须先查）.** 可能只是"行标度改变 Kaczmarz 极限"的加权 LS 改写（W8）；周期映射固定点集可能是仿射子空间，公式退化为平凡线性代数；判据可能只是"$\kappa$ 常数或 $B$ 与 $\kappa$ 正交"。

**验证用例**：$9/7$（齐次线性核、3-周期、raw，$r_t\to9/7$）与 $\pm4/5$（同仿射核、6-周期、raw 残差精确 $\mp4/5$、source 收敛到 0）。两者须同时满足 (1)–(3)。若成立，C1 从"一行代数 + 一个例子"变成"一般失配机制 + 可证伪边界"，是四项中唯一可能撑起主定理的东西。

## 5. 什么会改变裁决

| 事件 | 影响 |
|---|---|
| 读到 W8 全文且确为"行标度改变 Kaczmarz 极限" | C1 → `known`；主叙事须改写 |
| W9 或 Azizov–Iokhvidov 已刻画 $G_\tau$ 族 | C2 → `known`；只能作引理 |
| 投影积文献已有 $\sum\sin^2\Delta_t$ 型判据 | C3 的最小补强失效，只能作 H–S 的翻译 |
| §4 定理被证明 | C1 升为 `potential_increment` 乃至独立定理，可回到"1 主 + 1 边界 + 1 新定理" |
| 发现 P1 之后已有"非单位范数 CKD"工作 | C1 的"问题"也不再独有，整篇 novelty 需重估 |

## 6. 交付物

`PRIOR_ART_MATRIX.csv`（15 行 × 14 列，生成脚本 `build_matrix.py`）· `bibliography.bib`（9+1 条，带读取深度）· `limitations.md` · `notes/W1–W7`（按文献拆分的证据笔记）· `README.md`。
