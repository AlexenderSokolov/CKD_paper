# CKD 完整证据归档与复现

本次归档连接原始二阶 CKD 理论、70 份冻结模型权重和后续已完成实验。所有原始科学代码、协议、结果数组与表格按原字节保留。研究结论请先读[研究总览](../docs/CKD_Research_Overview.md)；本页用于查找和复核。

## 1. 目录与来源

| 阶段 | 代码 | 数据、结果与证明 |
| --- | --- | --- |
| 原始 M1、M2、M3、R1 与正式训练评测 | `experiments/route_a_local/` | `runs/route_a/`；继承原实验提交 `68dfcbe609d47c9437132970b9fb252772a807f4` |
| 理论 T0–T7 | 同行右侧验证脚本 | `research_materials/theory_work/2026-11-30/` |
| 理论与诊断 N0–N7 | `experiments/ckd_next_work_20261130/` | `research_materials/next_work/2026-11-30/` |
| 冻结模型先导 | `research_notes/ckd_focused_pilot_2026_12_05/experiments/` | 同目录 `protocol.json`、`experiments/e1/`、`review/` |
| CKD 参数拟合与有限步分解 | `experiments/ckd_mechanism_fit_20261205/` | `research_materials/ckd_mechanism_fit_20261205/` |
| 普通 Transformer 四格响应 | `experiments/ckd_ordinary_local_20261205/` | `research_materials/ckd_ordinary_local_20261205/` |
| 固定归一化对照与收尾 | `research_notes/ckd_closeout_2026_12_05/` | 同目录 `results/`、`theory_note.md`、`review/` |
| 汇总分析与出版用图 | 报告中有对应脚本入口 | `research_materials/reviews/2026-12-05/` |
| 70 份已训练权重 | 冻结接口 `experiments/ckd_next_work_20261130/frozen_adapter.py` | `runs/route_a/train_eval/final_review/weights/` 与 `weights_index.csv` |

`INTEGRATION_MANIFEST_20261205.json` 逐文件记录源路径、目标路径、字节数和 SHA-256。源路径是本次归档来源标签；复现使用仓库内的目标路径。清单另列每个兼容路径及目前未取得的早期原始文件，不用新的生成数据代替历史原件。

## 2. 一次核对已交付材料

从仓库根目录执行：

```bash
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 experiments/ckd_archive_20261205/verify_archive.py
```

命令先从运输分片自动恢复缺失的大文件，再检查归档字节与全部兼容路径，核对 70 份权重和 10 组锁定的 CKD 参数，重新推理已有面板上的 8 个普通 Transformer 端点，重新计算 32 个汇总误差点，并运行收尾对照的 5 项原有契约检查。它不训练网络、不创建研究样本；恢复后的数据与原科学文件逐字节相同。仅核对文件时可加 `--skip-native`。

连接器的单次传输大小有限。15 个较大的新科学原件以 73 个最大 3 MiB 的原字节分片保存在 `transport/2026-12-05/`；它们仍是原来的 15 个数据文件，不作为新增实验或重复数据计数。[运输清单](transport/2026-12-05/TRANSPORT_MANIFEST.json) 记录顺序、各片 SHA-256 和原完整 SHA-256。运行上述核验命令即可在原路径恢复它们，也可以单独运行 `python3 experiments/ckd_archive_20261205/restore_transport.py`。Git 精确忽略重建后的这 15 个完整文件，保留分片与重建方法。已有小型汇总表、协议、代码和图片仍可直接浏览。

本轮实际检查回执位于 `archive_checks/2026-12-05/archive_verification.json`。既有科学复核还包括各阶段 `verification/`、`checks*.json` 和收尾 `review/independent_final_review.json`。

已完成复核使用 Python 3.12、NumPy 2.3.5 和 PyTorch 2.8.0 CPU。NumPy、pandas、SciPy、PyTorch、matplotlib 是分析脚本的主要依赖；具体原始训练环境另存于 `runs/route_a/training/environment.json`。图形脚本默认使用 Noto Sans CJK 字体，迁移机器时可调整字体路径；这不会改变数值结果。

