# CKD Round 01 · 最终整合报告（D5）

> 版本：2026-11-25 · 交付物 D5
> 范围：把 D1（材料审读）、D2（Task A）、D3（Task B）、D4（Task C）整合为一个可独立审阅、可重跑的结果包。
> 本报告**不修改** `paper/`，**不把未证结论升级**，**不用摘要替代证明文件**。
> 阅读顺序建议：本报告 §0–§3 → `00_CROSSREF.csv` → 各任务 `statement.md` → `proof.md` → `logs/`。

---

## 0. 结论摘要（逐条带状态，不作总括性断言）

本轮**没有**产生"所有命题均已证明"的结论；准确的说法是：

1. **Task A**（10 条命题 + 精确算例）在本轮给出的假设下**均有逐步证明**（`proved`），
   并给出两条对原稿措辞的**反例式修正**（`refuted` 仅针对被修正的无限定读法，不针对原稿定理）。
   最关键的修正是：行归一化（含 row-softmax）**不改变固定点集合**，而核校正**改变**固定点；
   双头 softmax 分母匹配是**充要条件**问题，失配时固定点方程在目标一侧多出显式项。
2. **Task B** 把"预测残差趋零但算子不恢复"写成定理（`proved`）：
   在 `x_t=47/40−(7/8)5^{−t}` 上 `r_t→0`（`|r_t|≤12·5^{−t}`）而 `‖E_t‖₂↓λ=0.4871488…>0`；
   给出 2 维精确余弦乘积与充要判据；**复原**了候选常数 `364/(545√2)`（等于 `B₁=|E₁w|`，成立但**非锐**）；
   并证明协方差型持续激励不足以保证恢复（`refuted` 的是"PE⇒恢复"）。历史常数 `364/(545√2)` 的**原始出处仍为 `unverified`**。
3. **Task C** 独立复核 Theorem 3（`proved`）并补上原稿证明缺的 `(1,1)` 块（闭式 defect）；
   `B_QG_τ^{−1}B_Q^{⊤}=I/(1−τ²)` 与整族统一预算 `d/(1−τ²)` 成立（`proved`，后者为**原稿未陈述的新增候选**）；
   `cor:fixedtau` 的注意力构造**未给出**，仍为 `conditional`。族内"正预算缺口"的一般判据为 `unverified`。
4. **跨任务一致性**：未发现会使任一已陈述定理失效的数学矛盾。发现 1 处**措辞层冲突**
   （A 说 `W_t`"不收敛为常数"，B 证明它在具体轨道上收敛到 `W_∞≠W_*`）与 3 类**编号/标签不统一**
   （`T3`/`P7–P9` 跨任务重名、证据等级 `L1–L4` 两套定义、B-N3 使用规范外标签 `candidate`）。
   全部登记在 §7 与各任务 `limitations.md` 的"D5 追加记录"中，**未改动任何数学结论**。
5. **可复现性**：全部验证脚本在整合后的目录中重跑通过（A 75/75、B 精确 18/18 + 数值 11/11、C 123/123、
   输入哈希 18/18）；`paper/` 10 个受检文件哈希与 `input_manifest.sha256.json` 全部一致。

状态词只使用规范的五种：`proved` / `conditional` / `refuted` / `unverified` / `blocked`。
**"脚本断言全绿" ≠ "定理已证明"**：脚本只复核代数恒等式与有限前缀；全称结论的依据是 `proof.md` 的解析证明。
逐条映射见 `00_CROSSREF.csv`（48 行，其中 `proved` 38、`refuted` 4、`unverified` 5、`conditional` 1）。

---

## 1. 研究范围、材料版本与来源核验

### 1.1 唯一输入

| 项 | 值 |
|---|---|
| 文件 | `CKD_Round01_DeepSeek_Offline_v2.zip` |
| 上传件 SHA-256 | `637f1e415d5a3dd09a52860b987fbceeda2884b1f47409a5e90f9d9636cfb42c` |
| 大小 / 条目 | 145,093 bytes / 21 个文件 |
| 包内声明版本 | `2026-11-24 · v2 · 未投稿私密稿`（`README_START_HERE.md` L3） |
| 内容哈希核验 | `python verify_inputs.py` → `PASS: 18 fixed input files verified (SHA-256).` |

包内 21 个文件：TeX/Bib 8、CSV 2、MD 5（含 `context/CLAIM_MAP.md`、`tasks/ROUND_01_FULL_SPEC.md`）、TXT 1、JSON 2、PNG 1、PY 2。
`input_manifest.sha256.json` 只覆盖 18 个文件，**未覆盖** `verify_inputs.py`、`pack_results.py` 与 manifest 自身；
manifest 记录的 `source_zip_sha256`（`e89ee07b…`）与上传件容器哈希不符，但 18 个被收录文件逐一匹配——
D1 判定为**重新打包而非内容篡改**（`00_WORK_MAP.md` V-01/V-02）。本轮沿用该判断，并额外记录三个未覆盖脚本的哈希（§14）。

### 1.2 D1–D4 交付物与放置

| 交付物 | 内容 | 放置 | 文件数 |
|---|---|---|---|
| D1 | 材料审读工作表、源审计 CSV、审计脚本与快照 | `results/00_*` | 4 |
| D2 | Task A：`00_SUMMARY.md`、`statement.md`、`proof.md`、`checks.py`、`results.json`、`limitations.md`、`paper_candidate.md`、`run.log` | `results/A_normalization/` | 8 |
| D3 | Task B：`summary.md`、`statement.md`、`proof.md`、`verify_exact.py`、`verify_numeric.py`、`results.json`、`limitations.md`、`paper_candidate.md`、`run_all.py`、`README.md`、`numeric_verify.log`、`exact_verify.log` | `results/B_operator_gap/` | 12 |
| D4 | Task C：`SUMMARY.md`、`statement.md`、`proof.md`、`check_blocks.py`、`results.json`、`limitations.md`、`paper_candidate.md`、`check_blocks.log`、`build_results.py` | `results/C_shared_geometry/` | 9 |

**同名文件判别**：A/B/C 各自都有 `statement.md`、`proof.md`、`results.json`、`limitations.md`、`paper_candidate.md`。
放置时按 **art_ 交付物归属**与**内容指纹**双重判别，不做文件名猜测：
D2 的 `statement.md`（SHA-256 `998185ab…`）进入 `A_normalization/`，D3 的（`ba37ce91…`）进入 `B_operator_gap/`，
D4 的（`7e9f37f7…`）进入 `C_shared_geometry/`；`proof.md` 同理（D2 `b54f13c7…`、D3 `23c51396…`、D4 `3f822b0e…`）。
抽查 8 个交付文件，实测哈希与 `artifact_get` 记录的哈希逐一相符（D1 `00_WORK_MAP.md`、D2 `results.json`/`checks.py`、
D3 `statement.md`/`verify_exact.py`、D4 `proof.md`/`results.json`/`check_blocks.py`）。
**未发生同名冲突或静默丢文件**；`results/A_normalization/results.json` 因 D5 重跑被重新生成，
D2 原始快照保存在 `logs/snapshots_D1_D4/A_results.D2.json`（哈希 `5c6fe340…`）。

### 1.3 与原稿的关系

- `paper/` **未修改**：10 个受检源文件（9 个 TeX/CSV + `references.bib`）SHA-256 全部等于 manifest 记录（§15）。
- 原稿编译状态（引用 D1 §1.6，**未在 D5 重做编译**）：原样 `pdflatex` 失败，唯一阻断错误是
  `paper/ckd_two_lag_revised.tex` L38 `\title{…}\\` 的末尾 `\\`；仅在**工作副本**删除该 `\\` 后可编译
  （7 页，0 error，另有 `No \author given.` 警告）。D5 未修改、未编译 `paper/`。
