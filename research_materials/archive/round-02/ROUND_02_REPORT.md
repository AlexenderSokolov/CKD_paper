# CKD Round 02 · 最终报告（D7）

> **对象**：CKD 原稿 `paper/`（7 页，未投稿，保密）与 Round 01/02 材料。**日期** 2026-11-25。
> **未修改 `paper/`；未访问 GitHub/Notion；未做系统文献检索。**
> **状态基准**：`E_paper_integration/status_ledger.csv`（D6 台账，60 条，已按 D4 独立复核逐条重定级）。
> 本报告**不继承** D1/D2/D3 的 `proved`，也**不继承** R01 自称的 `proved`。
> 状态词：`proved`／`conditional`／`refuted`／`refuted_as_stated`／`unverified`／`blocked`（另加“定义”）。
> `proved_with_H3` 是 `thm:budget` 修补版的附注状态。`NR` = 未经第二轮独立复核。

---

## 0 摘要

Round 02 的 A/B/C/D/E 五项任务全部完成并有可核验产物。**A/B/C 的核心数学没有发现错误，问题集中在定级、措辞与跨任务记号**：D4 独立复核 76 项判定，0 个数学错误、4 条高严重度（两簇：记号冲突、A1 定级）、10 条中、62 条低。D（窗口 PE）与 R01-B 的分离定理**没有第二审稿人**，是本包唯一未独立复核的数学。

| 项 | 值 |
|---|---|
| 台账 60 条 | `proved` 47、`refuted_as_stated` 5、`refuted` 1、`conditional` 2、`unverified` 4、定义 1 |
| 论文位置 | 正文 21、附录 19、脚注 3、不写入 12、暂留 5 |
| `not-reviewed` | 12 条（D6-25…33、D6-57/58/59；其中 10 条 `proved`） |
| 脚本重跑 | A 50/50、B 45/45、C 50/50、D 29/29、E 20/20、D4 19/19；全部 exit 0 |

```
results/{ROUND_02_REPORT.md, 00_R02_*.{md,csv,json}, pack_results.log, verify_inputs.log,
         A_corrections/, B_corollary2_bridge/, C_budget_scale/, D_PE_clarification/,
         E_paper_integration/, 04_INDEPENDENT_REVIEW/}
```

---

## 1 输入、环境与复现

**输入核验**：`python3 -I verify_inputs.py` → `PASS: 9 immutable inputs verified`，exit 0（`verify_inputs.log`）。其中 `sources/CKD_Round01_Input_v2.zip` 的 SHA-256 为 `637f1e41…6cfb42c`；原稿 `paper/` 正在此 zip 内，故该哈希匹配即证明原稿包未被改动。

**`paper/` 逐文件 SHA-256**：开工前与收尾各取一次，10 个文件全部一致（清单见 `00_R02_INTEGRITY.json` 的 `paper_unmodified.files`）；`paper/` 内**没有**任何 `.aux/.log/.pdf` 写入。

**原稿编译（只记录，不编辑）**：在 `/tmp` 副本中 `pdflatex → bibtex → pdflatex ×2`。退出码 `1,0,1,1`；唯一错误 `! LaTeX Error: There's no line here to end.`，位于 `ckd_two_lag_revised.tex:39` 的 `\date{}`（`\title{…}\\` 的换行在空 author 下触发）。**仍产出 7 页 PDF**，`bibtex` 后无 undefined citation。结论：**不能干净编译，但可产出完整 PDF**；本轮不编辑。

**label ↔ 印刷编号**（取自编译 `.aux`）：`eq:direct`=**Eq. (7)**、`thm:budget`=Theorem 2、`thm:geometry`=**Theorem 3**、`cor:fixedtau`=**Corollary 2**、`prop:attention`=Proposition 1、`prop:depth`=Proposition 3、`prop:counterexample`=Proposition 2（`9/7`）。

**脚本退出码**（均在临时副本中 `python3 -I` 重跑）：

| 任务 | 脚本 | 结果 | exit | 日志 |
|---|---|---|---|---|
| A | `check_corrections.py` | 50/50（aux 6） | 0 | `A_corrections/logs/` |
| B | `check_heads.py` | 45/45 | 0 | `B_corollary2_bridge/logs/` |
| C | `check_scale.py` | 50/50 | 0 | `C_budget_scale/logs/check_scale.rerun.log` |
| D | `check_windows.py` | 29/29 | 0 | `D_PE_clarification/logs/` |
| E | `check_claims.py` | 20/20 | 0 | `E_paper_integration/logs/` |
| E | `build_paper_candidates.py` | 台账 60 + 图 120 行 + 检查 20/20 + **pdflatex 20 页 0 overfull** | 0 | 同上 |
| D4 | `review_checks.py` | 19/19 decisive | 0 | `04_INDEPENDENT_REVIEW/logs/` |

**重跑一致性**：A 仅 `elapsed_seconds` 不同；B/C/D 语义相同；E 仅一处 `detail` 含旧绝对路径；D4 的 `RC-19` 浮点值随平台变化（见 §8.4）。

