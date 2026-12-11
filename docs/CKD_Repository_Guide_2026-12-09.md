# CKD 仓库导航 · 2026-12-09

> **2026-12-12 当前入口：** [成果总表](../research_materials/consolidation_2026-12-12/01_PROJECT_RESULTS.md) · [无噪保障](../research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md) · [一般理论与含噪计划](../research_materials/consolidation_2026-12-12/03_RESEARCH_PLAN.md)。本页保留 12 月 9 日的历史导航与背景；专门周期、固定根式频率、算术端点和低谷任务已停止。


**接续研究从 [仓库当前入口](../START_HERE.md) 和 [课题总览](CKD_Project_Overview_2026-12-09.md) 开始。** 最新证明、独立审查与准确缺口见 [实际续研入口](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/README.md)。当前问题是无噪二阶 CKD 在哪些条件下能够预测、恢复算子，以及达到给定精度需要多少历史和深度。冻结的 62 道原题中，53 项已通过结构验收，尚余 6 项数学题和 3 项整合题，项目状态为 **INCOMPLETE**。普通 Transformer 的冻结模型补充实验已于 12 月 5 日收尾。两条线各有自己的证据和完成标准。

## 第一次接手

| 顺序 | 要解决的问题 | 去哪里读 |
|---|---|---|
| 1 | CKD 如何用已揭晓的历史预测下一步？在线更新、固定前缀求解、独立重启各在测什么？ | [当前模型与 L1–L4 定义](../research_materials/theory_work/exact_closure_2026-12-09/01_CONTEXT_AND_MODEL.md)；想了解训练模型、数据和历史实验，读 [研究总览](CKD_Research_Overview.md)。 |
| 2 | 哪些结论能引用，哪些仍待审？ | [原交接状态与证据等级](../research_materials/theory_work/exact_closure_2026-12-09/02_STATUS_AND_EVIDENCE.md)、[原执行端阶段报告](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/FINAL_REPORT.md)、[七卷规范工作稿及定理地图](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/canonical/06_THEOREM_MAP.md)。工作稿的全量整编仍待 I0.1 终验。 |
| 3 | 六个现存数学缺口分别在哪里？ | 先读[逐原合同缺口审计](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/REMAINING_CONTRACT_AUDIT_v02.md)。下列原交接卡用于历史定位：[剩余计划](../research_materials/theory_work/exact_closure_2026-12-09/03_REMAINING_PLAN.md)、[A 线两题](../research_materials/theory_work/exact_closure_2026-12-09/tasks/A_REMAINING.md)、[B 线六题](../research_materials/theory_work/exact_closure_2026-12-09/tasks/B_REMAINING.md)、[C 线已审结果](../research_materials/theory_work/exact_closure_2026-12-09/tasks/C_REUSABLE.md)。C 线 21/21 均已过关，整编时复用。 |
| 4 | 某个结论是否覆盖了原题的全部量词？ | 对照 [62 题冻结注册表](../research_materials/theory_work/exact_closure_2026-12-09/work/plan/04_QUESTION_REGISTER.json)、[原始任务卡](../research_materials/theory_work/exact_closure_2026-12-09/work/tasks/)、[正式账本](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json)。从账本追到对应版本的正文及独立审查；局部子域的双审按该子域引用。 |
| 5 | 如何换平台继续？ | [执行与交付规则](../research_materials/theory_work/exact_closure_2026-12-09/04_ONLINE_EXECUTION.md)、[仓库版完整启动提示词](CKD_GitHub_Start_Prompt_2026-12-09.md)。当前在接续目录运行 `python3 -B tools/verify_handoff.py --phase resume`，然后建立新运行记录，沿现有账本推进；`intake` 只检查历史首次导入提交。 |

## 第四检查点的新材料 · 2026-12-10

[本轮十二包索引](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/CHECKPOINT_04_ACCEPTED_RESULTS.json)连接A族率、物理谱边缘、八个source子结果及两个matched-row子结果。[精确余项](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/REMAINING_CONTRACT_AUDIT_v02.md)逐条删除过时待办，保留指定例外初相、原末槽联合量词和同物理容差匹配。[原子清单](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/REMAINING_ATOMS_v02.json)可供新执行端直接分工；父题计数仍53/62。

