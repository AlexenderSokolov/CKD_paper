# OpenResearch Swarm 运行与可移植交接

2026 年 12 月 10 日核对官方稳定版 v0.2.32 和当时主分支资料。这里将官方项目、独立 worktree 和共享讨论板用法用于数学证明研究。具体可用模型和工具以接手机器已安装版本为准。

## 从已有仓库进入

在 OpenResearch 中选择 Existing folder，指向更新后的 CKD_paper 本地 Git 仓库。确认项目配置的基线分支已包含根入口 `OPENRESEARCH_START_HERE.md`。本次交接发布到既有 `main` 与 `research/continuation-20261210`。

成员的新 worktree 默认来自项目配置的基线分支，规划对话所在分支的改动未必自动进入新成员。协调者在提案前核对实际基线 commit，在成员启动后再次检查入口文件是否可读。如果成员起点落后，显式取交接提交或更新正确基线后继续。

## 从压缩包进入

解压到一个新的文件夹，保留完整层级。Windows 建议使用较短的目标目录，例如 `D:\CKD`，以容纳原证据的深层路径。包不含旧 `.git`。可以在该新目录初始化 Git、把交接文件加入首个提交，再作为 Existing folder 打开。Git 作者身份使用接手机器已有配置，缺失时按本机正常设置处理，不编造用户身份。

压缩包是可移植的项目文件快照。OpenResearch 原生 `.orx` 导入格式另有官方机制，不能把本 ZIP 改扩展名后当作原生运行会话导入。首次基线提交使新 worktree 得到文件，不代表迁移了旧聊天或 Swarm 生命周期。

## 提案与启动

1. 在项目规划对话选定希望担任主控的已可用模型。
2. 粘贴 `05_START_PROMPT.md`，让当前 agent 读取交接入口并检查真实模型、项目和计算环境。
3. 用 `/swarm` 或自然语言请求生成 Swarm 提案。官方 agent 工具名为 `propose_swarm`，它呈现可编辑的启动卡。
4. 检查卡片的目标、成员和实际运行限制，然后点击 **Start swarm**。
5. 主控将工作流分配到真实成员，并在讨论板发布任务 ID 和相应任务卡路径。

目标和持久说明放入 `goal`、`kickoffNotes`。角色文本仅用于描述，具体职责应在持久说明和讨论板再次明确。此处不提供未经验证的外部启动 CLI。

## 成员数、模型与计算

可把 A1 的端点和谷底拆给两位作者。完整并行时可有八位研究作者、两位独立审稿成员和一位主控，也可在更少成员间轮换。成员安排使用接手机器实际可选的模型，不预填虚构模型 ID。

稳定版服务端成员上限为 48，单个模型配置行的数量上限为 12。该上限只是实现信息，本计划不要求开到上限。`maxConcurrentRuns` 控制计算任务并发，与推理成员数量不同。数学证明主要使用分析和有限计算，按实际需要选择已配置资源。

正常提案流程沿用规划对话的主控模型和设置，其他入口可能采用候选模型规则。本计划按已选择的真实设置执行。主控可调度已有成员，成员遵循本机 Swarm 规则，不假定能够递归增加队伍。

原用户没有另设总时间或费用上限。核对启动卡实际显示的限制，防止表单默认值意外成为本轮停止条件。提案中使用已确认的实际限制，新增付费后端和账号权限按环境和用户现有授权处理。

## 如何交换证明

| 阶段 | 发布的信息 | 接收者怎么读 |
|---|---|---|
| 作者完成候选 | 任务 ID、分支、完整 commit、路径、SHA-256、作者集合 | 审稿人从该 commit 读取 |
| 审稿完成 | 被审 commit、审稿正文、回执 commit、范围和发现 | 主控核对同版绑定 |
| 主控集成 | 集成 commit、来源 commits、冲突处理 | 终审验证集成版本 |

标准 Git 可用 `git show <commit>:<repo-relative-path>` 读取另一成员已经提交的文件。各成员只写自己的路径，协调者显式集成，不能假定对方未提交的文件会同步到自己的 worktree。

## 可恢复的研究状态

Swarm 自身具备本地暂停和恢复功能。主控定义本次根 `R=research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/{实际运行ID}`，额外维护 `R/state/checkpoint.md`、`R/state/task_board.json` 与 `R/state/run_state.json`，使换会话后也能按文件继续。跨机器移交时传递已提交代码、证明、复核和明确状态，运行 ID 只能在真正启动后填写。

稳定版之后的 Director 技能、启动时新上下文和问题队列可能因版本不同而变化。主控先读本机提供的 Swarm 指引，使用实际能力。该交接的必需内容均保存在文件中。

## 已核对的官方依据

- [OpenResearch 项目与运行说明](https://openresearch.sh/docs/experiments)
- [稳定版 v0.2.32](https://github.com/alphaXiv/OpenResearch/releases/tag/v0.2.32)
- [稳定版 Swarm 技能](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/agent-skills/orx-swarm/SKILL.md)
- [Swarm 实现](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/src/local/swarm.rs)
- [工作树与基线实现](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/src/local/git.rs)
- [提案界面](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/ui/src/components/swarm/SwarmProposalDock.tsx)
- [Swarm 配置](https://github.com/alphaXiv/OpenResearch/blob/v0.2.32/ui/src/components/swarm/swarmConfig.ts)
- [Director 后续改动](https://github.com/alphaXiv/OpenResearch/pull/1292)

这些来源说明实际软件行为。数学双审、原题覆盖和结果登记来自 CKD 项目自己的研究合同。
