# 二阶 CKD 下一轮理论与诊断执行计划

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox syntax for tracking.

**Goal:** 把已有恢复与深度定理推进到可检验的有限历史结论，并用固定模型、固定数据对照分清数值、长度、第二滞后和噪声的作用。

**Architecture:** 完整输入包保留上一轮理论、原证明核验脚本和冻结实验的 70 份推理权重。先验收来源和原生接口，再并行推进理论、数值、冻结模型诊断，最后统一命题、结果表与作者决策。新增代码与结果写在独立研究目录，来源副本保持原样。

**Tech Stack:** Python；NumPy、mpmath、PyTorch；需要原参照程序时使用 SciPy、SymPy、threadpoolctl，作图使用 Matplotlib。按已有环境记录实际版本；冻结模型原环境记录含 Python 3.11、PyTorch 2.8.0，上一轮理论核对使用 Python 3.12、NumPy 2.3.5、mpmath 1.3.0。环境差异通过原生回放验收。

**Spec:** [研究简报](CKD_Next_Work_Brief_2026-11-30.md)、[理论任务规格](specs/THEORY_TASKS.md)、[实验协议](specs/EXPERIMENT_PROTOCOLS.md)。三份规格随包提供，执行者应一起阅读。

## Global Constraints

- 研究对象为二阶 CKD 分析 Transformer；线性特征、指数特征、规定权重 Attention、训练后冻结网络分别登记。
- 时序固定为 \(z_t=(x_t,x_{t-1})\)、\(y_t=x_{t+1}\)，预测时仅使用 \(x_0,\ldots,x_t\)；当前标签只参与评分。
- \(T\) 为前缀预测位置数、\(L\) 为固定前缀计算层数、\(N\) 为已揭晓并执行的在线更新数；\(\eta\) 与 \(\omega_t\) 分别表示层求解步长和在线增益。
- 原归档权重以 weights_index.csv 的 weights_sha256 校验；checkpoint_sha256 属于原训练检查点，身份不同。
- 归档 tied_exact 是训练后网络；规定权重 CKD 另行构造并记录零次训练更新。
- 本轮执行理论、小规模 CPU 诊断、已有权重推理和可用设备上的数值诊断。新增训练、论文正文改写、对外发布由作者后续决定。
- 固定预算比较计入全部状态读数和初态读数；跨重启段不构造转移。
- 原冻结测试用于诊断。若依据诊断选择模型、阈值或接口，先锁定选择，再用隔离的新系统和随机种子作确认。
- 文件与证明保留来源、参数、量词、精度、单位和状态。原始结果、负结果、失败和缺失分母全部可追溯。
- 各独立任务持续推进。证明目标经过两种实质不同的路线仍未闭合时，提交最强已证中间结果、反例或精确缺口，然后转入其余任务。
- 直接完成下述工作，不因常规实现选择反复请求审批。作者决定研究主张、主文取舍及补训方向。

## Review Focus

| 易错处 | 必须观察到的正确行为 | 责任任务 |
| --- | --- | --- |
| 源标签时移、裁剪首槽和未来信息 | 改变本位标签或未来状态并重建特征，本位输出保持；每行合法键和 BOS 清楚 | N0、N2、N4、N5 |
| source 与 matched row 的有限层差别 | 分别构造有限层矩阵；source 的 \(T-1\) 终止只用于其适用条件 | N2、N3 |
| 有限表与一般证明、范数与物理读出 | 有限证书标注范围；Fock 缺口用新物理查询结果连接；实际末位从真实标签递推 | N1、N3 |
| 冻结统计的分母、种子和干预对象 | 原位回放用同样本；跨臂共享系统、方向、训练种子；接缝和位置效应分开 | N0、N4 |
| 重启预算、测量误差和只读查询 | iid 块、同读取预算、同已知协方差；冻结历史不被查询写回；接口失败转原生双前缀 | N5、N6 |

---

## 1. 本包已有的输入

