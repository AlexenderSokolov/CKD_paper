# 08｜实验与后续研究

← [07｜Attention 实现与深度](../theory/07_realization.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [09｜实例与反例](cases.md) →

[返回首页](../README.md) · [实现与深度](../theory/07_realization.md) · [实例身份册](cases.md) · [状态与勘误](../reference/versions-and-open-questions.md) · [实验原始档案](../provenance/modules/experiments-r03.md)

现有实验围绕三个问题展开：**归一化改变了什么目标，预测误差耗散后还剩下什么，有限深度怎样接近固定点。** 本页先给出每组证据的结果和论文用途；参数、原始数值与复现过程放在展开项中。最后列出下一阶段真正需要补齐的四组产物。

本页整理已有运行和证明材料。本轮未运行新实验；PASS、运行时间与逐位一致均按原报告的环境和范围引用。


## EXP-00｜怎样使用这份实验记录

读主线可依次看 EXP-01/03/06 的目标机制、EXP-04 的预测与恢复、EXP-05 的深度资源；EXP-02 提供构造核验，EXP-07 保留历史性能研究。每组结果都回链到一个稳定实例或理论主张。


<a name="page-detail-01"></a>

<details>
<summary>证据类型、冻结版本与原始数据范围</summary>


**归档观测**记录已有运行；**精确有限证书**给出可逐项复核的等式、矩阵或收缩常数；**候选解析证明**给出待数学审核的全称论证；**未来实验**列出尚待产生的输出。有限检查的效力限于所查实例；有理周期矩阵与严格收缩论证合用时，可以证明该具体实例的渐近结论。

| 来源 | 冻结身份 | 用途 |
|---|---|---|
| 原始论文源码 | `CKD_paper/main`，`8d0414a544d90751ce9dbe70d647232ca51b187c` | 原 Fig.1、Table1 的定义与归档 CSV |
| 私有实验可编辑副本 | `research/round-04-scientific-audit`，`ffa002bc843b2b69de609da060483c0996adb3a9` | `experiments/round-03/` 六个文件 |
| R03 原始回传 | `CKD_R03_RESULTS.zip`，SHA256 `5c472f07dcf5de1f0247435829f90301c9d6b61f0373d1a24f85fbb243ad508e` | 实际输出、协议与日志；对应仓库可编辑副本 |
| R04 权威回传 | `CKD_R04_RESULTS v2.zip`，SHA256 `5bb330dc891f1e263dd9c9c5ce5eb54e44fdd547b919622ebbadf86a79ed260a` | 周期判据、PE、预算缺口、Fig12 候选证明与检查 |
| 公开历史实验 | `two-lag-ckd-experiments/main`，`dc72523e19b0a85f292e5c43cf2267b76b0d5bd8`，v0.2.0 | Product/KRR/Transformer 归因研究与公开 Fig12 |

公开 v0.2 manifest 的发布日为 2026-08-24，源 snapshot 为 `772a1ad9e17ce71f67c6c5fc57ca2bc816bfb746`；11 月四轮理论包另行登记。作者稿 `main` 与分支研究结果的采纳状态见[状态页](../reference/versions-and-open-questions.md)。

全量包保留逐轨迹 CSV、逐 prompt 表、结果 JSON、日志和脚本。共查到 **37 个 CSV 条目**，含原件、副本及台账；实验数量按下文独立协议计算。包内未见 `.npy/.npz`。旧训练 benchmark 的数据缺口另记于 EXP-07。

来源：[私有实验 README](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/README.md)、[R03 结果](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/RESULTS.md)、[公开 manifest](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/public_manifest.json)。


</details>


## EXP-01｜Fig.1：同一三周期上的目标校正与几何校正

**问题。** 原三周期反例中，source 归一化与共享度量怎样改变预测残差？

**结果。** 重建程序与归档图的 **2400 个数值逐位一致**。raw 残差趋向 $9/7$；source 与线性 metric control 展示两条修复路径。这里观察的是逐位置固定点预测残差。

**用途。** 作为原反例的机制图，接[CASE-LIN3、CASE-G-METRIC](cases.md)。与 EXP-03/06 的成功和失败控制并列后，可以看清目标可实现性在其中的作用。


<a name="page-detail-02"></a>

<details>
<summary>参数、2400 个数值的比对与读图口径</summary>


原稿标签为 `fig:normalization`；Fig12 与 R02 operator-gap 图另见 EXP-04。轨迹为 $x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$，$p_t=(x_t,x_{t-1})$，$y_t=x_{t+1}$，$T=400$，在线参数初值均为零。

raw 用欧氏线性核，$v_t^*=W_{t-1}p_t/\lVert p_t\rVert^2$；source 用 $v_t^*=W_{t-1}p_t$ 及来源自核归一化；metric control 对 $Rp_t$ 使用 raw 规则，$R^\top R=G_{1/2}$。metric 是线性特征变换。

R03 按文字协议重建生成程序，采用标量循环与上三角 Cholesky $R=\operatorname{chol}(G)^\top$。`fig1_comparison.json` 记录三个残差列、三个绘图列，各 **400/400** 逐位相同；另存前 **24 步**有理数交叉核对。raw 在 $t\ge100$ 时距 $9/7$ 的最大偏差约 $1.11\times10^{-15}$，结构式

$$
4r_{3m+2}+10r_{3m+3}=18
$$

的最大浮点偏差约 $7.11\times10^{-15}$。

复现身份是“按文字重建，再与归档数据比较”。原始生成器尚未恢复；匹配的 Cholesky 实现提供一个可复现实现，历史程序内部的具体实现仍未知。逐位一致对应 Python **3.12.13**、NumPy **2.5.3**。

绘图列为 `*_abs_plot=max(abs(residual),1e-15)`，$10^{-15}$ 是显示底。图中的零值按浮点输出理解；解析极限见相应证明。图的指标是固定点残差，固定层数网络的训练测试误差另需定义与测量。

文件：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/reproduce_fig1.py)；[实验档案](../provenance/modules/experiments-r03.md) `R03/D_experiments/outputs/{normalization.csv,fig1_reproduced.csv,fig1_comparison.json,reproduce_fig1.log}`；归档参照为 `07_原论文源码_完整/data/normalization.csv`。


