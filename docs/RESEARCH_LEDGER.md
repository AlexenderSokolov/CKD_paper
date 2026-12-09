# CKD research ledger

## 当前精确理论接续 · 2026-12-09

**研究状态：INCOMPLETE。62 个冻结原题中 51 项结构通过；8 项数学和 3 项整合未闭合。**

| 工作组 | 已闭合 / 原题 | 仍开放 |
|---|---:|---|
| R0 | 5/5 | 新平台另作运行预检 |
| A | 15/17 | A3.4、A-L2.3 |
| B | 10/16 | BP.2、BP.3、B3.3-paths、B3.3-universal、B3.4、B3.6 |
| C | 21/21 | 已审结果供复用和最终整编 |
| I0 | 0/3 | I0.1、I0.2、I0.3 |

[当前课题总览](CKD_Project_Overview_2026-12-09.md) · [完整仓库导航](CKD_Repository_Guide_2026-12-09.md) · [原题账本](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json) · [接续计划](../research_materials/theory_work/exact_closure_2026-12-09/03_REMAINING_PLAN.md)。

本次逐字节导入 1,015 个接续包文件，其中包含用户回传的 969 个原件；新增仓库入口、课题总览、历史地图和提示词。此次整理没有启动数学续研，不改变原题或论文采用状态。阶段材料已在 GitHub 归档；I0.2 要求的最终规范结果同步仍保留原未完成状态。

下文为各阶段当时记录。“新 Swarm 尚未启动”“仅首轮 120 分钟”等历史说明不再支配当前接续任务。

---


## 当前理论归档与下一轮计划 · 2026-12-07

本地 fc84d2c 标记的完整成果、审查版本和哈希已归档。与远端共有的 38 个同路径文件全部同字节。

[独立复核与勘误](../research_materials/reviews/2026-12-07/README.md)：130 项原清单通过，19 原检查退出 0；数学结论按声明域、证明和证据分别登记。

[下一轮精确研究计划](../research_materials/theory_work/exact_refinement_2026-12-07/README.md)：Director 加最多三名工作成员，首轮实际 120 分钟，三条主线与后续任务分开。数学基线已复核；旧稿的规范修订仍由 A0/B0/C0 完成。新 Swarm 尚未启动，P1/P2 均未执行。

归档与论文采用分开：本次未修改 paper/，未新增合作者批准或论文整合状态。

## 当前成果整合 · 2026-12-05

原始实验分支、T0–T7、N0–N7、冻结先导、机制拟合、普通模型四格响应和最后归一化对照已整理为统一证据目录。普通 Transformer 补充实验已收尾，保留 row(source)。研究结论及其范围见[研究总览](CKD_Research_Overview.md)，复现与早期原始文件缺口见[复现说明](../research_materials/REPRODUCE_20261205.md)。以下记录保留各阶段当时的状态；当前决定以研究总览和收尾报告为准。


| Date | Task | Status | Evidence | Gate |
|---|---|---|---|---|
| 2026-11-24 | Import original LaTeX source | **merged to main (PR #2), byte-for-byte verified** | `paper/` 10 files + `paper/SOURCE_IMPORT_MANIFEST.json`; raw Git blobs compared to local source | Original snapshot in merge history; subsequent changes need separate commits |
| 2026-11-24 | Adapt agent workflow to offline ZIP | **prepared** | `docs/WORKFLOW.md`, local `CKD_Round01_DeepSeek_Offline_v2.zip` | User gives package to local Agent |
| 2026-11-24 | Round 01 A: normalization | **assigned, not yet executed** | `agent_tasks/ROUND_01.md` and offline package | independent proof + toy checks |
| 2026-11-24 | Round 01 B: Fig.12 gap | **assigned, not yet executed** | older Fig.12 summary included as historical evidence | exact lower bound + numeric check |
| 2026-11-24 | Round 01 C: shared geometry | **assigned, not yet executed** | `thm:geometry`, task spec | block algebra + scope review |

**No new research claim has been coauthor-approved or paper-integrated in this workspace yet.**

