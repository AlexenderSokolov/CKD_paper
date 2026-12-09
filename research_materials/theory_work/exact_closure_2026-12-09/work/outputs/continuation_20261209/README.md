# CKD 实际续研：证明、证书和审查（更新至 2026-12-10）

用户已改为由当前 agent 直接执行剩余研究。本目录保存实际推导、精确计算与独立审查。原交接基线为 `4b24095ac092101b1e51c946f4cc5713c344ac77`，续研分支为 `research/continuation-20261209`。

**当前为 53/62，研究仍 INCOMPLETE。A3.4 已完成全扩张域分类，BP.3 已按完整原题关闭；尚余 6 项数学问题和 3 项最终整合。** 冻结合同没有缩小，已接受子定理不代替父题要求。C 线原有 21 项继续沿用。

## 第四检查点 · 2026-12-10

本轮新增 **12 个同版双审子结果**，原父题没有新增完整关闭。当前剩余范围已逐条重写：[未解题和已排除待办](integration/REMAINING_CONTRACT_AUDIT_v02.md) · [机器可读原子清单](integration/REMAINING_ATOMS_v02.json) · [十二包验收索引](integration/CHECKPOINT_04_ACCEPTED_RESULTS.json)。不要把旧谱边缘、A3.4桥梁、BP.3或source混合线性例外重新排为待办。

以下 source 发散命题均要求闭包上的真实物理输出不恒零；零输出残差恒零。一般相位定理固定同一系统与实际 G，无算术定理还要求连通正维闭包。

| 新结果 | 准确范围 | 正文与接受登记 |
|---|---|---|
| **A：所有σ>2的一个连续参数域** | 原固定类归一化可见平方误差的全整数上确界Θ(M_N^(2σ)/N)；κ与几何按正文，成员可随N变化 | [正文](Afamily/general_sigma_v02.md) · [同版双审](integration/AFAMILY_GENERAL_SIGMA_ACCEPTANCE_v01.json) |
| **固定立方例真实谱边缘** | q*=1；逆三阶谱矩发散；全部固定正对数斜率的规定物理窗口趋零但慢于任意T的负幂 | [正文](Bspectral_edge/physical_spectral_edge_v01.md) · [同版双审](integration/BSPECTRAL_EDGE_ACCEPTANCE_v01.json) |
| **source正压力线性例外消除** | 全部固定正压力斜率有有界间隔全指数坏槽，覆盖混合闭包、有理斜率和入口零点 | [正文](Bsource_completion/linear_renewal_v01.md) · [同版双审](integration/BSOURCE_LINEAR_RENEWAL_ACCEPTANCE_v01.json) |
| **稀疏除数及任意秩一算术** | 良好截止给对数/一段幂次坏子列；秩一任意Liouville含有限分量覆盖所有正对数与β<1/3 | [正文](Bsource_completion/sparse_divisors_v01.md) · [同版双审](integration/BSOURCE_SPARSE_DIVISORS_ACCEPTANCE_v01.json) |
| **source临界充要判据** | 正鞍点/Hermite J_T→0等价每槽成功；次指数逆除数给成功，秩一任意无理数有显式成功子列 | [正文](Bsource_completion/critical_saddle_v01.md) · [同版双审](integration/BSOURCE_CRITICAL_SADDLE_ACCEPTANCE_v01.json) |
| **固定带DC临界反例** | 一个固定Liouville系统在自身固定c*上物理liminf=0、limsup=∞，DC坐标本身无界 | [正文](Bsource_completion/critical_liouville_witness_v02.md) · [同版双审](integration/BSOURCE_CRITICAL_LIOUVILLE_ACCEPTANCE_v01.json) |
| **固定零DC临界反例** | 删除直流后以实际有符号第二槽优势独立证明同样的临界失败，真实入口非零 | [正文](Bsource_completion/critical_zero_dc_v01.md) · [同版双审](integration/BSOURCE_CRITICAL_ZERO_DC_ACCEPTANCE_v01.json) |
| **全部次线性幂：全初相子类** | 固定弱非卷积G与Diophantine旋转双输出，每个初相、每个logT≪L≪T逐槽发散 | [正文](Bsource_completion/all_powers_weak_metric_v01.md) · [同版双审](integration/BSOURCE_ALL_SUBLINEAR_WEAK_METRIC_ACCEPTANCE_v01.json) |
| **全部次线性幂：任意实际G** | 连通闭包、次指数逆除数；同一个固定真解析零集外，全部logT≪L≪T逐槽发散 | [正文](Bsource_completion/generic_phase_all_powers_v01.md) · [同版双审](integration/BSOURCE_GENERIC_PHASE_ALL_POWERS_ACCEPTANCE_v01.json) |
| **无算术限制的几乎处处坏子列** | 每条预定正对数/次线性幂路径，Haar几乎每个固定初相有log范数/[L log(T/L)]的limsup=1；例外集可依赖路径 | [正文](Bsource_completion/arbitrary_arithmetic_generic_v01.md) · [同版双审](integration/BSOURCE_ARBITRARY_ARITHMETIC_GENERIC_ACCEPTANCE_v01.json) |
| **matched row高频响应** | 实际高频响应一致趋零，固定比例环带消失，中央窗扩至√L g_L、g_L→∞；无界多环带合成仍待证 | [正文](Bjoint_stability/imaginary_axis_drive_v01.md) · [同版双审](integration/BJOINT_BOUNDARY_RESPONSE_ACCEPTANCE_v01.json) |
| **matched row逐终端层均方** | 每个晚期终端即使稀疏，N≤L≤CN层均方联合趋零；允许自适应δ_N N层，仍不排除一个异常层 | [正文](Bjoint_stability/terminal_layer_means_v01.md) · [同版双审](integration/BJOINT_TERMINAL_LAYER_MEANS_ACCEPTANCE_v01.json) |