| 路径 | 内容 | 用法 |
| --- | --- | --- |
| materials/theory_results/ | 上一轮完整理论正文、登记表、复核记录、36 项核对记录和核验源码 | 已有结论的直接起点 |
| materials/prior_context/CKD_Theory_Context_2026-11-30.md | 统一后的 CKD 材料、两轮 Gemini 评议和实验背景 | 按来源编号查阅 |
| materials/prior_context/CKD_Theory_Work_Plan_2026-11-30.md | 上一轮任务计划 | 追溯目标与“新增/已有”归属 |
| materials/experiment_baseline/experiments/route_a_local/ | 冻结代码与说明，包括数据、模型、回放、矩阵/双头参照和统计函数 | 保留原生读出，另写新诊断适配器 |
| materials/experiment_baseline/runs/route_a/ | 正式种子结果、长度与干预历史表、配置及 70 份 NPZ | 冻结模型与原结果基线 |
| materials/experiment_baseline/FROZEN_SOURCE_MANIFEST.json | 102 份冻结来源文件的版本、大小及散列 | 验收来源 |
| scripts/verify_package.py、SOURCE_MANIFEST.json | 包完整性校验和全部文件清单 | 解压后先运行 |

冻结实验提交为 **68dfcbe609d47c9437132970b9fb252772a807f4**，仓库为 AlexenderSokolov/CKD_paper。旧 main 快照 **02698c446bd0357e2626da279e547ed02c96d21f** 只用于历史来源。包内材料足以开展本轮核心任务；若连接仓库，先记录实际 HEAD，按冻结提交读取旧证据。

70 份权重覆盖 T_CONST、T_VAR，两组各有七模型 × 五种子。模型名为 tied_exact、tied_perturbed、tied_xavier、transformer_raw、transformer_pair、transformer_prepared、transformer_prepared_small；种子为 2001–2005。NPZ 是命名 state_dict 数组，采用 allow_pickle=False，保留参数和缓冲区。

## 2. 工作目录、入口和公共记录

### 2.1 在哪里工作

有项目 checkout 时，在独立研究工作树推进；环境已有隔离工作树时直接复用。只读来源目录不覆盖。没有 checkout 时，在解压包旁建立 work/，用相同的相对路径组织新代码和结果。不得以缺仓库为由停止可以离线完成的任务。

新实现目录：

~~~text
experiments/ckd_next_work_20261130/
  run.py
  config_primary.json
  io_contract.py
  frozen_adapter.py
  recovery_queries.py
  numerics.py
  finite_depth.py
  length_diagnosis.py
  second_lag.py
  noise_information.py
  summarize.py
  tests/
~~~

每个文件负责一个任务。测试只覆盖真实错误风险：时序、形状、边界、原生等价、预算、严格包络和配对统计。

结果目录：

~~~text
research_materials/next_work/2026-11-30/
  00_overview.md
  01_recovery_queries.md
  02_numerics.md
  03_finite_depth.md
  04_length_diagnosis.md
  05_second_lag.md
  06_noise_information.md
  07_author_options.md
  RETURN_TO_CHAT.md
  claim_ledger.csv
  evidence_index.csv
  proof_review.md
  assets.json
  run_config.json
  execution_summary.json
  tables/
  figures/
  verification/
~~~

### 2.2 新驱动的接口约定

以下是本轮需要实现的入口，当前包提供的是其输入与规格。

~~~bash
python experiments/ckd_next_work_20261130/run.py \
  --task all --mode primary --device auto \
  --input-root /absolute/path/to/package/materials \
  --output-root research_materials/next_work/2026-11-30
~~~

- task 接受 N0–N7 或 all；mode 接受 smoke、primary、extension。
- smoke 运行验收所需最小样本；primary 完成规格预定的主要网格；extension 完成明确的扩展网格。主任务结果先保存。
- 每次运行写入输入散列、完整参数、开始/结束状态和原始行。已有完成项可按配置与散列续跑。
- device=auto 只选择当前确实可用的设备；CPU 和 GPU 单列后端，实际精度、TF32 和融合路径写入记录。

公共接口放在 io_contract.py：

~~~python
load_frozen(assets_root, arm, method, train_seed, device) -> FrozenHandle
predict_native(handle, states) -> PredictionResult
run_task(task_id, config, assets_root, output_root) -> TaskSummary
~~~