</details>


## EXP-02｜Table1：48 个 prompt 的几何与实现恒等检查

**问题。** 共享几何、direct/lifted 表达、双头构造与深度终止，在同一套参数中是否实现一致？

**结果。** 重建留下 **48 行逐 prompt 数据**、3 行主表与协议变体。对原聚合表，**4/15 格逐位一致**，其余差异处于浮点舍入尺度。原始逐 prompt 数据与生成环境尚未恢复。

**用途。** 作为方法与复现附录的构造检查，连接共享几何和精确 attention 实现。五列均衡量代数或数值一致性；预测性能与未知 $Q$ 的学习需要相应测试协议。


<a name="page-detail-03"></a>

<details>
<summary>重建协议、完整数值表与数据缺口</summary>


| 参数 | 实际重建协议 |
|---|---|
| 维数与族 | $d=4$；$\tau=0.2,0.4,0.7$；每值 16 个随机 $Q$ 与初态 |
| 随机源 | `default_rng(20260919)`；Gaussian $4\times4$ 矩阵做 QR 并校正对角符号 |
| 初态 | Gaussian 8 维向量缩放到单位 $G_\tau$ 能量 |
| 轨道能量 | 前 200 位置 |
| 构造一致性 | 前 12 位置、零预测初值、8 层、$\eta=0.25$ |
| 深度终止 | source-only 指数头、$\eta=1$、12 层，对照三角解 |
| 头 | source-corrected 指数头与 matched-boundary row-softmax 头分别核对 |