**R02 → R01 映射**：`A_corrections` ← `A_normalization`；`B_corollary2_bridge` ← `C_shared_geometry`（Cor 2 部分）；`C_budget_scale` ← `C_shared_geometry`（预算）+ `B_operator_gap`（抽象引理）；`D_PE_clarification` ← `B_operator_gap` 的 P7；`E_paper_integration` ← 全部 + R01-B T3/T5。R01 目录只作只读输入。

**复现**：`cd results/<task> && python3 -I <script>`；端到端 `cd results/E_paper_integration && python3 -I build_paper_candidates.py`。不需要 `paper/` 与网络（已做解压 smoke test，§8.3）。

---

## 2 任务完成情况与命题最终状态（Q1）

| 任务 | 产物 | 核心结论 |
|---|---|---|
| **A**（P0）四处修正 + Eq.(7) | `A_corrections/` 六件套 | Φ 真但空；非梯度流；τ=0 解集；六 PE；原稿 Eq.(7) 无误 |
| **B**（P0）Cor 2 构造链 | `B_corollary2_bridge/` 六件套 | 依赖图闭合；Q 不入权重；`L` vs `L̄` 有限层反例；无固定深度 |
| **C**（P0）两套预算 | `C_budget_scale/` 六件套 + PDF/日志 | 两条轨迹两套常数；不可混用；无速率族；缺口判据 |
| **D**（P1）窗口 PE | `D_PE_clarification/` 五件 | PE-3 ⇒ 任意 m 几何压缩；必要性反例；每窗满秩不充分 |
| **E**（P1）论文整合 | `E_paper_integration/` 四件 + 台账/图/PDF | 60 条台账；英文候选 20 页；符号表；Fig. 1 |

A 的文件名按 D0 §4.2 的**提议**（SPEC 只规定目录），已在 `A_corrections/statement.md` 顶部声明。

**关键命题最终状态**（全 60 条见 `status_ledger.csv`）：

| ID | 命题 | 状态 | 位置 |
|---|---|---|---|
| D6-01 | Eq.(7) = `v−η(Av−(A−D_A)ŷ)`，无遗漏 | proved | 附录 |
| D6-02 | 唯一固定点 `v*=A⁻¹(A−D_A)ŷ` | proved | 附录 |
| D6-03 | Φ 是可行性泛函（同义反复） | proved | 脚注（否定句） |
| D6-04 | `L≠I` ⇒ 无任何固定内积下的梯度流 | proved | 正文 |
| D6-07/08/09 | “只有对称 A 有凸目标”“不最小化任何损失”“只在退化情形重合” | refuted / refuted_as_stated ×2 | 不写 |
| D6-11 | 等距等价对一切实 τ 成立 | proved | 正文 |
| D6-12 | 共线修正版（τ≠0，c=0 或 2τ） | proved | 正文 |
| D6-13 | R01 C-P6 在 τ=0 为假 | refuted_as_stated | 不写 |
| D6-14 | τ=0 谓词失去内容；奇偶解耦 | proved | 正文 |
| D6-16 | 六个 PE 定义 | 定义 | 正文 |
| D6-17/18/20/23/24 | PE-3⇒PE-2；PE-2⇏PE-3；PE-2⇏PE-4；置换不变不足；PE-2⇏恢复 | proved | 正文 |
| D6-19/21/22/31/33 | PE-3⇒PE-4；PE-4⇏PE-2/3；PE-1 严格弱；PE-6/6′；周期等价 | proved | 附录 |
| D6-25/29/30 | PE-3⇒压缩（任意 m）；PE-3 非必要；每窗满秩不充分 | proved **NR** | 正文 |
| D6-26/27 | q* 存在（不写）；二维乘积公式 | proved **NR** | — / 附录 |
| D6-28 | PE-5 ⇒ PE-3 | unverified | 暂留 |
| D6-32 | `L=L(T)` 的 T-一致速率 | conditional | 暂留 |
| D6-34 | R01-C 的矩阵形是另一个映射 | refuted_as_stated | 不写 |
| D6-35/36 | 错映射只改极限；误差递推 + T 层终止 | proved | 附录 |
| D6-37 | 修正后的 Corollary 2（X1–X3，网络族） | proved | 正文 |
| D6-38 | **原句 Corollary 2（按字面）** | **conditional** | 不写 |
| D6-39/40/42/43/44/45/46 | `L` vs `L̄`；无固定深度；Q 进入点；因果性；一层=一步；τ=0 实现；扰动破坏 | proved | 附录/正文/脚注 |
| D6-41 | row-softmax 的 `lim_T`（层数=T） | unverified | 暂留 |
| D6-47 | 精确台账恒等式 | proved | 附录 |
| D6-48/49 | 两套预算；两轨迹不可混用 | proved | 正文 |
| D6-50 | 缺口 `Δ_bud` 与恢复判据 | proved（等式/周期）；一般轨道 conditional | 附录 |
| D6-51 | **原稿 `thm:budget` 按字面** | **refuted_as_stated / proved_with_H3** | 不写 |
| D6-52 | 预算不给速率（每个 β>0） | proved | 正文 |
| D6-53/54/55/56 | HS 常数；轨道等能；HS 自动；边界情形 | proved | 附录（55 不写） |
| D6-57/58/59 | 0.4871 分离；9/7≠0.4871；364/(545√2) 的 √2 | proved **NR** | 正文/正文/不写 |
| D6-60 | novelty | unverified | 暂留 |

