
\[返回首页\](<mention url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f">CKD 研究总纲｜问题树、理论依赖与实验证据</mention>) · \[实现与深度\](<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>) · \[实例身份册\](<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>) · \[状态与勘误\](<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>) · \[实验原始档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>)

本页按“科学主张—实际计算对象—已有证据—仍缺什么”登记实验。<b>当前材料包含可编辑脚本、逐轨迹 CSV、精确有限证书和若干历史 benchmark，不是仅有计划；但这些证据也没有自动组成一篇完成审查的实验章节。</b> 本轮整理只读现有材料，没有运行新实验。历史报告中的 PASS、运行时间、逐位一致均保留其原运行环境与来源，不冒称为本轮重新执行所得。

<table-of-contents />

## EXP-00｜证据边界与冻结版本

| 来源 | 冻结身份 | 本页用途 |
| --- | --- | --- |
| 原始论文源码 | <code>CKD_paper/main</code>，<code>8d0414a544d90751ce9dbe70d647232ca51b187c</code> | 原 Fig.1、Table1 的定义和归档 CSV |
| 私有实验可编辑副本 | <code>research/round-04-scientific-audit</code>，<code>ffa002bc843b2b69de609da060483c0996adb3a9</code> | <code>experiments/round-03/</code> 六个文件 |
| R03 原始回传 | <code>CKD_R03_RESULTS.zip</code>，SHA256 <code>5c472f07dcf5de1f0247435829f90301c9d6b61f0373d1a24f85fbb243ad508e</code> | 实际输出、协议、日志；与仓库可编辑副本区分 |
| R04 权威回传 | <code>CKD_R04_RESULTS v2.zip</code>，SHA256 <code>5bb330dc891f1e263dd9c9c5ce5eb54e44fdd547b919622ebbadf86a79ed260a</code> | 周期判据、PE、预算缺口、Fig12 候选证明与检查 |
| 公开历史实验 | <code>two-lag-ckd-experiments/main</code>，<code>dc72523e19b0a85f292e5c43cf2267b76b0d5bd8</code>，v0.2.0 | Product/KRR/Transformer 归因研究、公开 Fig12 |

公开 v0.2 的 manifest 记录发布日为 2026-08-24，源 snapshot 为 <code>772a1ad9e17ce71f67c6c5fc57ca2bc816bfb746</code>；它不等同于 11 月四轮新理论包。<code>CKD_paper/main</code> 的状态页也不表示全部分支数学结果已经并入正式正文。

本页区分四种证据：<b>归档观测</b>是已有运行的输出；<b>精确有限证书</b>是可逐项复核的等式、矩阵或收缩常数；<b>候选解析证明</b>提供全称论证但仍须数学审核；<b>未来实验</b>尚无相应输出。执行有限个精确检查不等于证明任意输入下的命题。某个具体有限周期的有理矩阵加严格收缩证明，则可以成为该实例的解析证书。

来源：[私有实验 README](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/README.md)、[R03 结果](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/RESULTS.md)、[公开 manifest](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/public_manifest.json)。

## EXP-01｜原 Fig.1：三周期归一化机制与数据恢复

<b>对应实例</b>：\[CASE-LIN3 与 CASE-G-METRIC\](<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>)。原稿图号是 <code>fig:normalization</code>；它不是 R02 的 operator-gap 图，也不是公开仓库编号 Fig12。

参数：$x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$，$p_t=(x_t,x_{t-1})$，$y_t=x_{t+1}$，$T=400$，所有在线参数初值为零。raw 使用欧氏线性核和 $v_t^*=W_{t-1}p_t/\lVert p_t\rVert^2$；source 使用 $v_t^*=W_{t-1}p_t$ 及来源自核归一化；metric control 对 $Rp_t$ 使用 raw 规则，$R^\top R=G_{1/2}$。

<b>已有证据。</b> R03 重建了生成程序，使用标量循环和上三角 Cholesky $R=\operatorname{chol}(G)^{\top}$。<code>fig1_comparison.json</code> 记录六列各 400/400 逐位一致：三个残差列与三个绘图列，总计 2400 个数值。并保存前 24 步有理数交叉核对；raw 在 $t\ge100$ 时距 $9/7$ 的最大偏差约 $1.11\times10^{-15}$，结构式 $4r_{3m+2}+10r_{3m+3}=18$ 的最大浮点偏差约 $7.11\times10^{-15}$。

<b>复现强度。</b> 这是“按文字重建程序后，与归档数据逐位比对成功”。原始生成器本身没有恢复；不得改述为“重跑了原作者原代码”。Cholesky 选择使输出匹配，但匹配并不能唯一证明历史程序内部用了这一实现。逐位一致只属于记录的 Python 3.12.13、NumPy 2.5.3 环境。

<b>读图限制。</b> <code>*_abs_plot=max(abs(residual),1e-15)</code> 的 $10^{-15}$ 是显示底。浮点输出为零也不替代解析零残差结论。图中画的是逐位置固定点预测残差，不是固定层数网络经训练后的测试误差。metric control 仍是线性特征 $Rp$，不能把它标成指数核实验。

<b>可查文件。</b> [脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/reproduce_fig1.py)。\[实验档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>)内 <code>R03/D_experiments/outputs/{normalization.csv,fig1_reproduced.csv,fig1_comparison.json,reproduce_fig1.log}</code>；归档参照为全量包 <code>07_原论文源码_完整/data/normalization.csv</code>。

<b>论文角色。</b> 特定原反例及两条修复路径的机制图。需要与 EXP-03、EXP-06 的同核成功控制相连，才能防止读者误读为“变自核必然失败”。

## EXP-02｜Table1：构造恒等检查已重建，原始逐 prompt 数据未恢复

| 参数 | 实际重建协议 |
| --- | --- |
| 维数与族 | $d=4$；$\tau=0.2,0.4,0.7$；每个值 16 个随机 $Q$ 与初态 |
| 随机源 | <code>default_rng(20260919)</code>；Gaussian $4\times4$ 矩阵做 QR 并校正对角符号 |
| 初态 | Gaussian 8 维向量缩放到单位 $G_\tau$ 能量 |
| 轨道能量 | 前 200 位置 |
| 构造一致性 | 前 12 位置，零预测初值，8 层，$\eta=0.25$ |
| 深度终止 | source-only 指数头，$\eta=1$，12 层，对照三角解 |
| 头 | source-corrected 指数头与 matched-boundary row-softmax 头分别核对 |

五个原始列分别是相对等距偏差、轨道能量漂移、direct/lifted 最大坐标差、两头与同矩阵更新的最大坐标差、深度 $T$ 与固定点的最大坐标差。它们不是 NMSE，也不是跨任务预测性能。

<b>实际已有输出。</b> <code>table1_per_prompt.csv</code> 有 <b>48 行</b>；另有 3 行主表、6 种重建协议变体乘 3 个 $\tau$ 的 ensemble，以及逐格比较 JSON。重建结果如下，列名保留原计算对象：

| $\tau$ | Isometry | Orbit energy | Direct/lifted | Two heads | Depth T |
| --- | --- | --- | --- | --- | --- |
| 0.2 | $4.200666\times10^{-16}$ | $6.294965\times10^{-14}$ | 0 | $1.110223\times10^{-16}$ | $5.176415\times10^{-15}$ |
| 0.4 | $5.780980\times10^{-16}$ | $4.451994\times10^{-14}$ | 0 | $8.326673\times10^{-17}$ | $6.383782\times10^{-16}$ |
| 0.7 | $5.558802\times10^{-16}$ | $4.396483\times10^{-14}$ | 0 | $5.551115\times10^{-17}$ | $7.216450\times10^{-16}$ |

与原始 <code>geometry.csv</code> 比较，<b>4/15 格逐位一致</b>：三个 direct/lifted 零值及 $\tau=.2$ 的 two-head 值。其余 11 格不能称精确复现。原始 CSV 只有聚合最大值，原生成器、原逐 prompt 数据、原 $Q$、RNG 中间态、NumPy/BLAS 版本没有恢复。现在的 48 行来自新重建程序，不能倒称为找回了历史原始数据。

<b>EXP-02-ERR｜须保留的阈值矛盾。</b> R03 <code>PROTOCOL.md</code> 把“同阶一致”定义为相对差不超过 1，<code>RESULTS.md</code> 却称“15/15 同阶”。其中 $\tau=.2$ 的 Depth T：归档 $2.026157\times10^{-15}$，重建 $5.176415\times10^{-15}$，相对差 <b>1.55479</b>，超出该阈值；绝对差仅约 $3.15\times10^{-15}$。当前可接受表述是“差异处于浮点舍入尺度；4/15 逐位，余项非逐位”，不能沿用“15/15 通过”作为未加说明的验收结论。

<b>论文角色。</b> 放附录的代数实现与可复现性检查。它支持共享几何、两头构造在有限实例上实现正确，不证明未知 $Q$ 的学习、分布外泛化或二阶收益。

来源：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/reproduce_table1.py)、[协议](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/PROTOCOL.md)；\[实验档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>) <code>R03/D_experiments/outputs/table1_*</code>。

