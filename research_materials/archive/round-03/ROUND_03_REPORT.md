# CKD Round 03 总报告 —— 严格验收、核心主张冻结、最小证据闭环

> 日期：2026-11-25（R03.1 可审计性补丁同日）｜ 未投稿私有材料 ｜ 目标 ICML 2027
> 本报告只汇总 Task A–E 的**既有交付**，不重新推导、不抬高任何状态。
> **R03.1 补丁**（§9.4）只做一件事：把 D1/D2 原件纳入包内并按各自接口实跑，删除
> "原件未随包 / 仅重建"的旧说法；**不改任何数学结论，不改 `CLAIM_STATUS_DIFF.csv` 的任何状态**。
> A1–A5 与 B1–B2 的最终裁决以 A、B 的交付为准；C 的「3+1」与 D、E 的结论以各自交付为准。
> 未修改 `paper/` 与 `sources/`，未访问 GitHub / Notion，未上传任何未发表材料。

---

## 0. 首段：本轮实际完成了什么 / 哪些核心结果暂时不能用

**实际完成**：五项 R02 数学问题的独立裁决（A1 corrected、A2 末句 refuted、A3 corrected、
A4 corrected、A5 corrected），两篇从未二次复核的结果的独立重建（B1 R01-B 算子不恢复、
B2 R02-D 的 PE-3 窗口界），论文主张压缩为 **3 条 main + 1 条 boundary** 与一套 8 页骨架，
原稿 Fig.1 的**逐位复现**与 Table 1 的**受限重建**，同核仿射反例的精确证明，
以及四篇先行工作的逐篇定位。所有脚本在无 `paper/` 的干净目录下可复跑（见 §9）。

**暂时不能用的核心结果**（必须在进入论文前解决或降级）：

1. **A2 的条件数上界**（`q≤(1−1/(4m·cond(G)L))^{1/2}`）**已正式撤回**：方向错误，反例精确。
   只有主界 `q(μ)=√(1−μ/(4L²))` 可用。
2. **A3 的原判据**（`Δ=0 ⇔ degree-one sector⊂V`）**不能作为判据**：证明步骤错误、一般陈述为假；
   正确判据是 `ran(W_g*)⊆V`，且伴随族周期轨道上两边恒假。
3. **A5 的结论为真但原证明无效**：量词缺口已用真实族反例补上；该反例**只否定「精确到达固定点」**，
   **不支持**「任何固定层数预测都不一致」。
4. **B2 的 PE-5⇒PE-3 是 B 的新证明，未经第三方或数学合作者签字**：只能记为「新证明/待签字」，
   **不能写成已定稿 `proved`**，更不能写「等价」。
5. **Table 1 的 15 格中 11 格无法逐位复现**：原生成脚本与逐 prompt 数据缺失，只能声明「同阶重建」。
6. **C2 与 C3 的 novelty 风险判为「高」**：四篇先行工作恰好压在两条 claim 的骨架位置上。

---

## 1. 一页管理摘要

### 1.1 总体判定

> **Round 03 达标（有保留）**：P0（A/B/C）五处已知错误全部得到独立裁决，其中一处整句撤回
> （A2 末句）、三处改写并给出正确判据（A1/A3/A4）、一处补上量词（A5）；两篇缺第二审的成果完成
> 独立重建，并新证一条（PE-5⇒PE-3，待签字）。P1（D/E）完成到「可发表的最低证据配置」，
> 但 Table 1 只到重建、文献只读四篇，均如实降级。论文**尚未**达到投稿状态：C2/C3 的
> 优先权未排查，PE-5⇒PE-3 未签字，Table 1 生成程序缺失。

### 1.2 五任务结论一览

| 任务 | 交付 | 结论 | 状态词 |
|---|---|---|---|
| **A** 五处纠错 | statement / proof / counterexamples / results.json / limitations / patch_suggestions | A1 corrected；A2 末句 refuted、主界 proved；A3 corrected；A4 corrected；A5 corrected | proved / corrected / refuted |
| **B** 独立第二审 | review_matrix（62 行）/ independent_proofs / checks / results.json / limitations | B1 主链 accepted，三处 corrected/conditional；B2 主定理 accepted，(0.1) 缺转置，PE-5⇒PE-3 新证 | accepted / corrected / rejected / conditional / not-reviewed |
| **C** 主张冻结 | central_idea / claim_gate / outline / figure_plan / required_edits / limitations | 3 main（C1/C2/C3）+ 1 boundary（BND），8 页骨架冻结 | proved（C3 按三处 corrected 写） |
| **D** 最小实验 | 4 脚本 + outputs + PROTOCOL + RESULTS | Fig.1 逐位；Table 1 重建（11/15 非逐位）；仿射 ±4/5 精确；T×ℓ 网格完成 | 逐位 / 重建 / 精确 / 数值 |
| **E** 创新性 | related_work_matrix / priority_notes / bibliography / limitations | 4 篇全文定位；C2、C3 novelty 风险 = 高；不做优先权断言 | 前作已有 / 直接推论 / 条件下区别 / 需继续检索 |