---

## 3 第一轮结论：确认 / 修正 / 否证（Q2）

### 3.1 固定点 / 标量目标（A1）— 修正 + 否证

**R01 原句**（`A_normalization/statement.md` §4–§5）：“固定点**不最小化任何损失**”；“某个标量目标的最优解重合｜**仅退化情形**｜**只有 A 对称（即无耦合）时才有凸目标**”。

**判定**：`Φ(v)=½‖Av−B_Aŷ‖²` 的 Hessian 为 `AᵀA≻0`（**任意可逆 A**），唯一极小点 `v*=A⁻¹B_Aŷ`，且 `Φ(v*)=0`。**这是同义反复**：不含 `φ_t、K、κ_t、W_g` 中任何量；D4 的 RC-01 在同一实例上给 `Φ(v*)=6×10⁻³³` 而预算能量 `Σ‖r‖²/κ=8.388`。预测损失 `‖y−v‖²` 的极小点是 `v=y`，不是 `v*`。故“只有对称 A 才有凸目标”是**实质错误**；R1/R3 是**措辞过宽**（只在字面全称量词下为假）。

**修正版（正文）**：固定点**有**变分刻画（强凸可行性泛函的零点）；但 Eq.(7) 的更新方向不是该泛函的梯度 `Aᵀ(Av−b)`。`Av−b` 是欧氏梯度 ⟺ `A=Aᵀ`；在任意**固定**内积下 ⟺ `A` 可实对角化；对 `L`（单位下三角）⟺ `L=I`。故 `L≠I` 时不存在任何固定内积使其成为梯度流。**Φ 只进脚注，且以否定句式出现**（写成“CKD 最小化 Φ”会被读成循环论证）。

**为什么不能写“CKD 绝不最优化”**：有变分刻画 ≠ 算法是梯度下降；正确的二分是“有无变分刻画”与“是不是该刻画的梯度”。

### 3.2 Theorem 3 的 τ=0（A2）— 定理确认，R01 命题否证

**原稿 Theorem 3**：`Fix τ∈(−1,1) … CᵀG_τC=G_τ ⟺ A₂∈O(d), A₁=τ(A₂−I_d)`。**正确，且对一切实 τ 成立**（分块展开给 `A₂ᵀA₂=I`；`|τ|<1` 只用于 `G_τ≻0`）。τ=0 时 `G_0=I`，退化为 `CᵀC=I ⟺ A₁=0, A₂∈O(d)`，无例外。

**R01 原句**（C `statement.md` P6，标 `proved`，范围含 τ=0）：“在族内（`A₂=Q∈O(d)`, `A₁=τ(Q−I)`），`A₁=cA₂` ⟺ `Q∈{I,−I}`。”

**判定：在 τ=0 为假**。取 `d=2, τ=0, Q=[[0,−1],[1,0]]`：`A₁=0=0·A₂`、`CᵀG_0C=G_0`，而 `Q∉{±I}`。读法 (Z)（允许零倍数）满足者是**整个 O(d)**；读法 (N)（要求非零倍数）满足者是 **∅**。两种读法下 `{I,−I}` 都不对——**不是“多一个例外”，而是谓词失去内容**。

**未检出的原因**：`check_blocks.py` 的 H5 只采样 `τ∈{0.3,−0.6}`，**从未取 τ=0**（D1 A2-P7）——测试覆盖缺口，不是数值误差。

**修正版（正文）**：`τ≠0`、`Q∈O(d)`、`A₂=Q`、`A₁=τ(Q−I)` ⇒ `∃c: A₁=cA₂ ⟺ Q∈{I,−I}`，`c` 唯一（`Q=I ⇒ 0`；`Q=−I ⇒ 2τ`）。`τ≠0` 是本质的。另：τ=0 时动力学按奇偶解耦 `p_{t+2}=(Q⊕Q)p_t`（τ=0.3 不成立），故“构造在 τ=0 逐字成立”只能指代数与残差极限。

### 3.3 PE 的定义（A3）— 术语修正；一句话否证、一句话确认

**R01 原句**（B `statement.md` P7）：“协方差意义下的持续激励（甚至 `λ_min(Σu_tu_tᵀ/T)≥0.27`）**不能**推出算子恢复”；“即**经典的持续激励条件（协方差正定、特征值有正下界）成立，算子仍不恢复**”。

