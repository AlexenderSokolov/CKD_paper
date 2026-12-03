# CKD 论文四轮研究总成果与扩稿方案

> **内部研究整合稿｜2026-11-25｜未投稿、仅限合作研究讨论**  
> 原稿：*Causal Kernel Descent for Finite-Order Linear Recurrences*（提供的 7 页 article 版，其中约 5 页为主文与参考文献，后 2 页为附录）。目标：ICML 2027。  
> 本文重读原始 LaTeX、Round 01–04 结果包及经理独立核验材料；**作者证明和发表优先权尚待人类合作者确认**。报告与正式论文不是同一版本。

## 0. 一句话建议和学术判断

**保留论文的问题与现有数学骨架，重写叙事，把“隐含目标—可实现性—修复—保证边界”作为一条主线；对已有 Kaczmarz、双头和二阶正交几何的基础部分如实归属。**

当前研究资料的充分程度高于原稿（已有多个新反例、精确检查、共享度量预算与清晰的极限边界），但尚不足以判定具有独立且足够强的 ICML 主会理论贡献。Round 04 指出：变自核本身不是 raw CKD 预测失败的充分条件；严格正定指数核的相异有限周期点仍可插值缩放目标。这是扩稿时必须正面承认的边界。

### 研究逻辑总图（可在 GitHub/Markdown 中直接渲染）

```mermaid
flowchart TD
  A[有限阶动力学及状态升维] --> B[CKD 隐含固定点目标]
  B --> C[raw: 拟合 κ_t y_t]
  B --> D[source: 拟合 y_t]
  C --> E{周期缩放目标可实现吗?}
  E -- 否 --> F[残差非零: 9/7, ±4/5]
  E -- 是 --> G[周期稳态残差可以归零]
  D --> H[经典投影预算, r_t 趋于零]
  H --> I[但不必恢复真实算子]
  A --> J[共享二阶几何 G_τ: 使指定家族自核恒定]
  J --> C
  B --> K[有限深度与固定点需要分开分析]
```

这张图也随合作者讨论包提供可直接查看的 PNG/SVG 版本。

## 1. 原论文已经包含哪些成果？不能丢掉什么？

| 原稿位置 | 数学/实现对象 | 真正证明的内容 | 目前建议的正文角色 |
|---|---|---|---|
| §1、Eq.(1)–(3) | AR(2)、状态拼接、companion 矩阵 | 有限阶递推可升维；欧氏正交要求会排除真正的双 lag | **问题动机**；把算法层保证为何不自动继承解释清楚 |
| §2 Thm 1 | direct pair CKD vs lifted CKD | 在相同注意力矩阵、初值投影匹配的条件下逐层一致 | **一段基础引理**，不应夸大 novelty |
| §2 Prop 1、App. A.1 | exact prepared tokens + 双头指数 attention | source 版的一次 CKD 更新可显式实现；匹配 BOS 后得到 row-softmax 版 | **实现条件**；强调 prepared-token 与分母匹配，不是已训练模型 |
| §3.1 Lemma 1 | 一般 \(c_t,d_t\) 标度 | raw 隐含目标 \(\kappa_ty_t\)，source 隐含目标 \(y_t\)；正行标度不改变固定点 | **核心机制解释**，应前置 |
| §3.1 Prop 2 | 三周期 AR(2) + 齐次线性核 | raw 固定点残差严格趋于 \(9/7\) | **核心失败实例**，保留精确证明 |
| §3.1 Thm 2 | Kaczmarz 投影预算 | 精确可实现等条件下，source 的加权残差平方可求和；有界自核 \(\Rightarrow r_t\to0\) | **修复后的保证**；补齐命题假设并归属经典投影工具 |
| §3.1 Cor 1 | AR(p) + affine kernel | 有界有限阶线性递推满足固定点残差预算 | **范围说明**，避免混淆为固定深度预测 |
| §3.1 Prop 3 | 三角注意力矩阵 + 深度 | 固定前缀条件下层数增加收敛；source-only \(\eta=1\) 时 \(T\) 层到固定点 | **计算边界**；别把 row-softmax 或随机训练也写成这一结论 |
| §3.2 Thm 3 | \(G_\tau\) 不变几何 | \(C^\top G_\tau C=G_\tau\iff A_2\in O(d),A_1=\tau(A_2-I)\) | **结构性例子/引理**；强调共用度量的实际作用 |
| §3.2 Cor 2 | 固定 \(d,\tau\)，变化 \(Q\) | 每个前缀长度 \(T\) 存在 source-only、exact prepared-token、\(T\) 层网络，权重不依赖具体 \(Q\)，末位置预测误差趋零 | **条件化实现结果**，必须写出 \(T\) 的量词 |
| §4 Fig.1 + App. Table 1 | 三周期定点残差与实现恒等检查 | 数值上对照原稿反例与两种修复，检验构造的代数等价 | **拆分与扩展证据**；原表主要放附录 |

