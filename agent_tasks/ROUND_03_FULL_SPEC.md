# CKD Round 03 — 严格验收、核心主张冻结、最小实验证据

> 2026-11-25 | 未投稿私有论文，目标 ICML 2027 | DeepSeek **离线执行** | 本地 Agent 不需要 GitHub、不需要 Notion。**工作核心从“增加命题数量”转向“纠正已发现的错误、完成核心证据闭环”。**

## 0. 首先核验并阅读材料

从根目录运行 `python verify_inputs.py`，仅核验输入，不修改 `sources/`。依次阅读：

1. `README_START_HERE.md` 和 `context/INDEPENDENT_AUDIT.md`，尤其 F3-01—05；
2. 解压 `sources/CKD_R02_RESULTS.zip`，读 `results/ROUND_02_REPORT.md`、`04_INDEPENDENT_REVIEW/REVIEW_REPORT.md`、`D_PE_clarification/proof.md`、`E_paper_integration/paper_candidates.tex`、`status_ledger.csv`；
3. 解压 `sources/CKD_R01_RESULTS_v2.zip`，读 `results/B_operator_gap/proof.md` 和原验证脚本；
4. 解压 `sources/CKD_Round01_Input_v2.zip`，读 `paper/` 原始 LaTeX、`context/CLAIM_MAP.md`、旧 Fig.12 材料；
5. 运行 `python checks/independent_counterchecks.py` 作为独立可复算诊断的起点。**不得盲信该脚本结论**，要重推并反查命题条件。

**本轮 P0 任务必须全部完成；P1 只在 P0 稳定后执行。若某个候选为假，必须正式撤回，不能继续为其寻找宽泛的“证明”。**

## 1. Task A（P0）— 严格修补 Round 02 新发现的五处问题

### A1. PE-2 对无限重排的量词

对 `paper_candidates.tex` 的 Theorem 4.1(f)、`claim_evidence_table.md` D6-23 逐字审计。证明任意固定 `T` 内重排保持 `S_T`；构造两个由无限多 `e1` 和无限多 `e2` 组成的同一可数多重集，它们的长期比例不同（交替 vs 二次幂位置），解释为什么“无限重排”不保 PE-2。给出可以保留的精确定理（有限前缀重排，或有控制的有限支撑变动），**并单独审查“顺序决定算子恢复”在无限序列上是否有真正反例**：不能用有限 `T` 的乘积大小差证明两个无限序列的恢复极限不同。

### A2. Condition-number 推论

检查统一窗口 PE 收缩式 `q(μ)=√(1−μ/(4L²))` 及文中条件数上界 `q≤√(1−1/(4m cond(G)L))`。严谨指出 `μ` 是允许选择的下界，不能直接替代真实最小特征值。验证 `L=m=2`、`G=I`、`μ=10⁻⁶`。能保留的界需写清窗口逐次最优 `μ_t`、全局最小 `μ_*` 或 `sup_t cond(G_t)`；**不允许用新记号掩盖常数方向错误**。

### A3. 预算缺口周期判据与秩

核验 `Proposition 5.4` 与 Appendix A.4 的：`Δ=||W_g(I−P_V)||²`（周期轨道部分）及附加句“Δ=0 当且仅当 degree-one sector ⊂ V”。注意 `W_g=B_QR^{-1}:R^{2d}→R^d`，`rank B_Q=d`，无法在整个 2d 维 degree-one 扇区上单射。给出正确一般条件 `ran(W_g^*)⊂ V`，并检查伴随/指数核族的特殊性是否真的让更强的版本成立。必须区分“证明步骤错误”和“最终陈述真的有反例”；不能未经构造就在特殊族上宣称整体 false。

### A4. R01-B 的算子极限维度

`claims.py` D6-57 写 `E_t→λ w w^T`，而 `paper_candidates.tex` 写 `E_t→λ w^T`。确认 `E_t∈R^{1×2}`，统一 Claim 表、代码与论文片段，核对下界常数中间的 `√2`，保持 `9/7` 与 `0.487...` 两个不同对象的区分。

### A5. 固定深度必要性：对真实 AR 轨迹证明而非任意向量