- 渲染编号（D1 实测）：Theorem 1=`thm:equivalence`、Lemma 1=`lem:target`、Theorem 2=`thm:budget`、
  Theorem 3=`thm:geometry`、Proposition 1=`prop:attention`、Proposition 2=`prop:counterexample`、
  Proposition 3=`prop:depth`、Corollary 1=`cor:porder`、Corollary 2=`cor:fixedtau`。

---

## 2. 三层证据边界（本报告的统一分级）

| 层 | 定义 | 本报告允许的写法 | 本轮对应内容 |
|---|---|---|---|
| **E1 原稿已有** | `paper/` 内有定理/引理环境，**且**给出证明或明确论证 | "原稿定理 X（证明强度：完整/要点式/构造说明）" | Thm 1、Lemma 1、Thm 2（完整）；Thm 3（完整，但原稿漏核 `(1,1)` 块，D4 补，见 F9）；Cor 1、Prop 3、Cor 2（要点式）；Prop 1（构造说明，无 proof 环境）；`L` 与 `L̄` 同固定点（无环境断言） |
| **E2 本轮候选** | 由 D2–D4 独立证明或独立否证；**此前不在原稿** | "本轮证明：…（`proved`）" / "本轮否证：…（`refuted`）" / "`conditional`/`unverified`" | A 的四格分类、P3/P5/P6/P7/P9；B 的分离定理、余弦判据、常数复原、PE 反例；C 的闭式 defect、B1/B2、统一预算、G7 |
| **E3 历史实验** | 只存在于 `evidence/` 的一次性数值产物 | "某次有限运行的观测；不作证明、不作否证" | 旧 Fig.12 JSON/PNG（`0.4871488…`、`1.242686…`、`0.908211…`）；`normalization.csv`/`geometry.csv` 是**原稿插图数据**，不是历史包 |

**分级纪律**（本轮执行情况）：
- 没有任何 E3 观测被写成 E1/E2 的证明；旧 JSON 的 `0.4871488…` 只在 B 的 `proof.md §11` 作为一致性检查。
- 没有任何 E2 结果被写成 E1；报告与论文建议中凡引用 E2 均标"本轮"。
- **证据等级编号冲突（必须知道）**：D1 用 L1/L2/L3 表示"原稿/本轮候选/历史实验"；
  D2 与 D4 用 L1/L2/L3/L4 表示"原稿已证/原稿要点式/本文独立证明/本文候选"。
  两者**同号不同义**（例如"D1 的 L3"是历史数据，"D2 的 L3"是独立证明）。
  本报告因此**不使用 L 编号**，只用 E1/E2/E3 与五个状态词。该冲突已登记（`A_normalization/limitations.md` D5-A-03）。

---

## 3. 全局符号与编号对照（跨任务阅读前必读）

### 3.1 同名不同义 / 同义不同名

| 对象 | 原稿 | Task A | Task B | Task C | 处理 |
|---|---|---|---|---|---|
| pair 状态 | `p_t=(x_t,x_{t−1})` | 同 | 同 | 同 | 一致 |
| 自核 | `κ_t=K(p_t,p_t)` | 同 | `κ_t=‖p_t‖²`（线性核特例） | `κ_t=e^{s_τ²}`（度量指数核） | **同一记号，三种核**；不可互换 |
| 目标算子 | `W_g`（HS） | `W_g`（仅引用 budget 时） | **`W_*`**（1×2 行向量） | `W_g`（HS） | `W_*` 是 `W_g` 在 B 的实例上的具体化；**不混写** |
| 在线算子 | `W_t=Σ_{s≤t}c_sr_sφ_s^*` | 同（任意 `c`） | 同，`c=1/κ` | `W_N`（`c=1/κ`） | 一致；B 的 `W_t` 是 A 的 `c=1/κ` 特例（D5 X1 逐位验证） |
| 残差 | `r_t=y_t−v_t^*` | 同 | `r_t=y_t−W_{t−1}p_t` | 同 B | 同一量 |
| 列标度 | `c_t`（`c=1`→raw；`c=1/κ`→source） | `C=diag(c_t)` | 隐含 `c=1/κ` | 隐含 `c=1/κ` | 注意 `c` 又与 B-T6 的族常数 `c`（`x_t=c−bρ^t`）、C §5.10 的输出缩放 `c` 冲突 |
| 行标度 | `d_t` | `D=diag(d_t)`；`d_t` 只影响对角 | — | — | 与维度 `d` **同字母**，务必区分 |
| 伴随矩阵 | `C=[[A_1,A_2],[I,0]]` | — | `A_1=6/5, A_2=−1/5`（标量） | `C`；`A_1=τ(Q−I), A_2=Q` | `A_{t,s}`/`A`（注意力矩阵）与 `A_1,A_2`（lag 算子）**同字母** |
| 白化矩阵 | `R=G_τ^{1/2}` | — | — | `R=G_τ^{1/2}` | 与 `cor:porder` 的状态上界 `R` **同字母**；与 B 的 `R`（无）无关 |
| 指数核参数 | 原稿只写 `κ_t=e` | — | — | `β:=s_τ²`，`κ_t=e^β` | spec 的 `e^β` 原稿无定义；C 给出定义（`app:geometry` 只给 `e`） |
| 前缀/位置数 | `T`（前缀）、`n`（层） | `T`（前缀） | `T=400`（位置数）、`t`（更新序号） | `T`（前缀/层） | 同一字母三种量；B 的 `updates=399` 对应 `T=400` 个位置（D1 V-12） |

### 3.2 编号碰撞（**高风险**）

| 编号 | 在 A 中 | 在 B 中 | 在 C 中 | 在原稿中 |
|---|---|---|---|---|
| `P1…P6` | A-P1…A-P6（固定点/四格/双头） | — | C-P1…C-P6（欧氏正交/defect/解集/动力学/共线） | — |
| `P7,P8,P9` | A-P7（失配项）、A-P8（温度极限）、A-P9（实现对象） | B-P7（PE 反例）、B-P8（充分条件）、B-P9（confinement） | — | — |
| `T1…T6` | — | B-T1…B-T6（轨迹/递推/分离/余弦/下界/参数族） | `T3` = **原稿 Theorem 3** | — |
| `T3` | — | **分离定理** | **伴随等距** | `thm:geometry` |
| `Theorem 2` | — | 指 `thm:budget` | 指 `thm:budget` | `thm:budget` |

因此：**任何跨任务引用都必须带前缀**（`A-P3`、`B-T3`、`C-T3`、`paper Thm 3`）。
单独打开某个目录时，该目录内的裸编号只在该目录内有意义。D5 已在 `00_CROSSREF.csv` 与本报告中统一加前缀，
并在 B/C 的 `limitations.md` 追加记录（D5-B-02、D5-C-02）。

---

## 4. Task A：固定点目标、四种归一化、双头构造（D2）

**文件**：`A_normalization/{00_SUMMARY.md, statement.md, proof.md, checks.py, results.json, limitations.md, paper_candidate.md, run.log}`
**验证**：`checks.py` 75 条断言（FP64 + `Fraction` 精确算例），D5 重跑 75/75 PASS，退出码 0（`logs/A_checks.log`）。
**与 `paper/` 的接口**：`lem:target`（式 11）、`prop:attention` + `app:attention`、`prop:depth`、式 (7)/(6)/(10)。

### 4.1 核心命题与状态（完整假设见 `statement.md` §1.2 A1–A6）