**原稿最有价值的结构不是“升维以后又证明一遍一阶”，而是：状态表示足够，并不自动保证 CKD 的学习目标仍然正确。**

## 2. 四轮后有哪些实质补强？

### 2.1 机制：raw / source / row(source) 的作用被拆开

令 \(\phi_t=\phi(p_t)\)、\(\kappa_t=\|\phi_t\|^2>0\)，使用 \(A_{ts}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s\)（正 \(d_t,c_s\)）。原稿 Lemma 1 的目标是

\[
 h_t=\kappa_tc_ty_t.
\]

- raw：\(c_t=1\)，拟合 \(\kappa_ty_t\)；
- source：\(c_t=1/\kappa_t\)，拟合 \(y_t\)；
- 正行标度 \(d_t\)：固定点方程同乘一个正数，解不变；
- row-softmax：是按行标度的一种实现，但**有限层数、BOS 分母匹配**需要另外证明。

不能把 raw 版本说成“非正交算法”：等价在线更新为

\[
 W_t=W_{t-1}+\frac{\kappa_ty_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*,
\]

正是向 \(W\phi_t=\kappa_ty_t\) 的仿射超平面作投影；source 版本则投影向 \(W\phi_t=y_t\)。**投影目标不同，不能说明 raw 天然在 Kaczmarz 理论之外。** 这是 Round 04 审查后的必要纠错。

### 2.2 具体失败例与其重要限制

**原稿 \(9/7\)：** \(x_{t+1}=-x_t-x_{t-1}\)、\((x_0,x_1)=(1,2)\) 给出三周期输入 \((2,1),(-3,2),(1,-3)\)，对应目标 \((-3,1,2)\)。齐次线性核下 \(\kappa=(5,13,10)\)，缩放目标 \((-15,13,20)\)；但三个输入和为零、缩放目标和为 18，所以无法被同一个线性函数插值。原稿进一步得 \(r_t\to9/7\)。

**一个反面检查：** 对**同一三周期**改用仿射核 \(1+p^\top q\)，三点的仿射特征矩阵满秩，所以缩放目标仍可插值，raw 周期稳态残差为零。自核 \((6,14,11)\) 并非常数。于是“自核变化必然失败”是假的。

**同核正反比较：** 另一个六周期 AR(2) 在仿射核下，raw 的周期稳态残差精确交替 \(\pm4/5\)，而 source 版本满足修复条件。这为论文提供了匹配 kernel 的失败—修复对照。

**Round 04 更一般的结果：** 对一个周期 \(P\) 的特征矩阵 \(\Phi_P\)、自核对角矩阵 \(D_\kappa\)、表示目标的 \(B\)，设 \(Z\) 张成 \(\ker\Phi_P^\top\)，则周期 raw 约束可实现当且仅当

\[
 Z^\top D_\kappa\Phi_P B^\top=0.
\]

这个结论是**有限周期的线性相容性判据**。如果 \(\Phi_P\) 行满秩，判据自动成立：严格正定指数核在相异周期点上的 Gram 阵可逆，因此 raw CKD 经过周期迭代后可以令周期稳态残差为零。它**不**证明有限前缀或有限网络深度下的误差也为零，也**不**适用于任意非周期轨迹。

**创新性风险：** 判据的线性代数部分是经典可实现性；周期投影极限可能与不相容循环 Kaczmarz 研究重合。Censor–Eggermont–Gordon (1983) 必须在最终优先权分析中单独核对。

### 2.3 正向保证：残差预算与适用条件

source-normalized CKD 的固定点对应单位方向投影。若存在 Hilbert–Schmidt 算子 \(W_g\) 使 \(y_t=W_g\phi_t\)、\(\kappa_t>0\)、\(W_0=0\)，则

\[
 \sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
 =\|W_g\|_{\mathrm{HS}}^2-\|W_g-W_N\|_{\mathrm{HS}}^2
 \le \|W_g\|_{\mathrm{HS}}^2.
\]

若 \(\kappa_t\le\kappa_{\max}<\infty\)，则 \(\sum_t\|r_t\|^2<\infty\)，故固定点的逐位置预测残差 \(r_t\to0\)。这不代表 \(W_t\to W_g\)、不提供最后位置的统一 \(O(1/T)\) 速率，也不是有限深度网络的训练保证。

对有界 AR(p) 的 affine kernel，\(y_t\) 在有限特征空间中可表示。这个 corollary 很有用，但应作为投影预算的具体应用，避免宣称发明了 Kaczmarz。

### 2.4 二阶几何：为什么不是再做一遍升维

对于

\[
 C=\begin{pmatrix}A_1&A_2\\I&0\end{pmatrix},
\]

如果强行要求 \(C^\top C=I\)，左上块便给 \(A_1=0\)。因此，要保留两个 lag 同时发挥作用，不能直接沿用欧氏正交条件。

考虑

\[
 G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\quad |\tau|<1.
\]

原稿给出

\[
 C^\top G_\tau C=G_\tau
 \iff A_2=Q\in O(d),\quad A_1=\tau(Q-I).
\]

对固定 \(\tau\) 而变化的未知 \(Q\)，同一个 \(G_\tau\) 保持轨迹能量。把非零初态归一为 \(G_\tau\)-单位后，度量指数核 \(e^{p^\top G_\tau q}\) 的自核恒为 \(e\)。这里的几何是一条**条件性替代路径**：通过选择共享度量，使源自核沿轨迹成为常数。

进一步有

\[
 B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2}
 \quad\Rightarrow\quad
 \|W_g\|_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
\]

