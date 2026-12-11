Here is the result of "fetch" for the Page with URL https://app.notion.com/p/425b41f6f15281afa383d702658bc28f as of 2026-12-07T15:44:06.394Z:
<page url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f" icon="🧭">
<ancestor-path></ancestor-path>
<properties>
{"title":"CKD 研究总纲"}
</properties>
<iconMetadata>{"type":"emoji","emoji":"🧭"}</iconMetadata>
<content>
更新：<date start="2026-12-07" />。

<callout icon="📌" color="blue_bg">
上轮六项首线任务已完成并经独立审计；本轮覆盖原八项剩余任务及全部登记审计扩展，共 62 项验收合同。时间与费用不设人为上限，一次启动后内部持续推进。当前执行入口：<mention url="https://app.notion.com/p/42fb41f6f15281769e6ef2fb95f772f7">🎯 2026-12-07｜CKD 全剩余精确理论攻关计划（一次启动）</mention> · <mention url="https://app.notion.com/p/42fb41f6f1528192ac69cb972ae2ebb8">▶ CKD 全剩余任务｜一次启动提示词</mention>。历史阶段入口：<mention url="https://app.notion.com/p/42fb41f6f152817f9283ee26775b0e89">🎯 2026-12-07｜精确 CKD 下一轮计划与 Swarm 分工</mention> · <mention url="https://app.notion.com/p/42fb41f6f1528183a9f5cc58bc9d0191">🧩 Swarm 任务卡全文｜A、B、C 三条线</mention> · <mention url="https://app.notion.com/p/42fb41f6f1528100b63cd468d27415e8">▶ 启动提示词、续轮提示词与审查交付规程</mention>。

成果依据：<mention url="https://app.notion.com/p/42fb41f6f152818bae77c86061447183">🔎 2026-12-07｜L1–L4 与收敛独立复核</mention> · <mention url="https://app.notion.com/p/42fb41f6f15281ecad9cde9dad4a531e">📐 勘误与补证全文｜B 修复、L4 加强、L3/C3 条件</mention> · <mention url="https://app.notion.com/p/42fb41f6f15281d0b271d177789a1db9">📌 当前可信基线与 E01–E12 勘误清单</mention>。
</callout>

<b>研究主线是二阶 CKD 自身：算法在拟合什么，怎样从预测走到可见恢复与完整恢复，收敛需要哪些信息、观察和计算条件。</b>

预测预算、静态／动态分解与声明域内的 L1–L4 已有完整推导和独立复核。单频守恒可见率、球内独立重启的完整均方率已经成立；matched row(source) 的联合深度错误式已有完整修复。下一轮继续无噪、精确算术：合入勘误，研究多频定量率、真实轨道传播、L4 更紧保证及必要性边界。可靠计算与含噪理论仍单列后续阶段。

普通 Transformer 的已有实验完整保留，作为实现与应用证据；其补充实验已经收尾。

<b>当前阶段决定：</b>阶段顺序已确定：第一阶段只推进无噪声、精确算术下的二阶 CKD 收敛与 L1–L4，并保留精确有限深度的联合 $T,L$ 问题。第一阶段核心问题经独立复核、达到完成标准后，再启动第二阶段的含噪研究与有限精度理论。现有噪声、精度材料保留；高精度数值核验仍可用于保证本阶段证据可信。 具体任务、独立复核和本地 Swarm 安排见第 8 章。

