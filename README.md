# CKD_paper — 二阶 CKD 与 Transformer

**研究目标：建立二阶 CKD 的数学分析，并用它理解经过训练的 Transformer 如何利用历史预测下一步。**

当前材料连接原始理论、Attention 构造、70 份正式训练权重及后续冻结模型实验。普通 Transformer 的补充实验已收尾：保留 row(source)，把稳定的部分功能对应和仍有失配的部分一起写清楚。

## 最新理论成果与继续研究 · 2026-12-07

本地无噪首轮成果、完整审查和补证已归档。[当前复核](research_materials/reviews/2026-12-07/README.md) 表明 L1–L4 的核心结论在各自声明域内成立；B 联合深度的错误式已有完整修复。下一轮继续精确理论：纠错规范化、多频 L2、真实轨道联合深度、L4 更紧保证及必要性边界。

[下一轮计划与任务卡](research_materials/theory_work/exact_refinement_2026-12-07/README.md) · [本地启动提示词](research_materials/theory_work/exact_refinement_2026-12-07/05_START_SWARM_PROMPT.md)。本次只归档和安排，新 Swarm 尚未启动。普通模型实验收尾不表示 CKD 理论收尾。

## 从这里阅读

| 入口 | 内容 |
| --- | --- |
| **[研究总览](docs/CKD_Research_Overview.md)** | 数据、模型、理论主线、实验结果、研究地图与结论范围 |
| [完整复现说明](research_materials/REPRODUCE_20261205.md) | 代码、权重、数据、环境、核验命令与早期原始文件缺口 |
| [整合清单](research_materials/INTEGRATION_MANIFEST_20261205.json) | 逐文件来源、字节数、SHA-256 与兼容路径 |
| [原始实验](runs/route_a/README.md) | M1/M2/M3/R1、正式训练与评测 |
| [理论补强](research_materials/theory_work/2026-11-30/00_overview.md) | 目标、恢复、深度、浮点与噪声 |
| [两份完整理论研究报告](research_materials/external_reviews/2026-12-06/README.md) | Gemini 原始 Word 与逐项数学审查全文；最新取舍与计划链接 |
| [后续诊断](research_materials/reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md) | N0–N7 的实质结果和复核修订 |
| [普通模型结果](research_materials/reviews/2026-12-05/CKD_Ordinary_Results_Analysis_2026-12-05.md) | 历史、当前输入与交互响应 |
| [归一化收尾](research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md) | 独立确认面板、有限步命题与关闭决定 |
| [Notion 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) | 按八章组织的阅读版；访问权限由 Notion 单独管理 |

![研究地图](docs/figures/ckd_research_map.png)

## 当前结论

理论已经明确 CKD 的有效目标、预测预算、恢复条件与有限计算边界，并给出符合条件的 Attention 实现。普通 raw Transformer 在两批独立系统上的历史响应，与固定 CKD 参照的相对误差为 0.427、0.412，方向余弦为 0.909、0.914。当前输入与交互仍有明显偏差，完整内部算法对应保持开放。

最新实验只改变 CKD 的源能量校正。row(raw) 在新面板上使历史响应误差增加 25.1%，其他主要响应也变差，因此保留 row(source)。应用实验进入研究材料整理、论文写作与作者审阅；CKD 的无噪精确理论按上述新计划继续推进。

## 复核已保存结果

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 experiments/ckd_archive_20261205/verify_archive.py
```

这条命令核对文件、70 份冻结权重与锁定参数，重放已有端点并复算汇总。它不训练网络或增加实验样本。所需依赖、符号链接要求及原始训练大文件的保存范围见复现说明。

## 稿件与发布状态

稿件尚未发表，目标为 ICML 2027。仓库当前公开；研究负责人于 2026 年 12 月 5 日明确授权把本次代码、数据和结果上传到当前公开仓库。此授权替代旧 README 和工作规范中针对本次归档的私有仓库限制。研究材料中的已核验命题与论文正式采用分开管理，主要数学主张的定稿仍由作者及数学合作者审定。

原始稿件与历史版本保持可追溯。归档不将研究结论自动写成已被作者采纳的论文定理。

## Author source

- `paper/` contains the 10 original LaTeX/Bib/CSV files imported **byte-for-byte unchanged** from `Final_version_for_CKD （论文源码）.zip` (2026-11-24).
- `paper/SOURCE_IMPORT_MANIFEST.json` records the input archive SHA-256 and each file's hash. Git blobs were independently checked against original local `git hash-object` values.
- The archive contains no Python script that generated the CSVs.
- The original main `.tex` includes a stray `\\` after its title; fix only through a separate, reviewable commit and keep the original snapshot reachable.

## Collaboration workflow

1. ChatGPT manages research planning, GitHub branches, proof review, integration, and manuscript editing.
2. The user gives a standalone task ZIP to a local DeepSeek agent. The agent **does not clone, read, or push to this repository**.
3. Agent generates a self-contained `CKD_R01_RESULTS.zip` with proof statements, exact checks, logs, limitations, and candidate prose, and returns it to the user.
4. The user uploads the results to ChatGPT; ChatGPT independently audits findings and archives research evidence in this repository. Coauthors approve substantive mathematical claims before manuscript integration.
5. Unresolved or disproved claims remain explicitly documented rather than silently included in the paper.

## Directories

- `paper/`: original LaTeX/Bib/CSV and adopted revisions (with distinct commits and audit trail)
- `agent_tasks/`: internal task definitions
- `docs/WORKFLOW.md`: operational policy
- `docs/RESEARCH_LEDGER.md`: current task status
- `research/round-XX/`: audited agent outputs after the user returns them
- `experiments/`: completed experiment code and configuration
- `runs/`: original experiment reports, metrics and frozen weights
- `research_materials/`: checked theory, later experiment data, analysis and provenance
- `research_notes/`: frozen pilot and closeout experiments with their original reproducible layout

## Scope

Finite-order linear recurrences; state lifting vs. CKD fixed-point semantics; source and row normalization; shared two-lag geometry; and prediction vs. operator recovery. Avoid unrelated architecture excursions and unverified performance claims.

The pre-integration README is retained at [docs/history/README_pre_integration_20261205.md](docs/history/README_pre_integration_20261205.md). Historical confidentiality language there records the previous workflow; current publication scope is specified above.

