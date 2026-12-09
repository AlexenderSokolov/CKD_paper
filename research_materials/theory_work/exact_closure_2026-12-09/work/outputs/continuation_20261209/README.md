# 2026-12-09 实际续研：证明、证书和审查

用户已改为由当前 agent 直接执行剩余研究。本目录保存实际推导、精确计算与独立审查。原交接基线为 `4b24095ac092101b1e51c946f4cc5713c344ac77`，续研分支为 `research/continuation-20261209`。

**当前为 52/62，研究仍 INCOMPLETE。BP.3 已按完整原题关闭；尚余 7 项数学问题和 3 项最终整合。** 冻结合同没有缩小，已接受子定理不代替父题要求。C 线原有 21 项继续沿用。

## 本次已接受的结果

每一行都有两名不同非作者针对同版正文的审查；需要计算的行还包含独立实现。正文中保留的“待审”是作者冻结时的历史状态，当前以这里链接的接受登记为准。

| 结果 | 正文与验收入口 | 准确范围 |
| --- | --- | --- |
| **BP.3 全题解决** | [全秩证明](Bfixed/source_all_ranks_v01.md)、[可计算输入](Bfixed/physical_input_v02.md)、[逐式审查](Bfixed_review/root_equation_review.md)、[对抗审查](Bfixed_review/adversarial_review.md)、[接受登记](integration/BP3_ACCEPTANCE.json) | 任意固定有限频守恒实 AR(2)、任意实际 G 正定，含非周期、共振、退化和任意小除数。给可计算 source 全尾 T0；同一前缀全部 L≥L0 达到物理容差，并控制非正规瞬态和短/深包络。没有新增小除数假设 |
| 完整第十档 | [正文](Aexp/theorem_band10.md)、[接受登记](integration/AEXP_BAND10_ACCEPTANCE.json) | 每个固定 λ∈[1.0682,1.0758] 的绝对与相对误差沿全整数发散，4 个主根的次主迹严格分离，含切换点 |
| 第十一至十三档 | [正文](Aexp/theorem_bands11_13.md)、[接受登记](integration/AEXP_BANDS11_13_ACCEPTANCE.json) | 连续覆盖 [1.0527,1.0682]，170 个闭单元、14 个主根，全部次主迹严格非零；独立连续覆盖与另一精确递推复核 |
| 统一近一结论 | [正文](Aexp/explicit_high_band_threshold.md)、[接受登记](integration/AEXP_HIGH_ACCEPTANCE.json) | 每个固定 0<log λ≤10^-48 的绝对与相对误差均无界，包含切换点。允许有界子序列，不声称逐槽趋无穷 |
| A-L2.3 全整数下界收紧 | [正文](Asharp/curved_mass_band.md)、[接受登记](integration/ASHARP_CURVED_MASS_ACCEPTANCE.json) | Y_N≥c M_N^(1+d)/(log M_N)^3，d=min(1/2,2/(σ−1))，覆盖每个充分大的整数及固定类全部成员；原根式下对数指数由 [1,2] 收紧到 [3/2,2] |
| 根式端点有限证书与算术限制 | [正文](Asharp/radical_endpoint.md)、[独立证书](Asharp_review/independent_endpoint_result.json)、[接受登记](integration/ASHARP_ENDPOINT_ACCEPTANCE.json) | 高度≤2^1024 的全部候选经两种精确枚举复核，有限最小值在 [49131561000,49131561001]×10^-15。普通转置逼近消失仅单向推出 Littlewood 乘积结论；无限临界常数仍未决定 |
| matched row 条带从 2γ<b 放宽到 γ<b | [逐式](Bstrip/report.md)、[对抗](Bstrip/adversarial_review_v1.md)、[接受登记](integration/BSTRIP_ACCEPTANCE.json) | 一个固定真实系统在声明的共同解析条带严格预算内，全部整数 T,L→∞ 路径的物理末槽收敛；超预算域尚未关闭 |
| 短对数路径半指数窗口 | [正文](Bwindow/short_log_half_window_v01.md)、[范围订正](Bwindow/ACCEPTED_SCOPE.md)、[接受登记](integration/BWINDOW_ACCEPTANCE.json) | 固定立方数混合系统的真实余项 O(L/t+L²/√t)，两物理输出的二倍窗口率在 c log(1/q*)<1/2 下成立。严格扩张措辞须 q*<1；q*=1 时新旧斜率域相同 |
| 更强真实物理谱下界 | [正文](Bspectral/report.md)、[证书](Bspectral/certificate.json)、[接受登记](integration/BSPECTRAL_ACCEPTANCE.json) | 原固定系统第一物理下一槽输出 q*>0.98009420。第二审另算未压缩全部 192^4 细网格相互作用并计入状态与无限 Haar 误差。没有判定真实边缘等式 |
| B3.4 既有四周期子项登记修复 | [接受登记](integration/B3_4_QUARTER_TURN_ACCEPTANCE.json) | 两份原回执和全部工件绑定有效；两回执自身哈希不同。只补齐所列无直流四周期子项，父题仍 PARTIAL |

