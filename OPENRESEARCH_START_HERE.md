# CKD / ICML-transformer：OpenResearch Swarm 接手

**当前成果：53/62 个原题通过；剩余 6 个数学父题与 3 个最终整合题。** 第八轮的 8 份子成果及 16 份同版非作者审稿随包保留。数学基线 `25800133932bd1dd3bc45f2a898d972c6c9c2828`。本次完成材料整理；后续 Swarm 尚待启动。

## 三步接手

1. 在 OpenResearch 打开本 Git 项目。ZIP 使用者先完整解压、按 [运行说明](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/04_OPENRESEARCH_SETUP.md) 建立基线提交，再打开文件夹。
2. 在项目根运行下方初始核验。
3. 将 [完整启动提示词](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/05_START_PROMPT.md) 粘贴到项目对话，生成 Swarm 提案并在卡片中启动。

```bash
python3 -B docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tools/verify_handoff.py
```

预期 `READY_FOR_SWARM`、退出 0。需 Python 3.10+ 标准库。Windows 使用本机 `python` 或 `py -3`。此命令验证初始材料并复算有限证书，不启动研究。旧原包 resume 返回 2 表示原题尚有九项待办，入口核验会正确识别。

## 阅读入口

| 材料 | 内容 |
|---|---|
| [完整交接目录](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/README.md) | 全部文件、读取顺序与版本 |
| [成果与余项](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/01_STATE_AND_RESULTS.md) | 对象、八份最新成果、准确边界 |
| [执行计划](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/02_SWARM_PLAN.md) | 七条研究工作流、主控与双审 |
| [任务数据](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/TASKS.json) | 九个父题、23 个原子项和具体任务卡 |
| [研究全景](docs/CKD_Project_Overview_2026-12-09.md) | CKD 动机、模型与原研究上下文 |
| [历史仓库导航](START_HERE.md) | 原论文与历史轮次索引 |

新结果根为 `research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/{实际运行ID}/`。每个成员使用独立路径；冻结提交后双审，主控显式集成。

原规范七卷、62 题合同、历史证明、接受记录及可复算证书均在 `research_materials/theory_work/exact_closure_2026-12-09/`。ZIP 是理论工作所需的完整快照；仓库其他历史实验、模型权重可按导航从既有 GitHub 补取。它不包含旧 Swarm 聊天会话或存活进程。

研究最终完成须六个数学问题与三项整合按原合同全部验收；此时再将研究状态改为 `COMPLETE`。当前 `INCOMPLETE` 保留。