五列依次为相对等距偏差、轨道能量漂移、direct/lifted 最大坐标差、两头与同矩阵更新的最大坐标差、深度 $T$ 与固定点的最大坐标差。

| $\tau$ | Isometry | Orbit energy | Direct/lifted | Two heads | Depth T |
|---|---:|---:|---:|---:|---:|
| 0.2 | $4.200666\times10^{-16}$ | $6.294965\times10^{-14}$ | 0 | $1.110223\times10^{-16}$ | $5.176415\times10^{-15}$ |
| 0.4 | $5.780980\times10^{-16}$ | $4.451994\times10^{-14}$ | 0 | $8.326673\times10^{-17}$ | $6.383782\times10^{-16}$ |
| 0.7 | $5.558802\times10^{-16}$ | $4.396483\times10^{-14}$ | 0 | $5.551115\times10^{-17}$ | $7.216450\times10^{-16}$ |

输出包括 `table1_per_prompt.csv` 的 **48 行**、**3 行**主表、**6 种**重建协议变体乘 **3 个** $\tau$ 的 ensemble，以及逐格比较 JSON。4 个逐位匹配单元为三个 direct/lifted 零值与 $\tau=.2$ 的 two-head 值；另外 **11 格**为非逐位结果。

原 `geometry.csv` 只有聚合最大值；原生成器、原逐 prompt 数据、原 $Q$、RNG 中间态和 NumPy/BLAS 版本均缺失。现有 48 行的来源是本次重建程序。原报告的同阶阈值冲突保存在页末 EXP-02-ERR。

来源：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/reproduce_table1.py)、[协议](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/PROTOCOL.md)；[实验档案](../provenance/modules/experiments-r03.md) `R03/D_experiments/outputs/table1_*`。


</details>


## EXP-03｜六周期 affine：同核下的 raw 失败与 source 修复

**问题。** 固定轨迹、标签、核与初始化，仅改变来源归一化，预测会怎样变化？

**结果。** [CASE-AFF6](cases.md) 的 raw 周期残差为交替的 $\pm4/5$；source 残差趋零。六步有理矩阵的严格收缩给出渐近证书，另有 **600 行**轨迹数据与之核对，source 归档加权预算为 **2**。

**用途。** 这是已完成的同核机制对照。下一步将其与三周期 affine 成功例、左零空间判据及指数核控制放入同一张机制图。


<a name="page-detail-04"></a>

<details>
<summary>六步精确证书与 600 行数据</summary>


轨迹为 $x_{t+1}=x_t-x_{t-1}$，$(x_0,x_1)=(2,1)$，周期 6。核 $K(p,q)=1+p^\top q$，特征 $\phi=(1,p)\in\mathbb R^3$，$\kappa_t\in\{3,6\}$。raw/source 共用以上身份与零初值。

R03 用 `Fraction` 构造六步仿射映射，其线性部分满足

$$
\lVert M\rVert_\infty=\lVert M\rVert_1=\frac{359}{972}<1.
$$

唯一周期初态为 $(2/5,64/15,-44/15)$，逐相残差为 $(-4/5,+4/5,-4/5,+4/5,-4/5,+4/5)$。完整 $M,c$ 与代入计算收在[CASE-AFF6](cases.md)。

`affine_counterexample.csv` 的 **600 行**保留 `t,phase,p0,p1,kappa,y,raw_residual,source_residual,raw_exact_prefix`。raw 最后六步距 $\pm4/5$ 的最大偏差约 $6.66\times10^{-16}$；source 尾部为浮点零，加权预算和为 2。source 的一般保证由残差预算定理提供，这份 CSV 核对此例。

