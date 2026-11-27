# T3 — 有限周期轨道上的 CKD 目标失配（Round 04, P1）

**结论一句话**：$h_t=\kappa_t y_t$ 的可实现性有精确充要判据
（$Z^\top h=0$，$Z$ 为特征左零空间）；周期稳态残差有闭式
$r=Z(Z^\top(D+L)Z)^{-1}Z^\top h$，非消失 $\iff h\notin\operatorname{ran}\mathrm{Ev}_P$。
失败**必要**条件为周期特征秩亏；本文 Fock 核在相异点上秩 $=P$，故该核上不失配。
T2 §4(3) 的"$\kappa$ 变异度正下界"为假（仿射核 $9/7$ 反例），该分支 STOP。

| 文件 | 说明 |
|---|---|
| `statement.md` | 定义、定理 1–5、例子表（同仿射核 $9/7$ vs $\pm4/5$）、边界 |
| `proof.md` | 完整证明（含 C-01 修正版的压缩引理） |
| `STOP.md` | 被推翻的 T2 §4(3) 与精确量词 |
| `counterexamples.py/.log/.json` | CE-01…CE-07（精确有理数） |
| `checks.py` / `checks.log` | CK-01…CK-14，14/14 PASS |
| `results.json` | 机器可读结果（由 `checks.py` 生成） |
| `limitations.md` | 证明/数值界线、核依赖、经典重叠 |
| `signoff_questions.md` | 需合作者裁定的 8 个问题 |

复跑：`bash run_all.sh`（或分别 `python -I counterexamples.py`、`python -I checks.py`）。
