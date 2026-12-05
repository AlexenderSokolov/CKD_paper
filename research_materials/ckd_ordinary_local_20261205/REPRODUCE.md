# 复算

## 输入

下载前两个档案以恢复源代码和冻结权重。第三个链接用于追溯上一轮归档。复现包已包含本轮实际消费的上一轮锁定参数、检查文件和所调用的 CKD 模块。

- [完整权重及原始轨迹、模型代码](https://chatgpt.com/library?file_id=libfile_4b0d3b688d6881918c70cc9c5d9c6d50&account_id=personal)
- [冻结接口适配器](https://chatgpt.com/library?file_id=libfile_6638bbfdf9308191bf9e3db630c5ff8e&account_id=personal)
- [上一轮两参数 CKD 归档](https://chatgpt.com/library?file_id=libfile_8dc051d380488191b72bbf96c2ccc06a&account_id=personal)

将本轮 ZIP 解压到新根目录。把前两个 ZIP 分别解到 inputs/CKD_Next_Work_Package_2026-11-30/ 与 inputs/CKD_Focused_Pilot_2026-12-05/，保留包内自带的顶层目录。可用 CKD_INPUTS 或 CKD_PREVIOUS 指向等价的验证输入。三个 ZIP 的 SHA-256 见 manifest.json。Python 3.12、PyTorch 2.8 CPU，以及 NumPy、pandas、matplotlib。原始数据和权重由只读加载器读取。run.py 在首个确认前核验旧拟合锁、十个参数和完整权重索引，确认结束再复核。

## 运行命令

    cd experiments/ckd_ordinary_local_20261205
    export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
    export CKD_LOCAL_PLAN="$PWD/../../research_materials/ckd_ordinary_local_20261205/EXECUTION_PLAN.md"
    export CKD_LOCAL_OUTPUT="$PWD/../../ordinary_reproduction"
    python -m unittest -v
    python run.py lock
    python run.py confirm
    python analyze.py
    python presentation/render_effects.py "$CKD_LOCAL_OUTPUT"

输出目录选空目录。lock 先在开发集重放十个模型，检查两种位置编码、可见前缀、原轨迹对角端点、最新可见标签、隐藏标签和四步 CKD 分项。confirm 验证锁后生成新系统，只运行预定四格数据。render_effects.py 读取同一结果表，统一横轴以显示所有区间。它可以独立重画图。完整 CPU 复跑耗时 10.05 秒，锁定协议、原始端点、数值表和最终图逐字节一致。

## 原始数据与复算口径

| 文件 | 内容 |
|---|---|
| protocol.json、checks.json | 确认前锁定的代码、旧参数和设计哈希，以及开发、确认与逐项代数核验 |
| endpoints.npz | 原始输入、系统、合法真值、十份检查点的四格端点、三种 CKD、已知 \(Q\) 参照以及两参数 CKD 三个有限步分项 |
| effects.csv | 每系统、初态对、训练种子和估计器的七个对比向量，每向量保留四个坐标 |
| summary.csv、per_seed.csv | 类别与逐种子区间。每个效应有网络 N、拟合 fit、原始 base、只调幅度 gain、线性 linear 五类行 |
| effect_comparison.png | 效应强度与相对响应误差，误差棒为预定 bootstrap 95% 区间 |

N、fit 和 gain 以 [模型,训练种子,系统,初态对,历史编号,当前输入编号,四维输出] 排列。base 和 linear 共用于全部模型，省略前两轴。observed 轴为 [系统,初态对,历史编号,当前输入编号,33个物理状态,状态维]。legal_truth 仅存对角格的 \(x_{33}\)。finite_parts 在末维前额外插入分项轴，名称顺序在 finite_part_names。差分统一在 FP64 完成，N 是原生 FP32 网络端点转换到 FP64 后的精确存档。

对每次重抽先按 Q 汇总系统内四对输入，再交叉组合 Q 与训练种子。类别为 32 个 Q、5 个种子有放回抽样，单种子只抽 Q。固定 SeedSequence([20261205,8701])，两类分析均使用 4,000 次抽样，减法对照沿用同一批抽样。区间是第 2.5 与 97.5 百分位。cosine 用堆叠向量的内积除以整体范数乘积。gain 是预测和实测效应的范数比。以网络效应总能量 \(10^{-12}\) 为下限，预测能量低于同一数值时也省略方向余弦。线性模型的交互经核对为舍入量级后，统计中按其解析值零处理。预测网络偏离线性的量使用 \(X_{\rm model}-X_{\rm linear}\) 为基准。CSV 的空值表示无对应定义。效应强度是范数比，各项之间无需相加为一。