来源：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/matched_affine_counterexample.py)、[实验档案](../provenance/modules/experiments-r03.md) `R03/D_experiments/outputs/affine_counterexample.{csv,json}`、[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `results.json`。同轨迹 homogeneous-linear 变体采用 R04 的 $\pm1$，版本沿革见页末。


</details>


## EXP-04｜Fig12：预测残差消失，算子误差保留

**问题。** source 的预算保证消耗了多少误差？数据已经满秩时，单遍投影还会留下什么？

**结果。** [CASE-GAP12](cases.md) 的更新前残差趋零，算子范数趋向约 **0.4871488244649379**。已有公开 400 位置诊断、R02 的 **120 行**高精度曲线、R03 深度网格，以及 R04 T1C 的候选解析证明与严格夹逼。

**用途。** 将预测残差与算子误差并排展示，连接预算定理后的恢复条件。下一轮可冻结最终模型，复测早期输入，并扩充接近共线的可控轨迹。


<a name="page-detail-05"></a>

<details>
<summary>公开双轨迹终值、指标定义与解析接口</summary>


公开协议使用 $T=400$、**399 次**更新、block size **6**，记录残差、加权累计预算、观测子空间算子误差、block Gram 最小特征值及投影乘积。

| 轨迹 | 累计预算 $B_T$ | 算子误差 $E_T$ | 末残差 | 观测子空间秩 |
|---|---:|---:|---:|---:|
| persistent coverage | 1.9999999999999996 | 0 | 0 | 2 |
| degenerate coverage | 1.2426860228224292 | 0.48714882446493774 | 0 | 2 |

JSON 中的算子指标为 $\lVert(W_t-W_*)P_{M_2}\rVert_2$。退化轨迹为 $x_{t+1}=\frac65x_t-\frac15x_{t-1}$，$(x_0,x_1)=(3/10,1)$，使用 source 线性核。该范数与一般 RKHS 的平方预算缺口分别记号化。

R02 `fig_operator_gap_data.csv` 的 **120 行**含 `t,r_abs,E_norm`，末行 $r_{120}\approx6.41\times10^{-84}$、$E_{120}\approx0.4871488244649379$。R03 的 B1 进一步记录深度/上下文网格。R04 T1C 给出闭式轨迹、前两条 pair 满秩、正下界、余弦乘积和 $\lambda$ 夹逼的候选证明。

数值曲线定位现象；$\lambda>0$ 的数学依据是候选解析证明。$364/(545\sqrt2)$ 是有效的非锐范数下界。数据满秩描述可辨识性，单遍顺序投影的恢复由其投影积决定。

来源：[公开摘要](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/residual_operator_summary.json)；[T1C 档案](../provenance/modules/operator-depth-r04.md)；[来源目录](../provenance/README.md) `R02/E_paper_integration/figures/fig_operator_gap_data.csv`。


</details>


## EXP-05｜上下文与深度：614 行网格、117 项精确核对

**问题。** 增加层数解决了哪一层误差：到固定点的误差、对真实目标的预测误差，还是算子误差？

**结果。** **614 行**网格分别记录这三类对象。B1 的末位固定点预测改善时，算子误差仍接近 $0.487148824$；AFFINE raw 加深后趋于自己的非零残差固定点；A5 的 **117/117** 项精确检查与二项式公式匹配。

**用途。** 形成上下文 × 深度资源图，连接[IMP-04/06](../theory/07_realization.md)。A5 的全族结论来自组合证明，网格提供实现核对。


<a name="page-detail-06"></a>

<details>
<summary>覆盖范围、CSV 列定义与步长条件</summary>


`finite_depth_grid.csv` 保留原列 `family,variant,T,ell,fixed_point_pred_error_last,finite_layer_error_inf,prediction_error_last,operator_error,operator_error_fixedpoint,note`：依次登记族与变体、上下文/层数、固定点末位预测误差、有限层到固定点的最大误差、有限层末位预测误差，以及各自定义的算子误差。

| 子族 | 已有覆盖 | 用途 |
|---|---|---|
| B1，标签 `source_exp` / `source_rowsoftmax` | **source 线性核**；$T=4,8,12,16,24,32$，分别记录各层 | 比较到固定点与算子恢复 |
| A5 常值族 | $T=2,\ldots,14$；整数尺度 $a=1$；117 个精确组合检查 | 核对二项式误差公式 |
| AFFINE raw / source | $T=6,12,18,24$；raw $\eta=.25$，source $\eta=1$ | 观察固定点目标偏差 |
| D0 companion | 单个随机 $Q$，$\tau=.4$；$T=8,12,16,24$，$\eta=.25$ | 分别记录指数头与 row-softmax |
| AFFINE_DEEP | $T=24$；层数 $1,2,4,\ldots,512$ | 比较暂态与极限偏差 |
| 固定点 sweep | B1 至 $T=256$；AFFINE 至 $T=192$；`ell=-1` | `ell=-1` 专用于固定点记录 |

AFFINE raw 在 $T=24$ 的固定点预测残差约 **0.796525**，更长前缀趋近 $4/5$。A5 `a5_exact_check.csv` 使用 $a=1$；共享几何中的归一化 $a$ 通过线性缩放进入同一公式。

**核身份。** B1 的实际矩阵为线性核 $L_{ts}=p_t^\top p_s/\kappa_s$；`source_rowsoftmax` 再除以行和。文件名中的 `source_exp` 是历史标签，该项的计算对象始终是线性核行归一化。标准点积 softmax 的 Q/K 构造另见实现证明。D0 才明确计算 $\exp(p_t^\top Gp_s-\lambda_s)$。

有限层 `operator_error` 由脚本从有限层残差构造的 $W^{(\ell)}$ 计算，引用时保留这一定义。在线投影第 $t$ 步的算子是另一对象。source 的通用幂零终止条件为 $A=L,\eta=1$；D0 本网格的步长是 $.25$。

R02 Cor2 桥接检查记录较长前缀下浮点深度迭代可能出现大误差。这一记录用于分析数值稳定性；精确算术下的幂零结论按其证明引用。正文深度图应同时标明步长、矩阵、读出和固定点求解方法。

来源：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/finite_depth_grid.py)；[实验档案](../provenance/modules/experiments-r03.md) `R03/D_experiments/outputs/{finite_depth_grid.csv,finite_depth_grid.json,a5_exact_check.csv}`；[Cor2 档案](../provenance/modules/attention-realization-r02.md)。