故单位能量轨迹的 \(\sum_t\|r_t\|^2\le ed/(1-\tau^2)\)。**未经单位能量归一化**的相应原尺度指数核预算则是 \(e^{s_\tau^2}d/(1-\tau^2)\)，两套 CKD 权重本身不同，不能直接把一个残差序列乘 \(s_\tau\) 得到另一个。

**边界：** 这只覆盖 \(A_1=\tau(Q-I),A_2=Q\) 的特殊族，不是一般二阶递推；证明的分块代数及相似正交都很经典，不能把整段视为独立原创理论。

### 2.5 预测一致，不等于算子恢复

旧 Fig.12 现在有完整候选论证：

\[
 x_{t+1}=\frac65 x_t-\frac15x_{t-1},
 \quad x_0=\frac3{10},\ x_1=1,
 \quad x_t=\frac{47}{40}-\frac78 5^{-t}.
\]

真实 \(W_*=(6/5,-1/5)\)。前两条输入已经满秩，真实系数从数据上可辨识，但源归一化的单遍顺序投影产生

\[
 r_t\to0,\qquad \|W_*-W_t\|_2\to\lambda=0.487148824\dots>0,
 \qquad \|W_*-W_t\|_2\ge\frac{364}{545\sqrt2}>0.
\]

应同时强调：数据“能唯一决定”真实参数，不意味着这个**具体在线算法**会利用好早期信息。二维投影方向渐近共线，导致未被纠正的算子方向长期保留。这个现象符合经典 Kaczmarz 投影理论，应作为保证边界而非声称首次发现预测与恢复不同。