## EXP-03｜同 affine kernel 的六周期失败—修复已完成

轨迹 $x_{t+1}=x_t-x_{t-1}$，$(x_0,x_1)=(2,1)$，周期 6；核为 $K(p,q)=1+p^\top q$，特征 $\phi=(1,p)\in\mathbb R^3$，$\kappa_t\in\{3,6\}$。raw/source 共用轨迹、标签、核、初始化，只改变来源归一化规则。\[CASE-AFF6\](<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>)保存完整身份。

R03 的六步仿射映射使用 <code>Fraction</code> 精确构造，其线性部分满足 $\lVert M\rVert_\infty=\lVert M\rVert_1=359/972<1$。唯一周期初态为 $(2/5,64/15,-44/15)$，对应 raw 残差 $(-4/5,+4/5,-4/5,+4/5,-4/5,+4/5)$。严格收缩证明把“有限矩阵证书”连接到该实例的渐近周期残差，不只是画图猜极限。

另有 <b>600 行</b> <code>affine_counterexample.csv</code>，逐行含 <code>t,phase,p0,p1,kappa,y,raw_residual,source_residual,raw_exact_prefix</code>。归档浮点结果中 raw 最后六步距 $\pm4/5$ 不超过约 $6.66\times10^{-16}$；source 尾部为浮点零，加权预算和为 2。source 的全称修复依据仍是有条件的残差预算定理，CSV 仅核对此例。