[九包原合同复核](integration_review/contract_audit04_joint_v01.md)、[第十包增补](integration_review/contract_audit04_joint_v02.md)、[最后两包量词复核](integration_review/contract_audit04_qedge_v03.md)共同核对当前覆盖。条件性路线、窗口结论、几乎处处结论与完整父题分别登记。

## 此前已接受的结果与历史证据

每一行都有两名不同非作者针对同版正文的审查；需要计算的行还包含独立实现。正文中保留的“待审”是作者冻结时的历史状态，当前以这里链接的接受登记为准。

| 结果 | 正文与验收入口 | 准确范围 |
| --- | --- | --- |
| **A3.4 全题分类** | [完整定理](Abridge/A3_4_COMPLETE_v1.md)、[完整冻结清单](Abridge/FULL_FREEZE.json)、[逐式审查](Abridge_review/full_root_equation_v01.md)、[对抗审查](Abridge_review/FULL_A3_4_adversarial_v1.md)、[接受登记](integration/A3_4_ACCEPTANCE.json) | 原冻结纯特征线族每个固定 λ>1：原单位与相对成功集合均恰为唯一点 λ_star∈(1.743,1.744)。其余固定扩张参数的两种误差无界。全部滞后档和并列端点已接合，不把无界加强为每槽趋无穷 |
| **BP.3 全题解决** | [全秩证明](Bfixed/source_all_ranks_v01.md)、[可计算输入](Bfixed/physical_input_v02.md)、[逐式审查](Bfixed_review/root_equation_review.md)、[对抗审查](Bfixed_review/adversarial_review.md)、[接受登记](integration/BP3_ACCEPTANCE.json) | 任意固定有限频守恒实 AR(2)、任意实际 G 正定，含非周期、共振、退化和任意小除数。给可计算 source 全尾 T0；同一前缀全部 L≥L0 达到物理容差，并控制非正规瞬态和短/深包络。没有新增小除数假设 |
| 完整第十档 | [正文](Aexp/theorem_band10.md)、[接受登记](integration/AEXP_BAND10_ACCEPTANCE.json) | 每个固定 λ∈[1.0682,1.0758] 的绝对与相对误差沿全整数发散，4 个主根的次主迹严格分离，含切换点 |
| 第十一至十三档 | [正文](Aexp/theorem_bands11_13.md)、[接受登记](integration/AEXP_BANDS11_13_ACCEPTANCE.json) | 连续覆盖 [1.0527,1.0682]，170 个闭单元、14 个主根，全部次主迹严格非零；独立连续覆盖与另一精确递推复核 |
| 近一无穷尾及全部中间桥梁 | [近一证明](Abridge/theorem_v1.md)、[连续区间桥梁](Abridge/compact_v1.md)、[近一验收](integration/ABRIDGE_HIGH_ACCEPTANCE.json)、[区间验收](integration/ABRIDGE_COMPACT_ACCEPTANCE.json) | 已将旧 10^-48 尾扩至每个固定 0<log λ≤0.012；83 个连续闭胞覆盖 [1.012,1.0527]，下端由 1.012<exp(0.012) 交叠，上端在 1.0527 与已证有限档共端点接合；独立不同网格与递推验证。A3.4 不再有旧中间空洞 |
| A-L2.3 全整数下界收紧 | [正文](Asharp/curved_mass_band.md)、[接受登记](integration/ASHARP_CURVED_MASS_ACCEPTANCE.json) | V>0 时 Y_N≥c M_N^(1+d)/(log M_N)^3，d=min(1/2,2/(σ−1))；V=0 时误差恒零，覆盖每个充分大的整数及固定类全部成员；原根式下对数指数由 [1,2] 收紧到 [3/2,2] |
| 根式端点有限证书与算术限制 | [正文](Asharp/radical_endpoint.md)、[独立证书](Asharp_review/independent_endpoint_result.json)、[接受登记](integration/ASHARP_ENDPOINT_ACCEPTANCE.json) | 高度≤2^1024 的全部候选经两种精确枚举复核，有限最小值在 [49131561000,49131561001]×10^-15。普通转置逼近消失仅单向推出 Littlewood 乘积结论；无限临界常数仍未决定 |
| matched row 条带从 2γ<b 放宽到 γ<b | [逐式](Bstrip/report.md)、[对抗](Bstrip/adversarial_review_v1.md)、[接受登记](integration/BSTRIP_ACCEPTANCE.json) | 一个固定真实系统在声明的共同解析条带严格预算内，全部整数 T,L→∞ 路径的物理末槽收敛；超预算域尚未关闭 |
| 短对数路径半指数窗口 | [正文](Bwindow/short_log_half_window_v01.md)、[范围订正](Bwindow/ACCEPTED_SCOPE.md)、[接受登记](integration/BWINDOW_ACCEPTANCE.json) | 固定立方数混合系统的真实余项 O(L/t+L²/√t)，两物理输出的二倍窗口率在 c log(1/q*)<1/2 下成立。严格扩张措辞须 q*<1；q*=1 时新旧斜率域相同 |
| 更强真实物理谱下界 | [正文](Bspectral/report.md)、[证书](Bspectral/certificate.json)、[接受登记](integration/BSPECTRAL_ACCEPTANCE.json) | 原固定系统第一物理下一槽输出 q*>0.98009420。第二审另算未压缩全部 192^4 细网格相互作用并计入状态与无限 Haar 误差。该有限证书保留；当前边缘等式已由第四检查点证明为 q*=1 |
| 真实 source 永久精确终止与固定前缀容差 | [正文](Bnecessary/physical_termination_v01.md)、[验收](integration/BNECESSARY_MAIN_ACCEPTANCE.json) | 非零物理系统首个非零标签在 s=1 或 2；全部后来层永久等于固定点的精确门槛为 max(0,T−s)。允许更早的孤立相等。matched row 的固定 T 容差地板、交叉项和从哪一侧逼近均按真实残差处理 |
| 非周期 source 及一般实际 G 的浅层必要性 | [旋转多频](Bnecessary/aperiodic_source_paths_v01.md)、[一般度量](Bnecessary/nonconserving_short_source_v01.md)、[主稿验收](integration/BNECESSARY_MAIN_ACCEPTANCE.json)、[浅层验收](integration/BNECESSARY_SHALLOW_ACCEPTANCE.json) | 固定真实旋转卷积族具有线性临界、全部指定正次线性幂路径及正文所列对数子域结论；一般非零实际系统固定正 L 有发散子序列。有限周期的非平凡角色不能误当成单点闭包 |
| 一般 source 带符号压力、周期与线性路径 | [六稿冻结入口](Bsource_general/FULL_PACKET_v01.json)、[压力](Bsource_general/nonconvolution_pressure_v01.md)、[周期](Bsource_general/periodic_signed_paths_v01.md)、[入口](Bsource_general/signed_entrance_v01.md)、[零入口](Bsource_general/signed_zero_slopes_v01.md)、[验收](integration/BSOURCE_GENERAL_ACCEPTANCE.json) | 非恒定轨道、任意实际 G 的唯一内部密度压力零点；全部有限周期带符号路径准则；非零入口的逐槽率、连接闭包或 pc 非整数的正压 limsup。周期有理例外的算法需要声明的精确有序域接口；这些旧范围限制由第四检查点线性续推、临界判据及固定Liouville反例进一步处理 |
| source 全部正对数斜率及一段幂次范围 | [对数稿](Bsource_general/all_log_signed_v01.md)、[幂次稿](Bsource_general/signed_sublinear_powers_v01.md)、[验收](integration/BSOURCE_GENERAL_ACCEPTANCE.json) | 非零物理轨道、任意实际 G、多项式小除数且 σ≥0，任意固定 c>0 的 log 路径和 0<β<1/(σ+2) 幂路径，每个充分晚的二进时间窗都有下界发散的真实槽。幂端点及一般剩余 β 不在结论内 |
| 任意实际 G 的充分深度尾与中央/外部积分 | [深层界](Buniform/deep_loglog_v01.md)、[中央段](Buniform/central_arc_v01.md)、[外部段](Buniform/outer_shell_v01.md)、[验收](integration/BUNIFORM_ACCEPTANCE.json) | 所有固定系统有求解误差 C(1+log(2+T))(1+1/(KT))^(−L)。因此 L≥(K+η)T log log(T+3) 时物理总误差收敛，无算术假设；这是充分界，不是最少深度 |
| 无算术条件的带符号尾与密度一收敛 | [带符号尾](Buniversal_finish/signed_linear_tail_v01.md)、[前缀及层最大值](Buniversal_finish/prefix_maximal_v01.md)、[验收](integration/BUNIVERSAL_TAIL_PREFIX_ACCEPTANCE.json) | 任意实际 G：每个固定 a>0 的层频率尾绝对位置超过 aL 时，带符号贡献联合趋零；前缀率 L^(−k/2−1/4) 及可比层数最大均方给所有固定对数和 0<β≤1 幂路径的密度一收敛。稀疏末槽违例仍未排除 |
| B3.4 既有四周期子项登记修复 | [接受登记](integration/B3_4_QUARTER_TURN_ACCEPTANCE.json) | 两份原回执和全部工件绑定有效；两回执自身哈希不同。只补齐所列无直流四周期子项，父题仍 PARTIAL |

