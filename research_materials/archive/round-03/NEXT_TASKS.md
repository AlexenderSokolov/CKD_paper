# Round 04 任务清单（P0 / P1 / P2）

> 来源：Round 03 的 `ROUND_03_REPORT.md`、`CLAIM_STATUS_DIFF.csv` 与 A–E 交付。
> 每项给出：**依赖 / 建议负责人 / 下一轮最小可执行任务（MVT）**。
> 优先级定义：**P0 = 不解决就不能投稿**；**P1 = 影响 claim 强度或可复现性**；**P2 = 补强/清理**。
> 纪律：不改 `paper/`、`sources/` 原件；一切修改以 `results/` 内的 patch / 新脚本形式提交。

---

## P0 —— 投稿前必须完成

### P0-1 论文第 38 行编译错误

- **问题**：`paper/ckd_two_lag_revised.tex:38` 的 `\title{...}\\` 在 `\title` 后多一个换行符，
  LaTeX 会报 “There's no line here to end”。本机无 `pdflatex`，未实测编译，仅静态定位。
- **依赖**：无。
- **负责人**：LaTeX 负责人（ChatGPT / 用户）。
- **MVT**：删去第 38 行行末的 `\\`，跑一次 `pdflatex` 确认 exit 0；把 diff 写入 `results/` 的 patch，不覆盖主稿。

### P0-2 `pdftitle` / `pdfauthor` 元数据不一致

- **问题**：`\hypersetup`（第 10–12 行）的 `pdftitle` 是
  “Causal Kernel Descent for Two-Lag Prediction: Residual Convergence and Companion Geometry”，
  而 `\title`（第 38 行）是 “Causal Kernel Descent for Finite-Order Linear Recurrences”；
  `pdfauthor={Hao Zhang, Siyu Chen, Jiahao Hong}` 写死在 PDF 元数据里，但标题页无作者行
  （双盲投稿会泄漏身份，且题名不一致）。
- **依赖**：P0-1 同批。
- **负责人**：LaTeX 负责人 + 投稿负责人。
- **MVT**：把 `pdftitle` 改成与 `\title` 一致；按投稿模式决定 `pdfauthor` 留空或填匿名；
  用 `pdfinfo` 核对 Title/Author 两栏。

### P0-3 A2 末句已撤回：正文与附录同步

- **问题**：`Thm 4.2` 末句 `q≤(1−1/(4m·cond(G)L))^{1/2}` 已 `refuted`；主界 `q(μ)=√(1−μ/(4L²))` 保留。
  正文、附录 A.3 末两行、`claims.py` D6-25 三处必须同步，不能只改一处。
- **依赖**：无（A 已给 `patch_suggestions.tex §P2`）。
- **负责人**：理论负责人（数学合作者复核常数方向）。
- **MVT**：删正文与附录的条件数从句；把 A2-3 的**条件版本**（`μ_*=inf_t λ_min`、`κ=sup_t cond<∞`）
  作为独立命题放附录；在 `CLAIM_STATUS_DIFF.csv` 的 D6-25/D6-25b 上打勾。

### P0-4 A3 改用 `ran(W_g*)⊆V`，并补非周期轨道

- **问题**：`Prop 5.4` 末句的「当且仅当 degree-one sector⊂V」为假；正确判据是
  `Δ=0 ⇔ ran(W_g*)⊆V ⇔ V^⊥⊆ker W_g`。伴随族周期轨道上 `V∩H_1={0}`、`Δ>0`；
  **非周期轨道未证明**（稠密轨道可能 `Δ=0`）。
- **依赖**：数学合作者确认「周期」写进假设。
- **负责人**：理论负责人 + 数学合作者。
- **MVT**：正文换成 A3-3 的判据句，删「sector⊂V」；在假设里显式写「periodic orbit」；
  非周期情形只写一句「不在本命题范围」。补一个非周期稠密轨道的 `Δ=0` 例子或明确留作 open。

### P0-5 A4 行向量与 √2 统一