两份完整报告：[Gemini Word 原件](https://github.com/AlexenderSokolov/CKD_paper/blob/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06/01_Gemini_CKD_Theory_Convergence.docx) · [逐项数学审查全文](https://github.com/AlexenderSokolov/CKD_paper/blob/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06/02_CKD_Mathematical_Review_Full.md)。当前采用的判断见<mention url="https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036">专题 C｜理论审查与命题路线</mention>；具体分工见<mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention>。

```mermaid
flowchart TD
  A["二阶动力学与固定 CKD 目标"] --> B["目标可实现性与 L1 预算"]
  A --> C["完整误差的静态／动态分解"]
  C --> D["静态：历史是否覆盖目标"]
  C --> E["动态：可见方向是否学完"]
  D --> F["L3：同一完整目标恢复"]
  E --> F
  E --> G["L2：可见恢复及其定量率"]
  F --> H["L4：完整目标的观察复杂度"]
  B --> I["第一阶段：精确长度与深度"]
  I --> J["Attention 实现及应用检验"]
```

<toggle heading="h2">
按章节阅读完整推导

| 章节 | 阅读目的 |
| --- | --- |
| <mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜问题设定与 CKD 方法</mention> | 数据时序、统一符号、完整算法 |
| <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜固定点的目标机制</mention> | 有效标签、归一化、最后有限步命题 |
| <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">03｜预测预算与一致性</mention> | 预测保证、噪声能量账与信息条件 |
| <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">04｜二阶共享几何与统一预算</mention> | 共同度量和适用系统族 |
| <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">05｜Attention 实现、深度与整体保证</mention> | 逐层构造、有限计算和训练网络证据 |
| <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复</mention> | 四层目标、静态／动态缺口、重启与定量率 |
| <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">07｜实验结果与证据</mention> | 全部实验阶段、原始结果与当前结论 |
| <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention> | 核心理论工作包、依赖与完成标准 |

<mention url="https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036">专题 C｜理论审查与命题路线</mention>：两份研究报告逐条对照与采用边界。
</toggle>

## 1. 先固定研究对象

对同一个二阶系统，$x_{t+1}=A_1x_t+A_2x_{t-1}$，输入 $z_t=(x_t,x_{t-1})$，物理规律 $B=[A_1\ A_2]$。给定固定核，$W_g$ 是预先指定的物理目标表示，$W_N$ 是吸收历史标签后的 CKD 算子。恢复结论始终比较同一个 $W_g$。

这套对象允许两种合法观测：沿一条轨迹继续收集标签；或保持同一系统，独立准备新的初始状态对并读取下一状态。增加新标签、重放旧数据、增加固定前缀层数和训练网络是不同操作，资源在第 1、8 章分别计数。

## 2. CKD 在做什么，用一句人话怎样说

<b>CKD 用历史上已经揭晓的预测误差，按状态对的相似程度，修正各位置的预测。</b> 例如历史上某一状态对与当前很相似，而那一位置过去预测偏低，这条历史误差就会推动当前预测向上修正。

把同一前缀的因果权重记为 $\mathsf A$，严格过去部分记为 $\mathsf A_<$，已经揭晓的标签放入 $Y$。固定前缀的迭代是

$$
V^{\ell+1}=V^\ell-\eta\bigl(\mathsf A V^\ell-\mathsf A_<Y\bigr),\qquad
\mathsf A V^*=\mathsf A_<Y.
$$

$\ell$ 是计算层数，$V^*$ 是这段历史对应的精确固定点。在线视角则每揭晓一个标签，更新一次特征算子 $W_N$。<b>计算更多层、得到更多已揭晓标签、用更多训练样本训练网络，是三种不同操作。</b>

完整定义和推导见 [理论基线](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md)。

### 预测准确和恢复规律，原来分的四层

| 层级 | 实际在问什么 | 当前理论状态 |
| --- | --- | --- |
| L1 自然轨迹预测 | 沿这条轨迹继续走，下一步能否预测对？ | 加权预算与有界自核下绝对一致性通过；修正有限步／极限和充分条件措辞。真实族内末步与相对条件继续研究 |
| L2 可见空间恢复 | 历史展示过的方向，是否都学对？ | 守恒定性恢复与固定单频显式可见率通过；多频定量、单频对数损失和同域下界进入下一轮 |
| L3 指定完整算子恢复 | 预先指定的完整规律是否恢复？ | i.i.d. 单行重启完整恢复已证；目标适配判据为目标伴随值域包含于可访问空间。开集支撑是充分条件，非必要条件 |
| L4 同一完整目标的恢复率 | 达到指定精度需要多少观察？ | 固定白化球均匀重启的完整均方率已证；复核新增可调指数界。有限样本常数、端点、最优性和分布推广继续研究 |

四层是不同强度的研究目标。一个模型在某条轨迹上预测准确，往往只检验了其中很少的方向。我们已给出相同历史上“自然预测接近零误差，冻结系数仍有明显偏差”的例子，并用查询新初态把这种差别直接测了出来。[恢复理论](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/05_operator_recovery.md) · [冻结查询](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/01_recovery_queries.md)

## 3. 理论主线目前有哪些实质成果

### 3.1 先问算法实际拟合什么

归一化会改变有效标签。source 规则对应物理标签 $y_t$；raw 规则对应自核加权的有效标签 $\kappa_ty_t$，读出还要按当前自核还原。整行同步缩放可以保留固定点，同时改变有限层的计算过程。

因此，一个持续残差可能来自目标根本不在特征能表达的范围里，也可能来自只算了有限层，或来自实际浮点计算。我们已经用周期相容性判据和六周期精确公式把这些原因分开。M1 的 288 个周期、幅度和相位组合中，source 有 288 格相容，raw 有 96 格相容；变自核本身并不能单独判断成功或失败。[目标与表达范围](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/02_target_compatibility.md) · [M1 原始结果](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/m1r1_full/RESULTS.md)

### 3.2 有一条完整的正面结果

在守恒主族 $a=1$ 上，不同未知 $Q$ 共用

$$
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}.
$$