| 编号 | 命题（压缩） | 关键假设 | 状态 | 证明 | 主要修正/含义 |
|---|---|---|---|---|---|
| A-P1 | 固定点唯一，`v*=y−C^{−1}K^{−1}κCy`；`K(c⊙r)=h`，`h_t=κ_tc_ty_t`；`W` 递归同式(11) | A1 严格正自核、A2 因果下三角、A3 `d,c>0`、A4 有限前缀 | `proved` | `proof.md §2` | 独立复推 `lem:target` 并**推广到任意 `c`**；显式说明 `d_t` 只在对角、不进入固定点 |
| A-P2 | 任意正对角 `R`：`FP(RA)=FP(A)`；故 `D1=D2`、`D3=D4`、混合次序 `Ã` 与 D3 同固定点 | 同上 | `proved` | `§3` | 把原稿"正行标度不改变三角方程"加强为**任意正左对角**，并给出四格配对 |
| A-P3 | `v_src−v_raw=[K^{−1},diag κ]y=Σ_{s<t}(K^{−1})_{ts}(κ_s−κ_t)y_s`；相等 ⇔ 交换子为 0 | 同上 | `proved` | `§4` | 核校正**改变固定点**；`T=2` 充要条件 `K_{21}=0` 或 `κ_1=κ_2`；一般位置下 ⇔ `c` 为常数 |
| A-P4 | `v^ℓ−v*=(I−ηA)^ℓ(v^0−v*)`；收敛 ⇔ `max_t|1−ηA_{tt}|<1`；幂零 ⇔ `ηA_{tt}≡1` | 同上，`η>0` | `proved` | `§5` | `A=L`：`η=1` 幂零，`ℓ≥T`（`v^0=0` 时 `T−1`）达固定点；`A=L̄`：`0<η<2` 收敛但**不幂零** |
| A-P5 | `Ā_{tt}=A_{tt}/Σ_rA_{tr}`；`A≥0` 时 `∈(0,1]`；有符号核时可 `>1` 或 `≤0`，迭代发散而固定点不变；行和为 0 时未定义 | 同上 | `proved`（含精确反例 C1/C2） | `§6` | **修正**原稿 L100–101 的无限定句；见 `limitations.md` S1 |
| A-P6 | 双头分母 `Z^−_t=Z^+_t ∀t ⇔ τ_+=τ_−` 且 `b_t=u^−_{tt}`（`T≥2`，分数开集） | (H1) 键平移协变、(H2) BOS 槽、(H3) 温度 | `proved` | `§7` | 把 `app:attention` 的"因为 `h̃_{tt}=0`"从**充分**升级为**充要** |
| A-P7 | 失配时 `Wv*=R𝒲ŷ`，`R=diag(Z^−/Z^+)`，多出 `(ρ_t−1)Σ_{s<t}W_{ts}y_s` | 同 P6，允许 `ρ≠1` | `proved` | `§8` | 常数但错误的 `ρ` 把固定点**整体缩放**，不是零操作 |
| A-P8 | `ρ_t=1+(u_{tt}−b)/(τt)+O(τ^{−2})`；低温极限可为 0/1/∞ | 有界分数 | `proved` | `§9` | 高温只一阶消失；低温"遮蔽"≠匹配 |
| A-P9 | 指数头权重恒 `>0`；可实现判据 `log K_{ts}=a_t+β_s+⟨q̃_t,k̃_s⟩`；线性核 `d≥2` 不可实现；`source` 分数恰可实现 | — | `proved` | `§10` | raw/row(raw) 在**指数核**下可用**增广 BOS**实现（误差 <1e−12），故核校正的必要性不在"可实现"而在"拟合目标" |
| A-P10 | 零核/部分零对角/秩一核/重复特征值/`ηA_{tt}=2` 边界 | — | `proved` | `§11` | 秩一核把固定点压成 lag-1 预测器 |
| A-EX | 2×2 四格与 3×3 深度的**有理数**精确解 | — | `proved` | `proof.md §12`；`results.json exact_results` | 满足 spec"独立求解矩阵、不只打印模拟值" |

### 4.2 Task A 的负结果与边界

- **两条 `refuted`（针对读法，不针对原稿定理）**：A-REF-1 = 原稿"row-normalized 正对角 ≤1"的无限定读法；
  A-REF-2 = "任意未经校正的双头自动实现 raw row-softmax"。
- **固定点不是最优解、不是算子恢复、不是有限深度**（`limitations.md` §1）；所有命题均为**有限前缀**。
- **反例**：C1 有符号核 `K̄_{22}=5/2`、`ρ(I−K̄)=3/2`、`η=1` 发散而固定点仍为 `−3/5 y_1`；C2 行和为 0 未定义；
  C3 未校正失配 `κ_t−e^b`；C4 `a^⊤b=−4` 负权不可实现；C7 秩一核；C8 `ηA_{tt}=2` 不收敛；C11 低温遮蔽。
- **失败尝试（如实记录）**：把 (7) 误向量化为 `A(v−ŷ)`（固定点系统性偏移）；温度检验用 `b=0` 得到平凡匹配；
  误以为 `row(L)=row(K)`；误以为 `T−1` 层不够；秩一核零残差条件写错；用非单位对角 `K` 检验 `T` 层终止。
- **未解决**：Q1 变分/最优性刻画；Q2 无穷前缀极限；Q3 列标度可吸收性的完整分类；Q4 失配迭代的收敛性；
  Q5 开集假设是否本质；Q6 多头/可学习温度。

---

## 5. Task B：预测一致性与算子恢复的分离（D3）

**文件**：`B_operator_gap/{summary.md, statement.md, proof.md, verify_exact.py, verify_numeric.py, results.json, limitations.md, paper_candidate.md, run_all.py, README.md, numeric_verify.log, exact_verify.log}`
**验证**：`verify_exact.py`（纯 `Fraction`）18/18；`verify_numeric.py`（FP64，seed 20261124）11/11；
`run_all.py --skip-run` 汇总 `results.json`。D5 重跑全部退出码 0（`logs/B_verify_exact.log`、`logs/B_verify_numeric.log`、`logs/B_run_all.log`）。

### 5.1 对象纪律（本轮最重要的一条防错）

包内存在**两个不同的 AR(2) 对象**：

| | (i) 原稿 `prop:counterexample` | (ii) Task B / 旧 Fig.12 |
|---|---|---|
| 递推/初值 | `x_{t+1}=−x_t−x_{t−1}`，`x_0=1,x_1=2` | `x_{t+1}=(6/5)x_t−(1/5)x_{t−1}`，`x_0=3/10,x_1=1` |
| 归一化 | 未归一化（`A_{ts}=p_t^⊤p_s`） | 源归一化（`A_{ts}=p_t^⊤p_s/κ_s`） |
| 现象 | 残差 `→9/7≠0` | 残差 `→0` 但算子误差 `→0.4871488…` |

Task B 只处理 (ii)；两者**不可由相似变换联系**（特征多项式 `λ²+λ+1` vs `(λ−1)(λ−1/5)`，`statement.md` §1.3）。
D5 独立复核：`x_{t+1}=x_t−x_{t−1}` 之类的猜测**不是** (ii)；任何把 `9/7` 写进 Task B 的段落都是对象错位。

### 5.2 核心命题与状态