**判定**：第一句**确认**（PE-2 确实不推出恢复：`log t` 轨道 `λ_min→0.276393`，而 `‖E_t‖≥e^{−π²/6}‖E_1‖>0`）。第二句**否证**：它把“平均正定”当成“经典 PE”；**标准的一致滑窗 PE（PE-3）是充分的**（D5 T1）。

**六个条件**（D6-16；D5 原文用 D1–D6，D6 已改名 PE-1…PE-6 以免与交付物编号冲突）：PE-1 前缀满秩 `∃T`；PE-2 渐近协方差 `liminf λ_min(S_T/T)>0`；**PE-3 一致滑窗** `∃L,μ ∀t: Σ_{s=t}^{t+L−1}u_su_sᵀ≽μI`；PE-4 角度平方和（m=2）`ΣΔ²=∞`；PE-5 一致块压缩（谱范数）；PE-6/6′ 角覆盖（原值/模 π 直径）。

**分离表**：PE-3⇒PE-2（D6-17）、PE-2⇏PE-3（D6-18）、PE-3⇒PE-4（D6-19）、PE-2⇏PE-4（D6-20）、PE-4⇏PE-2/3（D6-21）、PE-1 严格弱（D6-22）、PE-3⟺PE-6′（m=2，差常数，D6-31）、PE-1/PE-2 **置换不变**而 PE-3/PE-4 不是（D6-23）。**正文只能写“PE-2 不足、PE-3 充分、PE-3 不必要”，不得写“经典 PE 不足”。**

### 3.4 Eq. (7) 的对角排除（A4）— 原稿无误，R01-C 错

**原稿 Eq. (7)**：`v_t^{ℓ+1}=v_t^ℓ−ηΣ_{s≤t}A_{t,s}(v_s^ℓ−1_{s<t}y_s)`。**`1_{s<t}` 就是对角的排除，原稿没有遗漏**；按坐标展开即 `v−η(Av−B_Aŷ)`。

**R01-C 原句**（C `proof.md` §6 Prop 6.1）：“`v^{ℓ+1}=v^ℓ−L(v^ℓ−ŷ)`，固定点 `Lv*=Lŷ`”。**这是另一个映射**：两者相等 ⟺ `D_A=0`。2×2 反例：`L=[[1,0],[1,1]]`、`ŷ=(1,0)`、`v⁰=0`，正确映射给 `(0,1)`，C 的给 `(1,1)`；固定点 `(0,1)` vs `(1,0)=ŷ`。**C 把“拟合目标序列”偷换成“复制目标”。**

**必须纠正的转述**：审计 F5 的矩阵式 `v^{ℓ+1}=v^ℓ−Lv^ℓ+(L−diag L)ŷ` 本身正确，但它说的是 **R01-C 的矩阵化**缺该项，**不是原稿 Eq.(7) 缺**该项（D4 §3.1 明确）。任何“原稿漏项”的写法都必须避免。

**修正后**：`e^{ℓ+1}=(I−ηA)e^ℓ`；`A=L,η=1` 时 `(I−L)^T=0`，`v^{(T)}=v*`；`v⁰=0` 时 `T−1` 层足；`‖v_T^{(T)}−ȳ_T‖=‖r_T‖` 只在正确映射下成立（C 的映射下退化为 `0=‖r_T‖`，`r_T≠0` 时为**假**，不是“空洞成立”）。

### 3.5 Corollary 2（B）— conditional 原句 vs 加 X1–X3 后的定理

**原稿原句**（`cor:fixedtau`）：“Fix `d≥1`, `0<|τ|<1` … There is a prepared-token attention construction whose parameters depend on `(d,τ)`, but not on `Q`, such that its exact-token, source-normalized iterate with step size `η=1` satisfies `lim_{T→∞}‖v_T^{(T)}−x̄_{T+1}‖=0`.”

**R01 的定级**：`C-C2 = conditional`，理由“`app:geometry` 未给构造”。**该理由被否证**：双头 Q/K/V 已在 `app:attention` 写出（`q_t⁻=(Rp_t,1)`、`k_s⁻=(Rp_s,−ℓ_s)`、`a_s⁻=−ηv_s^ℓ`；shifted 头 `k_s⁺=(Rp_{s−1},−ℓ_{s−1})`、`a_s⁺=ηx_s`，`s=1` 零值零分数；`ℓ_s=log κ_s`）。

**但原句按字面是 conditional**：它没有对深度写量词（`v_T^{(T)}` 的上标隐含“层数=T”），也没有把 exact prepared token / source-only 写成假设。补上 **X1**（exact prepared tokens）、**X2**（depth=T，对每个 T 一个网络）、**X3**（source-only 无分母头，`ϑ=1`、BOS 分数 0、`η=1`）后是定理（D6-37）：位置 T 的第 T 层输出**精确等于** `v_T*`，`‖v_T^{(T)}−x̄_{T+1}‖=‖r_T‖→0`，`Σ‖r_t‖²≤ed/(1−τ²)`。结论是**网络族** `{N_{d,τ,T}}_T`：**不存在**与 T 无关的固定深度（D6-40）。row-softmax 只同固定点，`(I−L̄)^T≠0`（2×2 误差 `−c³u/(1+c)²`），其“层数=T、T→∞”的极限**未证**（D6-41）。