FrozenHandle 必含模型名、数据组、训练种子、权重 SHA-256、设备、dtype、eval 状态；PredictionResult 包含预测数组、预测位置的物理时间索引、可见性审计信息和所用接口。TaskSummary 包含预定/完成/失败/未运行条数、原因、文件路径及复现命令。算法内部类可由任务负责人按现有代码选择。

表的公共列：

| 字段 | 约定 |
| --- | --- |
| task_id、case_id | 稳定唯一的任务和用例标识 |
| method、data_arm、train_seed | 数学参照写 explicit/NA；训练模型保留实际编号 |
| system_id、direction_id、condition_id | 三个不同层次，不把九格当成独立系统 |
| T、L、N、phase | 不适用的量写 NA；明确标签时间与数组索引映射 |
| backend、dtype、weight_sha256 | 指定实现的身份 |
| query_kind、comparison_arm、target_kind | 自然预测/冻结查询；A/B/C 等；潜态/观测/条件均值/参数 |
| metric、value、unit | 原单位、平方单位、相对单位、概率等分别填写 |
| status、failure_reason | completed、validation_failed、not_run；解释分母 |

保留足以复算聚合的原始配对记录，不仅保存均值。严格区间另有 lower、upper、reference_precision、certificate_kind；普通浮点数值核对注明 numerical_check。

## 3. 总任务表和依赖

| 任务 | 核心交付 | 主要输入 | 完成时怎样判断 |
| --- | --- | --- | --- |
| N0 来源与原生验收 | assets.json、原生回放、公共接口、配置锁定 | 全部附件 | 来源一致；原生读出与归档相容 |
| N1 恢复与冻结查询 | 有限历史查询命题、线性/指数/OLS 配对表 | 上轮 T4 | 新的有限物理读出结果有证明或明确证书 |
| N2 数值与目标诊断 | 原式/覆写的同层证书、实际双头与 P6 校准 | 上轮 T1、T2 | 误差分解可重建，实际权重/边界验收 |
| N3 更紧的有限深度 | 交替与四周期的带符号结论和有限表 | 上轮 T3 | 量词明确；给出真实误差与界的差距 |
| N4 冻结网络长度 | A/B/C 与接缝对照、五种子统计 | N0、现有权重 | 全层隔离和位置适配验收，配对结果完整 |
| N5 二阶行为 | 原生双前缀、只读接口结果、参照分离 | N0；N1 提供新增探针 | 接口和历史变化记录准确，按证据层级解释 |
| N6 噪声与信息 | 同预算有限风险、两点理论、过程创新核对 | 上轮 T5 | 预算和 iid 条件一致，风险对象可比 |
| N7 汇总与复核 | 主张表、图、开放问题、作者选择和成果包 | N1–N6 | 每项结果可追溯、可复算，回传自足 |

N1、N2、N3、N6 在来源验收后可以并行。N4、N5 的原生诊断依赖 N0 的模型接口；N5 的新增只读探针再接 N1。数学深度分析独立于 GPU 数值诊断，不互相等待。

默认四个并发角色：总控与集成；恢复；数值与深度；冻结模型与噪声。角色完成一个主题后切换到另一独立主题；同一文件由一个负责人写。复核者读取最终命题和代码，不沿用推导者的结论作为证明。

## 4. N0｜来源、环境与原生读出

**Create:** assets.json、run_config.json、io_contract.py、run.py、config_primary.json、tests/test_native_contract.py。

