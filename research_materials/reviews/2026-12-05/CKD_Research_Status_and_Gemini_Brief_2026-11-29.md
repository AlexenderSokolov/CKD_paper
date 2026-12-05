# CKD：研究现状、关键缺口与 Gemini 研究交接

**日期：2026-11-29｜项目：ICML-transformer / CKD_paper｜阅读对象：作者及协助研究的 Gemini**

## 1. 当前最值得推进的判断

因果核下降（CKD）可以先理解为：在每条轨迹上，按已经揭晓的历史不断修正一个临时预测器。这项研究已经建立了一条清楚的解释链：归一化决定它究竟拟合什么目标；历史输入的方向与访问顺序决定它能恢复多少规律；有限层数和有限精度决定 Attention 实现能否兑现这个算法。现在需要把这三环接牢，并检验普通训练网络与这条链的关系。单个预测分数无法同时回答这些问题。

现有结果足以支持：指定 CKD 固定点具有明确的投影算法解释；source 校正可以改变目标失配；同一几何能覆盖一个非平凡二阶系统族；预测很准与恢复完整算子可以分离；指定 Attention 构造在精确代数上可执行 CKD。普通 Transformer 已表现出较好的短前缀预测，但其是否学到了同一更新规则、怎样获得可靠的长度外推，仍需独立证据。[原稿结果][P03] [实验总览][E00]

**首先应完成版本整合，再选择三个有边界的研究工作包。** 原稿、后续理论笔记、最新实验与本轮建议的状态不同：

| 证据状态 | 本文如何使用 |
|---|---|
| 原稿已有定理与构造 | 包括一般来源权重的目标解释、source 预测预算、共享几何与 Attention 构造；引用原稿及适用条件 |
| 后补完整证明，待作者审阅并入稿 | 包括一般恢复判据 REC-07、强化窗口反向界 REC-10；本文附录保留证明摘要 |
| 正式实验与解析核对 | 支持被测系统、有限前缀、实现和精度；不替代全称定理 |
| 本轮候选推导 | 连续归一化族、若干定义澄清与尺度包装；邀请 Gemini 先独立审计，再决定是否采纳 |
| 待做实验与研究提案 | 冻结诊断、新训练和新盲测均未执行；预期收益不作为结果 |

代码和实验固定在分支 **experiment/route-a-local-20261128**、提交 **68dfcbe609d47c9437132970b9fb252772a807f4**；原稿历史参照为 **8d0414a544d90751ce9dbe70d647232ca51b187c**。尤其要注意：**最新实验提交中的 GitHub 理论综述仍旧于 Notion 2026-11-28 的补证**。仓库仍写“条件性”或“必要方向待补”的 REC-07/REC-10，已有更新正文；下一步是核对、审阅和同步，不能重新列成从零待证任务。[仓库恢复综述][P06] [Notion 恢复章][N06] [当前版本记录][NV]

本轮工作是资料、公式与证据核对及研究设计，没有运行新的训练或实验。

## 2. 原来的“四层恢复”怎样落到可检验对象

先用一个**解释例**说明区别：若观察到的输入总满足 \(a=b\)，规律 \(y=2a-b\) 与 \(y=0.5a+0.5b\) 都输出 \(a\)。这条轨迹上的预测无法区分二者；换到直线之外就能区分。R1 的实际证据更强：早期历史已经足够辨识真实参数，批量 OLS 能恢复，单遍顺序投影仍可能留下算子误差。

本文沿用原讨论的四层含义，以精确 source 在线表示为数学落点。L4 是定量恢复速度，**不是把物理参数辨识另外命名为第四层**。

| 层次 | 人话含义 | 已有理论与实验的对应 |
|---|---|---|
| L1 沿轨迹预测 | 自然到来的下一道题越来越准 | 原稿 source 预算加自核上界给一致性；R1 展示低自然续步误差 |
| L2 历史特征空间恢复 | 冻结模型后，对整条轨迹可见空间中的所有方向整体趋准 | 周期恢复、REC-07 给条件；R1 的满秩例说明 L1 不推出 L2 |
| L3 指定完整算子恢复 | 连未被轨迹约束的部分也恢复为预先指定的目标算子 | 还需消除不可见部分；秩一控制展示静态不可识别 |
| L4 定量恢复 | 在声明的空间、目标和量词下，给出例如几何收敛率 | 周期收缩及有限窗口持续激励（PE：每个窗口持续覆盖所需方向）已有率；噪声、漂移和浮点鲁棒性仍须另证 |

严格定义见附录 A、B。有界查询下，完整目标的 L4 可推出 L3、L2、L1；查询范数无上界时，算子误差趋零也未必压住自然查询误差。L2 的“历史空间”须说明是整条轨迹的闭张成 \(S\)，还是累计前缀 \(S_N\)；滚动最近窗口又是另一个对象。[预算章][N03] [恢复章][N06]

还要固定“恢复谁”：二阶物理参数 \(B=[A_1\ A_2]\) 是有限维线性映射；指数核特征空间（严格说是 RKHS）中指定的 \(W_g\) 是该规律的一种完整核表示。同样的数据可能足以识别 \(B\)，却不能确定所有核表示在不可见方向的行为。普通 Transformer 若没有可解释的线性读出状态，目前只能测冻结后的行为；不能直接把它的隐藏状态当成上述 \(W_t\)。[恢复对象与勘误][P06]

绝对 L1 还受状态尺度影响。当前训练族在衰减因子 \(0<a<1\) 时状态趋零，恒输出零也满足绝对误差趋零；这不表示恢复了规律。R1 的状态趋向非零常数，因而避开了这个平凡解释。附录 A 给出训练族的代数依据；这同时提醒我们，周期 M1 的持续失配不能直接推广为所有变能量衰减轨迹的渐近结论。[生成器][C01]

**实验中的四种计数必须分开：**

| 变量 | 增加时究竟改变什么 | 本项目对应 |
|---|---|---|
| 数据时间 \(t\)、前缀长度 \(T\) | 揭晓更多真实历史，在线估计器取得更多样本 | M1/R1/M2；训练模型的 T32、T128 评测 |
| 求解深度 \(\ell\) | 固定同一前缀，再执行一次 CKD/指定网络更新 | M3；解析有限深度基线 |
| 训练优化步数 | 跨系统更新网络参数 | 70 次正式训练；测试时参数冻结 |
| 自由生成步数 \(H\) | 将自己预测的状态反馈为后续输入 | 现有长度主结果未测；如新增应单独报告 |

## 3. 已完成的实验改变了哪些判断

### 3.1 四项机制实验

这些实验分析给定算法与指定构造，没有训练一个普通 Transformer，而且采用不同实验族。尤其 R1 的一般标量 AR(2) 反例不属于四维训练所用的正交 \(Q\)、\(|\tau|<1\) 共享几何族；它证明一般 source 的预测/恢复分离，尚未构成同一训练族内部的反例。[机制总览][E00] [R1][E01] [训练生成器][C01]

| 实验 | 核验结果 | 对理论与研究方向的影响 |
|---|---|---|
| M1：目标相容性 | 周期、振幅、相位的 288 格中，source 目标相容 **288/288**，raw **96/288**；128 组振幅加倍对照的非零目标失配变为 8 倍 | 相容指目标能否被同一组特征共同表示；格数不能读成准确率。特殊六周期相位可使 raw 失配消失；自核（输入与自己的核分数）变化并不充分推出失败 |
| R1：预测与恢复分离 | 20 个参数点在 \(N=399\) 的自然续步绝对误差最大 **\(4.78\times10^{-11}\)**；全域算子误差 **0.121–2.010**；同历史 OLS 最大 **\(5.99\times10^{-13}\)** | 历史曾经提供足够信息，单遍算法仍未充分利用。这里趋于衰减的是第二模态和方向变化，状态趋向非零常数 |
| M2：共享几何 | 288 条留出轨迹满足预算，单位能量最大漂移 **\(1.27\times10^{-13}\)**；非零 \(\tau\) 的四格在 T16 都由共享核取得更低均值误差 | 共享几何有明确族内推广，但不是所有长度的性能支配。T4 有两格排序反转；\(d=8,\tau=0.6\) 差值 **+0.1211**，95% 区间 **[0.1053,0.1361]** |
| M3：构造与数值 | T≤16 逐层 token/矩阵最大缩放差 **\(2.48\times10^{-15}\)**；380 配置有 **19** 个至少一项 FP64 等价检查越阈，全部属于 T64、source 求和、步长 1 | 该特定压力条件的 19 个输入全部越阈；不是抽样部署故障率。精确算术终止与严重浮点暂态可以并存 |

