# D6 · Task E 交付摘要

**任务**：把已复核的 CKD Round 02 结果整理成论文级候选材料（命题、证明、图注、Claim–Evidence 表），
并优先采纳 D4 的独立复核结论。**未修改 `paper/`；未访问 GitHub/Notion。**

## 1 一句话结论

60 条主张中，**47 条 `proved`、5 条 `refuted_as_stated`、1 条 `refuted`、2 条 `conditional`、
4 条 `unverified`、1 条定义**。其中 **20 条 `proved` 进正文**，19 条进附录，3 条只进脚注，
12 条明确不写入，5 条暂留。所有状态按 D4 的逐条复核重定，不继承平台对 D1/D2/D3 的 `verified`。

## 2 三处最关键的“改写”（D4 直接改变了论文写法）

1. **A1 的重心从“有目标”移到“不是梯度流”。**
   `Φ_CKD(v)=½‖Av−B_Aŷ‖²` 对**任意可逆 A** 都成立，在极小点恒等于 0，不含核、特征、预算中的任何量，
   因此**不能**写成贡献。正文写的是 Theorem 2.4：更新场 `Av−b` 是欧氏梯度场 ⟺ `A=Aᵀ`；
   在任意固定内积下 ⟺ `A` 可实对角化；对 `L`（单位下三角）只有 `L=I` 才可能。故 `L≠I` 时
   **不存在**任何固定内积使其成为梯度流。Φ 只作脚注（Remark 2.3），且以否定句式出现。

2. **Corollary 2 的定级。** 原句（`cor:fixedtau`）按字面是 `conditional`：它把“层数 = 前缀长度 = T”
   写成上标、把 exact prepared token / source-only 写成形容词。补成显式假设 X1–X3 后是
   Theorem 6.1（`proved`），且结论是**网络族** `{N_{d,τ,T}}_T`——Proposition 6.3 否证“单一固定深度”。

3. **原稿 thm:budget 不是“错定理”。** 它的**假设表**缺 exact realizability（`y_t=W_gφ_t`）、`κ_t>0`、`W_0=0`；
   反例（`φ≡1, κ=1, W_g=0, y_t=(−1)^t` 给 `Σr²=21` 而右端 `−1`）证明的是“陈述缺假设”。
   补上后即 Lemma 5.1（`proved`）。原句记 `refuted_as_stated`，修补版记 `proved_with_H3`。

## 3 D4 意见的落实（S1–S10）

| D4 | 问题 | 落实 |
|---|---|---|
| S1 | `L̄` 双义、`Δ` 双义、`D1–D6` 与交付物撞号、`C-P6`/`C-T3` 同名 | 轨迹 S 权重改 `L^{(S)}`；角度 `Δ_ang`、缺口 `Δ_bud`；PE-1…PE-6；R02 标签重命名（`notation_map.md`） |
| S2 | A1-P2 同义反复；R1/R3 定级过强 | Φ 降为脚注 Remark 2.3；R1/R3 改 `refuted_as_stated`；实质结论为 Theorem 2.4 |
| S3 | B-P16 标 `proved` | 改 `conditional`（D6-38）；定理重写为 Theorem 6.1，X1–X3 入假设 |
| S4 | C-P3 写成“定理为假” | 拆为 `refuted_as_stated` / `proved_with_H3`（D6-51 / D6-47） |
| S5 | PE-5 无定理、范数未定 | 固定谱范数；由 D5 T1 补 PE-3 ⇒ PE-5（任意 `m`）；反向标 `unverified` |
| S6 | D2 H1 大 T 仍 PASS | 不引用该数值；有限层精确性只用精确算术 |
| S7 | “空洞地成立” | 改“退化为 `0=‖r_T‖`，在 `r_T≠0` 时为假” |
| S8 | 量词 `v` → `v≠v*` | 已改（Remark 2.5） |
| S9 | C-P1 整条 `conditional` | 拆三部分（等式/周期/一般） |
| S10 | D2 无命题级状态表 | 本包 60 条全部机器可读（`status_ledger.csv`） |

## 4 进正文的 20 条 `proved` 主张

