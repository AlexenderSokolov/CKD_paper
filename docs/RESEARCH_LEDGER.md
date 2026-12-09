# CKD research ledger

## 当前精确理论接续 · 2026-12-10

**研究状态：INCOMPLETE。62 个冻结原题中 53 项结构通过；6 项数学和 3 项整合未闭合。**

| 工作组 | 已闭合 / 原题 | 仍开放 |
|---|---:|---|
| R0 | 5/5 | 新平台另作运行预检 |
| A | 16/17 | A-L2.3；A3.4 已完整分类 |
| B | 11/16 | BP.2、B3.3-paths、B3.3-universal、B3.4、B3.6；BP.3 已完成 |
| C | 21/21 | 已审结果供复用和最终整编 |
| I0 | 0/3 | I0.1、I0.2、I0.3 |

[当前课题总览](CKD_Project_Overview_2026-12-09.md) · [完整仓库导航](CKD_Repository_Guide_2026-12-09.md) · [原题账本](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json) · [接续计划](../research_materials/theory_work/exact_closure_2026-12-09/03_REMAINING_PLAN.md)。

首次导入保留 1,015 个接续包文件，其中包含用户回传的 969 个原件。随后用户委托当前 agent 直接执行，现已完整关闭 A3.4 和 BP.3，并完成多组新证明、精确证书与非作者双审。当前成果、接受范围与原合同余项见[实际续研入口](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/README.md)。I0.2 已有实际阶段同步，但最终规范成果同步仍为 PARTIAL；论文采用另行审定。

第四检查点新增12个同版双审子包，父题计数保持53/62。新证据覆盖q*=1、source正压力/临界/全部次线性幂的明确子域及matched-row边界和逐终端层均方。[十二包索引](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/CHECKPOINT_04_ACCEPTED_RESULTS.json) · [逐量词剩余清单](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/REMAINING_CONTRACT_AUDIT_v02.md)。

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

