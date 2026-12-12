# P5｜有限时域过程噪声数值核验协议与复现记录

**日期：2026-12-12。状态：冻结 pilot 已完成；本文整理已有数据与审阅证据，不启动新 pilot 或训练。**

本协议对应 [模型规范](../../../docs/superpowers/specs/2026-12-12-ckd-finite-horizon-process-noise.md)、[P5 任务简报](../../../briefs/P5.md)及 [P5 独立审阅](reviews/P5_independent_review.md)。结果与两张图见 [05_VALIDATION_RESULTS.md](05_VALIDATION_RESULTS.md)。这里核验的是一个固定二维实例的实现和经验数值表现；一般定理、严格区间证书和硬件函数认证分别由其自身假设与证明支持。

## 1. 冻结模型、时序与参数

固定

\[
d=2,\qquad \tau=\tfrac12,\qquad
Q=\begin{pmatrix}3/5&-4/5\\4/5&3/5\end{pmatrix},
\quad x_0=(0,0),\quad x_1=(1,0),
\]

\[
A_2=Q,\quad A_1=\tau(Q-I),\quad
x_{t+1}=A_1x_t+A_2x_{t-1}+\xi_t,\qquad
\xi_t=b\chi_t e_{j_t}.
\]

每个时刻的坐标与符号由 PCG64 的两个二元抽样给出；\(j_t\) 均匀取两个坐标，\(\chi_t\) 均匀取 \(\pm1\)。该抽样协议是一般有界鞅差合同的一个具体独立创新实例，\(\|\xi_t\|=b\)、总条件方差 \(b^2\)、条件协方差 \(b^2I_2/2\)。自然轨迹保持真实反馈：改变一个创新会改变以后的状态和输入。状态与创新用 `Fraction` 精确有理运算生成；未在 fp32/fp64 下重新模拟物理过程。[实现：process_fixture.py](scripts/process_fixture.py)

核始终是 \(K_G(z,q)=\exp(z^\top G_\tau q)\)，\(z_t=(x_t,x_{t-1})\)，\(h_t=\log\kappa_t=\|z_t\|_G^2\)，初始 G 能量为 1。主算法使用 source、单位在线增益 \(\omega_t=1\)、零初值，固定前缀层步长 \(\eta=1\)。预测器接收当前/过去状态、固定 G 和严格过去标签；真实 B、Q、\(\mu_t=Bz_t\) 与创新值仅供评价器使用。[实现：ckd_reference.py](scripts/ckd_reference.py)

一次 H 查询实验含 H 次更新前预测与 H 次创新。预测位置 T 只读 T−1 个标签；末次标签只用于揭晓后的诊断更新。同步层读取完整旧快照、使用静态准备权重，按来源顺序累加，首行置零、对角精确赋 1。无 row 生产面板；row/source 固定点一致与有限层不同只在协议测试中核验。

| 项目 | 实际冻结设置 |
| --- | --- |
| 统计时域 | H=8、32、128；H=1 在边界单元测试中覆盖 |
| 统计幅度 | b=0、0.01、0.05 |
| 统计种子 | 0,…,127；每个 b/H 单元 128 个种子记录 |
| 精度面板 | 种子 0、1、2；b=0、0.05；全部三个 H；fp32、fp64 |
| 参考工作精度 | mpmath 80、160 **十进制位** |
| 固定点参考阈值 | 全前缀最大坐标差不超过 `1e-55` |
| H=8 层面板 | L=0、1、3、7 |
| H=32 层面板 | L=0、1、15、31 |
| H=128 层面板 | L=0、1、63、127 |
| smoke | 种子 0，b=0.05，H=8；用于运行检查，不用于统计推断 |

固定参数由 fixture 实现并与 [pilot.json](configs/pilot.json) 的 `theory` 记录一致。此代码不是一般系统配置解释器；修改 `theory` 文本本身不能视为已实现另一个系统。

## 2. 随机流、重复单位与统计不确定性

对每个种子生成长度 128 的坐标/符号流，再使用短前缀；不同幅度和数值类型复用同一符号流。[innovation_streams.json](results/pilot/innovation_streams.json) 保存完整符号流，幅度与精确递推规则决定实际创新和状态。[trajectory_hashes.jsonl](results/pilot/trajectory_hashes.jsonl) 固定精确状态序列；精度面板中六个最大时域参考哈希与统计记录一致。

