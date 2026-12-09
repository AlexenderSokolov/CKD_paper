# 2026-12-07：L1–L4 与收敛的完整归档和独立复核

## 当前阅读入口

1. [完整审查报告](CKD_L1-L4_Review_2026-12-07.md)：结论、范围、错误、独立复算和未完成问题。
2. [完整勘误与补证](CKD_Proof_Corrections_2026-12-07.md)：B 联合界替换证明、L4 可调指数、L3 与 C3 补充结果。
3. [下一轮精确研究计划](../../plan/README.md)：纠错、补完、条件收紧和本地 Swarm 启动。
4. [导入清单](IMPORT_MANIFEST.json)：每一原文件的字节数、SHA-256、Git blob 和归档／兼容路径。

## 原始材料与审查证据

[原交接说明](../source_snapshot/00_START_HERE.md) 与 [合订原稿](../source_snapshot/CKD_core_review.md) 是本地交付包的原阅读入口。131 个原文件按原路径和字节保存；其中 130 项在原 MANIFEST 中自带哈希，清单自身不自列。本轮已全部复核。原稿、旧任务状态与旧审查记录保持当时含义，当前判断以本目录两份独立复核为准。

原轮材料另在 [noiseless_swarm](../source_snapshot/research_materials/theory_work/noiseless_swarm/) 提供同字节兼容副本。整理前远端 750cd0f 与上传包标记 fc84d2c 分开记录，没有声称远端已经包含后者的 Git 对象。

[原脚本独立复跑汇总](audit_work/fresh_logs/summary.json) 和同目录的 19 份日志记录实际检查；[独立小检查](audit_work/independent_checks.py) 与 [结果](audit_work/independent_checks.json) 核查有限代数及常数；各领域审查稿提供证明核对。

原审查脚本 reproduce_checks.py 保留原字节，其历史目录名是 ckd_review_source。需要新检查时，可使用离线任务包 scripts/run_selected_check.py，或从 source_snapshot 根目录按原脚本路径逐个运行，避免为改路径而改动归档脚本。

**证据边界：** 脚本退出 0 只说明已编写的有限检查通过。无穷谱尾、随机投影极限和渐近率由完整解析证明支持。旧 B 候选模拟中漏负频、缺无限尾和指标不一致的部分已在审查中明确降级。

本次未修改论文文件，未启动下一轮 Swarm。已有数学补证与下一轮规范稿实际采用情况分别记账。新计划继续无噪、精确求解，不因基本存在性已证而直接转入含噪阶段。