</details>


## EXP-06｜周期判据：用可实现性解释成功与失败

**问题。** 哪个量区分 raw 周期稳态的零残差与非零残差？

**结果。** R04 T3 的 **14/14** 项检查把残差与缩放目标的可实现性对应起来：

$$
h=D_\kappa y,\qquad h\in\operatorname{ran}(\Phi_P)
\quad\Longleftrightarrow\quad Z^\top h=0,
$$

其中 $Z$ 的列张成 $\ker\Phi_P^\top$。三周期线性特征 rank 2，残差 $9/7$；同轨迹 affine 特征 rank 3，残差零；六周期 affine 特征 rank 3，残差 $\pm4/5$。相异有限周期点上的严格正定指数核提供了自核变化而周期预测成功的控制。

**用途。** 作为中心机制图的微型验证基础，与周期判据及稳态残差公式共同阅读。


<a name="page-detail-07"></a>

<details>
<summary>14 项检查的范围与不同证据强度</summary>


T3 检查含 **300 个**精确有限实例，其中 **139 个**具有非零残差；还核对闭式残差与精确周期映射固定点、**60 周期**迭代、常自核控制、同轨迹 linear/affine 控制、指数核 $P=3,5$、循环移位、初值、若干常步长以及实例级奇异值界。

代码覆盖标量输出；指数核控制覆盖几个有限周期实例。多输出、一般核类与非周期问题按其各自条件研究。周期判据和稳态公式的论文地位还需逐条数学审核及经典循环投影文献比较，见[状态页](../reference/versions-and-open-questions.md)。

