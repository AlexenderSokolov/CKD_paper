# 二阶 CKD｜下一轮 Work 材料包

**用途：** 在已完成理论上继续推进有限历史结论，并用已有模型做数值、长度、第二滞后和噪声诊断。

本包包含全部 70 份正式实验的冻结推理权重，共 23,805,625 字节，覆盖 7 模型 × 2 数据组 × 5 种子。上一轮完整证明、核验程序、研究背景和原实验代码一起提供。本轮计划使用这些权重进行推理；新增训练方案在结果回传后讨论。

## 开始

1. 阅读[研究简报](CKD_Next_Work_Brief_2026-11-30.md)，明确对象和当前边界。
2. 阅读[执行计划](CKD_Next_Work_Plan_2026-11-30.md)。
3. 阅读[理论任务规格](specs/THEORY_TASKS.md)和[实验协议](specs/EXPERIMENT_PROTOCOLS.md)。
4. 按任务读取 materials/theory_results/ 中对应的完整证明。更早背景位于 materials/prior_context/，按来源编号查阅。
5. 运行完整性检查，随后完成 N0 原生前向验收并执行 N1–N7。

~~~bash
python scripts/verify_package.py
~~~

给 Work 的完整启动文字见 [CKD_Next_Work_Prompt_2026-11-30.md](CKD_Next_Work_Prompt_2026-11-30.md)。

## 文件怎么分

| 位置 | 内容 |
| --- | --- |
| CKD_Next_Work_Brief_2026-11-30.md | 当前结论、研究主线、模型分类和本轮边界 |
| CKD_Next_Work_Plan_2026-11-30.md | N0–N7、依赖关系、目录、接口、验收和回传要求 |
| specs/ | 具体公式、数据网格、模型可见信息、统计方法和失败处理 |
| materials/theory_results/ | 上一轮完整理论与核验结果，原样保存 |
| materials/prior_context/ | 上一轮输入背景、计划和原来源清单 |
| materials/experiment_baseline/ | 冻结源码、配置、历史结果与全部 70 份 NPZ |
| scripts/verify_package.py | 文件散列、权重索引、NPZ 完整性检查 |
| SOURCE_MANIFEST.json | 完整输入身份与文件清单 |
| PACKAGE_VALIDATION.json | 本次打包的检查结果和环境状态 |

## 冻结基线

仓库：AlexenderSokolov/CKD_paper。

实验提交：68dfcbe609d47c9437132970b9fb252772a807f4。

代码及推理资产共 102 份；来源逐项列在 materials/experiment_baseline/FROZEN_SOURCE_MANIFEST.json。权重索引中 weights_sha256 是包内 NPZ 的摘要。checkpoint_sha256 指原训练检查点。

包内原生回放命令：

~~~bash
cd materials/experiment_baseline
python experiments/route_a_local/replay_frozen.py \
  --arm T_VAR --method transformer_raw --seed 2001 \
  --systems 128 --device cpu
~~~

回放依赖 PyTorch 与 NumPy。完整本轮还使用 mpmath，部分原始参照及作图使用 SciPy、SymPy、threadpoolctl、Matplotlib；Work 按实际环境复用或安装，并记录版本。

## 本次打包验证的范围

已检查来源文件、权重散列、NPZ 内容、Python 语法和包内链接。打包环境没有 PyTorch，模型前向回放列入 N0；本包内的上一轮数值记录保持其原运行身份。详细机器结果在 PACKAGE_VALIDATION.json。

## 回传

新增研究目录为 research_materials/next_work/2026-11-30/，新实现为 experiments/ckd_next_work_20261130/。完成后提交 CKD_Next_Work_Results_2026-11-30.zip 和可独立阅读的 RETURN_TO_CHAT.md。具体目录与完成标准见执行计划。