统计重复单位是**整条轨迹的一个时域指标**。设第 r 条轨迹的平均风险为 \(A_H^{(r)}\)，记录的均值与 SE 为

\[
\overline A_H=\frac1R\sum_{r=1}^R A_H^{(r)},\qquad
\operatorname{SE}(\overline A_H)
=\frac{\operatorname{sd}(A_H^{(1)},\ldots,A_H^{(R)};\mathrm{ddof}=1)}{\sqrt R}.
\]

每个非零幅度单元有 128 条参与统计的轨迹。时间点不是额外独立样本；不同 H 是嵌套前缀，不同 b 使用共同随机数，因此这些单元相互配对。未用所有时间点混合计算 SE，未计算时间独立假设下的置信区间，也未为图中的均值之比另行估计区间。

两个边界须保留：b=0 的 128 个记录对应同一条确定轨迹，只有 1 条不同的状态路径，不提供 128 条额外随机轨迹的证据；表图把其理论为零的抽样 SE 显示为 0，CSV 中约 `1e-18` 的数值是浮点聚合残差。smoke 只有一个重复，无法估计 SE；runner 的单样本 SE=0 是占位值，不能解读为零不确定性。

图 1A 在每个 t 展示 \(h_t=\log\kappa_t\) 的轨迹均值和经验第 10/90 百分位（NumPy `method="linear"`）。阴影是轨迹间分布，不是均值置信带。图 1B/C 的误差棒为 ±1 SE。图中 H 连线只连接三个已测位置；图 2C/D 的层数采用等距分类位置和散点，未绘制未测层数的曲线。[绘图脚本](scripts/make_figures.py)

## 3. 指标、独立恒等式与同数据精度分账

评价器定义 \(e_t=\mu_t-v_t^*\)、\(r_t=y_t-v_t^*\)。统计文件记录物理平均干净平方误差、真实标签平均平方误差、\(\mathcal N_H/H\)、末槽误差、更新后的完整算子误差、同状态零预测基准以及状态/核尺度。主统计面板的 source 预测与诊断均用精确有理数据转换后的 fp64 计算；选定精度面板才另以 mp 参考核对，不将全部 128 条统计轨迹的输出称为精确算术结果。[metrics.py](scripts/metrics.py)；[run_pilot.py](scripts/run_pilot.py)

`mean_normalized_clean_sq` 是 \(\mathcal N_H/H\)，不是累计 \(\mathcal N_H\)；`mean_zero_predictor_sq` 是 \(H^{-1}\sum\|\mu_t\|^2\)，不是真实标签的零基准。数值面板的误差为输出向量的 Euclidean **范数**，不可直接与统计表中的平方误差相加。

HS 诊断直接用核系数重构：令 \(\alpha_s=r_s/\sqrt{\kappa_s}\)、\(\Gamma_{st}=e^{-\|z_s-z_t\|_G^2/2}\)，则评价

\[
\|E_n\|_{\rm HS}^2
=a_0-2\sum_{s\le n}\frac{\langle r_s,\mu_s\rangle}{\kappa_s}
+\sum_{s,t\le n}\langle\alpha_s,\alpha_t\rangle\Gamma_{st}.
\]

此表达式没有借助待核验的能量递推定义自己。它与 \(\Delta\|E_t\|_{\rm HS}^2+\|e_t\|^2/\kappa_t-\|\xi_t\|^2/\kappa_t\) 的残差独立对照。表达式本身是精确的数学公式；统计面板用 fp64 评价，不是精确算术或区间证书。还核验 \(\|r_t\|^2-\|e_t\|^2-\|\xi_t\|^2-2\langle e_t,\xi_t\rangle\) 与严格过去预算。[独立审阅](reviews/P5_independent_review.md)

精度比较保持同一条有理状态/标签前缀：理想 mp 核输出为 \(v^*\)；将**实际缓存**的 fp32/fp64 权重与标签交给高精度递推，得到 \(\bar v\)；实际类型递推得到 \(\widehat v\)。因此准备项包括字段转换、score、exp 和权重缓存误差，运算项为实际递推与同缓存参考的差。没有把物理创新重复加进准备或运算预算。

