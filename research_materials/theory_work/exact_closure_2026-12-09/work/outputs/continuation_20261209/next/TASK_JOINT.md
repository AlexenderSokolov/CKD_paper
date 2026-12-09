# M-ALL：一般实际度量下 matched-row 的逐槽任意联合收敛

你是新数学作者，唯一写入目录 `outputs/continuation_20261209/Bjoint_stability/`（相对 work/）。不要改公共文件、冻结旧稿或旧证书，不推送，不另开子代理。

原系统是固定真实守恒有限频 AR(2)、实际 SPD G、物理标签 Bz_t、零初始预测及 T−1 揭示标签。原题 B3.3-universal 的 source 半边已有固定常值反例；只剩 matched row。要证明每个固定系统的每条 T,L→∞ 逐槽物理误差趋零，或给一个固定真实系统、一条明确整数路径及无界坏子序列。禁止随 T 改系统。

先读 `outputs/continuation_20261209/next/EXECUTION_04.md`；`Buniversal_finish/sandwich_reduction_v01.md`、`signed_linear_tail_v01.md`、`prefix_maximal_v01.md`；`Buniform/{deep_loglog_v01,central_arc_v01,outer_shell_v01}.md`；旧 `outputs/theory/B3_matchedrow_aperiodic.md`、`B3_matchedrow_residual_stability.md`、`B3_metric_prefix_to_terminal.md`。

已证：所有周期、轨道保角、共同条带 γ<b 域任意联合成功；实际 G 任意算术下 L≥(K+η)T log log(T+3) 成功；带符号频带 |v|≥aL 对每固定 a>0 消失；中心 |v|≤V 为 O((1+V²)/L)；物理前缀均方/密度一成功。剩余可能是稀疏末槽及中间频带。不得将均方、密度一或两重极限升级为逐槽。

已有严格条件归约：A=D_Z^{-1}Q，M=I−A，权 w_t=Z_t t^{-1−δ}, 0<δ<1/2，D²=Re A。若 J=sup_{T,L}||D A^{-1}M^L D||_w<∞，则一般实际物理驱动的末槽稳定，结合已证稠密类即可全联合成功；J_0≤1。J 本身仍未证，且只是充分路线。可证较弱的物理驱动稳定性、控制中频相消，或构造真实反例。通用矩阵夹层失败不等于物理反例。

交付完整版本化证明、依赖哈希、需要时可复算证书；写明成功范围及第一处未证步骤。作者候选不得自批。优先真正补上 J/物理稳定/中频缺口，不再把同一个条件重新包装为新完成。允许推翻不必要的候选路线，但不能借此关闭原题。
