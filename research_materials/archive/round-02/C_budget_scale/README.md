# results/C_budget_scale — Task C deliverable (CKD Round 02)

统一残差预算：未缩放轨迹 vs 单位能量归一化轨迹。
Unified residual budget for the companion family: unscaled vs unit-energy normalised trajectory.

## Files

| file | 作用 |
|---|---|
| `statement.md` | 形式陈述：假设、结论、等号条件、边界情形、状态表、论文放置建议 |
| `proof.md` | 从定义重推的完整证明（含维度、转置、交叉项、极限） |
| `check_scale.py` | 精确/符号核验（50 checks；fractions + sympy；数值只作辅助） |
| `results.json` | 机器可读：17 条 claims + 50 条 checks + 数值表 |
| `limitations.md` | 限制、未证事项、风险、需合作者确认的问题 |
| `paper_candidate.tex` | 可插入论文的 LaTeX（Lemma + Corollary + Proposition + Remarks；可独立编译） |
| `logs/check_scale.log` | 完整运行日志 |
| `logs/run.log` | 调用命令、环境与结果摘要 |
| `results_manifest.json` | 各文件 sha256 |

## Run

```
python3 check_scale.py            # ~9 s, writes results.json
pdflatex paper_candidate.tex      # two passes; standalone check
```

## Headline results

- 未缩放：`sum_t ||r_t||^2 <= exp(s_tau^2) d/(1-tau^2)`；单位能量：`sum_t ||bar r_t||^2 <= e d/(1-tau^2)`。
- 两条轨迹**不可混用**：`L_{t,s} = (bar L_{t,s})^{s_tau^2}`；`r_2 = s bar r_2` 仅当 `s_tau=1` 或特征退化。
- 预算**不给速率**、**不蕴含算子恢复**；缺口 `Delta = lim ||W_g - W_N||^2`，在最终周期轨道上等于 `||W_g(I-P_V)||^2`。
- 原稿 `thm:budget` 的字面假设缺 exact realizability（反例：constant feature / alternating target）。