<b>未来工作性质。</b> 这个实验不能再列成“尚未做的 E1”。可补的是把它与三周期 affine 成功控制、左零空间判据和指数核控制统一展示；不是再把相同反例当作新增结果。

<b>版本冲突。</b> R03 RESULTS 边注写“去掉常数特征，同轨迹得到 $\pm2/3$”；R04 T3 的精确 JSON 对同六周期 homogeneous-linear 控制给出 $\pm1$。主线保留 affine 的 $\pm4/5$，linear 控制采用 R04 并标记旧句过时，不把数值拼接。

来源：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/matched_affine_counterexample.py)、\[实验档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>) <code>R03/D_experiments/outputs/affine_counterexample.{csv,json}</code>、\[T3 档案\](<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>) <code>results.json</code>。

## EXP-04｜Fig12：旧公开诊断与新候选证明已连接

公开诊断使用 $T=400$、399 次更新、block size 6，同时报告残差、加权累计预算、观测子空间上的算子误差、block Gram 最小特征值和投影乘积。两条轨迹的终值如下：

| 轨迹 | 累计预算 $B_T$ | 算子误差 $E_T$ | 末残差 | 观测子空间秩 |
| --- | --- | --- | --- | --- |
| persistent coverage | 1.9999999999999996 | 0 | 0 | 2 |
| degenerate coverage | 1.2426860228224292 | 0.48714882446493774 | 0 | 2 |

公开 JSON 的算子指标定义为 $\lVert(W_t-W_*)P_{M_2}\rVert_2$，不能在引用时改名为一般 RKHS 的平方预算缺口。其退化轨迹就是 \[CASE-GAP12\](<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>)：$x_{t+1}=\frac65x_t-\frac15x_{t-1}$，$(x_0,x_1)=(3/10,1)$，source 线性核。