对于**有限周期**的 RKHS 投影问题，若投影积收敛到未观察特征子空间上的投影，则预算缺口满足

\[
 \Delta=\|W_g(I-P_V)\|_{\mathrm{HS}}^2,
\]

并且 \(\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq V\)。**将此从周期推广到一般非周期轨迹需要额外论证。** 不应在正文冒充全称定理。

### 2.6 有限深度与固定点的区别

source-only、\(\eta=1\)、单位下三角矩阵 \(L\) 时，固定前缀 \(T\) 层精确终止。常值共享族中可以更精确计算：对 \(d=1,Q=I\)、\(x_t\equiv a\)、\(L_{ts}=\mathbf1_{s\le t}\)、\(v^0=0\)，

\[
 [v^{(\ell)}-v^*]_T=(-1)^{\ell+1}a\binom{T-2}{\ell}\quad(\ell\ge1).
\]

对每个固定 \(\ell\)，取 \(T=\ell+2\)，可见误差仍非零。这只是否定**有限深度精确达到固定点**，不能外推为“固定深度网络不能准确预测”或“任意 Transformer 有深度下界”。

## 3. 这些结果是否足够新？文献与风险如何判断？

| 研究内容 | 最近邻及被覆盖部分 | 可保留的文章价值 | 当前优先权判断 |
|---|---|---|---|
| 隐含目标/源归一化 | Sander–Peyré 2025 已研究 CKD、常自核、双头；Kaczmarz 已有单位方向投影与范数归一化；Zou 等 2026 已用于注意力更新 | 将单位自核假设放到高阶状态升维的具体模型下分析，精确揭示目标变更与可实现性边界 | **诊断有价值；独立定理弱** |
| 二阶共享几何 | 经典伴随矩阵、\(G\)-正交相似；Sander–Peyré 双头构造 | 一个明确的 \(Q\)-独立结构族及统一预算，可帮助理解另一条修复路径 | **结构说明/引理，独立 novelty 高风险** |
| 预测 vs 算子恢复 | Haller–Szwarc 2005 及更早 Kaczmarz 文献已有投影积、有效性与恢复条件 | 满秩 AR(2) 的可计算正误差极限及直观示例 | **边界与解释，非一般新机制** |
| 有限深度精确终止 | 前作已给深度终止，严格下三角幂零是初等事实 | 明确隐藏的深度成本 | **注记/限制，不独立成主贡献** |
| 周期相容性判据 | 线性可实现性经典；循环不相容 Kaczmarz 极限仍需精读 Censor et al. 1983 | **最有价值的新增限制性描述**：何时即使自核变化也不会失败 | **候选、优先权未冻结** |

应当避免写成“我们的算法普遍优于 KRR/Transformer”“首次提出归一化 Kaczmarz”“第一次证明预测≠算子恢复”。已有旧 benchmark 甚至显示 KRR 在若干确定性任务表现更好，因此不能改编成一张只挑有利结果的主表。

如需真正强化 ICML Theory 贡献，**唯一值得短期优先攻关的额外方向**是：是否能在**有界非周期 + 变自核 + 实际指数核**的设置中，给出超出已有投影理论的定量目标失配或算子缺口命题。它目前未证，不能写进摘要。若这一方向不可行，就要考虑文章贡献类型和合适发表渠道，而不是堆叠外围定理。

## 4. 原来 7 页怎么扩成 ICML 主文？

**先讲清楚一个格式事实**：原稿 7 页中后两页已经是附录，主文与参考文献部分只有约 5 页；不能把全部新增材料加在这 7 页后面当作“扩稿”即完成投稿。ICML 2027 正式要求**主文 8 页**（参考文献、影响说明与附录不计入主文页数），应重新排版并把长证明放到同一 PDF 的附录。会议也新增了 Theory / Negative Results 等 contribution type 分类。官方：https://icml.cc/Conferences/2027/CallForPapers 。

### 建议的 8 页主文故事（不是照工作日志顺序堆模块）

