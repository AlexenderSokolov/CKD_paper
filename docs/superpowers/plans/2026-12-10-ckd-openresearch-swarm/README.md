# CKD → OpenResearch Swarm 接手入口

这套材料用于从检查点八继续完成原精确理论任务。成果、余项、任务、证据和运行方法都随包提供。当前为 **53/62 个原题通过，6 个数学父题与 3 个最终整合题未闭合**。

数学基线提交为 `25800133932bd1dd3bc45f2a898d972c6c9c2828`。本次整理接手材料，未增加数学结论。旧稿中的送审字样与早期状态保留，当前采用状态按对应同版接受索引判断。

## 在 OpenResearch 中接手

1. 打开已更新的 CKD_paper 本地仓库。也可解压交付包，打开其中含根入口和研究目录的文件夹。
2. 按 [运行说明](04_OPENRESEARCH_SETUP.md) 确认交接文件在项目实际基线分支的提交中，使各成员 worktree 可读。
3. 在项目对话中粘贴 [启动提示词](05_START_PROMPT.md) 的正文，通过 Swarm 启动卡创建团队。
4. 主控按下表读材料，执行初始核验，然后按 [研究计划](02_SWARM_PLAN.md) 分配任务。并发人数随已安装版本和资源安排。

仓库为 [AlexenderSokolov/CKD_paper](https://github.com/AlexenderSokolov/CKD_paper)。文件包保留相同相对结构，绝对路径由接手环境决定。

## 先读哪些文件

| 顺序 | 文件 | 用途 |
|---|---|---|
| 1 | [对象与成果](01_STATE_AND_RESULTS.md) | 系统、算法、L1–L4 和当前结论 |
| 2 | [完整执行计划](02_SWARM_PLAN.md) | 目标、研究工作流、阶段安排和接口 |
| 3 | [数学验收与恢复](03_REVIEW_AND_DELIVERY.md) | 作者隔离、版本证据、转路与最终交付 |
| 4 | [OpenResearch 运行说明](04_OPENRESEARCH_SETUP.md) | Swarm、worktree、版本差异和恢复 |
| 5 | [启动提示词](05_START_PROMPT.md) | 可直接粘贴的文本 |
| 6 | [任务数据](TASKS.json) | 工作流、原题、原子余项、输入输出路径 |
| 7 | `tasks/` 对应任务卡 | 每位研究者的第一步、缺口、可选路线与验收件 |
| 8 | [待办原题](provenance/original_pending_questions.json) | 九题原文、哈希和任务依据 |
| 9 | [准确余项](provenance/checkpoint08_remaining.json) | 已解分支、可选方法和实际未解项 |
| 10 | [详细证据审计](provenance/detailed_scope_audit.md)与[交接复查记录](reviews/RESOLUTIONS.md) | 完整数学接口索引、范围与运行检查 |
| 11 | [交接核验说明](06_HANDOFF_VERIFICATION.md) | 基线字节、干净解压、有限复算和错误检测 |

完整理论包在仓库相对目录 `research_materials/theory_work/exact_closure_2026-12-09/`。规范七卷、历史证明、复核与证书均随包保留。

## 初始核验

在仓库或解压后的根目录运行。

```bash
python3 -B docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tools/verify_handoff.py
```

预期退出 0，输出 `READY_FOR_SWARM`。核验完整清单、原题状态、任务覆盖和第八轮证据，复算关键有限检查。该命令不会启动 Swarm。使用 Python 3.10 或更新版本，Windows 可用已安装的 `python` 或 `py -3`。

原包的 `tools/verify_handoff.py --phase resume` 当前预期退出 2，表示完整性有效而原题尚有待办。新接手核验器识别这一结果。初始快照核验通过后，后续状态演化按研究计划和原完成规则检查。

## 新工作的位置

以下路径相对仓库根。将 `{run_id}` 替换为本次实际 Swarm ID 或主控建立的唯一标识。

```text
research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/{run_id}/
```

每位作者写自己的任务目录，协调者写集成目录，独立审稿人写审稿目录。提交后用完整 commit 和文件哈希交接。发现既有证明错误时保留原件，新增更正版本并复核受影响结论。

本次完成的是可核验的接手材料。后续 Swarm 的目标仍为原 62 题完整闭合。研究中尚有真实数学开放项，OpenResearch 实际会话尚未由本次交付启动。

## 导出这份初始快照

`tools/export_handoff.py` 在完整核验通过后，按 `MANIFEST.json` 导出文件，另写包外分发回执。输出选择仓库外的新 ZIP 路径。回执里的 `source-commit` 填实际交接提交；它与数学基线提交分别记录。

```bash
python3 -B docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tools/export_handoff.py --output /absolute/path/CKD_OpenResearch_Swarm_2026-12-10.zip --source-commit ACTUAL_HANDOFF_COMMIT
```

`build_metadata.py` 和 `build_manifest.py` 是本次维护脚本，分别从原合同和 Git 数学基线重建元数据。初次接手直接运行核验器即可。研究推进后，新增运行使用自己的版本清单，原交接快照保留以供重现。
