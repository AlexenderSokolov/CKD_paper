# CKD Round 02 · 执行摘要（一页）

**日期** 2026-11-25 ｜ **交付** D7（最终报告 + `CKD_R02_RESULTS.zip`）｜ **范围** A/B/C/D/E 全部完成

---

## 1. 做了什么

| 任务 | 状态 | 产物 | 主脚本结果 |
|---|---|---|---|
| A（P0）四处修正 + Eq.(7) 澄清 | 完成 | `A_corrections/`（六件套） | `check_corrections.py` 50/50，exit 0 |
| B（P0）Corollary 2 构造链 | 完成 | `B_corollary2_bridge/`（六件套） | `check_heads.py` 45/45，exit 0 |
| C（P0）两套预算与初值尺度 | 完成 | `C_budget_scale/`（六件套 + PDF/日志） | `check_scale.py` 50/50，exit 0 |
| D（P1）窗口 PE 与投影积 | 完成 | `D_PE_clarification/`（五件） | `check_windows.py` 29/29，exit 0 |
| E（P1）论文整合 | 完成 | `E_paper_integration/`（四件 + 台账/图/PDF） | `check_claims.py` 20/20；`build_paper_candidates.py` 20 页 0 overfull，exit 0 |
| D4 独立复核（已有材料） | 归档 | `04_INDEPENDENT_REVIEW/` | `review_checks.py` 19/19，exit 0 |

## 2. 最重要的六个判定

1. **A1**：`Φ(v)=½‖Av−B_Aŷ‖²` 是真命题，但对任意可逆 `A` 成立、在极小点恒为 0，是**同义反复**，只能进脚注。实质结论是“`L≠I` 时不存在任何固定内积使更新成为梯度流”。
2. **Theorem 3 在 τ=0 成立**；R01 的共线命题 `A₁∝A₂ ⟺ Q∈{±I}` 在 τ=0 **为假**（`Q=rot(π/2)`），修正版必须写 `τ≠0`。
3. **PE 有六个不同条件**：PE-3（一致滑窗）**充分**，PE-2（平均协方差）不充分，PE-3 也不必要。“经典 PE 不足”只在 PE-2 层成立。
4. **原稿 Eq.(7) 无误**；错在 **R01-C 的矩阵化** `v−L(v−ŷ)`（2×2：`(0,1)` vs `(1,1)`）。
5. **Corollary 2 按字面 `conditional`**，补 X1–X3 后是定理，且是**网络族**（无固定深度）。
6. **原稿 `thm:budget` 是 `refuted_as_stated / proved_with_H3`**——缺的是 exact realizability，不是定理内容。

## 3. 数量

- D6 台账 **60** 条：`proved` 47、`refuted_as_stated` 5、`refuted` 1、`conditional` 2、`unverified` 4、定义 1。
- 论文位置：正文 21、附录 19、脚注 3、不写入 12、暂留 5。
- **未经第二轮独立复核**：12 条（D5 的 9 条 + R01-B 的 3 条：D6-25…D6-33、D6-57/58/59）——这是本包唯一没有第二审稿人的数学。

## 4. 必须补的三件事

1. **第二审稿人复核 D5 §2 与 R01-B §4/§6**（Q-10）。
2. **重跑原稿 Table 1**（`d=4, seed 20260919, 16 prompts`）——本轮只核对了 `geometry.csv` 与表中数字一致。
3. **系统文献检索**（Q-9）——在此之前禁止任何首创措辞。

## 5. 完整性

- `verify_inputs.py`：9/9 哈希匹配（含原稿 zip），exit 0。
- `paper/`：开工前/收尾两次逐文件 SHA-256 一致，**未修改**；原稿在当前 TeX Live 下 **exit 1 但仍产出 7 页 PDF**（唯一错误在 `\date{}`）。
- 六条主脚本在**解压后的裸 `results/`** 中全部 exit 0（smoke test，无 `paper/`、无网络）。
- `CKD_R02_RESULTS.zip`：`testzip()` 为 `None`，逐文件 SHA-256 匹配，无绝对路径/`..`；sha256 见 `CKD_R02_RESULTS.zip.sha256`。
