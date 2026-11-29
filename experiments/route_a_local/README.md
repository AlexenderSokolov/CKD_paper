# CKD Route A 实验代码

[中文结果总览、主表与图](../../runs/route_a/README.md)

## 下载权重，直接重算一个正式种子

从仓库根目录执行。推理入口依赖 Python 3.11、NumPy 和 PyTorch；原实验用 PyTorch 2.8.0。下例从保存的权重生成 128 个未见系统的预测，并与对应正式种子的原分数比较。在 CPU 上可以直接运行；支持 CUDA 的环境可以追加 `--device cuda`。

```console
python experiments/route_a_local/replay_frozen.py --arm T_VAR --method transformer_raw --seed 2001
```

方法名与种子可从[权重索引](../../runs/route_a/train_eval/final_review/weights_index.csv)查找。加 `--systems 1` 可只跑第一个系统验证环境。完整评测使用 128 个系统。输入生成器固定测试划分，每次调用只读取指定实验组和权重。归档权重为纯数值 NPZ，包含该模型的全部参数和缓冲区。

## 按问题找代码

| 问题 | 运行入口 | 数据与说明 |
|---|---|---|
| M1 周期目标与 R1 冻结恢复 | `m1r1_run.py`、`m1r1_analyze.py`、`m1r1_verify.py` | [CPU 重跑顺序](../../runs/route_a/cpu_milestone/README.md) · [M1/R1 复现说明](m1r1_README.md) |
| M2 共享几何与双滞后查询 | `m2.py`、`m2_report.py`、`m2_audit.py` | [配置与结果](../../runs/route_a/m2_formal/RESULTS.md) |
| M3 指定 Attention 与深度 | `m3.py`（e0、run、rebuild） | [精度检查与重建命令](../../runs/route_a/m3_formal/RESULTS.md) |
| 训练、验证与正式评测 | `train_data.py`、`train_models.py`、`train_run.py`、`train_eval_dispatch.py` | [从头重训](../../runs/route_a/training_milestone/README.md) · [评测协议](train_eval_readme.md) |
| 从已有结果再核对 | `replay_frozen.py` 用权重重新推理；`train_eval_audit.py` 检查原始归档 | [逐种子重算脚本](../../runs/route_a/train_eval/final_review/rebuild_seed_tables.py) · [长度图生成脚本](../../runs/route_a/train_eval/final_review/plot_length.py) |

完整原始数组与逐轮检查点在原实验工作区。要从新检出重做依赖这些输入的审计，请先按对应里程碑说明生成输入和运行记录。在新目录执行，以保留冻结结果。下文保留首次 CPU 小批次的使用说明。

## First CPU batch

Run from the repository root using Python 3.11 with NumPy, SciPy, Matplotlib and mpmath. On the measured Windows machine these commands used the ai_research_torch28_py311 interpreter, FP64, and single-threaded BLAS.

```console
python experiments/route_a_local/first_batch.py --out runs/route_a/batch_002
python experiments/route_a_local/verify_batch.py --input runs/route_a/batch_002 --out runs/route_a/verify_002
```

Use a fresh output directory for each execution. The scripts per run save input states, full online residuals, reference limits, frozen query errors, diagnostics and figures. The committed summary and manifest correspond to batch_002. The manifest records what was pending *at the end of the first script*. The verification script subsequently checked the harmonic mismatch of all 288 cells at 80 digits and extended the two diagnostic anchors to 4,096 cycles. Other kernels, baselines, window diagnostics, M2/M3 and the GPU study are outside this starting batch.

The field single_preupdate_residual denotes the one-pass CKD error before the last observed update, shared as context across estimator records. next_error is estimator-specific and uses a new query after freezing.