| 编号 | 命题（压缩） | 状态 | 证明/证据 |
|---|---|---|---|
| B-T1 | `x_t=47/40−(7/8)5^{−t}`；`3/10≤x_t<47/40`；`p_1,p_2` 满秩（`det=329/500`） | `proved` | `proof.md §2`；E1–E4 |
| B-T2 | `r_t=E_{t−1}p_t`；`E_t=E_{t−1}(I−u_tu_t^⊤)`；`Σr_t²/κ_t=‖E_0‖²−‖E_N‖²` | `proved` | `§3`；E5–E8 |
| B-T3 | **分离定理**：`r_t→0`（`|r_t|≤12·5^{−t}`）而 `‖E_t‖₂↓λ=0.4871488244649378…>0` | `proved` | `§4`；E5–E18；λ 由 60 位有理夹逼 |
| B-T4 | 2 维 `‖E_t‖₂=‖E_1‖₂∏_{s<t}|cosΔ_s|`；`恢复 ⇔ ΣΔ_s²=∞` | `proved` | `§5`；E13 |
| B-T5 | `‖E_t‖₂≥364/(545√2)=0.4722694…`（全 `t≥1`）；常数 = `B₁=|E_1w|`；**非锐**（锐常数是 `λ` 且不可取等） | `proved` | `§6`；E9–E12、E14 |
| B-T6 | 族 `x_t=c−bρ^t`（`c>b>0,0<ρ<1`）：逐点 `λ>0`、无恢复；`E_1=0` 刀锋不可能 | `proved` | `§7`；N4/N10 |
| B-REF-1 | 族上**一致**正下界 `inf λ>0` | `refuted` | `§7(6)`；N5 |
| B-P7 | 协方差 PE（`λ_min≥0.276`）**不**保证恢复（`φ_t=log t`） | `proved` | `§8.1`；N7/N8 |
| B-P8 | 角度覆盖/块压缩 ⇒ 几何速率恢复 | `proved` | `§8.2`；N6 |
| B-P9 | 一般维数：子空间 confinement ⇒ 不恢复（充分条件形式） | `proved` | `§8.3`（无脚本，纯解析） |
| B-N1 | `364/(545√2)` 的**历史出处** | `unverified` | 包内无脚本/推导（D1 V-11）；常数本身已复原为 `B₁` |
| B-N2 | 旧 JSON 字段 `final_block_min_eigenvalue` 等定义 | `unverified`（`block_min_eigenvalue` 一项 `blocked`） | `limitations.md §3`；`projection_product_norm` 已精确复原 |
| B-N3 | 新颖性 | `unverified`（D3 原写 `candidate`，见 §7 F4） | `limitations.md §5` |

### 5.3 与原稿定理的关系

- **`thm:budget` 仍成立并被锐化**：本系统中 `Σ_{t≥1}r_t²/κ_t=37/25−λ²=1.2426860228…`，
  原定理的 `≤` 在此**严格**，缺口 `λ²` 就是持续算子误差的平方（`proof.md §4.4/§9`）。
  引用时必须补上原稿未明写的两个假设：可实现性 `y_t=W_gφ_t` 与 `κ_t>0`（D1 V-17）。
- **该 AR(2) 不在 `thm:geometry` 族内**：`|A_2|=1/5∉{±1}`；D5 X7 独立测得 `min_τ‖C^⊤G_τC−G_τ‖_F=1.110>0`，
  `τ=1/2` 时为 3.050（与 D4 H7 一致）。
- **`prop:counterexample` 是对照而非同一命题**：把源归一化用于其 3-周期轨道会**精确恢复** `W_*=(−1,−1)`
  （N6），正好说明"角度覆盖"而非"协方差"决定恢复。

### 5.4 数值地位

`0.4871488…`、`1.242686…`、`0.908211…` 只作一致性检查；定理不依赖它们。λ 的每一位由精确无穷乘积
`(28√109/545)∏cosΔ_s` + 有理夹逼（宽度 <1e−50）给出，但**无已知初等闭式**（PSLQ 无结果，不是"不存在"的证明）。
旧 Fig.12 `degenerate_coverage` 被 16 位复现；`persistent_coverage` 的递推**未记录**，只能"猜测性一致"，未当复现。

---

## 6. Task C：二阶几何与共享任务族（D4）

**文件**：`C_shared_geometry/{SUMMARY.md, statement.md, proof.md, check_blocks.py, results.json, limitations.md, paper_candidate.md, check_blocks.log, build_results.py}`
**验证**：`check_blocks.py` 123 条符号/数值断言 123/123；`build_results.py` 重建 `results.json` 并复核 `paper/` 哈希；
D5 重跑均退出码 0（`logs/C_check_blocks.log`、`logs/C_build_results.log`）。

### 6.1 核心命题与状态

| 编号 | 命题（压缩） | 状态 | 证明 |
|---|---|---|---|
| C-T3 | `C^⊤G_τC=G_τ ⇔ A_2^⊤A_2=I_d` 且 `A_1=τ(A_2−I_d)`（`τ∈(−1,1)`，实方阵） | `proved` | `proof.md §3`（原稿缺口 G1 由闭式 defect 填平） |
| C-P1 | `C^⊤C=I_{2d} ⇔ A_1=0, A_2∈O(d)` | `proved` | `§2` |
| C-P2 | 闭式 defect：若 `A_1=τ(A_2−I)`，则 `C^⊤G_τC−G_τ=[[τI],[I]](A_2^⊤A_2−I)[τI,I]` | `proved` | `§3.1`（新） |
| C-P3 | 解集 `={(τ(Q−I),Q):Q∈O(d)}`，微分同胚于 `O(d)`，维数 `d(d−1)/2` | `proved` | `§3.3` |
| C-P4 | 每个成员 `det C=±1`，与正交阵相似 ⇒ 可对角化、谱在单位圆、保体积 | `proved` | `§3.4`（新） |
| C-P5 | `|τ|<1` 恒可对角化；`|τ|=1,Q=−I` 时 `C` 不可对角化且轨道 `~t` 无界 | `proved` | `§3.5`（新） |
| C-P6 | 族内 `A_1∝A_2 ⇔ Q∈{I,−I}` | `proved` | `§3.6`（新） |
| C-G1…G5 | `G_τ` 的谱/正定/仿射/无 Loewner 单调；和差分解与显式 `R`；`RCR^{−1}∈O(2d)`；轨道能量与 `κ_t=e^{s_τ²}`；重参数化律 `S^{−⊤}G_τS^{−1}` | `proved` | `§4.1–4.4` |
| C-G6 | `G_τ` **不是**参数/Fisher/数据度量，而是状态空间固定度量 | `proved`（否定性） | `§4.5` |
| C-G7 | 整族公共对称不变型恰为 `ℝG_τ`（单成员可更大） | `proved` | `§4.6`（新） |
| C-B1 | `B_QG_τ^{−1}B_Q^⊤=I_d/(1−τ²)` | `proved` | `§5.1` |
| C-B2 | `‖B_QR^{−1}‖_F²=‖W_g‖²_HS=d/(1−τ²)`，与 `Q` 无关 | `proved` | `§5.2` |
| C-B3 | 统一预算 `Σ_{t≤N}‖r_t‖²/κ_t≤d/(1−τ²)`，`Σ_{t≥1}‖r_t‖²≤e^{s_τ²}d/(1−τ²)`，`‖r_t‖→0` | `proved`（显式条件下的命题；**原稿未陈述的新增候选**） | `§5.3–5.4` |
| C-B4 | 缺口 `Δ=lim_N‖W_g−W_N‖²_HS≥0`；等号 ⇔ 算子恢复 | `proved`（等式部分） | `§5.5` |
| C-U1 | 族内**严格正**缺口的一般判据 | `unverified` | 仅有等式与单例 G3 |
| C-C2 | `cor:fixedtau`：存在参数只依赖 `(d,τ)` 的 prepared-token 构造 | `conditional` | `§6`；构造与误差界原稿未给 |
| C-REF-1 | "核校正/等距族是**必要**机制"的读法 | `refuted` | `§6.3`（充分非必要） |
| C-U2 | 速率 / "几何使收敛更快" | `unverified` | `§5.7` |

### 6.2 Theorem 3 的证明缺口

原稿 `app:geometry` 在代换 `A_2=Q, A_1=τ(Q−I)` 后只核对到 `(2,2)` 与 `(1,2)` 块，
**没有核对 `(1,1)` 块**（D1 V-16 / D4 G1）。C 的闭式 defect 表明该块恒等于 `τ²(A_2^⊤A_2−I)`，
由 `(2,2)` 自动为零，故缺口可补、结论为真。D5 复核 `check_blocks.py` A1/A2/B1–B3/C-*/D1–D4 全部 PASS。

