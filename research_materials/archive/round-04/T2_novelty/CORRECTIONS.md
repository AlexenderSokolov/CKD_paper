# T2 勘误（按 T1REV 修正）

本目录是 T2 的最终版；以下修正已应用于 `PRIORITY_VERDICT.md`、`PRIOR_ART_MATRIX.csv`、`build_matrix.py`、`bibliography.bib`、`limitations.md`、`notes/W1`、`notes/W4`。

## C-02：Sander–Peyré p.8 的不实引文

**旧稿**（§2.3①、§3(d)、CSV W1-C3）以引号引：
> "this does not necessarily imply the strong convergence of $W_t-W$ ... to 0"

**T1REV `citation_spotcheck.md` 复核**：该句不能按逐字引用。p.8 可核的原句是
> "Note that without further assumptions, there is no guarantee that $(W_t-W)\varphi(x)$ converges to $0$ for arbitrary $x$."

它讲的是对任意 $x$ 的**逐点**收敛无保证，不是"预测收敛不蕴含算子强收敛"。可支持较弱归属的原文在 p.7：
> "we will actually prove a stronger result, showing that ... $W_t \to W$."

**处理**：删除引号引文；改用上述两句；`C3 = known` 的标签**不变**（由 W3 Thm 1 p.126 支撑）。
**影响面**：只影响一句依据，不影响任何标签或最终裁决。

## S-03：Kwapień–Mycielski 页码

$f_k(e_k)=1$ 出现在 **p.75**（引言）并在 **p.77**（§1 开头）重述；**p.76 没有该式**（p.76 讨论 Hilbert 情形 $e_k=f_k$ 与随机化动机）。式 (1.0) 与能量恒等式在 p.77 正确。
CSV 的 W4 两行、verdict 的 W4 行与 §2.1⑤、W4 note、limitations、bibliography 的 note 均已从 p.76 改为 p.75/p.77。

## T2-06：裁决措辞

旧稿："收紧为「1 条独立机制（C1）+ 1 条边界（C3）」——**独立贡献 1 条**，正文 claim 2 条。"
新稿："**当前独立定理 0 条；1 条候选（§4，未证）；正文 claim 2 条。**"
理由：C1 被标 `direct_corollary`，其独立价值只在**问题**（P1 的假设删掉了 $\kappa$ 变化），不构成定理；要成为贡献必须先证 §4 的一般失配定理。

## 与后续轮次的关系

T3 已检验 §4 的候选并给出结果：
- §4 要证的 (1)(2) 以"有限周期可实现性判据 + 精确残差"的形式成立（T3 定理 1–2）；
- §4 要证的 (3)（$c(\kappa)\|B\|^2$ 正下界）被显式反例**推翻**（T3-4、`T3/STOP.md`）；
- §4 的一般机制在本文指数核上**不出现**（T3 推论 1.2）。
故本文件的"1 条候选"应读作"1 条边界性质的候选"，不是"1 条独立主定理"。