### 1.3 关键数字（均可在对应交付中复核）

- A2 反例：`m=L=2, G=I, μ=1e−6` → `q(μ)=0.99999996875 > 0.9682458366`；精确差 `999999/16000000`。
- A5 误差公式：`[v^(ℓ)−v*]_T = (−1)^{ℓ+1} a·C(T−2,ℓ)`，`T=ℓ+2` 时 `|误差|=a`；`T=2..14, ℓ=0..T` 共 **117/117** 精确匹配。
- B1：`λ=0.4871488244649378679…`，`E_t→λwᵀ=(0.3444662372…,−0.3444662372…)`（1×2 行向量）。
- Fig.1：400 行 × 6 列**全部逐位相等**（max|diff|=0）。
- Table 1：15 格中 **4 格逐位**（projection×3、head@τ=.2），**11 格非逐位**（相对差 1.7%–155%，绝对差 ≤1.1e−14）。
- 仿射核：raw 固定点残差精确 `±4/5`，六步压缩映射 `‖M‖∞=359/972<1`。
- `CKD_R03_RESULTS.zip`：见 §9 的 SHA-256 与文件数。

---

## 2. 三层证据与五种状态（全文口径）

**三层证据**（每份交付都按此分级，浮点不冒充证明）：

| 层 | 含义 | 本轮例子 |
|---|---|---|
| **L1 解析证明** | 对所述对象成立的全称/特称命题，可逐步复核 | A1-1/A1-3、A2-1/A2-2、A3-2/A3-3、A4-1、A5-2；B1 主链；B2 引理 2.2、T1、PE-5⇒PE-3 |
| **L2 精确算术** | 有限矩阵/有理数恒等式，可逐项复算但不是全称 | A2 反例、A3 抽象反例、A5 的 `Fraction` 表；D 的 `‖M‖∞=359/972`、117/117 |
| **L3 浮点数值** | 一致性 / 量级检查，**永不作证明** | Fig.1 的 400×6 对照、Table 1、λ 的 60 位迭代、B2 的随机窗口压力测试 |

**五种状态**（严格区分，不混用）：

- `proved` —— 有 L1 证明且假设写全。
- `conditional` —— 结论在附加假设（如 `sup_t cond<∞`、`L=L(T)`）下成立。
- `refuted` —— 原句为假，已给反例。
- `unverified` —— 只有数值、或根本未复核。
- `not-reviewed` —— 本轮明确没有独立复查（**不因整体脚本全绿而升级**）。

补充标记：`corrected`（原句部分真、部分假，已改写）、`proved_pending_signoff`（新证明但未经第三方签字）。
可实现度另分：`exact_prepared_tokens / analytic_fixed_point / finite_depth_output / trained_model`——
本稿的全部结论都不落在 `trained_model`。

---

## 3. Task A —— 五项逐条裁决

总交付：`A_proof_repairs/{statement.md, proof.md, counterexamples.py, results.json, limitations.md, patch_suggestions.tex}`。
**五项各自独立裁决，未合成单一 PASS。**

| 项 | 对象 | 裁决 | 保留 | 撤回/改写 |
|---|---|---|---|---|
| **A1** | Thm 4.1(f) `thm:r02-pe-separations` / D6-23 | **corrected** | 固定 T 内重排保持 `S_T`；PE-1 对整条序列排列不变；PE-2 在**有限支撑**排列下不变 | 「PE-2 对**无限**排列不变」为假；「两序有相同 `S_T`」只在固定 T 成立；有限 2N 项乘积差不能证明无限序列恢复极限不同 |
| **A2** | Thm 4.2 `thm:r02-pe-suffices` 末句 | **refuted**（末句）／主界 **proved** | `q(μ)=√(1−μ/(4L²))`、eq.(10) 完整重证 | 条件数上界整句撤回；`μ` 只是允许的下界，不能替代真实 `λ_min` |
| **A3** | Prop 5.4 `prop:r02-gap` 末句 + App. A.4 | **corrected** | `Δ=‖W_g(I−P_V)‖²`、周期公式、充分性 `H_1⊆V⇒Δ=0` | 单射性论证错误；一般「当且仅当」有反例；正确判据 `Δ=0 ⇔ ran(W_g*)⊆V` |
| **A4** | D6-57 `prop:r02-separation` / Prop 7.1(iii) | **corrected** | 论文候选稿的 `λwᵀ` 正确；`r_t→0`、`λ>0`、下界非锐 | 台账的 2×2 `λwwᵀ` 维度错误；R01 的 `B_1` 两处 √2 需统一 |
| **A5** | Prop 6.3 `prop:r02-no-fixed-depth` | **corrected** | 结论「不存在与 T 无关的深度」仍真 | 原证明「任意 v⁰」量词无效；改为真实族反例 `(−1)^{ℓ+1}a·C(T−2,ℓ)` |