### 3.6 原稿 `thm:budget`（C）— refuted_as_stated / proved_with_H3

**原稿原句**：“Assume (2.1) with `W_g` Hilbert–Schmidt. The fixed point of (7) with `A=L` satisfies … `Σ‖y_t−v_t*‖²/κ_t=‖W_g‖²−‖W_g−W_N‖²`.”

**按字面为假**：`eq:features` 只**定义** `g(p)=W_gφ₂(p)`，未断言 `y_t=g(p_t)`；证明两步都用到 `r_t=E_{t−1}φ_t`。反例（有理数）：`ℋ=ℝ, φ≡1, κ=1, W_g=0, y_t=(−1)^t` ⇒ `r_1=−1`、`r_t=2(−1)^t (t≥2)`、`Σ_{t≤6}r_t²=21`，右端 `=−1`。

**这不是“错定理”，而是“假设表不完整”**：缺 **(H3)** `y_t=W_gφ_t`、**`κ_t>0`**、**`W_0=0`**。补上即 D6-47（`proved`，两个独立证明）。状态必须写 `refuted_as_stated / proved_with_H3`；正文只能写“补上 `y_t=W_gφ_t` 后成立”。

### 3.7 `364/(545√2)`（R01-B T5）— 最终界对，中间常数差 √2

**R01 原句**：“`B_1=364/545`，然后给 `‖E_t‖≥B_t/√2≥364/(545√2)`。”
**判定**：最终界 `364/(545√2)=0.4722694832145014…` **正确**（E18 精确到 1e−19）；中间标量错——直接计算 `|E_1·w|=364/(545√2)`，不是 `364/545`。若照抄链条会算出 `364/(545·2)`，与数值不符。该界成立但**不锐**（比 `λ=0.4871488…` 小约 3.05%）；它恰是 `|E_t·w|` 在 `t=1` 的取值。本包只引用最终界，不影响任何写入句（Q-8）。

### 3.8 统一预算（C）— 两条序列的两套预算，不可混用

- 轨迹 U（未缩放）：`Σ‖r_t‖²/κ_t = d/(1−τ²) − ‖W_g−W_N‖²`，`Σ‖r_t‖² ≤ e^{s²}d/(1−τ²)`。
- 轨迹 S（单位能量）：`κ̄≡e`，`Σ‖r̄_t‖² ≤ ed/(1−τ²)`。
- **关系是幂关系**：`L_{t,s}=(L^{(S)}_{t,s})^{s²}`。精确反例 `r₂=2e^{−6}` vs `s r̄₂=2e^{−3/2}`，`r₂=s r̄₂ ⟺ s=1`。`s²` 只是**同一条 S 轨迹**的单位换算（`ε=s r̄`），**不能**把 S 的界读成 U 的残差界。

**确认**：常数 `d/(1−τ²)` 两轨迹相同，只依赖 `(d,τ,s)`，与 `Q` 无关（一般 `Q` 为 `‖Q‖_F²+τ²d/(1−τ²)`）。**否证**：“统一预算给出统一速率”——反而对每个 `β>0` 存在 `‖E_t‖≍t^{−β/2}` 的实例（D6-52）。

### 3.9 等距族的必要性（Theorem 3）

1. **等价式的必要性（⟹）成立**：右下块给 `A₂ᵀA₂=I`，非对角块给 `A₁=τ(A₂−I)`。是完整刻画，不是仅充分；τ=0 也不例外。
2. **`Q∈O(d)` 的代价**：它才是 `κ_t≡常数` 与 `‖W_g‖²=d/(1−τ²)` 的原因；`Q` 不正交时轨道可能无界、`sup_tκ_t=∞`，预算第二个不等式失去意义（恒等式仍逐 N 成立）。
3. **`|τ|<1` 是度量正定条件，不是代数条件**；`|τ|=1` 时 `G_±1` 奇异，**HS 表示/精确可实现失效**（不是“常数发散”）：`τ=1,Q=−1` 时轨道 `x_t=(−1)^{t+1}t` 无界，`y_t` 不可能等于有界 `W_gφ_t`。

**被否证的相关断言**：R01 把“共线 ⟺ Q∈{±I}”当成族的必要性刻画，并在 τ=0 失效；正确的必要性刻画是 `A₁=τ(A₂−I)`，它从不退化为共线谓词。

### 3.10 速查