检查 `Proposition 6.3` 原证明选择任意 `v^0`，但 `Corollary 2` 使用 `v^0=0` 与受限 AR(2) 目标。独立形式化具体反例：`d=1,Q=I, |τ|<1, x_t=a=1/√(2(1+τ))`，`Gτ`-unit pair `p_t=(a,a)`，指数 source-only 核的 `L` 是下三角全 1；真实目标 `y_t=a`。从 `v^0=0` 出发，证明对每个固定层数 `ℓ≥1` 和 `T=ℓ+2` 最末预测误差绝对值为 `a`，并推广为 `a·binom(T−2,ℓ)`（在适用索引范围内）。这里所有预处理与标签必须满足原稿的因果规定。该反例针对“**精确达到固定点**”；如果要声称“任何固定层数预测都不一致”，需要另独立证明并说明该例是否支持。

**交付**：`results/A_proof_repairs/{statement.md,proof.md,counterexamples.py,results.json,limitations.md,patch_suggestions.tex}`；每个 A1–A5 有独立 verdict，不能合成一个 PASS。

## 2. Task B（P0）— 将缺第二审查的成果真正审清

这是**独立审稿任务**。审阅者不可以沿用第一证明者的推导，只使用命题与假设尝试从定义独立重建，然后逐段对照。

**B1. R01-B：算子不恢复**：复审 `x_t=47/40−(7/8)5^{-t}` 的投影递推、残差衰减、无穷乘积、严格下界、完整行向量极限及参数族边界；**特别注意 R01 的 `B_1` 错一个 `√2` 与 D6-57 的维度问题**。

**B2. Round 02 Task D：PE3 窗口界**：独立证明并检查 `||P_{t+L−1}...P_t||≤sqrt(1−μ/(4L²))` 的索引、乘积顺序、Norm 取法、假设 `u_t` 单位；检查 2D 角度覆盖、长驻留块反例、每窗 full-rank 不充分；不要自动接受 PE5 ⇔ PE3 之类未证命题。

**B3. Evidence review**：至少对每个“可进正文”的 B1/B2 结果提供：证明准确性（accepted/corrected/rejected/conditional）、最小反例、可追溯源路径、短的审查意见。对没有独立复查的结果保留 not-reviewed，不因为整体脚本全绿升级。

**交付**：`results/B_independent_review/{review_matrix.csv,independent_proofs.md,checks.py,results.json,limitations.md}`。

## 3. Task C（P0）— 论文 main claim 冻结与定理依赖修正

**目标不是把 20 页候选稿全部塞进八页论文，而是产生 4 个以内的主结论。**

列出原稿主线并明确：
- 核函数 K（齐次线性 / 仿射 / 度量指数）与 source/row 处理；
- 固定点误差 vs 有限深度误差 vs 算子恢复；
- 二阶 companion 几何 Theorem 3 及同族的公共范围；
- prepared-token / source-only unnormalized heads / n=T 对 Corollary 2 的限制；
- Fig.1 (9/7) 与 Fig.12 (0.487...) 的独立轨迹及作用。

写一个 8 页 ICML 风格**目录/贡献草案**（不是完整重写），最多 3 个 main claims + 1 个严格 boundary proposition。每个 claim 必须有 1 句 novelty 风险提示、先行工作标签和理论/实验地址。把 A1–A5 导致的 `status_ledger` 变更形成独立修订表；禁止静默改动历史已签字的 60 条台账。

**交付**：`results/C_story_and_claims/{central_idea.md,claim_gate.csv,manuscript_outline.md,figure_plan.md,required_edits.tex,limitations.md}`。

## 4. Task D（P1）— 最小实验闭环，先重现再扩展

### D0. 原稿一致性

使用原始两份 CSV 与 Appendix A.4 提供的设置，独立生成 Fig.1 的 400 位置残差曲线以及 Table 1 的统计。Table1 需严格按原文 `d=4`、`τ={.2,.4,.7}`、每组 16 个随机 Q、seed=20260919、200 轨迹位置、前缀12、η=.25 八层，以及源归一化指数头、行 softmax 的匹配 BOS 说明来复现。Python/NumPy 不同版本或 QR 正号规范引起的误差必须标明；无法逐位一致时给出合理误差范围、脚本和受限声明；不要捏造逐位复现。

### D1. 同核机制检查（重要）