对归一化到共同能量壳的状态对，可以预先选择同一个指数核几何，得到对这一族系统统一的预测预算。满足特征、边界、分母与读出条件的双头 Attention 可以逐层实现 CKD。精确算术中选择随前缀增长的足够深度，可把固定点的预测保证接到这个 Attention 构造上。

这条结果回答“什么条件下 Transformer 型计算能够执行这套预测规则”。普通网络训练后是否具有相同计算，需要下面的实证单独回答。[定义与共享几何](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md) · [M2 检验](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/m2_formal/RESULTS.md)

### 3.3 有限深度、浮点和噪声各自有清楚的位置

| 问题 | 已得到的认识 | 当前研究安排 |
| --- | --- | --- |
| 数值稳定性 | 精确递推可以中途放大，浮点路径另添误差；已建立四项误差账和 CPU 对照 | 第二阶段 WP8：无噪核心验收后，按实现建立足够精度条件 |
| 深度收敛 | 固定前缀的收敛、固定四层的误差、增加上下文的预测，是不同问题；指定交替轨迹已有逐长度严格证书，误差可随层数反弹 | 第一阶段 WP5：精确算术的非周期联合长度与深度 |
| 恢复 | 未见方向留下静态缺口；已见方向也可能因访问顺序和更新方式留下误差 | WP2–7：动态、静态、同目标速率 |
| 噪声 | 过程创新与观测误差改变不同对象；严格稳定单轨的新增读数可能信息有限，独立重启可增加区分信息 | 第二阶段 WP9：无噪核心验收后，先确定噪声入口与恢复目标 |
| 长度 | 普通模型在超出训练长度后确实退化；冻结干预显示位置敏感性，但目前没有完成一种经确认的修复方案 | 已有应用诊断保留；CKD 联合深度另按 WP5 |

一个具体深度例子：对指定交替轨迹，$63\le T\le256$ 的四层误差已有完整整数区间证书；$T=64$ 时第 4 层达到 1% 容差，第 5 层失标，第 8 层再次达标。一个具体恢复例子：R1 在 399 次更新后自然下一步误差小于 $4.8\times10^{-11}$，冻结系数误差仍为 0.121–2.010；同历史 OLS 则接近机器精度。两个例子都把“看起来已经成功”拆成了可检查的具体问题。

噪声部分的后续复核还发现：原 BCLS 只要求去偏 Gram 正定就求逆，在连续高斯设定下会产生无穷的有限样本平方风险。因此保留其有限运行统计和一致性结论，并撤回把该统计解释为有限总体 MSE 的用法。[有限计算](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/03_finite_depth.md) · [数值误差](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/02_numerics.md) · [噪声证明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/06_noise_information.md) · [后续风险修订](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md)

### 3.4 两份报告复读后，哪些内容进入正文

| 核心问题 | 采用的实质内容 | 尚未解决的部分 |
| --- | --- | --- |
| 单遍为什么可能失败 | 有限平方路径变化给出可见残差下界；非平凡 Schur 稳定线性轨满足动态失败条件 | 相对 L1 平台、发散族中指定物理目标的普遍分类 |
| raw 到底能拟合什么 | 全域增长障碍、有限点与壳可表示、回归方向上的齐次归纳 | 一般非周期输入域的完整分类 |
| 覆盖是否足够 | 有限球壳 Bessel–Gram 精确式；无限壳正反例；精确等差临界列的正缺口补证 | 一般不规则无限壳与实际方向采样的分类 |
| 完整恢复如何做到 | 同系统开集支撑 i.i.d. 单行重启，接有效序列定理得到完整 HS 收敛 | 同一完整目标的显式恢复率，相关多步重启协议 |
| 速率与深度 | 保留 Clark 截断、MV 窗口及 Haar–Bessel 粗联合递推这些好设计 | 所有常数、量词、频率边界与数值实现仍须逐项验收 |