### 6.3 反例与边界

`|τ|=1,Q=−I`：`C` 有 Jordan 块、轨道 `|x_t|=t−1→∞`（H3）；零系统 `C` 幂零（H6）；
`d=1` 欧氏族只剩 `x_{t+1}=±x_{t−1}`（H1/H2）；族内 `A_1∝A_2` 仅 `Q=±I`（H5）；
族内常数自核仍可 `Δ>0`（G3：`r_t→0` 而 `Δ≈0.3863`）。Table 1 只按文本**重建**（K1），
与论文同量级但**不是逐位复现**（无生成脚本、无逐 prompt 数据，D1 V-13/V-14）。

### 6.4 与 Task A/B 的边界

- Task B 的 AR(2) **不在** C 的族内（`|A_2|=0.2`），B 与 C 的预算"结构相同、常数不同"：
  B 的 `‖W_*‖²=37/25`，C 的 `d/(1−τ²)`。
- 族内 `κ_t≡e^{s_τ²}` 为常数，按 A-P3(ii) 此时 `FP(raw)=FP(source)`——列校正只是常数重标度。
  这与 C-REF-1（等距族充分非必要）及 A-P9(vi) 一致，**不是矛盾**；若 A、C 同时入稿应加一句说明。
- `cor:fixedtau` 只要求 `‖r_T‖→0`，不需要算子恢复，故与 B 的"残差趋零但算子不恢复"不冲突。

---

## 7. 跨任务一致性审计

审计脚本 `00_cross_task_check.py`（8 项，全部 PASS，输出 `00_cross_task_check.json`；日志 `logs/00_cross_task_check.log`）。

| ID | 检查 | 结果 |
|---|---|---|
| X1 | A-P1 取 `c=1/κ` 与 B(2.1) 的更新在 B 的轨道前 14 步是否逐位相同 | **相同**（`Fraction`，`max|ΔW|=0`） |
| X2 | A-P3 的 `[K^{−1},diag κ]y` 是否等于 `v_src−v_raw` | **相等**（精确，最大差 0）；该差非零 ⇒ 核校正确实改变固定点 |
| X3 | 源归一化前缀固定点是否等于 `W_*p_t` | **不等**，最大差 1.14 ⇒ 固定点 ≠ 算子恢复 |
| X4 | C-B1 在 `d∈{1,2}`、`τ∈{0,0.4,−0.7}`、正交 `Q` 上 | 最大误差 `2.2e−16` |
| X5 | C-B2/B3：`‖B_QR^{−1}‖²=d/(1−τ²)` 与族内累计预算 | `1.190476=1.190476`；`T=400` 预算 `0.7294≤1.1905` |
| X6 | B 的 `37/25−λ²` 是否复现历史预算 `1.2426860228224292` | **差 0**（双精度显示） |
| X7 | B 的 AR(2) 是否在 C 的族内 | **不在**：`min_τ` defect `1.110>0`，`τ=1/2` 为 `3.050` |
| X8 | 状态词 census | `proved` 94、`refuted` 19、`unverified` 19、`conditional` 18、`blocked` 6、`candidate` 7（含图例行与 D5 追加记录） |

### 7.1 发现

- **F1（唯一的实质措辞冲突）**：A-P1 的"含义"段写 `W_t`"即使在深度固定点也不收敛为常数"；
  B-T3/T6 在具体轨道上证明 `W_t→W_∞≠W_*`（收敛，但到错误的算子）。
  两者不是数学矛盾，但 A 的句子作为一般陈述**过强**。已登记 `A_normalization/limitations.md` D5-A-01，
  并列入 §12 待合作者判断（Q4）。未改 A 的原文与公式。
- **F2（对象/定理不混用）**：B-T3 ≠ C-T3；B 的线性核实例不是 attention 可实现对象（A-P9）；
  C 的族用度量指数核。三份材料在这一点上**互相一致**，D5 X7 与 A-P9 独立支持。
- **F3（预算符号/常数一致）**：原稿 `Σ‖r_t‖²/κ_t≤‖W_g‖²`、`Σ‖r_t‖²≤κ_max‖W_g‖²`；
  C-B3 取 `‖W_g‖²=d/(1−τ²)`、`κ_max=e^{s_τ²}`；B 取 `‖W_*‖²=37/25`、缺口 `λ²`。
  三处是同一恒等式在不同实例上的取值，**符号与量纲一致**（X5/X6）。
- **F4（标签不统一）**：D3 给 N3（新颖性）的状态词是 `candidate`，不在规范五种内。
  D5 在 `00_CROSSREF.csv` 记为 `unverified`，并在 `B_operator_gap/limitations.md` D5-B-01 说明；
  **未改动 D3 正文**。这是标签统一，不是内容改判。
- **F5（编号/等级冲突）**：`T3`/`P7–P9` 跨任务重名（§3.2）；证据等级 `L1–L4` 两套定义（§2）。
  处理：报告与 CSV 全部加前缀；报告弃用 L 编号。
- **F6（A×C 的交界，非矛盾）**：族内 `κ` 常数 ⇒ A-P3(ii) 给出 `FP(raw)=FP(source)`。
  这是 A 的"κ 常数 ⇒ 列校正可吸收"在 C 的族上的实例，与 C-REF-1 相容。
- **F7（A-P5 / C-REF-1 / B-REF-1 的 `refuted` 均指"读法"）**：三者否证的都是原稿或任务文本的
  **无限定/必要性读法**，不是原稿的定理陈述。报告中凡 `refuted` 均已写明被否证的具体句子。
- **F8（数值尾位差）**：D1 的 FP64 复算给出 `0.4871488244649379`，B 的 60 位夹逼给出
  `0.4871488244649378…`；这是双精度最后一位的舍入，不是分歧（差 <1e−16）。
- **F9（证明强度评级不一致）**：D1 把 Theorem 3 的原稿证明评为"完整"（`00_WORK_MAP.md` L1-08），
  而 D4 细读发现 `app:geometry` 的 `⟸` 方向只写"substituting returns `G_τ`"、**未核对 `(1,1)` 块**（D4 G1）。
  D5 采信 D4 的具体缺口定位（有式可查），并把 C-P2 的闭式 defect 视为补证；这不改变定理真值，
  但改变"原稿证明是否完整"的评级。报告 §2 已按后者标注。

### 7.2 结论

**未发现会使任一已陈述定理失效的数学矛盾。** 需要处理的只有：1 条措辞过强（F1）、
1 个规范外标签（F4）、编号/等级的可读性问题（F5）、以及 D1 与 D4 对 Theorem 3 证明强度的评级差异（F9）。
四项均已留下可追踪记录，且未改动任何证明或结论。

---

## 8. 已解决 / 未解决 / 失败尝试

### 8.1 本轮已解决（E2，`proved`）

1. 四格（raw / row(raw) / source / row(source)）的固定点分类：两组配对恒等式 + 列方向的精确差（A-P2/P3）。
2. 双头 softmax 分母匹配的**充要条件**与失配项（A-P6/P7），并纠正"未校正双头自动实现 raw row-softmax"。
3. "预测一致 ≠ 算子恢复"的严格定理、2 维余弦判据与显式极限算子（B-T2/T3/T4/T6）。
4. 候选常数 `364/(545√2)` 的**数学复原**（`=B₁`）与非锐性（B-T5）。
5. "协方差 PE ⇒ 恢复"的显式反例（B-P7）。
6. Theorem 3 的缺口补齐（闭式 defect）与族结构（解集 ≅ `O(d)`、动力学、`|τ|=1` 边界）（C-T3/P2–P6）。
7. `B_QG_τ^{−1}B_Q^⊤=I/(1−τ²)` 与整族统一预算常数（C-B1/B2/B3）。