## A3.4 为什么可以完整关闭

新证明没有逐档枚举到无穷。近一段以 Gaussian 网格和解析变换的不相容界覆盖全部固定 0<log λ≤0.012；连续中间段用精确网格和余项界覆盖；其余第 1–13 档及大参数区沿完整最大链判据接合。第一档唯一简单主根 λ_star 给出两个成功集合。完整全域审查另外重做第 2–8 档的 23 个根盒及真实残差分离，补上历史稿件缺少单独对抗审查的环节。

完整逐式与对抗回执的 v2 只调整合同哈希的字段位置，以符合未改动的原检查器；正文、审查说明和全部绑定没有改变。v1 原件、[关闭前父题条目](integration/A3_4_PRE_CLOSURE_ENTRY.json)及历史区间结果均保留。

## BP.3 的实际含义

给定同一个系统、ε>δ>0，可以计算 T0(ε,δ)，保证每个 T≥T0 的真实 source 固定点误差≤ε−δ；再计算 L0(T,δ)，保证每个 L≥L0 的 matched-row 求解误差≤δ，因而原物理末槽总误差≤ε。新证明使用归一化 Gram 能量、有限阶 Fock 迹界、时移导数滤波和近共振降秩，不需要判断频率关系或求其小除数下界。

阈值是充分界，数值可能很保守。例如非周期 x(t+1)=6x(t)/5−x(t−1)、G=I、ε=1/2、δ=1/4 的精确示例给 T0=2^72+1，L≥8T(457+65 bit_length(T))。这不是实际最少样本或最少层数。此前 BP.3 部分路线与回执在 [关闭前条目](integration/BP3_PRE_CLOSURE_ENTRY.json) 完整保留，新完整证明替代其当前父题依赖集，不把旧局部回执改成全题通过。

