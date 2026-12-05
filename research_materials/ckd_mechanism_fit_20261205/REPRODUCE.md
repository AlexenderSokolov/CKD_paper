# 复算指南

## 输入与软件

- [CKD_Next_Work_Package_2026-11-30.zip](https://chatgpt.com/library?file_id=libfile_4b0d3b688d6881918c70cc9c5d9c6d50&account_id=personal) 包含 70 份权重、生成器、原生前向和参考代码。SHA-256 为 **7f1162d62b393ea0a5ae908e944fc48d51bf040cf513fbf24ddcac8d02396d5a**。
- [CKD_Focused_Pilot_2026-12-05.zip](https://chatgpt.com/library?file_id=libfile_6638bbfdf9308191bf9e3db630c5ff8e&account_id=personal) 包含接口适配器、旧 E1 面板规则、有效矩阵和已归档得分。SHA-256 为 **7058feaff38e5a6582bae7cefe0d5bee6c79f7bf91c64265f0a417d753aee153**。
- Python 3.12，PyTorch 2.8.0 CPU，NumPy、SciPy、pandas、matplotlib。具体版本见 manifest.json。

在源码包根目录创建 inputs/，把两个 ZIP 分别解压到 inputs/CKD_Next_Work_Package_2026-11-30/ 和 inputs/CKD_Focused_Pilot_2026-12-05/，保留两个包自带的同名顶层目录。所有 70 份权重在运算前后按归档清单复核。

## 命令

    cd experiments/ckd_mechanism_fit_20261205
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=.
    export CKD_OUTPUT=/absolute/path/to/a-new-output-directory
    python -m unittest discover -s tests -v
    python -m unittest discover -s e1 -v
    python fit.py audit
    python fit.py fit
    python fit.py seal
    python evaluate.py
    python decision_table.py
    python e1/finite_step_decomposition.py

首个 raw 检查点拟合 0.50 秒，据此估算 15 个约 7.5 秒。首次 15 个实际拟合总耗时 6.01 秒，含推理缓存和结果写盘。整轮 CPU 串行复跑用时 **52.87 秒**，含测试和文件生成。确认阶段核验 fit_lock.json，再读取新的确认面板。重复执行时，时长字段和由其生成的哈希会变化。两次运行的判定、原始响应、逐层输出和图均逐字节一致。

## 数据索引

| 文件 | 内容 |
|---|---|
| fitted_params.csv、fit_search.json、fit_outputs.npz | 15 个全局参数对、幅度 \(g\)、25 点网格、五个优化重启及目标调用。缓存 256 条拟合轨迹的末八步网络输出。 |
| fit_lock.json、checks_A.json、checks_B.json | 锁定哈希、显式 CKD 正对照、历史缓存、原查询复现、合法前缀数值核验、候选谱半径。 |
| decision_table.csv、per_seed_scores.csv | 类别与种子的自然输出误差、响应误差、物理误差、配对差和 95% 区间。raw 的只读接口为不适用。 |
| response_vectors.npz | 系统 \(Q\)、初态、方向、标签、合法前缀以及原始端点。数组以模型和种子标识。接口标记为 legal / readonly，N / fit / base / gain 分别指冻结网络、两参数 CKD、CKD(1,1) 和只调幅度 CKD。 |
| interaction_terms.csv、interaction_summary.csv | E1 逐轨迹 SSE、位移范数及内积，附按初始化和测试格汇总的平均轨迹 NMSE。以 twice_ 命名的内积字段已乘 2。 |
| recurrence_bounds.csv、bound_summary.csv、e1_layer_vectors.npz | E1 逐层递推误差和界、松紧比、末八步向量。向量轴依次为层（含第零层）、操作、系统、初态方向、条件、位置、状态维。操作顺序见 modes；物理标签与测试条件分别打包。 |

盲测有 64 个系统，每个 8 个初态，每个初态抽取两个独立查询方向。响应端点轴为 [系统, 初态, 方向, 正负端点, 状态维]。自然输出轴为 [系统, 初态, 尾部位置, 状态维]。只读查询的物理标签仍用同一 \(Q\) 对末位输入直接求得。所有官方响应指标在 FP64 中从端点做差。NPZ 中 N_delta 便捷数组保留原生 FP32 减法，与 FP64 复算的最大舍入差为 \(5.96\times10^{-8}\)。

先对每个种子和系统累加平方能量，再在所选组汇总、相除并开方。类别独立重抽系统和训练种子，形成交叉组合，配对差共用每次抽样。种子级只重抽系统。两者均使用 4,000 次重抽与百分位 95% 区间，同系统的初态和方向保持整组。用于区间的唯一新增随机域为 8401。总分母低于 \(10^{-12}\) 时标为缺失。区间无法核定或跨越门槛时记录未定，除非已有其他明确失败项。

physical_delta 衡量响应到真值的误差，physical_endpoint 衡量端点到真值的误差，两者均按对应真值能量归一化。R_truth 用已知 \(Q\) 的物理响应来预测网络在合法接口的响应。R_excess 衡量预测模型偏离真值的响应误差，分母是网络物理偏差的能量；合法接口上等于 \(R/R_{\mathrm{truth}}\)。

E1 的谱范数因子界对应全状态误差，传播界对应末八步误差。松紧比在两种实际误差均大于 \(10^{-10}\) 的训练权重轨迹上汇总。原始表保留全体轨迹与显式对照。