### 8.2 仍未解决（`unverified` / `conditional` / `blocked`）

| 项 | 状态 | 卡在哪里 | 位置 |
|---|---|---|---|
| A：固定点的变分/最优性刻画 | 未解决 | 找不到标量势；不建议在论文暗示 | `A/limitations.md` Q1 |
| A：无穷前缀极限与 `T→∞` 交换 | 未解决 | 只有 `Σ‖r_t‖²<∞`，不控制 `v*_T` | Q2 |
| A：列标度可吸收性的完整分类 | 未解决 | 只有充分条件与一般位置充要条件 | Q3 |
| A：失配迭代的收敛性 | 未解决 | `ρ_t` 同时改目标项，谱分析非纯三角 | Q4 |
| B：`364/(545√2)` 的历史出处 | `unverified` | 包内无脚本/推导 | B-N1 |
| B：`final_block_min_eigenvalue` 的定义 | `blocked` | 历史定义缺失且无原始序列 | B-N2 |
| B：噪声、`η≠1`、多输出 | 未开始 | 恒等式失效，需新引理 | B §7 |
| B：λ 的初等闭式 | 未知 | PSLQ 无结果（不构成不存在证明） | B §10 |
| C：族内正缺口的一般判据 | `unverified` | 需刻画 `∏P_t` 的像空间 | C-U1 |
| C：`cor:fixedtau` 的构造与误差界 | `conditional` | 原稿未给显式 q/k/value 与界 | C-C2 |
| C：速率 / "几何更快" | `unverified` | 预算只给能量上界 | C-U2 |
| C：字面 Transformer 的 looped 语义 | 未验证 | 建模假设，非数学定理 | C §6.2 |

### 8.3 失败尝试（全部保留在原文件，不隐藏）

- **A**：6 条（误向量化 `A(v−ŷ)`、温度检验平凡匹配、`row(L)=row(K)`、`T−1` 层判断、秩一核条件、非单位对角 `K`）。
- **B**：6 条（λ 闭式、PE⇒恢复、族上一致下界、一般 confinement 定理覆盖本系统、`block_min_eigenvalue` 复现、
  统一 `9/7` 与 `0.4871`）。
- **C**：5 条（张量变换律写成 `S^⊤GS`、单成员不变型唯一性、族内必然 `Δ=0`、欧氏条件可扰动放宽、未复现 `normalization.csv`）。
- **D5 自身**：① 首次 `run_all.py` 因 `results/` 不存在而失败，且 `verify_exact.py` **静默吞掉写文件错误仍退出 0**
  （已记录为 D5-B-05，属脚本健壮性缺陷）；② 交叉检查 X5 首次用 Cholesky 因子冒充对称平方根，得到 1.2885 的错误值，
  改正后与 C 的 1.190476 一致（D5-C-03）。两者都不影响任何结论，且都已写入对应 `limitations.md`。

---

## 9. 证明可靠性评估

### 9.1 完整、可独立核对的解析证明

- **A**：A-P1–A-P4、A-P6、A-P8、A-P10 为初等有限维代数，逐步可查；A-P5 为"命题 + 精确反例"；
  A-P7/A-P9 为显式构造与判据证明。`checks.py` 的 `Fraction` 路径对 2×2/3×3 给出精确解，排除"浮点巧合"。
- **B**：B-T1–B-T6 全部解析（归纳 + 单调收敛 + 精确常数）；B-P7–B-P9 为构造/级数判据/望远镜界。
  λ 的数值由**有理夹逼**支撑，且夹逼前提（单调性）已在 `proof.md §4/§6` 证明。
- **C**：C-T3/P1–P6/G1–G5/G7/B1–B4 均为逐块代数，维度与转置方向逐式标出；`check_blocks.py` 用符号矩阵
  （`d≤3`）与精确有理实例复核，一般 `d` 由代数给出、不依赖维数。

### 9.2 依赖未证/缺失材料的部分

| 结论 | 依赖 | 影响 |
|---|---|---|
| C-C2（`cor:fixedtau`） | 原稿**未给出**的 prepared-token 构造与误差界；字面 looped-attention 语义 | 只能 `conditional` |
| C-B3（统一预算） | `thm:budget`（原稿完整）+ C-B2（已证）+ 度量指数核/精确线性目标/固定点 | 作为**条件命题**成立；原稿未陈述，属新增候选 |
| B-N1/N2 | 历史脚本与字段定义（包内不存在） | 常数**数学上**已证，**历史出处**仍 `unverified` |

### 9.3 只有数值支持、不能当证明的陈述

- C 的"族内存在正预算缺口"（C-U1）：只有单例 G3（`Δ≈0.3863`），**不能**推广为族内一般结论。
- C 的 Table 1 重建（K1）：只支持"量级合理"，不支持"逐位复现"。
- B 的 N7/N8 反例数值：反例本身有解析证明（`ΣΔ²<∞`），数值只作展示；旧 JSON 的三个常数只作一致性检查。
- A 的所有随机实例检查：只验证代数恒等式，不承担全称证明。

### 9.4 "脚本通过"与"定理已证明"的分栏

| 脚本 | 断言 | 它**证明**了什么 | 它**没有**证明什么 |
|---|---|---|---|
| `A/checks.py` | 75/75 | 有限实例上的恒等式与精确 2×2/3×3 解 | 任意 `T`、任意核的全称命题（由 `proof.md` 承担） |
| `B/verify_exact.py` | 18/18 | 有限前缀的精确恒等式、`t≤160` 的下界、λ 的夹逼 | 极限本身（解析证明承担） |
| `B/verify_numeric.py` | 11/11 | 历史数值复现与反例展示 | 任何定理（明确标"numeric"） |
| `C/check_blocks.py` | 123/123 | 符号/有理实例、维度与转置 | 一般 `d` 的全称证明（由 `proof.md` 承担） |

---

## 10. 反例与边界（汇总索引）

| 反例/边界 | 内容 | 归属 | 位置 |
|---|---|---|---|
| 有符号核行归一化发散 | `K̄_{22}=5/2`，`ρ=3/2`，`η=1` 发散，固定点不变 | A | A-P5 / C1 |
| 行和为 0 | 行归一化 0/0 未定义 | A | C2 |
| 未校正双头失配 | `κ_t−e^b`；单常数 BOS 不匹配 | A | C3 / A-REF-2 |
| 负核不可实现 | `a^⊤b=−4`，指数头权重恒正 | A | C4 |
| 零核 / 部分零对角 | 每个 `v` 都是固定点 / 该行冻结 | A | C5–C6 |
| 秩一核 | 退化为 lag-1 预测器 | A | C7 |
| `ηA_{tt}=2` | 特征值 −1，不收敛 | A | C8 |
| 低温遮蔽 | `ρ→1` 而失配仍存在 | A | C11 |
| 分离现象 | `r_t→0` 而 `‖E_t‖→λ>0` | B | B-T3 |
| 族角落 | `ρ→0, c/b→1` 时 `λ→0`（无一致下界） | B | B-REF-1 |
| PE 不足 | `φ_t=log t`：`λ_min≥0.276` 仍不恢复 | B | B-P7 |
| 3-周期轨道（对照） | 源归一化下反而**恢复** | B | N6 |
| `|τ|=1` | Jordan 块、轨道 `~t` 无界 | C | C-P5 / X1 |
| 零系统 | `C` 幂零，不在族内 | C | X2 |
| 族内正缺口 | `κ=e`、`r_t→0` 但 `Δ≈0.3863` | C | C-U1 / G3 |
| 单成员不变型 | `d=2` 一般点 3 维、`Q=I` 6 维 | C | C-G7 |

