# 二阶 CKD 无噪声精确收敛｜下一轮研究入口

输出根约定：仓库模式为本轮计划目录下的 results/；离线包模式为解压根目录下的 results/，不得写到 plan/results/。脚本均从离线解压根运行。

**方案已编制，下一轮尚未启动。** 在各自声明的协议下，L1 的在线预算、守恒单频 L2、独立单行重启 L3 和白化球均匀重启 L4 都有证明。独立复核给出了联合长度与层数稿的数学修复、完整恢复率的新指数和若干表述勘误。规范稿是否采用每项修订，以实际版本与审查记录为准。

本轮首要任务是把勘误落实到有来源的规范稿副本，并分别推进**两频守恒可见率、真实单频有限层传播、重启完整率的有限样本界**。每项候选都有自己的假设与验收条件。

## 从哪里开始

| 需要做什么 | 入口 |
|---|---|
| 确认物理目标、更新式、三个协议、误差指标与资源 | [00 · 研究契约](00_SCOPE.md) |
| 核查哪些已证、哪些已有修复而待合入 | [01 · 基线与勘误](01_BASELINE_AND_ERRATA.md) |
| 安排 120 分钟首轮和后续优先级 | [02 · 执行计划](02_EXECUTION_PLAN.md) |
| 指派 A，研究 L1/L2、两频可见率和真实单轨边界 | [任务卡 A](TASK_A_L1_L2_BOUNDARIES.md) |
| 指派 B，研究固定前缀、联合长度与深度 | [任务卡 B](TASK_B_EXACT_DEPTH.md) |
| 指派 C，研究 L3/L4、有限样本界和覆盖 | [任务卡 C](TASK_C_L3_L4_COVERAGE.md) |
| 审核定理、反例、有限核验及阻塞交付 | [04 · 审查与交付](04_REVIEW_AND_DELIVERY.md) |
| 明确启动后交给本地 Director | [05 · 完整启动提示词](05_START_SWARM_PROMPT.md) |
| 查阅命题与执行状态，由 Director 维护 | [06 · 命题账本](06_CLAIMS.csv) · [07 · 任务表](07_TASKS.csv) |
| 查找仓库与 Notion 对应条目 | [08 · Notion 索引](08_NOTION_INDEX.md) |

## 两种读取方式

**仓库。** 历史输入与复核报告分别位于 `../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/` 和 `../inputs/audit/`。历史版本保留原字节。下一轮的新证明、修订副本、补丁与新证据写入本轮 `results/` 的分线目录。[历史研究材料](../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/) · [L1–L4 独立复核](../inputs/audit/CKD_L1-L4_Review_2026-12-07.md) · [完整勘误与补证](../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)

**离线包。** 旧研究目录位于 `inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/`。相同的两份报告位于 `inputs/audit/`，文件名与仓库版相同。使用同一套任务卡和本轮 `results/` 输出路径。独立复核与本地执行都可离线完成，GitHub 或 Notion 连接不构成启动条件。

明确启动后，由一名 Director 统筹，最多三名 worker 同时研究，最多两项本地 CPU 检查并行，共用既有本地预算。第 110 分钟前保存各线结果，第 120 分钟停止。未解决的命题记录首个缺失引理，留给下一轮沿同一账本接续。