### 3.1 A1 的精确边界

- 固定 T：`∀π∈S_T, S_T(π)=S_T`（A1-1，精确有理数复算 6 例）。
- PE-1 不变（A1-2）靠**维数**而非「无序和」；PE-2 **不**不变：同一多重集 `{e1∞, e2∞}`，交替序
  `λ_min(S_T/T)→1/2`，二次幂位 `→0`（`N=1e5` 时 `1.7e−4`）。**谬误定位**：把有限前缀的和式对称性
  错误地搬到 Cesàro 极限上。
- 真正反例（A1-5/A1-6）：同一可数多重集的两个排序，一个 `‖E_t‖→0`，另一个 `‖E_t‖≥0.7855`
  （解析由 `ΣΔ²<∞` 保证，数值只是截断）。**不得**用有限 T 的乘积差代替。
- 保留定理：固定前缀重排（A1-1）、PE-1 不变（A1-2）、有限支撑重排下 PE-2 不变（A1-4）。
- 正文位置：Thm 4.1(f) 改写后留在 §5；`prop:r02-perm-recovery`（D6-23N）进附录。

### 3.2 A2 的精确边界

主界（A2-1）保留并对任意 `m≥1, L≥1` 重证；条件数版本只有在**额外**假设
`κ=sup_t cond(G_{t,L})<∞` 且用**实际** `μ_*=inf_t λ_min` 时才成立（A2-3，`conditional`）。
精确判据：`q(μ) > (1−1/(4mκL))^{1/2} ⇔ μ < L/(mκ)`。PE-3 单独只给 `cond≤L/μ`（A2-4），
即 `q` 的**下界**方向。**论文中该从句一律删除**，只把 A2-3 的条件版本放附录。

### 3.3 A3 的精确边界

分开两件事：**证明步骤错误**（`B_Q:R^{2d}→R^d` 秩 d，不可单射）与**最终陈述真伪**。
一般陈述为假：`H=R², d=1, W_g=(1,0), V=span(e1)` 时 `Δ=0` 但 degree-one sector `=R²⊄V`。
伴随族周期轨道：`V∩H_1={0}`，于是 `H_1⊆V` 与 `Δ=0` **两边恒假**，原「当且仅当」空洞为真、
不能当判据；事实上 `Δ=1.186/0.067/0.031>0`，**周期轨道永不恢复算子**（A3-4）。
**未覆盖**：非周期轨道（稠密轨道可能 `V=H`、`Δ=0`），正文必须写明「周期」不可省。

### 3.4 A4 的精确边界

`E_t∈R^{1×2}`，`E_t→λwᵀ`；`λ=0.4871488244649378679…` 是 `‖E_t‖` 的极限，**不是**另一个矩阵。
`B_1^(w)=364/545`、`B_1^(u)=364/(545√2)=0.472269…`；`‖E_t‖≥|E_t·w|` 直接成立，**不需要**再除 √2。
`9/7`（raw 齐次线性核、3-周期、特征多项式 `λ²+λ+1`）与 `0.4871…`（source-normalized、
特征根 `{1,1/5}`）伴随矩阵不相似，**保持为两个对象**，禁止并列对照。

### 3.5 A5 的精确边界（最容易被越读）

真实族：`d=1, Q=I, |τ|<1, x_t≡a=1/√(2(1+τ)), p_t=(a,a), y_t=a`，`L` 为全 1 下三角，`v⁰=0`，`η=1`。
则 `v*=(0,a,…,a)`，`[v^(ℓ)−v*]_T=(−1)^{ℓ+1}a·C(T−2,ℓ)`，`1≤ℓ≤T−1`。
**范围**：只否定「精确达到固定点」。**不**支持「任何固定层数预测都不一致」——
后者需另立命题并对模型类作不同量化（A `limitations.md` §1.5、C `limitations.md` §4 同）。

---

## 4. Task B —— 两篇独立第二审

**性质**：审稿人只用命题与假设从定义独立重建，然后逐段对照；不沿用第一证明者的推导。
`review_matrix.csv` 共 **62** 行（B1 29 + B2 33）：

| 判定 | 合计 | B1 | B2 |
|---|---|---|---|
| accepted | 44 | 20 | 24 |
| corrected | 7 | 3 | 4 |
| rejected | 3 | 2 | 1 |
| conditional | 3 | 1 | 2 |
| not-reviewed | 5 | 3 | 2 |