## 论文与早期四轮工作 · 11 月 24–26 日

| 材料 | 具体用途和版本 |
|---|---|
| [作者稿 LaTeX](../paper/ckd_two_lag_revised.tex)、[原始 CSV](../paper/data/)、[作者源导入清单](../paper/SOURCE_IMPORT_MANIFEST.json) | 11 月 24 日导入的 10 份 TeX、Bib、CSV 文件有逐件哈希。当前主文件含 11 月 25 日标题与 PDF 元数据维护，初始字节可按清单追溯。预检记录了 7 页 PDF、参考文献工具链和模板验证的当时状态。[构建预检](../paper/BUILD_PREFLIGHT_2026-11-25.md) |
| [R01 逐件索引](../research_materials/provenance/rounds/round-01.md) | 四格归一化的固定点、双头分母条件、Fig.12 的预测与算子误差分离、共享几何补充。 |
| [R02 逐件索引](../research_materials/provenance/rounds/round-02.md) | 修正固定点的优化解释、持续激励条件、退化参数和尺度预算，补齐构造细节。 |
| [R03 逐件索引](../research_materials/provenance/rounds/round-03.md) | 复核前两轮的证明与条件数界，重建原稿实验脚本，收紧论文主张。Fig.1 有逐行核对；Table 1 的当时重建缺少原逐样本与随机数记录。[11 月 25 日状态与核验范围](CURRENT_RESEARCH_STATUS_2026-11-25.md) |
| [R04 逐件索引](../research_materials/provenance/rounds/round-04.md) | 专项证明审查、文献优先性比较、有限周期相容性判据、交作者审定的命题。严格正定核在有限不同输入上的插值限定了早期失配叙述的适用域。 |
| [按命题查证明](../research_materials/reference/proofs.md)、[原稿与新增成果对照](../research_materials/reference/original-paper.md)、[四轮来源总表](../research_materials/provenance/README.md) | 七篇主题稿串起状态表示、有效目标、相容性、预测预算、共享几何、恢复和 Attention 构造。原四轮 ZIP、去重后展开的原件、分支快照与旧合订稿均有来源映射。[科研阅读入口](../research_materials/README.md) · [原包与快照](../research_materials/archive/) · [原始路径映射](../research_materials/provenance/source_manifest.csv) |

论文拟投 ICML 2027，正式数学主张由作者和数学合作者审定。研究报告、候选论文小节和任务签核分别记录撰稿、实验和题目进度；查看论文已经写入什么，应以 [稿件各节](../paper/sections/) 为准。

## 机制、训练与冻结模型 · 至 12 月 5 日

