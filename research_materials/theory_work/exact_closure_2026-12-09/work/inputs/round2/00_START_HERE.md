# CKD 下一轮：无噪、精确求解任务包

日期：2026-12-07。仓库已归档，Notion 已同步；此包没有运行下一轮研究。

## 最快启动

把整个解压目录交给本地 OpenResearch。读取 plan/05_START_SWARM_PROMPT.md，复制其中完整的启动提示词。提示词要求本地代理先运行 python scripts/verify_inputs.py，再按本机实际能力准备 Swarm 卡；点击 Start swarm 后才开始计时。

首轮沿用 1 位 Director、最多 3 位工作成员、120 分钟和已有预算。最多 2 个本项目 CPU 核验。先规范化已知勘误，再分别主攻 A1 两频 L2、B1 真实轨道联合深度、C1 L4 有限样本包络。其他任务按依赖续轮。

## 包内文件

| 入口 | 内容 |
| --- | --- |
| [完整计划](plan/README.md) | 共同契约、当前基线、执行计划、三张任务卡、审稿规则和提示词 |
| [30 项命题](plan/06_CLAIMS.csv) | 18 项已复核、1 项旧错误等式被反驳、11 项新候选开放；规范稿整合与论文采用另列 |
| [14 项任务](plan/07_TASKS.csv) | 3 个 P0、3 个首轮 P1、8 个后续 P2，全部未执行 |
| [独立复核](inputs/audit/CKD_L1-L4_Review_2026-12-07.md) | 当前正确性、范围、证据与缺口 |
| [勘误补证](inputs/audit/CKD_Proof_Corrections_2026-12-07.md) | B 的完整修复、L4 加强、L3 和 C3 补充 |
| [原始交付说明](inputs/source_snapshot/00_START_HERE.md) | 131 个原文件、旧稿、原审查和原始核验入口 |
| [发布版本](PUBLICATION.json) | GitHub 提交、Notion 页面、远端校验及离线链接改写 |
| [输入清单](INPUT_MANIFEST.json) | 每个不可变输入的字节数和 SHA-256 |

原始 source_snapshot 和两份完整报告保留相同字节。plan 中只有仓库相对链接按离线位置改写，逐项哈希映射记录在 PUBLICATION.json。所有文件均包含在输入清单中。

## 工作目录

在解压根的 results/ 写新成果，不能写在 plan/results/，也不能修改 inputs/。Director 可复制 plan/06_CLAIMS.csv 为 results/01_claims.csv、plan/07_TASKS.csv 为 results/02_tasks.csv，再维护实际版本、状态和依赖；原模板保留。

三位成员分别写 results/A_L1_L2/、results/B_exact_depth/、results/C_L3_L4/。审稿及检查归入 results/reviews/、results/checks/。Director 编写 FINAL_REPORT.md、RUN_LOG.md、NEXT_STEPS.md，并在运行日志中如实写 stop_status。没有停止回执时写 pending。

第 110 分钟前运行 python scripts/pack_results.py --checkpoint。正式交付前完善五个必需文件、记录实际停止状态，再运行 python scripts/pack_results.py。结果在 outputs/。打包器只核对输入、文件和状态标记存在；不自动证明数学结论，也不伪造停止状态。

每项研究可交定理、同域反例或首个未闭合引理。任务完成不等于数学问题解决。新结果由用户返回给 ChatGPT 独立复核后再同步；不直接改论文，不要求本地访问 GitHub 或 Notion。