来源：[M1/R1 正式报告][E01]、[M2 正式报告][E02]、[M3 正式报告][E03]。这些配置、相位与同轨迹窗口不应充当互相独立的统计重复。

R1 在同一个冻结快照上重放 32 次：算子误差从 **0.487149** 降到早期交替的 **0.022693**，早期成块为 **0.390121**，末尾交替仍为 **0.487149**。前两支使用同样的样本多重集、次数和最后方向，因此能隔离顺序；早期与末尾对照反映方向内容不同。它支持“保留并合理重访有信息的方向”，还没有证明高维有限记忆策略普遍有效。[R1 报告][E01]

M2 使用已知共享度量，覆盖的是指定正交 \(Q\) 族和被测维数、\(\tau\)。短时域最优核未必恰是真实守恒度量；轻微破坏守恒也未必让有限窗口误差增大。理论提供可实现性与预算，性能排序还受表示范数、访问方向和有限时间影响。[M2 报告][E02]

M3 的整数锚点在 T64、深度 31 的精确误差约 \(4.65\times10^{17}\)，最终却可精确终止。高精度与严格因果重写验证了代数，FP32/FP64 的原计算路径仍会积累误差。这是数值稳定性与实现路径的问题，现有数据没有构成数学固定点结论的反例。[M3 报告][E03]

### 3.2 正式训练：短程有效，算法机制尚未识别

数据是四维、未知 \(Q\) 的二阶系统；训练/验证/测试按系统分为 256/64/128 个 \(Q\)，训练长度为 16、32、64。两臂、七设置、各五种子共 **70 次正式训练**，另有 **84 次调参**。三种受限模型共享 293 参数架构，区别是精确、扰动或 Xavier 初始化；五组网络矩阵均可训练，“精确”只描述初始化，不保证训练后仍满足构造等式。普通 raw/pair/prepared 为四层、宽 64、四头，约 20 万参数；small 为 1,116 参数。[生成与模型][C01] [训练代码][C03] [训练总览][E00]

主指标是 **T32 最后八个预测位置**：先对每条轨迹计算 SSE/目标能量，再等权平均条件、方向、系统和训练种子。它与合并能量后再相除的指标不同；始终预测零的该分数为 1。[统计实现][C05]

| 方法 | 恒能量 NMSE | 变能量 NMSE |
|---|---:|---:|
| 因果 OLS | \(2.34\times10^{-30}\) | \(2.39\times10^{-30}\) |
| KRR，验证选正则 | 0.00297 | 0.01412 |
| Transformer：raw | 0.00546 | 0.01555 |
| Transformer：pair | 0.00624 | 0.01612 |
| Transformer：prepared | 0.00566 | 0.01313 |
| tied：精确初始化 | 0.11180 | 0.27063 |
| tied：扰动初始化 | 0.11181 | 0.27100 |
| tied：Xavier 初始化 | 0.19087 | 0.39738 |
| small prepared | 0.52754 | 0.60698 |
| source 固定点，温度 1 | 0.10345 | 0.23288 |

完整精度与其他参照见[主表][E04]。同一受限架构的 Xavier 减精确初始化差为 **0.0791 [0.0260,0.1328]**、**0.1267 [0.0284,0.2260]**；raw 与 pair 的差在两臂区间均跨零。区间来自系统、方向及五个优化种子的配对重抽，不涵盖重新抽取训练集或任意架构选择。[配对统计][E05]

OLS 的近精确限定在充分历史后的主尾窗。把冷启动也纳入全部 T32，恒能量 raw/OLS 为 **0.08853/0.13903**，变能量为 **0.21158/0.17249**。因此值得研究的是早期样本效率、噪声和计算预算，而非用尾窗 OLS 将全部学习问题归为已经解决。[完整指标][E06]

另有两个容易误读的结果。第一，source_only 的 **132.63/1310.20** 来自验证选出的温度 2、步长 1、深度 2 的截断算法；它不代表 source 固定点，温度 1 的显式深度 T 与三角固定点主成绩一致。第二，small 只按 T32 前向乘加量近似匹配受限模型，参数量与实际训练计算并未完全匹配。输入能量通道干预证明网络依赖某个输入，也不足以证明学到了完整 CKD 更新。[基线与锁定参数][C04] [基线锁文件][E07] [训练总览][E00]

## 4. 归一化研究：先确定目标，再解释持续误差

raw 与 source 都可以写成正交 Kaczmarz。区别是：raw 的隐式算子要拟合“标签乘当前自核”，source 要拟合原标签；读出时的尺度也随之变化。在 CKD 方程两侧同步使用相同正行缩放、两个头分母正确匹配时，行 softmax 只改变行尺度而保持对应固定点；来源列校正则改变隐式目标。任意多头 softmax 不自动具有这个性质；有限层输出也须另外比较。[原稿 Lemma 1][P03] [目标机制章][N02]

这里的 **CKD raw** 指未经来源校正的核权重；表中的 **Transformer raw** 指输入原始状态的普通网络，它仍使用标准 softmax。来源自核归一、查询行 softmax、输入幅度归一和损失归一是四种不同操作，须分别命名和控制。

“目标变了”也不等于“永远预测错”。在有限周期情形，必须检查新目标是否落在特征可表示空间；若仍可表示，raw 也能消除稳态残差。特征更丰富的严格正定核可在有限相异点上插值，但代价可能表现为更大表示范数、更慢时间收敛或更困难数值计算。无限轨迹的统一表示不能由有限点插值直接推出。[相容性专题][NA]

无限维核也未必容纳被改过的全域目标：对指数点积核，线性目标有有限范数表示，而“自核乘非零线性目标”在整个输入空间上没有单一有界表示。附录 C 给出本轮已独立代数核对的简短观察；它不排除有限点插值，也不证明某条有界轨迹必然失败。

持续残差还依赖持续访问。周期里同一冲突约束不断重现，目标失配可变成稳定的逐相位残差；非周期序列若只在早期出现冲突，此后不再访问，尾部预测仍可能变准。失配距离、原单位稳态残差和有限圈误差应分别报告。已有专题 A 的零空间判据与有序矩阵闭式，正好提供这种诊断；下一步应研究近相容情形、噪声及可计算速度，而非再次把“失配有害”作为笼统发现。[专题 A][NA]

本文提出连续来源校正 \(c_t=\kappa_t^{-\alpha}\) 的候选延伸，把 raw 与 source 放进同一族。其目的在于分开目标变化、读出单位和有限层谱。附录 C 给出公式与条件，**尚未独立符号或数值验收，Gemini 应先找错再采纳**。即使固定特征下的数据时间投影因子不随 \(\alpha\) 变化，网络深度的收敛与暂态仍会变化。

## 5. 长度外推：先排除五类混淆，再选修正

现有 T128 是**每一步都看到真实历史的下一步预测**。raw Transformer 的恒能量 NMSE 从 T32 的 0.00546 升至 **1.14860**；变能量从 0.01555 升至 **39.93660**。低能量轨迹放大了后者，但变能量的能量加权 NMSE 也从 **0.01178** 升至 **1.43722**，原单位 RMSE 从 **0.04590** 升至 **0.39950**；故误差恶化不只是分母现象。位置输入采用固定正弦公式，不是未训练的随机位置表。[长度表][E08] [模型][C02]

目前有五类竞争解释，尚未完成因果归因：

