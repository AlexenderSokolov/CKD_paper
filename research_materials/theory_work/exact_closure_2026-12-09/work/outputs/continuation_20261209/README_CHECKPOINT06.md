# 检查点六：2026-12-10 实际续研入口

接续基线：`e0de3a3e6f90db714c519230a4eaff630f1c5704`。**原题仍 53/62，INCOMPLETE。** 本轮八份新数学稿均已由两名不同非作者独立审查同一最终版本。十六份数学回执、135 个唯一绑定文件已通过结构核验。正式范围以接受索引及回执为准。

| 入口 | 用途 |
|---|---|
| [完整结果与准确剩余范围](integration/REMAINING_CONTRACT_AUDIT_v04.md) | 对象、定理、实际见证、两条被否定的可选路线及原题缺口 |
| [正式接受索引](integration/CHECKPOINT_06_ACCEPTED_RESULTS.json) | 八份最终稿与各自两名非作者审查的字节绑定 |
| [真实物理路径的坏槽与返回](Bsource_run06/physical_schedule_oscillation_v01.md) | 第八稿，直接证明同一个固定系统上整层带物理大误差和预选可数调度的各自任意准确返回 |
| [机器可读余项](integration/REMAINING_ATOMS_v04.json) | 原合同覆盖及可选路线状态，保持父题计数 |
| [source 接续记录](Bsource_run06/continuation_handoff_v01.md) | 非零 Perron 均值定理、指定初相入口零点反例、系数及末槽观察缺口 |
| [matched-row 接续记录](Bjoint_run06/handoff_v01.md) | 加权 Lyapunov 家族、错误全驱动因子化、真实切向驱动表示和点值缺口 |
| [独立范围与证据审计](integration/CHECKPOINT_06_SCOPE_AUDIT_v01.md) | 原合同、报告、作者排除、版本和验收结构的额外审查 |
| [证据核验程序](integration/verify_checkpoint06.py) | 核验八包、十六回执、全部 manifest 依赖、作者补充声明及父题覆盖 |
| [检查点核验记录](runtime/CHECKPOINT_06_GATE.json) | 原包/父题检查、上一检查点保持情况与本轮证据结构 |
| [干净版本复算](runtime/RUN06_CLEAN_REPLAY.json) | 实际内容提交的独立导出、确定性精确脚本复算及输出字节比较 |

作者稿及 manifest 保留冻结提交时的“待审”文字。最终数学接受由这里列出的双非作者回执决定。入口零点包通过[共同作者声明](Bsource_run06/authorship_addendum_v01.md)把 root 计入作者；root 与 source06 均不担任该包的独立审稿。其余各包的实际作者和审稿人逐项登记。

## 复查

从 `research_materials/theory_work/exact_closure_2026-12-09` 执行：

```bash
python3 -B tools/verify_handoff.py --phase resume
python3 -B work/outputs/continuation_20261209/integration/verify_checkpoint05.py
python3 -B work/outputs/continuation_20261209/integration/verify_checkpoint06.py
```

第一条预期退出 **2**：文件完整、53 项通过、九个父题仍待办、没有结构错误。第二条验证第五检查点继续成立，预期退出 **0**。第三条预期退出 **0**，验证八包与十六份最终回执。后两项只核验字节、范围声明和独立审查结构；无限定理的数学依据仍是原证明与审稿。另可运行 `python3 -B work/outputs/continuation_20261209/runtime/replay_checkpoint06.py`，使用 SymPy 在临时副本中重建有限证书。

## 接续的实际位置

| 主线 | 最后已得 | 第一个尚未闭合的数学步骤 |
|---|---|---|
| Matched row 一般 joint | 连续深度等价、积分能量、本轮统一 \(\ell^2\) 界和真实切向驱动恒等式 | 指定末槽的 \(C/T\) 点值界，或直接真实目标的较弱一致界 |
| Source 指定例外初相 | 非零 Perron 均值域的全部次线性路径；零均值实际入口无穷正零点反例；指定非等距标量族中稠密参数集的真实坏槽及返回 | 已覆盖域以外，允许入口零点的有限残差系数下界与真实坏槽观察，或原路径的合法反例 |
| 固定根式算术 | 改善的全大整数低谷下界、端点与同时 Pell 余量定量等价 | 端点常数正负、精确低谷及未覆盖的合法冻结参数族 |

一般入口有限幂下界已经有真实反例；全矩阵 \(C\preceq K AHA^*\) 也已在固定合法系统上被否定。不要继续把这两个式子当作必能证明的引理。原全联合目标和原规定路径仍完整保留，可以使用其他有效方法完成。

固定前缀深度分类不自动给出前缀一致常数；有限精确检查不自动覆盖无限轨道；阶段同步不自动关闭最终 I0.1–I0.3。A3.4、BP.3、\(q_*=1\)、source 正压力线性混合例外和 C 组 L3/L4 保持已接受状态。