- **问题**：台账 D6-57 的 `λwwᵀ`（2×2）错，应为 `λwᵀ`（1×2）；R01 的 `B_1` 在
  `364/545` 与 `364/(545√2)` 间摇摆，`proof.md:229` 的 `B_1/√2` 差 2 倍。
- **依赖**：无。
- **负责人**：理论负责人（台账）+ R01 维护者（符号）。
- **MVT**：`claims.py:735` 改 `λwᵀ`；R01 统一到 `B_1^(w)=364/545` 与 `B_1^(u)=364/(545√2)`
  两套命名之一（推荐 `(w)`+`(u)` 并列，正文只用 `(u)`）；跑 `patch_suggestions.tex §P4` 的替换。

### P0-6 A5 量词范围与「只否定精确到达固定点」

- **问题**：正文若写「任何固定层数预测都不一致」即越读。A5 只证 `v^(ℓ)≠v*`，不证预测不一致。
- **依赖**：无。
- **负责人**：理论负责人。
- **MVT**：在 `Prop 6.3`（修正版）后加一句范围声明（A5-4 / C `limitations.md §4`）；
  把「族 vs 单网络」写成 boundary 的唯一落点；全文检索并删除「any fixed depth fails」类措辞。

### P0-7 B2 式 (0.1) 补转置

- **问题**：`E_{t+L−1}=E_{t−1}Φ(t,L)` 应为 `E_{t−1}Φ(t,L)ᵀ`；字面式差 O(1)。
- **依赖**：无。
- **负责人**：理论负责人（R02-D 维护者）。
- **MVT**：改 `R02-D proof.md:24-25,288-289`；确认 `‖Φ‖=‖Φᵀ‖` 故 T1 不变；
  在 `CLAIM_STATUS_DIFF.csv` 的 `AUX-R02D-eq0.1` 记录 corrected。

### P0-8 PE-5⇒PE-3 的合作者签字

- **问题**：B 的新证明 `μ=γ²/(2^L−1)²` 未经第三方；签字前不得写 `proved` 或「等价」。
- **依赖**：**数学合作者**（唯一阻塞项）。
- **负责人**：数学合作者 + B 审稿人。
- **MVT**：把 `independent_proofs.md §2.5` 的 5 行证明交给合作者逐步复核；
  签字后把 `CLAIM_STATUS_DIFF.csv` 的 D6-28 从 `proved_pending_signoff` 改为 `proved`，
  并在附录加命题；未签字则保持 `unverified`/待签，正文不出现。

### P0-9 Table 1 剩余 11 格与 `geometry.csv` 生成脚本缺失

- **问题**：15 格中 11 格非逐位；`CKD_Round01_Input_v2.zip` 内无 `geometry.csv` 生成器，
  `geometry.csv` 只有 3 行聚合值；τ=.2 的 `Isometry` 归档值低于本机 6 变体最小值 4%。
- **依赖**：若能找回 R01 的原始脚本/环境，优先重跑；否则只能维持「重建」声明。
- **负责人**：实验负责人。
- **MVT（两选一）**：
  (a) 找到原脚本 → 固定 NumPy/BLAS 版本与 QR 正号约定，重跑并逐格对齐；
  (b) 找不到 → 把 Table 1 的脚注改成「reconstruction; 4/15 bitwise, 11/15 same order」，
  并在 `PROTOCOL.md` 记录容差（如 `1e-12` 相对）与 6 变体范围。

---

## P1 —— 影响 claim 强度或可复现性

### P1-1 A1 块序反例的 `log log T` 发散性

- **问题**：A1-6 的无正交巧合版本（多重集 `{k^{-1/2}}`）的 `ΣΔ²` 以 `≍log log T` 发散，
  证明是逐块计数；本轮**数值未重建**（交付未给可执行规格）。
- **依赖**：无。
- **负责人**：理论负责人 + 实验负责人。
- **MVT**：把 block schedule 写成显式可执行定义（块长、块内角度、插入位置），
  在 `counterexamples.py` 加 `a1_block_variant`，验证 `T=1e3..1e7` 每十倍增长 ≈0.1；
  同时给出 `ΣΔ² ≥ c·log log T` 的解析下界。

