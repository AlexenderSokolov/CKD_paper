# CKD Round 01 · 执行摘要（D5 索引页）

> 本页是 `ROUND_01_REPORT.md`（600+ 行）的压缩索引，供快速审阅；所有结论以完整报告与各任务 `proof.md` 为准。
> 状态词仅五种：`proved` / `conditional` / `refuted` / `unverified` / `blocked`。

## 1. 三任务状态（明细见 `00_CROSSREF.csv`，48 条）

| 任务 | 核心结论 | 状态 | 主要未决 |
|---|---|---|---|
| A 固定点/四格/双头 | 固定点精确解 `K(c⊙r)=h`；行标度不改固定点、列标度改且差为 `[K⁻¹,diag κ]y`；双头分母匹配 ⇔ 同温度且 `b_t=u⁻_{tt}` | 命题 P1–P10 均 `proved`；2 条读法 `refuted` | 变分刻画、`T→∞`、失配迭代收敛 |
| B 残差 vs 算子 | `r_t→0`（`≤12·5⁻ᵗ`）但 `‖E_t‖₂↓λ=0.4871488…>0`；2 维 `‖E_t‖=‖E₁‖∏|cosΔ_s|`，恢复 ⇔ `ΣΔ_s²=∞` | T1–T6、P7–P9 `proved`；一致下界 `refuted`；常数出处/旧字段 `unverified` | 噪声版、多输出、λ 闭式 |
| C 共享几何 | Theorem 3 成立并补 `(1,1)` 块；`B_QG_τ⁻¹B_Qᵀ=I/(1−τ²)`；整族预算 `d/(1−τ²)` | T3/P1–P6/G1–G7/B1–B4 `proved`；C2 `conditional`；正缺口判据 `unverified`；必要性读法 `refuted` | `cor:fixedtau` 构造、速率、正缺口判据 |

## 2. 三层证据边界

- **E1 原稿已有**：Thm 1、Lemma 1、Thm 2（完整）；Thm 3（完整但漏核 `(1,1)` 块）；Cor 1、Prop 3、Cor 2（要点式）；Prop 1（构造说明）。
- **E2 本轮候选**：A/B/C 的上述独立证明与反例；**不等于**已入稿。
- **E3 历史实验**：旧 Fig.12 的 `0.4871488…`、`1.242686…`、`0.908211…` 只作一致性检查，不作证明或否证。

## 3. 证明可靠性与"脚本≠定理"

- 完整解析证明：A-P1–P4/P6/P8/P10；B-T1–T6、B-P7–P9；C-T3、C-P1–P6、C-G1–G5/G7、C-B1–B4。
- 依赖缺失材料：C-C2（构造未给，`conditional`）；B-N1/N2（历史出处/字段定义）。
- 只有数值：C 的族内正缺口（单例 G3）、C 的 Table 1 重建（同量级，非复现）。
- 脚本只复核有限实例：A 75 条、B 18+11 条、C 123 条断言全绿，但全称结论由 `proof.md` 承担。

## 4. 跨任务审计（8 项全过；详见报告 §7）

未发现使任一已陈述定理失效的矛盾。需处理：A 说 `W_t`"不收敛为常数"与 B 的 `W_t→W_∞` 措辞冲突（F1）；
B-N3 使用规范外标签 `candidate`（已归一为 `unverified`，F4）；`T3`/`P7–P9` 跨任务重名与两套 `L1–L4` 等级（F5）；
D1 与 D4 对 Theorem 3 证明强度的评级差异（F9）。对象未混用：B 的 AR(2) 经独立核验**不在** Thm 3 族内（defect 3.050）。

## 5. 给数学合作者的 5 个问题（报告 §12）

1. A-P5 是否把原稿"正对角 ≤1"限定为 `L≥0`？
2. `364/(545√2)` 的历史意图与量化域；是否改用锐常数 λ？
3. `cor:fixedtau` 是否已有显式构造；否则是否降级 `conditional`？
4. A-P1 关于 `W_t` 的措辞如何定稿？
5. C-B3 / B-T4 / A-P9(vi) 的新颖性由谁做文献核查？

## 6. 复现与打包（报告 §13–§15）

- `verify_inputs.py`：PASS（18/18）；`paper/` 10 个文件哈希与 manifest 全一致，**未修改**。
- 重跑：A 75/75、B exact 18/18 + numeric 11/11、C 123/123、跨任务 8/8、完整性 59 文件 0 失败；日志在 `logs/`。
- 包：`CKD_R01_RESULTS.zip`，61 个条目（60 个 results 文件 + `results_manifest.json`），可解压、无绝对/穿越路径；
  解压后 smoke test 通过（A/B/C 与跨任务脚本）。zip 的 SHA-256 见包外 `CKD_R01_RESULTS.zip.sha256`
  （因报告在 zip 内，哈希不能自指写入报告）。

## 7. D5 自身未完成/失败（报告 §16）

`run_all.py` 首次因目录缺失失败且 verifier 静默吞写错误（已记录）；交叉检查首次误用 Cholesky（已改正）；
未能复现 Table 1 逐位值、`final_block_min_eigenvalue` 定义、`persistent_coverage` 递推；未修 `paper/` 编译；未做文献检索。
