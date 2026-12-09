# Q-EDGE：决定固定立方系统的真实物理谱下边缘

你是新数学作者，唯一写入目录 `outputs/continuation_20261209/Bspectral_edge/`（相对 work/）。不要改公共 ledger、导航、runtime、原稿或旧证书。不自行推送。不得另开子代理，主控保留审稿席位。

项目：真实无噪守恒 AR(2)，实际 SPD G，零初始预测，T−1 个已揭示标签。原 62 题通过 53；A3.4、BP.3 已闭合。当前任务只推进 B3.6 的固定非保角立方双频系统，原合同保持不变。父题可能仍有别的差距。

工作根为 `research_materials/theory_work/exact_closure_2026-12-09/work/`。先读 `outputs/theory/B3_fixed_nonconformal_high_frequency_compact.md`、`outputs/theory/B3_physical_short_log_window_rate.md`、`outputs/continuation_20261209/Bspectral/report.md`、`outputs/continuation_20261209/Bwindow/` 的证明，以及 `next/EXECUTION_04.md`。

已证：第一物理输出 y=x_{t+1,1} 对实际 Haar 行算子 A 的谱测度 ν_y，q_*=1−inf supp ν_y>0.98009420。半窗结论在 c log(1/q_*)<1/2 下给 dyadic window exponent c log q_*。尚未决定 q_*=1。有限网格、数值 Krylov 秩、更多低阈值矩证书均不等于无限边缘证明。

优先路线：正紧算子下 q_*<1 迫使物理目标落在有限个正特征值的有限维谱子空间；证明该实际核/物理目标不可能有有限谱支撑，或给相反的严格有限谱结构。可探索解析延拓、复方向增长、连续核积分方程、无限 Krylov 独立性。必须核实算子空间、权重、核、目标与输出都是原系统。保角系统有有限谐波例外，不能泛化宣称所有物理线性目标均无限谱。

交付：完整版本化证明（成功或精确失败位置）；依赖路径+SHA-256清单；必要时独立可执行精确证书；由结论导出的同系统对数路径率/临界意义。未证推断明确标明。不得把作者候选写为已双审或已关闭。积极推进直至实质结果或明确不可突破的数学障碍，不仅写计划。