### P1-2 一般参数族 `B_t≥B_1` 的解析证明

- **问题**：`x_t=c−bρ^t (c>b>0, 0<ρ<1)` 只证 `λ>0`；`B_t≥B_1` 只有 30 点×300 步数值。
- **依赖**：无。
- **负责人**：理论负责人。
- **MVT**：证明 `B_t^(w)` 单调不减（或给出反例），把 B1-22 从 `conditional` 升为 `proved`；
  若证不出，在 R01 中明确标 `numeric only`。

### P1-3 `λ` 的闭形式

- **问题**：`λ=0.4871488244649378679…` 只有 60 位数值与 PSLQ 负结果，无初等闭形式。
- **依赖**：无（可长期 open）。
- **负责人**：数学合作者。
- **MVT**：跑更高精度 PSLQ（`mpmath.pslq`，basis 含 `π, log2, √2, ζ(3)` 等），
  记录负结果；若能写成无穷余弦乘积的已知常数，补一条 remark，否则维持「无初等闭形式（未证）」。
- **注意**：PSLQ 负结果**不是**「不存在闭形式」的证明，措辞必须写成「未找到」。

### P1-4 C2 / C3 的 novelty 补读

- **问题**：`related_work_matrix.md` 只读 4 篇全文 + 2 篇摘要；C2、C3 风险判「高」。
- **依赖**：公开文献访问。
- **负责人**：文献负责人。
- **MVT（逐条）**：
  1. **Sander & Peyré 2025**：确认 Prop 4 与 Thm 3 段是否已把「预测收敛 ⇏ 算子恢复」写成定理级，
     决定 C3 是否必须降为「显式常数 + 判据」；
  2. **Haller & Szwarc 2005**：确认 Thm 1/2 的「部分等距 vs 等距」是否可直接覆盖 C3(d)，
     若可，C3 只能保留 `λ` 与具体族；
  3. **Zou et al. 2026**：确认其「Kaczmarz 步长」是否已覆盖 C1 的归一化机制（预期是），
     把 C1 的落点移到「目标被缩放」；
  4. 补读 Kwapień–Mycielski 2001、Kaczmarz 1937、Krein 空间 companion 等距（`G_τ` 优先权）。

### P1-5 D5（Task E）只读四篇全文、未系统检索

- **问题**：6 条检索式全部未执行；中文库完全未检索；`fulltext_read` 仍应为 `no`/`partial`。
- **依赖**：文献数据库访问。
- **负责人**：文献负责人。
- **MVT**：执行 `priority_notes.md §5` 的 6 条检索式，各记录 top-10 命中与筛选理由；
  产出 `search_log.csv`（query / database / hits / screened / included）；
  在 `related_work_matrix.md` 增加「已检索」栏，但**仍不得**升级 D6-60。

### P1-6 D6-10 的指称裁定

- **问题**：R01 定理 3.6 证明 `W_t→W_∞` 收敛，与 D6-10「W_t 不收敛到常算子」字面冲突。
- **依赖**：R01 维护者。
- **负责人**：理论负责人。
- **MVT**：确认 D6-10 是否指另一设定（如 depth-fixed-point 的另一条轨道）；若是笔误则改判
  `refuted_as_stated`，若否在台账加注「指称 X，与 R01-B 轨迹无关」。

### P1-7 A3 伴随族 `Δ` 与 A1 block-order 的数值重建 —— ✅ 已由 R03.1 关闭

- **问题**：~~`a3_family` 与 `a1_block_variant` 两项在本轮 `counterexamples.py` 中标 `NOT_RECOMPUTED`。~~
- **R03.1 结果**：D1 原件已随包提供并实跑，两项均由原件复算：
  `a3_family` → `Δ`=1.1864441/0.0670939/0.0308510，三条周期轨道 `V∩H₁={0}`；
  `a1_block_variant` → block `ΣΔ²`@N=1e3…1e6 = 0.3109/0.3986/0.4795/0.5745，单调序 0.116374 饱和。
  见 `A_proof_repairs/original_run.log` 与 `PROVENANCE_D1.md §3`。