### 4.1 B1（R01-B 算子不恢复）关键修正

- **主链 accepted**：轨迹闭式、`det[p1 p2]=329/500`、投影递推、预算恒等式
  `‖E_{t−1}‖²−‖E_t‖²=r_t²/κ_t`、`|r_t|≤12·5^{−t}`（`t≤220`，`max|r_t|5^t=8.451`）、
  `λ>0`、`E_t→λwᵀ`、`B_t^(w)≥B_1^(w)=364/545`、常数非锐（小 3.054%）、参数族逐点 `λ>0`。
- **`B_1` 的 √2 统一**（B1-18/18b/18c）：同一符号 `B_1` 在 R01 内同时取 `364/545` 与
  `364/(545√2)`；`statement.md:205` 的链 `‖E_t‖≥B_t/√2≥364/(545√2)` 在 `(u)` 约定下为假
  （`B_t/√2=0.33394<0.47227`），`proof.md:229` 的 `B_1/√2=364/(545√2)` 又差 2 倍。
  **统一写法**：`B_1^(w)=364/545`（w 坐标）与 `B_1^(u)=364/(545√2)`（单位向量坐标），二者相差 √2，
  只能选一套。A 的表述是「两处各错一个 √2、方向相反、乘积正确」——与 B 的「两行按字面都为假」
  不矛盾：**净值对、单行错**，正文与附录必须统一到一套。
- **D6-57 的维度**（B1-14/23）：`E_t` 是 1×2，`λwwᵀ` 是 2×2；论文对、台账错。
- **降级**：`‖E_t‖−λ≤2.03·25^{−t}` 只有数值、无证明（`unverified`）；
  一般族 `B_t≥B_1` 只有 30 点数值（`conditional`）。

### 4.2 B2（R02-D 的 PE-3 窗口界）关键修正

- **主定理 accepted**：索引 `[t,t+L−1]`、块起点 `kL+1`、`⌊t/L⌋`、谱范数、`u_t` 单位——全部正确；
  引理 2.2（`‖Φ‖²≤1−μ/(4L²)`）、推论 2.3、T1、T2、T3、F1、F3 通过。
- **式 (0.1) 缺转置**（B2-18/18b，`corrected` + 字面式 `rejected`）：
  `E_{t+L−1}=E_{t−1}Φ(t,L)` 应为 `E_{t−1}Φ(t,L)ᵀ`；投影不对易，差 **O(1)**（本报告复算 0.4161）。
  定理的**范数界不受影响**（`‖Φ‖=‖Φᵀ‖`），但作为矩阵恒等式是错的。
- **PE-5⇒PE-3 新证明**（B2-27/28）：`μ=γ²/(2^L−1)²`。这把 D6-28 的单向否定
  「PE-5 does not imply PE-3」推翻，并给出 `PE-3⇔PE-5`（作为固定 `(L,·)` 条件）。
  **但常数对 L 指数小**，不能写「至多差常数」。
  **任务明确要求**：这条只能记为「新证明/待合作者签字」，**不得写成已定稿 `proved`**。
- **不自动接受**的：`m≥3` 角度刻画（`not-reviewed`）、论文 Thm 4.2 条件数句（属 A，`not-reviewed`）。

---

## 5. Task C —— 3 条 main + 1 条 boundary，八页结构

### 5.1 冻结的 3+1

| 编号 | 角色 | 一句话 | 先行工作标签 | 理论地址 | 实验地址 | 状态 |
|---|---|---|---|---|---|---|
| **C1** | main | CKD 的不动点是因果线性系统的解而非泛函极小点；源归一化改变的是**目标本身**，两轨迹不可用 `s_τ²` 互换 | 直接推论 | Prop 2.2 / Thm 2.4 / Lem 5.1 / Prop 5.3 / Thm 5.2 | 原稿 Fig.1 | proved |
| **C2** | main | 二阶伴随族共享同一 `G_τ`：同 `τ` 不同 `Q` 共用逐层权重，`Q` 只进数据；每层一步 CKD、`T` 层精确终止 | 条件下区别 | Thm 3（`thm:geometry`）/ Thm 6.1 / Rem 6.4 | 原稿 Table 1 | proved（X1–X3 显式） |
| **C3** | main | 预测一致 ≠ 算子恢复：PE 只约束方向序列；残差→0 可与 `‖E_t‖→λ>0` 并存，缺口有充要判据 | 条件下区别（优先权未审） | Thm 4.1 / Thm 4.2 / Prop 5.4 / Prop 7.1 | Fig.12 | proved（三处按 corrected 写） |
| **BND** | boundary | 不存在与 `T` 无关的深度能精确到达固定点：每个固定 `ℓ`、`T=ℓ+2` 处误差恰为 `±a` | 直接推论 | Prop 6.3（修正版） | A `a5_fixed_depth` | proved（仅「精确到达」） |