| 章节与暂定篇幅 | 核心问题、该展示的结果 | 现有材料与新工作 |
|---|---|---|
| **标题、摘要、§1 引言：约 1.2 页** | 为什么二阶 lifting 虽然保持动力学，却可能破坏 CKD 学习目标的条件？最重要的发现、贡献边界是什么？ | 重写标题/摘要/Intro；首屏放“表示 vs 学习目标”的小示意；贡献最多 2–3 条，不能列旧算法为原创 |
| **§2 Problem / CKD semantics：约 0.9 页** | 定义 \(p_t,\phi_t,\kappa_t\)；同一个 CKD 固定点实际求解什么？source 与 row 归一化作用差异是什么？ | 保留 Thm 1 为简短引理；提升 Lemma 1 到理论起点；双头推导正文简述、完整 Q/K/V 附录 |
| **§3 Failure and representability：约 1.2 页** | \(9/7\) 反例为什么失败？同一仿射核下为什么三周期可成功而六周期可能失败？有限周期判据是什么？ | 放三周期解析表 + \(\pm4/5\) 同核证据；纳入 T3 判据及指数核边界，显式归属经典线性代数；先经合作者确认 |
| **§4 Source correction and guarantees：约 0.85 页** | 源校正解决了什么？什么时候能保证预测残差归零？ | Thm 2 补精确可实现假设；Cor 1 简化；正交投影身份、预算与结论范围必须明确 |
| **§5 Shared two-lag geometry：约 1.0 页** | 为什么欧氏正交条件过窄？共享 \(G_\tau\) 给出的额外结构与可复用保证是什么？ | Thm 3 压成简洁结构定理/引理，给 \(Q\)-独立预算；网络族权重不依赖 Q；附录证明 |
| **§6 What prediction does not guarantee：约 0.8 页** | 预测与算子恢复的区别、有限深度与固定点差异 | Fig.12 的满秩反例和非零算子误差，\(T\) 层条件及 row-softmax 限定；相关古典结果明确引用 |
| **§7 Experiments / Evidence：约 1.2 页** | 现象是否与同一个算法、同一个核相符？哪些是固定点数值，哪些是实际有限层网络？ | 新主图与小表；旧 Fig1 可保留核心，Table1 移附录；新增核×轨迹×归一化控制 |
| **§8 Related work, limitations, conclusion：约 0.7 页** | 哪些已知？本文新解释在哪里？有限周期与严格正定核结论怎样限制主张？ | 精准逐项比较 Sander/Peyré 与 Kaczmarz；用具体限制取代笼统“未来工作” |

正文目标应保留排版余量；以上为内容预算、不是实际排版结果。**特别注意：在确定独立新意前，不建议直接拿这份扩稿安排生成一篇宣称“提出新算法”的论文。**

### 建议的 Figure Storyline（最多 3 张主图 + 1 张主表）

1. **Fig.1（问题图）**：状态升维 → 自核改变 → 隐含目标 \(\kappa_ty_t\) 与 \(y_t\) 的区别。右侧可以放原三周期相容性算表，不必塞全部证明。
2. **Fig.2（核心证据）**：以**同一个 affine kernel**，对照三周期 full rank 下 raw 成功、六周期 low rank 下 raw 失败与 source 修复；明确是**周期稳态/固定点**，不是固定深度性能。
3. **Fig.3（保证边界）**：预测残差趋零而真实算子误差收敛于正值；在图中标出历史前两个输入已满秩。共享几何可以通过一幅简洁内嵌结构示意呈现，而不必成为额外独立主图。
4. **主表（claim–evidence）**：kernel、trajectory class、self-kernel、rank/realizability、预测残差、算子恢复、深度说明；所有指标必须采用明确计算对象。

**附录放**：原稿 Prop.1 显式 Q/K/V、Fig1 的 400 行再现协议、Table1 的可复现生成器、所有 Kaczmarz 乘积证明、\(9/7\) 与 \(\pm4/5\) 的有理数计算、PE 双向界、完整周期判据、有限层二项式式子与伪代码。

### 代码和 LaTeX 文件的修改映射