新包不是只有旧图：R02 <code>fig_operator_gap_data.csv</code> 实有 <b>120 行</b>，三列 <code>t,r_abs,E_norm</code>；最后一行归档值为 $r_{120}\approx6.41\times10^{-84}$、$E_{120}\approx0.4871488244649379$。R03 另有 B1 深度/上下文网格；R04 T1C 提供闭式轨迹、满秩、正下界、余弦乘积、$\lambda$ 严格夹逼的候选解析证明和勘误。

<b>证据级别。</b> 公开 $T=400$ 是有限数值诊断；R02 高精度曲线仍是数值；$\lambda>0$ 的数学主张靠候选证明而非显示末位数字。正下界 $364/(545\sqrt2)$ 不是锐的算子范数极限。前两条 pair 已满秩，不表示单遍顺序投影必然恢复系数。

<b>补充方向。</b> 可以冻结最终模型复测早期输入，与当前在线残差并列；可以覆盖更多接近共线的可控轨迹。现有包已有基准个案，不应再登记成“预测—恢复分离未验证”。

来源：[公开摘要](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/residual_operator_summary.json)；\[T1C 档案\](<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention>)；\[来源目录\](<mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>)内 <code>R02/E_paper_integration/figures/fig_operator_gap_data.csv</code>。

## EXP-05｜上下文 × 深度网格：614 行与 117 项精确检查

<code>finite_depth_grid.csv</code> 实有 <b>614 行</b>。原列包括 <code>family,variant,T,ell,fixed_point_pred_error_last,finite_layer_error_inf,prediction_error_last,operator_error,operator_error_fixedpoint,note</code>。这些列已经主动区分固定点、有限层预测和算子对象，应保留原名并给定义，不能揉成一个“error”。

| 子族 | 已有覆盖 | 主要用途 |
| --- | --- | --- |
| B1，原标签 <code>source_exp</code> / <code>source_rowsoftmax</code> | <b>source 线性核</b>；$T=4,8,12,16,24,32$；分别记录各层 | 到固定点与算子恢复分开 |
| A5 常值族 | $T=2,\ldots,14$；整数尺度 $a=1$；117 个精确组合检查 | 二项式误差公式实现核对 |
| AFFINE raw / source | $T=6,12,18,24$；raw $\eta=.25$，source $\eta=1$ | 固定点错时，加深也不能修复目标 |
| D0 companion | 单个随机 $Q$，$\tau=.4$，$T=8,12,16,24$，$\eta=.25$ | 指数头与 row-softmax 分开记录 |
| AFFINE\_DEEP | $T=24$，层数 $1,2,4,\ldots,512$ | 分开暂态与极限偏差 |
| 固定点 sweep | B1 至 $T=256$；AFFINE 至 $T=192$；<code>ell=-1</code> | <code>ell=-1</code> 是固定点标志，不是负层网络 |

B1 的固定点末位误差随 $T$ 降低，而算子误差靠近 $0.487148824$。AFFINE raw 在 $T=24$ 随层数接近自己的固定点，但该固定点预测残差约 $0.796525$；$T$ 加大时接近 $4/5$。A5 <code>a5_exact_check.csv</code> 的 <b>117/117</b> 是有限精确匹配，使用 $a=1$ 的整数尺度；共享几何中的归一化 $a$ 由线性缩放带入公式，族内全称结论仍依赖\[实现页 IMP-06\](<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>)的证明。

<b>原标签的专门说明。</b> B1 脚本虽使用字符串 <code>source_exp</code>，实际矩阵仍为线性核的 $L_{ts}=p_t^\top p_s/\kappa_s$；<code>source_rowsoftmax</code> 实际是再除以行和。名称中的 <code>exp</code> 不能据此改写为“B1 已运行指数核”。该线性核行归一化检查，也不额外给出标准点积 softmax 的 Q/K 构造。D0 才明确计算 $\exp(p_t^\top Gp_s-\lambda_s)$。

<b>两处语义限制。</b> 第一，有限层的 <code>operator_error</code> 是脚本从有限层残差构造 $W^{(\ell)}$ 后计算的定义量，不自动等于在线投影算法在同一时间的算子。第二，档案有时在 D0 的 $\eta=.25$ 讨论旁写“指数头 $\ell\ge T$ 精确”；通用幂零终止必须 $\eta=1$，不能把这一句当作该 D0 参数的实测结论。