---

## 11. 对论文的可采用建议

> 仅为建议；**未写入** `paper/`。所有候选段落只存在于各任务 `paper_candidate.md`，且均需 `\ref{}` 与文献核查。

### 11.1 可写成定理/命题（有完整证明）

| 内容 | 建议位置 | 理由 |
|---|---|---|
| A-P1（任意 `c` 的固定点闭式与残差系统） | 主文，作为 `lem:target` 的推广/改写 | 完整证明，且统一 raw/source 两种情形 |
| A-P2（任意正左对角不改变固定点集合） | 主文一句 + 证明入附录 | 一行代数；澄清 `L` 与 `L̄` 的关系 |
| A-P4（Richardson 谱判据、幂零条件） | 附录命题 | 经典事实的精确化；支撑 `prop:depth` |
| A-P5 + C1 反例（行归一化对角性需 `L≥0`） | **主文修正句** + 附录反例 | 直接修正原稿 L100–101 的适用范围 |
| B-T2 + B-T3（能量账本 + 分离定理） | 主文 Proposition + 附录完整证明 | 本轮最强的可发表结果；需注明 `|A_2|=1/5` 不在 Thm 3 族 |
| B-T4（2 维余弦判据） | 附录定理（标 elementary） | 精确恒等式与充要判据；需文献核查 |
| C-T3 + C-P2（闭式 defect） | 主文 Theorem 3 的**补证 Remark** | 原稿只差一行；闭式 defect 同时给出定量形式 |
| C-B1/B2（`B_Q` 恒等式与 `‖W_g‖²=d/(1−τ²)`） | 附录命题 | 精确代数，独立于原稿 |
| C-P1、C-P3–P6（欧氏情形、解集、动力学、共线） | 附录 | 初等线性代数；P5 的 `|τ|=1` 边界是必要的 |

### 11.2 只能写成 conjecture / remark / 候选

| 内容 | 建议措辞 | 理由 |
|---|---|---|
| A-P7（失配多出项）、A-P8（温度一阶） | 附录 remark | 解释性、初等展开；不建议单独成定理 |
| A-P9（实现对象与两障碍，含增广 BOS） | remark | 澄清 `prop:attention` 的适用范围与"可实现"含义 |
| C-B3（整族统一预算） | **新增 Corollary，标 candidate** | 原稿未陈述；常数正确但需文献确认是否已有 |
| C-G7（整族公共不变型唯一） | remark | 初等但可能已有经典结果 |
| B-T6（参数族逐点不恢复） | 附录命题 | 完整，但属"单轨道"结论，需写明非分布意义 |

### 11.3 不建议写入（或必须限定）

1. "`G_τ` 使收敛更快/更优"——`unverified`（C-U2）。
2. "核校正/等距族是必要的"——`refuted`（C-REF-1）；只能写"充分机制"。
3. "族内必然算子恢复""常数自核保证恢复"——`refuted`（C-U1/G3）。
4. "`364/(545√2)` 是锐下界"——错；锐常数是 `λ` 且不可取等（B-T5）。
5. "任意未经校正的双头自动实现 raw row-softmax"——`refuted`（A-REF-2）。
6. 把 `9/7` 写进 Task B、或把 `0.4871` 写进 `prop:counterexample`——对象错位。
7. 把 Table 1 的数值重建说成"复现原实验"——只能写"同量级重建"。
8. 把 `G_τ` 说成 Fisher/数据协方差——`refuted`（C-G6）。
9. 把 `cor:fixedtau` 当作已证构造——`conditional`（C-C2）。

---

## 12. 需数学合作者判断的具体问题（按重要性）

**Q1（最高）A-P5 的修正范围。** 原稿 `03_main_results.tex` L100–101 的
"positive diagonal at most one; depth convergence for `0<η<2`"在有符号核（线性核）下不成立
（`K̄_{22}=5/2`，`η=1` 发散）。是否同意把该句限定为"当 `L≥0`（特别是指数核）"？
这关系到是否修改一条已写出的断言，而不是新增结果。

**Q2（最高）B-T5 的常数与时序。** `364/(545√2)` 在包内无出处；本轮证明它等于 `B₁=|E₁w|`，
并对所有 `t≥1` 成立，但**非锐**。请确认：(a) 历史意图是否为"对所有 `t≥1`"的下界；
(b) 论文应保留这个有理常数，还是改用锐常数 `λ`（并说明不可取等）；(c) `updates=399` 与 `t≥1` 的索引约定是否符合原意。

**Q3（高）C-C2 的处置。** `cor:fixedtau` 的结论链可证，但 prepared-token 构造与误差界原稿未给。
作者是否已有该构造？若有，请提供；若无，是否同意降级为 `conditional` 或改写为"若实现 `A=L` 则…"。

**Q4（中）A-P1 的措辞。** A 写 `W_t`"即使在深度固定点也不收敛为常数"，而 B 证明在具体轨道上
`W_t→W_∞≠W_*`。建议改为"不存在对全部 `t` 通用的单一算子；运行序列是否收敛是另一个问题"。
请确认这是否符合原意。

**Q5（中）新增结果与文献。** C-B3（统一预算）、B-T4（2 维余弦判据）、A-P9(vi)（增广 BOS 实现 raw）
在论文中的定位，取决于是否已有文献。本轮**未做系统检索**，不能声明首创；请指定由谁完成核查，
或统一标为 candidate/remark。

---

## 13. 复现环境、命令与退出码

**环境**：Python 3.12.13；numpy 2.5.3；sympy 1.14.0；mpmath 1.3.0；Linux 6.6.95（x86_64）。
所有随机性有固定种子（A：20261125；B 数值：20261124；C 仅 sanity 用随机 QR）。

命令均在包根 `CKD_R01/` 下执行（除注明 `cd` 者）；完整 stdout/stderr 见 `results/logs/`。

| # | 命令 | 退出码 | 结果 | 日志 |
|---|---|---|---|---|
| 1 | `python3 -I verify_inputs.py` | 0 | `PASS: 18 fixed input files verified` | `logs/00_verify_inputs.log` |
| 2 | `cd results/A_normalization && python3 -I checks.py` | 0 | 75/75 PASS | `logs/A_checks.log` |
| 3 | `cd results/B_operator_gap && python3 -I verify_exact.py --out results/exact_verify.json` | 0 | 18/18 PASS | `logs/B_verify_exact.log` |
| 4 | `cd results/B_operator_gap && python3 -I verify_numeric.py --out results/numeric_verify.json --seed 20261124` | 0 | 11/11 PASS | `logs/B_verify_numeric.log` |
| 5 | `cd results/B_operator_gap && python3 -I run_all.py --skip-run` | 0 | 汇总 `results.json`，exact 18/18、numeric 11/11 | `logs/B_run_all.log` |
| 6 | `cd results/C_shared_geometry && python3 -I check_blocks.py --json check_blocks_output.json --log check_blocks.log` | 0 | 123/123 PASS | `logs/C_check_blocks.log` |
| 7 | `cd results/C_shared_geometry && python3 -I build_results.py` | 0 | 重建 `results.json`；`paper_unmodified: True` | `logs/C_build_results.log` |
| 8 | `python3 -I results/00_audit_checks.py .` | 0 | D1 审计数值（JSON） | `logs/D1_audit_checks.log` |
| 9 | `python3 -I results/00_cross_task_check.py` | 0 | 8/8 PASS | `logs/00_cross_task_check.log` |
| 10 | `python3 -I results/00_integrity_check.py .` | 0 | 全部文件可读/JSON 可解析/哈希一致 | `logs/00_integrity_check.log` |
| 11 | `python3 pack_results.py` | 0 | 生成 `CKD_R01_RESULTS.zip` | `pack_results.log`（包根，zip 外） |

