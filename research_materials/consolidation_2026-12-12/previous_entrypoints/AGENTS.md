# CKD 项目 agent 接手指引

当前用户任务与任何更高优先级指令优先。本文件提供仓库内的当前入口和证据纪律。

1. 当前 OpenResearch Swarm 接手先读根 `OPENRESEARCH_START_HERE.md` 与 `docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/README.md`。课题背景在 `docs/CKD_Project_Overview_2026-12-09.md`，完整仓库导航在 `docs/CKD_Repository_Guide_2026-12-09.md`。
2. 精确理论根为 `research_materials/theory_work/exact_closure_2026-12-09/`。当前检查点八为 53/62，剩余六个数学父题与三个整合题；继承现有账本和最新准确余项，早期 51/62 为历史基线。
3. 首次在仓库根运行 `python3 -B docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/tools/verify_handoff.py`，预期 `READY_FOR_SWARM`。原包 `--phase resume` 退出 2 表示九题仍开放，完整性应为真。后续进度变化时在历史基线上复现固定计数的旧检查，当前完成按原合同与新增证据核验。
4. 数学范围由冻结注册表及原任务卡确定。维持真实无噪 AR(2)、实际 G、物理目标与协议；区分 L1–L4、source/matched row、N/M/T/L、全整数/子序列、固定系统/族及各极限量词。
5. 本次 Swarm 新增工作写到该根内的 `work/outputs/swarm_continuation/{实际运行ID}/`，每位作者独占任务目录，审稿人和主控使用自己的目录。历史 `continuation_20261209/` 及原清单保留原字节；发现真错误新增更正版本，重审受影响结论。
6. 子结论通过与原父题闭合分别登记。父题闭合需要两名不同非作者的逐式及对抗审查，绑定同版正文、依赖和证书。论文采用状态另行记录。
7. 用户已要求在线 agent 直接从 GitHub 接手；早期“只接收 ZIP、不访问仓库”的离线流程作为历史。普通训练实验和有噪研究按各自范围管理，当前精确理论任务不自动开启新训练。
8. 依实际平台能力使用并行 agent 和持久检查点。用户没有人为总时间/费用上限，平台实际限制与访问权限仍有效；不虚构后台任务或停止回执。
9. 仓库根 `.gitattributes` 对整个接续证据目录指定 `-text` 以保护原字节；不要批量格式化或改换行。续研用 `--phase resume` 核证据结构，最终遵循 `work/tasks/99_INTEGRATION.md` 的无循环交付流程。