80/160 位检查的覆盖范围如下。

| 对象 | 已有检查范围 |
| --- | --- |
| 理想固定点 | 6 个 seed/b 最大 H=128 前缀；因果前缀也覆盖 H=8、32 |
| 缓存数据固定点 | 全部 36 个 H/b/seed/dtype 端点 |
| 理想浅层 | 额外检查 seed=0、b=0.05、H=128、L=63 的全层输出 |
| 缓存数据浅层 | 同一额外案例的 fp64 缓存，80/160 位递推 |
| 其他浅层 | 用 80 位参考；未逐一做 160 位细化，未将单例补充称为全浅层覆盖 |

额外浅层检查已经在独立审阅阶段完成，最大坐标差分别为 `4.81192629124251e-67` 和 `1.604641382874384e-67`。本文仅引用该已有检查，不重新计算。[证据及覆盖说明](reviews/P5_independent_review.md)

`conditional_endpoint_bound` 按 [P4 的 FH-C4/FH-C5](04_PRECISION_BRIDGE.md) 组装，含 noisy 残差半径、标签存储误差及渐进下溢的绝对项。但相对权重误差是对 mp 近似参考的测量，kappa 和界值未作向外舍入，exp 例程未被独立认证。因此它是条件定理的经验代入值，不是严格硬件误差证书。80/160 位一致性也仅为参考稳定性证据。

## 4. 实际测试组织、失败记录与输出目录

简报原建议 `pytest` 与三个主题测试文件；运行环境未安装 pytest，实际使用 Python `unittest`，将主题核验合并在两个文件中。此偏离仅涉及执行工具和文件组织。

| 简报主题 | 实际文件和覆盖 |
| --- | --- |
| `test_process_contract.py` | `tests/test_contracts.py` 中的过程反馈、嵌套创新流、H=1、标签计数、未来状态/标签隔离 |
| `test_energy_identities.py` | 同文件中的精确状态能量、独立 HS 能量与严格过去预算 |
| `test_precision_bridge.py` | 同文件中的旧快照、source 稳定化、row/source 边界、80/160 参考和准备/运算分账 |
| runner 与证据保留 | `tests/test_runner.py` 中的 smoke、第二轨迹强制失败、L=1 强制失败 |

在本目录运行的实际测试命令是 `python -m unittest discover -s tests -v`。初始 11 项协议测试 RED、实现后 GREEN；加入 runner 后 12 项 GREEN；修复证据保留后最终 **14 项 GREEN**，独立复跑也通过。相关日志为 [tests_red.log](results/tests_red.log)、[runner_red.log](results/runner_red.log)、[tests_green.log](results/tests_green.log)、[failure_retention_red.log](results/failure_retention_red.log)、[tests_final_green.log](results/tests_final_green.log)。

主 pilot 在证据保留修复前已成功完成，原始结果未回填或改写。最终 runner 的 `_EvidenceCheckpoint` 对普通异常先记录 `phase/seed/b/H/dtype/L/status/error`，随后保存已完成的 CSV/状态哈希前缀，再传播异常。非有限精度记录保留相应状态；失败的统计阶段不生成完整聚合，异常传播后不写新的完成标志。强制失败测试证明了这些路径。[修复差异](reviews/P5_failure_retention_fix.diff)

**每次运行使用新的输出目录。** 状态 JSONL 是追加式记录，重复使用旧目录时原有完成标志可能留下；不得把旧标志解释为失败重跑成功。当前理想浅层参考若抛错，其审计 dtype 为 `reference`、L 仍为空，无法从该字段单独定位具体浅层；独立审阅已将其列为非阻塞限制。原 smoke 保存在 `results/smoke_initial`；当前最终 runner 的 smoke 证据在 `results/smoke_final`。

## 5. 运行环境、来源与 SHA256

[environment.json](results/environment.json) 记录 Python 3.12.16、NumPy 2.3.5、mpmath 1.3.0、SciPy 1.17.0、Matplotlib 3.10.8，平台为 Linux x86_64/glibc 2.41。其来源字段分别是 `source_repo_head=81f3c8d28d7e661438ffa62b83ebd1b8d4d88bf8` 和 `source_material_commit=fcf87735d7104f99476d8081290d318a2044ff94`；这些是来源快照标识，不应代替下面的实际执行文件哈希。