配额读法冻结为 **3+1=4**（boundary 计入 4，不额外加第 5 条）。「4 个以内的主结论」按 3+1 执行。

### 5.2 八页骨架（冻结，正文 ≤8 页，双栏 10pt）

| 节 | 内容 | 页 | 承载 |
|---|---|---|---|
| 0 | Abstract | 0.15 | — |
| 1 | Introduction（含 Fig.3 teaser） | 1.02 | 贡献 3+1 |
| 2 | Setting：CKD、核、token、PE-1…6 | 0.78 | — |
| 3 | What CKD targets, and what normalisation does | 1.25 | **C1** + Fig.1 |
| 4 | Second-order dynamics and shared geometry | 1.35 | **C2** + Table 1 |
| 5 | Prediction consistency vs operator recovery | 1.30 | **C3** + Fig.2 |
| 6 | Boundary: no depth independent of T | 0.55 | **BND** |
| 7 | Related work | 0.55 | — |
| 8 | Discussion and limitations | 0.55 | — |
| 9 | Conclusion | 0.10 | — |
| — | 标题/脚注/复现声明（余量） | 0.40 | — |
| **合计** | | **8.00** | |

一条 claim 只由一节承载，不跨节、不合并。C2 的落点被强制从「双头构造」移到
「度量共享 + 充要刻画 + 族而非单网络」；C3 必须写「三条按 corrected 写」。

### 5.3 去向（正文 / 附录 / 脚注 / 暂留 / 不写入）

60 条台账 → **14 正文 / 27 附录 / 3 脚注 / 4 暂留 / 12 不写入**。
原 21 条 main 中 7 条降附录（D6-12、D6-14、D6-20、D6-23、D6-29、D6-30、D6-52）。

---

## 6. Task D —— Fig.1 逐位、Table 1 仅重建、仿射核、有限层 vs 算子

### 6.1 Fig.1（原稿 `fig:normalization`）：**逐位复现**

`T=400`、AR(2) `x_{t+1}=−x_t−x_{t−1}`、`x_0=1,x_1=2`。唯一未知量是 `R`（原稿只给 `RᵀR=G_{1/2}`）；
经比对，`R = np.linalg.cholesky(G).T` 使 **6 列 × 400 行全部逐位相等**（max|diff|=0，`repr` 相等），
比 R01 审计（metric 列 `8.88e−16`）更强。结构恒等式 `max|4r_{3m+2}+10r_{3m+3}−18|=7.105e−15`、
`max|r_t−9/7|=1.11e−15`。**读法**：`*_abs_plot` 的 `1e−15` 是绘图底，不是精确零。

### 6.2 Table 1（原稿 `tab:identities`）：**重建，非逐位**

`d=4`、`τ∈{.2,.4,.7}`、`seed=20260919`、16 个 QR 正交 `Q`、200 位置、前 12、`η=.25`、八层。
15 格中：

- **4 格逐位**：`Direct/lifted`×3（结构恒为 0）、`Two heads @τ=.2`（恰为 `2⁻⁵³`）。
- **11 格非逐位**：`Isometry`×3（相对差 1.7%–13.6%）、`Orbit energy`×3（13%–20%）、
  `Depth`×3（τ=.2 差 2.6×）、`Two heads @τ=.4/.7`（≤1 ulp）。绝对差全部 ≤1.1e−14。
- **原因**：`geometry.csv` 只有 3 行聚合最大值、**包内无生成脚本**、无逐 prompt 数据/RNG 中间态/Q 矩阵；
  1e−16 级聚合量依赖 BLAS 与求和顺序。τ=.2 的 `Isometry` 归档值 `4.0285e−16` 甚至低于 6 个协议变体的
  最小值 `4.2007e−16`——这是**未解决点，不掩饰**。
- **结论**：只声明「按 Appendix A.4 重建 + 同阶一致」，**不声明精确复现**。

### 6.3 仿射核 `K(p,q)=1+pᵀq`：精确 `±4/5`

轨道 `x_{t+1}=x_t−x_{t−1}, (x_0,x_1)=(2,1)`，周期 6；`φ=(1,p)∈R³`（常数特征不可丢，否则退化为线性核、得 `±2/3`）。
六步映射 `S↦MS+c`，`‖M‖∞=‖M‖1=359/972≈0.369<1`，唯一不动点 `S*=(2/5,64/15,−44/15)`，
周期残差精确 `(−4/5,+4/5,…)`。这是**本轨道上的精确证明**（压缩映射），不是数值观察；source 归一化修复。
范围只限 `(2,1)` 这条轨道与该核。