| 当前文件 | 建议工作 |
|---|---|
| `paper/ckd_two_lag_revised.tex` | 迁移 ICML 2027 样式、匿名、插入 AI Disclosure；保留原始可恢复 commit |
| `paper/sections/01_introduction.tex` | 重写科学问题、旧工作缺口和简洁贡献；不要让大量公式占满首页 |
| `paper/sections/02_framework.tex` | 新增“动力学表示 / 隐含目标 / 网络实现”对象层次和四格归一化 |
| `paper/sections/03_main_results.tex` | 依赖顺序重排：失败与相容性 → source 保证 → 共享几何 → 预测 vs 恢复边界 |
| `paper/sections/04_numerical_illustration.tex` | 扩为明确的小规模实验，嵌入同核对照、rank 和有限深度说明 |
| `paper/sections/appendix_core.tex` | 拆为逻辑清楚的证明/实现/复现附录；保留中间失败例与必要条件 |
| `paper/references.bib` | 补 Censor et al.、经典投影、原 CKD、KLA，并核对每条论文级引用 |

## 5. 哪些实验必须补，哪些不值得做？

| 优先级 | 实验/验证 | 验收标准 |
|---|---|---|
| **E0** | 完整 re-run 原稿图和表 | Fig.1 已按 400 行 ×6 列核对；Table1 只按文字重建，保存脚本、环境、逐 prompt 数据、合理容差，不追求跨平台位级相同 |
| **E1（必须）** | **同核** 反例及修复 | 固定 kernel / 轨迹 / 标签 / 初始值；raw、source、可实现性判据与观测残差一一对应 |
| **E2（必须）** | 周期秩与严格正定指数核控制 | 改变特征秩与周期长度，显示 **\(\kappa\) 变化不等于残差必然非零**；区分周期稳态与有限时间 |
| **E3（必须或小规模）** | 残差与算子误差双轨迹 | 同时给 \(\sum\|r_t\|^2/\kappa_t\)、\(\|E_t\|\) 和冻结模型复测旧输入；不要用单一预测曲线声称恢复 |
| **E4（按主张决定）** | 共享几何 \(Q\)-family | 固定 \(d,\tau\)、变化 \(Q\) 与初值，核对能量、自核、预算；不要把 \(Q\) 当成被输入给网络的参数 |
| **E5（附录）** | \(T\times\ell\) 深度检查 | 区分 source-only 与 row-softmax，区分固定点误差和目标预测误差；不借助固定层数外推不可能性 |
| **暂缓** | 无关架构、KRR 排行、噪声、多输出、大模型训练 | 若没有与中心 claim 的直接因果联系，不为“表格更满”而开展 |

已有源码：私有仓库 `experiments/round-03/` 下的 Fig1、Table1、affine 反例与 depth-grid 脚本；旧原始生成器有缺项，因此不得把新生成器输出描述成“当年实验原码的逐位复现”。

## 6. 投稿决策：应该走 Theory 还是 Negative Results？

**截至本文整理日，仍需数学合作者决定。** ICML 2027 正式允许 `Theory`、`Negative Results` 等 contribution type，但后者也要求严谨且重要的负面发现；“找到一个失败例”本身不够。参见 https://icml.cc/Conferences/2027/ContributionTypes 。

- **路径 A / Theory**：须有清楚超出直接先行工作的中央定理；可尝试非周期、变自核、指数核情形的定量失配或算子缺口定理（目前未证）。若没有，不宜包装成多个“全新算法定理”。
- **路径 B / Negative Results**：如果能证明具有广泛意义的失败机制和**有效边界**，尤其清晰划出低秩有限特征与严格正定指数核的界线，且非已有经典不相容线性组的简单重述，可考虑这一贡献类型。
- **路径 C / 缩小论文定位**：若关键结果已由经典 Kaczmarz 直接推出，仍可写成高质量理论技术稿，但需重新评估 ICML 主会的竞争力；不要通过重新包装词语解决 novelty。

**止损标准：** 如果 (i) Censor 等先行工作已经包含周期判据，且 (ii) 非周期指数核上没有新结果，那么应与数学合作者明确讨论是否改变投稿定位，而非继续无边界扩大研究。