R04 另存 PE 有限检查、T1B **CE-01 至 CE-05**、T1C 检查日志及勘误。例如 CE-03 的 $1-e^{-1}$ 是解析投影距离，$\Delta\approx0.7071718$ 是特征截断数值；CE-04 的正缺口则有余弦乘积证明。各项按自己的证据类型引用。

来源：[T3 档案](../provenance/modules/periodic-compatibility-r04.md) `T3/{checks.py,checks.log,results.json,counterexamples.json,limitations.md}`；[实例册](cases.md) CASE-EXP-PER、CASE-GAP-CE03、CASE-GAP-CE04。


</details>


## EXP-07｜Product benchmark：保留历史性能与归因结果

**问题。** 有限深度 Product CKD 的性能来自跨 lag 特征、product kernel，还是迭代更新规则？

**结果。** 公开 v0.2 报告中，独立调参的同核 KRR 在三个确定性任务上优于 Product；noisy VAR(2) 未决。Product 对按任务深度匹配成本的 Transformer，在 delayed/Volterra 上胜出、additive 上落后、noisy 上未决。

**用途。** 这组结果保留为历史性能研究。其 Product/KRR 核对角近乎常数，因而新理论中的变自核、缩放目标与可实现性机制由 EXP-01/03/06 承担验证；共享的 Fig12 诊断则连接恢复问题。


<a name="page-detail-08"></a>

<details>
<summary>任务协议、NMSE 数值与统计结论</summary>


协议为四任务、$T=32,d=4$、**320 prompts** 按 **192/64/64** 划分、**五个**优化种子、**50/150/300 epochs**。修正版验证和报告统一使用 31 个预测位置的末八位 `[23,31)`；KRR 的 beta/ridge 独立验证选择；Transformer 增加按任务选中 Product 深度匹配的计算成本控制。

末段 NMSE 点估计越小越好，以下均来自原正式运行：

| 任务 | Product CKD | 独立调参同核 KRR | task-depth cost Transformer | 零预测 |
|---|---:|---:|---:|---:|
| delayed AR(2) | 0.0681831 | 0.0044586 | 0.9654020 | 1.0000000 |
| additive harmonic AR(2) | 0.4318829 | 0.2375282 | 0.1524716 | 0.9898722 |
| Volterra interaction | 0.1872539 | 0.1256369 | 0.4874515 | 1.0000000 |
| noisy stable VAR(2) | 1.0800501 | 1.0855896 | 1.0771186 | 1.0677740 |

统计采用 **10000 次** paired bootstrap、**100000 次** paired sign-flip，在每种预注册方法对照的四任务内做 Holm 校正。正文的胜负与未决按统计报告引用；表中单独列的是点估计。

beta=.5/1/2 时，Product/KRR 的核对角分别约为 $e,e^2,e^4$。公开仓库现有聚合 JSON 与最终图；原始数组、checkpoint、逐种子训练历史及完整日志尚未公开。

来源：[README](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/README.md)、[修正 benchmark](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/corrected_benchmark_v3.json)、[联合统计](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/extension_analysis_v1.json)、[PROJECT](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/PROJECT.md)。


</details>



<a name="page-detail-09"></a>

<details>
<summary>已经完成的四组扩展及其适用范围</summary>


| 扩展 | 结果 | 适用范围 |
|---|---|---|
| kernel combination | **16 个** simplex 候选；分别归一化再混合、先求和再单次归一化分别计算；两者在 Product 顶点精确还原 Product | 比较这两类组合协议；source/row 机制由另一组对照研究 |
| initialization | specialized tied 架构；exact、全局相对 Frobenius **10%** 扰动、Xavier；预算 **0/50/150/300**、五种子 | 10% 扰动测局部敏感性；Xavier 结论限于给定训练预算 |
| efficiency | CPU float64 单线程，$T=32,64,128,256$；**3 warmups、7 repeats**；$T=256$ 每 prompt CKD 快 **10.9–26.9 倍** | 速度按该硬件与协议引用；解析 workspace 和 tracemalloc 分属不同内存口径 |
| numerical attribution | same-kernel direct/lifted 差为 **0**，显式层最大差约 $2.78\times10^{-16}$ | 核对代数实现一致性；任务收益由性能对照衡量 |