- [ ] 运行包完整性校验。逐份核对 70 份 weights_sha256、70 个唯一组/模型/种子，记录两组七模型清单与缺项。
- [ ] 阅读研究简报、两份规格及原生回放程序。检查当前项目指令，记录 checkout/包身份和环境依赖。复用现有依赖；缺依赖时在任务环境安装所需包，不改用户无关环境。
- [ ] 用原生 replay_frozen.py 对 T_VAR/transformer_raw/2001 运行 128 系统的 T=32 回放；同一完整面板才能与 formal_seed_nmse.csv 的原分数比较。按原脚本 atol=1e-5、rtol=1e-4 验收。tied 和 prepared 各补一个五种子内的固定种子原生回放以验证接口类型，种子预定为 2001。
- [ ] 所有要用的冻结权重严格加载 state_dict，切 eval/inference；记录训练 seed、权重和位置缓冲区身份。既有 score 的形状、物理时序和原生输入前处理保持。
- [ ] 为新适配器先写原生等价和时序测试：不施加干预时预测与原模型一致；改变本位标签占位和未来状态后重建输入，当前输出不变。数值容差按原生同后端浮点差异预先定义。
- [ ] 锁定主要样本、九格条件、随机域、参照和统计量。小样本用于诊断的选择规则写成确定性规则；完整五个训练种子都进入预定样本。

确认集使用独立随机域，例如 Q 用 SeedSequence([20261130,9001,q_id])，初态方向用 SeedSequence([20261130,9002,q_id])，沿用原 QR 符号约定和共享度量变换。原生成器的 ood 分支复用 test 的 Q，应按其实际定义解释。新系统确认须新生成 Q，并在选定干预或阈值前封存配置和数据散列。

现成可运行命令，工作目录为 materials/experiment_baseline/：

~~~bash
python experiments/route_a_local/replay_frozen.py \
  --arm T_VAR --method transformer_raw --seed 2001 \
  --systems 128 --device cpu
~~~

通过后再接新诊断适配器。原生对照不相容时定位 dtype、版本、索引、前处理和权重，保留误差记录；与之独立的理论和 CPU 任务继续。

## 5. N1｜把恢复结论接到有限历史的物理查询

**Create:** recovery_queries.py、tests/test_recovery_queries.py；01_recovery_queries.md；tables/n1_recovery.csv、tables/n1_probe_intervals.csv。

**Inputs:** 上轮 REC-07、T4-LIN-FRAME/STRUCT、T4-R1-INTERVAL、REC-06-Q、T4-EXP-LIMIT。完整步骤和预定网格见[理论规格 N1](specs/THEORY_TASKS.md)。

- [ ] 将共同尺度族正例与 R1 反例整理成同一主张表，写明线性特征、目标、可见空间、初态、速率常数和结构化批量参照的差别。
- [ ] 在指定四周期上推导指数可见插值的冻结查询响应，对候选 \(-\sinh(u)/\sinh(1)\) 独立求解并检验。
- [ ] 给 \(N=4,8,16,32,64\)、\(u=1/2,1,3/2\) 的有限历史包络；与物理线性响应及同历史 OLS 比较，保留符号与原单位。
- [ ] 运行共同尺度全覆盖、真子空间、近退化及 R1 的基础方向诊断。R1 重放比较固定新增更新次数。
- [ ] 独立复核投影乘序、坐标、壳半径、冻结时点和查询合法性。结果为可证明的有限分离、认证包络或精确开放缺口。

验收不要求所有探针都有差异。\(u=1\) 的同壳校准与 \(u\ne1\) 的离壳响应分别解释。

## 6. N2｜数值实现、目标失配和误差分账

**Create:** numerics.py、tests/test_numerics_contract.py；02_numerics.md；tables/n2_layers.csv、tables/n2_periodic.csv、verification/n2_certificates.json。

**Inputs:** 上轮 T1、T2；冻结 m3_core.py 与 prepared/tied 实现；详见[实验协议 N2](specs/EXPERIMENT_PROTOCOLS.md)。

- [ ] 复用已有证书方法和有限锚点，验收 A5、交替 source、P6 的实际矩阵与时序。
- [ ] 按相同输入运行 FP32/FP64 的原更新和同步严格过去覆写，记录四项有符号误差、峰值和固定点残差。
- [ ] 对规定权重 Attention，检查 prepared Q/K、移位标签、两头分母及 BOS，然后比较同层数学参照。训练后 tied 作为独立模型记录实际权重。
- [ ] 实际 GPU 可用时，在同一小前缀运行已确认的后端并记录融合与精度设置；无 GPU 时完成 CPU，并明确 hardware_pending 的具体任务，保留 GPU 命令。
- [ ] 用未参与上轮校准的 P6 相位扰动，分别记录稳态、周期暂态与有限计算，不把额外求解层当成修复目标失配的方法。

