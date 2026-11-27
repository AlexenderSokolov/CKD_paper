# CKD Round 04 · 总报告

**日期**：2026-11-25 · **性质**：私有未投稿材料的 AI 独立审查，**不是**同行评审，**不是**人类签字。
**状态词**：`proved_independent` = AI 从定义独立重证、待人类签字；`conditional` = 依赖未证前提；`refuted` = 有反例；`unverified` = 未核；`prior_work_overlap` = 与文献直接重合。
**输入**：离线包 `verify_inputs.py` 10/10 PASS；T1A/T1B/T1C/T2/T1REV/T3 全量。未改 `inputs/` 与原稿，未访问 GitHub/Notion。

## 0. 五个问题的直接回答

**Q1 严格证明了什么？** 站得住的是四组初等但完整的命题：(i) 窗口 PE：PE-3 ⇒ ‖Φ‖≤√(1−μ/S_L)≤√(1−μ/(2L²))，反向 PE-5 ⇒ G⪰γ²/(2^L−1)²I（T1-A）；(ii) 周期预算与缺口：Δ=‖W_g(I−P_V)‖²_HS，且在 Q_N→P_{V⊥} 下 Δ=0⇔ran W_g*⊆V（T1-B）；(iii) AR(2) 的 λ=0.487148824…（60 位）与 364/(545√2) 的正确归一化/锐性（T1-C）；(iv) 有限周期判据 h∈ran Ev_P⇔Q_κBᵀ=0、精确残差与无一致下界（T3）。没有一条构成新机制：前三条是 Kaczmarz/投影积的翻译或算例，第四条是线性相容性 + 循环投影的初等结论。

**Q2 哪些已有？** C1 是 `direct_corollary`：源归一化 = 恢复 Kaczmarz 单位回归量假设（H–S p.123；K–M p.75/p.77），P1 Prop 2 p.7 已给 1/κ 步长。C2 实现层 = P1 Thm 1 p.5、Prop 5 p.9、A.8；几何层 = 经典 G-正交伴随矩阵（Tisseur–Meerbergen §3.4 pp.252–253）。C3 是 `known`：E_t=E_{t−1}P_t 即 H–S 式 (1) p.123，预算恒等式即 K–M p.77，二分类即 H–S Thm 1/2。BND = P1 Thm 1 末句 p.5 的逆否 + 幂零。

**Q3 可能创新？** 只有一处**候选**：T3 的有限周期判据——失配不是 κ 变异度的函数，而是 κ 加权矩在特征左零空间上的投影；失败的必要条件是 rank Φ_P<P。由此得负结果：在指数核 K=e^{pᵀGq} 上，任何有限周期（相异点）都有 rank Φ_P=P，故 **raw 周期残差恒为零**；9/7 与 ±4/5 是低秩线性/仿射核（P=3>2、P=6>3）的现象，不是 lifting 的普遍后果。这同时**推翻** T2 §4(3) 的 c(κ)‖B‖² 正下界。优先权未定（判据是经典线性代数；残差公式可能与 Censor et al. 1983 重叠），只能算边界结果。

**Q4 ICML 2027 保留什么？** 不建议 3+1 或 2+1 的"多项贡献"结构。只保留一个叙事、三条明确归属的陈述：①问题——P1 的单位范数假设在 lifting 后不闭合，raw CKD 拟合 κ_t y_t；②两种**已知**修复——source 归一化、G_τ 不变度量；③一条边界——预测一致（甚至 r≡0）不推出算子恢复，附 λ、T3 判据与"指数核失配消失"的负结果。即：**独立定理 0 条，候选 1 条（边界），正文 claim 2 条**。

**Q5 还缺哪个定理？** 缺 **C1 的正向定理**：在论文自己的指数核上、**非周期**轨道、κ_t 变化时，给出目标失配或算子缺口的定量下界（或证明不存在）。T3 已证明周期情形残差恒为零，C1 只能活在非周期轨道；CE-03 给了一个 Δ=0.707… 的算例，但依赖 Q_N→P_{V⊥} 且非定理。没有它，C1 只是"P1 假设不覆盖"的诊断，不足以撑起 ICML 主文。

