# 从检查点五继续：在线研究执行入口

> 历史启动词。当前已到检查点八，最新入口为根 `OPENRESEARCH_START_HERE.md`，请使用 [OpenResearch Swarm 启动提示词](superpowers/plans/2026-12-10-ckd-openresearch-swarm/05_START_PROMPT.md)。本页旧范围保留追溯，不作为本次任务分配依据。

用户已经授权在 CKD_paper / ICML-transformer 中持续推进原精确无噪理论任务。本页继承原合同，不新增研究范围或审批步骤。

## 启动与核验

```bash
git clone --branch research/continuation-20261210 --depth 1 --filter=blob:none --sparse https://github.com/AlexenderSokolov/CKD_paper.git
cd CKD_paper
git sparse-checkout set docs research_materials/theory_work/exact_closure_2026-12-09
cd research_materials/theory_work/exact_closure_2026-12-09
python3 -B tools/verify_handoff.py --phase resume
python3 -B work/outputs/continuation_20261209/integration/verify_checkpoint05.py
```

原包检查预期退出 2、完整性为真、53 项原题通过、9 项仍待办；新检查点验证预期退出 0、7 个包、14 份最终非作者数学回执。若结果不符，先定位真正的版本/字节差异。不要把旧原始交接的 51/62 当成当前状态。

## 必须先读的当前材料

1. 仓库根目录 `AGENTS.md`、`START_HERE.md` 与 `docs/CKD_Project_Overview_2026-12-09.md`。
2. `work/outputs/continuation_20261209/README_CHECKPOINT05.md`。
3. 同目录 `integration/REMAINING_CONTRACT_AUDIT_v03.md`、`REMAINING_ATOMS_v03.json` 与 `CHECKPOINT_05_ACCEPTED_RESULTS.json`。
4. 原 `work/plan/04_QUESTION_REGISTER.json`、相关 `work/tasks/` 及 `work/plan/03_REVIEW_AND_CLOSURE.md`。
5. 同目录 `Bjoint_completion/continuation_note_v01.md` 与新正文的准确最终版本、依赖和接受记录。

旧待审文字保留作历史；正式接受取机器索引的同版记录。不要重做 A3.4、BP.3、q*=1、source 正压力线性混合例外或四周期双审登记。

## 当前最直接的数学入口

| 线 | 从哪里继续 | 不能跳过的区分 |
|---|---|---|
| matched row 全联合 | `continuous_depth_interface_v02.md` 的真实连续末槽极限、精确能量和可选点值式 (19) | 深度积分与指定深度点值；常数 1 Loewner 近路已被合法例否定 |
| source 指定初相 | `isometric_all_phases_v01.md` 式 (24)，或其他直接物理路线 | 实际等距、有限任意度量已解范围，与一般非等距无限闭包分别处理 |
| A-L2.3 | `sigma2_frozen_family_v02.md` 之外的原合法参数组，以及固定根式端点和低谷 | 固定成员与逐 N 族上确界；有限枚举与无限算术命题 |
| BP.2/B3.4/B3.6 | 新首达层数和 source 逐槽下界进入原同系统/同目标/同容差配对 | 真实 Duhamel 差、总物理误差、求解误差各自保留 |

连续协方差点值界和旧夹层 J 都是可选充分路线。失败一条方法不能关闭原全称题，也不能制造额外必答义务。原任务不要求额外分类任意自适应停机或任意不可计算实数输入。

## 执行要求

按平台实际可用槽位并行分工；新证明至少两位不同非作者逐式/对抗复核，绑定相同最终版本与依赖 SHA-256。作者不能签自己的稿；参与关键推导的主控也必须列入作者排除集合。保留全部旧受审字节，新增版本、证书与接受记录。

每次留下最后已证式、首个未闭合式、已排除路线、准确余项与实际运行状态。只把已完成的同步写成已同步；不要沿用历史“正在运行”的会话或声称未启动的后台活动。原数学父题未全闭合时总项目保持 INCOMPLETE；阶段检查点可以真实保存并继续恢复。