### 6.4 B1 的有限层误差 vs 真实算子误差（必须分开）

`x_t=47/40−(7/8)5^{−t}`、source 线性核、`η=1`：

| T | ℓ | 有限层误差 `‖v^(ℓ)−v*‖∞` | 末位预测误差 | **算子误差** `‖W_*−W^(ℓ)‖` |
|---|---|---|---|---|
| 8 | 8 | `1.1e−15` | `1.2e−5` | **0.487149** |
| 16 | 16 | `5.6e−14` | `3.2e−11` | **0.487149** |
| 24 | 24 | `1.5e−11` | `1.5e−11` | **0.487149** |

固定点 T-sweep：预测误差 → `3e−15`，算子误差**恒为** `0.487149`。结论：**深度收敛 ≠ 算子恢复**；
`ℓ<T` 的大误差是幂零前的非正规暂态，不是发散。A5 的 117/117 精确检查同样完成。

---

## 7. Task E —— 四篇先行工作与最大 novelty 风险

| 工作 | 读到 | 对 C1 | 对 C2 | 对 C3 | 对 BND | 标签 |
|---|---|---|---|---|---|---|
| **P1** Sander & Peyré, ICLR 2025 | 全文 20 页 | 条件下区别（其单位范数假设删掉 C1 的问题） | **前作已有**（一层两头、`n≥t`、权重固定） | **前作已有**（Prop 4 + Thm 3 段明写） | 条件下区别（`n≥t` 是正面版） | 前作已有 |
| **P2** Sander et al., ICML 2024 | 全文 20 页 | 无对应 | 条件下区别（训练最优 vs 构造；但两头/正交 `Q`/配对 token 已有） | 无对应 | 无对应 | 条件下区别 |
| **P3** Haller & Szwarc, 2005 | 全文 10 页 | 无对应 | 无对应 | **直接推论**（式(1) 与 `E_t=E_0P_1…P_t` 同型；Thm 1/2 = 部分等距 vs 等距） | 无对应 | 直接推论 |
| **P4** Zou et al., arXiv 2605.08587 | 全文 20 页 | 前作已有（机制）/条件下区别（命题） | 条件下区别（矩阵状态 vs 因果设计矩阵） | 无对应 | 无对应 | 条件下区别 |

**四类标签逐项结论**：P1 `前作已有`；P2 `条件下区别`；P3 `直接推论`；P4 `条件下区别`；
`G_τ` 等距的优先权 = **需继续检索**（未检索 Krein 空间/二次特征值文献群）。

**最大 novelty 风险**：**C2 = 高，C3 = 高**（C1 = 中，BND = 中）。
理由：P1 同时覆盖 C2 的实现层与 C3 的定性层，P3 覆盖 C3 的结构核心，P4 覆盖 C1 的机制层；
审稿人只要读过 P1 与 P3 就能提出有效质疑。可辩护增量只剩「三个具体化」：
C3 的显式 `λ` 与判据、C2 的 `G_τ` 充要刻画、C1 的 `9/7` 见证与不可互换性，加 BND 的精确误差公式。
**约束**：本轮只读 4 篇全文 + 2 篇摘要，**未做系统检索**，正文禁止 `first / novel / new / 首次`。

---

## 8. 未解决项、失败尝试、必须由数学合作者裁决的条目

### 8.1 必须由数学合作者裁决（最高优先）

1. **PE-5⇒PE-3 的签字**（D6-28）：B 的新证明 `μ=γ²/(2^L−1)²` 未经第三方；
   签字前只能 `proved_pending_signoff`，不得写「等价」。
2. **A3 在非周期轨道上的版本**：`V∩H_1={0}` 只对周期轨道证明；稠密轨道可能 `Δ=0`。
   这是 `Proposition 5.4` 的边界，需合作者确认「周期」必须写进假设。
3. **A2 的条件数版本是否保留**：`κ=sup_t cond<∞` 是否可作为可接受假设，或直接删去条件数从句。
4. **D6-10 的指称裁定**：R01 的定理 3.6 自身证明 `W_t→W_∞` 收敛，与 D6-10「W_t 不收敛」字面冲突；
   需确认 D6-10 是否指另一设定（本轮**未静默改写**，保持 `unverified` 并标冲突）。

### 8.2 未解决 / 失败尝试（如实列出）