## BP.3 的实际含义

给定同一个系统、ε>δ>0，可以计算 T0(ε,δ)，保证每个 T≥T0 的真实 source 固定点误差≤ε−δ；再计算 L0(T,δ)，保证每个 L≥L0 的 matched-row 求解误差≤δ，因而原物理末槽总误差≤ε。新证明使用归一化 Gram 能量、有限阶 Fock 迹界、时移导数滤波和近共振降秩，不需要判断频率关系或求其小除数下界。

阈值是充分界，数值可能很保守。例如非周期 x(t+1)=6x(t)/5−x(t−1)、G=I、ε=1/2、δ=1/4 的精确示例给 T0=2^72+1，L≥8T(457+65 bit_length(T))。这不是实际最少样本或最少层数。此前 BP.3 部分路线与回执在 [关闭前条目](integration/BP3_PRE_CLOSURE_ENTRY.json) 完整保留，新完整证明替代其当前父题依赖集，不把旧局部回执改成全题通过。

## 尚未解决的完整原题

| 原题 | 当前确切缺口 |
| --- | --- |
| A3.4 | exp(10^-48)<λ<1.0527 尚无完整固定参数分类；已认证近一无穷尾与有限低档之间不能靠“理论上有限”自动连接 |
| A-L2.3 | 固定根式 inf_Q Q²d(Q) 是否正、[3/2,2] 内准确低谷指数、剩余冻结族逐组最紧率。有限高度枚举不能决定无穷命题 |
| BP.2 | 真实同轨道 Duhamel 在剩余增长深度域的匹配界、物理下界及全部冻结路径接口 |
| B3.3-paths | 一般实际 G 的五类指定路径中尚未匹配的充分、必要和临界区域 |
| B3.3-universal | source 的固定系统反例保留；matched row 超出既有正域后的任意联合路径命题仍需证明或一个固定系统反例 |
| B3.4 | 非周期、多频及一般 G 的 source 物理必要深度和独立 matched-row 必要率，尤其固定点相消与真实投影 |
| B3.6 | 同系统、同算法、同目标、同量词上下界最终配对及物理谱边缘、临界路径 |
| I0.1–I0.3 | 全题整编、最终同步与全部运行终验；运行检查点不代替这些最终合同 |

正在进行的新作者稿放在独立目录，未经同版双审不进入上表。当前推进重点是 A 的中间桥梁、一般 matched-row 预解式中央区及非周期 source 必要路径。

## 如何核验和阅读

在接续包根运行：

```sh
python3 -B tools/verify_handoff.py --phase resume
```

当前预期退出 2，完整性有效，52 项结构通过、10 项待办、零结构错误。`intake` 仅用于原交接基线；不能据此要求删除合法增量或恢复旧账本。检查器验证合同、文件、哈希和签署结构，不代替数学审查。

- [最近结构检查](runtime/CHECKPOINT_02_GATE.json) · [62 题当前账本](../CLOSURE_LEDGER.json)
- [执行进展](runtime/EXECUTION_PROGRESS.md) · [实际平台](runtime/PLATFORM_READBACK.json) · [运行快照](runtime/RUNTIME_STATE.json)
- [课题总览](../../../../../../docs/CKD_Project_Overview_2026-12-09.md) 的仓库根路径为 `docs/CKD_Project_Overview_2026-12-09.md`；研究公式以本目录正文为准。

原始已审证明、旧证书、任务卡及注册表保持原字节。没有以阶段同步、子定理数量或有限测试代替数学完结。