原稿 `9/7` 例使用齐次线性核，Corollary 1 用 affine 核，Corollary 2 用指数核。为增强同核证据，独立验证并尝试给出**仿射核** `K(p,q)=1+p^T q` 下的有界 AR(2) raw 不一致例：候选 `x_{t+1}=x_t−x_{t−1}`（周期六），raw 残差周期可以是 `±4/5`，source-normalized 收敛。**这是待核查候选，不要默认正确；必须给出精确周期稳态证明并检查固定层数和无限上下文区别。**

### D2. 尽量少而有力的新实验

- `T×ℓ` 误差网格，分开 unnormalized source-only 与 row-softmax；单独报告 fixed-point 与有限层误差。
- 固定点恢复与算子恢复：旧 Fig.12 的冻结查询/全历史满秩对照。
- 共享 `Gτ` 族：相同 `τ` 不同 Q 的构造数值检查（不把只验证定理恒等式写成模型性能）。

**交付**：`results/D_experiments/{reproduce_fig1.py,reproduce_table1.py,matched_affine_counterexample.py,finite_depth_grid.py,outputs/,PROTOCOL.md,RESULTS.md}`。先做 D0 与 D1，D2 可条件性完成。**无新神经网络训练、无 noisy VAR/SOTA 大网格**。

## 5. Task E（P1）— 创新性审计，不允许“首次”臆断

只沿当前论文主线，至少对以下公开先行工作做逐项对照：

- Sander & Peyré, ICLR 2025, *Towards Understanding the Universality of Transformers for Next-Token Prediction*, https://proceedings.iclr.cc/paper_files/paper/2025/hash/d846c59be138a704e800f36e7fcb696a-Abstract-Conference.html
- Sander et al., ICML 2024, *How do Transformers Perform In-Context Autoregressive Learning?*, https://proceedings.mlr.press/v235/sander24a.html
- Haller & Szwarc, 2005, *Kaczmarz algorithm in Hilbert space*, https://www.impan.pl/en/publishing-house/journals-and-series/studia-mathematica/all/169/2/90175/kaczmarz-algorithm-in-hilbert-space
- Zou et al., 2026, *Kaczmarz Linear Attention*, https://arxiv.org/abs/2605.08587

比较：有界二阶 raw 失败机制、source-normalized 恢复、两头真实 softmax 实现 vs unnormalized exp、共享预指定 `Gτ` 族、Fig.12 量化机制、有限深度 exactness。输出每项“前作已有/直接推论/条件下区别/需继续检索”。**只有读过全文才能宣称某细节没有被覆盖**；缺网络则标“未审查”，不得凭题录编造全文引用。不可外传未公开稿件；公开检索只用通用术语和已发表研究。

**交付**：`results/E_novelty_audit/{related_work_matrix.md,priority_notes.md,bibliography.bib,limitations.md}`。

## 6. 总报告与产物

每项文件用 `proved`、`corrected`、`refuted`、`conditional`、`not-reviewed` 标明状态。可实现程度必须区分 `exact_prepared_tokens`、`analytic_fixed_point`、`finite_depth_output`、`trained_model`。

最终生成：
- `results/ROUND_03_REPORT.md`：**第一段只说实际完成了什么 / 哪些核心结果暂不能用**；一页管理摘要；随后每任务展开。
- `results/CLAIM_STATUS_DIFF.csv`：R02 60 条记录中本轮改动的条目和理由，不覆盖原台账。
- `results/NEXT_TASKS.md`：未完成问题与下一步优先级。
- 含所有证明、反例、脚本、输出与失败记录的 `CKD_R03_RESULTS.zip`，由 `python pack_results.py` 生成。

## 7. 研究经理验收原则

1. **P0 失败也必须报告，不能用报告数量代替科学结论。**
2. 本轮已知为假的句子不能标 `proved`，不得把未审查的定理当创新点。
3. 不得修改 `sources/`、原始 `paper/`、旧报告或数据；新公式写入 `results/`。
4. 对论文的修改是候选 patch，不要直接覆盖主稿。不要访问/推送 GitHub。
5. 保留 exact arithmetic 与 FP64 区别；深度 T 的多次迭代可能数值病态，不得以大 T 的浮点误差直接判断无穷收敛。
6. 若算力与时间有限，优先完成 A、B、C，D、E 提供真实进度与未完成项，不得伪报完成。