| 阶段 | 要查的事实 | 程序和证据 |
|---|---|---|
| Route A 原始实验 | M1 检查周期与归一化，M2 检查共享几何，M3 对照给定权重的 Attention 与 CKD 逐层计算，R1 检查预测与算子恢复。正式训练另有 7 种模型，测试时冻结参数。 | [设计](../CKD_Route_A_Experimental_Design_v1_1.md) · [数据、模型、训练和评测说明](../runs/route_a/README.md) · [程序](../experiments/route_a_local/) · [全部运行结果](../runs/route_a/) |
| 正式训练导出 | 用冻结检查点进行推理，按模型、条件和种子定位。N0 验收了 70 个适配器，其中 3 个模型另做全量 128 系统回放。 | [70 份推理权重](../runs/route_a/train_eval/final_review/weights/) · [权重索引](../runs/route_a/train_eval/final_review/weights_index.csv) · [适配器](../experiments/ckd_next_work_20261130/frozen_adapter.py) |
| 11 月 30 日 T0–T7 理论补强 | 给出时序和基线、周期目标相容性、有限精度、长度与深度、可见与完整恢复、噪声与信息界，以及实验卡和复核。后续精确理论引用其中的已审结果。 | [逐项理论报告](../research_materials/theory_work/2026-11-30/00_overview.md) · [命题表](../research_materials/theory_work/2026-11-30/claim_ledger.csv) · [复核脚本和说明](../research_materials/theory_work/2026-11-30/verification/) |
| 11 月 30 日 N0–N7 诊断 | 核验原模型，执行冻结查询、数值稳定性、有限深度、长度、第二滞后、噪声诊断及综合复核。引用 N6 的 BCLS 风险时须看复核中的近奇异求逆修正。 | [执行总表](../research_materials/next_work/2026-11-30/00_overview.md) · [执行程序](../experiments/ckd_next_work_20261130/) · [数表与原始证据索引](../research_materials/next_work/2026-11-30/evidence_index.csv) · [独立结果复核](../research_materials/reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md) |
| 12 月 5 日冻结模型分析 | 从先导试验到固定 CKD 参数拟合、有限步分解，再比较普通 Transformer 的历史、当前输入及交互响应。 | [先导](../research_notes/ckd_focused_pilot_2026_12_05/) · [拟合代码](../experiments/ckd_mechanism_fit_20261205/) · [参数锁与拟合结果](../research_materials/ckd_mechanism_fit_20261205/) · [普通模型代码](../experiments/ckd_ordinary_local_20261205/) · [端点、协议和汇总](../research_materials/ckd_ordinary_local_20261205/) |
| 12 月 5 日归一化对照与收尾 | 两个独立系统面板见到稳定的部分历史响应对应。固定参数、四步更新和核度量，在新面板上以 row(raw) 替换 row(source)，raw 模型的历史响应相对误差由 0.4116 升至 0.5151。普通模型补充实验线据此保留 row(source) 并收尾，完整内部机制仍开放。 | [普通模型分析](../research_materials/reviews/2026-12-05/CKD_Ordinary_Results_Analysis_2026-12-05.md) · [收尾报告](../research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md) · [执行锁、程序及结果](../research_notes/ckd_closeout_2026_12_05/) · [候选论文实验小节](../research_materials/reviews/2026-12-05/CKD_Paper_Experiment_Section_2026-12-05.md) |

## 无噪精确理论 · 12 月 6–9 日

| 阶段 | 应如何使用 |
|---|---|
| **12 月 6 日，两份理论报告** | [Gemini 原始 Word](../research_materials/external_reviews/2026-12-06/01_Gemini_CKD_Theory_Convergence.docx) 与 [逐项数学审查全文](../research_materials/external_reviews/2026-12-06/02_CKD_Mathematical_Review_Full.md) 记录原意见及分歧。[双报告说明](../research_materials/external_reviews/2026-12-06/README.md) 给出版本、哈希及 REC-08/REC-10 的编号勘误。 |
| **12 月 7 日，首轮结果与独立复核** | [首轮结果](../research_materials/theory_work/noiseless_swarm/FINAL_REPORT.md) 留存送审时的表述。[独立复核](../research_materials/reviews/2026-12-07/CKD_L1-L4_Review_2026-12-07.md) 与 [勘误及补证](../research_materials/reviews/2026-12-07/CKD_Proof_Corrections_2026-12-07.md) 说明 L1–L4 的声明域、联合深度 B 的替换证明和 L4 指数改进。具体原件见 [131 文件导入清单](../research_materials/reviews/2026-12-07/IMPORT_MANIFEST.json) 与 [复算日志](../research_materials/reviews/2026-12-07/audit_work/fresh_logs/summary.json)。 |
| **12 月 7 日，第二轮计划、返回成果及其审计** | [当时的精化计划](../research_materials/theory_work/exact_refinement_2026-12-07/README.md) 记录 A/B/C 原分工。执行后的 [A0/A1、B0/B1、C0/C1 六项返回成果](../research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/README.md) 和 [第二轮独立审计](../research_materials/theory_work/exact_closure_2026-12-09/work/inputs/CKD_Exact_Refinement_Audit_2026-12-07.md) 已随 12 月 9 日包收存，涵盖两频可见率、真实单频传播改进、有限样本包络及辅助诊断勘误。旧计划所写“尚未启动”仅指其编制时间。 |
| **12 月 9 日，停机时的原执行状态** | [原执行端完整工作树](../research_materials/theory_work/exact_closure_2026-12-09/work/) 保存返回的 969 个文件，含合同、冻结输入、已审证明与待审稿。停机时账本记录 R0 5/5、A 15/17、B 10/16、C 21/21、I0 0/3；当前账本已随实际续研增量更新。51 项包括 42 PROVED、3 CLASSIFIED、4 FIXED、2 INTEGRATED。旧 RESUME、运行日志及停止回执按原时间解释。 |
| **12 月 9 日，跨平台接续** | [交接目录](../research_materials/theory_work/exact_closure_2026-12-09/) 共 1,015 个文件，含上述原件；[逐文件移交清单](../research_materials/theory_work/exact_closure_2026-12-09/TRANSFER_MANIFEST.json) 与 [导入核验](../research_materials/theory_work/exact_closure_2026-12-09/audit/INTAKE_VERIFICATION.json) 用于确认完整性。[导入时逐题状态](../research_materials/theory_work/exact_closure_2026-12-09/provenance/QUESTION_STATUS_AT_IMPORT.csv) 与 [开放原合同](../research_materials/theory_work/exact_closure_2026-12-09/provenance/OPEN_ORIGINAL_CONTRACTS.json) 可作基准。当前采用仓库版提示词接续现有账本；原包的外层 05 启动词保留 ZIP 交付来源，内层 work 的旧初始化模板只用于历史追溯。 |

