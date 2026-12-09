# CKD 精确理论｜阶段结项与交接

**2026-12-09（北京时间） · INCOMPLETE · 51/62 项通过原合同的独立双审，11 项开放。** 按用户指令 `msg_10e3e6b1`，收存当前工作后结束本轮。原任务和原结论门槛不变；这是阶段归档，尚未到全量终验或论文采用。

## 从哪里读起

1. [未完成清单](OPEN_ITEMS.md)：逐项列出 11 项的已有证据、适用范围和真正缺口。
2. [逐题状态表](closeout/QUESTION_STATUS.csv)与[原题账本](CLOSURE_LEDGER.json)：62 条原题、结论、版本与证据入口。原 [CLAIMS.csv](CLAIMS.csv) 是 51 条已验收主张的工作表；全量状态以账本和逐题状态表为准。
3. [对象与协议](canonical/00_OBJECTS_AND_PROTOCOLS.md)、[定理索引](canonical/06_THEOREM_MAP.md)和[覆盖表](integration/I0_COVERAGE.md)：共七篇规范工作稿，沿原 L1–L4、深度与复杂度组织。
4. [复算入口](REPRODUCE.md)、[停止回执](STOP_RECEIPTS.json)和[运行与源码](closeout/RUN_REPRODUCTION.md)。最终 ZIP 的哈希与干净解包结果在包外 `CKD_Exact_Closure_2026-12-09_Delivery_Receipt.json`。

## 本轮保留下来的主要数学结果

- **L1｜真实预测。** 保留衰减域的原单位与相对残差区分、常值边界及扩张域分档。第九滞后档完整独审复算重建了 11 段、五个主根盒及五个严格离零的次主迹，包含左端并列点；该档真实原单位和相对误差均发散。第十档只在一个定长闭区间取得双审的发散证书，整档和更近于 \(1\) 的共零未判定。[L1 工作稿](canonical/01_L1_PREDICTION.md) · [第九档复算](reviews/A3_k9_segmented_recompute.md) · [第十档局部证书](theory/A3_beyond_k9_signed_gap.md)
- **L2｜可见恢复。** 单频点态与算术类上包络、运行最小值首达、两频实际全谱尾等价分别留档。原 \(\sigma=3\) 冻结两频族的归一化平方 HS 最坏率为 \(M_N^6/N\) 阶，\(M_N=\log N/\log\log N\)，下界允许在同一合法族内按 \(N\) 选成员。原 A1 *固定*根式轨道的上对数指数为 4、下对数指数在 \([1,2]\)，并有可计算的低谷整数子序列；固定轨道的尖锐低包络和临界频距仍未判定。[L2 工作稿](canonical/02_L2_VISIBLE_RECOVERY.md)
- **深度｜区分 source 与 matched row。** 在固定紧致有限频真实 AR(2)、实际正定 \(G\) 和实际商角色满足已审条带条件 \(2\gamma<b\) 的域内，真实 matched-row 末槽沿任意整数 \(T,L\to\infty\) 收敛，包含共振、有限闭包成分和非守恒交叉度量。固定混合度量实例的第一输出已有真实谱矩证书：先固定深度取晚前缀上极限、再取深度根率，该根率严格大于 \(0.909\)。后者既没有判定谱端点是否为零，也没有给预指定增长路径的必要率。源固定点尾、同域必要率及强小除数父域仍须独立处理。[深度卷](canonical/03_DEPTH_AND_LENGTH.md) · [指数域双审](theory/B3_mixed_metric_exponential_divisors.md) · [谱矩双审](reviews/thirtieth_equation_audit_B3_physical_spectrum.md)
- **L3–L4｜整个目标、真实 i.i.d. 重启与复杂度。** 静态目标覆盖、真实分布下的动态桥接、径向球壳的临界相图、真实重启均方的首达与包络均保留审查版本。固定偶数维均匀球的尖锐上下包络，各有匹配的无界整数子序列。均方 \(a_N\) 与 RMS、物理固定轨道与 i.i.d. 重启、原单位首达与充分包络分别登记。[L3 工作稿](canonical/04_L3_FULL_RECOVERY.md) · [L4 工作稿](canonical/05_L4_RATES_AND_COMPLEXITY.md)

旧 A0/A1/B0/B1/C0/C1 的已审结果作为[基线](BASELINE.md)保留，不计作本轮新定理。运行只为证书、固定实例或数值诊断提供证据；结论的可用范围以实际证明和对应版本的签署为准。

## 结果怎样封存

- 冻结输入、原任务与旧审查字节按原清单保留。作者原稿与同版独立复核分别收存；尚未双审的第十档下端、\(\gamma<b\) 扩展、低阈值谱矩及短对数路径草稿明确列为候选。
- 停止前的工作组共登记 **61 项**计算：**59 项完成、2 项失败**。归档原运行日志 60 份，余 1 项没有可读回的保留日志，详见[运行索引](closeout/runtime/RUN_INDEX.json)。60 条脚本运行的入口按记录提交导出，另外 1 条内联命令完整保留。[运行与源码](closeout/RUN_REPRODUCTION.md)
- 工作组读回 `stopped`，自动复查暂停且无下一时间；三名成员、44 个委派会话均无活动。当前项目的计算登记全部终态，0 排队；另读回旧备用会话为 idle，未对历史任务做停止操作。[停止回执](STOP_RECEIPTS.json)
- 阶段内容留在本地可导入版本；本次没有同步到项目仓库或 Notion。此时 I0 的数学全覆盖、真实同步及全量独立终验均未完成。[同步状态](integration/I0_SYNC_RECEIPTS.md) · [交接状态](integration/I0_RUN_AND_ARCHIVE_READY.md)

恢复入口仅供以后有新指令时使用：[历史检查点](RESUME.md)。本包不会启动任何后续研究、计算或调度。
