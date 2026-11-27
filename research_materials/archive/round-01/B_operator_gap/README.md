# results/B_operator_gap — 文件地图与运行说明

Task B（P0）：把旧 Fig.12 的"预测残差趋零但算子不恢复"升级为严格命题。

## 文件

| 文件 | 内容 | 备注 |
|---|---|---|
| `statement.md` | **命题陈述**：对象辨析、定义、T1–T6 / P7–P9、与原文定理的关系、状态标签 | 审阅入口 |
| `proof.md` | **完整证明**（每步标 `[=] [≤] [⊂] [H]`）、失败尝试、一致性检查 | 审阅入口 |
| `verify_exact.py` | 纯 `Fraction` 精确检查（18 项）+ λ 的 60 位有理夹逼 | 无浮点 |
| `verify_numeric.py` | FP64 复现旧 Fig.12 + 反例 + 族扫描（11 项，种子 20261124） | **不作证明** |
| `run_all.py` | 跑两个 verifier 并汇总 `results.json` | |
| `results.json` | 命令、版本、种子、断言逐项 pass/fail、结论状态表 | 机器可读 |
| `limitations.md` | 未核实项、假设边界、负结果、novelty 讨论 | |
| `paper_candidate.md` | `candidate only` 英文段落 + LaTeX 骨架 | 不得直接覆盖 `paper/` |
| `results/exact_verify.{json,log}` | 精确检查的原始输出 | |
| `results/numeric_verify.{json,log}` | 数值检查的原始输出 | |

## 运行

```bash
cd results/B_operator_gap
python -I verify_exact.py   --out results/exact_verify.json      # ~5 s
python -I verify_numeric.py --out results/numeric_verify.json --seed 20261124   # ~5 s
python -I run_all.py        # 汇总为 results.json
```

依赖：Python ≥ 3.10、numpy；`verify_numeric.py` 的 N9 需要 mpmath（仅在缺失时跳过该检查）。

## 三句话结论

1. **对象**：Task B 是源归一化的 `x_{t+1}=(6/5)x_t−(1/5)x_{t−1}`、`x_0=3/10, x_1=1`；
   与原稿 `prop:counterexample` 的 `x_{t+1}=−x_t−x_{t−1}`、`x_0=1,x_1=2`（残差 `9/7`）**是两个对象**，不可由相似变换联系。
2. **定理**：`r_t→0`（`|r_t|≤12·5^{−t}`），但 `‖E_t‖₂ ↓ λ = 0.4871488244649378… > 0`；
   2 维精确恒等式 `‖E_t‖=‖E_1‖∏|cosΔ_s|` 给出充要判据 `恢复 ⇔ ΣΔ_s² = ∞`。
3. **常数**：`364/(545√2)` 被复原为 `B_1=|E_1w|`，**成立但非锐**（锐常数是 `λ`，不可取等）；
   协方差 PE 不足以保证恢复（反例 `φ_t=log t`，`λ_min≥0.276`）。