## 3. 路径兼容与算法原件

早期离线任务把同一批权重放在多层解压目录中。为保持代码哈希，本次没有修改这些算法文件。仓库以相对符号链接连接旧路径与当前唯一副本：

- `reports/CKD_Next_Work_Package_2026-11-30/materials/experiment_baseline/` 指向冻结基线视图。
- `inputs/CKD_Next_Work_Package_2026-11-30/.../` 和 `inputs/CKD_Focused_Pilot_2026-12-05/.../` 为 `common.py` 保留原任务包布局。
- `research_notes/*_results_review_*/extracted/experiments/` 与 `research_materials/` 指向仓库中的正式目录。
- `reports/` 下的报告入口指向 `research_materials/reviews/2026-12-05/` 中的唯一副本。

请在支持符号链接的系统中检出仓库，保留 LF 字节和链接。Windows 使用 Git 时需要启用开发者模式或符号链接权限，并令 `core.symlinks=true`；把链接检出为一行文本会使原路径失效。核验脚本会明确报出失效位置。

## 4. 复算已有结果与重跑同一设计

直接阅读 CSV、NPZ、原始协议及锁定文件即可审查统计结论。收尾已有端点的完整统计重算可在独立工作副本中执行：

```bash
cd research_notes/ckd_closeout_2026_12_05
OPENBLAS_NUM_THREADS=1 python3 summarize.py
python3 render_results.py
```

完整推理或重新拟合应放在独立工作副本或单独输出目录；原有锁定文件和冻结结果保持原样。各阶段已有操作说明如下：

- N0–N7：`experiments/ckd_next_work_20261130/run.py --help`。输入入口为 `reports/CKD_Next_Work_Package_2026-11-30/materials`，输出使用新的目录。
- 参数拟合：`research_materials/ckd_mechanism_fit_20261205/` 内的协议、结果与复现说明。
- 普通 Transformer：`research_materials/ckd_ordinary_local_20261205/REPRODUCE.md`。默认 `inputs/` 已配置；无需再次下载原权重包。
- 收尾对照：`research_notes/ckd_closeout_2026_12_05/README.md`。从冻结权重重跑时，脚本会拒绝覆盖已有 `execution_lock.json` 和端点；在独立副本中按该说明处理。

这些命令重现的是已经完成的设计。当前普通 Transformer 补充实验线已经收尾，保留 row(source)。

## 5. 早期大文件的实际保存范围

**已经保存：**原始生成器、任务和切分规则、训练参数和环境、全部 70 份导出的冻结推理权重、已有汇总表和原归档证书；N0–N7、先导、机制拟合、普通四格与收尾各阶段交付包中的实际数组和逐项结果。本轮没有重新训练。

**尚未取得原始字节：**早期正式训练的 8 个训练/验证/先导 NPZ，7 个封存评测 NPZ，训练现场的 `.pt` checkpoint 与优化器状态、逐批日志和完整早期评测原始数组。这些内容不在交回的轻量权重包中。`.npz` 冻结权重已经足够执行本轮的冻结模型分析，但不等同于恢复训练现场。

原仓库保留 `runs/route_a/training_milestone/restore_inputs.py`、训练锁定清单与 `sealed_hashes.json`，可在匹配环境中尝试重建数据并严格检查原 SHA。此次在 Linux / NumPy 2.3.5 中试运行，首个训练包未通过原 SHA 检查；进一步定位显示初始方向和条件数组匹配，QR 所得系统矩阵与状态数组不匹配。原生成环境记录为 Windows / Python 3.11.15 / NumPy 2.4.4。失败校验后的生成包未被接受或上传，详细记录见 `archive_checks/2026-12-05/data_restore_check.json`。

需要原始训练字节时，应从原训练机器取回上述文件后按已有哈希验收；当前仓库明确保留这一归档缺口。这个问题与已保存的后续真实端点结果、冻结权重身份及本轮结论分别记录。