| # | 条目 | 状态 | 原因 |
|---|---|---|---|
| 1 | Table 1 的 `Isometry` 3 格 | **not_reproduced** | 1e−16 聚合量依赖 Q 流与 LAPACK；τ=.2 归档值低于 5 变体最小值 4% |
| 2 | Table 1 的生成脚本 | **缺失** | `CKD_Round01_Input_v2.zip` 内无 `geometry.csv` 生成器 |
| 3 | Table 1 的逐 prompt / RNG / Q 矩阵 | **缺失** | 只有 3 行聚合值，无法反推 |
| 4 | A1 的 block-order 发散性 | ~~数值未重建~~ → **已用 D1 原件复算**（R03.1 补丁） | 原件 `a1_block_variant` 本次实跑给出 `block@N=1e3/1e4/1e5/1e6` = 0.3109/0.3986/0.4795/0.5745，单调序饱和于 0.116374 |
| 5 | A3 伴随族 `Δ` 的数值 | ~~未复算~~ → **已用 D1 原件复算**（R03.1 补丁） | 原件 `a3_family` 本次实跑给出 `Δ`=1.1864/0.0671/0.0309，三条周期轨道 `V∩H₁={0}` 均成立 |
| 6 | 一般族 `B_t≥B_1` | **conditional** | 只有 30 点数值，未证 |
| 7 | `λ` 的闭形式 | **unverified** | PSLQ 负结果，属猜想 |
| 8 | `m≥3` 的角度刻画 | **not-reviewed** | 本轮范围外 |
| 9 | 文献系统检索 | **未做** | 只读 4 篇全文 + 2 篇摘要；6 条检索式未执行 |
| 10 | `check_windows.py` 的 `/mnt/data` 硬编码 | 已记录，未修 | 属 R02 交付，本轮不改 `sources/` |

### 8.3 失败 / 撤回清单（不得再出现在正文）

- A2 末句条件数上界（refuted，撤回）。
- A3「当且仅当 degree-one sector⊂V」（refuted，改写为 `ran(W_g*)⊆V`）。
- A1「PE-2 对任意无限重排不变」（refuted）。
- A4 的 2×2 `λwwᵀ`（corrected）。
- A5 原证明的「任意 v⁰」量词（invalid）。
- B2 式 (0.1) 的缺转置写法（corrected）。
- 「任何固定层数预测都不一致」（**未建立**，禁止写）。
- 「PE-3 与 PE-5 等价」（**待签字前禁止**）。
- 任何 `first / novel / new / 首次`。

---

## 9. 产物、复跑与打包

### 9.1 `results/` 树

```
results/
├── ROUND_03_REPORT.md
├── CLAIM_STATUS_DIFF.csv        # 60 条基线 + 3 条新增 + 3 条 R01/R02-D 辅助 = 66 行
├── NEXT_TASKS.md
├── A_proof_repairs/             # 原件 counterexamples.py/.log（D1 逐字节） + original_run.log
│                                # + counterexamples_out.json + PROVENANCE_D1.md + results.json,
│                                # statement, proof, limitations, patch_suggestions.tex,
│                                # superseded_reconstruction/（旧重建脚本留档）
├── B_independent_review/        # 原件 checks.py（D2 逐字节） + results.json(=D2 原件)
│                                # + results.original_D2.json + results.rerun.json + original_run.log
│                                # + PROVENANCE_D2.md + review_matrix(62), independent_proofs,
│                                # limitations, superseded_reconstruction/
├── C_story_and_claims/          # central_idea, claim_gate, manuscript_outline, figure_plan,
│                                # required_edits(.tex/.pdf), limitations, ledger_routing,
│                                # status_ledger(R02 只读副本), verify_C(.py/.log), build_claim_gate.py
├── D_experiments/               # 4 脚本 + run_all.sh + PROTOCOL + RESULTS + outputs/(18 文件)
└── E_novelty_audit/             # related_work_matrix, priority_notes, bibliography, limitations
```

**出处声明**：D1 的 `counterexamples.py` 与 D2 的 `checks.py` **原件已随本包提供并实跑**
（R03.1 补丁），均为逐字节副本，SHA-256 见 `A_proof_repairs/PROVENANCE_D1.md`、
`B_independent_review/PROVENANCE_D2.md`。上一版包内的"整合者重建脚本"已移入各自的
`superseded_reconstruction/`，只作留档，**不再承担任何证据**。

D1 的两个输入件存在**文件名与内容互换**（名为 `counterexamples.py` 的是 stdout JSON，
名为 `counterexamples.log` 的是源码）；本包按内容角色放置、字节不变，细节与两个 SHA-256
均记在 `PROVENANCE_D1.md §1`。其余 A–E 文件均为原交付逐字副本。

### 9.2 复跑（干净目录、无 `paper/`）

原件按各自**声明的接口**运行（A 无参数、写入 cwd；B 无参数、写 `results.json` 到脚本同目录）：

```bash
bash run_original_A.sh     # cd results/A_proof_repairs; python3 -I counterexamples.py
                           # exit 0；9 个检查节 / 6 项反例全产出；stdout 与 D1 原件逐字节相同
bash run_original_B.sh     # python3 -I results/B_independent_review/checks.py
                           # exit 0；33/33 PASS；结果与 D2 原件仅 generated_utc 不同

cd results/C_story_and_claims && python3 -I verify_C.py .        # PASS 56 FAIL 0
cd results/D_experiments && bash run_all.sh                      # 4 脚本 exit 0
```