| 候选原因 | 冻结权重下最小诊断 | 解释时保留的边界 |
|---|---|---|
| 位置特征超出训练范围 | 同一晚期查询、完全相同窗口内容，只比较原位置编号与从零编号；补早期窗口加 offset | 重新编号改善只支持位置敏感，未解决全历史利用 |
| 可见历史增多造成干扰 | 保留原输入布局与位置，比较全因果 mask 和最近 W 个合法 keys | 全层 mask 会改变中间表示；若要隔离分母，还需固定某层 Q/K/V |
| 幅度、衰减与目标权重变化 | 合法全轨迹乘预定尺度，重建全部派生特征，输出缩回原单位；同时测三类误差 | 固定全局尺度只能处理跨轨迹幅度，不能自动去掉时间衰减 |
| 训练曝光和优化目标不匹配 | 审查原单位全位置 MSE 与尾窗逐轨迹 NMSE 的权重差；再做匹配损失与长度训练 | 更换损失或见过更长数据可能有用，目前没有实验证据 |
| 有效信息与有限算法计算不足 | 对窗口记录秩、最小奇异值、查询出历史空间距离；解析 CKD 同核比较深度与固定点 | 普通 Transformer 的四层不等于四次 CKD；结构参照不能代替其机制识别 |

接口位于模型的位置加法、因果注意力及特征准备函数；OLS 已提供历史秩、条件数和查询出空间诊断。[模型接口][C02] [参照算法][C04] 若各层使用局部 mask，实际跨层感受范围可能大于 W；真正裁窗还会改动首位置补零与移位特征，需单列对照。

还可加一个廉价的合法冻结控制：在各长度输入零初态轨迹，检查模型输出的原单位范数。该轨迹目标能量为零，NMSE 记为 NA；它有助于发现位置或偏置形成的小信号误差底。这是待做诊断，不是已观察到的原因。

合理顺序是**冻结诊断 → 小型训练 → 新盲测**。先重放已有权重，固定物理查询比较位置、窗口和幅度；再用同骨架的正弦/NoPE/一种固定规则相对偏置，配原 MSE/预定义窗口归一损失，最多六配置初筛。只有诊断支持时再加尺度包装或随机位置，一次只新增一个因素。ALiBi、NoPE、有序随机位置都有任务相关证据；没有哪篇论文保证它们在本任务胜出。[Press 等][R07] [Kazemnejad 等][R08] [Ruoss 等][R09]

旧 T128 已用于开发，不能在反复选型后继续称未触碰盲测。下一轮应冻结不超过两个候选，换新 \(Q\)、新初态方向，在预先锁定的 **256/512** 确认；若训练扩到 128，128 应标为训练支持内。生成器与正弦缓冲区需延长并验证旧前缀不变。主指标同时报告宏平均、能量加权和原单位误差；冷启动、各衰减/幅度格与失败计数单列。实际 MAC、有效目标数与时间需记录；相同步数不代表相同训练成本。[当前生成器][C01] [冻结评测协议][C06]

## 6. 三条优先研究主线与可证伪工作包

先完成 P0：逐式审阅 REC-07、REC-10 及候选状态，统一论文、Notion 与代码中的记号和结论。下面三线可以分别推进；每线都应允许结果推翻最初偏好。

### 主线一：历史什么时候足以让具体算法恢复规律

**问题与已有证据。** R1 已否定“自然预测很准或历史满秩，就代表单遍完整恢复”；REC-07 已给目标相关充要判据，REC-10 与 PE 已给有限窗口定量联系。难点转为：合法二阶动力学何时满足这些条件。[恢复章][N06]

**可证伪假说。** 选择一个明确的非周期旋转或准周期 AR(2) 子族，在规定初态模态幅值和频率分离下，实际投影积达到静态可见空间极限。先做有限维物理参数，再讨论指数核特征空间。不能仅凭轨迹稠密或平均 Gram 正定断言成立。

**工作包与验收。** 给出合法相邻状态对、封闭的有效空间、窗口长度及常数的参数依赖；保留 \(Q=I\)、重复频率、单模态和长时间近共线控制。固定同样历史比较单遍、同多重集不同顺序重放、OLS/RLS；报告自然查询误差、可见空间算子误差、不可见下界和窗口收缩。若能构造满足候选条件却保留动态缺口的精确反例，应修改条件而非删除该系统。高维有限记忆重放和噪声鲁棒性作为支线，并与历史重用先行工作比较。[Kaczmarz 有效性][R02] [concurrent learning][R06]

### 主线二：归一化怎样改变稳态、速度和噪声

**问题与已有证据。** M1 的相容格数说明目标改变是真实机制；已有周期公式把失配变为有序稳态残差。它没有说明任意有限预算下 source 都最好，也没有给出一般噪声地板。[M1][E01] [专题 A][NA]

**可证伪假说。** 候选 \(\alpha\) 公式及其在 source 附近的一阶展开能预测逐相位有符号残差；目标失配和有序几何预测稳态，周期投影因子预测趋近速度。

**工作包与验收。** 在预先固定的合法周期轨迹上选一般相位与特殊相容相位，扫 \(\alpha=1\pm h\)。分别用三角解、在线周期更新、独立稳态方程交叉核验，并用高精度排除数值与未收敛误差。保存有符号残差，检验中心差分和余项阶；若公式不符就撤回候选。另以预注册的相位、幅度、核尺度网格，同时测失配、矩阵奇异值、投影因子及表示范数。噪声扩展先选固定特征的独立标签噪声，或合法带过程噪声轨迹中的一种，明确二者不同；已有失配能量恒等式应发展为噪声界，不能重新命名为新定理。[预算章 §3.7][N03]

### 主线三：有限计算与学习怎样获得可靠长度外推

**问题与已有证据。** 普通模型短程预测好、T128 退化；指定 CKD 也有有限深度与数值暂态。这是两个需要连接而不能合并归因的问题。[长度结果][E08] [M3][E03]

**可证伪假说。** 冻结诊断能识别一个主导因素，针对性的小改动在等预算条件下同时改善未见长度的相对与绝对误差，并保留短程表现。

**工作包与验收。** 按上一节分阶段执行。候选通过标准须在新确认集揭晓前锁定，例如 256/512 宏 NMSE 相对预算基线下降至少 20%、配对区间支持改善，且加权 NMSE、RMSE 不恶化；这只是建议阈值，须事先审阅。短程非劣、冷启动、噪声、极端误差和成本一起报告。若仅改位置编号有效而新训练无效，或只降低宏 NMSE 却提高原单位误差，应缩小或撤回机制主张。若想称“学到 CKD”，还须在可区分的候选算法之间比较逐更新状态和干预响应；输出接近某个参照不足以识别内部算法。[von Oswald 等][R12] [Akyürek 等][R13]

其他不足集中保留为支线：已知共享 \(\tau\) 与一般二阶系统的差距；训练主要在四维单一族；不完备的噪声覆盖；无限维截断和有限前缀尾项证书；未知几何、跨维和自由生成；以及成本公平性。先选择能改写核心主张的窄问题，避免一次展开所有架构。

## 7. 文献对照与可守住的贡献

Sander–Peyré 的正文已有 raw/行归一形式、Kaczmarz 投影积、周期恢复和边界分母匹配。其恒自核假设使标签缩放因子消去。我们的变自核分析位于该假设之外，适合表述为推广边界及校正；不能称推翻其定理，也不能把高阶状态提升本身作为新颖性。[§3.1、§4.1、§4.2、附录 A.3/A.8][R01]

经典 Hilbert Kaczmarz 已研究有效序列、投影能量、循环收敛；不相容循环系统的极限与松弛也有长期文献。随机抽行的期望速率不能直接套自然时序。核自适应滤波中的归一化规则与本项目相关，但不同坐标与分母须逐式比较。[Kwapień–Mycielski][R02] [Haller–Szwarc][R03] [Censor 等][R04] [Richard 等][R05] [Strohmer–Vershynin][R14]

现阶段较稳妥的贡献组合是：**因果固定点目标与来源校正的精确对应；合法二阶轨迹上的失配和恢复分离；共享几何下跨系统构造；带边界匹配的 Attention 实现及有限精度诊断；训练证据与理论对象的明确分层。** 其中哪些是新定理、哪些是经典结果的任务化推论，仍需逐式优先权核查。周期零空间闭式和 REC-10 常数尤其应谨慎定位，不能仅因表达式不同就宣称首次发现。[版本与开放问题][NV]

## 8. 固定提交的代码阅读图与复现入口

建议按“数据 → 对象 → 理论参照 → 观测 → 统计”阅读，不从总分倒推机制：