| 配置/环境/源文件 | SHA256 |
| --- | --- |
| `configs/pilot.json` | `f78597975aefa909d2da13f3b7da2b3b2de994d33d38b0f12488d2f3bb46e56a` |
| `results/environment.json` | `31a1f1cd2bd68f637f11c2599c0bfb3ae8fd1bdc74b42cd3b3cab0fdb963fa77` |
| `scripts/process_fixture.py` | `382dbe39f8b0e0dc6dfb920e23ae6dc600d0e6c907c73f313cfd9e7683df7f3e` |
| `scripts/ckd_reference.py` | `91a8f9360684205f4bcfcbcf295e6498736f27d9c36c614a4eece66707d23b40` |
| `scripts/metrics.py` | `dba3affc9ab34b0497a508131c50549f8b88f2970449a397a553bd0eee00a416` |
| `scripts/run_pilot.py`，生成主 pilot 时 | `65e5236eb7abd975cd4e90fc4e5b5235f2e19ffda3fdc73c24439bda7d0e3b81` |
| `scripts/run_pilot.py`，保留证据修复后 | `0ded290cf9dac86a5c6eae303c33abd5834a671ee8110ab3964ad386f6b8b329` |
| `tests/test_contracts.py` | `35794b02878df264c96a64068aafe1733e9326ecc516fdca4d635ac85d8c565a` |
| `tests/test_runner.py`，最终 | `76cb6df65b68b57902069eb4919aee43db95c9fd96c0628f8dcedde14d267995` |
| `reviews/P5_independent_review.md` | `e9a09a0f260706e91ad266144193a202ed04ed8932514db60f6022fb88d0d0be` |

最终修复没有改变过程、CKD、指标模块或 runner 的成功路径算术；主 pilot 与最终 runner 的差别已由独立审阅定位为证据保留和新增测试。主 pilot 原始数据的主要哈希如下；完整审阅哈希表见独立审阅文件。

| `results/pilot/` 下的文件 | SHA256 |
| --- | --- |
| `per_timestep.csv.gz` | `3132b3a3d36bdb36dd9c3d7fba05795673313481b60d8636660c46165f2fe83c` |
| `statistics.csv` | `80bc8e0b493fb6294f46d3092bae461e96db501a4387eff48e1a8402b65c9104` |
| `statistics_summary.csv` | `98b0ad8029ea4ac59c7a28e1c4ac4be8a383adb9925aafbbb9560cda3c63a7ba` |
| `statistics_checks.json` | `70d59ae77fe70e2e07241a8e4449c3a374390943be7dda72575dcebb7cbaf6bb` |
| `precision_endpoints.csv` | `7af575449566b723422d7e6a945b8ae68f73a974f5f48dc1ac646c6f639ed73b` |
| `precision_layers.csv` | `6b14fda2635266dbea1885de4b539826e851c0574417754dc2d81af60b603ece` |
| `reference_stability.csv` | `75ff44d20a1aed446a91571bf2f25e7e97a8fc0cecec67f81d63b705a5df13fb` |
| `innovation_streams.json` | `b26f08510a5dde05f960d65580975f3f7d97e28d73a1287c9d86092b45e9ab42` |
| `trajectory_hashes.jsonl` | `0a9f299b340f3b9073025fa0401214c6ac2ef6c0a217e282b8725840185aa5ef` |

## 6. 仅从封存数据重绘

在本目录执行以下命令即可重绘，不调用物理生成器、预测器、多精度递推或训练：

```bash
python scripts/make_figures.py
```

脚本先核对四个输入数据文件的 SHA256，随后生成 `figures/figure_01_state_risk.{png,svg}` 与 `figures/figure_02_precision_depth.{png,svg}`。PNG 采用 180 dpi，SVG 为矢量版，图内使用英文 DejaVu Sans 和可区分的颜色/标记，中文说明在结果稿中。脚本固定 SVG 哈希盐并去除日期元数据；同一记录的运行时可重复产生相同图文件。