| 主题 | R01 | 判定 | 归属 |
|---|---|---|---|
| 固定点/标量目标 | 不能最小化任何损失 | **修正/否证**：Φ 真但同义反复；R2 实质错误 | D6-03/04 |
| Theorem 3 的 τ=0 | 共线覆盖 τ=0 | **定理确认；R01 命题否证** | D6-11/12/13/14 |
| PE | 经典 PE 不足 | **修正**：只有 PE-2 不足，PE-3 充分 | D6-16…31 |
| Eq.(7) | C 写成 `L(v−ŷ)` | **原稿无误；否证 C 的矩阵化** | D6-01/34–36 |
| Corollary 2 | conditional（缺构造） | **理由否证；原句 conditional，补 X1–X3 后 proved** | D6-37/38/40 |
| `thm:budget` | 未质疑假设表 | **refuted_as_stated / proved_with_H3** | D6-47/51 |
| `364/(545√2)` | `B₁=364/545` | **最终界对；中间常数差 √2** | D6-59 |
| 统一预算 | 暗示可统一 | **否证**：两轨迹两套常数 | D6-48/49 |
| 等距族必要性 | 只用充分方向 | **双向都成立；正交与 |τ|<1 各有代价** | D6-11 |

---

## 4 本轮新增结果（Q3）

| # | 结果 | 来源 | 状态 | 复核 | 能否进正文 |
|---|---|---|---|---|---|
| N1 | PE-1…PE-6 的两两分离（7 条关系） | D1 A3 | proved | D4 | 正文/附录 |
| N2 | **PE-3 ⇒ 几何压缩，任意 m**，`q=(1−μ/(4L²))^{1/2}` | D5 T1 | proved | **NR** | 可，需补审或加脚注 |
| N3 | PE-3 不是恢复的必要条件（分块轨道） | D5 R9 | proved | **NR** | 可（同上） |
| N4 | 每窗满秩不充分（`log t`） | D5 R10 | proved | **NR** | 可（同上） |
| N5 | 二维乘积公式与速率；m=2 时 PE-3⟺PE-6′ | D5 T3 | proved | **NR** | 附录 |
| N6 | 最优压缩因子 `q*` 存在且 <1 | D5 T2 | proved（非构造） | **NR** | 不写 |
| N7 | 两套预算 + 轨迹不可混用 | D3 | proved | D4 | 正文 |
| N8 | 缺口判据 `Δ_bud=‖W_g(I−P_V)‖²`（周期） | D3 | proved/conditional | D4 | 附录 |
| N9 | 无速率的 β 族 | D3 | proved | D4 | 正文一句 |
| N10 | Q 无关性分类（权重只依赖 `(d,τ)`） | D2 | proved | D4 | 正文 Remark |
| N11 | 不存在固定深度 | D2 | proved | D4 | 正文 |
| N12 | `L` vs `L̄` 的 2×2 闭式反例 | D2 | proved | D4 | 附录 |
| N13 | τ=0 解集与两种读法；奇偶解耦 | D1 | proved | D4 | 正文 Remark |
| N14 | Φ 同义反复的定量证据 | D1/D4 | proved | D4 | 仅脚注 |
| N15 | 0.4871 的常数与下界 | R01-B，D6 重算 | proved | **NR** | 附录；进正文前补审 |

**候选**：`E/A/B/C` 的 `paper_candidate*.tex` 全是**候选文本**，未写回 `paper/`。
**无独立复核**：N2–N6、N15；台账 12 条 `not-reviewed`（D6-25…33、57/58/59）。
**不能进正文**：Φ 作为贡献；“只有对称 A 有凸目标”；“不最小化任何损失”；τ=0 共线；“经典 PE 不足”；“PE 必要”；“每窗满秩就够”；“预算给速率/统一速率/几何加速”；“Theorem 3 蕴含算子恢复”；“两套预算可互换”；“原稿 Eq.(7) 漏项 / `thm:budget` 是错定理”；“单一固定深度”；“row-softmax 也 T 层精确”；“9/7 与 0.4871 同一现象”；任何首创。

---

## 5 仍未证明 / 未解决（Q4）