R02 Cor2 桥接检查还记录较长前缀下浮点深度迭代可出现大误差；这属于精确幂零与数值稳定性的分离，不证明数学递推发散。若未来把深度曲线放正文，须同时写清步长、矩阵、读出和固定点计算方法。

来源：[脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/finite_depth_grid.py)；\[实验档案\](<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention>) <code>R03/D_experiments/outputs/{finite_depth_grid.csv,finite_depth_grid.json,a5_exact_check.csv}</code>；\[Cor2 档案\](<mention url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">R02 B｜双头实现与Corollary 2：完整材料</mention>)。

## EXP-06｜R04 周期判据与反例检查：已有受控证据

T3 <code>results.json</code> 记录 <b>14/14</b> 检查。其内容包含 300 个精确有限实例（139 个非零残差实例）、闭式残差与精确周期映射固定点对照、60 周期迭代、常自核控制、同轨迹 linear/affine 控制、指数核 $P=3,5$、循环移位、初值、若干常步长和实例级奇异值界。

核心观测不是“自核变得越大失败越重”，而是缩放目标是否进入特征评价值域：

$$
h=D_\kappa y,\qquad h\in\operatorname{ran}(\Phi_P)
\quad\Longleftrightarrow\quad Z^\top h=0,
$$

其中 $Z$ 的列张成 $\ker\Phi_P^\top$。三周期线性例 rank 2、残差 $9/7$；同轨迹 affine 特征 rank 3、残差零；六周期 affine rank 3、残差 $\pm4/5$。严格正定指数核在有限个相异周期点上的控制展示了另一侧边界：<b>周期稳态预测可以正确，即使自核变化</b>。

这已是 E2 的微型验证基础。代码只实现标量输出，指数核控制只含几个有限周期实例；多输出、普遍核类和非周期现象不能借 14 个 PASS 自动得到。周期判据及稳态公式若作为命题引用，仍须检查其证明和与经典循环投影文献的关系。

此外 R04 保存 PE 的有限检查、T1B CE-01 至 CE-05、T1C 检查日志与勘误。每个数值项的强度不同：例如 CE-03 的 $1-e^{-1}$ 是解析投影距离，$\Delta\approx0.7071718$ 来自特征截断数值；CE-04 的正缺口有余弦乘积证明。不可给整包统一贴“数值证明全部成立”。

来源：\[T3 档案\](<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>) <code>T3/{checks.py,checks.log,results.json,counterexamples.json,limitations.md}</code>；\[实例册\](<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>) CASE-EXP-PER、CASE-GAP-CE03、CASE-GAP-CE04；\[状态页\](<mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>)。

## EXP-07｜公开 Product benchmark：独立保留的历史性能支线

公开 v0.2 的研究问题是有限深度 Product CKD 的性能来自跨 lag 特征、product kernel，还是迭代更新规则。它使用四任务、$T=32,d=4$、320 prompts 分 192/64/64、五个优化种子、50/150/300 epochs。修正版验证和报告统一采用 31 个预测位置的末八个位置 <code>[23,31)</code>；KRR 的 beta/ridge 独立验证选择；Transformer 另有按任务选中 Product 深度匹配的计算成本控制。

修正结果的末段 NMSE 点估计如下，越小越好。这些是原正式运行的聚合结果，不是本轮重新测量：

| 任务 | Product CKD | 独立调参同核 KRR | task-depth cost Transformer | 零预测 |
| --- | --- | --- | --- | --- |
| delayed AR(2) | 0.0681831 | 0.0044586 | 0.9654020 | 1.0000000 |
| additive harmonic AR(2) | 0.4318829 | 0.2375282 | 0.1524716 | 0.9898722 |
| Volterra interaction | 0.1872539 | 0.1256369 | 0.4874515 | 1.0000000 |
| noisy stable VAR(2) | 1.0800501 | 1.0855896 | 1.0771186 | 1.0677740 |

统计使用 10000 次 paired bootstrap、100000 次 paired sign-flip，并在每种预注册方法对照的四任务内做 Holm 校正。报告结论为：tuned KRR 在三个确定性任务上优于 Product；noisy VAR(2) 未决。Product 对成本匹配 Transformer 在 delayed/Volterra 赢、additive 输、noisy 未决。不能把点估计差异自动写成统计显著。

v0.2 还已经完成四组扩展，不应重新列为未跑：

| 扩展 | 已有结果与范围 | 不能推出什么 |
| --- | --- | --- |
| kernel combination | 16 个 simplex 候选；分别归一化再混合，与先求和再单次归一化分开；两者在 Product 顶点精确还原 Product | 不是新理论中的 source/row 作用分解；不能称某种组合普遍更优 |
| initialization | specialized tied 架构；exact、全局相对 Frobenius 10% 扰动、Xavier；预算 0/50/150/300，五种子 | 10% 恢复只是局部敏感性；Xavier 有限预算差不能证明不可学习 |
| efficiency | CPU float64 单线程，$T=32,64,128,256$，3 warmups、7 repeats；$T=256$ 每 prompt CKD 快 10.9–26.9 倍 | 不代表硬件无关优势；解析 workspace 与 tracemalloc 不是同一内存域 |
| numerical attribution | same-kernel direct/lifted 差为 0，显式层最大差约 $2.78\times10^{-16}$ | 代数一致不等于更新规则有任务通用优势 |

关键断点：这些 Product/KRR 的核对角近乎常数，beta=.5/1/2 时分别约为 $e,e^2,e^4$。它们没有直接检验新理论的“变自核—raw/source 缩放目标—可实现性”。共享的 Fig12 诊断可以连接新理论；排行榜则保留为历史性能探索与限制，不放在新核心定理下面充当验证。

旧键 <code>flop_matched_transformer</code> 是匹配固定六层 specialized reference，不能当作 task-depth control；<code>full_three_component</code> 是三个分别 row-softmax 后的等权混合，不是一个 sum-kernel softmax。历史 v1 Volterra generator 不可精确再生，当前正式结论采用 v2。公开仓库只有聚合 JSON 和最终图，原始数组、checkpoint、逐种子训练历史、完整日志未公开。

来源：[README](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/README.md)、[修正 benchmark](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/corrected_benchmark_v3.json)、[联合统计](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/extension_analysis_v1.json)、[PROJECT](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/PROJECT.md)。

## EXP-MAP｜七类 claim 与现有证据的映射

| Claim 类别 | 正确指标与对象 | 已有证据 | 当前缺口与推荐论文位置 |
| --- | --- | --- | --- |
| C-01 隐含目标/可实现性 | $h=D_\kappa y$、特征秩、$Z^\top h$、周期残差 | EXP-01、03、06 | 把成功与失败控制共同展示；核心机制图 |
| C-02 source 预算/预测残差 | 更新前 $r_t$、加权平方和、能量账本 | EXP-03、04；相关解析证明 | 保留精确可实现/自核条件；保证后的数值一致性 |
| C-03 direct/lifted/两头实现 | 同输入同矩阵下逐层最大差、BOS 分母 | EXP-02、R02 check\_heads、历史 numerical audit | 无训练保证；附录构造表 |
| C-04 共享几何 | 等距偏差、能量、自核、统一预算常数 | EXP-02；R02 bridge 小例 | 不是跨 Q 泛化性能；结构节与小型附录 |
| C-05 预测与恢复 | 更新前残差和算子范数分别记录；覆盖/投影积 | EXP-04、B1、T1B/T1C | 受限范数与 HS 缺口不可换名；保证边界图 |
| C-06 固定上下文/深度 | 固定点误差、目标预测误差、层数与 T | EXP-05；A5 证明 | 对齐与 row 对角极限未决；正文边界或附录 |
| C-07 实用收益/可学习性 | 预留测试 NMSE、成本、种子与训练预算 | EXP-07 旧历史支线 | 新理论下无系统高维/迁移结果；按论文主张决定是否投入 |

任何新增实验都应先选中一条 claim，再写清它可能支持或否定哪一部分。一个实验可以支持数条命题，同一命题也可能需要解析论证、数值一致性和边界控制三类来源；因此实验页与理论页应双向链接。

## EXP-NEXT｜未来实验：已有基础、能回答什么、不能回答什么

| 科学用途 | 可利用的已有材料 | 如果继续，具体新增内容 | 可回答的问题 |
| --- | --- | --- | --- |
| 定理一致性检查 | Table1、账本、双头、A5 | 跨 $Q$/初态统一保存参数、逐步预算；增加可控维数与数值稳定性记录 | 实现是否满足定理条件与恒等式；不能证明所有输入 |
| 边界/反例 | Fig12、AFFINE、A5、CE04 | 冻结模型复测历史输入；非周期与读出对齐的明确反例 | 哪条更强推论失败；不能泛化成所有模型不可能 |
| 机制识别 | T3 rank/affine/指数核控制 | 统一核×轨迹×归一化设计，记录 rank、可实现性距离、稳态与有限时间 | 错误来自目标不相容、深度不足还是覆盖不足 |
| 迁移/实用性 | 旧 Product 支线 | 仅在保留相应主张时做高维、噪声、多输出、跨分布、二阶信息消融或训练 | 构造以外的实际收益；当前不能承诺结果 |

旧扩稿清单 E0–E5 的正确更新是：E0 已有 Fig1 数据复现和 Table1 重建；E1 已有六周期同核失败—修复；E2 已有 T3 微型 rank/指数核控制；E3 已有双轨迹与 B1 网格；E4 已有共享几何的身份检查；E5 已有 614 行网格。<b>待完成的是按中心 claim 补齐对照、审核语义和论文级组织，不是把这些项目重新标成从未执行。</b>

### 预期交付物，以及结果将怎样进入论文

下表描述下一阶段若执行相应实验，应实际留下的图、表和逐步数据。本次尚未生成这些新增交付物；已有结果优先重新组织，只有缺失的对照才需要补跑。

| 实验族 | 应交付的具体产物 | 结果支持或不支持预期时怎样解释 | 论文地位 |
| --- | --- | --- | --- |
| 定理与实现一致性 | 一张逐项恒等式误差表；固定参数与初态清单；逐步预算账本；直接迭代与双头输出差值数据 | 条件内误差仅在舍入量级，支持实现与公式一致；若明显偏离，先定位边界、索引、精度或实现问题 | 方法与复现附录；不替代全称证明 |
| 恢复与深度边界 | 预测残差和指定算子误差的配对曲线；窗口 Gram 指标；上下文 × 深度热图；原始逐步值和误差口径 | 残差归零而算子平台支持指定轨迹的分离；没有平台不反驳“存在反例”。固定深度误差须区分固定点误差与真实目标预测误差 | 边界主图或附录反例；结论限定在对应设定 |
| 目标失配机制 | 核 × 轨迹 × 归一化对照表；评价矩阵秩、缩放标签到像空间的距离、自核和相位残差；成对机制图 | 相同核与轨迹下的差异可定位目标校正作用；指数核周期成功是重要控制。异常现象应回查条件或提出新的、单独标记的经验问题 | 中心机制证据，直接挂接 CMP/TAR 条目 |
| 定理外迁移与实用性 | 噪声、维数、几何扰动或近似 token 的性能曲线；预定基线与消融表；随机重复的分布和原始结果 | 发现收益才支持相应任务中的经验性主张；没有收益应报告适用边界，不能以理论保证替代。是否做训练或跨分布性能取决于最终主文主张 | 独立经验结果；先建立与当前机制的关系再并入主叙事 |

执行次序建议是：先把现有复现和小例汇成统一证据表，再补机制中缺失的配对控制，然后针对尚未解决的非周期、恢复或深度问题设计辨别性实验。高维和实用性能扩展放在主文要保留相应经验性主张时进行。每份新增图表应能回链到一个稳定 claim，并随附定义、参数、原始数据和可复跑入口。

### 文件可追溯性与最终复查

全量理论包内确有逐轨迹 CSV、逐 prompt 表、结果 JSON、日志和脚本；本次查到 37 个 CSV 条目，其中含原件、副本及台账，不能当作 37 个独立实验。全量包未见 <code>.npy/.npz</code>；这不影响已保留的微型轨迹，但也不能声称旧训练 benchmark 的全部原始数组已恢复。

正式写稿前应复查 EXP-02 阈值冲突、EXP-03 linear 控制版本、EXP-05 步长限定、T1C 更新前/后残差勘误。修订应保留原 CSV 列名、原范数和原对象，在旁说明它们如何映射到正文记号。以“全部 PASS”覆盖已发现的条件差异，会丢失四轮工作最有价值的边界信息。
