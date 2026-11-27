# T1REV 修正清单（Round 04 → 最终包）

本文件记录第二审（`T1REV/P0_VERDICT.md`、`independent_review.md`、`review_matrix.csv`）指出的全部必改项，以及它们在最终包中的落地位置。
**原则**：错误在写入 T4 之前改正；原始 `inputs/` 与 `paper/` 未改。

## 必改项（C 类）

| 编号 | 位置 | 问题 | 落地 |
|---|---|---|---|
| **C-01** | T1-B 引理 L-4 | $\ker(I-P_1)=\operatorname{span}\{\nu_1\}$ 写反，实为 $\nu_1^\perp$；等号含义是 $z_0\perp\nu_1$，不是 $z_0\parallel\nu_1$ | `T1B/proof.md` 已重写该步并注明引 H–S 2005 p.124；`T1B/ERRATA.md`；`SIGNOFF_PACKET.md` S1 第三步 |
| **C-02** | T2 §2.3①、§3(d)、CSV W1-C3 | 把 Sander–Peyré p.8 的一句概括当作逐字引文 | `T2_novelty/PRIORITY_VERDICT.md`、`PRIOR_ART_MATRIX.csv`、`notes/W1` 已改为 p.8 可核原句 + p.7 "stronger result"；`T2_novelty/CORRECTIONS.md` |
| **C-03** | T1-C T1C-6 | `proved_independent` 与 limitations 的对齐依赖矛盾 | `T1C/statement.md` 状态改 `conditional`；`ERRATA.md`；`CLAIM_DECISION.csv` T1C-06 = downgrade/conditional |
| **C-04** | T1-C 命题 2.6 | 用"更新后 $W_tp_t=y_t$"举证，是同义反复 | `T1C/statement.md`、`T1C/proof.md` 命题 9.3 改用更新前 $r_t\to0$ 与精确账本；`CLAIM_DECISION.csv` 的 C3-lambda 备注 |

## 次要项（S 类）

| 编号 | 内容 | 落地 |
|---|---|---|
| S-01 | T1-A 推论 2.1 的 $8L^2$ 应为 $4L^2$ | T4 文本与 `SIGNOFF_PACKET.md` S2 一律用 $2L^2$（更强）；不复制旧常数 |
| S-02 | T1-A §7 (b) 漏 $p_t\ne0$ | `CLAIM_DECISION.csv` T1A-12 的 assumptions 写明 $\kappa_t=\|p_t\|^2>0$ |
| S-03 | T2 W4 行 $f_k(e_k)=1$ 页码 p.76 → p.75/p.77 | `T2_novelty` 的 CSV、verdict、note、bib 全部更正 |
| S-04 | T1-C $B^{(u)}$/$B^{(w)}$ 与向量名反向 | 候选稿与报告统一用 $B_t$ / $\tilde B_t$；T1C 原文件保留旧记号在 `ERRATA.md` 说明 |
| S-05 | "Fig.12" 原稿不存在 | 全部 T4 文本写"R02 的 `fig_operator_gap`（R03 记法 Fig.12）" |
| S-06 | T1-B 命题 6.1 "当且仅当"缺弱收敛 | `T1B/proof.md` 与 `T1B/statement.md` 改为"充分；仅当 `conditional`（需补 $Q_N^*w_k\rightharpoonup P_{V^\perp}w_k$）" |

## T2 措辞修正

| 项 | 旧 | 新 |
|---|---|---|
| 总裁决 | "独立贡献 1 条" | "当前独立定理 0 条 + 1 条候选（T3，未证优先权）" |
| C3 依据 | 引 P1 p.8 的伪引文 | W3 Thm 1 p.126（主）+ P1 p.7/p.8（定性提示） |

## 未在本轮修正、但已隔离的项

- `T1B/checks.py`、`T1C/checks.py` 未随本轮 artifact 提供（只有 `counterexamples.py` 与 T1REV/T3 的 checks）；`PACKAGING.md` 如实记录。
- T1-B 命题 6.1 的弱收敛论证**没有补**（缺证明），只改标签；这是 `OPEN_QUESTIONS.md` B5。
