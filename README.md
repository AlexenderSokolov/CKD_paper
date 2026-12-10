# CKD_paper — 二阶 CKD 与 Transformer

**研究目标：建立二阶 CKD 的数学分析，并用它理解经过训练的 Transformer 如何利用历史预测下一步。**

当前材料连接原始理论、Attention 构造、70 份正式训练权重及后续冻结模型实验。普通 Transformer 的补充实验已收尾：保留 row(source)，把稳定的部分功能对应和仍有失配的部分一起写清楚。

## 当前入口 · 2026-12-10

**[OpenResearch Swarm 接手入口](OPENRESEARCH_START_HERE.md)** · **[完整成果和任务包](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/README.md)** · **[可直接粘贴的启动提示词](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/05_START_PROMPT.md)** · **[课题总览](docs/CKD_Project_Overview_2026-12-09.md)** · **[完整仓库导航](docs/CKD_Repository_Guide_2026-12-09.md)**

Swarm 分发 ZIP 包含当前精确理论目录、全部接手材料和导航。下文历史实验与模型权重路径属于完整 GitHub 仓库，ZIP 使用者可按导航另行读取。

本地精确理论研究因电脑问题中断，当前全部已收存成果与接续说明已解压归档到 [12 月 9 日工作目录](research_materials/theory_work/exact_closure_2026-12-09/)。新 agent 可以直接克隆仓库，继承现有成果，无需上传 ZIP 或恢复旧会话。

62 个冻结原题中，**53 项结构验收通过，剩余 6 项数学问题与 3 项整合工作**。A 为 16/17，B 为 11/16，C 为 21/21，R0 为 5/5，I0 为 0/3。研究状态仍为 **INCOMPLETE**；数学结论按具体正文与审查的条件引用。

**[检查点八的最新结果与审查](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/README.md)**：八份子成果与十六份同版非作者审稿，涵盖 source 高低幂域与全尾深度、matched row 的一般几何接口、固定立方谱包络和临界算术族。完整条件见 [中文报告](docs/CKD_Research_Progress_2026-12-10_Run08.md) 与 [当前精确余项](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/remaining.json)。A3.4、BP.3 等旧已解范围保留；本次交接整理未新增数学验收，原题仍为 53/62。

[原交接基线与证据等级](research_materials/theory_work/exact_closure_2026-12-09/02_STATUS_AND_EVIDENCE.md) · [详细剩余计划](research_materials/theory_work/exact_closure_2026-12-09/03_REMAINING_PLAN.md) · [冻结原题与当前账本](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json)。

12 月 7 日的首轮审查、第二轮计划和后续返回成果均按时间保留，路径与对应关系见完整导航。新执行端按当前入口接续，保留原账本，不使用旧首次启动模板重置任务。

## 从这里阅读

| 入口 | 内容 |
| --- | --- |
| **[当前课题总览](docs/CKD_Project_Overview_2026-12-09.md)** | 研究对象、CKD 协议、L1–L4、深度、实验关系与当前 6+3 余项 |
| [完整历史导航](docs/CKD_Repository_Guide_2026-12-09.md) | 原论文、全部历史轮次、实验权重、外部审查与最新接续证据 |
| [此前理论与实验综述](docs/CKD_Research_Overview.md) | 截至 12 月 5 日的数据、模型、实验结果与结论范围 |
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

稿件尚未发表，目标为 ICML 2027。仓库当前公开；研究负责人于 2026 年 12 月 5 日授权归档当时的代码、数据和结果，并于 2026 年 12 月 9 日再次明确同意将本次完整接续材料上传到现有公开的 AlexenderSokolov/CKD_paper 仓库。此次授权覆盖当前成果整理与在线接续。研究材料中的已核验命题与论文正式采用分开管理，主要数学主张的定稿仍由作者及数学合作者审定。

原始稿件与历史版本保持可追溯。归档不将研究结论自动写成已被作者采纳的论文定理。

## Author source

- The 10 original LaTeX/Bib/CSV files were imported **byte-for-byte unchanged** from `Final_version_for_CKD （论文源码）.zip` on 2026-11-24. The import manifest and Git history preserve that baseline; the current main TeX also includes later title/PDF-metadata maintenance described in `paper/BUILD_PREFLIGHT_2026-11-25.md`.
- `paper/SOURCE_IMPORT_MANIFEST.json` records the input archive SHA-256 and each file's hash. Git blobs were independently checked against original local `git hash-object` values.
- The archive contains no Python script that generated the CSVs.
- The original main `.tex` contained an extra line break after its title. The separate 2026-11-25 maintenance documented in `paper/BUILD_PREFLIGHT_2026-11-25.md` already repaired it; the original snapshot remains reachable.

## Collaboration workflow

1. The new Swarm opens this repository and reads `OPENRESEARCH_START_HERE.md`, the current handoff plan and its linked task cards. Historical repository guidance remains in `START_HERE.md`.
2. It verifies the imported evidence and continues the 6 open mathematical questions plus 3 final-integration questions, using the current 53/62 ledger.
3. New Swarm results, certificates, reviews and runtime records are versioned under `work/outputs/swarm_continuation/{run_id}/` in the exact theory package. Original reviewed evidence remains traceable.
4. Research acceptance, coauthor approval and manuscript integration remain separate states. Substantive changes to `paper/` are reviewed separately.
5. Results are returned through a dedicated research branch and a self-contained report. The original I0 contract also requires a reproducible complete ZIP and a delivery receipt outside that ZIP, with final synchronization and runtime closure recorded separately.

The earlier offline DeepSeek ZIP workflow is preserved in [the previous workflow](docs/history/WORKFLOW_pre_continuation_20261209.md). The user's current instruction authorizes repository-based online continuation.

## Directories

- `paper/`: original LaTeX/Bib/CSV and adopted revisions (with distinct commits and audit trail)
- `agent_tasks/`: internal task definitions
- `docs/WORKFLOW.md`: operational policy
- `docs/RESEARCH_LEDGER.md`: current task status
- `research_materials/archive/round-XX/`: historical agent outputs and provenance
- `research_materials/theory_work/exact_closure_2026-12-09/`: complete current continuation workspace
- `experiments/`: completed experiment code and configuration
- `runs/`: original experiment reports, metrics and frozen weights
- `research_materials/`: checked theory, later experiment data, analysis and provenance
- `research_notes/`: frozen pilot and closeout experiments with their original reproducible layout

## Scope

Finite-order linear recurrences; state lifting vs. CKD fixed-point semantics; source and row normalization; shared two-lag geometry; and prediction vs. operator recovery. Avoid unrelated architecture excursions and unverified performance claims.

The pre-integration README is retained at [docs/history/README_pre_integration_20261205.md](docs/history/README_pre_integration_20261205.md). Historical confidentiality language there records the previous workflow; current publication scope is specified above.


The README before this handoff is preserved at [docs/history/README_pre_continuation_20261209.md](docs/history/README_pre_continuation_20261209.md).