## 7. 给数学合作者的审核工作单

- [ ] **S1**：核实 raw 与 source 都是对各自约束的 Kaczmarz 正交投影；原稿 Lemma 1 与其符号对齐。
- [ ] **S2**：审核周期判据 \(Z^\top D_\kappa\Phi_PB^\top=0\)、周期稳态残差公式、strictly-PD 指数核推论及 Censor 1983 归属。
- [ ] **S3**：确认原稿 Thm2 的所有前提、Thm3 的共享族及 \(Q\)-独立预算；两条尺度的预算分别使用。
- [ ] **S4**：确认 Fig.12 AR(2) 满秩但 \(\|E_t\|\to0.4871488\ldots\) 的论证与非锐正下界。
- [ ] **S5**：明确保留哪 1–2 个独立中央结论；如果没有新定理，建议调整贡献类型或论文定位。
- [ ] **S6**：决定是否投入一个短期、可证伪的“非周期指数核定量结果”问题，确定成功条件与停止条件。

签字和意见可写到私有仓库 `research/round-04/` 对应命题文件，**不要求共同作者审阅全部 60+ 条 Agent 台账**。

## 8. 论文匿名与 AI 使用披露（2027 的实质新要求）

ICML 2027 官网确认：**主文 8 页**，附录、参考文献、Impact Statement 单独处理；新的评审流程包含首阶段筛除，并要求选择 Contribution Type。更重要的是，**实质使用生成式 AI 进行数学推导、实验设计、代码生成、文献调研和稿件起草，必须在论文中加入 AI Disclosure Statement**，该声明不计入主文页数；全部正确性、原创性与引用责任由作者承担。

我们的四轮研究明显涉及这些用途，不能仅说“用了语法润色工具”。建议现在就保存：AI 参与了哪些证明/实验/文献工作；哪些由作者独立复核；最终是否由数学合作者确认。政策：https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors 。

**当前代码状态：** `main` 的 LaTeX 非数学标题问题已修，正式数学增补仍在私有研究分支；全量 BibTeX 和 ICML 模板编译尚待最终验收。任何对外发送仍按未投稿保密处理。

---

### 资料索引（不依赖聊天历史）

- 原稿 PDF：`Causal Kernel Descent for Finite-Order Linear Recurrences.pdf`。
- 原始源码私有仓库：`https://github.com/AlexenderSokolov/CKD_paper/tree/main/paper`。
- Round 01：`CKD_R01_RESULTS v2.zip`，重点 `results/A_normalization/`、`results/B_operator_gap/`、`results/C_shared_geometry/`。
- Round 02：`CKD_R02_RESULTS.zip`，重点 `results/B_corollary2_bridge/`、`results/C_budget_scale/`、`results/D_PE_clarification/`。
- Round 03：`CKD_R03_RESULTS.zip`，重点 `results/C_story_and_claims/`、`results/D_experiments/`、`results/B_independent_review/`。
- Round 04：`CKD_R04_RESULTS v2.zip`，重点 `results/T3/`、`results/T1A/`、`results/T1B/`、`results/T1C/`、`results/T2_novelty/`、`results/SIGNOFF_PACKET.md`、`results/OPEN_QUESTIONS.md`。
- 内部独立审查：`CKD_R04_Manager_Audit_2026-11-25.md`。
- 已发布公开文献：
  - Sander–Peyré, ICLR 2025: https://proceedings.iclr.cc/paper_files/paper/2025/hash/d846c59be138a704e800f36e7fcb696a-Abstract-Conference.html
  - Sander et al., ICML 2024: https://proceedings.mlr.press/v235/sander24a.html
  - Haller–Szwarc 2005: https://www.impan.pl/en/publishing-house/journals-and-series/studia-mathematica/all/169/2/90175/kaczmarz-algorithm-in-hilbert-space
  - Censor–Eggermont–Gordon 1983: https://math.haifa.ac.il/yair/numermath1983reprint.pdf
  - Kaczmarz Linear Attention 2026: https://arxiv.org/abs/2605.08587