| # | 问题 | 状态 | 为什么不能写 / 需要谁 |
|---|---|---|---|
| 1 | **Task D（D5）与 R01-B 未经第二轮独立复核** | `blocked`（流程） | D4 §8.2 明确未覆盖 D/E；需第二审稿人重推 D5 §2 与 R01-B §4/§6 |
| 2 | row-softmax 在“层数=T、T→∞”的极限 | `unverified` | `ρ(I−L̄_T)` 随 T 变，两极限不可交换；数学合作者 |
| 3 | **`λ=0.4871488244649378…` 无初等闭式** | 未证有/无 | 只有 `λ=(28√109/545)·∏cosΔ_s`，`∏cosΔ_s=0.9082112576552524…` 未求值；数值夹逼≠闭式 |
| 4 | **`364/(545√2)` 的历史出处** | `unverified` | R01 包内无脚本；常数已被复原为 `B₁`，旧推导不可考；作者 |
| 5 | **m>2 的角覆盖刻画** | `blocked`（对象未定义） | m≥3 无标量跨幅；正确推广就是窗口 Gram 下界；合作者 |
| 6 | **噪声 / 多输出** | 未开始 | 全篇依赖 (H3) 无噪声；`y=W_gφ+e` 时极限含累积项；多目标预测未涉及 |
| 7 | **原稿 Table 1 未复现** | 未做 | 只核对 `geometry.csv` 与表中数字一致；未重跑 `d=4, seed 20260919, 16 prompts` |
| 8 | **B-P16** | `conditional` | 原句缺 X1–X3 的显式量词；重写为 D6-37 才 `proved`；作者改一句 |
| 9 | **Q-8 的 √2** | 已定位 | `B₁` 应为 `364/(545√2)`；不影响已写句 |
| 10 | `W_t` 作为算子是否收敛 | `unverified` | 两读法：逐 t 变化（平凡）/ 无极限（无证据，与预算冲突） |
| 11 | PE-5 ⇒ PE-3 | `unverified` | 只证单向；不得写“等价” |
| 12 | 一般（非周期）轨道的乘积投影极限 | `conditional` | von Neumann 型；判据只在周期下成立 |
| 13 | `L=L(T)` 的 T-一致速率 | `conditional` | 无对 `L(T)` 的假设 |
| 14 | PE-3 对“几何”恢复是否必要 | `unverified` | 对收敛不必要已证；对 `Cρ^t` 未定 |
| 15 | novelty / 文献 | `unverified` | 只做题录级 6 条；禁止首创措辞 |
| 16 | `cor:fixedtau` 与 `thm:geometry` 定义域不一致 | 代数部分 `proved` | `τ∈(−1,1)` vs `0<|τ|<1`；编辑决定 + 脚注 |

---

## 6 写作建议（Q5）

**正文（20 条）**：D6-04、11、12、14、17、18、20、23、24、25\*、29\*、30\*、37、40、42、48、49、52、57\*、58。（\* = NR，须加脚注 “proof not independently re-reviewed” 或先补审。）

**附录（19 条）**：D6-01、02、05、19、21、22、27、31、33、35、36、39、43、44、47、50、53、54、56。

**仅脚注（3 条）**：D6-03（Φ，否定句）、D6-15（τ=0 代数可用）、D6-45（τ=0 仅代数与残差极限）。

**暂留（5 条）**：D6-10、28、32、41、60。

**需数学合作者**：D5 §2 全部定理（唯一无第二审稿人的核心）；R01-B §4/§6；Q-2/Q-6/Q-7；Q-11 的编辑决定；Q-12 是否把分离定理放正文。

**需实验**：重跑原稿 Table 1（`d=4, seed 20260919, 16 prompts, 200 位置`）；补 Fig. 1/`normalization.csv` 的生成脚本（401 行数据在包内，无脚本）；噪声鲁棒性曲线；Fig. 1 已由 `make_figure.py` 从精确有理算术重建，可用，但必须与 `9/7` 分开标注。

**需文献**：Q-9，三条线系统检索（projection+PE separation；linear attention as kernel descent；finite-depth exactness）。在此之前摘要与引言**不得**出现 first/novel/new。

---

## 7 四层证据（Q6）

| 层 | 代号 | 内容 | 可否作为本轮结论 |
|---|---|---|---|
| 原稿已有 | **E1** | `eq:direct`(7)、`lem:target`、`prop:counterexample`(9/7)、`thm:budget`、`prop:depth`、`thm:geometry`、`cor:fixedtau`、`prop:attention`、`app:attention`、`app:geometry` | 只能写“原稿陈述”；`thm:budget` 假设表不完整 |
| R01 候选 | **E2** | `CKD_R01_RESULTS_v2.zip` 的 62 条目（A/B/C 三目录，自标 `proved`） | **不继承**；只写“R01 自称” |
| 独立审查发现 | **E3** | (a) `context/INDEPENDENT_AUDIT.md`（F1–F5）；(b) 本轮 `04_INDEPENDENT_REVIEW/`（S1–S10、X-01–06、RC-01–19、76 行矩阵） | 定级的最终依据；冲突以 E3b 为准 |
| 本轮新增 | **E4** | D1/D2/D3/D5/D6 的新陈述、证明、反例、常数 | 分 `proved / NR / candidate` |

| 主题 | E1 | E2 | E3 | E4 |
|---|---|---|---|---|
| 固定点/优化 | 无最优性陈述 | “不最小化任何损失”“只有对称 A 有凸目标” | AUD F1；D4 S2/RC-01：Φ 同义反复、R1/R3 过强 | Φ 真但空；无固定内积梯度流 |
| Theorem 3/τ=0 | `τ∈(−1,1)` | C-P6 覆盖 τ=0 | AUD F2；RC-03/04 复现 rot90 | 一切实 τ；修正共线；奇偶解耦 |
| PE | **无定义** | “经典 PE 不足” | AUD F3；RC-05/06 | 六定义与分离；PE-3⇒压缩（NR） |
| Eq.(7) | 坐标式（正确） | C 写成 `L(v−ŷ)` | RC-08；F5 的矩阵式指 C 的缺口 | 原稿无误；2×2 反例 |
| Cor 2 | 无显式量词 | conditional（缺构造） | S3/RC-09：构造在 A.1，链闭合 | 定理 + 无固定深度（NR 部分） |
| `thm:budget` | 只写 HS | 未质疑 | S4/RC-13：21 vs −1 只违反未写 (H3) | 修补版；双状态 |
| 0.4871 / 364 | 只有 9/7 | T3/T5 | **D4 未覆盖**；D6 重算 | 常数与下界；图重建 |
| 预算 | 抽象恒等式 | `d/(1−τ²)`、缺口 | RC-14/15/17 | 两套预算 + 不可混用 + 无速率 |
| 等距族 | 双向 | 只用充分、误推共线 | RC-03；F2 | 双向 + 正交/`|τ|<1` 代价 |

