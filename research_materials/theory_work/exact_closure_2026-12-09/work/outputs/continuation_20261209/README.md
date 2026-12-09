# 2026-12-09 实际续研：证明、证书和审查

用户已改为由当前 agent 直接执行剩余研究。本目录保存实际推导与计算；不是另一份待启动计划。基线提交为 `4b24095ac092101b1e51c946f4cc5713c344ac77`，工作分支为 `research/continuation-20261209`。

**当前原题完成数仍为 51/62，研究 INCOMPLETE。** 原题的冻结合同不缩小；已接受的新子定理不能替代父题全部要求。C 线原有21项闭合结果继续沿用。

## 已实际接受的本次增量

| 结果 | 证据入口 | 接受范围 |
|---|---|---|
| 补齐 B3.4 无直流四周期子项登记 | [登记](integration/B3_4_QUARTER_TURN_ACCEPTANCE.json) | 核对原两份独立回执、正文与全部工件哈希；父题仍 PARTIAL。两份回执本身的哈希不同 |
| matched row 从 `2γ<b` 放宽到 `γ<b` | [逐式审查](Bstrip/report.md)、[对抗审查](Bstrip/adversarial_review_v1.md)、[接受登记](integration/BSTRIP_ACCEPTANCE.json) | 对一个固定真实系统，在声明的共同条带严格预算内，所有整数联合路径 `T,L→∞` 的物理末槽收敛。未覆盖超出预算的域 |
| 短对数路径的严格半指数窗口 | [正文](Bwindow/short_log_half_window_v01.md)、[限定与订正](Bwindow/ACCEPTED_SCOPE.md)、[接受登记](integration/BWINDOW_ACCEPTANCE.json) | 固定立方数混合系统，真实余项 `O(L/t+L²/√t)`；两物理输出的二倍窗口率在 `c log(1/q*)<1/2` 下成立。临界等号与真实谱边缘尚未决定 |
| 完整第十档及相邻小区间 | [正文](Aexp/theorem_band10.md)、[独立证书审查](Aexp_review/review.md)、[第二审查](Aexp_review/root_equation_review.md)、[接受登记](integration/AEXP_BAND10_ACCEPTANCE.json) | 对每个固定 `λ∈[1.0682,1.0758]`，原单位与相对误差均沿全整数发散。四个主根的次主迹均严格非零，包含两档切换点 |

这些结果均由两个不同的非作者身份审查同版工件。子定理接受记录明确列出排除范围。关于短对数定理，只有 `q*<1` 时新条件才严格扩大实际斜率域；若 `q*=1`，旧、新条件均允许任意固定 `c>0`。

## 新谱证书及继续中的数学

[谱证书正文](Bspectral/report.md) 和 [机器证书](Bspectral/certificate.json) 给出候选严格界 `q*>0.98009420`，目标是原固定系统的第一物理下一槽输出。新实现用有向输入、定点整数和无限 Haar 传递误差，不依赖旧 BLAS 中心值。主控逐式审查和独立误差预算检查通过；本检查点的独立对抗审查仍在进行。验收状态以之后的 `integration/` 接受记录为准。

A 线还在继续研究更高档及近一信号向尾系数的传播。有限新增档数和随参数移动的瞬态峰不能证明每个固定参数的最终行为。B 线继续研究一般实际 G 的 source 有效全尾门槛、强小除数联合路径及同域物理必要率。A-L2.3 的固定根式端点与低谷匹配仍是原题义务。

## 如何核验和接续

本分支已含新增研究和可变账本更新。在接续包根运行：

```sh
python3 -B tools/verify_handoff.py --phase resume
```

`intake` 用于原始交接基线；不能用它拒绝合法新增文件或要求把当前账本恢复旧值。当前预期退出2、完整性有效、51项结构通过、11项待办、零结构错误。检查器不替代数学审查。

- [执行进展](runtime/EXECUTION_PROGRESS.md) 记录已经完成的推导与验收。
- [实际平台](runtime/PLATFORM_READBACK.json) 和 [运行快照](runtime/RUNTIME_STATE.json) 只记录当前平台证据，不继承外部平台的2 CPU/4 GB或无Notion说法。
- [最近结构检查](runtime/CHECKPOINT_01_GATE.json) 与原 [62题账本](../CLOSURE_LEDGER.json) 保留实际未完成状态。
- 原始已审证明、旧证书、任务卡与注册表保持原字节。新稿、复算与审查分别保存，不以覆盖旧文件消除历史缺口。

这是运行检查点；最终数学整合、最终同步和全部活动结束的 I0 条件尚未全部满足。