## 尚未解决的完整原题

| 原题 | 当前确切缺口 |
| --- | --- |
| A-L2.3 | 固定根式 inf_Q Q²d(Q) 是否正、[3/2,2] 内准确低谷指数、剩余冻结族逐组最紧率。有限高度枚举不能决定无穷命题 |
| BP.2 | 已有有限精确展开、全 (T,L) 可计算上界及短增长改进；剩余是尚未判定路径上的同轨道定量有序强迫接口和声称紧性处的同域物理比较 |
| B3.3-paths | 一般实际 G 的五类指定路径中尚未匹配的充分、必要和临界区域 |
| B3.3-universal | source 的固定系统反例保留；matched row 超出既有正域后的任意联合路径命题仍需证明或一个固定系统反例 |
| B3.4 | source 永久精确终止已解；仍缺一般增长前缀下、同一物理容差的必要深度与 matched-row 同域匹配，尤其固定点相消和真实投影 |
| B3.6 | 剩余同系统、同算法、同目标、同量词的上下界配对；q*=1及source临界判据/固定反例已解决，精细窗口双边包络和指定例外初相仍待定 |
| I0.1–I0.3 | 全题整编、最终同步与全部运行终验；运行检查点不代替这些最终合同 |

[六个原题的逐量词缺口审计](integration/REMAINING_CONTRACT_AUDIT_v02.md)已经对照原合同和现有证明，未发现可漏关的父题。一般 matched-row 还缺中间带符号积分的逐槽控制；[条件性算子归约](Buniversal_finish/sandwich_reduction_v01.md)及其[条件性双审登记](integration/BUNIVERSAL_CONDITIONAL_ACCEPTANCE.json)明确把一致 sandwich 稳定性列为未证明假设。不能把条件性蕴含、密度一结论或方法障碍改写成原题正判定或反例。

## 如何核验和阅读

在接续包根运行：

```sh
python3 -B tools/verify_handoff.py --phase resume
```

当前预期退出 2，完整性有效，53 项结构通过、9 项待办、零结构错误。`intake` 仅用于原交接基线；不能据此要求删除合法增量或恢复旧账本。检查器验证合同、文件、哈希和签署结构，不代替数学审查。

- [最近结构检查](runtime/CHECKPOINT_04_GATE.json) · [62 题当前账本](../CLOSURE_LEDGER.json)
- [执行进展](runtime/EXECUTION_PROGRESS.md) · [实际平台](runtime/PLATFORM_READBACK.json) · [运行快照](runtime/RUNTIME_STATE.json)
- [课题总览](../../../../../../docs/CKD_Project_Overview_2026-12-09.md) 的仓库根路径为 `docs/CKD_Project_Overview_2026-12-09.md`；研究公式以本目录正文为准。

原始已审证明、旧证书、任务卡及注册表保持原字节。没有以阶段同步、子定理数量或有限测试代替数学完结。