| 要回答的问题 | 固定提交入口 | 核对重点 |
|---|---|---|
| 真实任务与输入因果性 | [train_data.py][C01]、[train_models.py][C02] | 原始状态、状态对、23 维 prepared；已揭晓标签、共享几何、首位置边界 |
| 训练改变了什么 | [train_engine.py][C03]、[训练总览][E00] | MSE、长度采样、五种子、选模指标；tied 训练后不再固定理论矩阵 |
| 基线的深度与目标 | [train_refs.py][C04]、[lock.json][E07] | source_only 与 fixedpoint、温度、行/列缩放、因果 OLS |
| M1/R1 的相容性和恢复 | [m1r1_periodic.py][C07]、[运行与分析入口][C08] | 有效目标、稳态、冻结时刻、自然续步与独立查询 |
| M2 的共享几何 | [m2.py][C09] | source_or_raw、online、预算、短时域与错设控制 |
| M3 的算法与算术 | [m3_core.py][C10]、[m3_precision.py][C11] | reference_weights、MatrixLayers、TokenHeads；严格因果重写与原浮点路径 |
| 统计、长度和复算 | [train_eval_stats.py][C05]、[评测协议][C06]、[结果总表][E06] | 宏平均、配对重抽、能量加权、逐位置与失败计数 |
| 权重与证据完整性 | [权重索引][E09]、[已有重放记录][E10]、[代码导航][C08] | 70 份权重；逐轨迹原数组并非全在 GitHub |

仓库已保存冻结权重、生成器、结果表和重放入口。下例是**供后续复现的命令，本轮未执行**；从项目根目录运行，环境要求见代码导航：

~~~bash
python experiments/route_a_local/replay_frozen.py --arm T_VAR --method transformer_raw --seed 2001 --systems 1
python experiments/route_a_local/replay_frozen.py --arm T_VAR --method transformer_raw --seed 2001
~~~

第一条只检查一个系统，第二条重算该正式种子的完整 128 系统主评测。已有归档权重重放与原表最大 NMSE 差为 \(9.31\times10^{-9}\)；这指已保存的复核记录。依赖完整原数组的审计须按里程碑重新生成或取得输入，并使用新输出目录保留冻结结果。[复现说明][C08] [重放记录][E10]

---

# 技术附录

## 附录 A：统一符号、时间轴与误差对象

### A.1 精确 source 的共同设定

设 \(\mathcal H\) 为实 Hilbert 空间，输出为 \(\mathbb R^d\)，\(\phi_t=\phi(p_t)\ne0\)，\(\kappa_t=\|\phi_t\|^2\)。同一个有界算子 \(W_g:\mathcal H\to\mathbb R^d\) 精确实现 \(y_t=W_g\phi_t\)。有限输出维数使有界 \(W_g\) 为 Hilbert–Schmidt 算子。以零在线初值 \(W_0=0\)，每步先预测、再揭晓标签：

\[
r_t=y_t-W_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{r_t\phi_t^*}{\kappa_t}.
\]

令 \(E_t=W_g-W_t\)、\(P_t=I-\phi_t\phi_t^*/\kappa_t\)、\(Q_N=P_1\cdots P_N\)，则
\[
E_N=W_gQ_N,\qquad
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2.
\]
这是原稿 source 预算及投影表示。若 \(\sup_t\kappa_t<\infty\)，原单位残差平方可和，故 L1 成立；没有 PE 前提，也没有自动的 L2/L3 结论。[原稿 Theorem 2][P03] [预算章][N03]

令 \(S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}\)。本文精确定义为
\[
\begin{aligned}
\mathrm{L1}:&\quad \|E_{t-1}\phi_t\|\to0,\\
\mathrm{L2}:&\quad \|E_N\Pi_S\|_{\rm HS}\to0,\\
\mathrm{L3}:&\quad \|E_N\|_{\rm HS}\to0,\\
\mathrm{L4}:&\quad \text{在明确量词下给完整目标的定量率，例如 }
\|E_N\|_{\rm HS}\le Cq^N\|E_0\|_{\rm HS},\ q<1.
\end{aligned}
\]
若只在 \(S\) 上给率，应明确称 L2 的定量版本。有限输出下
\(\|A\|_{\rm op}\le\|A\|_{\rm HS}\le\sqrt d\|A\|_{\rm op}\)，但逐个查询的强收敛仍不等于算子范数收敛。

无自核上界时，取 \(\phi_t=te_t\)、\(W_ge_t=1/t\)，则 \(W_g\) 为 HS、\(\|E_N\|_{\rm HS}^2=\sum_{t>N}t^{-2}\to0\)，自然预测残差却恒为 1。因此不能省略 L2/L3 推出原单位 L1 的尺度条件。[预算章边界例][N03]

### A.2 有限深度与四项误差

固定同一前缀、核和标签，令 \(v_{\alpha,T}^*\) 为来源校正 \(c=\kappa^{-\alpha}\) 的精确固定点，\(v_{\alpha,T}^{\ell}\) 为精确算术有限深度读出，\(\widetilde v_{\alpha,T}^{\ell}\) 为浮点实现。加减相同项给
\[
\widetilde v_{\alpha,T}^{\ell}-y_T
=\underbrace{(v_{1,T}^*-y_T)}_{\text{source 固定点预测误差}}
+\underbrace{(v_{\alpha,T}^*-v_{1,T}^*)}_{\text{归一化改变固定点}}
+\underbrace{(v_{\alpha,T}^{\ell}-v_{\alpha,T}^*)}_{\text{有限深度}}
+\underbrace{(\widetilde v_{\alpha,T}^{\ell}-v_{\alpha,T}^{\ell})}_{\text{数值实现}}.
\]
这是代数分解，不作为新定理。各向量可能抵消，平方误差不能直接相加；第二项未必有害，第一项也不能只归因于算子未恢复。普通 Transformer 还需另外定义相对于解析参照的行为差，不能假定它已共享同一 \(W_t\)。

对固定层迭代矩阵 \(B=I-\eta A\)，若算术扰动满足
\(\delta_{\ell+1}=B\delta_\ell+\xi_\ell\)，则
\[
\|\delta_L\|\le\|B^L\|\|\delta_0\|
+\sum_{j=0}^{L-1}\|B^{L-1-j}\|\|\xi_j\|.
\]
中间矩阵幂可以很大，即使最终幂为零。核和权重计算误差还会改变 \(B\)，须另计。此标准扰动展开解释 M3 的研究对象，不是对全部实现的现成稳定性证明。[M3][E03] [Higham–Knight][R15]

### A.3 训练族的衰减：绝对 L1 的边界

取正交矩阵 \(Q\in O(d)\)，令
\[
C_1=\begin{pmatrix}\tau(Q-I)&Q\\I&0\end{pmatrix},\qquad
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\quad |\tau|<1,
\]
并使用已有共享等距关系 \(C_1^\top G_\tau C_1=G_\tau\)。训练生成器的
\[
C_a=\begin{pmatrix}a\tau(Q-I)&a^2Q\\I&0\end{pmatrix}
=aS_aC_1S_a^{-1},\quad S_a=\operatorname{diag}(aI,I).
\]
故 \(C_a^n=a^nS_aC_1^nS_a^{-1}\)。当 \(0<a<1\) 时状态趋零，恒输出零满足绝对 L1。对固定指数核 \(K(p,q)=\exp(\beta p^\top Gq)\)，也有 \(\kappa_t\to1\)；这只是说明不能直接套用严格周期的持续失配结论，并未证明该族所有算法都相对准确。此为已有生成器与等距式的直接代数推论，不作新颖性主张。[共享几何章][N05] [生成器][C01]

## 附录 B：REC-07、REC-10 的最新陈述与证明摘要

**状态提醒：本节两项均为 Notion 已有后补完整证明，尚未并入原稿、待作者最终审阅。任务是独立核查与整合，不是从零提出。** GitHub 同 SHA 下的旧综合稿不能覆盖该更新。[Notion 恢复章 §6.5/§6.8][N06] [版本页][NV]

### B.1 REC-07：静态不可见缺口与动态未恢复缺口