每个改写须有精确等价条件和配对结果；中间误差与末位误差各自展示。

## 7. N3｜收紧深度界并扩展到四周期

**Create:** finite_depth.py、tests/test_depth_certificates.py；03_finite_depth.md；tables/n3_depth.csv、verification/n3_intervals.json。

**Inputs:** DEP-03/04/05 与 check_t3.py；完整规格见[理论规格 N3](specs/THEORY_TASKS.md)。

- [ ] 保留交替两相前缀累计量与符号，尝试解析余项或递推包络；与旧绝对值界比较。
- [ ] 对预定偶数和相邻奇数长度、\(L=0,\ldots,12\)，认证 4 层的 1% 命题及区间内首次达标深度。逐层计算，不预设误差单调。
- [ ] 使用 N1 的四周期构造实际标签的逐相递推；争取每个固定 \(L\) 的逐相极限和有限余项，或给严格有限范围命题。
- [ ] 对零标签相位统一以全轨非零幅度归一。用独立稠密三角计算或严格区间对照递推。
- [ ] 分别登记解析证明、有限网格证书、数值观察和开放缺口；将取得的最强结果交给 N7。

若给层数随长度增长的结论，写出精确增长条件；若只解决指定长度，标题和正文都保留该范围。

## 8. N4｜冻结权重的长度三臂

**Create:** frozen_adapter.py、length_diagnosis.py、tests/test_length_masks.py；04_length_diagnosis.md；tables/n4_length_pairs.csv、tables/n4_length_effects.csv。

**Inputs:** N0；全部冻结权重；[实验协议 N4](specs/EXPERIMENT_PROTOCOLS.md)。

- [ ] 在保持原生等价的适配器中加入显式位置索引和真实裁剪/全层隔离。原代码的 forward_prepared 使用位置前缀切片，不能直接把它当成原位裁剪。
- [ ] 完成 A 全历史原位、B 短历史原位、C 同短历史重置位置；统一尾八目标、样本、边界、BOS 和可见键。
- [ ] 完成同接缝 A′/B′ 及局部 halo 敏感性。对每个模型列出首槽保留和清除的字段。
- [ ] 通过未来信息和早前缀隔离测试后，执行主要模型、预定系统与方向、全部五种子的推理。
- [ ] 按原单位 MSE、宏 NMSE、能量加权 NMSE、九格和能量分层报告配对效应；按正确层次做 bootstrap，并保留每种子结果与失败分母。

A−B 包含历史与裁剪接缝变化；A′−B′ 用相同接缝评估早期访问；B−C 只改变位置索引。对于无位置机制的模型，B/C 提供零差校准。

## 9. N5｜第二滞后行为与只读查询

**Create:** second_lag.py、tests/test_query_interface.py；05_second_lag.md；tables/n5_lag_pairs.csv、verification/n5_interface.json。

**Inputs:** N0；N1 可比较参照；[实验协议 N5](specs/EXPERIMENT_PROTOCOLS.md)。

- [ ] 构造同一系统、相同当前状态、等共享能量的正负上一状态对，并通过逆动力学生成各自合法原生历史。
- [ ] 固定真差 \(2rA_2q\)，与模型差、source-CKD、OLS/固定岭参照、仅当前状态参照比较；先检查参照在探针上是否能够区分。
- [ ] 只读接口逐项验收：原生续段一致、历史各层/缓存不变、查询无写回、查询顺序无影响、没有边界伪转移、查询标签不泄漏。
- [ ] 通过接口者进行同历史冻结查询；未通过者完成原生双前缀实验并报告整个合法历史的变化。
- [ ] 对规定权重和有明确读出的 tied 路径做逐层比较；普通网络隐藏表示的解码结果单列。

交付分别说明：第二滞后的功能响应、有限探针上的函数接近、受干预后逐层算法对应。每种解释绑定相应证据。

## 10. N6｜同预算噪声与信息

**Create:** noise_information.py、tests/test_noise_budget.py；06_noise_information.md；tables/n6_noise_replicates.csv、tables/n6_information.csv。

