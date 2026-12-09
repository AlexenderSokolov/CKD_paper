# CKD 项目 agent 接手指引

当前用户任务与任何更高优先级指令优先。本文件提供仓库内的当前入口和证据纪律。

1. 先读根 `START_HERE.md`、`docs/CKD_Project_Overview_2026-12-09.md`、`docs/CKD_Repository_Guide_2026-12-09.md`。完整执行指令在 `docs/CKD_GitHub_Start_Prompt_2026-12-09.md`。
2. 当前精确理论工作根是 `research_materials/theory_work/exact_closure_2026-12-09/`。初始 62 个原题中 51 项结构通过、11 项待办；继承 `work/outputs/CLOSURE_LEDGER.json`，不要用旧模板重新初始化。
3. 在工作根运行 `python3 -B tools/verify_handoff.py --phase intake`。初始退出码 2 代表 11 项原题仍开放；检查 `integrity_valid` 和 `errors`，不以非零退出码为理由改题、改证据或改检查器。
4. 数学范围由冻结注册表及原任务卡确定。维持真实无噪 AR(2)、实际 G、物理目标与协议；区分 L1–L4、source/matched row、N/M/T/L、全整数/子序列、固定系统/族及各极限量词。
5. 新增工作写到该根内的 `work/outputs/continuation_20261209/`，使用版本化正文、证书和回执。原受审文件、历史输入、原清单和原题合同保持可追溯；发现真错误需明确更正与重审受影响结论。
6. 子结论通过与原父题闭合分别登记。父题闭合需要两名不同非作者的逐式及对抗审查，绑定同版正文、依赖和证书。论文采用状态另行记录。
7. 用户已要求在线 agent 直接从 GitHub 接手；早期“只接收 ZIP、不访问仓库”的离线流程作为历史。普通训练实验和有噪研究按各自范围管理，当前精确理论任务不自动开启新训练。
8. 依实际平台能力使用并行 agent 和持久检查点。用户没有人为总时间/费用上限，平台实际限制与访问权限仍有效；不虚构后台任务或停止回执。
9. 仓库根 `.gitattributes` 对整个接续证据目录指定 `-text` 以保护原字节；不要批量格式化或改换行。续研用 `--phase resume` 核证据结构，最终遵循 `work/tasks/99_INTEGRATION.md` 的无循环交付流程。