- **残留（仍未做）**：把 `V` 的基**解析地**显式枚举成矩阵的书面推导——原件走数值枚举，
  与 `proof.md §A3` 的解析论证对照仍值得写进附录。
- **负责人**：实验负责人（数值已闭）/ 理论负责人（书面枚举）。

---

## P2 —— 补强与清理

### P2-1 恢复 A/B 原始脚本 —— ✅ 已由 R03.1 关闭

- **问题**：~~A 的 `counterexamples.py` 与 B 的 `checks.py` 原件未随交接包提供，本包为整合者重建。~~
- **R03.1 结果**：D1/D2 原件已逐字节纳入 `A_proof_repairs/` 与 `B_independent_review/`，
  按各自接口用 `run_original_A.sh` / `run_original_B.sh` 实跑（A: exit 0，9 节/6 反例；
  B: exit 0，33/33 PASS）；旧重建脚本移入 `superseded_reconstruction/` 并在清单中注明。
  **无残留工作。**

### P2-2 `checks/independent_counterchecks.py` 的硬编码路径

- **问题**：末行 `open('/mnt/data/ckd_r02_audit/...','w')` 导致 exit 1（R02 遗留）。
- **MVT**：改成 `--out` 参数；重跑确认 5 组断言 PASS 且 exit 0；不改原文件，只在 `results/` 放补丁。

### P2-3 `λ` 与 `364/(545√2)` 的口径表

- **问题**：`364/(545√2)` 非锐（小 3.05%），锐常数是 `λ` 且不取到；文献与代码里易混。
- **MVT**：在 `RESULTS.md` 加一张「常数 / 对象 / 是否锐 / 取到否」表。

### P2-4 Fig.1 的 `R` 取法与绘图底

- **问题**：`R=chol(G).T` 使逐位成立；`*_abs_plot` 的 `1e−15` 是绘图底。
- **MVT**：在图注写「`R` 取上三角 Cholesky；1e−15 为绘图底，不是精确零」；
  在 `PROTOCOL.md` 固定 NumPy 版本。

### P2-5 A5 的 `η=1` 与 row-softmax 边界

- **问题**：A5 误差公式依赖 `L` 为全 1 下三角（`ℓ_s≡1`、`η=1`）；row-softmax 不适用。
- **MVT**：在 boundary 命题的假设里显式写 `η=1`、source-only 未归一化指数头；
  补一句「row-softmax 情形由 Prop 6.2 的 2×2 例子覆盖」。

### P2-6 打包门禁补 `NEXT_TASKS.md`

- **问题**：`pack_results.py` 的 `need` 列表不含 `NEXT_TASKS.md`，缺失也能 PASS。
- **MVT**：本地验收脚本额外检查 9 个文件（8 硬门禁 + `NEXT_TASKS.md`）；
  不改 `pack_results.py` 原件，只在 `results/` 放 `verify_pack_extra.py`。

---

## 依赖图（谁阻塞谁）

```
数学合作者签字 (P0-8) ──► D6-28 定稿 ──► 附录 PE-3⇔PE-5 命题
        │
        └─► P0-4 非周期轨道范围确认

Table 1 原脚本 (P0-9a) ──► 11 格逐位 ──► C2 实验锚点升级
        └─(找不到)──► P0-9b 受限声明

文献补读 (P1-4/P1-5) ──► C2/C3 表述定稿 ──► Related Work 可写
```

---

## 下一轮最小可交付（若只有一周）

1. 修 P0-1 + P0-2（编译与元数据），拿到一个能编译的 PDF。
2. 落 P0-3 / P0-5 / P0-6 / P0-7 的文本 patch（都是已裁决的改写，不需新数学）。
3. 把 P0-8 的 5 行证明发给数学合作者，拿到签字或具体反对意见。
4. P0-9 二选一：找回脚本，或把 Table 1 降级声明写死。
5. 其余全部保持 `unverified` / `conditional`，不升级、不新造命题。