| ID | 主张 | 位置 |
|---|---|---|
| D6-04 | 无固定内积下的梯度流（`L≠I` 时不存在）——A1 的实质结论 | Thm 2.4 |
| D6-11 | `CᵀG_τC=G_τ ⟺ A₂∈O(d), A₁=τ(A₂−I)` 对**一切实 τ**（含 0）成立 | Prop 3.1 |
| D6-12 | 修正共线命题：`τ≠0` 时 `A₁=cA₂ ⟺ Q∈{±I}`，`c=0` 或 `2τ` | Prop 3.2 |
| D6-14 | `τ=0` 的两种读法都失去内容；动力学按奇偶解耦 `p_{t+2}=(Q⊕Q)p_t` | Rem 3.3 |
| D6-17 | PE-3 ⇒ PE-2，`λ_min(S_T/T) ≥ (μ/L)(1−L/T)` | Thm 4.1(a) |
| D6-18 | PE-2 ⇏ PE-3（`log t` 轨道，0.276393 vs →0） | Thm 4.1(c) |
| D6-20 | PE-2 ⇏ PE-4（同一轨道，`ΣΔ²≤π²/6`） | Thm 4.1(d) |
| D6-23 | 置换不变条件不能单独推出恢复（次序反例） | Thm 4.1(f) |
| D6-24 | PE-2 ⇏ 恢复（`‖E_t‖ ≥ e^{−π²/6}‖E_1‖`） | Rem 4.7 |
| D6-25 | PE-3 ⇒ 几何压缩，任意 `m`，`q=(1−μ/(4L²))^{1/2}`；故 PE-3 ⇒ PE-5 | Thm 4.2 |
| D6-29 | PE-3 不是恢复的必要条件（分块轨道，多项式速率） | Prop 4.4 |
| D6-30 | 每窗满秩不充分（`log t`，`inf λ_min=0`） | Prop 4.5 |
| D6-37 | 修正后的 Corollary 2（X1–X3 显式；层数 = T 的族；`Σ‖r‖²≤ed/(1−τ²)`） | Thm 6.1 |
| D6-40 | 不存在与 T 无关的固定深度 | Prop 6.3 |
| D6-42 | 逐层权重不依赖 Q；`W_g` 依赖 Q 但 `‖W_g‖²=d/(1−τ²)` 不依赖 | Rem 6.4 |
| D6-48 | 两套预算（未缩放 `e^{s²}d/(1−τ²)`；归一化 `ed/(1−τ²)`） | Thm 5.2 |
| D6-49 | 两轨迹不可混用：`L=(L^{(S)})^{s²}`；`r₂=2e^{−6}` vs `s r̄₂=2e^{−3/2}` | Prop 5.3 |
| D6-52 | 预算不给速率（对每个 `β>0` 有 `t^{−β/2}` 实例） | Rem 5.6 |
| D6-57 | 预测一致但算子不恢复：`r_t→0`，`‖E_t‖↓λ=0.4871488244…`（R01-B，未经 D4 复核） | Prop 7.1 |
| D6-58 | `9/7` 与 `0.4871` 是不同对象（伴随矩阵不相似） | Rem 7.2 |

## 5 明确不写入的 12 条（完整表见 `paper_candidates.tex` 第 8 节表 2）

`refuted_as_stated` / `refuted`：D6-07（只有对称 A 有凸目标）、D6-08（不最小化任何损失）、
D6-09（只在退化情形重合）、D6-13（`τ=0` 下的共线命题）、D6-34（R01-C 的矩阵形）、D6-51（原稿 thm:budget 字面）、
D6-38（原稿 Cor 2 字面，`conditional`）。
`unverified`：D6-10（`W_t` 算子收敛）、D6-41（row-softmax 的 `lim_T`）、D6-28（PE-5 ⇒ PE-3）、D6-60（novelty）。

## 6 Claim–Evidence 表

`claim_evidence_table.md`（60 行，含精确陈述、假设、状态、证据文件与节、验证脚本与检查 ID、论文位置、D4 判定）；
机器可读同源版本：`status_ledger.csv`、`claims.json`。三者由 `claims.py` 生成。

## 7 证明与验证

- 证明：全部在 `paper_candidates.tex` 附录 A（A.1–A.6），可独立编译。
- 本篇自建检查：`check_claims.py` — **20/20 PASS**（精确有理数 / sympy / mpmath-80；含 9 个反例）。
  覆盖：Eq.(7) 矩阵形、两映射反例、Φ 同义反复、无度量反例、τ=0 反例、共线解集、`log t` 与分块轨道、
  幂零性、row-softmax 常数、台账恒等式、两轨迹常数、HS 常数、字面预算反例、窗口压缩、二维乘积公式、
  `λ` 的 1e−19 夹逼、`9/7` 的逐块恒等式、图数据。
- 上游脚本（只读）：D1 50/50、D2 45/45、D3 50/50、D4 19/19、D5。D4 的 19 项本轮实跑复现。
- 图：`make_figure.py` 用精确有理算术生成 `figures/fig_operator_gap_data.csv`（120 行）再画图；
  图上没有任何数是从渲染图里读回来的。

## 8 编译

```bash
python3 build_paper_candidates.py     # 台账 + 图 + 检查 + 两次 pdflatex
# 或 make all
```

结果：`pdflatex` 两次通过，**20 页，0 个 overfull box，0 个未定义引用**。
article 类，不依赖原论文类文件；无 `lmodern`/`microtype` 依赖。

## 9 未决问题（详见 `open_questions.md`）

Q-1 `W_t` 算子收敛；Q-2 row-softmax 层数=T 极限；Q-3 PE-5⇒PE-3；Q-4 一般轨道乘积投影；
Q-5 `L=L(T)` 速率；Q-6 `m≥3` 角刻画；Q-7 PE-3 对几何恢复是否必要；Q-8 R01-B T5 中间常数差 √2；
Q-9 novelty；**Q-10 Task D 与 R01-B 未经第二轮独立复核**（这是本包唯一没有第二审稿人的内容）；
Q-11 `cor:fixedtau` 与 `thm:geometry` 定义域不一致；Q-12 是否把 R01-B 分离定理放进正文。

## 10 文件角色

| 文件 | 角色 |
|---|---|
| `paper_candidates.tex` / `.pdf` | 主交付：英文命题 + 证明 + 图注 + 插入位置 + 不可写入清单 |
| `claim_evidence_table.md` / `status_ledger.csv` / `claims.json` / `claims.py` | 台账（人读 / 机读 / 单一事实源） |
| `notation_map.md` | 统一符号与旧→新映射（12 组冲突） |
| `related_work_comparison.md` | 定位与差异；novelty 全 `unverified` |
| `open_questions.md` | 12 个未决问题 |
| `check_claims.py` / `check_claims_results.json` | 20 项独立检查 |
| `make_figure.py` / `figures/*` | 图与数据 |
| `make_claim_table.py` / `build_paper_candidates.py` / `Makefile` | 构建 |
