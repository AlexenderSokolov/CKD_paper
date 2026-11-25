# Round 04 · 精确研究任务（DeepSeek 离线执行）

## 0. 本轮目标与分工

**你只负责理论研究和独立资料审计。** GitHub、原始论文 LaTeX、正式图表和排版由 ChatGPT 维护。原稿、R01–R03 都是只读输入。当前不扩张到其他模型架构，不做大规模训练。

本轮必须输出：从 Round03 的 `C1/C2/C3 + BND` 中，哪些可以给数学合作者签字？哪些确切属于已有成果？是否存在一个真正值得强化的、被证明而非口号式的新机制？

### 交付分类
每条 claim 附加：`claimed_status`、`independent_verdict`、`needed_assumptions`、`proof_path`、`counterexample_path`、`prior_work_status`、`paper_location`、`next_gate`。
只允许：`proved_independent`, `conditional`, `refuted`, `unverified`, `prior_work_overlap`, `out_of_scope`。即使 proved_independent 也只是 AI 独立审查，仍需人类数学合作者最终签字。

## T1（P0）— 三个关键证明的独立审查与更正

### T1-A. 窗口 PE ↔ 投影块压缩
从定义出发，令 `u_t∈R^m` 为单位向量，`P_t=I-u_tu_t^T`，`G_{t,L}=Σ_{s=t}^{t+L−1}u_su_s^T`，`Φ(t,L)=P_{t+L−1}...P_t`。

1. 独立证明 `G_{t,L}⪰μI ⇒ ||Φ(t,L)||₂≤sqrt(1−μ/(4L²))`，校准矩阵乘序；注意误差 `E_{t+L−1}=E_{t−1}Φ(t,L)^T`。
2. 独立证明或反驳新候选 `||Φ(t,L)||≤1−γ ⇒ G_{t,L}⪰γ²/(2^L−1)² I`。不能复制 R03 证明当作独立证明；至少给出第二种推导或清晰逐步验证其每个不等式。
3. 精确区分 PE-2（长期平均 Gram）、PE-3（一致窗口 Gram）、PE-5（一致窗口乘积压缩）。若 PE-3 ⇔ PE-5 成立，要写成“固定 L、存在正常数”的定性等价及其不对称常数，并核对已有投影乘积文献是否早就证明了它。
4. 说明这个抽象 `u_t` 结果要用于二阶 AR/pair-state 还需什么可实现或激励条件。不得由抽象向量例子虚构一个 AR 系统。

**验收**：正式陈述、完整证明、命题对照、符号/有理数最小检查、2D 和 m≥3 压力测试；无误才标 `proved_independent`，准备签字清单。若旧界更强/更弱，必须明确。

### T1-B. 周期轨道与预算缺口判据
考虑 `K_G(p,q)=exp(p^T G_τ q)` 的 RKHS，真实 `W_g` 仅作用于 degree-one 特征块、`W_g=B_Q R^{-1}`，有限周期轨道特征张成 `V=span{φ(p_t)}`。

1. 独立证明 `Δ_bud = ||W_g(I−P_V)||²_HS` 及 `Δ=0 ⇔ ran(W_g*)⊆V`。
2. 不可再次用“rank d 所以 `W_g:R^{2d}→R^d` 单射”推导。应明确说明正确的秩、值域、核与 adjoint range。
3. 单独证明有限集合的非零核指数特征线性组合不能落在 degree-one sector（若存在零/重复点，先合并再判断）；检查 `V∩H_1={0}` 的充分条件，不能将周期证明延伸到非周期/稠密轨道。
4. 精确区分“轨迹内一步预测一致”与“整个 RKHS 上的 HS 算子恢复”，并指出最接近的经典 Kaczmarz 理论结果。

**验收**：独立 proof、关键算子维度表、最小对照例和 `verified vs classical` 归属。若证明中发现零特征等边界，必须降级条件。

### T1-C. Fig.12 与有限深度边界
- 独立审查 `x_t=47/40−(7/8)5^{−t}`，`r_t→0`、`||E_t||→λ≈0.487148824...>0` 的严格理由；不能把 400 步数字当成极限证明。
- 只采用一个归一化的方向基，消除 `364/(545√2)` 下界来源中的重复除 `sqrt2`；对 `E_t` 行向量维度严格检查。
- 检查真实共享几何族常值输入下 `(−1)^{ell+1}a·binom(T−2,ell)` 的合法 `ell,T` 范围；明确它只否定**精确固定点终止**，不否定有限深度预测一致性。