**混写禁令**：① 不得把 E2 的 `proved` 当 E4；② 不得把 E1 的陈述当已证（`thm:budget` 必须双状态）；③ 不得把“19/19 PASS”当“所有定理都对”（D4 §5 明说代码通过≠证明成立）；④ 不得把 `not-reviewed` 写成“已复核”；⑤ 不得把候选文本当已投稿。

---

## 8 完整性、打包与复跑

**文件角色**：规范交付物为 A/B/C 六件套、D 五件、E 四件；额外文件（`C_budget_scale/{paper_candidate.pdf, README.md, results_manifest.json, check_scale.log, run.log}`；`E_paper_integration/{status_ledger.csv, claims.py, claims.json, notation_map.md, check_claims.py, check_claims_results.json, make_figure.py, make_claim_table.py, build_paper_candidates.py, Makefile, README.md, 00_SUMMARY.md, paper_candidates.pdf, figures/*}`；各任务 `logs/`）用途已在上文列明。

**打包**：`pack_results.py` 生成 `CKD_R02_RESULTS.zip`，写 ZIP 根 `results_manifest.json`；`testzip()` 为 `None`；逐文件 SHA-256 复核通过；`CKD_R02_RESULTS.zip.sha256` 另存。**无绝对路径、无 `..`、无反斜杠成员**（校验输出见 `SMOKE_TEST.log`）。

**解压 smoke test**：把 ZIP 解压到全新临时目录（**无 `paper/`、无 `inputs/`、无网络**），运行 A/B/C/D/E 主脚本 + `build_paper_candidates.py` + `review_checks.py`：**7 次调用全部 exit 0**；`build_paper_candidates.py` 在解压目录内完成两次 pdflatex（20 页 0 overfull）。结论：**解压后的 `results/` 可独立复跑**；`paper/` 不被任何验证脚本依赖。完整输出见与 ZIP 同目录的 `SMOKE_TEST.log`，逐条退出码见 `00_R02_VERIFICATION.csv`。

**已知偏差**（如实记录）：

1. **`claim_evidence_table.md` 与 `claims.py` 单格漂移**：D6-23 的压缩陈述在交付表中被手工缩短（少 “so a permutation-invariant condition … cannot decide recovery”），而 `claims.py`/`status_ledger.csv` 是长版。状态/位置/证据不变（`proved`/正文/confirm）。为保持 D6 交付原样，保留交付版，不覆盖。
2. **`RC-19` 浮点值随平台/BLAS 变**：交付版 `T=40/80/160` 误差 `1.42e−12/2.45e−06/7.3e+06`；重跑 `4.85e−12/8.37e−06/2.49e+07`。RC-19 本就是已标记 needs-fix 的浮点辅助检查，定性结论（大 T 浮点 PASS 无意义）不变；引用只能写“约 10⁶–10⁷”。
3. **原稿不能干净编译**（exit 1，`\date{}`），但产出 7 页 PDF；未编辑。
4. `check_claims_results.json` 一处 `detail` 含旧绝对路径（生成环境残留），不影响判定。
5. `λ` 的“无初等闭式”是“未证有/未证无”，不是“已证不存在”。
6. `results/pack_results.log` 是加入 `00_*` 元文件之前的真实打包运行（70 文件）；最终 ZIP 为 73 文件，自指问题说明见该文件末尾注释与包外 `pack_results.log`。

---

## 9 结论

**可进论文的严格内容**：非梯度流（D6-04）、τ=0 修正（11/12/14）、PE 六条件分离（17…24）、Cor 2 修正定理与无固定深度（37/40）、两套预算与不可混用（48/49/52）、9/7 与 0.4871 区分（58）。

**必须降级或删除**：Φ 作为贡献、τ=0 共线、经典 PE 不足、`L(v−ŷ)` 矩阵化、Cor 2 的“缺构造”理由、统一预算、`B₁=364/545`。

**投稿前必须补**：第二审稿人复核 D5 与 R01-B（Q-10）；重跑 Table 1；系统文献检索（Q-9）。

本报告不声称任何定理“足够新颖”，也不声称原稿已被修正；所有修正只存在于 `results/` 的候选文本中，`paper/` 未被改动。