## 1. T1-A：窗口 PE、乘序与算子恢复

- **T1A-01/02（`proved_independent`）**：PE-3(L,μ) ⇒ ‖Φ‖₂≤√(1−μ/S_L)，且 S_L≤2L² 给出 √(1−μ/(2L²))；望远镜 δ=Σd_s²，乘序与 E_{t+L−1}=E_{t−1}Φᵀ 核对。
- **T1A-04/06（`proved_independent`）**：PE-5(L,γ) ⇒ G⪰γ²/(2^L−1)²I；与 PE-3 定性等价（同 L、常数不对称）。
- **T1A-07/08/09/05/10（`proved_independent`）**：PE-3⇒PE-2、PE-2⇏PE-3、PE 非恢复之必要；L<m 时两条件不可能；G=ATTᵀAᵀ、I−ΦᵀΦ=AAᵀ。
- **T1A-11（`conditional`）**：P6 若 ‖T⁻¹‖≤2 则 μ≥γ/4；引理 T 一般 m 未证，不进签字清单。**T1A-12（`corrected`）**：AR 条件 (b) 补 p_t≠0。

两向都真，但反向常数 γ²/4^L 指数保守，**不得**写成"至多差一个与 L 无关的常数"。等价成立但**优先权未查**（T2 §3(c) `unverified`）；原稿无 PE 命题。

## 2. T1-B：周期缺口、判据与秩

预算恒等式 Δ=‖W_g‖²−Σ‖r_t‖²/κ_t（无条件）与 Δ=0 ⇔ W_N→W_g（T1B-2，`proved_independent`）。从头周期、P 最小、核严格正定时：‖Q_N−P_{V⊥}‖≤ρ^{⌊N/P⌋}，W_N→W_gP_V，Δ=‖W_g(I−P_V)‖²（T1B-3）。在 Q_N→P_{V⊥} 下 Δ=0 ⇔ ran(W_g*)⊆V ⇔ V⊥⊆ker W_g（T1B-4，`conditional`）；Δ≥(1−c²)‖W_g‖²，c<1 ⇔ V∩H_1={0}（T1B-5）。指数核有限相异点 ⇒ V∩H_1={0}，二次曲面判据覆盖全部伴随轨道（T1B-6/7）。无条件版本被 CE-03/CE-04 **`refuted`**。

**更正**：L-4 原文 ker(I−P₁)=span{ν₁} **实为 ν₁^⊥**；结论 ρ<1 仍真，修法即 H–S p.124。**命题 6.1 降级**：必要方向只比较范数，缺弱收敛 Q_N*w_k⇀P_{V⊥}w_k，故只写充分方向。预算恒等式=K–M p.77；判据=H–S Thm 1 p.126；T1B-5/6/7 为初等增量。

## 3. T1-C：λ、364/(545√2) 与有限深度

T1C-1：x_t=47/40−(7/8)5^{−t}，κ 单调，det[p₁p₂]=329/500。T1C-2：λ 存在 >0，B_t≤λ≤‖E_t‖，误差≤11.4·25^{−t}，60 位夹逼逐位相同。T1C-3/4：B₁=364/(545√2)，对 |E_tw| 锐（t=1 取等）、对 ‖E_t‖ 不锐；E_t∈R^{1×2}，E_t→λwᵀ；旧"对范数锐"表述 `refuted`。T1C-5：族内 [v^{(ℓ)}−v*]_t=(−1)^{ℓ+1}a·C(t−2,ℓ)（常值轨道、η=1、v⁰=0、L≡1）。T1C-6 降 **`conditional`**：分离依赖 t↔ŷ_t 读出对齐。

三处必改已落地：T1C-6 降级（C-03）；命题 2.6 改用**更新前** r_t→0 与 Σr_t²/κ_t=‖E₀‖²−λ²（C-04），删除"更新后 W_tp_t=y_t"的同义反复；记号改 B_t/B̃_t。**命名**：原稿无 "Fig.12"（唯一图 `fig:normalization`），spec 指 R02 的 `fig_operator_gap`。**不得写**"λ 是超越数"。

## 4. T2：先行工作与 novelty