**Inputs:** T5.1–T5.5；[理论规格 N6](specs/THEORY_TASKS.md)、[实验协议 N6](specs/EXPERIMENT_PROTOCOLS.md)。

- [ ] 沿用两个严格稳定标量系统、固定绝对高斯测量噪声和已知 R；明确 \(n=4M\) 的读数预算及每臂合法行数。
- [ ] 构造预定 128 组独立噪声数据集，重启臂的各段为 iid 块；使用一致的共同随机数映射做两臂配对。
- [ ] 比较 OLS、预定失败处理的 BCLS、固定查询和同一新生测试轨迹风险；自然训练末端误差单列，避免衰减程度不同造成比较失真。
- [ ] 从两臂高斯均值间距推导有限预算两点最优判别风险；记录已知候选集和其他额外信息，分类概率独立成表。
- [ ] 用一个小型 Rademacher 过程例核对准确输入下的条件能量式，区分创新底噪和归一化参数注入。

验收包括正定失败率、近奇异情况、原始风险长尾及不确定度。有限预算出现风险反转时照常报告，不据渐近一致性预设排序。

## 11. N7｜独立复核、论文候选和回传

**Create:** 00_overview.md、07_author_options.md、RETURN_TO_CHAT.md、claim_ledger.csv、evidence_index.csv、proof_review.md、execution_summary.json；figures/；最终成果 ZIP。

- [ ] 每个新命题写清对象、假设、目标、量词、依赖和证明。用另一位复核者检查推导、反例与脚本；复核差异修订后再登记 checked。
- [ ] 命题表同时记录 origin（existing/new）与 result_status（proved_candidate/conditional/counterexample/finite_certificate/open_gap）。作者批准与论文整合单列，不能自行升级。
- [ ] 每张图和结论指向原始表行、配置散列及命令；核对所有预定配置的完成分母。来源不同的数值不拼成同一实现的曲线。
- [ ] 至少整理六类图：恢复方向/查询响应；逐层误差分账；有限深度旧界与新界；长度三臂效应；二阶预测差；同预算噪声信息。用 SVG/PNG 保存可直接使用的图，标题与单位可独立阅读。
- [ ] 研究总览以对象图、结果表和短解释开篇。详尽证明放专题正文，执行日志独立放 verification/，不堆进研究叙述。
- [ ] 作者选择页给 2–3 个具体取舍：主文最强主张、后续理论缺口、是否值得补训及单一因素。每个建议写依据、代价和预期能排除的解释。
- [ ] 将所有新增理论、代码、配置、原始结果表、图、复核与复现说明打包为 CKD_Next_Work_Results_2026-11-30.zip；记录输入包和冻结权重身份，回传完整成果。

RETURN_TO_CHAT.md 用中文回答：

1. 这一轮实际完成了哪些任务？哪些是新增结论？
2. 最值得作者读的三项结果是什么？适用条件是什么？
3. 数值、收敛、长度、第二滞后、噪声各得到什么证据？
4. 结果怎样影响四层目标和二阶 CKD 分析 Transformer 的主张？
5. 哪些问题仍开放，卡在哪一步？实验哪些接口或环境仍受限？
6. 下一轮建议作者决定什么？将补训写成具体单因素选项。

## 12. 执行完成的判定

| 类别 | 完成标准 |
| --- | --- |
| 理论 | 取得证明、条件命题、反例或严格有限证书；若目标未闭合，交最强中间结果、两种路线及精确缺口 |
| 实验 | 预定主要网格运行并通过适用的正确性门槛；缺项逐个写明原因和分母，保存已有结果 |
| 实现 | 现有模型原生等价可验收，干预数据边界清楚，同一命令能重新生成主要表 |
| 集成 | 结论、表、图、代码、输入身份一致；负结果保留；回传包完整 |
| 作者讨论 | 研究叙述清楚、主次分明；新的训练和论文取舍以具体材料供作者判断 |

发现理论结论被反例推翻时，修订该结论并继续独立工作。硬件缺项只限制相应后端的结论。整个任务的目标是形成可审阅的研究进展。