**关于第 5 步**：首次尝试直接运行 `run_all.py`（不带 `--skip-run`）时失败（退出码 1），原因是
`results/B_operator_gap/results/` 尚不存在；同时发现两个 verifier 在无法写出 `--out` 时**仍退出 0**。
处理：`mkdir -p results/B_operator_gap/results` 后按上表重跑三个脚本，全部通过。失败与原因保留在 §8.3 与
`B_operator_gap/limitations.md` D5-B-05（建议作者把写文件失败改为致命错误）。

**重跑一致性**：A 的 75 条断言、B 的 18+11 条、C 的 123 条与 D2/D3/D4 交付快照**逐项相同**
（`wall_seconds`、时间戳、路径除外）；D2/D3/D4 原始输出保存在 `logs/snapshots_D1_D4/`。

---

## 14. 目录树、文件清单与哈希

```
CKD_R01/
├── paper/  tasks/  evidence/  context/  templates/      ← 原包，未修改
├── verify_inputs.py  pack_results.py  input_manifest.sha256.json
├── inputs/CKD_Round01_DeepSeek_Offline_v2.zip           ← 原 zip 副本（供 B/C 脚本的默认路径）
├── extract/{paper,input_manifest.sha256.json}           ← 指向 ../ 的符号链接（供 C 的 build_results.py）
├── results/
│   ├── 00_WORK_MAP.md  00_SOURCE_AUDIT.csv  00_audit_checks.py  00_audit_checks.json
│   ├── 00_CROSSREF.csv                                  ← D5：48 条命题级交叉引用
│   ├── 00_cross_task_check.py  00_cross_task_check.json ← D5：8 项跨任务一致性检查
│   ├── 00_integrity_check.py   00_integrity_check.json  ← D5：逐文件完整性
│   ├── 00_D5_EXEC_SUMMARY.md                            ← D5：执行摘要/索引页
│   ├── ROUND_01_REPORT.md                               ← 本报告
│   ├── A_normalization/   (8 文件)
│   ├── B_operator_gap/    (12 文件 + results/{exact,numeric}_verify.json)
│   ├── C_shared_geometry/ (9 文件 + check_blocks_output.json)
│   └── logs/              (10 个运行日志 + 8 个 D2–D4 原始快照)
└── CKD_R01_RESULTS.zip                                   ← pack_results.py 生成
```

**文件统计**（打包前）：`results/` 共 **61** 个文件（含本报告、执行摘要、6 个 D5 审计产物、10 份运行日志与 8 个 D2–D4 原始快照），约 1.0 MB；
`pack_results.py` 再写入 `results_manifest.json`：zip 内共 **61 个 results 文件 + 1 个 manifest**（上限 400，远未触及；见包根 `pack_results.log`）。

**`paper/` 哈希（逐文件，`00_integrity_check.json` 的 `paper` 段）**：

| 文件 | SHA-256（前 16） | 与 manifest |
|---|---|---|
| `paper/ckd_two_lag_revised.tex` | `e1ebf93aa7ac9fda` | 一致 |
| `paper/sections/01_introduction.tex` | `a6de017b7478fe79` | 一致 |
| `paper/sections/02_framework.tex` | `98b076b4fe3f2ae8` | 一致 |
| `paper/sections/03_main_results.tex` | `8e0a2ae90d74032e` | 一致 |
| `paper/sections/04_numerical_illustration.tex` | `87631e84b91728e4` | 一致 |
| `paper/sections/appendix_core.tex` | `ea5cd0c81102f073` | 一致 |
| `paper/sections/geometry_rows.tex` | `18a92259f8a3a1ee` | 一致 |
| `paper/data/geometry.csv` | `a17e656f7c9776e6` | 一致 |
| `paper/data/normalization.csv` | `16aae90b518111a4` | 一致 |
| `paper/references.bib` | `a8a7f3636f3f3691` | 一致 |

**未受 manifest 保护的三个脚本**（D1 V-02；D5 实测）：
`verify_inputs.py` `6bd0141f…`、`pack_results.py` `f2cdd98e…`、`input_manifest.sha256.json` `8edf29a7…`
（D5 实测，与 D1 记录一致）。这三个文件在 zip 中被原样保留，未改动。

**D5 新增审计文件**（均为只读检查，不改变任何任务结论）：`00_D5_EXEC_SUMMARY.md`（索引页，见 §0 之后）；
`00_CROSSREF.csv`（`f823012b…`）、`00_cross_task_check.py`（`121f7e78…`）、`00_cross_task_check.json`（`ea2ab619…`）、
`00_integrity_check.py`（`bf8ce0f6…`）、`00_integrity_check.json`（每次运行重写；其内容不含自身哈希）。

---

## 15. 打包与校验

- 打包命令：`python3 pack_results.py`（在 `CKD_R01/` 下）；退出码 0。
- 输出：`CKD_R01/CKD_R01_RESULTS.zip`，含 `results/**` 与 `results_manifest.json`。
- 校验步骤（D5 执行，日志 `pack_results.log`（包根，zip 外））：
  1. `zipfile.testzip()` 返回 `None`（无损坏）；
  2. 所有条目均为相对路径 `results/...`，无绝对路径、无 `..`、无符号链接；
  3. 含 `results/ROUND_01_REPORT.md`、三个任务目录、`logs/`；
  4. 解压到临时目录后做 smoke test（见下）。
- **zip 的 SHA-256 不能写进 zip 内的本报告**（会自指、改变哈希）。实际值记录在包外的
  `CKD_R01_RESULTS.zip.sha256` 与 D5 交付说明中；zip 内部的完整性由 `results_manifest.json`
  （逐文件 SHA-256，由 `pack_results.py` 在打包时生成）保证。

**Smoke test**（解压到全新临时目录）：在解压副本中独立运行
`A_normalization/checks.py`、`B_operator_gap/verify_exact.py`、`C_shared_geometry/check_blocks.py`，
确认分别 75/75、18/18、123/123 通过；`00_cross_task_check.py` 8/8 通过。
（`verify_inputs.py` 与 `build_results.py` 依赖包根的 `paper/`，**不在** results-only zip 的 smoke test 范围内；
它们在包根已分别通过，见 §13 第 1、7 行。）

---

## 16. D5 自身的失败与未完成事项（诚实清单）

1. **`run_all.py` 首次失败**（目录缺失 + verifier 静默吞写错误）——已修复流程并记录（§13、D5-B-05）。
2. **交叉检查 X5 首次算错**（Cholesky 代替对称平方根，得 1.2885）——已改正为 1.190476，记录于 D5-C-03。
3. **未能逐位复现**：`paper/data/geometry.csv`（无生成脚本、无逐 prompt 数据）、
   `normalization.csv` 的 `metric_*` 列（`R` 的取法未写明，D1 按白化读法重建，最大差 8.9e−16）。
   本报告只写"按文本重建并比对"，不写"复现原实验"。
4. **未能复原**：旧 JSON `final_block_min_eigenvalue` 的定义；`persistent_coverage` 的递推与初值（仅猜测性一致）。
5. **未能证明**：λ 的初等闭式；B 的噪声/多输出版本；C 的族内正缺口一般判据；A 的变分刻画。
6. **未做**：`paper/` 编译修复（按规范只能引用 D1 的发现）；文献系统检索（故一切新颖性只标 candidate/unverified）；
   GitHub/Notion 访问（未访问）；其他模型架构（未扩展）。
7. **未验证**：D2–D4 作者环境中的中间产物（如 D4 的 `check_blocks_output.json` 原文件未随交付提供；
   D5 重跑时重新生成）。D5 只以交付文件哈希与重跑结果为准。

---

*本报告的所有强结论均可在上表所列文件中找到证明或明确状态；没有"全部完成/全部证明"式的总括。*