**验收**：最多 3 页精确 theorem certificate + 完整附录，符号、数字、索引一致。

## T2（P0）— 直接先行工作差分 / Novelty Gate

只研究本论文：C1 目标失配/归一化，C2 二阶共同几何/固定权重网络族，C3 预测一致与算子恢复分离，BND 深度边界。

公共材料优先读：
- Sander & Peyré, ICLR 2025，*Towards Understanding the Universality of Transformers for Next-Token Prediction*；
- Sander et al., ICML 2024，*How Do Transformers Perform In-Context Autoregressive Learning?*；
- Haller & Szwarc, Studia Math. 2005，*Kaczmarz Algorithm in Hilbert Space*；
- Kwapień & Mycielski 2001, Kaczmarz 有效性；
- 古典周期线性代数/companion isometry 与二阶不变二次型；
- Kaczmarz 1937、Zou/Ren/Liu 2026（仅作为归一化已有事实）。

特别任务：确认已有 CKD 定理是否已经覆盖状态 lifting 后的整个逻辑链；`G_τ` 对所有 Q 的共享度量是否经典已知；`PE-5 ⇔ PE-3` 是否属于一般投影积理论的直接结果；`C3` 是否只是 2005 projection 能量恒等式和有效序列判据的特例。

每条文献需**精确页码、定理/命题编号、完整假设、原结论、与本稿差别、来源 URL/DOI、读到的深度**。缺来源或只读摘要，明确 `unverified`。

交付 `results/T2_novelty/PRIOR_ART_MATRIX.csv` 和 `PRIORITY_VERDICT.md`：
- 对 C1/C2/C3/BND 各给 `known/direct_corollary/conditional_extension/potential_increment/unverified`；
- 每项至少一个 likely-reject 评语与最小修补行动；
- 提出**一个**最有希望提升 novelty 的严肃数学命题，不要给出十条泛泛 idea；
- 根据查证给研究经理一个明确结论：保留 3+1，还是把 C3/BND 降成边界、只留 1–2 个独立贡献？

**隐私**：不得把原始论文内容、draft proof、私有代码放入公共搜索引擎查询或发布。只搜索公开通用概念/题录。

## T3（P1，仅在 T1 和 T2 完成后）— 一般目标失配判据

聚焦一个问题：在**有限周期轨迹和固定特征核**下，给定 `κ_i`、线性可实现 `y_i=Bφ(p_i)`，raw CKD 形成缩放目标 `h_i=κ_i y_i`。

尝试给出 `h∈ran(Φ)` 的充要性或可验证充分/必要条件，以及当 `h` 不可表示时 fixed-point 残差无法沿周期趋零的**明确下界**。精确说明矩阵秩、周期顺序、步长/对角、稳态周期是否唯一。

用原稿的齐次线性 `9/7` 和同一仿射核 `±4/5` 两例验证或反驳。若不存在有意义的一般定理，构造反例并如实停止；不能事后修改问题使结论总是真的。

**目标**：可能把 C1 从“已知归一化 + 两个例子”升为“一般失配机制及可证伪边界”。这是候选研究方向，未承诺能证明或具有优先权。

## T4（P1）— 可交数学合作者的精简审查文件

交付 `SIGNOFF_PACKET.md`：只选通过数学审查的最多 **4** 个命题/边界；每个附一页证明思路、要核对的关键引理、确切假设、与原稿 label 的对应及 prior-art 风险。
另外交付 
- `ROUND_04_REPORT.md`（不超过 5 页的简明结论 + 完整证明索引），
- `CLAIM_DECISION.csv`（逐条判定），
- `OPEN_QUESTIONS.md`（阻塞），
- `paper_candidate.tex`（独立候选，不修改原稿）。

## 研究质量门禁

- 原始 zip 全部只读，不创建公有 repo、不访问 GitHub/Notion。
- 每个证明需要解析论证、与定理假设一致的检查、反例或边界；日志可重跑。随机浮点检查只作 sanity，不是证明。
- 与既有文献直接重合就标 `prior_work_overlap`，不要为了投稿添加 claim 数量。
- 不再追逐 Table 1 的 1e−16 跨机器逐位一致，也不在本轮处理 `λ` 初等闭式、噪声、多输出、其他模型架构。
- 最后在包根运行 `python pack_results.py`。若 P0 有反例/阻塞，照实交付 P0，停止 P1；不强行宣称全部完成。