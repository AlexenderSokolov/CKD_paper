# 新 agent 从这里接手 CKD

**最新交接：[OpenResearch Swarm 根入口](OPENRESEARCH_START_HERE.md) · [成果与剩余任务](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/README.md) · [可直接粘贴的启动词](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/05_START_PROMPT.md)。** 数学基线为检查点八，53/62。本次迁移包同时支持本地仓库和完整文件快照；以下保留仓库背景与历史导航。

**当前任务：在精确无噪条件下，接续完成 L1–L4 与长度/深度收敛的剩余研究。** 用户已于 2026-12-09 授权把当前材料整理到现有 GitHub 仓库，并由在线 agent 从仓库接手。直接克隆本仓库即可，不需要上传 ZIP 或恢复旧电脑。

## 当前实际续研入口

**[检查点八](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/README.md) · [本轮中文报告](docs/CKD_Research_Progress_2026-12-10_Run08.md) · [独立覆盖审计](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/scope_audit.md) · [未解项](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/remaining.json)**

本轮八份证明经十六份同版非作者 AI 数学复核。source 的非恒定轨道全尾深度已定位到有界误差，高幂次覆盖 1/2 < β < 1，低幂次有按维数划分的全初相区间。matched row 在任意实际正定度量和共振关系下取得新的联合收敛充分条件。固定立方例和临界算术族另有定量结果。原题仍为 **53/62**。

已有合法增量请用 `python3 -B tools/verify_handoff.py --phase resume`。历史[检查点七](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run07/README.md)、[检查点六](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/README_CHECKPOINT06.md)及所有已审版本保留。

## 先建立整体理解

| 顺序 | 文件 | 读完应知道什么 |
|---|---|---|
| 1 | **[课题总览](docs/CKD_Project_Overview_2026-12-09.md)** | 研究动机、真实数据、模型、CKD 的几种含义、L1–L4、训练实验与当前精确理论的关系 |
| 2 | **[完整仓库导航](docs/CKD_Repository_Guide_2026-12-09.md)** | 原论文、历史轮次、训练模型、外部审查及最新成果分别在哪里，引用哪一版 |
| 3 | [当前接续包入口](research_materials/theory_work/exact_closure_2026-12-09/00_START_HERE.md) | 51/62、8 项数学与 3 项整合是原交接基线；当前 53/62、6 项数学与 3 项整合见上方实际续研入口 |
| 4 | [详细接续计划](research_materials/theory_work/exact_closure_2026-12-09/03_REMAINING_PLAN.md) | 优先审稿、五条研究方向、依赖、验收与持续推进要求 |
| 5 | **[Swarm 启动提示词](docs/superpowers/plans/2026-12-10-ckd-openresearch-swarm/05_START_PROMPT.md)** | 从当前检查点启动；旧检查点五提示词保留为历史 |

## 当前状态

| 分组 | 已闭合 / 原题 | 剩余 |
|---|---:|---|
| R0：修正和基线 | 5/5 | 新平台另作运行预检 |
| A：L1/L2 | 16/17 | A-L2.3；A3.4 已完整分类 |
| B：长度与深度 | 11/16 | BP.2、B3.3-paths、B3.3-universal、B3.4、B3.6；BP.3 已完整关闭 |
| C：L3/L4 等 | 21/21 | 复用已审结果并做最终整编 |
| I0：统一交付 | 0/3 | I0.1、I0.2、I0.3 |

当前 **53/62** 是冻结原题的证据结构验收数。研究状态仍为 **INCOMPLETE**。既有续研已完整关闭 A3.4 和 BP.3，其余新结果按子定理登记；余下 6 项数学和 3 项整合。依据为 [当前账本](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json) 与 [新检查记录](research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/accepted_results.json)。原交接的 51/62 基线保留作历史。

## 克隆与首次检查

完整克隆：

```bash
git clone --branch research/continuation-20261210 https://github.com/AlexenderSokolov/CKD_paper.git
cd CKD_paper
```

如果平台空间或传输有限，只取当前理论研究需要的目录：

```bash
git clone --branch research/continuation-20261210 --depth 1 --filter=blob:none --sparse https://github.com/AlexenderSokolov/CKD_paper.git
cd CKD_paper
git sparse-checkout set docs research_materials/theory_work/exact_closure_2026-12-09
```

后一方式得到全部最新理论原件及接手说明；查其他历史材料时用 `git sparse-checkout add` 补所需目录。只读课题总览时也可以直接打开网页链接。

在接续目录执行：

```bash
cd research_materials/theory_work/exact_closure_2026-12-09
python3 -B tools/verify_handoff.py --phase resume
python3 -B work/outputs/continuation_20261209/run08/integration/verify_checkpoint08.py
```

Python 3.10+，上述命令仅需标准库。当前预期 `integrity_valid=true`、53 项结构通过、9 项待办、无错误，退出码 **2**。退出 1 表示文件或证据结构有误。当前分支使用 `--phase resume`；`intake` 只用于原始交接提交。第二条检查点命令预期退出 0，验证第八轮 8 个接受包、16 份同版数学回执、列示哈希及有限代数复算。检查脚本验证合同、文件和签署结构，数学判断由正文及独立审查承担。另有使用 SymPy 的有限精确证书复算程序，见第六检查点入口。

## 正确接续的位置

- 完整接续目录含 **1,015 个原包文件**，其中 `work/` 是用户回传的 **969 个原件**；两层原目录和清单保持原字节。
- 原题范围来自 `work/plan/04_QUESTION_REGISTER.json` 和 `work/tasks/`。正式原题状态仍在 `work/outputs/CLOSURE_LEDGER.json`。
- 本次 Swarm 的新证明、计算、审稿和运行记录放入 `work/outputs/swarm_continuation/{实际运行ID}/` 的版本化目录。历史 `continuation_20261209/` 原件保留。总账里的证据路径仍相对 `work/`，以 `outputs/` 开头。
- 对已审主稿和回执保留字节。新工作通过增量稿和可变规范卷连接，避免破坏既有完成项的哈希绑定。
- 包内旧首次启动词、Windows 盘符、Swarm 会话与历史“正在运行”信息用于追溯。当前按本页和仓库版提示词启动，继承当前 53/62 的现状。

四周期补登记及停机前稿件复核已经完成，不重复启动这些任务。先读最新续研入口的已接受结果和准确缺口，再进入原任务卡。原 [A 接手卡](research_materials/theory_work/exact_closure_2026-12-09/tasks/A_REMAINING.md)、[B 接手卡](research_materials/theory_work/exact_closure_2026-12-09/tasks/B_REMAINING.md) 保留交接时的文件定位；状态以当前账本和新同版审查为准。

仓库迁移的文件、版本与验证信息见 [导入说明](docs/CKD_Repository_Import_2026-12-09.md)。用户没有设置项目总时间或费用上限；在平台实际权限和能力内持续推进，按原任务卡完成独立审稿与最终交付。
