# W7 · 未获全文的条目（not-reviewed）— Kaczmarz 1937 / Censor–Eggermont–Gordon 1983 / Gohberg–Lancaster–Rodman 2005 / Azizov–Iokhvidov 1971

> 规则：**读不到全文的条目标 `not-reviewed`，不得凭摘要判断。** 本文件的每一条都**不**进入 `PRIOR_ART_MATRIX.csv` 的 `known`/`direct_corollary` 判定；它们在矩阵里一律 `relation_label = unverified`、`evidence_depth = not-reviewed`。
> 本文件只记录：题录已核验、我尝试了什么、为什么没读到、以及"如果读到全文可能改变什么"。

---

## W7.1 Kaczmarz 1937

- S. Kaczmarz, *Angenäherte Auflösung von Systemen linearer Gleichungen*, Bull. Acad. Polon. Sci. Lett. A **35** (1937), 355–357（德文）；英译 *Approximate solution of systems of linear equations*, **Internat. J. Control 57(6) (1993), 1269–1271**, DOI `10.1080/00207179308934446`。
- **阅读深度：not-reviewed。** 只有 (i) 英译的 Crossref 题录，(ii) Haller–Szwarc p.123 与 Kwapień–Mycielski pp.75–76 的**二手转述**（两家都逐字复述了"有限维 + 周期 + 线性稠密 ⇒ 有效"）。
- 为什么没读：Taylor & Francis 付费墙；无 arXiv/作者版；1937 年原文无公开扫描。
- **二手转述的准确内容**（H–S p.123）："if $\dim\mathcal H<\infty$ and the sequence $\{e_n\}$ is linearly dense and periodic then it is effective."（K–M p.75 给出同一句的算法版本。）
- **可能改变什么**：Kaczmarz 1937 只涉及**固定目标 + 周期 + 线性稠密**，与本稿 C3 的"有限维 $V$ 不线性稠密"情形方向相反；即使读到全文，也不会把 C3 从 `known` 升级。**但它会把"周期 ⇒ 有效"的优先权坐实为 1937，而不是 H–S 的 §1 引述**。正文引用应写 "Kaczmarz (1937); see Haller & Szwarc (2005, p.123)"，并标二手。

## W7.2 Censor, Eggermont & Gordon 1983

- Y. Censor, P. P. B. Eggermont, D. Gordon, *Strong underrelaxation in Kaczmarz's method for inconsistent systems*, **Numerische Mathematik 41(1) (1983), 83–92**, DOI `10.1007/BF01396307`（Crossref 核验）。
- **阅读深度：not-reviewed。** Crossref 与 OpenAlex 均无摘要；Springer 页面未返回可解析摘要（JS/付费墙）。
- 为什么记录它：它是 C1 的**最大未知风险**。若其结论确为"对不相容系统，Kaczmarz 的极限是**加权**最小二乘解、权重随行标度/松弛参数变化"，那么 C1 的"源归一化改变目标 ⇒ 固定点改变"就是该经典事实的特化，C1 应从 `direct_corollary` 降为 `known`。
- **本轮无法确认**（未读全文，也未读到可靠摘要），故不据此下判断。**处置：把"行标度改变 Kaczmarz 极限"写成 C1 的显式未决风险（见 `PRIORITY_VERDICT.md` §3（C1）第 5 问），而不是当作已证 prior。**
- 建议下一轮：通过机构订阅读 pp.83–92 的 Theorem 1/2，确认加权最小二乘的权重形式是否就是 $\mathrm{diag}(\kappa_t)$。

## W7.3 Gohberg, Lancaster & Rodman 2005

- I. Gohberg, P. Lancaster, L. Rodman, *Indefinite Linear Algebra and Applications*, Birkhäuser, 2005。DOI 待核（Springer 书号；Crossref 只检索到 1988 年的书评与 2005 年的书评 `10.1007/s00020-005-1356-6`）。
- **阅读深度：not-reviewed**（无公开全文；书）。
- 可能改变什么：若书中已给出"$G$-unitary 伴随矩阵"的完整刻画，C2 从 `direct_corollary` 降为 `known`。本轮按"经典框架 + 初等计算"处理，不声称书中已有该具体命题。

## W7.4 Azizov & Iokhvidov 1971

- T. Ya. Azizov, I. S. Iokhvidov, *Linear operators in Hilbert spaces with $G$-metric*, **Russian Math. Surveys 26(4) (1971), 45–97**, DOI `10.1070/RM1971v026n04ABEH003982`。
- **阅读深度：not-reviewed**（IOP 付费墙）。
- 可能改变什么：同 W7.3。

---

## 对矩阵的影响汇总

| 条目 | 矩阵中的标注 | 若读到全文最可能的改动 |
|---|---|---|
| Kaczmarz 1937 | `unverified` / `not-reviewed` | 周期优先权更精确；C3 不变 |
| Censor et al. 1983 | `unverified` / `not-reviewed` | C1 可能 `direct_corollary → known` |
| Gohberg et al. 2005 | `unverified` / `not-reviewed` | C2 可能 `direct_corollary → known` |
| Azizov & Iokhvidov 1971 | `unverified` / `not-reviewed` | 同上 |

**这四条不影响本轮的主结论（C3/C2 已被全文文献覆盖），但影响 C1 的"最坏情形"与 C2 的"经典归属"的确定性。** 已在 `limitations.md` 与 verdict 的"什么会改变结论"一节写明。
