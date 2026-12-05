# 训练扩展的非训练基线

独立开发流使用 16 个系统，每格 8 个方向。验证流使用 64 个系统，每格 8 个方向。T_CONST 每个方向有 1 个条件，T_VAR 有 9 个配对条件。两个臂共享 Q 划分。这个包只包含开发与验证数据。

| 文件 | 用途 |
| --- | --- |
| `lock.json`、`amendment.md` | 最终固定的候选、两臂选择与第一次边界更正记录 |
| `validation_selected.csv` | T=32 末八位的已选验证成绩，含原单位误差 |
| `validation/<arm>/scores.csv` | 完整搜索网格，含所有失败数、有效数、目标能量 |
| `candidate_dev/<arm>/row_separation.csv` | 同 β=1、同深度 4 两种行归一化输出的距离 |
| `candidate_dev/<arm>/pairwise.csv`、`performance.csv` | 所有选定候选的两两距离与各自对真值误差 |
| `development_lambda.csv`、`candidate_separation.png` | 自核变化和分离面板 |
| `source_depth_T_diagnostic.csv`、`precision_depth128.npz` | 直接迭代、数值重排、三角解、75 位高精度对照 |
| `baseline_cpu_cost.csv`、`krr_cpu_cost.csv` | 单线程实测时延，每个设置预热 10 次、测量 30 次，中位数与四分位数 |
| `controls.json`、`archive_verification.json`、`archive_manifest.json` | 代数与因果核对、两版比对及与训练数据一致性、各证据文件的 SHA256 |

每个划分和训练臂的 `Q.npy`、`directions.npy`、`conditions.npy`、`states.npy` 保存实际生成数据。每个 `qNNN.npz` 的预测维度为 [基础方向×条件，时间，输出坐标]。行号等于方向编号乘以条件数再加条件编号。物理时间索引从零开始，预测数组索引 j 对应 t=j+1，目标是状态数组的 x[j+2]。数组 `diag_log_self_kernel` 保存 β=1 的物理自核对数。几何与 OLS 诊断使用当前查询前已经揭晓的历史，`diag_prefix_rank` 第一个位置为零。对确定性基线没有优化种子或 checkpoint。

独立开发数据上，T_VAR 有 9/36 格的距离达到 0.01；T=32 有两格，(a,u)=(0.98,2) 与 (0.995,2)。T_CONST 有 0/4 格达到阈值。两臂在无噪验证上的 OLS 主 NMSE 均约为 2×10⁻³⁰。固定深度 source-only 在两臂分别为 91.99 与 1081.70，同核族 KRR 为 0.003485 与 0.01632。训练模型的预测从同一组候选输出中是否可区分，需要正式留出结果。

从项目根目录运行以下命令。第一条创建或恢复每个系统的预测分片。第二条校验原始分片哈希并重建汇总。第三条重建图和数值精度、缓存成本对照。第四条核对第一版原始数据、实际验证缓存及完整成本，并记录归档哈希。

```powershell
python experiments/route_a_local/train_refs_run.py
python experiments/route_a_local/train_refs_run.py --rebuild
python experiments/route_a_local/train_refs_report.py --precision --time
python experiments/route_a_local/train_refs_audit.py
```