正文附条件和推导。报告 A 的强结论没有整批接收；报告 B 对 C1、回归方向及两个局部桥梁的过度否定也作了纠正。逐条对照见 <mention url="https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036">专题 C｜理论审查与命题路线</mention>。

## 4. 保留已有设计与实验成果

已有数据生成、模型结构、训练协议、冻结响应、独立确认以及原始图表均保留。以下按用途折叠，便于先读核心理论，再查应用证据。

<toggle heading="h3">
原有研究与实验总图

![研究地图](https://raw.githubusercontent.com/AlexenderSokolov/CKD_paper/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/docs/figures/ckd_research_map.png)
</toggle>

<toggle heading="h3">
数据、模型与训练协议

### 已有数据与模型的完整设计

我们研究一个有已知真值的序列预测问题。普通 Transformer 的主实验中，每个时刻的状态 $x_t$ 是四维向量，下一步同时依赖当前和前一步：

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}),\qquad y_t=x_{t+1}.
$$

主要实验使用下面这族系统：

$$
A_1=a\tau(Q-I),\qquad A_2=a^2Q,\qquad Q^\top Q=I,\qquad \tau=0.4.
$$

每个系统有自己的矩阵 $Q$。网络读到状态序列，预测下一状态；真实 $Q$ 留在数据生成器和评分端。这样，我们既知道正确预测是什么，也能计算“改变某段输入时，物理规律要求输出怎样变化”。

固定能量组 T\_CONST 取 $a=1$、初始共享能量为 1。变幅衰减组 T\_VAR 使用 $a\in\{0.98,0.995,1\}$、初始幅值 $u\in\{0.5,1,2\}$ 的九种组合。训练、验证、测试分别有 256、64、128 个互不重叠的系统；训练长度为 16、32、64。测试使用真实已知历史逐步预测；这些成绩属于单步预测，不能当作自由运行很多步的滚动预测成绩。