## 按需要核验

**当前续研分支。** 切到 `research/continuation-20261209`，在接续目录运行 `python3 -B tools/verify_handoff.py --phase resume`，预期 53 项通过、9 项待办、无错误、退出码 2。下面的 `intake` 仅描述原始导入提交，不能用来拒绝当前合法增量。

**核验 12 月 9 日接续材料。** 从仓库根目录进入接续目录，用 Python 3.10 或以上运行。原始导入状态应为 `HANDOFF_VALID_RESEARCH_INCOMPLETE`，`integrity_valid` 为真，门槛有 11 项待办、无结构错误，进程退出码为 2；退出码 1 表示核验有误。该检查覆盖文件、哈希和门槛结构，证明内容须查对应版本的正文与审查。原回传引用的包外 12 月 9 日 Delivery_Receipt 未随附件交付。现有导入回执记录本次实际收到的内容。[原门槛输出](../research_materials/theory_work/exact_closure_2026-12-09/audit/IMPORTED_GATE_RESULT.json) · [迁移核验说明](../research_materials/theory_work/exact_closure_2026-12-09/audit/MIGRATION_VALIDATION.md)

```bash
cd research_materials/theory_work/exact_closure_2026-12-09
python3 -B tools/verify_handoff.py --phase intake
```

**复核 12 月 5 日以前的冻结实验。** 在仓库根目录运行下列命令。脚本按需从 73 个分片还原 15 个较大原件，核验 70 份冻结权重与既有参数锁，并重放已有端点。旧离线任务布局由相对符号链接提供，需保留 Git 符号链接。[复现说明与依赖](../research_materials/REPRODUCE_20261205.md) · [整合清单](../research_materials/INTEGRATION_MANIFEST_20261205.json) · [运输分片清单](../research_materials/transport/2026-12-05/TRANSPORT_MANIFEST.json) · [当时的核验回执](../research_materials/archive_checks/2026-12-05/archive_verification.json)

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 experiments/ckd_archive_20261205/verify_archive.py
```

**追查早期未收存的实验原件。** 8 个原始训练／验证／先导 NPZ、7 个封存评测 NPZ、训练现场的 .pt 检查点与优化器状态、逐批日志及完整早期评测数组仍有缺口。原生成器、切分规则、环境信息与导出的冻结推理权重已有归档。一次跨平台重建未通过原 SHA 校验，详见 [恢复记录](../research_materials/archive_checks/2026-12-05/data_restore_check.json)。作者源 ZIP 同样没有提供生成原稿 CSV 的脚本；查早期重建证据用 [R03 实验来源](../research_materials/provenance/modules/experiments-r03.md)。
