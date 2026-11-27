# W0 · 内部材料（R01–R03 的 E/novelty 与 claim 台账）— 使用记录

> 这不是文献，是**被审计的内部证据**。记录：读了什么、与本轮结论的关系、哪些内部判断被本轮推翻或收紧。

## 1. 读了哪些内部文件

| 文件 | 内容 | 本轮用途 |
|---|---|---|
| `ext/r02/results/E_paper_integration/related_work_comparison.md` | R02 D6 的六条定位；**明确声明"没有做系统文献综述"、novelty 全部 `unverified`** | 作为上一轮的基线；本轮把它的"未做"补成"四篇全文 + 两篇经典全文" |
| `ext/r03/.../E_novelty_audit/related_work_matrix.md` | R03 的四篇（P1–P4）全文对照矩阵 | **本轮独立复核了它的全部关键页码与定理编号**；结论基本一致，但补了三处它没有的判定（见 §3） |
| `ext/r03/.../E_novelty_audit/priority_notes.md` | 四行风险等级（C1 中、C2 高、C3 高、BND 中）+ 可辩护表述 | 本轮保留其"写法纪律"，但把风险等级**整体上调**（见 §3） |
| `ext/r03/.../E_novelty_audit/limitations.md` | 检索式、数据库、未读清单 | 本轮补齐了 Kwapień–Mycielski 2001 全文与 1937/1983 的题录 |
| `ext/r03/.../E_novelty_audit/bibliography.bib` | R03 的 .bib | 本轮沿用题录并补 W4/W6/W7；**修正其"Kaczmarz 1937 与 K–M 2001 未核验"的状态**：K–M 2001 已读全文，1937 仍 `not-reviewed` |
| `ext/r03/.../C_story_and_claims/central_idea.md` | 3+1 的写作结构、每条的"最强形式" | 本轮判定所针对的**主张文本** |
| `ext/r03/.../C_story_and_claims/claim_gate.csv` | 逐条 claim 的门禁 | 仅用于确认 `fulltext_read` 的旧状态 |
| `ext/r03/.../A_proof_repairs/statement.md` | A3（周期 Δ 判据）、A5（有限深度）的修正陈述 | C3/BND 的准确数学内容 |
| `ext/r03/.../B_independent_review/independent_proofs.md` | B1（λ）、B2（PE）的独立重建 | C3 的定量内容 |
| `ext/r03/.../CLAIM_STATUS_DIFF.csv` | 12 条状态变更 | 确认 C3 的三处 corrected、A5 的 corrected |
| `context/ROUND_03_MANAGER_AUDIT.md` | 经理审计：E 只比了四篇，"不足以确立 priority" | 本轮的出发指令 |

## 2. 内部材料与本轮一致的判断

1. **C2 的双头/权重不依赖 Q/配对提升 = 前作已有**（R03 matrix §3.1、§4(a)）——本轮用 P1 Thm 1 p.5、Prop 5 p.9、A.8 pp.17–18 与 P2 p.3、Prop 6 p.6 独立复核，成立。
2. **C3 的定性 = P1 p.8 + P3 Thm 1/2** —— 本轮逐字核对，成立。
3. **C3 的张力必须靠"V 不线性稠密"调和** —— 本轮在 H–S p.123/126 找到原文依据，成立。
4. **BND 只否定"精确到达"，不否定预测一致** —— 成立，且本轮进一步指出它是幂零性的平凡推论。

## 3. 本轮对内部材料的收紧（三处）

1. **R03 把 C1 的机制判为"条件下区别"**。本轮收紧为 `direct_corollary`：因为 H–S p.123 与 K–M p.75/p.77 的**单位向量/归一化假设**就是"源归一化"要满足的条件，raw CKD 只是落在该假设之外；"目标被 $\kappa_t$ 缩放"是 `lem:target` 的一行代数。R03 高估了 C1 的独立性。
2. **R03 把 C3 的增量列为"显式 λ + 预算恒等式 + 充要判据"**。本轮指出：预算恒等式 = K–M p.77 的能量恒等式（取 $x=W_g$），充要判据 = H–S Thm 1 的"linearly dense/载体"条件；所以这三项里有两项是**直接翻译**，只剩 λ 是算例。C3 应为 `known`，不是"条件下区别"。
3. **R03 对 C2 几何的"需继续检索"**。本轮补了 W6（Tisseur–Meerbergen 全文）：伴随线性化与结构保持是经典纲领；$G_\tau$ 的具体刻画是三行分块计算。因此 C2 不必再"待检索"——即便经典文献里没有这条具体命题，它也只是初等特化，标 `direct_corollary` 已足够保守。

## 4. 未被本轮采用但必须记录的内部结论

- R03 `priority_notes.md` §2 的四条"可辩护表述"在**措辞上**仍是可用模板：它们避免了 first/novel，并把落点放在"见证/判据/常数"上。本轮的建议是**进一步收缩**：C2 与 BND 不再单独成 claim。
- R03 的 `claim_gate.csv` 把四行 `fulltext_read` 设为 `no`；本轮已把六篇读到全文（P1–P4、K–M、Tisseur），但**这仍不是系统检索**，不能把 `D6-60` 升级为"priority 已确立"。