数据与模型的原始定义见 [train\_data.py](https://github.com/AlexenderSokolov/CKD_paper/blob/main/experiments/route_a_local/train_data.py)、[train\_models.py](https://github.com/AlexenderSokolov/CKD_paper/blob/main/experiments/route_a_local/train_models.py)，原始训练协议见 [locked\_spec.json](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/training/prereg/locked_spec.json)。

### 普通 Transformer 长什么样

主模型有 4 层、每层 4 个注意力头、隐藏宽度 64，使用因果注意力、前置 LayerNorm、GELU 前馈层、残差连接和正弦位置编码。raw 模型逐个读取四维状态；pair 模型逐个读取八维状态对。普通 raw 和 pair 分别约有 20.06 万、20.09 万个参数。

这里的 raw / pair 命名网络的输入格式；后文 row(raw) / row(source) 命名 CKD 的权重规则。

```mermaid
flowchart TD
    X["状态序列 x₀…xₜ"] --> R["raw：每个 token 一个状态"]
    X --> P["pair：每个 token 一个状态对"]
    R --> E["输入映射＋正弦位置编码"]
    P --> E
    E --> B["4 层因果 Transformer"]
    B --> O["线性读出：预测 xₜ₊₁"]
    Y["真实下一状态"] --> L["训练时计算预测损失"]
    O --> L
```

<b>这些是专门在动力系统数据上训练的普通架构模型。</b> 本研究尚未把同样结论推广到自然语言任务或大语言模型。原始实验共有两组数据、七种模型、每种五个正式种子，即 70 份正式训练权重；另有 84 次学习率先导运行。后续各轮沿用冻结权重。mechanism fit 只在独立开发面板上为 CKD 参照选择核温度 $\beta$ 和四步迭代步长 $\eta$。

| 对象 | 怎样得到 | 在研究中的作用 |
| --- | --- | --- |
| 显式 CKD | 按数学公式直接设定 | 让理论、实现和实验有同一个可计算对象 |
| Tied 模型 | 两头、四次共享迭代，Q/K/V 等参数经过训练 | 观察训练怎样改变 CKD 型计算；其中 tied\_exact 指初始化方式 |
| 普通 raw / pair Transformer | 标准注意力与前馈层经过预测任务训练 | 检验 CKD 对普通模型行为的解释力 |
| OLS、KRR、已知 $Q$ 参照 | 各自按规定信息做预测或响应计算 | 区分任务本身、信息优势与具体算法的作用 |
</toggle>

<toggle heading="h3">
全部实验阶段及其实际发现

### 已完成实验与结果脉络

下面按研究问题组织各阶段。协议、原始数据和复核保留在相应目录，正文只保留判断所需的结果。

| 阶段 | 实际完成的工作 | 核心收获 | 证据入口 |
| --- | --- | --- | --- |
| 基础检验与训练 | M1 归一化、M2 共享几何、M3 深度精度、R1 恢复；两数据臂、七模型、五种子 | 核实理论对象；获得 70 份已训练权重，明确短程预测、长度与噪声表现 | [原始实验](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/README.md) |
| T0–T7 理论补强 | 统一定义、目标、浮点、深度、恢复、噪声及证明台账 | 把前述问题变成可复核的命题、反例与适用条件 | [理论材料](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/00_overview.md) |
| N0–N7 后续检验 | 权重验收、冻结查询、CPU 数值、逐长度证书、位置干预、第二滞后与噪声信息 | 证明、真实权重和具体读出开始对齐；也发现 Tied 训练后偏离精确更新 | [结果复核](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md) |
| 聚焦先导 E1/E2 | 30 份 Tied 结构审计；普通 pair 与 CKD 的合法/只读查询 | 两类结构偏差会配合抵消；规定四步 CKD 与普通模型响应有差距 | [先导结果](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Focused_Pilot_Results_2026-12-05.md) |
| CKD 参照拟合 | 开发 32 个系统、确认 64 个系统；拟合 $\beta,\eta$；分离输出幅度调整 | 小自由度拟合改善响应对应，但普通模型整体拟合仍不足 | [拟合分析](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Mechanism_Results_Analysis_2026-12-05.md) |
| 普通模型四格分析 | raw / pair 各五个冻结种子；32 个确认系统，每系统 8 初态 | 历史主响应有稳定对应；当前项和交互失配 | [四格分析](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Ordinary_Results_Analysis_2026-12-05.md) |
| 最后归一化对照 | 保持权重、参数、四步不变；旧面板复算＋另 32 个新系统；比较两种行归一化 | row(raw) 未改善，主要误差反而增大；保留 row(source)，停止扩展 | [收尾报告](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md) |

### 原始训练已经说明什么

在 $T=32$ 末八步、逐轨迹平均 NMSE 口径下，普通 raw 的 T\_CONST / T\_VAR 成绩为 0.00546 / 0.01555；CKD 初始化后训练的 Tied 为 0.11180 / 0.27063。同历史因果 OLS 在这些无噪线性任务上接近机器精度。普通网络确实学会了较好的预测；“预测得好”仍需进一步分解，才能解释它怎样用历史。

长度方面，训练已包含 64，真正超出训练范围的是 128。普通 raw 在 T\_CONST 的 NMSE 从 $T=64$ 的 0.005345 升至 $T=128$ 的 1.148604。T\_VAR 的原单位误差也明显升高，较大的宏 NMSE 又被低能量轨迹进一步放大。后续位置/历史干预是诊断，尚未完成一个独立确认的长度修复。[训练与长度结果](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/train_eval/results/summary.md) · [长度原表](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/train_eval/final_review/length_generalization.csv)

### 训练后的 Tied 提供了什么桥梁

Tied 的结构最接近 CKD，因此可以测真实的两头权重和值映射。训练后它们会变化；其中两项偏差还可能互相抵消。固定能量先导里，单独恢复值配对或来源配对，任务误差都增加较多；联合恢复的增量只有约 0.0118。进一步的向量分解把这种抵消写成了有限四步的精确传播式。

这说明训练可能优化某个有限步计算过程。两份随机初始化训练权重在四步时输出有限，重复 32 步时却实际失稳；CKD 初始化模型的任务误差也可能在四步以后回升。这条结果帮助解释“训练得好”与“不断迭代会收敛”之间的区别。[先导](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Focused_Pilot_Results_2026-12-05.md) · [有限步分析](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/ckd_mechanism_fit_20261205/finite_step_proposition.md)
</toggle>

<toggle heading="h3">
四格响应分析与两批独立确认

### 四格响应的设计与发现

从同一系统选两个初态，得到两段合法历史 $H_0,H_1$ 和各自当前状态 $c_0,c_1$。用同一个冻结网络计算四种组合 $f_{ab}=f(H_a,c_b)$。raw 模型每次都走完整原生因果前向，输入到 $x_{32}$ 为止，预测 $x_{33}$；答案从不放进输入。各格均从自己的完整输入重建状态对和已揭晓标签，因此当前状态同时用于末位查询和最近的历史标签。

|  | 当前 $c_0$ | 当前 $c_1$ |
| --- | --- | --- |
| 历史 $H_0$ | $f_{00}$：原来的合法序列 | $f_{01}$：人工交叉拼接 |
| 历史 $H_1$ | $f_{10}$：人工交叉拼接 | $f_{11}$：另一条合法序列 |

四个输出可精确拆为平均输出、平均历史效应 $\bar H$、平均当前效应 $\bar P$ 和交互 $I$：

$$
\bar H=\frac{(f_{10}-f_{00})+(f_{11}-f_{01})}{2},\quad
\bar P=\frac{(f_{01}-f_{00})+(f_{11}-f_{10})}{2},\quad
I=f_{11}-f_{10}-f_{01}+f_{00}.
$$

人话是：<b>换一段历史会怎样，换当前输入会怎样，两者合在一起是否还有额外变化？</b> CKD 和普通 Transformer 都收到相同输入，比较的是这些输出变化。

人工交叉项有助于分开作用，但可能离开原生动力学轨迹；历史切换又包含前一步 $x_{31}$ 的切换。因此这个实验测的是规定四格干预中的功能响应，不能直接命名为长程记忆识别能力或某个注意力头的内部因果作用。

### 两批独立系统给出的结论

以下为普通 raw 的确认结果。相对响应误差 $R$ 是“CKD 响应与网络响应之差的总体长度 / 网络响应的总体长度”，越小越接近；它不是分类错误率，也不是已解释机制的百分比。

| 响应 | 第一批 32 系统：row(source) $R$ | 第二批 32 系统：row(source) $R$ | 第二批方向余弦 | 解释 |
| --- | --- | --- | --- | --- |
| 历史 $\bar H$ | 0.427 | 0.412 | 0.914 | 主要方向有稳定对应，幅度和细节仍有差距 |
| 当前 $\bar P$ | 0.648 | 0.654 | 0.763 | 对应较弱 |
| 交互 $I$ | 2.186 | 2.166 | 0.200 | 方向和幅度均明显失配，CKD 交互偏大 |

第一批中，拟合后的历史响应误差从基础 CKD 的 0.606 降至 0.427；只调整输出幅度的控制为 0.541。两种对照均支持核温度与步长带来额外对应。pair 辅助模型给出接近的结果。新面板使用相同旧参数，没有再次拟合。

<b>这已经构成 CKD 分析普通 Transformer 的具体证据：它刻画了一个明确、可重复的响应分量，也指出了误差集中在哪里。</b> 其中历史效应本身又大多沿着物理任务决定的方向变化。知道真实 $Q$ 的线性参照，在两批历史响应上的误差为 0.187、0.201，比当前 CKD 更小；去掉这部分物理响应后，CKD 对网络特有偏差的匹配仍较弱。已知 $Q$ 的参照拥有额外信息，适合用来识别“任务共同结构”，不能直接用来判定未知系统算法的优劣。

交互的相对误差最大，也不等于它贡献了全部误差。第一批 raw 的四格中心化输出能量中，历史、当前、交互约占 73.4%、25.8%、0.85%；CKD 对应误差能量中约占 47.4%、38.2%、14.4%。交互很小却被相对放大，修正它也不能消除历史与当前项的主要差距。[四格结果与能量分解](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Ordinary_Results_Analysis_2026-12-05.md)
</toggle>

<toggle heading="h3">
最后归一化对照及应用实验的结束条件

### 普通 Transformer 补充实验的收尾依据

最后只换一个选择：row(source) 的打分含源状态能量校正，row(raw) 去掉该校正。训练权重、CKD 核温度、步长和四步深度都不变；另生成 32 个独立系统、每系统 8 个初态，计算 5,120 个新的网络端点。

| 第二批普通 raw | 保留的 row(source) | 候选 row(raw) | 候选相对变化 |
| --- | --- | --- | --- |
| 历史响应 $R$ | 0.412 | 0.515 | 变差 25.1% |
| 当前响应 $R$ | 0.654 | 0.797 | 变差 21.9% |
| 交互响应 $R$ | 2.166 | 2.393 | 变差 10.5% |

历史效应的配对误差增量 95% 区间为 $[0.081,0.125]$，五个训练种子都变差。pair 辅助组也给出相同方向。

![最后的归一化对照](https://raw.githubusercontent.com/AlexenderSokolov/CKD_paper/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/reviews/2026-12-05/CKD_Closeout_Results_2026-12-05.png)

配套有限步命题还证明：在这个恒能量设计中，两个规则的所有历史行相同；合法当前状态仍在同一能量壳上时，整个有限步输出也相同。两者只在交叉拼接改变末槽能量后产生差异。实验因此回答了“这个归一化改动能否改善当前响应解释”，并得到明确否定结果。

<b>决定：保留 row(source)，结束普通 Transformer 补充实验线。</b> 此后不因某个分量仍有误差就自动追加核搜索、层数、模型或新训练。原定目标是检验 CKD 能否对普通模型给出有用分析；现有结果已经能交代其有效部分和边界。[完整收尾报告](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md) · [有限步命题](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_notes/ckd_closeout_2026_12_05/theory_note.md)
</toggle>

## 5. 接下来怎样推进，怎样判断完成

| 顺序 | 做什么 | 要交付什么 |
| --- | --- | --- |
| 第一阶段：基础封存 | 统一对象、状态和已有短证明 | 可直接复核的命题总表，明确每条假设、目标与范数 |
| 第一阶段：核心恢复 | 规范 C1–C3 与重启 L3；分别推进可见率和完整 L4 | 声明范围内的成功条件、失败边界与定量结果；未闭合问题保持开放 |
| 第一阶段：精确有限计算 | 验收 Haar–Bessel 粗联合界与严格过去边界 | 可检查的 $T,L$ 条件；不要求本阶段发展精度理论 |
| 第二阶段：有限精度与含噪 | 第一阶段验收后，选择具体实现、噪声入口及恢复目标 | 准备／舍入传播、噪声注入、风险或一致性的条件性命题 |

本轮交付可以是定理、严格反例或明确剩余引理；仍有未闭合核心问题时，只标记“本轮停止，无噪研究继续”。无噪阶段完成须通过第 8 章 G0–G3，之后再进入第二阶段。应用实验收尾不替代 L1–L4 的理论完成。计划、依赖、必要数值核验和最终成稿标准见 <mention url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">08｜理论研究计划与完成标准</mention>。

## 6. 材料与复现入口

| 想检查什么 | 从哪里进入 |
| --- | --- |
| 一次看全代码、数据、权重和复算边界 | [复现总说明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/REPRODUCE_20261205.md) |
| 每个归档文件来自哪里、是否原字节复制 | [整合清单](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/INTEGRATION_MANIFEST_20261205.json) |
| 原始 70 份模型权重 | [权重索引](https://github.com/AlexenderSokolov/CKD_paper/blob/main/runs/route_a/train_eval/final_review/weights_index.csv) |
| 最后一轮原始数组、汇总与判定 | [closeout](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_notes/ckd_closeout_2026_12_05/README.md) |
| 可用于论文的实验文字 | [实验段落](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Paper_Experiment_Section_2026-12-05.md) |

原始训练的全部 <code>.pt</code> 优化器快照和逐批大文件不在此次本地交付材料中；70 份冻结推理权重、本轮各阶段实际保存的端点/向量/结果、生成器、种子划分和封存哈希已分别归档。旧训练数据生成器在当前环境中生成的 QR 矩阵与原封存 SHA 不一致，不能将其生成物当作原始数据原件。复现总说明明确区分字节一致的材料、可按协议再生的数据和仍需原始档案的部分。

<toggle heading="h3">
章节与专题

<page url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">
01｜问题设定与 CKD 方法
</page>

<page url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">
02｜固定点的目标机制
</page>

<page url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">
03｜预测预算与一致性
</page>

<page url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">
04｜二阶共享几何与统一预算
</page>

<page url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">
05｜Attention 实现、深度与整体保证
</page>

<page url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">
06｜预测与算子恢复
</page>

<page url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">
07｜实验结果与证据
</page>

<page url="https://app.notion.com/p/426b41f6f15281e68403f10131caccf0">
08｜理论研究计划与完成标准
</page>

<page url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">
专题 A｜周期相容性与稳态残差
</page>

<page url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">
专题 B｜实例与反例详算
</page>

<page url="https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036">
专题 C｜理论审查与命题路线
</page>
</toggle>

<page url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">
参考资料与原始材料
</page>
</content>
</page>
