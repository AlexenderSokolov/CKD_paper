# 粘贴到 OpenResearch 的启动提示词

将下面代码块内的全部文字粘贴到已打开本地项目的 OpenResearch 对话中。对话已处于 Swarm 规划界面时，开头的 `/swarm` 可省略。应用会显示启动卡，实际启动由卡片上的 Start swarm 触发。

```text
/swarm

请从当前项目根目录的 OPENRESEARCH_START_HERE.md 接手 CKD / ICML-transformer 精确无噪理论研究。按该入口链接的全部计划准备 Swarm，并把下面的目标和执行要求写入 goal 与 kickoffNotes。

目标
从检查点八的 53/62 继续完成剩余六个数学父题 A-L2.3、BP.2、B3.3-paths、B3.3-universal、B3.4、B3.6，随后完成 I0.1–I0.3。数学基线提交为 25800133932bd1dd3bc45f2a898d972c6c9c2828，交接说明在此之后另有提交。按原合同持续推进到可验收结果，原题没有完全闭合时如实保留 INCOMPLETE。

先读
docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/README.md
依次读其中的对象成果、执行计划、数学验收、TASKS.json 和对应任务卡，再读原题原文及准确证明。先运行本套 tools/verify_handoff.py，核对初始基线 READY_FOR_SWARM。旧原包 resume 检查的退出 2 表示仍有待办，按新核验器解释。

团队
用本机真实可用模型设置主控、研究者和两类独立审稿角色。七条工作流为 S1 source 中间幂次，M1 matched row 极端算术，P1 真实有序传播，Q1 精细谱率，D1 必要深度，A1 固定根式端点与谷底，A2 原参数族。A1 可拆成两位作者。按资源安排并发，角色明确发到共享讨论板。主控统一整合与维护 I1。不要把理论任务改成训练指标优化。

版本与证据
核对项目实际基线分支含交接文件，确保每个 worktree 可读。作者使用独占路径，冻结结果后提交并发布完整 commit、文件和哈希。逐式与对抗两位审稿人必须不同且未参与该稿推导，按同一版本和依赖审查。主控参与推导也计入作者。通过后显式集成，完整覆盖原题才更新父题状态。

研究方法
原任务中的路线可以替换。已经解决的分支按最新余项表扣除。保留固定系统、真实 B/G/相邻状态、因果协议、同物理目标与指标，以及全整数/子序列、首达/全尾的量词。遇到困难记录最后已证式、第一条缺失命题与已排除方法，切换路线并继续其他可执行任务。

输出
新结果放在原理论包 work/outputs/swarm_continuation/{实际运行ID}/。持续维护任务板、checkpoint、run_state、证明、证书、真实审稿回执和集成版本。最终按原 99_INTEGRATION.md 完成七卷规范稿、全题覆盖、真实仓库和 Notion 同步、干净复算及停止/交接回执。

请先核对当前项目、基线、实际可用模型及运行设置，生成符合这些要求的 Swarm 启动卡。沿用现有授权和实际资源，不为常规研究动作反复等待确认。
```

## 已启动后，主控的第一条任务板消息

```text
读取 docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/TASKS.json 和各任务卡，认领一个无写冲突的任务。先提交 gap_analysis.md，列原题、已证范围、准确缺口、第一条要证明的命题。将实际成员 ID、任务路径和可用基线 commit 写到讨论板。作者结果必须提交后送审，审稿人从被审 commit 读取原件。主控定义 R=research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/{实际运行ID}，在 R/state/ 维护 checkpoint.md、task_board.json、run_state.json。
```

## 新会话恢复提示词

```text
继续当前 CKD Swarm。从讨论板确定实际输出根 R=research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/{实际运行ID}，读取 R/state/checkpoint.md、R/state/task_board.json、R/state/run_state.json，核对实际集成 commit 与各待审提交。按原题和准确余项恢复尚未完成的工作，不重复处理已接受分支。先用工具确认真实活动状态，再更新运行记录。发现信息冲突时按对应原件和同版复核定位。
```
