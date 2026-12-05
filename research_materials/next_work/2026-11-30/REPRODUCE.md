# 复现和资产身份

将输入附件 **CKD_Next_Work_Package_2026-11-30.zip** 解压到独立目录。ZIP SHA-256 为 7f1162d62b393ea0a5ae908e944fc48d51bf040cf513fbf24ddcac8d02396d5a。其冻结实验提交为 68dfcbe609d47c9437132970b9fb252772a807f4。本次本地工作树由上一轮理论提交 067ef5ec5393a01baf6afd35b5e3e79eedd98bb6 出发。

先在输入包根目录运行：

~~~bash
python scripts/verify_package.py
~~~

随后从解压成果所在目录运行：

~~~bash
export CKD_ASSETS=/absolute/path/to/CKD_Next_Work_Package_2026-11-30/materials
export OMP_NUM_THREADS=1
export OPENBLAS_NUM_THREADS=1
export PYTHONDONTWRITEBYTECODE=1
python experiments/ckd_next_work_20261130/run.py \
  --task all --mode primary --device cpu --input-root "$CKD_ASSETS" \
  --output-root research_materials/next_work/2026-11-30
python -m unittest discover -s experiments/ckd_next_work_20261130/tests -v
~~~

用 --task N0 至 N7 单独运行，可用 --resume 跳过同一配置哈希下有完成凭证的任务。需要在独立临时结果目录试跑时，替换 --output-root 并用 --mode smoke。基本理论的严格证书使用各专题注明的定点整数区间。历史归档原生前向使用同一 T=32、128 系统、每系统 8 方向、九格条件；额外适配器逐权重验收程序记录每个用例。

CPU 实际环境为 Python 3.12.14、PyTorch 2.8.0+cpu、NumPy 2.3.5、mpmath 1.3.0。另使用系统现有 SciPy 与 Matplotlib（依赖版本见 [验证快照](verification/environment.json)）。网络参数与激活主前向为 FP32，评分为 FP64。CUDA 算术专项可在真实具有 CUDA 的 PyTorch 环境运行：

~~~bash
python experiments/ckd_next_work_20261130/run.py \
  --task N2 --mode primary --device cuda --input-root "$CKD_ASSETS" \
  --output-root /absolute/path/to/cuda-only-results
~~~

训练权重始终按 NPZ 身份核对。复现使用原输入包里的 weights_index.csv 及冻结测试生成器。[run_config.json](run_config.json) 给出配置和校验和，[execution_summary.json](execution_summary.json) 汇总执行分母。[图的来源清单](figures/sources.json) 指向对应原始表和再生程序。