</details>


## EXP-MAP｜现有证据怎样进入论文

中心机制、正面保证、恢复边界与实现核验各有对应证据。下表保留七类 claim 的完整映射，便于写稿时逐项定位。


<a name="page-detail-10"></a>

<details>
<summary>七类 claim、指标、证据与论文位置</summary>


| Claim | 指标与现有证据 | 论文位置与待补内容 |
|---|---|---|
| C-01 隐含目标/可实现性 | $h=D_\kappa y$、特征秩、$Z^\top h$、周期残差；EXP-01、03、06 | 核心机制图；共同展示成功与失败控制 |
| C-02 source 预算/预测残差 | 更新前 $r_t$、加权平方和与能量账本；EXP-03、04 及解析证明 | 保证后的数值一致性；随结论写明精确可实现与自核条件 |
| C-03 direct/lifted/双头实现 | 同输入同矩阵下逐层最大差、BOS 分母；EXP-02、R02 check_heads、历史 numerical audit | 附录构造表；训练保证另需研究 |
| C-04 共享几何 | 等距偏差、能量、自核、统一预算常数；EXP-02、R02 bridge 小例 | 结构节及小型附录；跨 $Q$ 泛化性能另设测试 |
| C-05 预测与恢复 | 更新前残差、指定算子范数、覆盖/投影积；EXP-04、B1、T1B/T1C | 保证边界图；受限范数与 HS 缺口分别定义 |
| C-06 固定上下文/深度 | 固定点误差、目标预测误差、层数与 $T$；EXP-05、A5 证明 | 正文边界或附录；读出对齐与 row 对角极限仍待定 |
| C-07 实用收益/可学习性 | 预留测试 NMSE、成本、种子、训练预算；EXP-07 历史支线 | 新理论下尚缺系统高维/迁移结果；按最终主张决定投入 |

每份新增图表应回链到稳定 claim，并附定义、参数、原始数据和复跑入口。同一命题可同时使用解析论证、数值一致性与边界控制。


</details>


## EXP-NEXT｜下一阶段的四组具体产物

下一轮先把已有复现与小例汇成统一证据表，再补目标机制的配对控制；恢复、非周期和读出问题用能区分候选解释的实验处理。高维与实用性能扩展随最终主文主张安排。以下四组是新增交付计划，当前已有结果优先复用。


<a name="page-detail-11"></a>

<details>
<summary>1 · 定理与实现一致性：恒等式表、参数清单与逐步账本</summary>


**已有基础：** Table1、预算账本、双头检查、A5。跨 $Q$/初态统一保存参数，补可控维数与数值稳定性记录。

**具体产物：** 一张逐项恒等式误差表；固定参数与初态清单；逐步预算账本；直接迭代与双头输出差值数据。

**解释：** 条件内仅有舍入量级误差，说明实现与公式一致；明显偏离时，检查边界、索引、精度和实现。有限实例的核验与全称证明各自承担相应结论。

**论文地位：** 方法与复现附录。


</details>



<a name="page-detail-12"></a>

<details>
<summary>2 · 恢复与深度边界：配对曲线、Gram 指标与深度热图</summary>


**已有基础：** Fig12、AFFINE、A5、CE04。补冻结模型对历史输入的复测，以及非周期、读出对齐的明确实例。

**具体产物：** 预测残差和指定算子误差的配对曲线；窗口 Gram 指标；上下文 × 深度热图；原始逐步值及误差口径。

**解释：** 残差消失而算子出现平台，支持该轨迹上的预测/恢复分离；无平台描述当前轨迹的恢复行为，存在性反例仍由其具体实例成立。固定深度图同时列固定点误差与真实目标预测误差。

**论文地位：** 边界主图或附录反例，结论随设定引用。