沿用 A.1。每个 \(P_t\) 保持 \(S\) 和 \(S^\perp\)，并在后者为恒等，故
\[
\|E_N\|_{\rm HS}^2
=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
+\|W_gQ_N\Pi_S\|_{\rm HS}^2.
\]
第一项是该轨迹无法约束的静态部分，第二项是算法尚未消除的可见部分。能量单调性保证总缺口极限 \(\Delta\) 存在，且下列三项等价：
\[
\Delta=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
\iff\|E_N\Pi_S\|_{\rm HS}\to0
\iff Q_N^*h\to\Pi_{S^\perp}h
\quad\forall h\in\operatorname{ran}W_g^*.
\]

**证明摘要。** 对输出正交基 \(e_j\)，设 \(h_j=W_g^*e_j\)。定义域正交分解及 HS 范数给出
\[
\|E_N\|_{\rm HS}^2-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_{j=1}^{d}\|(Q_N^*-\Pi_{S^\perp})h_j\|^2.
\]
有限个非负项之和趋零当且仅当逐项趋零；有限线性组合覆盖 \(\operatorname{ran}W_g^*\)，反向同理。这里要求的是指定目标伴随值域上的强收敛，不是整个无限维空间上的积范数收敛。[REC-07 正文][N06]

若 \(S\) 无限维，每个有限 \(N\) 仍有单位方向与前 \(N\) 个特征正交，因而 \(\|Q_N-\Pi_{S^\perp}\|_{\rm op}=1\)；这不妨碍指定 HS 目标恢复。目标值域虽有限维，也未必被每个投影保持，不能将方向随意压缩后套用 PE。

**本轮定义澄清，待审阅。** 令 \(S_N=\operatorname{span}\{\phi_1,\ldots,\phi_N\}\)。零初值下 \(W_N\) 在 \(S_N^\perp\) 上为零，因此
\[
\|E_N\Pi_S\|_{\rm HS}^2
=\|E_N\Pi_{S_N}\|_{\rm HS}^2
+\|W_g(\Pi_S-\Pi_{S_N})\|_{\rm HS}^2.
\]
第二项随递增投影强收敛趋零；在这些前提下，累计前缀空间误差趋零与固定 \(S\) 上 L2 渐近等价。有限 \(N\) 仍须控制尾项；滚动窗口不递增，不能沿用这个论证。

### B.2 周期情形与 L3 的附加要求

若非零特征从第一步起以周期 \(P\) 重复，\(S\) 有限维，\(A=P_1\cdots P_P\) 在 \(S\) 上的范数 \(\rho<1\)，则
\[
\|Q_N-\Pi_{S^\perp}\|_{\rm op}\le\rho^{\lfloor N/P\rfloor},
\qquad W_N\to W_g\Pi_S.
\]
L2 有几何率；L3 还需 \(W_g\Pi_{S^\perp}=0\)，等价于 \(\operatorname{ran}W_g^*\subseteq S\)。若经过前缀才周期化，应使用尾部起点误差和尾部张成空间。投影与周期收缩是经典先行机制，项目应说明具体对应。[恢复章 §6.3][N06] [Haller–Szwarc §1][R03]

指数 RKHS 的 REC-06 仍保留候选状态：在对称 Fock 表示下，若轨迹满足次数不超过 2 的消失多项式 \(q\)，且 \(q(0)\ne0\)，候选结论为 \(S\cap H_1=\{0\}\)。共享能量壳可取 \(q(p)=p^\top Gp-s^2\)，其中 \(s^2>0\)。这涉及指定纯一次块核表示的完整恢复，不能改写为物理线性参数不可识别；必须先审阅证明、坐标及有限范数条件。[REC-06 与勘误][N06] [OPEN-02][NV]

### B.3 REC-08/10：有限窗口覆盖与定量收缩

在真实递推封闭的有限维 \(\mathbb R^m\) 中，取单位 \(u_t\)、\(P_t=I-u_tu_t^\top\)，定义
\[
G_{t,L}=\sum_{s=t}^{t+L-1}u_su_s^\top,\qquad
\Phi(t,L)=P_{t+L-1}\cdots P_t.
\]
行算子误差右乘的是 \(\Phi(t,L)^\top\)。窗口 PE 要求存在同一个 \(L,\mu>0\)，对**所有起点**有 \(G_{t,L}\succeq\mu I\)。已有前向证明给
\[
S_L^{\rm aux}=\sum_{j=0}^{L-1}(1+\sqrt j)^2\le2L^2,\quad
q=\sqrt{1-\mu/S_L^{\rm aux}}<1,
\]
\[
\|\Phi(t,L)\|_2\le q,\qquad
\|E_N\|_{\rm HS}\le q^{\lfloor N/L\rfloor}\|E_0\|_{\rm HS}.
\]
证明取单位向量 \(v\)、\(z_0=v\)，以 \(z_j=P_jz_{j-1}\)、\(d_j=u_j^\top z_{j-1}\) 的能量损失
\(\delta=\sum_jd_j^2=1-\|\Phi v\|^2\) 为起点；由
\(|u_j^\top v|\le(1+\sqrt{j-1})\sqrt\delta\)，得到 \(v^\top Gv\le S_L^{\rm aux}\delta\)。这是已有明确 L4 率，不应重复列为待证。[REC-08][N06] [T1A 证明][P08]

**REC-10 强化反向界。** 对任意有限单位方向，无需先假设 PE，已有补证
\[
G\succeq\frac14(I-\Phi^\top\Phi).
\]
因此若存在 \(0<\gamma\le1\)，使所有窗口 \(\|\Phi\|_2\le1-\gamma\)，则
\[
G_{t,L}\succeq\frac{2\gamma-\gamma^2}{4}I.
\]
这是 Gram **和**；平均 Gram 的下界还须除以 \(L\)。

**证明摘要。** 令 \(U=[u_1,\ldots,u_L]\)，单位上三角矩阵 \(T\) 的严格上三角元为 \(T_{ij}=u_i^\top u_j\)。则
\[
T+T^\top=I+U^\top U\succeq I,\qquad \sigma_{\min}(T)\ge\tfrac12.
\]
取 \(a_j=P_1\cdots P_{j-1}u_j\)、\(A=[a_1,\ldots,a_L]\)，望远镜展开给 \(U=AT\)，投影能量给 \(I-\Phi^\top\Phi=AA^\top\)，故
\[
G=ATT^\top A^\top\succeq\tfrac14AA^\top.
\]
特殊三角 Gram 逆范数控制有 Haller–Szwarc 先行联系；常数 \(1/4\) 并未被证明为所有相关问题的最优常数。[REC-10][N06] [Haller–Szwarc §2][R03]

限制：\(L<m\) 时不可能覆盖全部方向；完整无限维空间也不可能由固定有限窗口满足此 PE。长期平均 Gram 正定弱于每窗口覆盖。某一目标恰好快速恢复也不反推“所有起点、任意初始误差”的统一 PE。噪声、漂移、核近似和数值稳定性尚需额外界。

## 附录 C：一般来源权重、周期失配与候选连续族

### C.1 固定点目标及读出

固定前缀上令 \(Y,V\in\mathbb R^{T\times d}\)，
\[
H_{ts}=\mathbf1_{s\le t}K(p_t,p_s),\quad
D=\operatorname{diag}(\kappa_t),\quad
C=\operatorname{diag}(c_t),\quad
Q=\operatorname{diag}(d_t),\quad c_t,d_t>0.
\]
\(H\) 是完整 Gram 的因果下三角部分。取 \(A=QHC\)、步长 \(\eta>0\)，
\[
V^{\ell+1}=V^\ell-\eta\{AV^\ell-(A-\operatorname{diag}A)Y\}.
\]
固定点唯一，\(R=Y-V^*\) 满足
\[
AR=\operatorname{diag}(A)Y,\qquad
HCR=DCY,\qquad R=C^{-1}H^{-1}DCY.
\]
查询行标度 \(Q\) 消去。以 \(W_t=\sum_{s\le t}c_sr_s\phi_s^*\)，得到
\[
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\quad
h_t=\kappa_tc_ty_t,\quad
W_t=W_{t-1}+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
\]
raw：\(c=1,h=\kappa y\)；source：\(c=1/\kappa,h=y\)。若共同 HS 算子 \(W_h\) 实现全部 \(h_t\)，则
\[
\sum_{t\le N}\kappa_tc_t^2\|r_t\|^2
=\|W_h-W_0\|_{\rm HS}^2-\|W_h-W_N\|_{\rm HS}^2.
\]
这些目标与读出结论已在原稿 Lemma 1 给出。[原稿][P03]

