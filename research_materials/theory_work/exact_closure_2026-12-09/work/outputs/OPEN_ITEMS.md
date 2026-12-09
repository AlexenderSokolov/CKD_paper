# 未完成事项｜2026-12-09 停止时

本轮按用户要求停止。下列 **8 项数学原题、3 项整合原题** 没有通过完整原合同。下一步是留给后续接手者的最小义务，不代表已排队或已恢复。

## A｜预测与可见恢复

1. **A3.4｜扩张域的原单位与相对成功集合。** 第九档 \([\mu_9,\mu_8)\) 含左端并列点的两个误差均发散，已双审并完成独立分段复算。第十档 \([15/14-1/25000,15/14+1/25000]\) 的发散已双审；\(\mu_{10}\) 的负主迹有[作者稿](theory/A3_k10_band_partition.md)，无双审。余下第十档与更高档尚未分类：需在真实 \(U=0\) 候选上严格分离次主迹，例如证明 \(|X_m|>R_m\)，并保留真实并列边界和原单位余项条件。[第九档复算](reviews/A3_k9_segmented_recompute.md) · [带符号缩减](theory/A3_near_one_signed_separation.md)
2. **A-L2.3｜两频真尾的点态、固定族与临界端点。** 冻结 \(\sigma=3\) 族的全整数平方 HS 最坏率、原固定 A1 的上指数 4 和下指数区间 \([1,2]\) 已审。未判定精确低包络、原轨道的临界 \(O(M_N^4/N)\)（等价的正二次盒距端点）、以及其他适用冻结组的显式匹配范围。有限盒距扫描与有限径向窗对照不得外推无穷端点；先推进真实全谱和角距、质量、径向中心的联合控制。[族全整数](theory/A_L2_frozen_sigma3_all_integer_envelope.md) · [固定点态端点](theory/A_L2_A1_algebraic_endpoint.md) · [低包络](theory/A_L2_A1_fixed_orbit_lower_envelope_failover.md)

## B｜长度、深度、真实算子

3. **BP.2｜真实强迫的有序传播。** 已有有序求和、实际 Duhamel/resolvent 接口及若干固定子域的高频尾证明。仍缺冻结系统和指定深度上的可计算全 \(T,L\) 物理误差、增长深度下改进的界或相称必要下界，以及与 B3 指定路径的完整衔接。B3.6 的条带域给真实极限，不能代替这里的有效有限样本量词。[强迫传播](theory/B_PROPAGATION_FORCING_VARIATION.md) · [真强迫接口](theory/B3_matchedrow_general_metric_forcing.md)
4. **BP.3｜真实固定点门槛及全部晚层。** 给定有限前缀的求解尾、四周期峰值与有界 \(T\beta\) 子域的实际 source/matched row 尾已分别有证据。一般固定真实非周期 \(G\) 下仍缺物理 source 的有效全晚前缀 \(T_0(\varepsilon,\delta)\)，从该起点接所有 \(L\ge L_0(T,\delta)\) 及短长深度衔接。有限前缀的 \(L_0\) 只认证距固定点的求解误差。[有限前缀深尾](theory/B_PROPAGATION_LONG_DEPTH.md) · [有界失谐物理稿](theory/B_PROPAGATION_JOINT_DETUNING_PHYSICAL.md)
5. **B3.3-paths｜指定路径的充分、必要与临界。** 要逐条分类固定 \(L\)、\(\max(1,\lfloor c\log T\rfloor)\)、\(\max(1,\lfloor cT^\beta\rfloor)\)（\(0<\beta\le1\)）、大 \(L\) 全尾和 source \(T-1\) 分界。B3.6 的已审条带子域为 matched row 的充分性提供交叉证据；原域仍欠强小除数路径、边界处同物理量的必要性及两协议分列的覆盖说明。[同域深度对照](theory/B3_depth_matching_map.md)
6. **B3.3-universal｜原冻结域任意联合极限的真伪。** 已有真实 source 的固定系统与明确路径反例；matched row 在已审条带域对任意联合路径收敛。不能由有限样本或理想谱替代模型推出全域结论。超出条带预算的固定系统需同域证明或一个严格固定真系统反例；指定路径仍属上一条。[实际高频/条带证明](theory/B3_mixed_metric_exponential_divisors.md) · [同域对照](theory/B3_depth_matching_map.md)
7. **B3.4｜分别判定 source 与 matched row 的必要深度。** 常值、指定守恒低能量的直流与旋转族、无直流四周期 source 的物理结论各有相应稿件和部分复核。仍须把第 \(T-1\) 槽终止与原标签上的实际必要见证接齐，独立给出一般实际 \(G\) 的 matched-row 必要率，并完成非周期/多频域、临界等号及相邻整数的适用范围。任意向量的幂零指数不是物理读出下界。[非恒定 source 临界](theory/B3_source_nonconstant_depth_threshold.md) · [同域对照](theory/B3_depth_matching_map.md)
8. **B3.6｜同域上下界与父域覆盖。** \(2\gamma<b\) 条带域的真实 matched-row 全联合深度充分性，以及固定混合度量第一输出两阶段根率 \(>0.909\) 已同版双审。剩余：更强小除数系统、真实谱端点、预指定路径上的同域必要率与充分界配对、有效非周期 source 起点。保留三份待审材料：
   - [截断第二次伴随平均](theory/B3_mixed_metric_truncated_second_average.md)声称放宽至 \(\gamma<b\)，尚未双审，须逐项检查全路线的条带预算。
   - [低阈值谱矩](checks/B3_physical_spectral_sign_low_threshold.md)的作者结论 \(q_*>0.9795\)，有限区间合成有复核，尚无同一稿的完整双审；它仍不能判定谱边缘为零。
   - [短对数路径冻结稿](theory/B3_physical_short_log_window_rate.md)给第一物理输出的二倍时间窗指数，条件为 \(c\log(1/q_*)<1/4\)，未双审。看板中的 \(1/2\) 扩展、双分量推广、近匹配槽位计数和正谱边缘主剖面均是待审推导；见[看板存档](closeout/runtime/BOARD_HISTORY.json) #570–571、#583–585。它们没有覆盖逐槽零点、等号和真实谱端点。

## I0｜整合、同步和交接

9. **I0.1｜全覆盖与规范一致。** 七份规范工作稿、覆盖索引和全量状态表已留存；需待八项数学缺口收齐后才能做最终全域证明、依赖和采用状态双审。论文采用和共同作者批准未由数学审查推定。[覆盖表](integration/I0_COVERAGE.md)
10. **I0.2｜仓库和 Notion 同步。** 本次仅本地归档；没有本阶段的外部写入或发布回执。以后若继续正式流程，须先冻结对应版本，再按既有可见范围同步并回读。[同步状态](integration/I0_SYNC_RECEIPTS.md)
11. **I0.3｜最终归档与交接。** 实际工作组、计算与自动复查已停止或无活动，机械打包由本会话完成；本阶段包的清单、解包和复验状态见包外回执。原任务要求的最终两名非作者全量签核与完整终验未进行，故仍为 `PARTIAL`。[停止回执](STOP_RECEIPTS.json) · [归档状态](integration/I0_RUN_AND_ARCHIVE_READY.md)