</details>



<a name="page-detail-13"></a>

<details>
<summary>3 · 目标失配机制：核 × 轨迹 × 归一化的成对对照</summary>


**已有基础：** T3 的 rank、affine 与指数核控制。统一设计并记录可实现性距离、稳态及有限时间表现。

**具体产物：** 核 × 轨迹 × 归一化对照表；评价矩阵秩、缩放标签到像空间的距离、自核和相位残差；成对机制图。

**解释：** 同核同轨迹下的差异定位目标校正作用，指数核周期成功提供正面控制。对异常现象先核对条件，再作为单独标记的经验问题研究；有限层与覆盖指标帮助区分目标失配、深度不足和覆盖不足。

**论文地位：** 中心机制证据，直接挂接 CMP/TAR 条目。


</details>



<a name="page-detail-14"></a>

<details>
<summary>4 · 定理外迁移与实用性：扰动曲线、基线消融与随机重复</summary>


**已有基础：** Product 历史支线。若主文保留实用性主张，再扩展高维、噪声、多输出、跨分布、二阶信息消融或训练。

**具体产物：** 噪声、维数、几何扰动或近似 token 的性能曲线；预定基线与消融表；随机重复的分布与原始结果。

**解释：** 收益支持对应任务中的经验性主张；收益不足时报告适用边界。训练和跨分布性能由这些实测协议回答。

**论文地位：** 独立经验结果，明确与当前机制的关系后并入主叙事。


</details>


## 版本沿革与勘误


<a name="page-detail-15"></a>

<details>
<summary>历史口径的修正、完成状态与引用规则</summary>


以下记录保留原说法及当前采用值，并统一回链[状态与勘误](../reference/versions-and-open-questions.md)。

**EXP-02-ERR · Table1 阈值。** R03 `PROTOCOL.md` 定义“同阶一致”为相对差不超过 1，`RESULTS.md` 写“15/15 同阶”。其中 $\tau=.2$ 的 Depth T，归档 $2.026157\times10^{-15}$、重建 $5.176415\times10^{-15}$，相对差 **1.55479** 超出阈值；绝对差约 $3.15\times10^{-15}$。采用口径为“4/15 逐位，余项非逐位，差异处于浮点舍入尺度”。

**EXP-03 · homogeneous-linear 控制。** R03 RESULTS 边注的同六周期“$\pm2/3$”被 R04 T3 精确 JSON 的 **$\pm1$** 替代；affine 主例仍为 **$\pm4/5$**。

**EXP-05 · 步长。** 档案曾在 D0 的 $\eta=.25$ 讨论旁写“指数头 $\ell\ge T$ 精确”。通用 source 幂零结论采用 $\eta=1$，D0 的实际参数按网格原列保留。

**EXP-07 · 历史键与生成器。** `flop_matched_transformer` 匹配固定六层 specialized reference；当前 task-depth control 按各任务选中深度匹配。`full_three_component` 是三个分别 row-softmax 后的等权混合；sum-kernel softmax 另列。历史 v1 Volterra generator 无法精确再生，正式结论采用 **v2**。

**旧 E0–E5 清单的完成状态。** E0 已有 Fig1 数据复现与 Table1 重建；E1 已有六周期同核失败/修复；E2 已有 T3 微型 rank/指数核控制；E3 已有双轨迹与 B1 网格；E4 已有共享几何身份检查；E5 已有 **614 行**网格。下一步是补齐中心 claim 所需对照、审核语义并组织成论文证据。

正式引用保留原 CSV 列名、原范数与计算对象，并给出正文记号映射。预测一致性使用 T1C 修正后的**更新前残差**；更新后插值恒等式登记为代数恒等式。数学审签与论文采纳状态以[状态页](../reference/versions-and-open-questions.md)为准。


</details>

---

← [07｜Attention 实现与深度](../theory/07_realization.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [09｜实例与反例](cases.md) →