D 的 `reproduce_table1.py` 与交付 CSV **逐字节一致**（本报告复跑确认）；`reproduce_fig1.py`、
`matched_affine_counterexample.py`、`finite_depth_grid.py` 同样 exit 0。

### 9.3 打包

`python pack_results.py` 在包根生成 `results_manifest.json`、`CKD_R03_RESULTS.zip` 与 `.sha256`；
硬门禁 8 文件齐全，`testzip() is None`，无绝对路径/`..` 穿越，文件数 <400，ZIP 内含 `results_manifest.json`。
`NEXT_TASKS.md` 不在脚本硬门禁内，由人工核验存在（`SMOKE_TEST.md §4`）。
具体 SHA-256 与文件数见 `SMOKE_TEST.md`（`results/` 内不重复写死，避免自指）。

### 9.4 R03.1 可审计性补丁（本轮新增，只补证据链，不改数学结论）

针对"原件未随包、A 两项未重算、B 33 项只重算 17 项"的可审计性缺陷，本轮做了最小修补：

| 项 | 修补前 | 修补后 |
|---|---|---|
| A 原件 | 未随包，仅整合者重建（11 项，2 项 `NOT_RECOMPUTED`、1 项 `DIFF`） | D1 原件逐字节纳入；实跑 **9 节 / 6 反例全出**，stdout 与原件**逐字节相同** |
| A `a1_block_variant` | `NOT_RECOMPUTED`（仅记录归档值） | 原件复算：block `ΣΔ²` @N=1e3…1e6 = 0.3109/0.3986/0.4795/0.5745；单调序 0.116374 饱和 |
| A `a3_family` | `NOT_RECOMPUTED`（仅记录归档值） | 原件复算：`Δ`=1.1864/0.0671/0.0309，三条周期轨道 `V∩H₁={0}` |
| A `A1_recovery_separation` | 重建脚本 `DIFF`（0.793385 vs 归档 0.7855） | 原件 `A_last=0.7855170191868863`，与归档**一致**，`DIFF` 消失 |
| B 原件 | 未随包，仅重建 17 项，其余以归档 `results.json` 为准 | D2 原件逐字节纳入；实跑 **33/33 PASS, exit 0**；结果与归档仅 `generated_utc` 不同 |

**仍未重算/仍失败**（诚实清单）：D 的 Table 1 `Isometry` 3 格与 §8.2 其余各项不受本补丁影响，
状态不变（见 §6.2、§8.2）。E 仍无脚本、仍只读 4 篇全文。本补丁**未**把任何 `numeric`
证据升级为 `proved`，`CLAIM_STATUS_DIFF.csv` 的任何状态**一字未改**。

---

## 10. 与 R02 的差异统计（以 `CLAIM_STATUS_DIFF.csv` 为准）

| 口径 | R02 原台账 | 本轮修订后 |
|---|---|---|
| proved | 47 | **42** |
| corrected | 0 | **5**（D6-23、D6-40、D6-50、D6-57、D6-59） |
| proved_pending_signoff | 0 | **1**（D6-28） |
| unverified | 4 | **3**（D6-10、D6-41、D6-60） |
| conditional | 2 | 2 |
| refuted_as_stated | 5 | 5 |
| refuted | 1 | 1 |
| definition | 1 | 1 |
| **合计** | **60** | **60** |

新增 3 条（D6-23N proved、D6-25b conditional、D6-50b proved），另 3 条 R01/R02-D 辅助行
（`AUX-R01-T3.6` unverified、`AUX-R01-T6.4` conditional、`AUX-R02D-eq0.1` corrected）。
**原 60 行一字未改**（`C_story_and_claims/status_ledger.csv` 与 R02 原件 sha256 相同：`a4508576…`）。

> 注：C 的 `claim_gate.csv` META-3 把 D6-28 计入「43 proved」。本报告与 `CLAIM_STATUS_DIFF.csv`
> 按任务要求把它单列为 `proved_pending_signoff`，故最终定稿 proved 为 **42**，不是 43。
> 这不是对 C 的否定，而是把「待签字」从「已定稿」中拆出，避免静默抬高状态。

---

## 11. 一句话结论

**五处已知错误全部有裁决、两篇缺审成果完成独立重建、三条主张加一条边界冻结、Fig.1 逐位复现；
但 Table 1 只到重建、PE-5⇒PE-3 待签字、C2/C3 的优先权未排查——因此本轮是「可审计的中间态」，
不是「可投稿态」。**