raw 与 row(raw) 同固定点；source 与 row(source) 同固定点，要求方程两侧同步行缩放。source-only 在 \(\eta=1\) 时误差迭代严格下三角，任意初值最多 \(T\) 层、零初值最多 \(T-1\) 层精确终止；row(source) 一般没有该性质。对带负项 PSD 核，正行和并不保证对角不超过 1，不能自动套标准 softmax 的稳定步长。[目标机制][N02] [M3][E03]

对称单位核 \(\bar H=D^{-1/2}HD^{-1/2}\) 满足
\[
HD^{-1}=D^{1/2}\bar H D^{-1/2}.
\]
与 source-only 共轭时须同时变换 \(\bar Y=D^{-1/2}Y\)、\(\bar V^0=D^{-1/2}V^0\)、\(V^\ell=D^{1/2}\bar V^\ell\)。只换核、标签不变是另一算法；row(source) 还须重新处理行分母。[chapter02][N02]

### C.2 已有周期闭式及其范围

固定周期 \(P\)，非零特征和标签严格周期、访问顺序固定。令特征在可见空间正交基中的行矩阵为 \(\Phi\in\mathbb R^{P\times n}\)，
\[
\Gamma=\Phi\Phi^\top,\quad D=\operatorname{diag}\Gamma,\quad
H=\operatorname{tril}\Gamma,\quad
Z^\top Z=I,\quad\operatorname{col}Z=\ker\Phi^\top,\quad M=Z^\top HZ.
\]
raw 的已有结论：
\[
r^\infty=ZM^{-1}Z^\top DY,\quad
r^\infty=0\iff Z^\top DY=0.
\]
\(M+M^\top=Z^\top DZ\succ0\) 保证可逆。若左零空间为空，所有有限标签可实现，残差取零。记 \(\varepsilon_{\rm mis}=\|Z^\top DY\|_F\)，则
\[
\frac{\varepsilon_{\rm mis}}{\sigma_{\max}(M)}
\le\|r^\infty\|_F
\le\frac{\varepsilon_{\rm mis}}{\sigma_{\min}(M)}.
\]
周期收缩 \(q=\|(P_1\cdots P_P)|_S\|<1\) 控制同相位暂态；不保证随周期、共线程度或核参数变化统一远离 1。这些判据、闭式和两侧界已有于专题 A。[专题 A §A.2–A.4][NA]

### C.3 连续来源校正：本轮候选推导，未做独立符号/数值验收

**以下不是已验收的新定理。请 Gemini 先审计乘序、尺度与条件，再决定是否采用。**

在 C.2 条件下再令 \(C=\operatorname{diag}(c_i)\) 严格正且周期重复。周期稳态净更新为零，故 \(Cr^\infty\in\ker\Phi^\top\)，写 \(Cr^\infty=Z\Theta\)。周期起点算子评价 \(U_0\in\operatorname{col}\Phi\)，逐相位方程为
\[
HCr^\infty=DCY-U_0.
\]
左乘 \(Z^\top\) 得候选式
\[
r^\infty=C^{-1}ZM^{-1}Z^\top DCY.
\]
取 \(C=D^{-\alpha}\)，有
\[
h_\alpha=D^{1-\alpha}Y,\qquad
r^\infty(\alpha)=D^\alpha ZM^{-1}Z^\top D^{1-\alpha}Y.
\]
若原标签可实现，即 \(Y\in\operatorname{col}\Phi\)，则候选局部展开为
\[
r^\infty(\alpha)=-(\alpha-1)DZM^{-1}Z^\top(\log D)Y
+O((\alpha-1)^2).
\]
一阶系数可因特殊相位而为零。固定 \(P,\Phi\) 时，齐次在线误差仍乘相同 \(P_i\)，相对各自稳态的数据时间收缩因子与 \(\alpha\) 无关；强迫项、初态和读出幅度会变。有限层矩阵 \(HD^{-\alpha}\) 的对角为 \(\kappa_t^{1-\alpha}\)，其步长与暂态可随 \(\alpha\) 变化。尚未审计该族的优先权、噪声扩展和最优选择。

### C.4 全域目标可实现性的简短观察

**状态：本轮直接代数观察，已独立代数核对；尚未做优先权判断，不作为首创定理。**

固定 \(K(p,q)=\exp(\beta p^\top Gq)\)，\(\beta>0,G\succ0,B\ne0\)。使用对称 Fock 特征，一次块为 \(\sqrt\beta G^{1/2}p\)，所以 source 线性目标 \(Bp\) 由
\[
W_g=\beta^{-1/2}BG^{-1/2}\pi_1
\]
实现，且具有有限 HS 范数。

若 raw 目标 \(\kappa(p)Bp\) 在整个 \(\mathbb R^{2d}\) 上由某个有界 \(W\) 表示，则
\[
\kappa(p)\|Bp\|=\|W\phi(p)\|
\le\|W\|_{\rm op}\sqrt{\kappa(p)},
\quad
\|W\|_{\rm op}\ge\sqrt{\kappa(p)}\|Bp\|.
\]
取 \(p=tv\)、\(Bv\ne0\)，右侧趋无穷，矛盾。该结论仅排除全域单一有限范数表示；它不排除有限点插值，也不推出某条有界轨迹必有持续残差。Fock 坐标及原线性表示参见[恢复章][N06]。

### C.5 失配与噪声账本：已有恒等式和待做问题