6 篇全文 + 1 篇勘误逐页对照（15×14 矩阵），T1REV 抽查 7 处，4 项指定抽查全过。标签：C1 `direct_corollary`、C2 `direct_corollary`（相对 P2 为 `conditional_extension`）、C3 `known`、BND `direct_corollary`。
**本版已改两处**：①**不实引文**——旧稿引 P1 p.8 "this does not necessarily imply the strong convergence…"，该句不能按逐字引用；改为 p.8 可核原句（"…no guarantee that (W_t−W)φ(x) converges to 0 for arbitrary x"）与 p.7 "a stronger result"，`C3 = known` 不变（由 W3 Thm 1 p.126 支撑）；②**页码**——K–M 的 f_k(e_k)=1 在 p.75/p.77，不在 p.76，CSV/verdict/note/bib 同步更正。裁决措辞改为"**独立定理 0 条 + 1 条候选（T3）**"，不保留 3+1。

## 5. T3：有限周期目标失配（P0 通过后启动）

T3-1：h∈ran Ev_P ⇔ Q_κBᵀ=0（Q_κ=ZᵀD_κΦ_P），`proved_independent`；T3-2：稳态 r=Z M_N⁻¹Zᵀh，M_N=Zᵀ(D+L)Z，r=0 ⇔ h∈ran Ev_P；T3-3：dist_F/σ_max(M_N)≤‖r‖_F≤dist_F/σ_min(M_N)；T3-5：不存在 c>0 使一切失配实例 sup_t‖r_t‖≥c‖h‖_∞；T3-7：κ 常数 ⇒ r≡0。T3-4：T2 §4(3) 的 c(κ)‖B‖² **`refuted`**（例 A′：P=3，κ=(6,14,11)，B=(0,1,−1)，r≡0）。
同仿射核 1+pᵀq：9/7 轨道 P=3、rank=3，**残差 0**；±4/5 轨道 P=6、rank=3<6，残差精确交替 ±4/5。故 9/7 的失配来自"齐次线性核秩 2"，不是 κ 变化。T3 不支撑一般失配定理，反而**限制** C1——这是本轮最重要的科学结论。

## 6. CLAIM_DECISION 摘要

`CLAIM_DECISION.csv` 39 行：`keep` 25、`downgrade` 10、`cut` 4；状态 `proved_independent` 25、`conditional` 5、`refuted` 3、`prior_work_overlap` 6。

## 7. 失败、未完成与不得声称

1. **T2 §4(3) 已被推翻**：不存在只依赖 maxκ/minκ 与 cond G 的正下界。
2. **P6** 仍 `conditional`；**命题 6.1 的"仅当"** 缺弱收敛；**T1C-6** 依赖读出对齐——三项都不进定理位。
3. **C1 正向定理不存在**；指数核周期情形失配为 0。
4. **优先权未冻结**：投影积文献、Censor et al. 1983、Gohberg 2005 均未读。
5. Table 1 的 1e−16 复现不在本轮范围。
6. 所有 `proved_independent` 都是 **AI 审查**，未经人类签字。

## 8. 证明与证据索引

- **T1-A / T1-B / T1-C**：各自的 `statement.md`、`proof.md`、`counterexamples.py`（T1-B 5/5、T1-C 13/13）、`T1A/checks.py`(74/74)、`ERRATA.md`。
- **第二审**：`T1REV/review_matrix.csv`(46)、`P0_VERDICT.md`、`independent_review.md`、`citation_spotcheck.md`、`checks.py`(28/28)。
- **T2 / T3**：`T2_novelty/`（verdict、matrix、notes/W0–W7、CORRECTIONS）；`T3/`（report、statement、proof、STOP、checks 14/14、CE 13/13）。
- **签字/未决/候选/打包**：`SIGNOFF_PACKET.md`、`OPEN_QUESTIONS.md`、`paper_candidate.tex`、`PACKAGING.md`。

**本轮实跑（退出码 0）**：T1A 74/74 PASS；T1B CE 5/5；T1C CE 13/13 CONFIRMED；T1REV 28/28；T3 checks 14/14、CE 13/13。浮点只作 sanity，全称效力来自各 `proof.md` 的解析论证。