对 source 任意 HS 比较算子 \(W_g\)，设 \(\epsilon_t=y_t-W_g\phi_t\)。已有
\[
E_t=E_{t-1}P_t-\epsilon_t\phi_t^*/\kappa_t,
\]
\[
\sum_{t\le N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|E_0\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2.
\]
令 \(e_t=E_{t-1}\phi_t\)，代数重排为
\[
\sum_{t\le N}\|e_t\|^2/\kappa_t
=\|E_0\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2
+\sum_{t\le N}\|\epsilon_t\|^2/\kappa_t.
\]
这没有消掉噪声能量，也不直接证明观测残差趋零。[chapter03 §3.7][N03]

候选后续是固定周期特征、每次访问独立零均值标签噪声下的周期端点协方差/Lyapunov 分析，或 PE 下的扰动界。过程噪声会改变后续真实状态，观测噪声会改变特征和核，不能一律当成固定特征标签噪声；放大控制可能还需自核下界。

## 附录 D：R1 的具体公式与重放含义

族为
\[
x_{t+1}=(1+\rho)x_t-\rho x_{t-1},\quad
x_0=a,\ x_1=1,\quad0<\rho<1,
\]
\[
x_t=\frac{1-\rho a}{1-\rho}
+\frac{a-1}{1-\rho}\rho^t.
\]
这里 \(a\) 是 R1 初态参数，与训练生成器的衰减因子同字母但不同对象。本次扫描 \(\rho\in\{0.05,0.2,0.5,0.8,0.95\}\)、\(a\in\{0.1,0.3,0.7,0.9\}\)，故 \(1-\rho a\ne0\)，状态趋于非零常数；相邻状态对的方向变化迅速消失。一般初态 \(a=1/\rho\) 会使极限为零，不属于这项非零极限陈述。source 线性投影为
\[
w_t=w_{t-1}+
\frac{y_t-w_{t-1}p_t}{\|p_t\|^2}p_t^\top.
\]
更新后误差正交于刚见方向，故自然续步误差可因下一方向几乎相同而极小，同时整体参数误差仍大。[R1 正式报告][E01]

该标量族若硬套训练族的标量正交形式，负的二阶系数要求 \(Q=-1\)、衰减因子为 \(\sqrt\rho\)，进而需要 \(\tau=-(1+\rho)/(2\sqrt\rho)<-1\)。因此超出共享正定度量的 \(|\tau|<1\) 范围；不能把它称作同一四维训练族内部的恢复反例。

锚点 \(\rho=1/5,a=3/10\) 的前两输入行列式 \(329/500\ne0\)，全历史可识别；后补证明给残余算子范数 \(0.4871488244\ldots>0\)。事后二维重放核对：两方向余弦绝对值为 \(c\)，首次投影后的误差为 \(b\)，偶数 \(k\) 次交替给 \(bc^{k-1}\)，成块给 \(bc\)。这有助于解释顺序干预，但应明确它是后补解析核对，不是原始预注册预言。[恢复章 §6.2][N06] [重放核对][E11]

## 附录 E：长度诊断中的候选结构与确认协议

### E.1 全局幅度等变包装

**候选结构命题，邀请独立审计；尚未训练或验证收益。** 对首个可见状态对非零的确定性轨迹 \(X\)，选仅依赖该首对的正尺度 \(s(X)\)，满足 \(s(cX)=cs(X)\)，\(c>0\)。定义
\[
f_{\rm eq}(X)=s(X)f(X/s(X)).
\]
直接代入得 \(f_{\rm eq}(cX)=cf_{\rm eq}(X)\)，不要求基础 \(f\) 已等变。欧氏首对范数不增加未知系统标签；若用共享 \(G\) 范数，应承认几何先验。归一后必须重建状态对、移位状态、标签和能量通道。

全零确定性轨迹另定义输出零。首对零而后续过程噪声非零时，上述正尺度论证不适用，须另定因果分支。固定首对尺度只处理全局幅度，不消除时间衰减、位置变化或历史数量。改变指数核输入尺度也会改变温度含义，不能称它等价于来源自核校正。

### E.2 最小执行顺序与防混淆约束

1. **冻结诊断。** 先复现 T32/64/128；同一晚期物理查询固定窗口内容比较位置编号；用保留布局的 mask 比较历史；全轨迹合法缩放；必要时固定某层 Q/K/V 隔离单层权重。新增零轨迹诊断只报绝对输出，NMSE 为 NA。
2. **短训练筛选。** 原正弦/NoPE/一种固定相对偏置 × 原 MSE/预定窗口损失，最多六配置。位置、loss、BOS、pair 和尺度包装不可同时变化后统称位置效应。随机位置方案须保留物理时间邻接，仅改变编码标签。
3. **长度曝光对照。** 若扩到 128，同时保留原短训练模型；对课程与混合训练匹配长度直方图及总曝光，只改变顺序。预注册主成本预算并记录实际 MAC、有效目标数和时间。
4. **新确认。** 新系统、新方向、新随机域；不超过两个候选，五独立优化种子。建议 256/512 为主终点、192/384 为次曲线。旧 128 作为开发证据，不能继续驱动调参又充当确认。

窗口损失可从预定义训练窗口的
\[
\mathrm{SSE}_{\rm win}/(E_{\rm win}+\epsilon_{\rm train}),\qquad
E_{\rm win}=\sum_{t\in{\rm win}}\|y_t\|^2
\]
开始，其中 \(\epsilon_{\rm train}\) 只由训练集尺度决定；不将稳定训练用的 \(\epsilon\) 偷换入最终主 NMSE。报告尾窗、全位置、冷启动、能量分位数与每个条件；零能量、NaN/Inf 和失败计数显式保留。噪声评测区分真实带噪目标与条件均值/潜在干净状态，长衰减加固定绝对噪声还会降低 SNR。

现有过程噪声函数使用 \(a=1\) 的递推；扩展到变能量组须按每格的 \(a\tau(Q-I)\)、\(a^2Q\) 重新生成，不能直接沿用该函数却声称改变了衰减条件。[评测数据代码][C12]

采用窗口后若只证明固定窗口长期使用稳定，结论应按该范围陈述；不能据此宣称模型能利用任意长历史。有限 256/512 确认也不是无限长度保证。

## 附录 F：公开一手来源与贡献核查清单

以下每篇只承担明确的背景或比较，不把相邻任务的结果直接当成本项目保证。

| 来源 | 已读/应核对的具体位置 | 对本研究的作用与限制 |
|---|---|---|
| [Sander–Peyré，ICLR 2025，arXiv:2410.03011v2][R01] | §3.1 Assumption 2；§4.1 Eq.7；§4.2 Prop.4；A.3 Eq.11；A.7/A.8 | 恒自核、raw/行归一、投影积和边界匹配已有；变自核是推广边界。优先逐式对照 |
| [Kwapień–Mycielski，2001][R02] | pp.75–78 | 有效序列与有序投影；线性张满不保证单遍恢复 |
| [Haller–Szwarc，2005][R03] | §1–2，尤其 Prop.1 | Hilbert Kaczmarz、周期压缩、三角 Gram 结构；核查 REC-10 的先行关系 |
| [Censor–Eggermont–Gordon，1983][R04] | 机构记录已核；扫描正文需进一步核读 | 不相容循环 Kaczmarz 与强欠松弛；尚未完成本项目闭式的逐式优先权比对 |
| [Richard–Bermudez–Honeine，2009][R05] | §IV-A Eq.22；§IV-D Eq.29–30 | 核归一自适应算法已有；其字典系数范数分母不能直接等同 \(K(x,x)\) |
| [Johnson–Sanfelice，concurrent learning 原文][R06] | §II | 保留历史缓解持续激励要求有先行方法；有限记忆策略须比较 |
| [Press–Smith–Lewis，ICLR 2022][R07] | §2.1、§3、§4 | ALiBi 在语言建模中的位置/长度证据；不保证本任务胜出 |
| [Kazemnejad 等，NeurIPS 2023][R08] | §3–4；§5.1–5.2 | 合成任务中的 NoPE/相对偏置及存在性构造；当前无 BOS 的 raw 接口不直接满足该构造 |
| [Ruoss 等，ACL 2023][R09] | §3；附录 B.1 | 有序随机位置改变编码分布；项目若换采样方案，应另标而非称复现 |
| [Anil 等，NeurIPS 2022][R10] | §2、§3.3、§4 | 分开输入规模、执行深度、干扰历史和训练损失；任务不同 |
| [Hahn，TACL 2020][R11] | §6 Lemma 5 及证明 | 有界 logits 下单 key 权重的长度依赖；不能据此断言 T128 的具体因果机制 |
| [von Oswald 等，ICML 2023][R12] | §2、Proposition 1 | 明确线性 Attention/GD 更新对应；不保证普通 softmax 自然学到同算法 |
| [Akyürek 等，ICLR 2023][R13] | §4 | 输出行为与隐含线性权重分别核查；支持更强机制识别标准 |
| [Strohmer–Vershynin，随机 Kaczmarz][R14] | 算法、主期望速率定理 | 特定随机抽行机制的率；不能套自然相关时序 |
| [Higham–Knight，矩阵幂有限精度][R15] | 原论文摘要与 DOI | 谱半径不足以保证有限精度行为；这里只作背景，未借其给本实现完整误差界 |
| [Kang，Kaczmarz–Tanabe 速率][R16] | §2–3，Theorem 3.3 | 周期端点、奇异值与扰动界已有；新速率需同条件比较 |

文献定位还不是完整优先权审查。应重点核查三项：周期 \(Z^\top HZ\) 公式相对不相容循环 Kaczmarz 的增量；来源列缩放与已有核归一方法的精确坐标对应；REC-10 和目标相关条件相对经典有效序列、自适应控制结果的关系。

## 附录 G：可直接复制给 Gemini 的完整提示词

> 我在做 ICML-transformer / CKD 研究。请阅读附件《CKD：研究现状、关键缺口与 Gemini 研究交接》及我授权你读取的私有仓库，帮助我独立审查并推进研究。你的首要任务是检查附件可能错在哪里，而不是替既有观点寻找支持。先说明你能访问哪些材料；缺少 Notion 时使用附件中的自包含证明，并列出无法独立复核的来源，不要声称已读。
>
> **固定版本。** 仓库 AlexenderSokolov/CKD_paper，实验分支 experiment/route-a-local-20261128，固定 SHA 68dfcbe609d47c9437132970b9fb252772a807f4；原稿历史参照 8d0414a544d90751ce9dbe70d647232ca51b187c。不要仅看 main。最新实验 SHA 下的理论综述仍旧于 Notion 2026-11-28 的 REC-07/REC-10 补证。REC-07 一般目标值域 iff、REC-10 强化窗口反向界已有完整研究证明，尚待作者审阅并入稿；任务是审计整合，不能重新宣称从零解决。
>
> **先固定对象。** 原四层是 L1 沿轨迹预测一致、L2 轨迹特征空间恢复、L3 指定完整生成算子恢复、L4 定量恢复速度。明确物理参数 B、核表示 Wg、在线状态 Wt、有限深度输出和普通训练网络行为的区别。分开数据时间 t/前缀 T、求解深度 ell、训练优化步数和自由生成 H。现有 T128 是真实历史下一步预测，未测自由 rollout。L2/L3 推出原单位 L1 需要查询尺度条件；衰减族输出零也可满足绝对 L1。
>
> **先核验关键事实。** M1 的 raw 96/288、source 288/288 是目标相容格数，不是性能百分比。R1 同历史 OLS 能恢复、单遍投影未恢复，状态趋于非零常数；重放顺序对照须保留样本多重集。M2 共享几何有短长度反转和已知度量假设。M3 19/380 越阈全在 T64/source 求和/eta1，属于有限精度等价控制，不是数学固定点反例。source_only 的巨大训练评测误差来自温度 2、深度 2 截断，不能代表 source fixedpoint。普通 Transformer raw 是原状态输入，与 CKD raw 核权重不同。OLS 近精确只限定充分历史的主尾窗，不掩盖冷启动。
>
> **请完成三个研究包，每个包含科学问题、已有证据、可被推翻的假说、精确条件、理论目标、控制变量、指标、成本和何种结果会改写主张。**
>
> 1. **恢复。** 先逐式审阅附录 REC-07/REC-10，检查乘积方向、伴随、空间、量词、HS/算子范数、Gram 和/平均的差别。再选一个合法且可解析的非周期 AR(2) 子族，研究目标相关投影积何时达到静态下界，或构造额外动态缺口。不能用稠密、等分布、历史满秩或长期平均 PE 代替所需条件。给出退化 Q、单模态、频率碰撞控制。有限记忆重放可作为支线，但须比较 OLS/RLS、随机/FIFO 和 concurrent learning，不能只重命名历史重用。
>
> 2. **归一化。** 从一般权重 d_t K_ts c_s 独立推出有效目标和 readout，确认 h_t=κ_t c_t y_t，raw 与 source 都是 Kaczmarz。分开 source 与 row-softmax 固定点、有限层、对称单位核的标签共轭。对附录 alpha 周期公式与一阶展开先找反例或符号错误；它们是未独立验收候选，不能默认正确或新颖。明确目标失配、原单位稳态残差、有限圈暂态、有限层误差和浮点误差。设计一般相位与特殊相位、高精度三路交叉验证；若研究噪声，先选清楚固定偏差、独立标签噪声、状态观测噪声或过程噪声。全域有限范数表示观察不能代替单轨迹结论。
>
> 3. **长度。** 对位置编号、历史数量/干扰、幅度和衰减、训练损失与曝光、信息量和有限算法计算五类解释给出竞争假说。先冻结权重：相同晚期 query、相同窗口内容仅换位置编号；保留序列布局只改合法 mask；全轨迹合法幅度缩放并重建全部派生特征；零轨迹只报绝对输出；必要时固定某层 Q/K/V。指出 BOS、索引、窗口、感受范围、缓存与秩的混淆。审计尺度等变包装的适用域及其不能消除时间衰减的边界。再提出不超过六个初筛训练配置，分开位置、损失、尺度和曝光变化。旧 128 已用于开发；锁定候选后用新 Q、新方向和 256/512 确认。报告宏 NMSE、能量加权 NMSE、RMSE/MAE、冷启动、全位置、失败、噪声与实际预算。不要默认某种位置编码必胜。
>
> **文献要求。** 先对读 Sander–Peyré arXiv:2410.03011v2 的 §3.1、Eq.7、Prop.4、A.3 Eq.11、A.8 Eq.14；再与 Hilbert/循环/随机 Kaczmarz、核归一自适应算法以及长度外推的一手论文逐式比较。每项外部判断给原文 URL、节号、假设及与本任务不符之处。公开检索只使用通用技术词和已公开论文名，不上传或把私稿、未发表公式及实验结果发到公网搜索。
>
> **输出。** 先给一页“哪些判断可靠、哪些应撤回或降级、哪些最值得推进”；再给来源化的理论状态表、至多三条主线和每线一个最小可证伪工作包。最后给必要证明/反例、代码阅读定位、确认协议及贡献定位。每条项目判断引用准确 commit/path/function 或 Notion 章节；将原稿已证、后补完整证明待审、正式实验、本轮候选和待做实验分栏。不得用泛泛方向替代可执行问题，也不要为了预期正结果扩大扫描。若发现负结果或反例，说明它会改变论文哪一句话。
>
> 本次交付是研究审查、证明或反例，以及最小实验方案。请清楚区分已经完成的检查与建议执行的工作。

## 来源链接

### 项目材料

文中 GitHub 链接均指向本次固定实验提交；Notion 链接是动态研究页面，本文按 2026-11-29 读取的状态记录补证与待审事项。[原稿历史版本入口](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)另行保留，不能以提交较新推断其中每份理论综述也已同步。

[P03]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/paper/sections/03_main_results.tex
[P06]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/research_materials/theory/06_recovery.md
[P08]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/research_materials/archive/round-04/T1A/proof.md
[N02]: https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05
[N03]: https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d
[N05]: https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43
[N06]: https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd
[NA]: https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2
[NV]: https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa
[E00]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md
[E01]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md
[E02]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md
[E03]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md
[E04]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/primary_table.csv
[E05]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/paired_contrasts.json
[E06]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv
[E07]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_refs_002/lock.json
[E08]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv
[E09]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/weights_index.csv
[E10]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/weight_replay.csv
[E11]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/replay_angles_001/summary.json
[C01]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py
[C02]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py
[C03]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_engine.py
[C04]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_refs.py
[C05]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_eval_stats.py
[C06]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_eval_readme.md
[C07]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/m1r1_periodic.py
[C08]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/README.md
[C09]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/m2.py
[C10]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/m3_core.py
[C11]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/m3_precision.py
[C12]: https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_eval_data.py

### 公开文献

逐篇用途与节号见附录 F。Richard 等使用的是原论文 PDF 正文镜像，出版标识为 [DOI:10.1109/TSP.2008.2009895](https://doi.org/10.1109/TSP.2008.2009895)，不以镜像站摘要为证据。Censor 等的机构记录可核，另保留[作者站扫描原文](https://math.haifa.ac.il/yair/numermath1983reprint.pdf)与 [DOI:10.1007/BF01396307](https://doi.org/10.1007/BF01396307)，供继续完成正文与公式比较。

[R01]: https://arxiv.org/html/2410.03011v2
[R02]: https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=
[R03]: https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf
[R04]: https://cris.haifa.ac.il/en/publications/strong-underrelaxation-in-kaczmarzs-method-for-inconsistent-syste/
[R05]: https://scispace.com/pdf/online-prediction-of-time-series-data-with-kernels-4gl1xax7k9.pdf
[R06]: https://hybrid.soe.ucsc.edu/sites/default/files/preprints/279.pdf
[R07]: https://ofir.io/train_short_test_long.pdf
[R08]: https://papers.neurips.cc/paper_files/paper/2023/file/4e85362c02172c0c6567ce593122d31c-Paper-Conference.pdf
[R09]: https://aclanthology.org/2023.acl-short.161.pdf
[R10]: https://proceedings.neurips.cc/paper_files/paper/2022/file/fb7451e43f9c1c35b774bcfad7a5714b-Paper-Conference.pdf
[R11]: https://aclanthology.org/2020.tacl-1.11.pdf
[R12]: https://proceedings.mlr.press/v202/von-oswald23a/von-oswald23a.pdf
[R13]: https://arxiv.org/html/2211.15661v3
[R14]: https://www.math.ucdavis.edu/~strohmer/papers/2007/kaczmarz.pdf
[R15]: https://epubs.siam.org/doi/10.1137/S0895479893256347
[R16]: https://arxiv.org/pdf/2210.02602

