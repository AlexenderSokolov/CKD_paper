# 二阶 CKD 理论任务：背景、研究规格与完整来源

这份附件供新的 Work 任务独立阅读。执行计划见同包 **CKD_Theory_Work_Plan_2026-11-30.md**；启动提示词见 **CKD_Work_Prompt_2026-11-30.md**。

## 研究规格

**主线：** 用二阶因果核下降分析 Transformer 的下一步预测。物理系统为

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}).
$$

**本轮范围：** 复核现有证明和候选推导，研究目标可实现性、有限精度、实际任务深度、算子恢复及噪声条件；产出完整候选理论、独立复核与后续实验方案。小规模 CPU 符号／高精度计算服务于具体数学核对。新的网络训练与大规模实验留待成果回传后的讨论。

**作者希望得到：** 精确陈述及条件、完整证明或反例、清楚的未解决问题，以及下一步理论／实验的优先建议。理论以二阶 CKD 为中心；普通 Transformer 是需要连接和检验的研究对象。

**成果要求：** 新会话不需要猜测四层恢复、raw/source、row、direct/lifted、eta/omega 等含义；这些定义在计划第 2 节和来源 S01–S06 中。正文说人话、符号统一、短段落与图表；完整证明按主题保留。

## 来源和证据怎样使用

- S00–S13 是 2026-11-30 整理稿快照，包含完整证明。其“已建立／待复核／待研究”是来源状态；本轮每条采用结论另登记核验结果。
- R00–R04 是两轮外部建议的审查材料及交替轨迹推导原文，含已有推导、评价、反例和候选思路。它们提供任务线索；新的数学主张须核对原推导和原始文献。
- F00 固定 T1/T3 的准确数据、核、相位、初值、分母与候选结论；E02/E03 提供 M1 生成器和定向原表全文。
- E00–E01 与冻结实验提交 68dfcbe609d47c9437132970b9fb252772a807f4 对应。正式训练是 70 次、各 100 epochs；调参是 84 次、各 10 epochs。按固定提交追溯数字。
- 较早研究计划中的待选方案记录当时讨论状态。本轮执行对象和范围由当前任务计划与用户启动指令确定。
- 保留来源原文中的公式和证明；下文仅将 Notion 链接／折叠标签改为可读 Markdown。来源片段中提到的旧本地路径是出处记录，不作为新任务的依赖。

## 按任务阅读

| 任务 | 必读来源 | 核查重点 |
| --- | --- | --- |
| T0 | S00、S01、S10、S11、E00 | 定义、旧结论编号、证据版本与真实训练协议 |
| T1 | S02、S08、S09、F00、E02/E03 | 周期闭式和奇异值界已存在；新目标是指定例的局部量化 |
| T2 | S05、S09、R02、E00 | 精确递推、算术路径、BOS、逐层参照 |
| T3 | S05、S09、F00、R04 第 3 节 | source 常值反例、row 常值对照与交替轨迹候选 |
| T4 | S03、S04、S06、S11、R01 | REC-06/07/10、实际初误差、共同阻尼、可见空间 |
| T5 | S03、S07、R03 | 条件化、观测内生性、单轨信息、同预算重启 |
| T6 | S07、S13、R00、E01 | 已有现象、冻结接口、评分口径与后续实验 |
| T7 | 各任务实际产物与 S10/S11 | 独立复核、来源归属、论文主张和未解决问题 |

## 当前仓库入口

仓库：https://github.com/AlexenderSokolov/CKD_paper

已读取的默认分支基线是 02698c446bd0357e2626da279e547ed02c96d21f。Work 启动时记录自己的实际 HEAD。下列路径提供原稿和较早的理论整理；14 页最新整理没有逐字对应的仓库副本，因此本附件提供完整内容。

    paper/ckd_two_lag_revised.tex
    paper/sections/02_framework.tex
    paper/sections/03_main_results.tex
    paper/sections/appendix_core.tex
    research_materials/theory/
    research_materials/reference/proofs.md
    research_materials/reference/versions-and-open-questions.md
    docs/WORKFLOW.md

项目工作流区分 proposed、checked、coauthor-approved、paper-integrated。本轮产物可进入候选或独立核验阶段；作者和数学合作者审定重大论文主张。

## 完整来源索引

| 来源 | 内容 | 定位 |
| --- | --- | --- |
| S00 | 研究总纲 | [S00](#source-s00) |
| S01 | 01｜问题设定与 CKD 方法 | [S01](#source-s01) |
| S02 | 02｜固定点的目标机制 | [S02](#source-s02) |
| S03 | 03｜预测预算与一致性 | [S03](#source-s03) |
| S04 | 04｜二阶共享几何与统一预算 | [S04](#source-s04) |
| S05 | 05｜Attention 实现、深度与整体保证 | [S05](#source-s05) |
| S06 | 06｜预测与算子恢复 | [S06](#source-s06) |
| S07 | 07｜实验结果与证据 | [S07](#source-s07) |
| S08 | 专题 A｜周期相容性与稳态残差 | [S08](#source-s08) |
| S09 | 专题 B｜实例与反例详算 | [S09](#source-s09) |
| S10 | 论文成果与论证关系 | [S10](#source-s10) |
| S11 | 结论与证明索引 | [S11](#source-s11) |
| S12 | 参考资料与原始材料 | [S12](#source-s12) |
| S13 | 08｜研究问题与计划（上轮讨论稿） | [S13](#source-s13) |
| R00 | 两轮外部建议的综合审查 | [R00](#source-r00) |
| R01 | 恢复与几何审计：候选推导与逐项评价 | [R01](#source-r01) |
| R02 | 数值与长度审计：候选推导与逐项评价 | [R02](#source-r02) |
| R03 | 噪声审计：候选推导与逐项评价 | [R03](#source-r03) |
| R04 | 第一轮数值审计：交替轨迹的候选推导 | [R04](#source-r04) |
| F00 | T1 与 T3 的定向起点、索引和符号映射 | [F00](#source-f00) |
| E00 | 冻结实验总览 | [E00](#source-e00) |
| E01 | 冻结正式训练评测摘要 | [E01](#source-e01) |
| E02 | M1 原始周期生成器（冻结代码） | [E02](#source-e02) |
| E03 | M1 定向六周期原表（冻结 CSV） | [E03](#source-e03) |


---

<a id="source-s00"></a>

# S00｜研究总纲

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)。

**核心问题：用二阶 CKD 解释 Transformer 怎样利用历史进行预测，哪些条件使这种计算有效，以及它在恢复规律、有限计算、噪声和长度变化时遇到什么边界。**

二阶系统提供可以写清真实规律、控制历史信息的研究对象；CKD 提供可以逐步分析的学习规则；Attention 提供实现这条规则的网络计算。理论和实验围绕这三者的关系组织。

先看本页的研究地图，再按第 1–6 章阅读理论；已完成的实验集中在第 7 章，需要讨论的后续工作集中在第 8 章。

## 1. 研究地图：已经建立什么，问题落在哪里

实线表示已有的定义、推导或实验连接；虚线表示需要继续验证的桥梁。节点中的问题编号标出缺口，“拟”标出备选补法。I01–I07 在各章和研究计划中保持一致。

```mermaid
flowchart TD
  A["二阶动力学：状态对 z 与下一状态 y"] --> B["特征与目标｜I01：拟核对可实现性"]
  B --> C["CKD 固定点与在线投影更新"]
  C --> D["预测预算与共享几何"]
  C --> E["Attention｜I03·I04：拟对照精确递推与稳定实现"]
  D --> F["预测与恢复四层｜I02：拟检验冻结后的方向误差"]
  D --> G["指定深度的整体预测保证"]
  E --> G
  E -. "机制需要检验" .-> H["训练 Transformer｜I06·I07：拟作长度与通道配对干预"]
  F -. "冻结查询" .-> H
  N["I05 噪声：拟按预测目标与信息条件分别检验"] -.-> C
  N -.-> H
```

这张图中的“共享几何”给出一族可统一处理的二阶系统；“算子恢复”说明预测成功意味着掌握了哪些方向。两部分共同服务于二阶 CKD 对 Transformer 的分析。

## 2. 已有成果

| 研究环节 | 已经建立或完成的内容 | 阅读位置 |
| --- | --- | --- |
| 二阶问题与 CKD 方法 | 明确历史、当前输入和未见标签；给出 direct/lifted 两种输出及逐层等价、因果更新和唯一固定点 | 第 1 章 |
| 算法实际拟合什么 | 有效目标为 $h_t=\kappa_tc_ty_t$；source 与 raw 对应不同约束，整行同步缩放保留固定点；周期相容性解释持续残差 | 第 2 章、专题 A |
| 为什么预测能逐渐准确 | source 的精确残差能量恒等式；在可实现性和自核条件下得到累计预算与沿轨迹预测一致性 | 第 3 章 |
| 二阶结构带来什么 | 刻画共享 $G_\tau$ 的 companion 系统族，计算共同表示范数与预测预算 | 第 4 章 |
| 怎样成为 Attention 计算 | 双头因果实现、边界与分母匹配；满足对角稳定条件的步长保证固定前缀深度收敛；source 在精确算术、步长 $1$ 下至多 $T$ 层到达固定点 | 第 5 章 |
| 预测与恢复如何区分 | 物理矩阵、指定特征表示和网络函数分别定义；静态不可见误差与动态未恢复误差分解；周期与持续激励条件、合法二阶反例 | 第 6 章 |
| 已完成哪些实验 | M1 归一化、M2 共享几何、M3 深度与精度、R1 恢复与重放，以及两训练臂、70 次正式训练和长度、通道、噪声评测 | 第 7 章 |

实验依据为[已完成实验汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)和[训练评测汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/summary.md)。各项结果的具体条件、数值和数据入口放在第 7 章对应表中。

### 一条完整的正面理论结果

固定 $d$ 和 $0<\lvert\tau\rvert<1$，考虑未知 $Q\in O(d)$ 产生的二阶系统：

$$
x_{t+1}=\tau(Q-I_d)x_t+Qx_{t-1}.
$$

它们共用度量

$$
G_\tau=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix}.
$$

把非零初始状态对按该度量归一化到单位能量，采用相应指数核、source 规则和精确准备的特征，得到与 $Q$ 无关的累计预测误差预算。双头使用无行分母的 source 指数权重；在精确算术下取步长 $\eta=1$，并为长度 $T$ 选取深度 $L=T$，即可沿该守恒族的每条固定轨迹得到端点预测一致性。构造参数只依赖 $d,\tau$；所需深度随上下文长度增长。

证明由 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)、[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) 和 [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) 连成。固定深度、有限精度和训练所得模型的相应问题，分别在 I03、I04、I07 处理。

## 3. 当前问题：位置、已有依据和拟议补法

下表的“拟议补法”用于讨论；第 8 章写明依赖、判别标准和需要作者决定的选择。

| 编号与问题 | 在论证中的位置 | 目前知道什么 | 拟议补法 |
| --- | --- | --- | --- |
| **I01 目标与表达范围** | 选好特征之后、使用预测预算之前 | source/raw 的目标差异及有限周期相容性已有理论和 M1 证据 | 统一特征、标签、读出；以同周期近相容对照检验残差，非周期的共同表示问题另作可选扩展 |
| **I02 预测、恢复与恢复速度** | 从预测预算走向规律恢复 | 静态/动态误差分解、R1 与重放已说明覆盖和访问顺序的重要性 | 在选定目标和主系统族上组织冻结查询；决定研究物理矩阵还是指定核表示的恢复 |
| **I03 有限深度收敛** | 从固定点走向有限层 Attention | 稳定步长下的固定前缀收敛与 $L=T$ 构造已建立；A5 给出固定深度边界 | 指定误差容差后比较深度、步长和保固定点的求解规则 |
| **I04 数值稳定性** | 数学更新成为实际计算的环节 | M3 已观察到中间幅值和舍入误差放大；A5 部分终点仍可精确返回 | 对照精确参考、逐层残差、动态范围与最终预测；比较保留同一目标的稳定实现 |
| **I05 噪声** | 标签与输入产生方式，以及预测预算的假设 | 过程噪声和观测噪声已有分开评测；两者改变的目标和信息不同 | 先确定噪声位置及评分目标，再选择增益、估计或激励方案 |
| **I06 长度外推** | 训练范围与更长上下文之间 | T_VAR 的普通 raw Transformer 从 $T=32$ 到 $128$，原单位和能量加权指标均退化 | 对照上下文信息、位置变化、计算深度和信噪比，找出能够区分原因的最小实验 |
| **I07 训练机制与二阶信息** | 构造式 CKD 到训练 Transformer 的连接 | 训练、未见系统测试与通道干预已完成；不同模型响应存在差异 | 用冻结查询、二阶配对和一致通道干预核对功能，明确哪些行为符合 CKD |

数值稳定性与有限深度先决定计算结果是否可信；目标、覆盖和噪声决定结果应当如何解释；长度与机制检验把这些认识接回训练 Transformer。具体优先顺序由 [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0) 供作者审定。

## 4. 阅读目录

| 章节 | 阅读目的 |
| --- | --- |
| [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) | 统一符号、研究对象和完整算法 |
| [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) | 确定算法拟合的目标和归一化作用 |
| [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) | 建立预测保证及其假设 |
| [04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) | 理解二阶结构与公共度量 |
| [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) | 对齐网络计算、深度与精度 |
| [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) | 区分四层目标及恢复条件 |
| [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a) | 看已完成实验支持了哪一环、还留下什么问题 |
| [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0) | 按问题、依赖和判断标准讨论后续工作 |

专题 A 保留周期相容性的完整展开；专题 B 保留实例与反例详算。证明索引、原稿对应关系和原始材料由参考资料页进入。


<details>
<summary>展开原有完整推导</summary>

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
08｜研究问题与计划（讨论稿）
</page>

<page url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">
专题 A｜周期相容性与稳态残差
</page>

<page url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">
专题 B｜实例与反例详算
</page>

</details>


<page url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">
参考资料与原始材料
</page>


---

<a id="source-s01"></a>

# S01｜01｜问题设定与 CKD 方法

原始来源：[打开来源](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3)。

二阶动力学提供了一个可以逐步验算的 Transformer 预测任务。给定一条轨迹的历史，模型怎样把两个滞后状态用进下一步预测？因果核下降（Causal Kernel Descent，CKD）给出一种明确的计算规则。可以先求出它在每个位置的预测，再检验一组固定的 Attention 参数能否逐层实现这项计算。训练得到的模型是否采用同一规则，需要另外检验。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)



## 符号与读法

| 符号 | 在预测中指什么 |
| --- | --- |
| $x_t$，$z_t=(x_t,x_{t-1})$，$y_t=x_{t+1}$ | 当前状态、查询时可见的状态对，以及下一步才揭晓的答案。状态有 $d$ 个坐标。 |
| $A_1,A_2$，$B=[A_1\ A_2]$，$C$ | 线性二阶系统中，$Bz_t$ 产生下一状态，$Cz_t$ 还把 $x_t$ 移入下一对状态。 |
| $G_\tau,Q,a,\alpha$ | $G_\tau$ 衡量状态对的长度，$Q$ 选择族内的正交成员。训练任务中的 $a$ 与 $\alpha$ 分别指定阻尼和初始幅度。 |
| $\phi_t=\phi(z_t)\in\mathcal H$，$\kappa_t=K(z_t,z_t)$ | 核用特征内积比较两个输入，$\kappa_t=\lVert\phi_t\rVert^2$ 是当前特征的平方长度。 |
| $H,\mathsf{A},\mathsf{A}_{\rm src}$，$c_s,d_t$ | $H$ 存因果核值。$\mathsf{A}_{t,s}=d_t H_{t,s} c_s$ 给历史位置 $s$ 加权，其中 $c_s$ 调整来源列，$d_t$ 调整查询行。$\mathsf{A}_{\rm src}$ 表示只按来源自核校正。 |
| $T,L,\ell,\eta$ | $T$ 是前缀末位置，$L$ 是网络总深度，$\ell$ 是当前层，$\eta$ 是层间求解步长。在线更新若另用学习增益，记作 $\omega_t$。 |
| $v_t^\ell,u_t^\ell,V^\ell$ | 第 $\ell$ 层直接预测下一状态的 $d$ 维向量、预测下一状态对的 $2d$ 维向量，以及各位置直接预测按行堆成的矩阵。上标 $*$ 表示固定点。 |
| $r_t=y_t-v_t^*$，$h_t=\kappa_tc_ty_t$ | $r_t$ 用下一状态的物理单位计量预测误差。$h_t$ 是标签到来后，在线更新要求在当前特征上达到的值。 |
| $W_g,W_h,W_t,\theta$ | $W_g$ 是指定的物理标签表示，$W_h$ 表示有效标签。$W_t$ 是吸收这条轨迹前 $t$ 个标签后的估计。$\theta$ 是执行预测的网络参数。 |
| $S,\Pi_S,\nu_t,P_t,\mathcal P_N$ | $S$ 是访问过的特征张成的闭子空间。$\Pi_S$ 投影到 $S$。$\nu_t$ 是当前单位特征，$P_t=I-\nu_t\nu_t^*$ 去掉这一方向。前 $N$ 次更新的有序积为 $\mathcal P_N=P_1\cdots P_N$。持续激励条件的窗口长度记作 $m$。 |

## 1.1 预测时可见的信息

设状态 $x_t\in\mathbb R^d$ 由确定性的二阶递推产生：

$$
x_{t+1}=g(x_t,x_{t-1}),\qquad t\ge1.
$$

初始状态 $x_0,x_1$ 已知，函数 $g$ 在同一条轨迹上保持固定。二阶表示下一状态依赖当前和上一时刻。$d$ 表示每个时刻的状态维数。

在位置 $t$，我们已经观察到 $x_0,\ldots,x_t$。把当前预测输入和真实目标分别记为

$$
z_t=(x_t,x_{t-1})\in\mathbb R^{2d},
\qquad y_t=x_{t+1}\in\mathbb R^d.
$$

**任务是利用当前输入 $z_t$ 和历史样本 $(z_s,y_s)_{s<t}$，产生对 $y_t$ 的预测。**历史目标 $y_s=x_{s+1}$ 已经出现在当前观测中，其中最近的一个是 $y_{t-1}=x_t$。当前位置的 $y_t$ 在下一状态到来时揭晓，随后进入下一次预测的历史。

例如 $x_{t+1}=-x_t-x_{t-1}$，从 $x_0=1,x_1=2$ 出发。预测 $x_2$ 时只有 $z_1=(2,1)$。等到 $x_2=-3$ 揭晓，预测 $x_3$ 就可以同时使用当前 $z_2=(-3,2)$ 和历史样本 $(z_1,y_1)=((2,1),-3)$。

用 $T$ 表示一个观测前缀的最后预测位置：给定 $x_0,\ldots,x_T$，算法同时维护位置 $1,\ldots,T$ 的预测，最终读取位置 $T$ 的输出。同一前缀上，第 $\ell$ 层使用前一层的结果。$L$ 是最终读取输出时选定的总层数。

```mermaid
flowchart TD
  O["观测 x₀ 至 xₜ"] --> P["当前输入 zₜ"]
  O --> H["历史样本 s＜t"]
  P --> M["预测方法"]
  H --> M
  M --> V["下一状态预测"]
  N["下一状态到来"] --> Y["真实目标 yₜ"]
  V --> E["评价预测误差"]
  Y --> E
  Y --> HN["扩充下一前缀的历史"]
```

## 1.2 状态拼接与 direct、lifted 两种预测方式

对拼接状态定义 $F(\xi,\zeta)=(g(\xi,\zeta),\xi)$，便有 $z_{t+1}=F(z_t)$。第一块产生新状态，第二块把当前状态留给下次预测。

在这套输入上，可以选择两种输出方式。令 $\Pi_x(a,b)=a$ 表示提取拼接向量的第一块。

| 方式 | 待预测对象 | 第 $\ell$ 层的变量 | 最终用于预测 $y_t$ 的读出 |
| --- | --- | --- | --- |
| direct | $y_t=x_{t+1}\in\mathbb R^d$ | $v_t^\ell\in\mathbb R^d$ | $v_t^\ell$ |
| lifted | $z_{t+1}=(x_{t+1},x_t)\in\mathbb R^{2d}$ | $u_t^\ell\in\mathbb R^{2d}$ | $\Pi_xu_t^\ell$ |

两种方式使用相同的历史输入。后面的逐层等价定理说明：当权重、步长和初值投影一致时，它们对下一状态给出完全相同的预测。

在线性二阶系统中，

$$
x_{t+1}=A_1x_t+A_2x_{t-1},
\qquad
B=[\,A_1\ \ A_2\,],\qquad y_t=Bz_t,
$$

$$
z_{t+1}=Cz_t,\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
$$

$A_1,A_2$ 是真实动力学的两个滞后系数，$B$ 读出下一状态，$C$ 推进整个拼接状态。第四章将研究 $C$ 在什么共同度量下保持长度。


<details>
<summary>展开原有完整推导</summary>

状态拼接的完整证明与有限阶推广（REP-01）

从原递推出发，

$$
z_{t+1}=(x_{t+1},x_t)
=(g(x_t,x_{t-1}),x_t)=F(z_t).
$$

反过来，从 $z_1=(x_1,x_0)$ 迭代 $F$。写 $z_t=(a_t,b_t)$，则 $b_{t+1}=a_t$。结合初值逐步归纳，得到 $a_t=x_t$、$b_t=x_{t-1}$。第一块满足 $a_{t+1}=g(a_t,b_t)$，恢复原递推。因此两条序列一一对应。

有限阶线性递推

$$
x_{t+1}=\sum_{j=1}^p A_jx_{t-j+1}
$$

可用 $\zeta_t=(x_t,x_{t-1},\ldots,x_{t-p+1})\in\mathbb R^{pd}$ 表示。伴随矩阵的第一块行为 $[A_1\ \cdots\ A_p]$，其余块行在次对角放置 $I_d$，保存并移动历史。相同归纳给出一阶表示。

时间阶数、单步状态维数和核特征维数分别描述历史长度、每个时刻的坐标数和后续预测方法的表示空间。特定初值可使轨迹位于更小的不变子空间。最小实现阶数还取决于系数、定义域及允许的初始历史。

</details>


## 1.3 从核特征到因果权重

选定实半正定核 $K$，令 $\phi:\mathbb R^{2d}\to\mathcal H$ 为其特征映射。沿轨迹记

$$
\phi_t=\phi(z_t),\qquad
K(z_t,z_s)=\langle\phi_t,\phi_s\rangle_{\mathcal H},
\qquad
\kappa_t=K(z_t,z_t)=\|\phi_t\|_{\mathcal H}^2>0.
$$

核衡量当前位置与历史位置的特征关系。自核 $\kappa_t$ 则给出当前特征的平方长度。为使位置 $t$ 只读取自己和过去的位置，先构造因果核矩阵

$$
H_{t,s}=\mathbf1_{s\le t}K(z_t,z_s).
$$

再引入两类正标度：$c_s$ 作用在被读取的来源位置 $s$，$d_t$ 作用在当前查询位置 $t$。统一的 CKD 权重是

$$
\mathsf{A}_{t,s}=d_tH_{t,s}c_s
=\mathbf1_{s\le t}d_tK(z_t,z_s)c_s.
$$

对长度为 $T$ 的前缀，$\mathsf{A}\in\mathbb R^{T\times T}$ 下三角，且 $\mathsf{A}_{t,t}=d_t\kappa_tc_t>0$。标度从相应位置已经可见的信息计算。**$\mathsf{A}$ 沿上下文位置加权。动力学矩阵 $A_1,A_2$ 沿状态坐标作用。**这两个作用空间贯穿后面的分析。

完整 Gram 矩阵由半正定核生成。施加因果掩码后的 $H$ 一般不对称。半正定性也允许某些非对角核值为负。下一节对行归一化明确给出其所需的正行和条件。


<details>
<summary>展开原有完整推导</summary>

同一线性目标的不同核表示

对于 $y_t=Bz_t$，线性特征 $\phi(z)=z$ 用 $W_g=B$ 表示目标。仿射特征 $\phi(z)=(1,z)$ 用 $W_g=(0,B)$ 表示目标。

度量指数核 $K_G(z,q)=\exp(z^\top Gq)$ 也能表示线性目标：在其 Fock 特征展开中，只让目标算子作用于一次分量，其余阶系数为零。第四章将计算对应的表示范数。

这些特征可以表示同一个 $g$，同时产生不同的自核、CKD 权重与有限样本评价空间。第二章会分别检查原目标和有效约束目标在所选特征中的可实现性。

</details>


## 1.4 原始核、来源校正与行归一化

raw 使用原始核值，即 $c_s=d_t=1$。source 在每个来源位置除以该位置的自核，即 $c_s=1/\kappa_s$、$d_t=1$。source 权重记为

$$
(\mathsf{A}_{\rm src})_{t,s}=\mathbf1_{s\le t}\frac{K(z_t,z_s)}{\kappa_s},
\qquad (\mathsf{A}_{\rm src})_{t,t}=1.
$$

row 再把整行除以行和。设

$$
S_t=\sum_{r\le t}K(z_t,z_r),\qquad
\widetilde S_t=\sum_{r\le t}\frac{K(z_t,z_r)}{\kappa_r}.
$$

在相应行和为正时，四种常用规则如下。

| 权重规则 | 来源标度 $c_s$ | 行标度 $d_t$ | 因果权重 $\mathsf{A}_{t,s}$ | 含义 |
| --- | --- | --- | --- | --- |
| raw | $1$ | $1$ | $H_{t,s}$ | 原始核权重 |
| source | $1/\kappa_s$ | $1$ | $H_{t,s}/\kappa_s$ | 每个来源除以自己的自核 |
| row(raw) | $1$ | $1/S_t$ | $H_{t,s}/S_t$ | 原始核权重进行行归一化 |
| row(source) | $1/\kappa_s$ | $1/\widetilde S_t$ | $H_{t,s}/(\kappa_s\widetilde S_t)$ | 先源归一化，再行归一化 |

**raw/source 选择来源位置的标度，row 调整当前整行的标度，direct/lifted 选择输出对象。**三项选择可以在统一框架中分别讨论。

令 $G=G^\top\succ0$，$\sigma_{t,s}=z_t^\top Gz_s$。度量指数核 $K_G(z_t,z_s)=\exp(\sigma_{t,s})$ 的每个核值都为正，故两类行和均为正，且 $\log\kappa_s=z_s^\top Gz_s$。

| 指数核规则 | 位置 $s\le t$ 的 Attention 权重 | 行和总为 1 | 对角总为 1 | 固定点与有效目标 |
| --- | --- | --- | --- | --- |
| raw | $\exp(\sigma_{t,s})$ | 否 | 否 | raw 固定点，$h_t=\kappa_ty_t$ |
| row(raw) | $\operatorname{softmax}_{s\le t}(\sigma_{t,s})$ | 是 | 否 | raw 固定点，$h_t=\kappa_ty_t$ |
| source | $\exp(\sigma_{t,s}-z_s^\top Gz_s)$ | 否 | 是 | source 固定点，$h_t=y_t$ |
| row(source) | $\operatorname{softmax}_{s\le t}(\sigma_{t,s}-z_s^\top Gz_s)$ | 是 | 否 | source 固定点，$h_t=y_t$ |

表中“否”表示该性质不对所有前缀恒成立。若同一有限范数算子实现所有物理标签且自核有统一上界，source 与 row(source) 的共同固定点都具有第 3 章的预测一致性。raw 需另检验缩放目标。固定前缀采用正核值时，两个 row 版本与 source 的对角均在 $(0,1]$，故 $0<\eta<2$ 保证逐层收敛。raw 按自己的最大对角选择步长。$\eta=1$ 时，未做行归一化的 source 对每个前缀都有至多 $T$ 层精确终止的保证。

| 归一化的位置 | 可直接检验的变化 |
| --- | --- |
| 来源列 | $c_s$ 从 $1$ 变为 $1/\kappa_s$，隐式算子的约束从 $h_t=\kappa_ty_t$ 变为 $h_t=y_t$。 |
| 查询行 | 正对角阵 $D$ 同时乘在 $\mathsf{A}V=b$ 的两边，得到 $D\mathsf{A}V=Db$。固定点相同，每层使用的求解矩阵改变。 |

## 1.5 层更新、历史残差与输出等价

固定观测前缀和权重 $\mathsf{A}$，选步长 $\eta>0$。默认从 $v_t^0=0$ 开始。第 $\ell+1$ 层同时读取上一层的全部预测，更新为

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
\bigl(v_s^\ell-\mathbf1_{s<t}y_s\bigr).
$$

把当前位置与历史位置分开，可以直接看出算法如何使用信息：

$$
v_t^{\ell+1}
=(1-\eta \mathsf{A}_{t,t})v_t^\ell
+\eta\sum_{s<t}\mathsf{A}_{t,s}(y_s-v_s^\ell).
$$

第一项调整当前位置的预测，第二项汇总已经观察到的历史目标与上一层预测之间的残差。预测值的加权和包含 $s=t$，历史目标的加权和限于 $s<t$。从零初值出发，第一层就是

$$
v_t^1=\eta\sum_{s<t}\mathsf{A}_{t,s}y_s.
$$

```mermaid
flowchart TD
  V["上一层全部预测"] --> P["加权预测：s≤t"]
  Y["已观察历史目标"] --> B["加权目标：s＜t"]
  A["共同位置权重 𝖠"] --> P
  A --> B
  P --> U["当前值 −η预测和 ＋η目标和"]
  B --> U
  V --> U
  U --> N["下一层全部预测"]
  N --> V
```

lifted CKD 从 $u_t^0=0$ 开始，用相同权重和步长预测整个下一拼接状态：

$$
u_t^{\ell+1}
=u_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
\bigl(u_s^\ell-\mathbf1_{s<t}z_{s+1}\bigr).
$$

**逐层等价定理。**更一般地，只要两种迭代使用相同标量权重 $\mathsf{A}$、相同步长，且初值满足 $v_t^0=\Pi_xu_t^0$，就有

$$
v_t^\ell=\Pi_xu_t^\ell
\qquad\text{对每个位置 }t\text{ 和每层 }\ell\ge0.
$$

证明的核心是 $\Pi_xz_{s+1}=y_s$，以及线性投影可以移入标量加权和。这让两种输出表示共用后面的预测分析。


<details>
<summary>展开原有完整推导</summary>

逐层等价的完整证明（REP-02）

对 lifted 更新施加 $\Pi_x$：

$$
\begin{aligned}
\Pi_xu_t^{\ell+1}
&=\Pi_xu_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
 \bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}\Pi_xz_{s+1}\bigr)\\
&=\Pi_xu_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
 \bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}y_s\bigr).
\end{aligned}
$$

初始层的投影与 direct 初值一致。假设第 $\ell$ 层在所有位置一致，把 $\Pi_xu_s^\ell=v_s^\ell$ 代入上式，就得到第 $\ell+1$ 层的 direct 更新。归纳完成证明。

这条等价使用共同标量权重、相同步长与初始化投影。固定点唯一性还会用到对角非零。若两套深度迭代收敛，对逐层等式取极限即可得到固定点第一块等价。

</details>


实现时，两个 Attention 头分别提供加权预测项和移位后的历史目标项。第五章在已经定义清楚的这条更新上给出 token、分数、分母和读出构造，并讨论分块计算的问题。

## 1.6 固定前缀的三角方程与唯一解

令 $V^\ell\in\mathbb R^{T\times d}$ 的第 $t$ 行为 $(v_t^\ell)^\top$，并将已知的历史目标和记为

$$
b_t=\sum_{s<t}\mathsf{A}_{t,s}y_s,
\qquad b\in\mathbb R^{T\times d}.
$$

层更新可以写成

$$
V^{\ell+1}=(I-\eta \mathsf{A})V^\ell+\eta b.
$$

固定点 $V^*$ 指在同一前缀上再执行一层更新仍保持不变的预测集合。因为 $\eta>0$，它满足

$$
\mathsf{A}V^*=b,
\qquad
\mathsf{A}_{t,t}v_t^*=\sum_{s<t}\mathsf{A}_{t,s}(y_s-v_s^*).
$$

$\mathsf{A}$ 下三角且对角为正，因而可以按时间顺序唯一求解：第一行给出 $v_1^*=0$。前 $t-1$ 行已知后，第 $t$ 行确定 $v_t^*$。

代入 $\mathsf{A}_{t,s}=d_tK(z_t,z_s)c_s$，约去正行标度 $d_t$，得到

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(z_t,z_s)c_s(y_s-v_s^*).
$$

所以正行缩放保留固定点：raw 与 row(raw) 的固定点相同，source 与 row(source) 的固定点相同。行缩放后的有限层输出与收敛速度将在第五章讨论。

若不同长度前缀在共同位置上使用相同权重，上述递归也完全相同。因此，各个前缀的固定点能够接成同一条因果预测序列。这项前缀一致性使我们可以在后续章节沿时间讨论 $v_t^*$。


<details>
<summary>展开原有完整推导</summary>

固定点唯一性、前缀一致性与矩阵写法（REP-03、TAR-01）

下三角矩阵的行列式为对角元素之积。由 $\mathsf{A}_{t,t}>0$ 可知 $\mathsf{A}$ 可逆，方程 $\mathsf{A}V^*=b$ 唯一可解。逐行写为

$$
v_t^*=\mathsf{A}_{t,t}^{-1}\sum_{s<t}\mathsf{A}_{t,s}(y_s-v_s^*).
$$

取两个前缀 $T'<T$，假设它们在共同位置的权重相同。第一行均为零。如果共同前 $t-1$ 行一致，第 $t$ 行回代式的权重、历史目标和历史预测也一致，故第 $t$ 行一致。由归纳，结论对全部共同位置成立。按每行可见数据计算的因果核权重满足这一前提。若标度依赖最终截断长度，则应检查其共同位置是否保持相同。

还可把目标按行排成 $Y$，令 $D_{\mathsf{A}}=\operatorname{diag}(\mathsf{A}_{11},\ldots,\mathsf{A}_{TT})$，写出

$$
b=(\mathsf{A}-D_{\mathsf{A}})Y,\qquad
V^{\ell+1}=V^\ell-\eta\bigl(\mathsf{A}V^\ell-(\mathsf{A}-D_{\mathsf{A}})Y\bigr).
$$

$\mathsf{A}-D_{\mathsf{A}}$ 严格下三角，因此乘积只读取已知历史目标。即使把最后一个待预测目标形式上列入 $Y$，它也不参与乘积。逐行的 $b_t$ 写法直接展示了同一个因果结构。

</details>


## 1.7 固定前缀的层数与增长的上下文

固定 $T$ 并增加 $\ell$，研究的是同一线性系统的求解。两次迭代作差得到

$$
V^\ell-V^*=(I-\eta \mathsf{A})^\ell(V^0-V^*).
$$

三角矩阵的特征值是对角元素。因此

$$
\max_{t\le T}|1-\eta \mathsf{A}_{t,t}|<1
$$

保证固定前缀上的深度迭代收敛。特别地，source 的 $\mathsf{A}=\mathsf{A}_{\rm src}$ 具有单位对角。当 $\eta=1$ 时，$I-\mathsf{A}_{\rm src}$ 严格下三角，$(I-\mathsf{A}_{\rm src})^T=0$，所以 $V^{T}=V^*$。

沿轨迹增加时间 $t$，研究的是固定点预测本身。定义预测残差

$$
r_t:=y_t-v_t^*.
$$

预测一致性要求 $\|r_t\|\to0$。这一结论需要结合真实目标的特征表示、核的自尺度和归一化选择，第二、三章将逐步给出条件。

对实际使用的深度路径 $L(T)$，最终误差分解为

$$
y_T-v_T^{L(T)}
=\underbrace{y_T-v_T^*}_{\text{固定点预测误差}}
+\underbrace{v_T^*-v_T^{L(T)}}_{\text{有限层求解误差}}.
$$

```mermaid
flowchart TD
  T["给定上下文 T"] --> L["选择总深度 L"]
  T --> F["求得固定点预测"]
  L --> V["有限层预测"]
  V --> S["有限深度求解误差（I03）"]
  F --> S
  F --> P["固定点预测误差"]
  Y["下一状态真实值"] --> P
  S --> E["实际输出总误差"]
  P --> E
```

第一项由轨迹上的预测预算控制，第二项由固定前缀上的计算深度控制。精确 source 构造采用 $L(T)=T$，先精确到达 source 固定点，再使用预测一致性。


<details>
<summary>展开原有完整推导</summary>

三角收敛判据与有限步终止的证明

设 $M=I-\eta \mathsf{A}$。它是三角矩阵，谱半径为

$$
\rho(M)=\max_{t\le T}|1-\eta \mathsf{A}_{t,t}|.
$$

有限维矩阵在 $\rho(M)<1$ 时有 $M^\ell\to0$。由误差递推，$V^\ell\to V^*$。这也可从 Jordan 形式看出：每个 Jordan 块给出的多项式因子均由对应特征值的几何衰减压倒。

对于 source、$\eta=1$，$M=I-\mathsf{A}_{\rm src}$ 为 $T\times T$ 严格下三角矩阵。$M^k$ 的非零项只能出现在第 $k$ 条次对角线及以下。$k=T$ 时没有可用位置，故 $M^T=0$。于是任意初值都满足 $V^{T}=V^*$。

一般 $\mathsf{A}_{t,t}>0$ 时，可选择 $0<\eta<2/\max_{t\le T}\mathsf{A}_{t,t}$ 满足判据。source 的单位对角给出 $0<\eta<2$。row(source) 的对角由其行和决定，应按相应权重核验步长和深度结论。

</details>


## 1.8 用在线投影表示固定点

固定点递归还可以整理成沿时间更新的算子。令 $\phi_s^*$ 表示线性泛函 $f\mapsto\langle\phi_s,f\rangle_{\mathcal H}$，定义

$$
W_0=0,\qquad
W_t=\sum_{s\le t}c_sr_s\phi_s^*,
\qquad W_t:\mathcal H\to\mathbb R^d.
$$

其中 $r_s\phi_s^*$ 是秩一算子。预测位置 $t$ 时使用已经由历史构成的 $W_{t-1}$。从固定点方程得到

$$
\kappa_tc_tv_t^*=W_{t-1}\phi_t,
\qquad
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t}.
$$

再定义该算子更新的**有效约束目标**

$$
h_t:=\kappa_tc_ty_t.
$$

当真实目标 $y_t$ 到来后，$W_t-W_{t-1}=c_tr_t\phi_t^*$，从而

$$
W_t
=W_{t-1}
+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

这就是后面比较归一化机制的核心公式。

| 选择 | 有效约束目标 $h_t$ | 对真实下一状态的预测 $v_t^*$ | 观测后增量 $W_t-W_{t-1}$ |
| --- | --- | --- | --- |
| raw | $\kappa_ty_t$ | $W_{t-1}\phi_t/\kappa_t$ | $r_t\phi_t^*$ |
| source | $y_t$ | $W_{t-1}\phi_t$ | $(r_t/\kappa_t)\phi_t^*$ |

预测任务的真实目标始终是 $y_t$。$h_t$ 描述隐式算子在当前特征方向上满足的线性约束，读出公式则把算子输出换回真实状态的尺度。

更新后直接计算可得 $W_t\phi_t=h_t$。在有限维特征的 Frobenius 几何、或一般特征的 Hilbert–Schmidt 几何中，这一步是把 $W_{t-1}$ 正交投影到仿射约束集

$$
\mathcal C_t=\{W:W\phi_t=h_t\}.
$$

这称为 Kaczmarz 更新。$V^\ell$ 记录固定前缀上的层计算，$W_t$ 则把这套计算的固定点序列表示为沿时间的投影过程。第五章将说明固定 Attention 参数怎样在输入上下文上实现前一种计算。

如果同一个有界算子 $W_g:\mathcal H\to\mathbb R^d$ 在整条研究轨迹上满足

$$
y_t=W_g\phi_t\qquad\text{对所有 }t,
$$

就称物理标签在选定特征中可实现。对 source 规则，定义 $E_t=W_g-W_t$，其读出满足

$$
r_t=E_{t-1}\phi_t.
$$

第三章由此推导能量下降和预测预算。第六章研究要把整个 $E_t$ 压到零，还需要哪些轨迹激励条件。


<details>
<summary>展开原有完整推导</summary>

在线表示与正交投影的完整推导（TAR-02）

由固定点递归和核内积，

$$
\begin{aligned}
\kappa_tc_tv_t^*
&=\sum_{s<t}c_sr_sK(z_t,z_s)\\
&=\left(\sum_{s<t}c_sr_s\phi_s^*\right)\phi_t
=W_{t-1}\phi_t.
\end{aligned}
$$

因此 $h_t-W_{t-1}\phi_t=\kappa_tc_t(y_t-v_t^*)=\kappa_tc_tr_t$，代入秩一增量就得到 Kaczmarz 公式。它也说明该表示与固定点递归逐项一致。

令 $\delta_t=h_t-W_{t-1}\phi_t$，$\Delta_t=\delta_t\phi_t^*/\kappa_t$。因为 $\phi_t^*\phi_t=\kappa_t$，有 $(W_{t-1}+\Delta_t)\phi_t=h_t$。

任意其他可行增量 $D$ 都可写成 $D=\Delta_t+R$，其中 $R\phi_t=0$。Hilbert–Schmidt 内积满足

$$
\langle\Delta_t,R\rangle_{\rm HS}
=\frac{\langle\delta_t,R\phi_t\rangle_{\mathbb R^d}}{\kappa_t}
=0.
$$

于是 $\|D\|_{\rm HS}^2=\|\Delta_t\|_{\rm HS}^2+\|R\|_{\rm HS}^2$。$\Delta_t$ 是唯一最小范数增量，得到正交投影解释。

本项目输出空间为有限维 $\mathbb R^d$。有界线性表示算子自动具有有限 Hilbert–Schmidt 范数。后续预算使用的是同一算子对全部研究时刻的实现及其统一范数。有限周期的插值则在有限特征张成上建立，专题 A 将明确它的评价空间。

</details>


## 1.9 上下文改变了哪个预测器

本章出现了三类不同参数。动力学参数 $A_1,A_2$（或一般函数 $g$）属于产生数据的真实系统。历史算子 $W_t$ 是当前这条轨迹的历史残差所确定的隐式预测表示。第 5 章的网络参数 $\theta$ 决定如何计算核权重、汇总残差和读出结果。

**上下文增加时，隐式预测器 $W_t$ 可以变化，而实现该计算的网络参数 $\theta$ 可以保持固定。**这就是本构造所展示的上下文适应机制。固定点与 Kaczmarz 的等价说明这套隐式计算在做什么。训练所得模型的机制还要用同一历史上的输入干预和预测对照判断。

$W_g$ 是为理论比较选择的真实目标表示。沿一条有限覆盖的轨迹，可能有多个算子在已访问特征上输出相同标签。因此“恢复 $W_g$”需要先明确比较的是哪个特征空间、哪个指定表示，以及是在访问子空间上恢复还是在整个定义域上恢复。第 6 章会把这些对象分开定义。

下表给出四种陈述各自的量词。第 6 章另将恢复分成 L1（轨迹预测）、L2（可见空间）、L3（指定完整算子）和 L4（完整算子的定量速率）。其中 $L$ 单独出现在公式里时表示总深度。

| 保证 | 固定什么、改变什么 | 所需结论 |
| --- | --- | --- |
| 表示等价 | 同权重、同层数、同初值投影 | $v_t^\ell=\Pi_xu_t^\ell$ |
| 深度收敛 | 固定前缀 $T$，增加计算层数 $\ell$ | $V^\ell\to V^*$ |
| 预测一致性 | 沿同一轨迹增加时间 $t$ | $y_t-v_t^*\to0$ |
| 算子恢复 | 固定特征表示和指定目标算子 | $\lVert W_g-W_t\rVert\to0$，或其在指定子空间上的限制趋零 |


<details>
<summary>展开原有完整推导</summary>

延伸阅读与证明出处

[论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文 §2：问题与 CKD](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) · [论文 §3：主要结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)

</details>


下一章见 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。接下来以 $h_t=\kappa_tc_ty_t$ 为起点，解释 raw 与 source 为什么会进入不同的目标实现问题。

## 本章问题定位

| 问题 | 逻辑位置 | 已有结论或证据 | 尚待回答 | 备选方案（待作者决定） |
| --- | --- | --- | --- | --- |
| I01 有效目标 | §1.4 的来源标度进入 §1.8 的 $h_t$ | source 约束物理标签，raw 约束缩放标签 | 给定特征能否共同表示全部约束？ | 按第 2 章与专题 A 检验标签关系。 |
| I03 有限深度 | §1.7 的末位误差分解 | 精确 source 在 $\eta=1$ 时至多 $T$ 层到达固定点 | 固定深度 $L$ 能保持多大的末位精度？ | 在相同前缀上比较第 $L$ 层与三角解。 |
| I07 训练机制 | §1.9 中固定 $\theta$ 随历史给出不同预测 | 第 5 章给出指定参数的双头构造 | 训练后的读出是否同时使用两条滞后信息？ | 冻结同一历史，改变查询的一条滞后。 |


---

<a id="source-s02"></a>

# S02｜02｜固定点的目标机制

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。

为什么两组 Attention 权重都用来预测 $y_t=x_{t+1}$，却可能学到不同的映射？把 CKD 的固定点逐行展开，便能读出每个历史残差怎样更新算子。来源校正决定算子要满足的标签。同步缩放整个查询行决定达到固定点的计算过程。输入始终是二阶状态对 $z_t=(x_t,x_{t-1})$。[01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3)



## 2.1 前缀上的预测对象与因果方程

固定前缀 $T$，将预测 $v_t^\ell\in\mathbb R^d$ 和标签 $y_t$ 逐行堆成 $V^\ell,Y\in\mathbb R^{T\times d}$。$\ell$ 计同一个前缀上的计算层数。选实半正定核 $K$，特征 $\phi_t=\phi(z_t)\in\mathcal H$ 和自核 $\kappa_t=\|\phi_t\|^2>0$。记 $H_{t,s}=\mathbf1_{s\le t}\langle\phi_t,\phi_s\rangle$。$H$ 是完整 Gram 矩阵的因果下三角部分。查询行用正标度 $d_t$，来源列用正标度 $c_s$。写 $D_d,D_c,D_\kappa$ 为相应对角矩阵，则 $\mathsf{A}=D_dHD_c$，$D_{\mathsf{A}}=\operatorname{diag}(\mathsf{A}_{t,t})=D_dD_\kappa D_c$。

预测端读到当前位置，标签端只读严格历史。对非零步长 $\eta$，CKD 的更新及其固定点满足

$$
V^{\ell+1}=V^\ell-\eta\{\mathsf{A}V^\ell-(\mathsf{A}-D_{\mathsf{A}})Y\},\qquad \mathsf{A}V^*=(\mathsf{A}-D_{\mathsf{A}})Y .
$$

$\mathsf{A}$ 的对角元为 $d_t\kappa_tc_t>0$，所以固定点唯一。第 $t$ 个输出与 $y_t$ 和将来标签无关。前缀延长时，若既有各行的权重保持不变，旧位置的解也保持不变。于是可以沿数据时间讨论 $v_1^*,v_2^*,\ldots$。把真实预测残差记作 $r_t=y_t-v_t^*$，堆成 $R=Y-V^*$，其闭式为

$$
R=D_c^{-1}H^{-1}D_\kappa D_cY.
$$


<details>
<summary>展开原有完整推导</summary>

TAR-01 ｜对角目标排除与三角回代

逐行展开原更新：

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}v_s^\ell
+\eta\sum_{s<t}\mathsf{A}_{t,s}y_s.
$$

第一组和是 $(\mathsf{A}V^\ell)_t$，第二组和是 $((\mathsf{A}-D_{\mathsf{A}})Y)_t$，所以得到矩阵式。由于 $\mathsf{A}-D_{\mathsf{A}}$ 严格下三角，第 $t$ 行只读取过去目标，最后一行目标 $y_T$ 也被排除。

固定点要求 $\eta(\mathsf{A}V^*-(\mathsf{A}-D_{\mathsf{A}})Y)=0$。由于 $\eta\ne0$，等价于上述线性系统。$\mathsf{A}$ 下三角且 $\mathsf{A}_{t,t}=d_t\kappa_tc_t>0$，因此可逆，解唯一。

用 $R=Y-V^*$，有

$$
\mathsf{A}R=\mathsf{A}Y-\mathsf{A}V^*=D_{\mathsf{A}}Y.
$$

又 $D_{\mathsf{A}}=D_dD_\kappa D_c$ 且 $\mathsf{A}=D_dHD_c$，左乘 $D_d^{-1}$ 得

$$
HD_cR=D_\kappa D_cY.
$$

再依次左乘 $H^{-1}$、$D_c^{-1}$ 得到闭式。矩阵乘法次序决定这个结果，其中 $H^{-1}$ 与 $D_\kappa$ 或 $D_c$ 一般不可交换。

逐行也可写成

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(z_t,z_s)c_s(y_s-v_s^*).
$$

第一位置的右端为空，故 $v_1^*=0$。以后每一行由过去残差确定。这与 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) 的固定点递推一致。

</details>


```mermaid
flowchart TD
H["因果核 H 与标签 Y"] --> A["位置权重 𝖠 与历史标签和"]
  C["来源标度 c"] --> A
  D["查询行标度 d"] --> A
  A --> F["三角固定点 V*"]
  F --> R["消去行标度后的残差闭式"]
  R --> W["历史算子 W 与有效目标（I01）"]
  C --> W
  A --> E["有限深度误差矩阵（I03）"]
  D --> E
```

## 2.2 更新前读出、有效目标与正交投影

将因果固定点的第 $t$ 行除以 $d_t$。右端只含历史残差，恰能用一个算子打包。令 $\phi_s^*$ 为泛函 $f\mapsto\langle\phi_s,f\rangle$，$W_0=0$，$W_{t-1}=\sum_{s<t}c_sr_s\phi_s^*:\mathcal H\to\mathbb R^d$。则预测、目标到来后的约束残差和更新依次是

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\qquad
h_t=\kappa_tc_ty_t,\qquad
\delta_t=h_t-W_{t-1}\phi_t=\kappa_tc_tr_t,
$$

$$
W_t=W_{t-1}+\frac{\delta_t}{\kappa_t}\phi_t^*.
$$

$W_t$ 是表示固定点序列的历史算子。更新使 $W_t\phi_t=h_t$，且修改量是所有满足这一约束的修改中 Hilbert–Schmidt（有限维即 Frobenius）范数最小的一个。这就是对当前仿射约束的正交 Kaczmarz 投影。当前约束总能满足，以后对其他位置投影时仍可能改变当前方向上的取值。

| 规则 | 来源标度 $c_t$ | 约束目标 $h_t$ | 更新前预测 $v_t^*$ | 更新量 $W_t-W_{t-1}$ |
| --- | --- | --- | --- | --- |
| raw | $1$ | $\kappa_ty_t$ | $W_{t-1}\phi_t/\kappa_t$ | $r_t\phi_t^*$ |
| source | $1/\kappa_t$ | $y_t$ | $W_{t-1}\phi_t$ | $r_t\phi_t^*/\kappa_t$ |


<details>
<summary>展开原有完整推导</summary>

TAR-02 ｜从固定点方程导出在线投影

令 $r_t=y_t-v_t^*$，$W_0=0$，并定义

$$
W_t=\sum_{s\le t}c_sr_s\phi_s^*.
$$

其中 $\phi_s^*:\mathcal H\to\mathbb R$ 是与 $\phi_s$ 对应的线性泛函，$c_sr_s\phi_s^*$ 是从特征空间到输出空间的秩一算子。

第 $t$ 行固定点方程除以 $d_t$ 后为

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(z_t,z_s)c_sr_s.
$$

由核表示和 $W_{t-1}$ 定义，右端正好是 $W_{t-1}\phi_t$，故

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t}.
$$

从 $h_t=\kappa_tc_ty_t$ 中减去 $W_{t-1}\phi_t$：

$$
h_t-W_{t-1}\phi_t
=\kappa_tc_t(y_t-v_t^*)
=\kappa_tc_tr_t.
$$

又定义直接给出 $W_t-W_{t-1}=c_tr_t\phi_t^*$，代入即可得到

$$
W_t-W_{t-1}
=\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

正自核、正标度、核特征和因果方程保证每一步更新都定义良好。共同插值算子存在，意味着同一算子能同时满足所有已列约束。非周期访问中，一次早期冲突也可能与尾部残差趋零并存，见专题 A。

</details>



<details>
<summary>展开原有完整推导</summary>

TAR-03 ｜可行修正与正交最小范数性质

令 $\delta_t=h_t-W_{t-1}\phi_t$。取

$$
U_0=\frac{\delta_t}{\kappa_t}\phi_t^*.
$$

因为 $\phi_t^*\phi_t=\kappa_t$，有 $U_0\phi_t=\delta_t$，所以 $W_{t-1}+U_0$ 满足当前约束。

任意另一修正 $U$ 若同样满足 $U\phi_t=\delta_t$，可写成 $U=U_0+Z$，其中 $Z\phi_t=0$。Hilbert–Schmidt 内积满足

$$
\langle U_0,Z\rangle_{\mathrm{HS}}
=\frac{\langle\delta_t,Z\phi_t\rangle}{\kappa_t}=0.
$$

于是

$$
\lVert U\rVert_{\mathrm{HS}}^2
=\lVert U_0\rVert_{\mathrm{HS}}^2+\lVert Z\rVert_{\mathrm{HS}}^2
\ge\lVert U_0\rVert_{\mathrm{HS}}^2.
$$

最小修正唯一地在 $Z=0$ 时取得，这就证明了正交投影性质。有限维时，它是 Frobenius 内积下的最小范数修正。

</details>


**共同表示决定比较对象。**若同一 $W_h$ 在全部研究时刻满足 $W_h\phi_t=h_t$，则令 $P_t=I-\phi_t\phi_t^*/\kappa_t$，有 $W_h-W_t=(W_h-W_{t-1})P_t$。原目标可实现 $W_g\phi_t=y_t$ 时，source 可直接取 $W_h=W_g$。raw 若仍与 $W_g$ 比较，会多出一个驱动项：

$$
W_g-W_t=(W_g-W_{t-1})P_t+(\kappa_t^{-1}-1)y_t\phi_t^* .
$$

在存在共同 HS 表示 $W_h$ 时，这个投影沿每一步消耗的能量为

$$
\|W_h-W_{t-1}\|_{\rm HS}^2-\|W_h-W_t\|_{\rm HS}^2
=\frac{\|\delta_t\|^2}{\kappa_t}=\kappa_t c_t^2\|r_t\|^2.
$$

这同时解释后续结果中的两个权重：raw 累加 $\kappa_t\|r_t\|^2$，source 累加 $\|r_t\|^2/\kappa_t$。两者都要求比较算子实现对应规则的有效目标。

常自核 $\kappa_t\equiv\kappa$ 时，raw 可取 $W_h=\kappa W_g$。当自核变化时，需检验缩放后的标签是否仍保留特征之间的线性关系。有限周期的充要判据见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)。


<details>
<summary>展开原有完整推导</summary>

TAR-03 ｜以共同目标表示为参照的误差递推

在 source 情形记 $E_t=W_g-W_t$。其更新为 $W_t=W_{t-1}+(y_t-W_{t-1}\phi_t)\phi_t^*/\kappa_t$。代入 $y_t=W_g\phi_t$，得到

$$
W_g-W_t=(W_g-W_{t-1})\left(I-\frac{\phi_t\phi_t^*}{\kappa_t}\right)=E_{t-1}P_t.
$$

raw 更新可写成 $W_t=W_{t-1}P_t+y_t\phi_t^*$。利用 $W_g(I-P_t)=y_t\phi_t^*/\kappa_t$，有

$$
\begin{aligned}
W_g-W_t
&=(W_g-W_{t-1})P_t+W_g(I-P_t)-y_t\phi_t^*\\
&=(W_g-W_{t-1})P_t+\left(\frac1{\kappa_t}-1\right)y_t\phi_t^*.
\end{aligned}
$$

若存在 $W_h\phi_t=\kappa_ty_t$，则 $W_h(I-P_t)=y_t\phi_t^*$，从同一展开得到 $(W_h-W_t)=(W_h-W_{t-1})P_t$。以上均按行算子在右侧乘投影，乘法次序保持一致。

</details>


## 2.3 行缩放与列校正分别改变什么

前缀闭式消去了 $D_d$，所以固定 $c$ 后，两边同步乘任何正对角行缩放都保持 $V^*$。列标度 $D_c$ 留在闭式中。把 raw 和 source 分别代入，得到

$$
V^{\mathrm{raw}}-V^{\mathrm{src}}
=(D_\kappa H^{-1}-H^{-1}D_\kappa)Y .
$$

在第二个位置，raw 预测为 $K(z_2,z_1)y_1/\kappa_2$，source 为 $K(z_2,z_1)y_1/\kappa_1$。两者何时一致还取决于历史耦合和标签。例如第 1 章的标量轨迹上，$z_1=(2,1),z_2=(-3,2),y_1=-3$。选齐次线性核，$K(z_2,z_1)=-4$，两个自核分别为 $5,13$。于是 raw 预测 $12/13$，source 预测 $12/5$。两者都只用同一个已经揭晓的标签。

设 $\mathsf{A}_{\rm src}=HD_\kappa^{-1}$，$S_t=\sum_{s\le t}H_{t,s}$，$\widetilde S_t=\sum_{s\le t}(\mathsf{A}_{\rm src})_{t,s}$。下表的行归一化要求对应行和为正。

| 权重 | 第 $t$ 行第 $s$ 列 | 对角元 | 共享固定点的组别 |
| --- | --- | --- | --- |
| raw | $H_{t,s}$ | $\kappa_t$ | raw |
| row(raw) | $H_{t,s}/S_t$ | $\kappa_t/S_t$ | raw |
| source | $(\mathsf{A}_{\rm src})_{t,s}$ | $1$ | source |
| row(source) | $(\mathsf{A}_{\rm src})_{t,s}/\widetilde S_t$ | $1/\widetilde S_t$ | source |

特别地，未做行缩放的 source 满足 $D_{\mathsf{A}_{\rm src}}=I$。其层更新是 $V^{\ell+1}=V^\ell-\eta \mathsf{A}_{\rm src}V^\ell+\eta(\mathsf{A}_{\rm src}-I)Y$。当 $\eta=1$ 时，$I-\mathsf{A}_{\rm src}$ 严格下三角，任意初值至多 $T$ 层到达精确解。row(source) 的对角通常改变，终止层数应重新判断。


<details>
<summary>展开原有完整推导</summary>

TAR-04 ｜两边同步行缩放保留因果方程

设 $R_d$ 为任意正对角矩阵。对新权重 $\widehat{\mathsf{A}}=R_d\mathsf{A}$，有

$$
D_{\widehat{\mathsf{A}}}=R_dD_{\mathsf{A}},
\qquad
\widehat{\mathsf{A}}-D_{\widehat{\mathsf{A}}}=R_d(\mathsf{A}-D_{\mathsf{A}}).
$$

故新固定点方程为

$$
R_d\mathsf{A}V=R_d(\mathsf{A}-D_{\mathsf{A}})Y.
$$

左乘 $R_d^{-1}$ 后恰好回到原方程。因此正行缩放保持全部固定点。在当前可逆条件下就是保持同一个唯一固定点。raw 与 row(raw)、source 与 row(source) 分别属于这种关系。

这一等价要求方程两侧同步缩放。对于两个 softmax 头，它对应预测端与目标端使用匹配的行分母。不同分母会改变两侧的相对比例。

有限深度更新分别由 $I-\eta \mathsf{A}$ 和 $I-\eta R_d\mathsf{A}$ 控制，通常沿不同路径到达共同固定点。

</details>



<details>
<summary>展开原有完整推导</summary>

TAR-04 ｜重复单位特征的两位置例子

取

$$
\mathsf{A}_{\rm src}=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
\overline{\mathsf{A}_{\rm src}}=\begin{pmatrix}1&0\\1/2&1/2\end{pmatrix},
\qquad y_1=1,\quad v^0=0,\quad\eta=1.
$$

source 的第一步为 $(v_1^1,v_2^1)=(0,1)$。row(source) 的第一步为 $(0,1/2)$。两者固定点都为 $(0,1)$，但到达方式不同。这个例子可以由重复的单位自核特征得到，是直接检查矩阵语义的最小算例。

两者对应的有限层预测、终止层数与数值稳定性，由各自的实际矩阵决定。

</details>



<details>
<summary>展开原有完整推导</summary>

TAR-04 ｜raw 与 source 的固定点之差

由第 2.1 节的残差闭式得

$$
V^{\mathrm{raw}}=Y-H^{-1}D_\kappa Y,
\qquad
V^{\mathrm{src}}=Y-D_\kappa H^{-1}Y.
$$

于是

$$
V^{\mathrm{src}}-V^{\mathrm{raw}}
=\bigl(H^{-1}D_\kappa-D_\kappa H^{-1}\bigr)Y.
$$

</details>


核半正定允许非对角核值有负号。若要求归一化对角不超过 $1$，非负核值是充分条件。行和仅为正还不足。度量指数核 $K(z,q)=\exp(z^\top Gq)$ 满足该符号条件。


<details>
<summary>展开原有完整推导</summary>

TAR-04 ｜带符号核的正行和与零行和

PSD 核允许非对角核值为负。以线性特征 $z_1=(1,-1)$、$z_2=(-2,1)$ 为例，$\kappa_1=2,\kappa_2=5,K(z_2,z_1)=-3$。第二行 raw 行和为 $2$，虽然为正，但 row(raw) 的第二对角为 $5/2>1$。因此，对角位于 $(0,1]$ 的结论使用非负权重这一附加条件。

若改用 $z_2=(-1,1)$，第二行核和为零，行归一化没有定义。对指数核，因果块中的权重严格为正，行和为正且归一化对角不超过一，因而适用于对应的行 softmax。

</details>


对应 Attention 时还须指定归一化的方向。source 指数分数为 $z_t^\top Gz_s-\log\kappa_s$。直接取指数加权求和实现 $\mathsf{A}_{\rm src}$。再做行 softmax 则实现 row(source)。两个头分别处理预测和严格历史标签时，后者在边界使用零值、零分数占位项，对应前者自分数为零的项，因此分母相同。只缩放方程一侧会改变固定点。raw 指数头的自分数则为 $z_t^\top Gz_t$。若要做同样的行缩放，边界分母必须补入该查询对应的自项，固定零分数一般不够。具体构造与深度终止条件见 [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。

## 2.4 同一个固定点的深度求解与优化刻画

前两节沿时间更新 $W_t$。若固定前缀，只增加计算层数，令 $b=(\mathsf{A}-D_{\mathsf{A}})Y$，则每层用 $\mathsf{A}V^\ell-b$ 修正位置矩阵，误差按 $I-\eta \mathsf{A}$ 传播。这是线性方程的 Richardson 迭代。同步行缩放改变该迭代矩阵，即使两个系统有相同固定点，有限层输出仍可能不同。

因果方程、标量损失和迭代方向有以下精确联系。

| 问题 | 条件或结果 |
| --- | --- |
| 能否用标量损失表征固定点？ | $\mathsf{A}$ 可逆时，对任意固定 $P=P^\top\succ0$，$\tfrac12\operatorname{tr}((\mathsf{A}V-b)^\top P(\mathsf{A}V-b))$ 强凸，其唯一最小点为 $\mathsf{A}^{-1}b$。 |
| $\mathsf{A}v-b$ 是否是某个欧氏势的梯度？ | 当且仅当 $\mathsf{A}=\mathsf{A}^\top$。对因果下三角阵，这要求它是对角阵。 |
| 换成固定内积 $\langle u,v\rangle_M=u^\top Mv$ 呢？ | 充要条件为 $M\mathsf{A}=\mathsf{A}^\top M$。这样的 $M\succ0$ 存在当且仅当 $\mathsf{A}$ 的谱全为实数且在实数域可对角化。这里 $\mathsf{A}$ 下三角且对角为正，已保证实谱。单位对角的 source 矩阵 $\mathsf{A}_{\rm src}$ 满足该条件当且仅当 $\mathsf{A}_{\rm src}=I$。 |

这里的 $P$ 是位置空间的损失权矩阵。取 $P=I$ 时，可行性损失梯度为 $\mathsf{A}^\top(\mathsf{A}V-b)$。在固定点处它的损失为零，而 $\sum_{t\le T}\|y_t-v_t^*\|^2$ 仍可为正。专题 A 中的线性三周期恰是一个因果方程可精确求解、预测残差却趋于 $9/7$ 的例子。


<details>
<summary>展开原有完整推导</summary>

TAR-05 ｜欧氏梯度判据与固定内积的准确限定

若存在标量势 $\Psi$ 使 $\nabla\Psi(v)=\mathsf{A}v-b$，右端是光滑仿射函数，故 $\Psi$ 有常数 Hessian $\mathsf{A}$。Hessian 必须对称，所以 $\mathsf{A}=\mathsf{A}^\top$。反过来，若 $\mathsf{A}=\mathsf{A}^\top$，取

$$
\Psi(v)=\frac12v^\top \mathsf{A}v-b^\top v
$$

即有 $\nabla\Psi(v)=\mathsf{A}v-b$。这证明欧氏判据。

若改用固定正定内积 $\langle u,v\rangle_M=u^\top Mv$，$M\succ0$，则仿射向量场 $v\mapsto\mathsf{A}v-b$ 是某个标量势的 $M$-梯度的条件是 $M\mathsf{A}$ 对称。若存在这样的 $M$，矩阵 $M^{1/2}\mathsf{A}M^{-1/2}$ 对称，因此 $\mathsf{A}$ 可在实数域对角化。反过来，若 $\mathsf{A}=J\Lambda J^{-1}$，$\Lambda$ 为实对角阵，取 $M=J^{-\top}J^{-1}\succ0$，则 $M\mathsf{A}=J^{-\top}\Lambda J^{-1}$ 对称。

对 source-only 的 $\mathsf{A}=\mathsf{A}_{\rm src}$，所有特征值均为 $1$。如果它可对角化，便必有 $\mathsf{A}_{\rm src}=JIJ^{-1}=I$。所以当 $\mathsf{A}_{\rm src}\ne I$ 时，不存在任何固定正定内积使这一个位置空间向量场成为梯度。这个结论的范围是非平凡的单位对角 $\mathsf{A}_{\rm src}$ 和固定正定内积。随状态改变的度量与更一般的变分表示属于另一个问题。

</details>



<details>
<summary>展开原有完整推导</summary>

TAR-05 ｜两步终止前的误差放大

取

$$
\mathsf{A}=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad\eta=1,
\qquad e^0=\begin{pmatrix}1\\0\end{pmatrix}.
$$

则 $e^1=(0,-2)^\top$，$e^2=0$。误差先从范数 $1$ 放大到 $2$，随后精确归零。原因是误差矩阵可以非正规。谱半径控制渐近行为，不要求每一步在欧氏范数下都是压缩。

</details>



<details>
<summary>展开原有完整推导</summary>

TAR-06 ｜强凸性、唯一最小点与更新方向

按每个输出列求导，得到

$$
\nabla\Phi(V)=\mathsf{A}^\top(\mathsf{A}V-b).
$$

其 Hessian 在每个输出列上都是 $\mathsf{A}^\top \mathsf{A}$。因为 $\mathsf{A}$ 可逆，

$$
u^\top \mathsf{A}^\top \mathsf{A}u=\lVert \mathsf{A}u\rVert^2
\ge\sigma_{\min}(\mathsf{A})^2\lVert u\rVert^2>0
$$

对任何非零 $u$ 成立。因此 $\Phi$ 强凸，有唯一最小点。$V=\mathsf{A}^{-1}b$ 使残差为零，所以正是该最小点。

原 CKD 使用 $\mathsf{A}V-b$ 作为更新方向，这个损失的梯度下降使用 $\mathsf{A}^\top(\mathsf{A}V-b)$。两种方向通常不同，其步长和收敛条件应按各自迭代矩阵计算。

更一般地，对任意固定正定 $P$，

$$
\Phi_P(V)=\frac12\operatorname{tr}\bigl((\mathsf{A}V-b)^\top P(\mathsf{A}V-b)\bigr)
$$

具有同一个唯一最小点，因为 $\Phi_P\ge0$ 且等号当且仅当 $\mathsf{A}V=b$。这一整族损失都刻画同一个固定点。算法的更新方向则由所采用的迭代规则决定。

</details>



<details>
<summary>展开原有完整推导</summary>

延伸阅读与证明出处

[论文框架](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) · [Lemma 1 与 Proposition 3](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [双头构造](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [目标与归一化证明稿](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory/02_targets.md) · [目标与归一化](https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb) · [固定点与优化](https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0) · [周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb) · [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)

</details>


[03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 将比较算子代入逐步投影，回答对一条任意访问轨迹能累计保证多少误差。周期失配的精确算例见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)，实现核验见 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。返回 [CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)。

## 本章问题定位

| 问题 | 逻辑位置 | 已有结论或证据 | 尚待回答 | 备选方案（待作者决定） |
| --- | --- | --- | --- | --- |
| I01 有效目标 | §2.2 同一算子能否实现各时刻的 $h_t$ | 单步投影始终可行。有限周期有精确的相容性检验 | 无限非周期轨迹上，哪些目标有共同的有限范数表示？ | 以专题 A 的有限约束及尾部反例界定适用范围。 |
| I03 有限深度 | §2.3 同步行缩放后进入 §2.4 的迭代矩阵 | 两种行缩放保留固定点，第二位置的有限层预测已可不同 | 固定 $L$ 时，实际标签的末位求解误差有多大？ | 固定核和标签，对照各自有限层输出与共同固定点。 |


---

<a id="source-s03"></a>

# S03｜03｜预测预算与一致性

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)。

source CKD 在时刻 $t$ 先用历史预测 $y_t$，标签揭晓后再修正算子。若所有物理标签由同一个有限范数算子产生，每次修正消去的算子误差能量恰等于这次预测的加权平方误差。这给出了整条轨迹的总误差预算，也明确了 Transformer 分析还需要补上的一项：实际网络在有限层数下，与这个固定点相差多少。



## 3.1 预测器、参照算子与计量尺度

输入可以是二阶状态 $z_t=(x_t,x_{t-1})$，也可以是更一般的输入序列。选实 Hilbert 特征空间 $\mathcal H$。记 $\phi_t=\phi(z_t)$，$\kappa_t=\langle\phi_t,\phi_t\rangle\in(0,\infty)$，$\phi_t^*(f)=\langle\phi_t,f\rangle$。输出标签 $y_t\in\mathbb R^d$。source 权重 $(\mathsf{A}_{\rm src})_{t,s}=\mathbf1_{s\le t}\langle\phi_t,\phi_s\rangle/\kappa_s$ 按来源位置校正。零在线初值下，精确固定点在位置 $t$ 的读出及更新为

$$
W_0=0,\qquad v_t^*=W_{t-1}\phi_t,\qquad
r_t=y_t-v_t^*,\qquad W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^* .
$$

先读出再见到 $y_t$，故 $r_t$ 评价一次预测。更新后总有 $W_t\phi_t=y_t$。前缀扩展保留旧权重和目标时，这些预测来自同一个因果序列。构造见 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) 与 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。

**精确可实现性。**假设存在同一有界线性算子 $W_g:\mathcal H\to\mathbb R^d$，使 $y_t=W_g\phi_t$ 对所有 $t\ge1$ 成立。有限维输出保证其 Hilbert–Schmidt（HS）范数有限。有限维特征时该范数就是 Frobenius 范数。以下 $E_t=W_g-W_t$ 全部采用同一个比较算子。每个有限前缀分别可以插值，并不能直接给出所需的共同有限范数表示。

## 3.2 一步正交分解给出精确总预算

令 $\nu_t=\phi_t/\sqrt{\kappa_t}$，$P_t=I-\nu_t\nu_t^*$ 为到当前方向正交补的投影。精确实现给出 $r_t=E_{t-1}\phi_t$。于是 $E_t=E_{t-1}P_t$。其中被消去的分量大小恰为 $\|r_t\|/\sqrt{\kappa_t}$。令 $N$ 表示已经观察标签并完成更新的位置数。对任意 $N$，

$$
\boxed{\displaystyle
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|W_g-W_N\|_{\rm HS}^2
\le\|W_g\|_{\rm HS}^2 .}
$$

左侧将预测误差按各时刻特征的平方长度归一化。随着 $N$ 增大，部分和单调且有界，因而 $\|r_t\|/\sqrt{\kappa_t}\to0$。这里既无需输入周期，也无需所有特征方向反复出现。


<details>
<summary>展开原有完整推导</summary>

PRED-01 ｜固定点接口、正交投影与能量求和

**第一步：固定点与在线递推一致。**source 因果权重和固定点方程为

$$
(\mathsf{A}_{\rm src})_{t,s}=\mathbf1_{s\le t}\frac{K(z_t,z_s)}{\kappa_s},\quad (\mathsf{A}_{\rm src})_{t,t}=1,
\qquad v_t^*=\sum_{s<t}(\mathsf{A}_{\rm src})_{t,s}(y_s-v_s^*).
$$

从 $W_0=0$ 展开，

$$
W_{t-1}=\sum_{s<t}\frac{r_s}{\kappa_s}\phi_s^*.
$$

因此

$$
W_{t-1}\phi_t
=\sum_{s<t}\frac{\langle\phi_s,\phi_t\rangle}{\kappa_s}r_s
=\sum_{s<t}(\mathsf{A}_{\rm src})_{t,s}(y_s-v_s^*).
$$

令 $v_t^*=W_{t-1}\phi_t$，便得到固定点三角方程。反之，该方程先唯一确定 $v_1^*=0$，再依次唯一确定 $v_2^*,v_3^*,\ldots$。以这些残差构造的 $W_t$ 满足同一递推。因此固定点方程与在线递推等价。在既有核行与目标保持相同的前缀扩展中，对任何包含位置 $t$ 的有限前缀，前 $t$ 个三角方程相同，故同一个在线序列与不同前缀的固定点相容。

**第二步：每个算子均在所需空间中。**若 $u\in\mathbb R^d$、$\phi\in\mathcal H$，则秩一算子 $u\phi^*$ 的 HS 范数为

$$
\lVert u\phi^*\rVert_{\mathrm{HS}}^2
=\lVert u\rVert^2\lVert\phi\rVert_{\mathcal H}^2.
$$

有限个此类算子的和仍为 HS 算子，故每个 $W_t$ 和 $E_t:=W_g-W_t$ 都具有有限 HS 范数。所有后续能量差都因此良定。

**第三步：精确可实现性给出投影递推。**令

$$
\nu_t=\frac{\phi_t}{\sqrt{\kappa_t}},\qquad
P_t=I-\nu_t\nu_t^*.
$$

因为 $\lVert\nu_t\rVert=1$，有 $P_t^*=P_t$、$P_t^2=P_t$。它是到 $\nu_t^\perp$ 的正交投影。由精确可实现性，

$$
r_t=y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t.
$$

于是

$$
\begin{aligned}
E_t
&=E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\\
&=E_{t-1}\left(I-\frac{\phi_t\phi_t^*}{\kappa_t}\right)
=E_{t-1}P_t.
\end{aligned}
$$

精确可实现性在这一步给出了投影递推。

**第四步：计算一步减少的能量。**取一组包含 $\nu_t$ 的正交基。$P_t$ 消去 $\nu_t$ 分量并保持其正交补，所以

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_{t-1}P_t\rVert_{\mathrm{HS}}^2
=\lVert E_{t-1}\nu_t\rVert^2.
$$

也可以把 $E_{t-1}$ 分成 $E_{t-1}P_t$ 与 $E_{t-1}(I-P_t)$ 两个 HS 正交分量，得到同一个勾股恒等式。再用

$$
E_{t-1}\nu_t=\frac{r_t}{\sqrt{\kappa_t}},
$$

便得到

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_t\rVert_{\mathrm{HS}}^2
=\frac{\lVert r_t\rVert^2}{\kappa_t}.
$$

**第五步：望远镜求和。**对 $t=1,\ldots,N$ 求和，中间能量项相消。$E_0=W_g$，故

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert E_N\rVert_{\mathrm{HS}}^2.
$$

右侧不超过初始能量。左侧是非负项的单调部分和，因而收敛。收敛级数的通项趋零，得到加权残差结论。证明完毕。

**仿射约束的投影解释**

同一个 source 更新也是把 $W_{t-1}$ 正交投影到仿射集合

$$
\{W\in\mathrm{HS}(\mathcal H,\mathbb R^d):W\phi_t=y_t\}.
$$

其修正量 $r_t\phi_t^*/\kappa_t$ 使约束恰好满足，而且与所有满足 $U\phi_t=0$ 的可行方向 HS 正交。raw 更新对应约束 $W\phi_t=\kappa_ty_t$，两种目标的关系见 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。

</details>


## 3.3 从加权预算到预测一致性

如果 $\kappa_t\le\kappa_{\max}<\infty$ 对整条轨迹成立，就能换回原标签的单位。令 $C_{\rm pred}=\kappa_{\max}\|W_g\|_{\rm HS}^2$，则

$$
\sum_{t\ge1}\|y_t-v_t^*\|^2\le C_{\rm pred},\qquad
\|y_t-v_t^*\|\to0,\qquad \frac1N\sum_{t\le N}\|r_t\|^2\le C_{\rm pred}/N .
$$

$C_{\rm pred}/N$ 同时上界前缀最小平方残差。它约束的是前缀平均，最后一个位置的误差可以远大于这份平均分配。固定 $N$ 时，网络只有 $\ell$ 层还应计入求解误差 $v_N^*-v_N^\ell$，即 $y_N-v_N^\ell=r_N+(v_N^*-v_N^\ell)$。第五章给出使末位置的有限层输出继承一致性的深度条件。[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)


<details>
<summary>展开原有完整推导</summary>

PRED-02 ｜从加权预算到残差趋零

对每个 $N$，

$$
\sum_{t=1}^{N}\lVert r_t\rVert^2
=\sum_{t=1}^{N}\kappa_t\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

取单调极限可得非加权平方和有限。非负可和数列的通项趋零，故残差趋零。

</details>



<details>
<summary>展开原有完整推导</summary>

两个边界例子｜自核无上界及最后一个位置

在抽象特征空间 $\ell^2$ 中，取正交单位向量 $e_t$，令 $\phi_t=t e_t$，标量比较算子满足 $W_ge_t=1/t$。其 HS 范数平方为 $\sum_t1/t^2<\infty$。每个新特征都正交于全部历史特征，所以 $v_t^*=0$，$r_t=y_t=1$。加权平方和为 $\sum_t1/t^2$，但原单位的预测误差一直为 $1$。这是一般特征序列上的尺度反例。

即使自核恒为 $1$，给定任意 $N>1$，也可令 $\phi_t=e_1$ 对 $t<N$ 成立，$\phi_N=e_2$，$W_ge_1=0,\ W_ge_2=1$。此时 $C_{\rm pred}=1$，前 $N-1$ 个残差全为零，第 $N$ 个残差恰为 $1$。这说明单凭预算得不到对每个轨迹和每个末位置均成立的 $C_{\rm pred}/N$ 界。

</details>


```mermaid
flowchart TD
B["加权预算"] --> K["加上统一自核上界"]
  K --> C["原单位预测平方可和"]
  C --> M["前缀平均平方误差上界"]
  C --> T["末位置固定点误差趋零"]
  T --> F["有限层末位置预测"]
  V["有限深度求解误差趋零（I03）"] --> F
  B --> D["剩余算子误差"]
  D --> W["指定算子恢复要求剩余能量趋零（I02）"]
```

## 3.4 有界 AR(p) 轨迹的显式常数

给定有限阶线性递推 $y_t=x_{t+1}=\sum_{j=1}^p A_jx_{t-j+1}$，其中 $A_j\in\mathbb R^{d\times d}$。将历史拼成 $\zeta_t=(x_t,\ldots,x_{t-p+1})\in\mathbb R^{pd}$，记 $B=[A_1\ \cdots\ A_p]$，则 $y_t=B\zeta_t$。假设 $\sup_t\|\zeta_t\|\le R_0$，选仿射核 $K(\zeta,\xi)=1+\zeta^\top\xi$。求预算只需计算两个量：

| 所需量 | 对该递推的取值 |
| --- | --- |
| 标签的表示及其范数 | $\phi(\zeta)=(1,\zeta)$，$W_g=[0\ B]$，$\lVert W_g\rVert_F^2=\sum_j\lVert A_j\rVert_F^2$ |
| 沿轨迹的自核 | $1\le\kappa_t=1+\lVert\zeta_t\rVert^2\le 1+R_0^2$ |

从零初始化的 source 固定点因此满足

$$
\sum_{t\ge1}\|y_t-v_t^*\|^2\le(1+R_0^2)\sum_{j=1}^p\|A_j\|_F^2 .
$$

常数特征保证零状态也有正自核。轨迹有界则须由具体的动力学和初值验证。轨迹可以落在低维子空间，依然享有这条预测保证。


<details>
<summary>展开原有完整推导</summary>

PRED-03 ｜目标表示、自核上界与 AR(p) 常数

定义表示矩阵

$$
W_g=[0\ B]\in\mathbb R^{d\times(1+pd)}.
$$

则对每个状态，

$$
W_g\phi(\zeta_t)=0+B\zeta_t=y_t.
$$

因此递推式与所选特征直接给出精确可实现性。特征空间有限维，$W_g$ 自动为 HS 算子，且

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\lVert B\rVert_F^2
=\sum_{j=1}^{p}\lVert A_j\rVert_F^2.
$$

同时

$$
1\le\kappa_t=1+\lVert\zeta_t\rVert^2\le1+R_0^2.
$$

第 3.2 节的全部假设满足，再以 $\kappa_{\max}=1+R_0^2$ 使用第 3.3 节，便得到所述预算。证明完毕。

仿射常数特征使自核至少为1，因此零状态不会产生分母为零。对齐次线性核 $\phi(\zeta)=\zeta$，若出现 $\zeta_t=0$，则更新公式中的 $\kappa_t$ 为零，必须另行定义跳过或退化规则。本推论没有这个问题。

轨迹有界是本推论的条件。它可由具体递推和初值进一步验证。阶数与输出维度通过 $\zeta_t$、$B$ 的尺寸进入同一预算。

</details>


## 3.5 预算余量与指定算子的恢复（PRED-04）

固定同一个 $W_g$，令 $\Delta_N=\|W_g-W_N\|_{\rm HS}^2$。能量恒等式使其非增、有非负极限。于是

$$
\Delta=\lim_N\Delta_N=\|W_g\|_{\rm HS}^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t},\qquad
\Delta=0\ \Longleftrightarrow\ W_N\longrightarrow W_g\ \text{于 HS 范数}.
$$

例如若特征始终等于同一个单位方向，第一次更新便能预测以后全部标签。比较算子在该方向正交补上的分量仍不可见。因此预测一致与 $\Delta>0$ 可以同时出现。若多个比较算子在轨迹上给出相同标签，应明确选定其中哪个作为恢复目标。

令 $S=\overline{\mathrm{span}}\{\phi_t:t\ge1\}$，$\Pi_S$ 为其正交投影。若访问从起点即按有限周期重复，投影积在 $S$ 上收缩，则 $\Delta=\|W_g(I-\Pi_S)\|_{\rm HS}^2$。一般轨迹要用这个空间公式，须先验证其投影积的相应收敛性质。仅有空间张成本身不能消除 $S$ 内的剩余误差。周期和非周期的严格区分见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

## 3.6 在线先验与深度初值（PRED-05）

若预测器带有先验 $W_0\in{\rm HS}(\mathcal H,\mathbb R^d)$，同一投影证明给出

$$
\sum_{t\le N}\|r_t\|^2/\kappa_t
=\|W_g-W_0\|_{\rm HS}^2-\|W_g-W_N\|_{\rm HS}^2 .
$$

展开 $W_{t-1}$ 可见先验向因果方程引入 $W_0\phi_t$：

$$
v_t^{*,W_0}=W_0\phi_t+\sum_{s<t}(\mathsf{A}_{\rm src})_{t,s}\bigl(y_s-v_s^{*,W_0}\bigr).
$$

若 $W_0$ 消去所有已访问特征，上式还原为原固定点。改变深度初值 $V^0$ 则保留同一 $V^*$，只改变求解起点。source-only 的有限层误差为 $(I-\eta \mathsf{A}_{\rm src})^\ell(V^0-V^*)$。


<details>
<summary>展开原有完整推导</summary>

有限输出维度下的 Hilbert–Schmidt 范数

对于当前有限输出空间 $\mathbb R^d$，一个**有界**线性算子 $W_g:\mathcal H\to\mathbb R^d$ 自动是 HS 算子。若 $(e_j)_{j=1}^d$ 是输出的标准正交基，则

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\sum_{j=1}^{d}\lVert W_g^*e_j\rVert_{\mathcal H}^2
\le d\lVert W_g\rVert_{\mathrm{op}}^2<\infty.
$$

这里的有限范数结论适用于已经实现全部目标的有界算子。

</details>


## 3.7 标签与比较算子有偏差时

取任意 HS 比较算子 $W_{\rm ref}$，记 $F_t=W_{\rm ref}-W_t$ 及 $\epsilon_t=y_t-W_{\rm ref}\phi_t$，则 $r_t=F_{t-1}\phi_t+\epsilon_t$。对同一个在线更新展开平方，有

$$
\sum_{t\le N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|W_{\rm ref}-W_0\|_{\rm HS}^2-\|W_{\rm ref}-W_N\|_{\rm HS}^2 .
$$

交叉项由标签偏差与更新前残差共同决定，符号可以变化。遇到噪声，先写清预测时能看到什么。若精确观察状态而过程创新在历史条件下均值为零，$Bz_t$ 是已知动力学的一步条件均值。预测实际下一状态还要承担创新方差。若传感器测得 $\tilde x_t=x_t+e_t$，把两个带误差的滞后代入回归会引入 $e_{t+1}-A_1e_t-A_2e_{t-1}$，它与带噪输入共享误差项。两种观测协议需要各自的统计假设。本节的代数恒等式在给定序列上成立。采用 raw 时则应首先检验缩放目标，且其约束残差为 $\kappa_t r_t$，相应能量项为 $\kappa_t\|r_t\|^2$。有限周期的相容性检验见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)。


<details>
<summary>展开原有完整推导</summary>

PRED-06 ｜模型失配时的能量差与望远镜求和

直接展开误差平方：

$$
\begin{aligned}
\lVert F_t\rVert_{\mathrm{HS}}^2
&=\left\lVert F_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\right\rVert_{\mathrm{HS}}^2\\
&=\lVert F_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{2\langle F_{t-1}\phi_t,r_t\rangle}{\kappa_t}
+\frac{\lVert r_t\rVert^2}{\kappa_t}\\
&=\lVert F_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{\lVert r_t\rVert^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}.
\end{aligned}
$$

对 $t=1,\ldots,N$ 求和，左侧的相邻误差能量依次相消，得到正文中的有限前缀恒等式。

</details>



<details>
<summary>展开原有完整推导</summary>

延伸阅读与证明出处

[论文框架](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) · [论文主要结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [预测预算证明稿](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory/04_prediction.md) · [预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499) · [周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)

</details>


表示范数与自核上界取决于所选的核、真实动力学和输入尺度。[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) 接着构造一族二阶系统共用的度量，并计算统一预算需要的两个常数。若关心的是哪些动力学参数可以辨识，后续条件见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

## 本章问题定位

| 问题 | 逻辑位置 | 已有结论或证据 | 尚待回答 | 备选方案（待作者决定） |
| --- | --- | --- | --- | --- |
| I01 特征可实现性 | §3.1 的共同表示进入 §3.2 投影递推 | 单一有限范数 $W_g$ 给出加权预算。有界自核给出原单位一致性 | 只有逐前缀插值时，能否控制表示范数？ | 固定特征，跟踪随约束增加的最小插值范数。 |
| I02 指定算子恢复 | §3.5 能量等式的剩余项 | 轨迹预测可趋准而剩余能量为正 | 余额来自不可见方向，还是访问次序？ | 对照第 6 章的可见投影与有序积。 |
| I05 噪声与可辨识信息 | §3.7 近似表示的交叉项 | 有限前缀恒等式成立。已有训练模型的过程与观测噪声评测见第 7 章 | 给定观测协议和输入激励，预测风险与参数误差各能保证多少？ | 分别比较真实下一状态、条件均值和带噪读数。明确参考方法已知的信息。 |


---

<a id="source-s04"></a>

# S04｜04｜二阶共享几何与统一预算

原始来源：[打开来源](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43)。

要让同一组 Attention 分数适用于不同的二阶系统，先要找到这些系统共同保持的几何量。本章固定一个度量 $G_\tau$，求出所有保持它的线性二阶系统，再由度量指数核计算 source CKD 的误差预算。这里跨任务共享的是核与计算规则。每个系统仍有自己的物理矩阵 $B$ 和目标表示 $W_g$。单轨迹预算见 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)。



## 4.1 二阶预测器需要什么样的共同能量

把两个滞后系数写成 $A_1,A_2\in\mathbb R^{d\times d}$。目标矩阵 $B=[A_1\ \ A_2]$ 产生下一状态，伴随矩阵 $C$ 还要把当前状态移入第二块：

$$
y_t=A_1x_t+A_2x_{t-1}=Bz_t,\qquad
z_{t+1}=Cz_t,\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
$$

给定一个对称正定矩阵 $P$，能量 $E_P(z)=z^\top Pz$ 对任意初态逐步守恒，当且仅当 $C^\top PC=P$。这是对所有状态成立的矩阵恒等式。只在一条轨迹上测得能量不变，首先得到的是这些轨迹点上的等式。

若取 $P=I_{2d}$，则

$$
C^\top C=I_{2d}\quad\Longleftrightarrow\quad A_1=0,\quad A_2\in O(d),
\qquad O(d)=\{Q\in\mathbb R^{d\times d}:Q^\top Q=I_d\}.
$$

原因是第二块已原样保留 $x_t$。若第一块也通过 $A_1$ 接收它，单取 $z=(\xi,0)$ 就会多出平方长度 $\|A_1\xi\|^2$。为容纳两条滞后项同时起作用的情形，固定 $d\ge1$ 与 $|\tau|<1$，给当前状态与上一状态加入交叉项：

$$
P=G_\tau=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\qquad
E_{G_\tau}(\xi,\zeta)=\|\xi\|^2+2\tau \xi^\top \zeta+\|\zeta\|^2.
$$

对这个预先选定的 $G_\tau$，保持能量的系数恰好是 $A_2=Q\in O(d),\ A_1=\tau(Q-I_d)$。在每条非零轨迹上，把输入和标签同除以初始能量的平方根，再用度量指数核运行 source CKD。其固定点的下一状态平方误差之和至多为 $ed/(1-\tau^2)$。界对全族和所有非零初态相同。


<details>
<summary>展开原有完整推导</summary>

GEO-01｜伴随矩阵的欧氏正交条件

直接相乘：

$$
C^\top C=
\begin{pmatrix}
A_1^\top A_1+I_d&A_1^\top A_2\\
A_2^\top A_1&A_2^\top A_2
\end{pmatrix}.
$$

若它等于 $I_{2d}$，左上块给出 $A_1^\top A_1=0$。由于

$$
\operatorname{tr}(A_1^\top A_1)=\lVert A_1\rVert_F^2,
$$

必有 $A_1=0$。右下块则给出 $A_2^\top A_2=I_d$。反之，代入 $A_1=0$ 和 $A_2^\top A_2=I_d$，四个块分别为 $I_d,0,0,I_d$，结论成立。

</details>


## 4.2 正定性怎样把能量守恒变成轨迹有界

$G_\tau$ 在和方向 $(\xi,\xi)$ 与差方向 $(\xi,-\xi)$ 上分别乘以 $1+\tau$ 与 $1-\tau$。各方向子空间的维数为 $d$。$\tau=0$ 时两个值重合。于是 $|\tau|<1$ 恰好保证正定。若 $C$ 保持 $G_\tau$，记 $s_\tau^2=z_1^\top G_\tau z_1$，则每个 $t$ 都有

$$
z_t^\top G_\tau z_t=s_\tau^2,\qquad
\|z_t\|^2\le \frac{s_\tau^2}{1-|\tau|}.
$$

令 $R_\tau=G_\tau^{1/2}$，坐标 $R_\tau z$ 的欧氏平方长度恰是这个能量。同一个 $R_\tau$ 也用于后面的核分数。


<details>
<summary>展开原有完整推导</summary>

GEO-02｜正定性、逆矩阵、范数等价与白化

对 $z=(\xi,\zeta)\in\mathbb R^{2d}$，

$$
z^\top G_\tau z
=\lVert \xi\rVert^2+\lVert \zeta\rVert^2+2\tau \xi^\top \zeta.
$$

用和、差方向分解，

$$
z^\top G_\tau z
=\frac{1+\tau}{2}\lVert \xi+\zeta\rVert^2
+\frac{1-\tau}{2}\lVert \xi-\zeta\rVert^2.
$$

两组特征方向各有维数 $d$，上式给出

$$
G_\tau\succ0
\quad\Longleftrightarrow\quad
\lvert\tau\rvert<1.
$$

在这一范围，

$$
G_\tau^{-1}
=\frac1{1-\tau^2}
\begin{pmatrix}
I_d&-\tau I_d\\
-\tau I_d&I_d
\end{pmatrix},
$$

且

$$
(1-\lvert\tau\rvert)\lVert z\rVert^2
\le z^\top G_\tau z
\le(1+\lvert\tau\rvert)\lVert z\rVert^2.
$$

令 $R_\tau=G_\tau^{1/2}$ 为对称正定平方根，则 $\lVert R_\tau z\rVert^2=z^\top G_\tau z$。这套状态空间几何同时度量当前状态、上一状态及二者的交叉项。

若 $C^\top G_\tau C=G_\tau$，则白化后的矩阵

$$
O=R_\tau C R_\tau^{-1}
$$

满足

$$
O^\top O
=R_\tau^{-1}C^\top G_\tau C R_\tau^{-1}=I_{2d}.
$$

因此这个 $C$ 与欧氏正交矩阵相似。也可直接迭代等距恒等式得到

$$
z_t^\top G_\tau z_t=z_1^\top G_\tau z_1,
$$

再由范数等价推出该轨迹有界。

</details>


## 4.3 哪些系数保持这个度量

固定 $G_\tau$，让实方阵 $A_1,A_2$ 变化。对应的等距条件为

$$
C^\top G_\tau C=G_\tau
\quad\Longleftrightarrow\quad
A_2=Q\in O(d),\qquad A_1=\tau(Q-I_d).
$$

右下块检测第二个系数的正交性，非对角块随后唯一决定第一个系数。左上块在这两条条件下自动满足。

```mermaid
flowchart TD
    G["等距等式"] --> D["右下块"]
    G --> O["非对角块"]
    D --> Q["第二滞后项为正交 Q"]
    O --> A["A₁ = τ(Q − I)"]
    Q --> F["同一 Gτ 的完整系统族"]
    A --> F
```


<details>
<summary>展开原有完整推导</summary>

GEO-03｜等距系统族的必要性与充分性

先计算

$$
G_\tau C=
\begin{pmatrix}
A_1+\tau I_d&A_2\\
\tau A_1+I_d&\tau A_2
\end{pmatrix}.
$$

再左乘 $C^\top$，得到

$$
C^\top G_\tau C=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d
&(A_1^\top+\tau I_d)A_2\\
A_2^\top(A_1+\tau I_d)
&A_2^\top A_2
\end{pmatrix}.
$$

**必要方向。**假设该矩阵等于 $G_\tau$。右下块给出

$$
A_2^\top A_2=I_d.
$$

因为 $A_2$ 是方阵，它可逆且 $A_2^{-1}=A_2^\top$。记 $Q=A_2\in O(d)$。右上块满足

$$
(A_1^\top+\tau I_d)Q=\tau I_d.
$$

右乘 $Q^\top$，

$$
A_1^\top+\tau I_d=\tau Q^\top,
$$

再转置即得 $A_1=\tau(Q-I_d)$。右下块同时给出了 $A_2$ 的可逆性。

**充分方向。**设 $A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$。

右下块为 $Q^\top Q=I_d$。右上块为

$$
(\tau(Q^\top-I_d)+\tau I_d)Q=\tau Q^\top Q=\tau I_d.
$$

左下块是它的转置，亦为 $\tau I_d$。左上块可直接展开。其超出 $I_d$ 的部分为

$$
\begin{aligned}
A_1^\top A_1+\tau(A_1^\top+A_1)
&=\tau^2(Q^\top-I_d)(Q-I_d)
+\tau^2(Q^\top+Q-2I_d)\\
&=\tau^2(2I_d-Q^\top-Q)
+\tau^2(Q^\top+Q-2I_d)\\
&=0.
\end{aligned}
$$

故左上块恰为 $I_d$，四块均与 $G_\tau$ 相同，充分方向成立。证明完毕。

</details>


固定 $\tau$ 后，成员为

$$
C_Q=
\begin{pmatrix}
\tau(Q-I_d)&Q\\
I_d&0
\end{pmatrix},
\qquad Q\in O(d).
$$

$G_\tau$ 不依赖 $Q$。当 $\tau\ne0$ 且 $Q\ne I_d$，$A_1,A_2$ 都非零，族内因此包含两条滞后项 同时作用的系统。

在 $\tau\ne0$ 时，两个系数成比例的条件为

$$
\exists c\in\mathbb R:\ A_1=cA_2
\quad\Longleftrightarrow\quad Q\in\{I_d,-I_d\}.
$$


<details>
<summary>展开原有完整推导</summary>

两个滞后系数何时成比例

证明直接来自 $\tau(Q-I_d)=cQ$，即 $(\tau-c)Q=\tau I_d$。因 $\tau\ne0$，必有 $c\ne\tau$，所以 $Q$ 是标量倍数的单位阵。再用 $Q$ 正交，标量只能为 $1$ 或 $-1$。反向分别取 $c=0$ 与 $c=2\tau$。当 $\tau=0$ 时，任何 $Q$ 都有 $A_1=0=0A_2$。在 $d=1$ 时，$O(1)=\{1,-1\}$，所以该成比例条件对全族成立。

</details>


对三周期例 $x_0=1,x_1=2$、$A_1=A_2=-1$，可取 $\tau=1/2$。其拼接状态的 $G_{1/2}$ 能量恒为7。因此度量线性核的自核恒为7。raw 规则仍投影到缩放目标，但缩放变成常数，可由 $7W_g$ 表示。这个例子展示了不变度量怎样把自核变成常数，实例定义见 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)。

## 4.4 怎样计算偏离守恒的程度

如果系数仍满足 $A_1=\tau(A_2-I_d)$，但暂不要求 $A_2$ 正交，定义 $D=A_2^\top A_2-I_d$。对任意 $z=(\xi,\zeta)$，单步能量变化可直接在 $d$ 维计算：

$$
E_{G_\tau}(Cz)-E_{G_\tau}(z)=(\tau \xi+\zeta)^\top D(\tau \xi+\zeta).
$$

对应的整个矩阵是

$$
C^\top G_\tau C-G_\tau
=\begin{pmatrix}\tau I_d\\I_d\end{pmatrix}D\begin{pmatrix}\tau I_d&I_d\end{pmatrix}
=\begin{pmatrix}\tau^2D&\tau D\\\tau D&D\end{pmatrix}.
$$

这把指定系数关系内的单步检验化为对 $D$ 的检验。多步能量漂移还取决于沿途状态，迁移精确守恒时的无限时域预算需要另证。


<details>
<summary>展开原有完整推导</summary>

GEO-04｜等距缺陷的四个块

右下块直接是 $D$。右上块为

$$
(\tau(A_2^\top-I_d)+\tau I_d)A_2-\tau I_d
=\tau(A_2^\top A_2-I_d)=\tau D.
$$

左下块由转置得到 $\tau D$。左上块减去 $I_d$ 后，

$$
\begin{aligned}
&\tau^2(A_2^\top-I_d)(A_2-I_d)
+\tau^2(A_2^\top+A_2-2I_d)\\
&\hspace{1cm}=\tau^2(A_2^\top A_2-I_d)=\tau^2D.
\end{aligned}
$$

四块合并即得恒等式。

</details>


## 4.5 全族共享的正定度量有多少种

现在固定 §4.3 的整族 $\{C_Q:Q\in O(d)\}$，让度量变化。设 $\widetilde G$ 是任意实对称矩阵。则

$$
\bigl[\ \forall Q\in O(d),\ C_Q^\top\widetilde G C_Q=\widetilde G\ \bigr]
\quad\Longleftrightarrow\quad
\widetilde G=\rho G_\tau,\quad \rho\in\mathbb R.
$$

正定度量恰对应 $\rho>0$。只固定一个成员时可以有更多选择，例如交换矩阵保持所有对角块相同、交叉块对称的相应对称型。这里固定几何选系统（§4.3）和固定全族选几何（本节）的量词方向不同。


<details>
<summary>展开原有完整推导</summary>

GEO-05｜公共度量的唯一性与单个系统的反例

写

$$
\widetilde G=\begin{pmatrix}M_{11}&M_{12}\\M_{12}^\top&M_{22}\end{pmatrix},
$$

其中 $M_{11},M_{22}$ 对称。

**第一步：使用 $Q=I_d$。**此时 $C_I$ 交换两块，

$$
C_I=\begin{pmatrix}0&I_d\\I_d&0\end{pmatrix},
\qquad
C_I^\top \widetilde G C_I=
\begin{pmatrix}M_{22}&M_{12}^\top\\M_{12}&M_{11}\end{pmatrix}.
$$

与 $\widetilde G$ 相等给出 $M_{22}=M_{11}$、$M_{12}=M_{12}^\top$。

**第二步：使用所有 $Q$ 的右下块。**一般 $C_Q^\top \widetilde G C_Q$ 的右下块为 $Q^\top M_{11} Q$，所以

$$
Q^\top M_{11} Q=M_{11}\qquad\text{对所有 }Q\in O(d).
$$

取对角元为 $\pm1$ 的符号矩阵。对任何 $i\ne j$，可令两个符号相反，从而迫使 $(M_{11})_{ij}=0$。再取交换坐标的置换矩阵，迫使所有对角元相等。因此 $M_{11}=\rho I_d$。

**第三步：使用右上块。**代入 $A_1=\tau(Q-I_d)$、$A_2=Q$、$M_{11}=\rho I_d$，该块的等式为

$$
\rho\tau(Q^\top-I_d)Q+M_{12}Q=M_{12}.
$$

利用 $Q^\top Q=I_d$，等价于

$$
(M_{12}-\rho\tau I_d)(Q-I_d)=0
\qquad\text{对所有 }Q\in O(d).
$$

明确取 $Q=-I_d$，则 $Q-I_d=-2I_d$ 可逆，得到 $M_{12}=\rho\tau I_d$。故 $\widetilde G=\rho G_\tau$。反之，由 §4.3，任意标量倍数都对整个族不变。正定性由 §4.2 给出 $\rho>0$。

**单个系统的情形。**当 $d=1,Q=1$ 时，$C_Q$ 只是交换矩阵。每个

$$
\widetilde G=\begin{pmatrix}\xi&\zeta\\\zeta&\xi\end{pmatrix}
$$

都满足 $C_Q^\top \widetilde G C_Q=\widetilde G$。当 $\xi>\lvert \zeta\rvert$ 时它还是正定的。其中有与固定 $G_\tau$ 不成比例的度量。因此一维性来自整个 $O(d)$ 族的共同约束。

</details>


## 4.6 下一状态在共同指数核中怎样表示

选 $K_G(z,q)=\exp(z^\top G_\tau q)$，令 $\phi_G$ 为其特征映射。在长度为 $T$ 的前缀中，source CKD 的权重是 $(\mathsf{A}_{\rm src})_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)$。对角为一，固定点即再做一层 CKD 更新后保持不变的预测，满足 $v_t^*=\sum_{s<t}(\mathsf{A}_{\rm src})_{ts}(y_s-v_s^*)$。固定生成轨迹的 $Q$，其真实目标为

$$
y_t=B_Qz_t,\qquad B_Q=[\tau(Q-I_d)\ \ Q].
$$

为了对所有历史长度使用同一误差预算，要在一个固定特征空间上用一个算子表示整条轨迹。取各阶对称张量空间带标准张量内积的 Hilbert 直和（对称 Fock 空间）

$$
\mathcal H=\bigoplus_{m\ge0}\mathrm{Sym}^m(\mathbb R^{2d})
$$

及其特征实现

$$
\phi_G(z)=\bigoplus_{m\ge0}\frac{(R_\tau z)^{\otimes m}}{\sqrt{m!}},
\qquad R_\tau=G_\tau^{1/2},
$$

并令 $\pi_1$ 为一次分量投影，则

$$
W_g=B_QR_\tau^{-1}\pi_1
$$

满足

$$
W_g\phi_G(z)=B_Qz,\qquad
\lVert W_g\rVert_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
$$

计算范数所用的矩阵恒等式是 $B_QG_\tau^{-1}B_Q^\top=I_d/(1-\tau^2)$。特征映射由 $d,\tau$ 决定。对每个 $Q$ 各有其表示 $W_g$。表示对所有 $z\in\mathbb R^{2d}$ 精确成立。等式中的 HS 指 Hilbert–Schmidt 范数。若只在某条轨迹上匹配标签，可以比较满足较少约束的其他表示。


<details>
<summary>展开原有完整推导</summary>

GEO-06｜矩阵恒等式与一次特征表示

由 §4.2 的逆矩阵，

$$
\begin{aligned}
B_QG_\tau^{-1}
&=\frac1{1-\tau^2}
[\tau(Q-I_d)\ \ Q]
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix}\\
&=\frac1{1-\tau^2}
[-\tau I_d\ \ (1-\tau^2)Q+\tau^2I_d].
\end{aligned}
$$

右乘

$$
B_Q^\top=
\begin{pmatrix}
\tau(Q^\top-I_d)\\Q^\top
\end{pmatrix}
$$

后，分子为

$$
\begin{aligned}
&-\tau^2(Q^\top-I_d)
+\big((1-\tau^2)Q+\tau^2I_d\big)Q^\top\\
&=-\tau^2Q^\top+\tau^2I_d
+(1-\tau^2)I_d+\tau^2Q^\top=I_d.
\end{aligned}
$$

故矩阵恒等式成立。

特征内积满足

$$
\langle\phi_G(z),\phi_G(q)\rangle
=\sum_{m\ge0}\frac{(z^\top G_\tau q)^m}{m!}
=e^{z^\top G_\tau q}.
$$

一次块是 $R_\tau z$。$W_g$ 只在该块非零，所以

$$
W_g\phi_G(z)=B_QR_\tau^{-1}R_\tau z=B_Qz.
$$

它只作用在 $2d$ 维一次块上，因此为有限秩 HS 算子，且

$$
\begin{aligned}
\lVert W_g\rVert_{\mathrm{HS}}^2
&=\lVert B_QR_\tau^{-1}\rVert_F^2\\
&=\operatorname{tr}(B_QR_\tau^{-1}R_\tau^{-\top}B_Q^\top)\\
&=\operatorname{tr}(B_QG_\tau^{-1}B_Q^\top)
=\frac{d}{1-\tau^2}.
\end{aligned}
$$

证明完毕。

</details>


这里使用点积指数核 $e^{z^\top Gq}$ 的对称 Fock 表示。完整 RKHS 的空间结构与一次块坐标约定见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

## 4.7 同一物理轨迹的两种预测预算

固定 $Q$ 和非零 $z_1$。先在原坐标上运行 source CKD，再考虑另一次运行，把所有输入和目标换为

$$
\bar z_t=z_t/s_\tau,\qquad \bar y_t=y_t/s_\tau=B_Q\bar z_t,
\qquad s_\tau=(z_1^\top G_\tau z_1)^{1/2}.
$$

两次分别从零开始，每次都使用在本次输入上重新计算的权重。记 $r_t=y_t-v_t^*$、$\bar r_t=\bar y_t-\bar v_t^*$。单位能量和原尺度的自核不同，须分别代入投影预算。

| 输入和读出单位 | 自核 | 全时域平方误差上界 |
| --- | --- | --- |
| 原输入预测 $y_t$ | $e^{s_\tau^2}$ | $\sum_t\lVert r_t\rVert^2\le e^{s_\tau^2}d/(1-\tau^2)$ |
| 归一化输入预测 $\bar y_t$ | $e$ | $\sum_t\lVert \bar r_t\rVert^2\le ed/(1-\tau^2)$ |
| 归一化输入，输出乘回 $s_\tau$ 预测 $y_t$ | $e$ | $\sum_t\lVert y_t-s_\tau\bar v_t^*\rVert^2\le s_\tau^2ed/(1-\tau^2)$ |

对任一固定轨迹，两次运行的残差分别趋零。单位能量时，统一预算另给出前 $T$ 个位置的平均平方误差至多为 $ed/[T(1-\tau^2)]$。这是时间平均界。对某一指定末位 $T$ 的误差速率，需要更多信息。

```mermaid
flowchart TD
    P["同一物理轨迹"] --> U["原尺度输入"]
    P --> S["输入除以尺度 sτ"]
    U --> KU["自核为 exp(sτ²)"]
    S --> KS["自核为 e"]
    KU --> BU["原尺度残差预算"]
    KS --> BS["归一化残差预算"]
    BS --> PH["换回物理单位的预算（I06）"]
    U -. 权重逐项幂关系 .-> S
```


<details>
<summary>展开原有完整推导</summary>

GEO-07｜原尺度、单位能量与物理单位的预算

两次运行都从 $W_0=0$ 开始。以未加横线的符号说明恒等式。记 $\kappa_t=\|\phi_t\|^2$，单位特征 $\nu_t=\phi_t/\sqrt{\kappa_t}$，正交补投影 $P_t=I-\nu_t\nu_t^*$。由固定点递推逐项展开可得 $v_t^*=W_{t-1}\phi_t$、$W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$。写 $E_t=W_g-W_t$，精确表示给出 $r_t=E_{t-1}\phi_t$，于是 $E_t=E_{t-1}P_t$。在以 $\phi_t/\sqrt{\kappa_t}$ 开头的正交基上计算 HS 范数平方，有

$$
\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2
=\|r_t\|^2/\kappa_t.
$$

以下分别代入本次运行的常数自核并求和。

**原尺度轨迹。**

令 $y_t=B_Qz_t$、$W_0=0$，预测和残差记为 $v_t^*,r_t$。自核恒为 $e^{s_\tau^2}$。使用 §4.6 与 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 的 PRED-01/02：

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{e^{s_\tau^2}}
=\frac{d}{1-\tau^2}
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert r_t\rVert^2
\le e^{s_\tau^2}\frac{d}{1-\tau^2},
\qquad r_t\longrightarrow0.
$$

**单位能量轨迹。**

输入 $\bar z_t$，标签 $\bar y_t=B_Q\bar z_t$，预测、残差和在线算子记作 $\bar v_t^*,\bar r_t,\bar W_t$。自核恒为 $e$。同一个表示算子 $W_g=B_QR_\tau^{-1}\pi_1$ 仍满足 $W_g\phi_G(\bar z_t)=\bar y_t$。因此

$$
\sum_{t=1}^{N}\frac{\lVert\bar r_t\rVert^2}{e}
=\frac{d}{1-\tau^2}
-\lVert W_g-\bar W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert\bar r_t\rVert^2
\le e\frac{d}{1-\tau^2},
\qquad\bar r_t\longrightarrow0.
$$

若将这一条归一化算法的输出换回物理单位，误差为

$$
\varepsilon_t:=y_t-s_\tau\bar v_t^*
=s_\tau\bar r_t,
\qquad
\sum_{t\ge1}\lVert\varepsilon_t\rVert^2
\le s_\tau^2e\frac{d}{1-\tau^2}.
$$

物理单位下的 $\varepsilon_t$ 对应归一化算法的输出。

</details>



<details>
<summary>展开原有完整推导</summary>

完整计算：权重缩放关系与精确反例

对因果位置 $j\le t$，原尺度与单位能量 source 权重分别为

$$
(\mathsf{A}_{\rm src})_{t,j}
=e^{z_t^\top G_\tau z_j-s_\tau^2},
\qquad
(\overline{\mathsf{A}_{\rm src}})_{t,j}
=e^{\bar z_t^\top G_\tau\bar z_j-1}.
$$

由 $z_t=s_\tau\bar z_t$，

$$
(\mathsf{A}_{\rm src})_{t,j}=((\overline{\mathsf{A}_{\rm src}})_{t,j})^{s_\tau^2}.
$$

输入缩放因此转化为权重的逐项幂。第一位置预测为零，第二位置给出

$$
r_2=y_2-(\mathsf{A}_{\rm src})_{2,1}y_1,
\qquad
s_\tau\bar r_2=y_2-(\overline{\mathsf{A}_{\rm src}})_{2,1}y_1,
$$

所以

$$
r_2-s_\tau\bar r_2=((\overline{\mathsf{A}_{\rm src}})_{2,1}-(\mathsf{A}_{\rm src})_{2,1})y_1.
$$

只要权重不同且 $y_1\ne0$，两种残差便不同。

例如取 $d=1,\tau=1/2,Q=-1,z_1=(2,0)$。此时 $s_\tau=2$，

$$
z_2=(-2,2),\qquad
z_1^\top G_\tau z_2=-2,\qquad
y_1=-2,\quad y_2=0.
$$

于是

$$
(\mathsf{A}_{\rm src})_{2,1}=e^{-6},\qquad (\overline{\mathsf{A}_{\rm src}})_{2,1}=e^{-3/2},
$$

$$
r_2=2e^{-6},\qquad s_\tau\bar r_2=2e^{-3/2}.
$$

这给出了两条残差不同的精确例子。各自仍满足相应预算。实例入口为 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)。

</details>


## 4.8 从固定点预测到有限深度的输出（GEO-08）

第 4 章的预算针对固定点。给定长度 $T$ 的归一化输入，令 $V^{\ell}$ 为完成 $\ell$ 次迭代后的全部预测。把已知的 $\bar y_1,\ldots,\bar y_{T-1}$ 按行写入 $\widehat Y$，末行任取。单位下三角的 source 矩阵 $\mathsf{A}_{\rm src}$ 给出方程

$$
\mathsf{A}_{\rm src}\bar V^*=(\mathsf{A}_{\rm src}-I)\widehat Y,\qquad
V^{\ell+1}-\bar V^*=(I-\mathsf{A}_{\rm src})(V^{\ell}-\bar V^*)\qquad(\eta=1).
$$

$\mathsf{A}_{\rm src}-I$ 只读取严格过去的标签。由于 $(I-\mathsf{A}_{\rm src})^T=0$，在精确算术下，若每层忠实实现同一 source 更新，取总深度 $L=T$ 即有 $v_T^{T}=\bar v_T^*$。于是这条深度路径上的网络输出继承固定点预测预算。构造所需的 token、分数、边界和无行分母指数头见 [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。

```mermaid
flowchart TD
    G["共享能量与目标表示"] --> B["第3章 source 预算"]
    B --> R["固定点残差趋零"]
    H["第5章双头精确实现"] --> D["同一更新重复 T 层（I03）"]
    N["source 对角为一"] --> D
    D --> E["网络输出等于固定点"]
    R --> C["单位能量轨迹的预测一致性"]
    E --> C
```

## 4.9 预测预算的范围与应用

**可直接使用的结论。**已知 $d,\tau$ 且系统属于 §4.3 的族时，可以预设核 $e^{z^\top G_\tau q}$，用观测到的初始状态对计算 $s_\tau$，再在新轨迹上做因果预测。对单位能量输入，固定点的累计预算和时间平均界对 $Q,z_1$ 统一。末位结论的量词是每条固定轨迹上 $\bar r_T\to0$。仅凭统一累计界无法推出 $\sup_{Q,z_1\ne0}\|\bar r_T\|\to0$，因为误差出现的时刻可能随轨迹变化。

**与训练任务的对应。**守恒子族取 $a=1$。训练数据还包括 $0<a<1$ 的成员，其物理系数为 $A_1=a\tau(Q-I_d)$、$A_2=a^2Q$。这时各模态的特征值模同为 $a$。本章针对守恒轨迹的单位能量预算使用 $a=1$。共享几何的已有比较包含 288 条轨迹，检验了预算、短前缀预测和度量扰动。[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)

**对数据的启示。**如果观测序列近似满足守恒关系，可以测量 $E_{G_\tau}(z_{t+1})-E_{G_\tau}(z_t)$，并比较使用该度量前后的预测误差。把这项诊断用于带噪系统、由训练估计 $G$ 或跨系统选择 $\tau$，都需要另外验证。精确的系数关系、核选择与初始化是本页预算的前提。


<details>
<summary>展开原有完整推导</summary>

参数边界与适用对象

| 参数或对象 | 数学作用 |
| --- | --- |
| $\tau=0$ | $G_0=I$，$A_1=0,A_2=Q$。等距刻画和预算仍成立，奇偶子序列按 $x_{t+1}=Qx_{t-1}$ 解耦。 |
| $Q=I_d$ | $A_1=0$，$C$ 交换两块，仍属于共享族。 |
| $z_1=0$ | 原尺度轨迹与标签恒零，指数自核为 $1$。$s_\tau=0$，单位能量归一化无定义。 |
| $\lvert\tau\rvert=1$ | $G_\tau$ 退化。平方根的逆、范数等价和现有预算常数失去适用性。 |
| $\lvert\tau\rvert\to1$ | 度量条件数 $(1+\lvert\tau\rvert)/(1-\lvert\tau\rvert)$ 和表示范数常数增大。它们描述上界中的常数。 |
| 一个固定 $Q$ | 不变型空间可以多维。公共不变型的一维结论以整个 $O(d)$ 为量词。 |
| 一般 AR(2) | 伴随状态表示适用。本页共享度量的系数条件为 $A_1=\tau(Q-I_d),A_2=Q$。 |
| 点积指数核 | 一次特征块给出有限范数的线性目标表示。 |

在 $\tau=1,Q=-I_d$ 的边界，每个坐标的标量递推的特征多项式为 $(\lambda+1)^2$，轨迹可出现带交替符号的线性增长。带两条非零滞后项的原结论取 $0<|\tau|<1$。$\tau=0$ 保留上述代数结构，并使第一滞后系数为零。

</details>



<details>
<summary>展开原有完整推导</summary>

共享几何怎样引出第 6 章的算子恢复问题

记 $S=\overline{\operatorname{span}}\{\phi_G(z_t):t\ge1\}$ 为观察轨迹在指数 RKHS 中张成的闭子空间，$H_1=\mathrm{Sym}^1(\mathbb R^{2d})$ 为一次特征块。非零初态的轨迹位于二次曲面 $z^\top G_\tau z-s_\tau^2=0$，该多项式在原点非零。对称 Fock 坐标下，REC-06 的论证用壳上的消失多项式推导 $S\cap H_1=\{0\}$（待复核）。将这一关系接到在线算子的恢复缺口，还需要周期投影积收敛或其他充分的投影积条件。若把 $B_Q$ 视为无额外约束的线性读出，其可辨识性还需检查状态对张成的输入空间。利用已知参数族则是另一种识别问题。[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)


</details>



<details>
<summary>展开原有完整推导</summary>

延伸阅读与证明出处

[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文 Theorem 3 / Corollary 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [companion geometry 附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [共享几何](https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e) · [预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499) · [周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21) · [证明修正与边界](https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)

</details>


## 本章问题定位

| 问题 | 逻辑位置 | 已有结论或证据 | 尚待回答 | 备选方案（待作者决定） |
| --- | --- | --- | --- | --- |
| I02 可见空间与完整算子 | §4.6 的一次块表示，§4.9 的单壳约束 | 每个任务都有明确的有限范数 $W_g$。单壳空间分离论证待复核 | 轨迹能检验这个表示的哪些方向？ | 沿第 6 章分别核对可见子空间和指定表示的静态缺口。 |
| I03 有限深度 | §4.8 从固定点预算到网络末位输出 | 精确 source 在 $\eta=1,L=T$ 时继承预测保证 | 固定 $L$、增长 $T$ 时能否控制真实标签方向上的误差？ | 以同一轨迹的三角解作参照。 |
| I06 长度与尺度 | §4.7 的两次核计算及物理单位换算 | 改变输入尺度会改变指数核权重。已给出三种单位的预算 | 跨长度或阻尼比较中，有多少变化来自能量与计分单位？ | 保持物理尾段相同，并列原单位误差和能量分层误差。 |


---

<a id="source-s05"></a>

# S05｜05｜Attention 实现、深度与整体保证

原始来源：[打开来源](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。

给定前缀 $x_0,\ldots,x_T$，如何让 Transformer 的末位预测 $x_{T+1}$？在位置 $t$，两个因果 Attention 头分别读取旧预测和已经揭晓的标签。其查询和键来自二阶状态 $z_t=(x_t,x_{t-1})$ 及其移位。前缀固定后，时间位置 $t$ 不变，只有预测槽 $v_t^{(\ell)}$ 随层数 $\ell=0,\ldots,L$ 更新。

本章先给出一组显式共享层参数，再确定其在精确算术、有限深度和浮点实现下各自能保证什么。$W_t$ 表示从该上下文的前 $t$ 个标签推得的在线算子，$\theta$ 表示网络参数。求解步长 $\eta$ 作用在深度方向；以下固定点对应的在线投影取完整增益 $\omega_t=1$。



## 5.1 一层究竟要计算哪两个和

记 $y_s=x_{s+1}$。在位置 $t$ 可见的最新标签是 $y_{t-1}=x_t$，当前目标 $y_t$ 尚待预测。对给定的因果权重 $\mathsf A_{ts}$ 和步长 $\eta>0$，第 $\ell+1$ 层应当计算

$$
v_t^{(\ell+1)}=v_t^{(\ell)}
-\eta\sum_{s\le t}\mathsf A_{ts}v_s^{(\ell)}
+\eta\sum_{s<t}\mathsf A_{ts}y_s.
$$

第一个和包含当前位置的旧预测，第二个和到前一位置为止。令 $V^{(\ell)}$ 将全部 $v_t^{(\ell)}$ 按行堆叠，$\widehat Y$ 的前 $T-1$ 行放置已知标签，末行任取。写 $\mathsf A_{<}$ 为 $\mathsf A$ 的严格下三角部分，固定点方程就是 $\mathsf A V^*=\mathsf A_{<}\widehat Y$。

**IMP-01｜来源自核写入分数。** 选实正定矩阵 $G=R^\top R$ 与核 $K_G(z,q)=\exp(z^\top Gq)$。除以每个来源自己的自核 $\kappa_s=K_G(z_s,z_s)$，在指数分数里等于减去 $\lambda_s=\log\kappa_s=z_s^\top Gz_s$。因而

$$
\widetilde h_{ts}=z_t^\top Gz_s-\lambda_s,\qquad
(\mathsf A_{\rm src})_{ts}=\mathbf1_{s\le t}\exp(\widetilde h_{ts}),\qquad (\mathsf A_{\rm src})_{tt}=1.
$$

在精确准备的 token 上，一对无行分母的指数头可以逐项实现 $\mathsf A=\mathsf A_{\rm src}$。步长为 $1$ 时，重复同一层 $T$ 次即可达到该前缀的固定点。在第 4 章定义的共享度量二阶系统族上（输入按初始能量归一化），这让实际末位读出继承固定点的预测一致性。若两头均采用标准行 softmax 并匹配分母，得到另一个迭代，固定点相同，有限深度行为需另算。[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43)

| 权重 | 头内的分数及归一化 | CKD 权重和后果 |
| --- | --- | --- |
| raw | $z_t^\top Gz_s$，无行分母 | 使用原始核值，在线约束目标为 $\kappa_ty_t$ |
| source | $\widetilde h_{ts}$，无行分母 | $\mathsf A=\mathsf A_{\rm src}$，在线约束目标为 $y_t$，对角为 1 |
| row(source) | $\widetilde h_{ts}$，按行 softmax | 两头分母匹配时 $\mathsf A_{ts}=(\mathsf A_{\rm src})_{ts}/Z_t$，其中 $Z_t=\sum_{s\le t}(\mathsf A_{\rm src})_{ts}$ |

```mermaid
flowchart TD
    P["已观察的 pair"] --> K["核分数"]
    S["来源自核对数"] --> K
    K --> L["来源自核归一的因果权重"]
    V["当前层预测槽"] --> U["自项与历史残差更新"]
    H["严格过去的标签"] --> U
    L --> U
```

## 5.2 在实际 token 位置上放置键和值

两个头均使用普通因果掩码，查询 $t$ 只看实际 token $s\le t$。负头可以直接在 $s$ 读取当前层预测 $v_s^{(\ell)}$。正头面临一位错开：来源 $j$ 的标签 $y_j=x_{j+1}$ 到实际位置 $s=j+1$ 才被观察到。因此在该位置把 $z_j$ 和 $x_{j+1}$ 放在一起作为键和值，实际位置 1 留作零边界。

例如查询位置 $t=3$ 时，负头读取 $v_1^{(\ell)},v_2^{(\ell)},v_3^{(\ell)}$。正头的三个实际位置依次携带零、$(z_1,y_1=x_2)$、$(z_2,y_2=x_3)$；未知的 $y_3=x_4$ 没有进入 token。

在同一位置预先提供当前状态对、前一状态对、所需自核对数、移位观察值、常数槽与动态预测槽。对这两个无行分母的指数头，使用同一查询 $q_t=(Rz_t,1)$。各头先计算 $e^{q_t^\top k_s}$，再乘对应值并对允许位置求和。

| 头 | 键 | 值 | 对应来源 |
| --- | --- | --- | --- |
| 负头 | $k_s^-=(Rz_s,-\lambda_s)$ | $a_s^-=-\eta v_s^{(\ell)}$ | $s\le t$ |
| 正头，$s>1$ | $k_s^+=(Rz_{s-1},-\lambda_{s-1})$ | $a_s^+=\eta x_s$ | $s-1<t$ |
| 正头起始边界 | $k_1^+=0$ | $a_1^+=0$ | 零分数、零值 |

在这些条件下，两个头加到原预测槽后，精确得到

$$
v_t^{(\ell)}-\eta\sum_{s\le t}(\mathsf A_{\rm src})_{ts}v_s^{(\ell)}+\eta\sum_{s<t}(\mathsf A_{\rm src})_{ts}y_s.
$$

证明的核心是正头的重索引 $j=s-1$：键对应 $z_j$，值对应 $x_{j+1}=y_j$。起始边界在无分母加权和中的贡献为零，因此对每个 $t$ 都恰好得到所需的严格过去标签项（IMP-02）。详见 [原论文 Proposition 1 与附录 A.1](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) 及 [R02 B｜Attention 与深度](https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf)。

```mermaid
flowchart TD
    Q["共同查询 Rz 与常数槽"] --> M["当前 pair 键"]
    Q --> P["前一 pair 键"]
    V["当前预测槽"] --> N["负头累加"]
    M --> N
    X["已观察 x 与零边界"] --> H["正头移位累加"]
    P --> H
    N --> U["预测槽残差更新"]
    H --> U
```


<details>
<summary>展开原有完整推导</summary>

IMP-02｜prepared token、边界与 Q/K/V

**token 的静态槽与预测槽。**

位置 $s>1$ 的静态内容至少允许线性读出 $z_s,z_{s-1},x_s,\lambda_s,\lambda_{s-1},1$，另含可更新的预测槽 $v_s^{(\ell)}$。位置 $s=1$ 把 shifted-key 槽和 shifted-value 槽预置为零，作为起始边界。当前 pair 与前一 pair 都是已观察数据；$\lambda_s$ 是 token 级二次型预处理。

若原始输入只有 $z_s$，取得 $z_{s-1}$ 需要一次因果延迟/复制或额外准备层。这些因果预处理属于 token 准备步骤；二次型、复制和边界槽取精确值时，以下构造逐层成立。近似预处理对应额外的实现误差。

一种宽度充分的 token 写法如下。令 $b_s=\mathbf1_{s>1}$，对 $s=1$ 直接准备零的移位槽，而不先计算不存在的历史再乘零：

$$
e_s^{(\ell)}=
\bigl(z_s,\;b_sz_{s-1},\;b_sx_s,\;\lambda_s,\;b_s\lambda_{s-1},\;1,\;v_s^{(\ell)}\bigr)
\in\mathbb R^{6d+3}.
$$

这里 $b_sz_{s-1}$ 和 $b_s\lambda_{s-1}$ 只是对准备后槽值的记号。所有位置共享同一组线性 Q/K/V 选择矩阵：从第二块和第五块读正头的键，从第三块读正头的值，从第一、第四块读负头的键，最后一块是唯一动态槽。边界处理因此由输入槽实现，全部位置共享同一套参数。此构造给出的充分宽度为 $6d+3$。

两个头共享查询，因果掩码均允许实际 token 位置 $s\le t$：

$$
q_t^- =q_t^+=(Rz_t,1),\qquad
k_s^-=(Rz_s,-\lambda_s),\qquad a_s^-=-\eta v_s^{(\ell)}.
$$

$$
k_s^+=(Rz_{s-1},-\lambda_{s-1}),\qquad a_s^+=\eta x_s\quad(s>1);
\qquad k_1^+=0,\quad a_1^+=0.
$$

这些就是 Q/K/V 映射：$W_Q$ 选择并线性变换当前 pair，再读取常数 1；$W_K^-$ 选择当前 pair 与负自核对数；$W_K^+$ 选择已经准备好的前一 pair 与前一负自核对数；$W_V^-$ 选择预测槽乘 $-\eta$，$W_V^+$ 选择观察槽乘 $\eta$。只有预测槽接收两头之和的残差更新，其他静态槽保持原值。标准实现若内置 $1/\sqrt{d_k}$，须将该因子吸收入固定 Q/K 缩放，使实际送入指数的分数仍恰为 $\widetilde h$。

</details>



<details>
<summary>展开原有完整推导</summary>

完整证明：两头重索引与 direct/lifted 对应

负头的内积为

$$
(q_t^-)^\top k_s^-=(Rz_t)^\top Rz_s-\lambda_s=z_t^\top Gz_s-\lambda_s=\widetilde h_{ts}.
$$

因此无行归一化的负头输出是 $-\eta\sum_{s\le t}(\mathsf A_{\rm src})_{ts}v_s^{(\ell)}$。正头在实际 token $s>1$ 的分数对应来源 $j=s-1$，而值 $x_s=y_j$。换指标得到

$$
\sum_{s=2}^{t}e^{(q_t^+)^\top k_s^+}a_s^+
=\eta\sum_{j=1}^{t-1}\exp(z_t^\top Gz_j-\lambda_j)y_j
=\eta\sum_{j<t}(\mathsf A_{\rm src})_{tj}y_j.
$$

边界 token 的值为零，所以它不改变无分母加权和。把两头结果加到原预测槽，正好是

$$
v_t^{(\ell)}-\eta\sum_{s\le t}(\mathsf A_{\rm src})_{ts}v_s^{(\ell)}+\eta\sum_{s<t}(\mathsf A_{\rm src})_{ts}y_s.
$$

这就是 $\mathsf A=\mathsf A_{\rm src}$ 的 CKD。特别地，$t=1$ 时正头只看到零边界；$t=2$ 时仅引入已知 $x_2=y_1$，满足当前目标 $y_2=x_3$ 的因果掩码要求。

lifted 版本把负值改为 $-\eta u_s^{(\ell)}\in\mathbb R^{2d}$，把 $s>1$ 的正值改为 $\eta z_s$，在 $s=1$ 沿用零值边界；因 $\Pi_xz_s=x_s$，对值映射施加 $\Pi_x$ 就得到上述 direct 构造。这里 $\Pi_x(a,b)=a$。若每个位置都满足 $v_t^{(0)}=\Pi_xu_t^{(0)}$，逐层归纳给出 $v_t^{(\ell)}=\Pi_xu_t^{(\ell)}$。逐层等价采用同一 scalar attention matrix、同一步长和匹配初值。

</details>


## 5.3 分块时哪些量可以复用

在一份固定前缀上，$\mathsf A_{\rm src}$ 与严格过去的标签项 $b=(\mathsf A_{\rm src}-I)\widehat Y$ 全部由静态输入确定，每次更新只需重新加权预测槽：

$$
V^{(\ell+1)}=(I-\eta \mathsf A_{\rm src})V^{(\ell)}+\eta b.
$$

固定前缀允许复用静态分数和正头输出。按来源分块时，每一行的所有块合起来必须覆盖同一因果行。行 softmax 需要先合并完整行的分子、分母，才能得到与整行计算相同的结果。

```mermaid
flowchart TD
    P["固定输入前缀"] --> S["固定分数与标签项"]
    P --> V["随层更新的预测值"]
    S --> U["同步执行一层更新"]
    V --> U
    S -.-> B["分块与复用的实现问题"]
    V -.-> B
    B --> C["验证权重与边界及精度"]
```


<details>
<summary>展开原有完整推导</summary>

分块方案与验证量

| 分块或复用对象 | 已有代数依据 | 尚待实现与验证的内容 |
| --- | --- | --- |
| 值向量的坐标块 | 同一标量权重与线性投影可交换；direct/lifted 逐层等价 | 分块后的槽更新与原读出是否逐层一致 |
| 查询或来源位置块 | 每一行仍须累加相同的因果来源；移位头含一个起始边界 | 块间掩码、标签移位与边界质量的保持 |
| row-softmax 的来源块 | §5.4 指定两个头必须使用相同的完整行分母 | 分块归约后完整分母及两头输出的一致性 |
| 跨深度复用静态量 | $\mathsf A_{\rm src}$ 与 $(\mathsf A_{\rm src}-I)\widehat Y$ 在固定前缀上不随层变化 | 内存安排、是否形成全部权重、同步层语义与浮点误差 |

具体内核的精度与性能取决于掩码、温度、移位边界和共同分母的实现。相关验证见 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。

</details>



<details>
<summary>展开原有完整推导</summary>

计算结构的完整代数核对：静态项、动态项与值投影

由 §5.2 的逐位置公式，所有位置堆叠后有

$$
V^{(\ell+1)}=V^{(\ell)}-\eta \mathsf A_{\rm src}V^{(\ell)}+\eta(\mathsf A_{\rm src}-I)\widehat Y.
$$

核输入、来源自核和因果掩码在同一前缀内固定，故 $\mathsf A_{\rm src}$ 固定；已观察的标签也固定，故 $(\mathsf A_{\rm src}-I)\widehat Y$ 固定。相应地，两头的键和查询只读取静态槽；正头的值读取观察槽，负头的值读取 $V^{(\ell)}$。这些结论直接来自 token 定义与有限和的改写。

对于任意一组标量权重 $a_{ts}$ 与 lifted 值 $u_s$，线性投影满足

$$
\Pi_x\left(\sum_{s\le t}a_{ts}u_s\right)
=\sum_{s\le t}a_{ts}\Pi_xu_s.
$$

把它分别用于两个头，并使用相同权重、步长与匹配初值，就得到第 1 章的逐层等价。该式为值坐标分块提供正确性约束；对序列位置分块、softmax 分母归约和具体计算内核的判断，需要另外给出实现与验证。

</details>


## 5.4 softmax 的两个分母何时一致

分母由实际 token 集合决定。在负头，当前来源贡献 $e^{\widetilde h_{tt}}$；在正头，补足这一项的是起始边界，贡献 $e^0$。两头的严格过去部分相同，故

$$
Z_t^-=e^{\widetilde h_{tt}}+\sum_{j<t}e^{\widetilde h_{tj}},
\qquad Z_t^+=1+\sum_{j<t}e^{\widetilde h_{tj}}.
$$

精确的自核修正给出 $\widetilde h_{tt}=0$，因此两者相等。边界必须参与 softmax 且其值为零：掩去边界会去掉分母中的 $1$，用普通非零值又会改变分子。若加入实现内置的缩放或温度，须让最终进入指数的分数等于指定分数；温度 $\vartheta\ne1$ 保留零自分数，却通常产生权重 $(\mathsf A_{\rm src})_{ts}^{1/\vartheta}$（$s\le t$）。

两个分母记为共同的 $Z_t$ 时，一层实现的是 $\mathsf A_{\rm row}=D_Z^{-1}\mathsf A_{\rm src}$，$D_Z=\operatorname{diag}(Z_1,\ldots,Z_T)$。固定点方程两侧可以同时乘回 $D_Z$；在有限层，同一缩放会改变每一行的更新幅度。

```mermaid
flowchart TD
    P["两头相同的过去来源质量"] --> M["负头完整分母"]
    P --> S["正头完整分母"]
    D["自分数为零"] --> M
    B["边界分数为零"] --> S
    M --> E["分母相等"]
    S --> E
    E --> R["正行缩放与同一固定点"]
```


<details>
<summary>展开原有完整推导</summary>

IMP-03｜raw 与 source 分数的边界分母

**raw 分数的分母。** 若取消分数里的 $-\lambda_s$，则负头分母是 $\kappa_t+\sum_{s<t}K_G(z_t,z_s)$；固定零分数边界的正头分母却是 $1+\sum_{s<t}K_G(z_t,z_s)$。当 $\kappa_t\ne1$ 时不相等。因此这套零分数边界实现的是 source-corrected row-softmax。无分母 raw 指数求和也可按两头重索引实现，其矩阵与目标对应 §5.1 的 raw 规则。

</details>



<details>
<summary>展开原有完整推导</summary>

完整证明：同固定点与不同有限层输出

令 $\mathsf A_{<}$ 为 $\mathsf A$ 的严格下三角部分。固定点满足 $\mathsf A V^*=\mathsf A_{<}\widehat Y$。若 $D$ 是正对角矩阵，则 $(D\mathsf A)_{<}=D\mathsf A_{<}$，于是

$$
D\mathsf A V^*=D\mathsf A_{<}\widehat Y\quad\Longleftrightarrow\quad \mathsf A V^*=\mathsf A_{<}\widehat Y.
$$

所以正行缩放不改变固定点，但迭代误差矩阵从 $I-\eta \mathsf A$ 变成 $I-\eta D\mathsf A$，有限深度输出一般不同。

取 $T=2$，$\mathsf A_{\rm src}=\begin{pmatrix}1&0\\c&1\end{pmatrix}$，$c>0$，首个已知目标为 $y_1$，$V^{(0)}=0$，$\eta=1$。固定点为 $(0,cy_1)^\top$。对 source-only，$(I-\mathsf A_{\rm src})^2=0$，两层误差为零。对 row-normalized，第二行对角是 $1/(1+c)$，初始误差第二项为 $-cy_1$，故

$$
[V^{(2)}_{\mathsf A_{\rm row}}-V^*]_2=-cy_1\left(\frac{c}{1+c}\right)^2=-\frac{c^3y_1}{(1+c)^2}.
$$

只要 $cy_1\ne0$，两层仍不精确。这个精确例子展示了同固定点的两种迭代在有限层输出上的差异；固定 $T$ 的继续加深由 §5.5 控制。

</details>


## 5.5 固定前缀的深度收敛与精确终止

设 $\mathsf A$ 下三角、对角元素均为正，则 $\mathsf A V^*=\mathsf A_{<}\widehat Y$ 有唯一解。矩阵 $I-\eta \mathsf A$ 把上一层的求解误差传到下一层。对固定 $T$ 和任意初值，所有误差都趋零的充要条件是

$$
\rho(I-\eta \mathsf A)=\max_{t\le T}|1-\eta \mathsf A_{tt}|<1.
$$

对 $\mathsf A_{\rm src}$ 可取 $0<\eta<2$；$\eta=1$ 时误差矩阵严格下三角，因而 $T$ 层足够。对本章的正指数权重，$Z_t\ge1$，行 softmax 后 $\mathsf A_{tt}=1/Z_t\in(0,1]$，$0<\eta<2$ 同样保证每个固定前缀上收敛。一般半正定核可能有负的非对角项，应用这一判断时要重新检查行和与对角元。

```mermaid
flowchart TD
    A["固定前缀的下三角因果权重矩阵"] --> E["求解误差传播矩阵"]
    E --> S["所有对角模小于一"]
    S --> C["随深度收敛"]
    E --> L["source 且步长为一"]
    L --> N["严格下三角"]
    N --> T["T 次幂为零"]
```


<details>
<summary>展开原有完整推导</summary>

IMP-04-P｜误差矩阵、谱条件与幂零终止的完整证明

将更新写成 $V^{(\ell+1)}=(I-\eta \mathsf A)V^{(\ell)}+\eta \mathsf A_{<}\widehat Y$。固定点满足 $\mathsf A V^*=\mathsf A_{<}\widehat Y$；两式相减，令 $e^{(\ell)}=V^{(\ell)}-V^*$，得到

$$
e^{(\ell+1)}=(I-\eta \mathsf A)e^{(\ell)},\qquad e^{(\ell)}=(I-\eta \mathsf A)^\ell e^{(0)}.
$$

矩阵 $M=I-\eta \mathsf A$ 下三角，其全部特征值为 $1-\eta \mathsf A_{tt}$。上述条件保证 $\rho(M)<1$。有限维 Jordan 分解中，零特征值对应的块在有限次幂后变为零；其余块的幂由有限次多项式因子乘指数衰减项组成。因所有 $\lvert\lambda\rvert<1$，每一块都趋零，故 $M^\ell\to0$，每个输出坐标的误差趋零。反过来，若某个特征值模至少为 1，取相应的实特征向量为一列初误差，其幂迭代不会趋零；此处三角矩阵的特征值均为实数。

对 $\mathsf A=\mathsf A_{\rm src}$，对角全为 1，谱条件化为 $\lvert1-\eta\rvert<1$。若 $\eta=1$，$M=I-\mathsf A_{\rm src}$ 严格下三角。$M^k$ 的非零项必须对应长度 $k$ 的严格递减指标链；长度 $T$ 的链在 $T$ 个指标中不存在，所以 $M^T=0$。于是任意初始预测槽在 $T$ 层后都精确达到 $V^*$。

上述幂零结论采用精确算术。非正规的下三角矩阵可出现暂态放大，收敛常数也可能依赖前缀长度；数值实现需结合浮点误差和分数扰动评估。

对 $\mathsf A_{\rm row}$，$M_{tt}=1-\eta/Z_t$。在上述 $0<\eta<2$ 下，固定 $T$ 时谱半径小于 $1$；其通常非零的对角决定了渐近收敛的深度行为。

</details>


## 5.6 用同一套层参数预测整族未知系统

固定维数 $d\ge1$ 和推论 2 的参数 $0<|\tau|<1$。在看见轨迹之前，选择 $G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}$、$R=G_\tau^{1/2}$ 和 §5.2 的 Q/K/V 参数。选定层参数后，让任意 $Q\in O(d)$ 决定 $A_2=Q,\ A_1=\tau(Q-I)$，任取非零初态 $z_1$。输入按 $s_\tau=(z_1^\top G_\tau z_1)^{1/2}$ 归一化，得到 $\bar x_t=x_t/s_\tau$、$\bar z_t=z_t/s_\tau$ 和 $\bar y_t=\bar x_{t+1}$。

对每个 $T$ 使用归一化轨迹的精确 prepared tokens，初始化所有预测槽为零，以无行分母的两个 source 指数头、步长 $1$ 重复同一层 $T$ 次。这个网络族满足

$$
v_T^{(T)}=\bar v_T^*,\qquad
\sum_{T\ge1}\|v_T^{(T)}-\bar y_T\|^2\le \frac{ed}{1-\tau^2},
\qquad
\lim_{T\to\infty}\|v_T^{(T)}-\bar y_T\|=0.
$$

每个 $T$ 都单独读该前缀的末位。归一化尺度取自初态，前缀扩展时共同位置的权重保持一致，因而这些固定点读出接成同一条预测序列。参数只依赖 $d,\tau$，轨迹和分析中的 $W_g$ 随 $Q$ 变化。上式的平方和上界对成员和初态一致，末位极限在每条固定轨迹上成立。完整陈述见 [Corollary 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。

```mermaid
flowchart TD
    G["第4章共享几何"] --> K["自核为 e"]
    G --> W["目标 HS 范数统一"]
    K --> B["第3章残差预算"]
    W --> B
    B --> R["固定点残差趋零"]
    H["双头与深度 T"] --> E["精确到达固定点"]
    R --> C["下一状态预测极限"]
    E --> C
```


<details>
<summary>展开原有完整推导</summary>

IMP-05-P｜几何、可实现性、预算、实现、深度五步拼接

**第一步：共享几何。** 由共享几何定理，$C^\top G_\tau C=G_\tau$，其中 $C=\begin{pmatrix}\tau(Q-I)&Q\\I&0\end{pmatrix}$。归一化后 $\bar z_t^\top G_\tau\bar z_t=1$，因此指数核自核恒为 $e$，自核对数恒为 1。准备分数的矩阵 $R$ 只由 $G_\tau$ 决定。

**第二步：有限范数目标表示。** 指数核的一个特征表示为

$$
\phi_G(z)=\bigoplus_{m\ge0}\frac{(Rz)^{\otimes m}}{\sqrt{m!}}.
$$

其一次块是 $Rz$。令 $B=[\tau(Q-I)\ \ Q]$，令 $W_g$ 只在一次块上按 $BR^{-1}$ 作用，则 $W_g\phi_G(\bar z_t)=B\bar z_t=\bar x_{t+1}$。利用

$$
G_\tau^{-1}=\frac1{1-\tau^2}\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix},\qquad
BG_\tau^{-1}B^\top=\frac{I_d}{1-\tau^2},
$$

可得 $\lVert W_g\rVert_{\mathrm{HS}}^2=d/(1-\tau^2)$。第二个恒等式中，$A_1A_1^\top=\tau^2(2I-Q-Q^\top)$ 与交叉项 $\tau(A_1Q^\top+QA_1^\top)$ 相消，余项为 $QQ^\top=I$。

**第三步：source 残差预算。** 令 $\bar\phi_t=\phi_G(\bar z_t)$、$\bar\kappa_t=\|\bar\phi_t\|^2=e$。归一化运行从 $\bar W_0=0$ 出发，满足

$$
\bar r_t=\bar y_t-\bar W_{t-1}\bar\phi_t,
\qquad
\bar W_t=\bar W_{t-1}+\frac{\bar r_t\bar\phi_t^*}{\bar\kappa_t}.
$$

由 source 固定点与在线递推的等价，$\bar r_t=\bar y_t-\bar v_t^*$。令 $\bar E_t=W_g-\bar W_t$、$\bar\nu_t=\bar\phi_t/\sqrt{\bar\kappa_t}$，则 $\bar\nu_t$ 为单位向量，$\bar E_t=\bar E_{t-1}(I-\bar\nu_t\bar\nu_t^*)$。HS 空间中的正交分解给出

$$
\|\bar E_{t-1}\|_{\mathrm{HS}}^2-\|\bar E_t\|_{\mathrm{HS}}^2
=\|\bar E_{t-1}\bar\nu_t\|^2
=\frac{\|\bar r_t\|^2}{\bar\kappa_t}.
$$

望远镜求和便有

$$
\sum_{t=1}^{N}\frac{\|\bar r_t\|^2}{e}
=\|W_g\|_{\mathrm{HS}}^2-\|\bar E_N\|_{\mathrm{HS}}^2
\le\frac{d}{1-\tau^2}.
$$

因此 $\sum_t\|\bar r_t\|^2\le ed/(1-\tau^2)$；非负级数的部分和单调有界，通项趋零，故 $\bar r_T\to0$。

**第四步：显式实现。** §5.2 的两头以 source 分数逐层精确实现该 $\mathsf A_{\rm src}$。查询、键、值的线性选择、边界规则、$R$、步长均在知道 $Q$ 之前即可固定。

**第五步：取对角极限。** §5.5 给出每个有限 $T$ 都有 $V^{(T)}=\bar V^*$。因此 $\lVert v_T^{(T)}-\bar x_{T+1}\rVert=\lVert\bar r_T\rVert\to0$。逐个 $T$ 的精确等式将深度结论与预测极限连接起来。

</details>


非零初态使归一化有定义；$|\tau|<1$ 保证 $G_\tau$ 正定。推论 2 取 $0<|\tau|<1$。在退化端点 $\tau=0$，同一构造也成立，此时 $A_1=0$。

## 5.7 一个能算出每层误差的常值轨迹

在共享族内取 $d=1,Q=I_1=1$、$|\tau|<1$。于是 $A_1=0,A_2=1$，取 $x_0=x_1=\alpha=[2(1+\tau)]^{-1/2}$ 就得到合法的单位能量轨迹 $x_t=\alpha$。所有状态对都相同，所以所有未屏蔽的 source 权重均为 1。保持同一零初始化、$\eta=1$ 和末位读出。

三角方程给出 $v_1^*=0$，$v_t^*=\alpha=y_t$（$t\ge2$）。若记 $e_t^{(\ell)}=v_t^{(\ell)}-v_t^*$，则 $e_1^{(\ell)}=0$，且对 $2\le t\le T$ 有

$$
e_t^{(\ell)}=(-1)^{\ell+1}\alpha\binom{t-2}{\ell},\qquad \ell\ge0.
$$

取 $\binom nk=0$ 当 $k>n$。因此 $\ell=0$ 时 $e_t^{(0)}=-\alpha$；$\ell=1$ 时 $e_t^{(1)}=\alpha(t-2)$。对每个长度 $T\ge2$，全前缀在 $T-1$ 层首次达到固定点。对任意固定 $\ell$，取 $T=\ell+2$ 可看见末位误差的绝对值仍有 $\alpha$。

**固定深度的末位预测。** 在这条常值轨迹上，$T\ge2$ 时固定点末位已恰好预测真值，因而实际末位误差 $|v_T^{(\ell)}-y_T|=\alpha\binom{T-2}{\ell}$。固定 $\ell=0$ 时它恒为 $\alpha$，任意固定 $\ell\ge1$ 时它随 $T\to\infty$ 按 $\alpha T^\ell/\ell!$ 的首项增长。于是把 §5.6 中的深度路径改为固定层数，会使这套指定迭代在一个合法成员上失去预测一致性。该推论使用原公式和第 1 章的读出约定；任意其他参数、训练方法或预测器的深度能力另需论证。

```mermaid
flowchart TD
    A["合法常值轨迹"] --> L["下三角允许位置的权重全为一"]
    L --> N["严格下三角部分 N"]
    N --> P["矩阵幂的索引路径计数"]
    P --> B["二项式误差公式"]
    B --> F["固定深度对应非零末位误差"]
    B --> T["长度决定精确终止深度"]
```


<details>
<summary>展开原有完整推导</summary>

IMP-06｜固定点、矩阵幂计数与终止深度

固定点满足 $\mathsf A_{\rm src}V^*=(\mathsf A_{\rm src}-I)\widehat Y$。第 $t$ 行是 $\sum_{s\le t}v_s^*=\sum_{s<t}\widehat y_s$；相邻两行相减，得到 $v_1^*=0$、$v_t^*=\widehat y_{t-1}=\alpha$（$t\ge2$）。因此 $V^*=\alpha(0,1,\ldots,1)^\top$。

写 $\mathsf A_{\rm src}=I+N$，其中 $N_{ij}=\mathbf1_{i>j}$。长度 $\ell$ 的矩阵乘积路径要从 $j$ 严格递增到 $i$，中间选 $\ell-1$ 个索引，所以

$$
(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}\quad(i-j\ge\ell),
$$

其余为零。也可用归纳：$\ell=1$ 显然成立；从 $\ell$ 到 $\ell+1$ 时，对中间指标求和，使用 $\sum_{r=k}^{M}\binom rk=\binom{M+1}{k+1}$ 得到同式。

误差递推给出 $V^{(\ell)}-V^*=(-N)^\ell(-V^*)$。第一项 $v_1^*=0$，其余为 $\alpha$，于是对 $t\ge2,\ell\ge1$，

$$
[V^{(\ell)}-V^*]_t
=(-1)^{\ell+1}\alpha\sum_{j=2}^{t-\ell}\binom{t-j-1}{\ell-1}
=(-1)^{\ell+1}\alpha\binom{t-2}{\ell}.
$$

当 $\ell=0$ 时由 $V^{(0)}=0$ 与已求出的 $V^*$ 直接得到同一公式。约定当 $k>n$ 或 $k<0$ 时 $\binom nk=0$。因此，对每个固定 $\ell\ge1$，选择 $T=\ell+2$ 就有末位误差绝对值 $\alpha$。不存在与 $T$ 无关的单一 $\ell$，使这套迭代在所有前缀上都精确达到固定点。

这个例子在 $\ell=T-2$ 时末位误差绝对值为 $\alpha$，在 $\ell=T-1$ 时全前缀误差为零。**首行初误差为零时的深度界。** 对任意单位下三角 $\mathsf A_{\rm src}$、$\eta=1$、初始误差第一项为零时，$(I-\mathsf A_{\rm src})^{T-1}$ 只可能剩下第 $(T,1)$ 项（$T\ge2$），所以 $T-1$ 层对这种初始化总是充分。一般的 $T$ 层界允许任意初误差。公式对应本节的全 $1$ 下三角 $\mathsf A_{\rm src}$、零初值、步长 $1$ 和常值标签；共享几何给出了满足这些条件的合法轨迹。

</details>


**同一标签下的行 softmax 对照。** 对 常值轨迹（A5）的匹配分母、零初值与 $\eta=1$，第 1 层末位为 $\alpha(T-1)/T$，真实误差仅为 $\alpha/T$。误差矩阵的谱半径却为 $1-1/T$。谱半径控制最坏方向的收敛描述，给定标签的末位误差还取决于初始误差和读出。

**浮点实现中的 A5。** M3 以单位幅值 $\alpha=1$ 检验同一数值递推。在 $T=64$ 时，第 31 层末位的精确求解误差绝对值为 $\binom{62}{31}=465428353255261088$。这一层各坐标相对精确整数值的最大算术误差，FP64 为 161，FP32 为 70,731,275,823。两种 token 精度的第 63 层末位都读出正确值 1。全网格 380 个配置中有 19 个至少一次超过 FP64 等价检查容差，均为 $T=64$、source、$\eta=1$。同一计算要分别记录算术误差、距固定点的求解误差、距真实下一状态的预测误差。[M3 逐层数值结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

## 5.8 如何解读理论输出与实际模型

在相同读出位置与单位下，有限层预测误差满足

$$
\|v_T^{(\ell)}-y_T\|
\le \|v_T^{(\ell)}-v_T^*\|+\|v_T^*-y_T\|.
$$

第一项是一个给定前缀的求解误差；第二项是固定点与真正下一状态的差，归一化共享族的上界来自 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 和第 4 章。至于 $\|W_g-W_t\|_{\rm HS}$ 是否趋零，须确定特征空间哪些方向能被轨迹观测到。[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)

| 极限或比较量 | 可以直接推出的结论 |
| --- | --- |
| 固定 $T$，增加层数 $\ell$ | 谱条件保证相应三角系统收敛。该结论对每个前缀分别成立。 |
| 增加 $T$，读取固定点 $v_T^*$ | 若存在同一个有限 HS 范数表示实现全部无噪标签、在线增益为一且自核有统一上界，固定点下一状态误差趋零。 |
| 预先指定深度路径 $L(T)$ 并增加 $T$ | source、$\eta=1$、$L(T)=T$ 时求解误差严格为零；其他路径要控制沿该路径的末位求解误差。 |
| 使用 matched row-softmax | 同一固定点、固定前缀收敛。常值轨迹有 $Z_t=t$，$\eta=1$ 时谱半径 $1-1/T$ 趋于 1。给定深度路径上的收敛应另给估计。 |

**训练网络的可检验对象。** 显式构造给出了头分数、移位值、边界分母和逐层残差的参照。变能量测试上，置换同一 prepared 输入的 $\lambda$ 通道后，标准 prepared 网络的平均归一平方输出变化为 0.004215，由 CKD 初始化后继续训练的 tied_exact 为 0.294036。两项都衡量相对完整输入的输出变化。该比较支持对通道依赖的功能区分，具体内部更新以及两个 lag 的使用仍须冻结查询和逐层测量。[冻结通道干预结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv) · [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。

```mermaid
flowchart TD
    L["有限层输出"] --> D["I03 与固定点比较"]
    F["固定点输出"] --> P["与下一状态比较"]
    D --> E["有限层预测误差上界"]
    P --> E
    W["在线分析算子"] --> O["指定空间中的恢复误差"]
    R["读出位置与目标索引"] --> E
    L --> A["I04 与精确算术的同层输出比较"]
    M["训练网络的层输出"] --> C["I07 与构造的更新比较"]
```


<details>
<summary>展开原有完整推导</summary>

IMP-07｜两种固定点读出与六位置实例

D1 比较全前缀输出与固定点，D2 比较前 $T-1$ 个位置与固定点。两者的参照物都是 $V^*$。取 A5 中 $T=6,\ell=4$，$V^{(4)}-V^*=(0,0,0,0,0,-\alpha)^\top$，前五位吻合而最后一位有偏差。取 $T=6,\ell=1$，偏差为 $(0,0,\alpha,2\alpha,3\alpha,4\alpha)^\top$，此时前五位也有偏差。按本章约定，位置 $T$ 预测的是 $y_T=x_{T+1}$，因此 §5.7 可以直接算这一个末位的真实预测误差。

若把 D2 的“已观察前缀”解释为另一种标签对齐或更一般轨迹上的预测命题，须另外指定哪些槽对齐哪些标签，并证明两种读法能区分。A5 所有标签相等，对这种索引差异没有鉴别力。这种解释仍属条件性命题，详见 [R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) 的 `ERRATA.md` C-03。

</details>



<details>
<summary>展开原有完整推导</summary>

证明与文献

IMP-01–03 对应来源分数、移位双头与行分母，IMP-04 对应深度，IMP-05 对应共享族，IMP-06 对应常值轨迹。IMP-07 采用本章的末位读出；更换标签对齐后，预测含义仍有条件。原始构造与证明见 [Proposition 1 与附录 A.1](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)、[Sander 与 Peyré](https://arxiv.org/abs/2410.03011)、[论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb)、[参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)。证明状态见 [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。

</details>


## 本章问题定位

| 问题 | 逻辑位置 | 已有结果 | 剩余问题 | 备选核验（待作者决定） |
| --- | --- | --- | --- | --- |
| I03 有限深度 | §5.5–5.8，固定 $T$ 加深与沿 $L(T)$ 读取末位 | source、$\eta=1$ 在精确算术下 $T$ 层终止；A5 有精确末位公式 | 其他深度路径和给定标签的末位求解误差 | 用同一标签和读出比较 source 与匹配行分母的误差路径 |
| I04 有限精度 | §5.3、§5.7，分数与逐层求和 | M3 已测 A5 中层舍入和终点；已有 FP64 等价检查 | 非常值轨迹上误差随深度、长度的可控范围 | 与高精度三角解逐层比较，同时记录终点 |
| I07 训练网络机制 | §5.2、§5.8，原始状态、移位键及可见标签 | 显式参数逐层实现；训练模型已有通道干预 | 给定历史上是否使用两个 lag、是否执行相同更新 | 冻结同一前缀，改变合法查询的上一状态，比较输出和各层增量 |


---

<a id="source-s06"></a>

# S06｜06｜预测与算子恢复

原始来源：[打开来源](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · 上一章：[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) · 后续：[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a) · 完整实例：[专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)

从前缀读出正确的下一状态，只检验了一个查询。把同一前缀对应的在线算子冻结，再改变查询方向，才能区分轨迹预测、可见空间恢复和完整参数恢复。本章沿二阶 CKD 的 source 固定点建立这三者与恢复率的关系。



## 6.1 从一次预测写出整个算子的误差

给定二阶轨迹，$z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$。用特征 $\phi_t=\phi(z_t)\in\mathcal H$ 表示输入，设 $\kappa_t=\|\phi_t\|^2>0$。设 $N$ 表示已经观察标签并完成的更新次数。全章采用无噪 source 固定点的在线表示，在线增益 $\omega_t=1$，从 $W_0=0$ 开始，并选定一个精确实现所有标签的 Hilbert–Schmidt 算子 $W_g:\mathcal H\to\mathbb R^d$，即 $y_t=W_g\phi_t$。在**看到标签前**作预测 $v_t^*=W_{t-1}\phi_t$，看到标签后把这次残差加回算子：

$$
r_t=y_t-v_t^*=E_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*,\qquad E_t=W_g-W_t .
$$

设 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$。代入上一式有 $E_t=E_{t-1}P_t$。这个投影把 $E_t\phi_t$ 精确清零，其他方向的误差随方向夹角而改变。对每个输出坐标用一次勾股定理，再对时间求和，就得到

$$
\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2 .
$$

**预测结论。** 若 $\sup_t\kappa_t<\infty$，则左边控制一个收敛的非负平方和，因而 $r_t\to0$。**恢复结论要另证。** 右边只使 $\|E_N\|_{\rm HS}^2$ 单调趋于某个 $\Delta\ge0$；指定算子恢复恰好要求 $\Delta=0$。用更新后的 $W_t\phi_t=y_t$ 作预测成绩会把每步投影自带的零误差误记成预测能力。固定点及预算的完整推导分别见 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3)、[03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)。

令 $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$\Pi_S$ 为其正交投影。下表的 L1–L4 是对同一个已指定特征与目标提出的四个问题。Transformer 的计算深度 $L$ 另由第 5 章控制。

| 层级 | 冻结或比较的量 | 目前可以得到什么 | 条件与边界 |
| --- | --- | --- | --- |
| L1 轨迹预测 | 更新前的 $r_t=y_t-W_{t-1}\phi_t$ | 已建立 source 预算；M1、M2、R1 及训练评测已有轨迹预测结果 | 这里的无噪全时域表示与自核上界给出 $r_t\to0$ |
| L2 可见空间恢复 | $\lVert (W_N-W_g)\Pi_S\rVert_{\rm HS}$ | 周期轨道有收缩证明；REC-07 给目标相关判据；固定守恒正交轨道可用平稳纯点谱得到可见极限 | R1 与重放只检验指定方向和系统；一般训练网络的冻结探针仍待研究 |
| L3 指定完整 $W_g$ 恢复 | $\lVert W_N-W_g\rVert_{\rm HS}$ | §6.3–6.5 把静态不可见误差与有序更新留下的误差分开；R1 有动态失败实例 | 在 L2 成立时还须 $W_g\Pi_{S^\perp}=0$；物理参数唯一性要按特征及结构单独判定 |
| L4 完整算子的定量恢复率 | 随更新数 $N$ 变化的完整 HS 误差上界 | 对有限维完整目标空间，无噪精确投影与统一窗口激励给出几何率；REC-10 给窗口反向界 | 率依赖激励常数；存在静态缺口时，完整误差有正下界。主系统族及噪声下的统一速率待研究 |

对无结构线性 AR(2)，取 $\phi_t=z_t$，$W_g=B=[A_1\ A_2]$。无噪数据张满 $\mathbb R^{2d}$ 便唯一确定 $B$，而指定的单遍更新能否到达它取决于投影次序。在 RKHS 内，无结构先验的轨迹标签只唯一确定 $W_g$ 在 $S$ 上的限制。形式化构造的 $W_N$ 也不能直接从训练所得的网络参数 $\theta$ 读出。

```mermaid
flowchart TD
A["在当前特征上预测"] --> B["新标签到来前的残差"]
    B --> C["预算控制逐步残差的平方和"]
    C -->|"自核有界"| D["未来一步误差趋零"]
    B --> E["沿当前方向更新算子"]
    E --> F["I02 冻结算子并测试其他方向"]
    F --> G["仍有误差：Fig12"]
    F --> H["覆盖足够：可在指定空间恢复"]
```

## 6.2 Fig12 的反例怎样同时做到预测准确、参数恢复失败

用**无噪标量 AR(2)、线性特征 $\phi_t=z_t$ 和零初始化的单遍 source 更新**。取 $(x_0,x_1)=(3/10,1)$，令 $x_{t+1}=(6/5)x_t-(1/5)x_{t-1}$，线性特征下指定表示等于物理参数行 $W_g=B=(6/5,-1/5)$。这个选择有两个作用。其一，前两个输入已经线性无关，所以两个无噪方程可唯一解出参数。其二，轨迹有闭式 $x_t=47/40-(7/8)5^{-t}$，以后进入的 $z_t$ 越来越接近 $(1,1)$ 方向。继续采样会不断检验两个系数的和，对两者之差的检验却越来越弱。

具体地，令 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，以 $\vartheta_t$ 记 $z_t$ 相对 $v$ 的角度。每更新一次，二维误差行沿 $z_t$ 的法向；再更新一次，误差长度乘以 $\cos(\vartheta_{t+1}-\vartheta_t)$。闭式轨迹使转角平方可和，每一项余弦都严格为正，故首步残留非零，后续余弦乘积也严格为正。若首步已恢复目标，或前缀内出现正交的相邻方向，这一正下界便不成立。对本例有

$$
r_t\longrightarrow0,\qquad
E_t=W_g-W_t\longrightarrow\lambda w^\top,\qquad \lambda>0.
$$

$\|z_t\|$ 有界，故第一式也直接来自第 6.1 节。两式合起来排除了一个常见推论：即使无噪、模型完全正确、前两输入已满秩，新位置的预测趋准也不足以保证这个单遍算法恢复系数。这个实例针对具体算法、初值和轨迹；在同一批数据上联立求解可以恢复 $W_g$。这里的 Fig12 是项目的恢复诊断，原论文中研究 raw 归一化失败的 Fig.1 是另一条轨迹。

如果冻结大前缀上的 $W_N$ 重新预测早期输入，$E_Nz_1\to\lambda w^\top z_1=7\lambda/(10\sqrt2)>0$。继续在轨迹尾部测试和重测早期输入，使用同一组系数也会给出不同结果。闭式计算和数值检验见下方推导及 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。


<details>
<summary>展开原有完整推导</summary>

REC-01｜闭式、边界与满秩

令 $c=47/40,b=7/8,\rho=1/5$。$x_t=c-b\rho^t$ 满足

$$
x_0=c-b=3/10,\qquad x_1=c-b/5=1.
$$

并且

$$
(1+\rho)(c-b\rho^t)-\rho(c-b\rho^{t-1})
=c-b\rho^{t+1},
$$

所以它满足所给递推，初值唯一性给出闭式。由 $0<\rho<1$，$x_t$ 严格递增，且

$$
0<3/10\le x_t<c,\qquad
x_t-x_{t-1}=\frac7{10}5^{-(t-1)}.
$$

于是 $\kappa_t=x_t^2+x_{t-1}^2$ 严格递增，首值 $1+9/100=109/100$，上界为 $2c^2=2209/800$。精确可实现性是递推本身：

$$
W_gz_t=(6/5)x_t-(1/5)x_{t-1}=x_{t+1}=y_t.
$$

最后，

$$
z_1=(1,3/10)^\top,\qquad z_2=(57/50,1)^\top,
$$

$$
\det[z_1\ z_2]
=1-\frac3{10}\frac{57}{50}=\frac{329}{500}\ne0.
$$

若两个参数行在这两点上给相同标签，其差乘这个可逆矩阵为零，因此参数行相同。这给出无噪线性模型中的批处理可辨识性。

</details>



<details>
<summary>展开原有完整推导</summary>

REC-02｜转角、投影乘积与正极限

记 $n_t=\|z_t\|$、$\nu_t=z_t/n_t=k_tv+s_tw$、$k_t=\cos\vartheta_t$、$s_t=\sin\vartheta_t$，并设 $\alpha_t=z_t^\top v$、$\beta_t=z_t^\top w$、$\delta_t=\vartheta_{t+1}-\vartheta_t$。由轨迹闭式，

$$
\alpha_t=\frac{x_t+x_{t-1}}{\sqrt2},\qquad
\beta_t=\frac{x_t-x_{t-1}}{\sqrt2}
=\frac7{10\sqrt2}5^{-(t-1)}.
$$

$\alpha_t$ 严格增大而 $\beta_t$ 严格减小，所以 $\vartheta_t=\arctan(\beta_t/\alpha_t)$ 严格递减到0。又

$$
0<\vartheta_t\le\tan\vartheta_t
=\frac{\beta_t}{\alpha_t}
\le\frac7{13}5^{-(t-1)}.
$$

因此

$$
\lvert\delta_t\rvert<\vartheta_t,\qquad
\sum_{t\ge1}\delta_t^2
\le\frac{49}{169}\sum_{t\ge1}25^{-(t-1)}
=\frac{1225}{4056}<\infty.
$$

每次更新后 $E_t\nu_t=0$。在二维，令 $\xi_t$ 为 $\nu_t$ 的一个单位法向，则 $P_t=\xi_t\xi_t^\top$；$E_t$ 是沿 $\xi_t^\top$ 的行向量。把它再右投影到 $\nu_{t+1}^\perp$，长度恰乘

$$
\lvert \xi_t^\top\xi_{t+1}\rvert
=\lvert \nu_t^\top \nu_{t+1}\rvert
=\cos\delta_t.
$$

最后一式为正，因为 $\lvert\delta_t\rvert<\pi/4$。归纳得到有限乘积式。首步的精确值在 REC-03 计算，为 $\lVert E_1\rVert_2=28\sqrt{109}/545$。

为证明无穷乘积严格正，令 $a_t=1-\cos\delta_t$。有

$$
0\le a_t\le\delta_t^2/2,\qquad
a_t<1-\frac{\sqrt2}{2}<\frac12.
$$

故 $\sum_ta_t<\infty$。在 $0\le a\le1/2$ 上，$-\log(1-a)\le2a$，所以 $\sum_t-\log(\cos\delta_t)<\infty$。部分乘积单调不增且被正数

$$
\exp\!\left(-2\sum_ta_t\right)
$$

从下方控制，故极限存在且严格正。证明完毕。

乘积中的余弦可直接由数据计算：

$$
\cos\delta_t
=\frac{z_{t+1}^\top z_t}{\sqrt{\kappa_{t+1}\kappa_t}}
=\frac{x_{t+1}x_t+x_tx_{t-1}}
{\sqrt{\kappa_{t+1}\kappa_t}}.
$$

这给出可直接由轨迹计算的精确乘积表示。

</details>



<details>
<summary>展开原有完整推导</summary>

REC-03｜首步、正下界、单调性与夹逼

令 $a_t=E_tv$、$b_t=E_tw$，故 $E_t=a_tv^\top+b_tw^\top$。使用上一展开项中的 $k_t,s_t,n_t$。由 $E_t=E_{t-1}P_t$，

$$
\begin{aligned}
a_t&=s_t^2a_{t-1}-k_ts_tb_{t-1},\\
b_t&=k_t^2b_{t-1}-k_ts_ta_{t-1}.
\end{aligned}
$$

初值为 $a_0=1/\sqrt2$、$b_0=7/(5\sqrt2)$；首方向满足

$$
k_1^2=169/218,\quad k_1s_1=91/218,\quad s_1^2=49/218.
$$

逐项代入得到

$$
a_1=-\frac{196}{545\sqrt2},\qquad
b_1=\frac{364}{545\sqrt2},\qquad
\lVert E_1\rVert_2=\frac{28\sqrt{109}}{545}.
$$

下面证明该下界对后续 $b_t$ 持续成立。记 $\rho=1/5$。由 $\beta_t=\rho\beta_{t-1}$、$n_t$ 严格递增，

$$
\frac{s_t}{s_{t-1}}=\rho\frac{n_{t-1}}{n_t}<\rho,
\qquad k_t\ge k_1.
$$

下面归纳证明

$$
a_t<0,\qquad b_t\ge b_1,\qquad
\lvert a_t\rvert\ge k_ts_tb_1.
$$

首步前两条已由精确值得到，第三条等价于

$$
k_1s_1(b_0-b_1)\ge s_1^2a_0.
$$

代入 $b_0-b_1=399/(545\sqrt2)$，只需 $91\cdot399/545\ge49$，成立。假设三个结论对 $t-1$ 成立，则递推式使 $a_t$ 的两项都为负，并给出 $\lvert a_t\rvert\ge k_ts_tb_1$。同时

$$
\begin{aligned}
b_t-b_1
&\ge k_t^2b_1+k_ts_tk_{t-1}s_{t-1}b_1-b_1\\
&=s_tb_1(k_tk_{t-1}s_{t-1}-s_t)\\
&\ge s_ts_{t-1}b_1(k_1^2-\rho)>0,
\end{aligned}
$$

因为 $k_1^2=169/218>1/5$。归纳完成，从而得到全程严格正的下界。

为得到 $b_t$ 严格递增，使用

$$
b_{t+1}-b_t
=-s_{t+1}^2b_t+k_{t+1}s_{t+1}\lvert a_t\rvert
\ge s_{t+1}s_t(k_1^2b_1-\rho b_t).
$$

投影能量非增给出 $b_t\le\lVert E_t\rVert_2\le\lVert E_0\rVert_2=\sqrt{37}/5$。而精确常数满足

$$
(k_1^2b_1)^2=\frac{473027282}{3528954025}
>\frac{37}{625}
=(\rho\lVert E_0\rVert_2)^2.
$$

故上式严格为正。$b_t$ 递增且有界，因此有极限。

再由坐标递推和 Cauchy–Schwarz，

$$
\lvert a_t\rvert
\le s_t\lVert E_{t-1}\rVert_2
\le\frac{7\sqrt{37}}{65}\,5^{-(t-1)}.
$$

所以 $a_t\to0$。结合 $\lVert E_t\rVert_2^2=a_t^2+b_t^2$，得 $b_t\to\lambda$，且行向量极限是 $\lambda w^\top$。

最后，

$$
\lVert E_t\rVert_2-b_t
=\frac{a_t^2}{\lVert E_t\rVert_2+b_t}
\le\frac{a_t^2}{2b_1}
\le11.4\,25^{-t}.
$$

其中最后一个常数来自

$$
\frac{25}{2b_1}\left(\frac{7\sqrt{37}}{65}\right)^2<11.4.
$$

因为 $b_t\uparrow\lambda$、$\lVert E_t\rVert_2\downarrow\lambda$，上述两数是可计算的上下夹逼。以精确有理坐标计算到 $t=60$，区间宽度至多 $11.4\,25^{-60}$。

高精度证书给出 $\lambda=0.487148824464937867947365430250639933\ldots$。其无穷乘积与上下夹逼确定正极限，有限位小数为计算结果。

</details>


$364/(545\sqrt2)$ 是 $b_t=|E_tw|$ 的可达到下界，在首步取等；作为 $\lVert E_t\rVert_2$ 的界，它是非锐的。误差范数的下确界为 $\lambda$，每个有限 $t$ 都大于 $\lambda$。极限 $\lambda w^\top$ 保持 $1\times2$ 行向量的维度。

轨迹的闭式确定了转角，余弦乘积确定正极限，误差坐标给出夹逼。下面的实测量化了换一个查询或改变更新次序带来的差别。[R01 B｜算子恢复反例](https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574) · [R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) · [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)

**R1 的预测、冻结系数和重放。** 20 个标量参数点均有根 $1$ 与 $\rho$。揭晓 399 个标签后，最大的自然下一步绝对误差为 $4.78\times10^{-11}$，冻结系数的谱误差为 0.121461–2.010443，同历史 OLS 的最大系数误差为 $5.99\times10^{-13}$。对上述锚点，保持同一快照再更新 32 次：早期两方向交替后误差为 0.022693，早期两方向分块后为 0.390121，末期两方向交替后仍约为 0.487149。早期两种次序用到相同样本多重集、相同更新数及相同最后方向；早期与末期的对照还改变了方向本身。这里随时间消失的是次模态，状态趋于非零常数。[R1 恢复与重放结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)

## 6.3 重复访问一组输入，单遍算法会恢复哪个算子

令 $\mathcal P_N=P_1\cdots P_N$ 表示按时间右乘的投影积，故 $E_N=W_g\mathcal P_N$。若从第一步起，每 $P$ 步重复同一组特征，轨道空间为有限维 $S=\operatorname{span}\{\phi_1,\ldots,\phi_P\}$。一个周期的乘积 $\mathcal P_{\rm cyc}=P_1\cdots P_P$ 在 $S^\perp$ 上为恒等。在 $S$ 上，能穿过每次投影而完全不损失长度的向量必须同时垂直所有 $\phi_j$，只能是零。有限维紧性给出 $\rho=\|\mathcal P_{\rm cyc}|_S\|_{\rm op}<1$。时间走过 $k$ 个整周期，可见空间中的误差至多保留比例 $\rho^k$。因此

$$
\|\mathcal P_N-\Pi_{S^\perp}\|_{\rm op}\le\rho^{\lfloor N/P\rfloor},\qquad
W_N\longrightarrow W_g\Pi_S,\qquad
\Delta=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2.
$$

$W_g\Pi_S$ 是与全部标签相容的最小 HS 范数延拓。理由是任何其他相容算子与它在 $S$ 上相同，额外的 $S^\perp$ 部分只会增加平方范数。**恢复指定的完整 $W_g$** 当且仅当 $W_g\Pi_{S^\perp}=0$，等价于 $\operatorname{ran}(W_g^*)\subseteq S$。这取决于目标用到哪些特征方向。即使输入的物理坐标已满秩，换成指数核特征后也要重新确定 $S$。若在前 $n$ 步后才进入周期，用尾部张成空间 $S_{\rm tail}$ 和相应起始误差，得 $E_N\to E_n\Pi_{S_{\rm tail}^\perp}$。


<details>
<summary>展开原有完整推导</summary>

REC-04｜周期收缩与投影顺序

每个 $P_t$ 在 $S^\perp$ 上为恒等，并保持 $S$ 不变。因此 $\mathcal P_{\rm cyc}$ 在 $S^\perp$ 上为恒等，在 $S$ 上为压缩。

为证明 $S$ 上严格压缩，先看反向乘积

$$
D=P_PP_{P-1}\cdots P_1=\mathcal P_{\rm cyc}^*.
$$

若某个单位 $v\in S$ 满足 $\lVert Dv\rVert=1$，令 $h_0=v$、$h_j=P_jh_{j-1}$。因为每一步都是正交投影，

$$
1=\lVert h_P\rVert\le\lVert h_{P-1}\rVert\le\cdots\le\lVert h_0\rVert=1,
$$

所以每一步都取等。投影的等号条件是

$$
\lVert P_jh\rVert=\lVert h\rVert
\quad\Longleftrightarrow\quad
h\perp\nu_j.
$$

故先有 $h_1=h_0$、$v\perp\nu_1$；再逐步得到 $h_j=v$ 且 $v\perp\nu_j$ 对每个 $j$ 成立。于是 $v\in S\cap S^\perp=\{0\}$，与单位长度矛盾。

由于 $S$ 有限维，单位球紧，算子范数可以取到，因此 $\lVert D|_S\rVert<1$。$\mathcal P_{\rm cyc}$ 与 $D$ 在 $S$ 上互为伴随，故范数相同，得到 $\rho<1$。这也将列向量的逐步左乘与 $\mathcal P_N$ 的时间乘序对应起来。

写 $N=kP+r$，$0\le r<P$。由从头周期性，

$$
\mathcal P_N=\mathcal P_{\rm cyc}^{k}P_1\cdots P_r.
$$

在 $S^\perp$ 上它就是恒等；在 $S$ 上的范数不超过 $\rho^k$。相对于正交分解 $\mathcal H=S\oplus S^\perp$，这正是所述算子范数界。

最后，

$$
\lVert W_g\mathcal P_N-W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}
\le\lVert W_g\rVert_{\mathrm{HS}}
\lVert \mathcal P_N-\Pi_{S^\perp}\rVert_{\mathrm{op}}
\longrightarrow0.
$$

因为 $W_N=W_g-W_g\mathcal P_N$，得到 $W_N\to W_g\Pi_S$。证明完毕。

</details>



<details>
<summary>展开原有完整推导</summary>

REC-05｜恢复判据、目标值域与缺口下界

缺口公式来自 REC-04 的 HS 收敛与范数连续性。该范数为零，当且仅当 $W_g\Pi_{S^\perp}=0$，亦即 $S^\perp\subseteq\ker W_g$。又

$$
(\ker W_g)^\perp=\overline{\operatorname{ran}(W_g^*)}.
$$

这里的输出有限维，$W_g^*$ 的值域有限维且闭。对上述包含关系取正交补，即得到 $\operatorname{ran}(W_g^*)\subseteq S$。

对于 [04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) 的表示 $W_g=BR_\tau^{-1}\pi_1$，令 $\iota_1$ 为一次块的嵌入，并定义

$$
M=R_\tau^{-1}B^\top BR_\tau^{-1},
\qquad
C_S=\pi_1\Pi_S\iota_1.
$$

二者均为 $2d\times2d$ 矩阵，$M\succeq0$，$0\preceq C_S\preceq I_{2d}$。由有限秩循环迹，

$$
\begin{aligned}
\Delta
&=\operatorname{tr}(\Pi_{S^\perp}W_g^*W_g\Pi_{S^\perp})\\
&=\operatorname{tr}(M\,\pi_1\Pi_{S^\perp}\iota_1)\\
&=\operatorname{tr}\big(M(I_{2d}-C_S)\big).
\end{aligned}
$$

设 $c_S=\lVert \Pi_S|_{H_1}\rVert_{\mathrm{op}}$，则 $c_S^2=\lambda_{\max}(C_S)$，从而

$$
\Delta\ge(1-c_S^2)\operatorname{tr}M
=(1-c_S^2)\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

由于 $H_1$ 有限维，$c_S$ 在其单位球上取到。因此 $c_S=1$ 当且仅当存在单位 $w\in H_1$ 使 $\lVert \Pi_S w\rVert=1$，而正交投影取等当且仅当 $w\in S$。故

$$
c_S<1\quad\Longleftrightarrow\quad S\cap H_1=\{0\}.
$$

这给出本节极限条件下的空间分离与定量缺口。

</details>



<details>
<summary>展开原有完整推导</summary>

完整说明：恢复所需的值域与一次块的区别

$B:\mathbb R^{2d}\to\mathbb R^d$ 行满秩 $d$，核有 $d$ 维；因此 $M$ 是秩 $d$ 的 $2d\times2d$ 半正定矩阵。

恢复判据考察 $d$ 维的 $\operatorname{ran}(W_g^*)$ 与 $S$ 的包含关系。在抽象有限维例子 $\mathcal H=H_1=\mathbb R^2$、$W_g=(1,0)$、$S=\operatorname{span}\{e_1\}$ 中，

$$
W_g(I-\Pi_S)=0,\qquad
\operatorname{ran}(W_g^*)\subseteq S,\qquad
H_1\not\subseteq S.
$$

这个例子说明目标所用的值域已经被观察到，即使整个一次块尚未包含在 $S$ 中，仍可恢复该目标。

</details>


## 6.4 指数核为何保留轨迹以外的表示误差

共享度量 $G=R^2\succ0$，$R=G^{1/2}$，令 $K(z,q)=\exp(z^\top Gq)$。在对称 Fock 空间，特征各块按次数正交，$\phi(z)=\bigoplus_{m\ge0}(Rz)^{\otimes m}/\sqrt{m!}$。线性动力学只需要一次块 $H_1$，物理系数 $b$ 对应一次块向量 $R^{-1}b$。对第四章的族，$W_g=BR^{-1}\pi_1$ 把一次块投影 $\pi_1$ 转回物理坐标，再应用 $B=[\tau(Q-I_d)\ \ Q]$。同一轨迹的观测却是包含所有次数的完整向量 $\phi(z_t)$。

REC-06 在对称 Fock 表示中给出两种分离机制。对**有限个点**，其特征线性组合对应有限指数和，在整个输入空间上无法等于非零一次函数。对**同一非零能量壳上的点**，取 $q(z)=z^\top Gz-s^2$，其中 $s^2=z_1^\top Gz_1>0$。给定非零一次函数 $\ell_b(z)=b^\top z$，多项式 $q\ell_b$ 在所有轨迹点取零，它的表示向量属于 $S^\perp$；它与 $\ell_b$ 的内积却等于 $q(0)b^\top G^{-1}b\ne0$。所以两种情形均有 $S\cap H_1=\{0\}$。第二种证明同样适用于沿轨迹消失且 $q(0)\ne0$、次数至多为二的多项式；零能量轨迹单独给出 $S=\operatorname{span}\{\phi(0)\}$。

这里指定的非零线性目标表示满足 $\operatorname{ran}(W_g^*)\subseteq H_1$。令 $c_S=\|\Pi_S|_{H_1}\|_{\rm op}$，则 $H_1$ 有限维与分离条件给出 $c_S<1$。至少有 $(1-c_S^2)\|W_g\|_{\rm HS}^2$ 的误差能量落在 $S^\perp$，任何从零开始、仅沿这条轨迹更新的 source 迭代都无法消去它。严格正定指数核下，有限周期的 $P$ 个相异点给出 $\dim S=P$。周期轨迹还可算出实际总缺口；一般非周期轨迹可能在 $S$ 内另有剩余量。本节各内积均采用对称 Fock 空间中的欧氏 $R$ 坐标。[R04 理论与勘误](https://github.com/AlexenderSokolov/CKD_paper/tree/02698c446bd0357e2626da279e547ed02c96d21f/research_materials/archive/round-04/T1B)


<details>
<summary>展开原有完整推导</summary>

完整核心论证：有限指数和不能表示非零线性函数

设 $v\in S\cap H_1$，写 $v=\sum_{i=1}^{P}c_i\phi(z_i)$。作为函数，

$$
\langle v,\phi(q)\rangle
=\sum_{i=1}^{P}c_i e^{z_i^\top Gq}
=b^\top q
$$

对所有 $q$ 成立，其中 $b$ 对应一次块中的线性函数。

选择方向 $h$，使所有非零 $Gz_i$ 在 $h$ 上的投影非零且两两不同；排除有限个超平面即可做到。沿 $q=sh$，得到有限指数和等于一次多项式。对 $s$ 求两次导数：

$$
\sum_i c_i\lambda_i^2e^{\lambda_is}=0,
\qquad \lambda_i=z_i^\top Gh.
$$

不同指数的函数线性无关：在 $s=0$ 连续求导，可得到 Vandermonde 线性系统。因此所有 $\lambda_i\ne0$ 的 $c_i$ 为零。若点集中包含原点，剩下的至多是一个常数项。回到原来的多维函数恒等式，常数函数等于 $b^\top q$ 对所有 $q$ 成立，只能 $b=0$ 且该常数为零。故 $v=0$。

重复点先合并；原点对应常数项。证明使用点积指数核的函数结构，在线性核中全部特征本身位于一次块。

</details>



<details>
<summary>展开原有完整推导</summary>

REC-06｜在欧氏 R 坐标中构造正交多项式

任取非零 $b\in\mathbb R^{2d}$，考察一次函数 $\ell_b(z)=b^\top z$。构造

$$
f(z)=q(z)\ell_b(z).
$$

它是次数不超过3的多项式，因而在此指数 RKHS 中有有限个非零齐次特征块。又因 $q(z_t)=0$，

$$
f(z_t)=0\quad\text{对每个 }t,
$$

所以 f 的表示向量与全部 $\phi(z_t)$ 正交，属于 $S^\perp$。

展开 q 在原点的齐次部分。f 的一次项恰为

$$
q(0)b^\top z.
$$

在欧氏 $R$ 坐标中，$\ell_b$ 的一次块为 $R^{-1}b$，f 的一次块为 $q(0)R^{-1}b$。不同齐次块正交，因此

$$
\langle\ell_b,f\rangle_{\mathcal H}
=q(0)\lVert R^{-1}b\rVert^2
=q(0)b^\top G^{-1}b\ne0.
$$

若 $\ell_b$ 的表示向量属于 $S$，它与 $f\in S^\perp$ 的内积必须为零，矛盾。因此没有任何非零一次块属于 $S$，即 $S\cap H_1=\{0\}$。

</details>


## 6.5 非周期访问时，怎样把不可见和未学完的部分拆开

每个 $P_t$ 都保持 $S$ 不变，在 $S^\perp$ 上恒等。因为 $E_N=W_g\mathcal P_N$ 且 $\mathcal P_N\Pi_{S^\perp}=\Pi_{S^\perp}$，对定义域的正交分解直接得到每个有限前缀都成立的等式：

$$
\|E_N\|_{\rm HS}^2=\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\text{轨迹无法辨识的延拓}}
+\underbrace{\|W_g\mathcal P_N\Pi_S\|_{\rm HS}^2}_{\text{轨迹空间内仍未消去的误差}} .
$$

**第一个量固定，第二个量由访问顺序决定。** 满秩 Fig12 例子的第一项为零，第二项趋于 $\lambda^2>0$。因此仅凭特征闭张成就可以确定静态下界，求总缺口还要研究在 $S$ 内的有序投影积。

```mermaid
flowchart TD
A["指定算子的平方误差"] --> B["在观测空间的正交补上"]
    A --> C["在观测空间 S 内"]
    B --> D["保持初始误差，定义静态下界"]
    C --> E["完整周期反复访问"]
    C --> F["一般非周期访问"]
    E --> G["可见部分耗尽"]
    F -->|"检验目标值域上的伴随乘积"| G
    F -->|"慢转等反例"| H["可见部分还能留下误差"]
    D --> I["与可见部分相加得到总缺口"]
    G --> I
    H --> I
```


<details>
<summary>展开原有完整推导</summary>

REC-07｜静态下界取等的充要条件

假设 $\mathcal H$ 为实 Hilbert 空间，输出为 $\mathbb R^d$，$\kappa_t>0$，无噪且 $W_g$ 精确实现标签，$W_0=0$，并使用 source 固定点的单位正交投影更新。$S$ 是全部访问特征的闭张成。令 $(e_j)_{j=1}^d$ 为输出正交基。由于 $\mathcal P_N$ 和 $\mathcal P_N^*$ 在 $S^\perp$ 上恒等并保持 $S$，对 $h=W_g^*e_j$ 有

$$
\mathcal P_N^*h=\Pi_{S^\perp}h+\mathcal P_N^*\Pi_S h,\qquad
\Pi_{S^\perp}h\perp \mathcal P_N^*\Pi_S h .
$$

取平方范数，再对 $j$ 求和。由 $\|W_g\mathcal P_N\|_{\rm HS}^2=\sum_j\|\mathcal P_N^*W_g^*e_j\|^2$ 得

$$
\|E_N\|_{\rm HS}^2-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_{j=1}^{d}\|(\mathcal P_N^*-\Pi_{S^\perp})W_g^*e_j\|^2.
$$

左边有极限。等于零的极限恰好意味着右边每个非负项趋于零，有限线性组合遂给出 $\mathcal P_N^*h\to \Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 成立。反之，若对该值域有此强收敛，有限和趋于零。故**静态下界取等，当且仅当伴随投影积在指定目标的伴随值域上如此收敛**。这里利用了固定的正交分量，可直接推出向量范数收敛。给一条具体非周期轨迹，仍需检验这个条件才能算总缺口。

</details>


**守恒轨道上的可见极限。** 固定 $Q$、$|\tau|<1$、无阻尼 $a=1$ 与非零初态，取 $G_\tau$ 的点积指数核、有限维输出、$W_0=0$、精确标签与完整 source 投影。白化后 $R C R^{-1}$ 正交；其在各阶对称张量块上的作用诱导酉算子。归一化特征沿同一酉轨道演化，序列平稳，谱测度为纯点测度。Kwapień–Mycielski 的平稳序列有效性定理在该序列的闭张成 $S$ 上给出 $\mathcal P_N^*h\to0$；在 $S^\perp$ 上每步恒等。逐输出行求和，得到 $W_N\to W_g\Pi_S$（HS 范数）。这给出该守恒轨道的 L2 极限；L3 仍要求 $W_g\Pi_{S^\perp}=0$。这条推导沿用正交轨道的一阶证明机制，未给出一般有限历史速率。[Kwapień–Mycielski](https://doi.org/10.4064/sm148-1-7) · [Sander–Peyré，定理 3 与附录 A.6](https://arxiv.org/html/2410.03011v2)

**一般非周期方向。** CE-04 是抽象二维单位方向，张满全平面而每次转角不断减半，有严格正的余弦乘积，故额外缺口有解析证明。CE-03 用一般点列 $z_t=(1,2^{-t})$ 和指数核，目标是一次块的首坐标泛函。这里静态平方缺口 $1-e^{-1}$ 可解析求出；有限截断计算给出的约 $0.7071718$ 是有限阶 Fock 截断加有限步数的尾值。两条点列均未假设来自二阶轨迹的相邻状态拼接。


<details>
<summary>展开原有完整推导</summary>

完整反例：可见空间已满时的正误差极限

取 $\mathcal H=\mathbb R^2$、$\kappa_t=1$、

$$
\nu_t=(\cos\vartheta_t,\sin\vartheta_t)^\top,\qquad
\vartheta_1=0,\qquad
\vartheta_{t+1}-\vartheta_t=2^{-(t+1)},
$$

并取 $W_g=e_2^\top,W_0=0,y_t=W_g\nu_t$。$\nu_1,\nu_2$ 线性无关，故 $S=\mathbb R^2$，投影缺口 $\lVert W_g\Pi_{S^\perp}\rVert^2=0$。

首步误差仍为 $e_2^\top$。二维投影乘积给出

$$
\lVert E_N\rVert^2
=\prod_{t=1}^{N-1}\cos^2(2^{-(t+1)})
\longrightarrow
\prod_{j\ge2}\cos^2(2^{-j})>0.
$$

角增量平方可和，按 REC-02 的对数乘积论证，极限严格正。因此，即使 $S$ 已满且静态投影缺口为零，单遍投影仍可留下正误差。这是一般非周期公式需要额外条件的解析反例。

</details>



<details>
<summary>展开原有完整推导</summary>

完整计算：CE-03 的解析投影与数值协议

考虑一般点列

$$
z_t=(1,2^{-t}),\qquad G=I_2,\qquad K(z,q)=e^{z^\top q},
$$

目标为第一坐标函数 $y_t=1$。这是一般输入点列，目标算子表示第一坐标函数。它采用独立于 AR(2) 相邻状态与共享几何族的输入设定。

令 $g$ 是表示第一坐标函数的一次块单位向量，$z_\infty=(1,0)$。核特征连续，所以 $\phi(z_\infty)\in S$。又

$$
\langle g,\phi(z_t)\rangle=1,\qquad
\left\langle\frac{\phi(z_\infty)}e,\phi(z_t)\right\rangle=1.
$$

故 $g-\phi(z_\infty)/e\in S^\perp$，而 $\phi(z_\infty)/e\in S$。这给出解析投影：

$$
\Pi_S g=\frac{\phi(z_\infty)}e,\qquad
\lVert \Pi_S g\rVert^2=\frac1e,\qquad
\lVert W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}^2=1-\frac1e.
$$

在总次数 $M=10,12,14,16$ 的截断 Fock 特征上各计算 $T=400$ 步，报告尾部误差能量约为 $0.7071718$，而 $1-1/e\approx0.6321206$。总缺口尾值是有限截断、有限时间的数值证据；$1-1/e$ 是上述解析投影量。脚本截断特征后仍用完整自核 $\kappa_t=e^{1+4^{-t}}$ 作分母；完整自核与截断特征的平方范数有差异，因此预算两侧采用浮点容差核对；无限维总缺口的确定还需要截断尾项和有限时间误差证书。具体协议见 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567) 的 CASE-GAP-CE03。

对不可观察方向可以直接核对：对任何 $w\in S^\perp$，每个 $P_t$ 都满足 $P_tw=w$，故

$$
\mathcal P_Nw=\mathcal P_N^*w=w.
$$

同时从零初始化得到的 $W_N$ 在 $S^\perp$ 上恒为零。因此 $S^\perp$ 上的作用保持不变，超过静态投影缺口的部分来自 $S$ 内尚未被算法消除的误差。

</details>


## 6.6 持续激励何时给出可量化的恢复速度

现在研究有限维空间 $\mathbb R^r$ 内的单位特征方向 $\nu_t=\phi_t/\|\phi_t\|$。若要应用于某个子空间，应在该空间内构造实际的投影递推，例如它包含全部使用的方向。仅有原始特征在所选坐标上的投影张满，仍需检查其余坐标是否与递推耦合。令 $P_t=I-\nu_t\nu_t^\top$，从 $t$ 起取 $m\ge1$ 次更新（$m$ 为整数），定义窗口 Gram 矩阵（采用和而非平均）及作用在列向量上的有序乘积：

$$
\Gamma_{t,m}=\sum_{s=t}^{t+m-1}\nu_s\nu_s^\top,\qquad
\mathcal R_{t,m}=P_{t+m-1}\cdots P_t,\qquad
E_{t+m-1}=E_{t-1}\mathcal R_{t,m}^\top .
$$

**窗口持续激励（PE-3）** 指存在同一组 $m,\mu>0$，使每个起点都有 $\Gamma_{t,m}\succeq\mu I_r$。它保证任何单位方向在该窗口上都累积到至少 $\mu$ 的平方内积。与之等价的**窗口投影积收缩（PE-5）** 指存在同一组 $m,\gamma$，$0<\gamma\le1$，使每个窗口都满足 $\|\mathcal R_{t,m}\|_2\le1-\gamma$。于是精确投影误差在每个不重叠窗口都至少缩小一次；若 PE-3 成立，则

$$
\|E_N\|_{\rm HS}\le q^{\lfloor N/m\rfloor}\|E_0\|_{\rm HS},\qquad
q=\sqrt{1-\mu/c_m^{\rm aux}}<1,\qquad
c_m^{\rm aux}=\sum_{j=0}^{m-1}(1+\sqrt j)^2\le2m^2.
$$

前向估计比较两种能量：原始向量在窗口全部方向上的平方内积之和，由逐步投影真正损失的能量控制。反向可从窗口投影损失推回 Gram 下界，同一个 $m$ 下可取 $\mu=(2\gamma-\gamma^2)/4$，证明在第 6.8 节。两边都是对所有起点的统一保证，窗口长度 $m$ 相同。$m<r$ 时有限窗口有公共法向，条件必不成立；完整无限维 RKHS 上任何有限窗口也一样。


<details>
<summary>展开原有完整推导</summary>

REC-08｜由窗口 Gram 下界推出收缩与几何恢复

固定任一窗口，简记 $\Gamma=\Gamma_{t,m}$、$\mathcal R=\mathcal R_{t,m}$，把其方向记作 $\nu_1,\ldots,\nu_m$。对任意单位向量 $v$，令

$$
h_0=v,\quad h_j=P_jh_{j-1},\quad d_j=\nu_j^\top h_{j-1}.
$$

逐步投影给出

$$
h_j=h_{j-1}-d_j\nu_j,\qquad
\lVert h_{j-1}\rVert^2-\lVert h_j\rVert^2=d_j^2.
$$

记

$$
\delta=1-\lVert\mathcal R v\rVert^2=\sum_{j=1}^{m}d_j^2.
$$

于是 $\lvert d_j\rvert\le\sqrt\delta$，且

$$
\lVert v-h_{j-1}\rVert
\le\sum_{i<j}\lvert d_i\rvert
\le\sqrt{j-1}\sqrt\delta.
$$

由 $v^\top \nu_j=d_j+(v-h_{j-1})^\top \nu_j$，

$$
\lvert v^\top \nu_j\rvert
\le(1+\sqrt{j-1})\sqrt\delta.
$$

平方后求和，

$$
v^\top \Gamma v=\sum_{j=1}^{m}(v^\top \nu_j)^2
\le c_m^{\mathrm{aux}}\,\delta.
$$

PE-3 又给 $v^\top \Gamma v\ge\mu$，故 $\delta\ge\mu/c_m^{\mathrm{aux}}$，即

$$
\lVert\mathcal R v\rVert^2\le1-\mu/c_m^{\mathrm{aux}}.
$$

对全部单位向量 $v$ 取上确界，得到 $q$。常数可用初等界核对：

$$
(1+\sqrt j)^2\le2(1+j),
\qquad
c_m^{\mathrm{aux}}\le m(m+1)\le2m^2.
$$

最后把时间分成长度 $m$ 的连续块。对每块，右乘矩阵是相应 $\mathcal R^\top$，范数至多 $q$；余下不足 $m$ 步的投影范数至多1。归纳即得

$$
\lVert E_t\rVert_2\le q^{\lfloor t/m\rfloor}\lVert E_0\rVert_2.
$$

同一范数估计逐输出行适用于有限输出矩阵。结合精确投影误差递推，便得到所述恢复界。证明完毕。

</details>



<details>
<summary>展开原有完整推导</summary>

完整证明：PE-5 推出窗口 Gram 下界

固定窗口与任意单位向量 $v$，仍用上述 $h_j,d_j$，并记

$$
\epsilon=v^\top \Gamma v=\sum_{j=1}^{m}(v^\top \nu_j)^2.
$$

每个 $\lvert v^\top \nu_j\rvert\le\sqrt\epsilon$。由

$$
h_{j-1}=v-\sum_{i<j}d_i\nu_i,
$$

有

$$
d_j=v^\top \nu_j-\sum_{i<j}d_i\,\nu_i^\top \nu_j,
\qquad
\lvert d_j\rvert\le\sqrt\epsilon+\sum_{i<j}\lvert d_i\rvert.
$$

令 $D_j=\sum_{i=1}^{j}\lvert d_i\rvert$。则 $D_1\le\sqrt\epsilon$，且

$$
D_j\le2D_{j-1}+\sqrt\epsilon.
$$

归纳得到 $D_m\le(2^m-1)\sqrt\epsilon$。另一方面，

$$
v-\mathcal R v=\sum_{j=1}^{m}d_j\nu_j,
$$

因此

$$
\gamma
\le1-\lVert\mathcal R v\rVert
\le\lVert v-\mathcal R v\rVert
\le D_m
\le(2^m-1)\sqrt\epsilon.
$$

首个不等式用了 PE-5。于是

$$
v^\top \Gamma v=\epsilon\ge\frac{\gamma^2}{(2^m-1)^2}.
$$

任意单位向量 $v$ 均满足该式，故得到矩阵下界，且 $m$ 与原假设相同，常数不依赖窗口起点。证明完毕。

</details>



<details>
<summary>展开原有完整推导</summary>

完整说明：窗口维度、平均 Gram 与 AR 应用条件

若 $m<r$，$m$ 个方向有非零公共正交补，投影积在该方向上是恒等，Gram 也在该方向上为零。因此全空间的 PE-3/PE-5 需要 $m\ge r$。无限维完整 RKHS 的有限窗口 Gram 也具有非零正交补；本节应用于有限维对象或指定的有限维子空间。

记 $\Gamma_T=\sum_{s=1}^T\nu_s\nu_s^\top$。PE-3 推出 PE-2，把前 $T$ 个位置分成 $\lfloor T/m\rfloor$ 个完整窗口和一个余段，余段 Gram 半正定，故

$$
\Gamma_T\succeq\lfloor T/m\rfloor\mu I_r,
\qquad
\liminf_T\lambda_{\min}(\Gamma_T/T)\ge\mu/m>0.
$$

用于 AR 参数恢复时，条件为：无噪精确可实现、与特征范数匹配的 source 归一化、完整在线增益 $\omega_t=1$ 的正交投影、目标参数对应所选有限维特征，以及实际轨道满足 PE。轨道条件还取决于初值，例如特殊初值可能只激励一条方向。

</details>


**同模阻尼共享族的线性特例。** 取固定 $Q\in O(d)$、$|\tau|<1$、已知 $a>0$ 和非零初态，令 $A_1=a\tau(Q-I)$、$A_2=a^2Q$。伴随矩阵有 $C_a=aD C_1D^{-1}$，其中 $D=\operatorname{diag}(aI,I)$，$G_\tau^{1/2}C_1G_\tau^{-1/2}$ 正交。对线性特征 $\phi_t=z_t$ 逐点单位化后，共同的 $a^{t-1}$ 在方向中消去。在正交坐标内取张满访问空间的一个初始有限窗口；其后同长度的每个窗口都是该窗口的整体旋转。固定可逆坐标变换与逐点归一化保持窗口在可见空间上的严格正下界，故 §6.6 给出该轨道的几何恢复率。结论使用无噪、精确算术、完整 source 投影；常数依赖系统和初态。只有覆盖整个物理参数空间，或目标的不可见分量为零，才得到指定完整算子的恢复。该线性特例和 §6.5 的指数特征结论使用不同的特征空间。[共享族的生成定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

## 6.7 平均满秩为什么不能代替反复访问

记 $\Gamma_T=\sum_{s=1}^{T}\nu_s\nu_s^\top$。另一种条件 PE-2 检查长期平均 Gram，要求 $\liminf_{T\to\infty}\lambda_{\min}(T^{-1}\sum_{s\le T}\nu_s\nu_s^\top)>0$。一致窗口下界推出这个条件，把前缀分成长度 $m$ 的窗口即可。反方向和“恢复必需 PE”都可用二维方向序列检验。

| 如何安排方向 | 覆盖条件 | 单遍投影的实际结果 |
| --- | --- | --- |
| 第 $k$ 块用 $8^k$ 个等间距方向转完整一圈。后期每步转得极慢 | 历史平均 Gram 有正下界；任意固定长度的晚期窗口几乎共线 | 取 $W_g=e_2^\top,W_0=0$。角增量平方可和，误差留有正下界。平均覆盖不足以保证恢复 |
| 第 $k$ 块先在 $e_1$ 驻留 $k$ 步，再在 $\nu_k=((k-1)/k,\sqrt{2k-1}/k)^\top$ 驻留 $k$ 步 | 反复出现整窗共线，长期平均 Gram 的最小特征值也可趋零 | 第 $k$ 块之后误差范数至多为块前的 $(k-1)/k$ 倍，累乘趋零。全部初始误差均恢复；统一 PE 是充分条件 |

```mermaid
flowchart TD
A["PE-3：每一窗口 Gram 下界"] <-->|"同一窗口长度"| B["PE-5：每一窗口收缩"]
    A --> C["PE-2：长期平均覆盖"]
    B --> D["I02 统一几何速度恢复"]
    E["慢转整圈"] --> C
    E --> F["仍留正误差"]
    G["长驻留，累计切换"] --> H["三种 PE 均失效"]
    G --> I["依然渐近恢复"]
```

这两个例子处理抽象特征序列。要声称某个二阶动力学或其 Transformer 输入满足同样性质，还须验证序列能写成相邻状态对，归一化与投影匹配，而且实际初值确实访问了需要的方向。[PE 推导与原始检查](https://github.com/AlexenderSokolov/CKD_paper/tree/02698c446bd0357e2626da279e547ed02c96d21f/research_materials/archive/round-04/T1A)


<details>
<summary>展开原有完整推导</summary>

REC-09｜平均下界、窗口退化与不恢复

对每个 $N>2$，整圈方向满足

$$
\sum_{j=0}^{N-1}\nu_j\nu_j^\top=\frac N2I_2.
$$

证明可用 $\cos^2\vartheta=(1+\cos2\vartheta)/2$、$\sin^2\vartheta=(1-\cos2\vartheta)/2$、$\sin\vartheta\cos\vartheta=\sin2\vartheta/2$，以及 $N$ 次单位根的几何级数和为零。

若 $T$ 落在第 $k$ 块，先前完整块已经贡献

$$
\Gamma_T\succeq\frac12\sum_{j<k}N_j\,I_2.
$$

而 $T\le\sum_{j\le k}N_j$，故

$$
\liminf_T\lambda_{\min}(\Gamma_T/T)
\ge\lim_{k\to\infty}
\frac{\sum_{j<k}8^j}{2\sum_{j\le k}8^j}
=\frac1{16}>0.
$$

因此 PE-2 成立。

固定任意窗口长度 $m$。取足够大的 $k$，并在第 $k$ 块内选一个完整窗口。其 $m$ 个方向只跨越宽度 $2\pi(m-1)/N_k$ 的小弧。取弧中点的法向 $v$，

$$
\lambda_{\min}(\Gamma_{t,m})
\le v^\top \Gamma_{t,m}v
\le m\sin^2\!\left(\frac{\pi(m-1)}{N_k}\right)
\longrightarrow0.
$$

故不存在统一 $\mu>0$，PE-3 失败，PE-5 也失败。

最后，取初始误差**明确为** $E_0=e_2^\top$，首方向为 $\nu_1=e_1$。将方向角连续展开，在每个完整块内及其通向下一块的边界，每个角增量为 $2\pi/N_k$。二维右乘投影公式给出

$$
\lVert E_t\rVert_2
=\prod_{s<t}\cos\delta_s,
\qquad
\sum_s\delta_s^2
=4\pi^2\sum_{k\ge1}8^{-k}
=\frac{4\pi^2}{7}.
$$

每个增量至多 $\pi/4$，且 $-\log\cos x\le x^2$ 在该区间成立，所以

$$
\lVert E_t\rVert_2\ge e^{-4\pi^2/7}>0.
$$

因此存在精确可实现投影问题，PE-2 成立却不恢复。若需要具体标签，可取 $W_g=e_2^\top,W_0=0,y_t=W_g\nu_t$，即可实现这个误差初值。

初始误差选择 $E_0=e_2^\top$ 给出这个存在反例；沿第一观测方向的初始误差则会被首个投影消去。

</details>



<details>
<summary>展开原有完整推导</summary>

完整核对：长驻留破坏 PE，累计投影仍归零

任意固定 $m$ 都可放进某个长度至少 $m$ 的全 $e_1$ 驻留段。在该窗口，

$$
\Gamma_{t,m}=me_1e_1^\top,\qquad
\lambda_{\min}(\Gamma_{t,m})=0,\qquad
\lVert\mathcal R_{t,m}\rVert_2=1.
$$

所以 PE-3、PE-5 失败。

由于同一方向的正交投影幂等，第 $k$ 块的右乘矩阵为 $M_k=P_{e_1}P_{\nu_k}$。二维公式给出

$$
\lVert M_k\rVert_2=\lvert e_1^\top \nu_k\rvert=\frac{k-1}{k}.
$$

因此在第 $K$ 块结束时，对任意初始误差，

$$
\lVert E\rVert_2
\le\lVert E_0\rVert_2\prod_{k=2}^{K}\frac{k-1}{k}
=\frac{\lVert E_0\rVert_2}{K}\longrightarrow0.
$$

块内每一步也不增大误差，故整个序列恢复，而不仅是块端点子列。

PE-2 也失败。在第 $K$ 块结束时，$e_2$ 方向的累计 Gram 贡献为

$$
\sum_{k=2}^{K}k\,\frac{2k-1}{k^2}
=\sum_{k=2}^{K}(2-1/k)\le2K,
$$

总步数为 $\sum_{k=2}^{K}2k=K(K+1)-2$。故沿这些前缀，

$$
\lambda_{\min}(\Gamma_T/T)
\le\frac{e_2^\top \Gamma_T e_2}{T}
\le\frac{2K}{K(K+1)-2}\longrightarrow0.
$$

从而 PE-2 的正 liminf 也不成立。恢复成立而三种条件均失败，证明它们不是恢复的必要条件。

</details>


## 6.8 窗口收缩给出的反向界

§6.6 的直接递推给出较松的下界 $\gamma^2/(2^m-1)^2$。利用实单位向量的三角 Gram 结构，可把同一未归一化窗口 Gram 和的下界提高到 $(2\gamma-\gamma^2)/4$。

三角 Gram 逆范数不超过 2 的界可由 Haller–Szwarc 的结果推出。下面把它与当前窗口投影的能量恒等式相接。[Haller–Szwarc，§2 Proposition 1](https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf) · [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)


<details>
<summary>展开原有完整推导</summary>

REC-10｜由窗口收缩推出统一 Gram 下界

固定任意长度 $m$ 的窗口。写 $U=[\nu_1\cdots \nu_m]$，各列均为实单位向量。令 $T_{\rm aux}$ 为单位上三角矩阵，其严格上三角元为 $(T_{\rm aux})_{ij}=\nu_i^\top \nu_j$。对角元和非对角元逐项比较便有

$$
T_{\rm aux}+T_{\rm aux}^\top=I_m+U^\top U\succeq I_m.
$$

故对所有实向量 $x$，$2\|T_{\rm aux}x\|\|x\|\ge2x^\top T_{\rm aux}x\ge\|x\|^2$。这给出 $\sigma_{\min}(T_{\rm aux})\ge1/2$ 与 $\|T_{\rm aux}^{-1}\|_2\le2$，常数独立于窗口长度和起点。

沿用同一窗口的方向，定义

$$
a_j=P_1\cdots P_{j-1}\nu_j,\qquad
A_{\rm aux}=[a_1\cdots a_m],
$$

其中 $a_1=\nu_1$。

由投影积的望远镜展开，

$$
I-P_1\cdots P_{j-1}
=\sum_{i<j}(P_1\cdots P_{i-1}\nu_i)\nu_i^\top
=\sum_{i<j}a_i\nu_i^\top.
$$

作用于 $\nu_j$，得到 $\nu_j=a_j+\sum_{i<j}(\nu_i^\top \nu_j)a_i$，故

$$
U=A_{\rm aux}T_{\rm aux},\qquad
\Gamma=UU^\top=A_{\rm aux}T_{\rm aux}T_{\rm aux}^\top A_{\rm aux}^\top.
$$

对任意初向量 $v$，本章前面的投影能量恒等式给出

$$
v^\top(I-\mathcal R^\top\mathcal R)v
=\sum_j(v^\top a_j)^2,
$$

所以 $I-\mathcal R^\top\mathcal R=A_{\rm aux}A_{\rm aux}^\top$。于是

$$
\Gamma\succeq\lambda_{\min}(T_{\rm aux}T_{\rm aux}^\top)
(I-\mathcal R^\top\mathcal R).
$$

以上结构式与 $\sigma_{\min}(T_{\rm aux})\ge1/2$ 给出 $\Gamma\succeq(I-\mathcal R^\top\mathcal R)/4$。若 $\|\mathcal R\|_2\le1-\gamma$，则 $\mathcal R^\top\mathcal R\preceq(1-\gamma)^2 I_r$，从而

$$
\Gamma\succeq\frac{1-(1-\gamma)^2}{4}I_r=\frac{2\gamma-\gamma^2}{4}I_r .
$$

在每个窗口重复这一推导即得 PE-3。若改用窗口平均 Gram 矩阵，下界相应除以 $m$。该结果给的是统一下界，最优常数另需分析。

</details>


**从解析算子到训练模型。** 显式 CKD 可以直接冻结 $W_N$，在早期和独立方向上计算误差。一般训练网络 $f_\theta$ 的读出由上下文和查询共同决定。冻结同一段上下文，独立查询每个方向，才能把有限查询的预测误差与指定线性算子的谱误差作有条件的比较。该测量需要说明查询张成的空间、最小奇异值及读出是否确为线性。

**证明状态。** REC-01–05、REC-08/09 的实例和条件证明列于相应各节。REC-06 的对称 Fock 分离、REC-07 的必要方向、REC-10 的强化反向界，以及守恒指数特征、同模阻尼线性特征与可见空间恢复的衔接，均已有推导待作者复核。CE-03 的静态项有解析证明，无限维动态总缺口仍待认证。[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)


<details>
<summary>展开原有完整推导</summary>

证明与实验来源

- 物理参数、表示与更新目标见 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)、[R02 C｜预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499)。
- 周期与非周期缺口见 [R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21)；持续激励见 [R02 D｜PE 初始推导](https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125)、[R04 T1A｜PE 与投影积](https://app.notion.com/p/425b41f6f15281128b1adc549f067941)、[R03 A｜证明修正与边界](https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e)。
- [论文主结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [伴随矩阵几何](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [完整研究材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [证明附录](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)

</details>


## 本章问题定位

| 问题 | 逻辑位置 | 已有结果 | 剩余问题 | 备选核验（待作者决定） |
| --- | --- | --- | --- | --- |
| I02 可见空间与指定算子 | §6.1–6.5，L1 → L2 → L3 | 周期有可见极限；一般有误差分解及目标相关判据；R1 显示可辨识、预测准确与单遍恢复可分离 | 具体非守恒轨迹的动态剩余、CE-03 的无限维总缺口、冻结查询的覆盖 | 对指定无噪族冻结同一前缀，分别测可见方向、独立方向及同样本重放 |
| I02 定量恢复 | §6.6–6.8，L3 → L4 | 在完整有限维目标空间有统一窗口激励时给出几何率；窗口反向界已有推导 | 实际二阶轨道的激励常数与适用空间，噪声引入后的速率 | 对指定系统与初态核对窗口 Gram 下界和同窗投影积，再对照冻结误差 |


---

<a id="source-s07"></a>

# S07｜07｜实验结果与证据

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) · [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)

给 Transformer 一段二阶动力系统的历史，它怎样利用最近两个状态预测下一步？二阶因果核下降（CKD）给出一种可以逐层检验的解释。在短前缀上，指定的两个注意力头的逐层输出与 CKD 公式在浮点误差范围内一致。普通 Transformer 在未见系统上也能取得很低的短程预测误差，但当历史超出训练长度，表现会大幅改变。下面用同一套符号读这两组结果。[实验总览](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)



## 7.1 同一条轨迹上的三种误差

第 $t$ 次预测使用 $z_t=(x_t,x_{t-1})$ 和此前已揭晓的标签 $y_s=x_{s+1}$（$s<t$），给出对 $y_t=x_{t+1}$ 的估计。用 $T$ 表示末个预测位置，$\ell$ 表示固定这个前缀后已计算的层数。$v_T^*$ 是因果三角方程的解在末位的读出。每个误差都有单独的参照物。

| 问题 | 怎样测量 | 解释 |
| --- | --- | --- |
| 固定点对真实下一步预测得准吗？ | $\lVert y_T-v_T^*\rVert$ | 测的是当前轨迹与指定更新规则的预测。 |
| 有限层是否算到了固定点？ | $\max_{t\leq T}\lVert v_t^\ell-v_t^*\rVert$；另看真实末位误差 $\lVert y_T-v_T^\ell\rVert$ | 深度和舍入都可能影响有限层输出。逐层高精度参照可进一步区分两者。 |
| 从同一历史学到的动力学能用于其他方向吗？ | 冻结 $W_N$，换查询 $z$，比较 $W_N\phi(z)$ 与真值；在线性特征下可直接算系数误差 | 此处 $N$ 是已揭晓标签并更新的次数。算子误差的定义域和范数决定了能作多强的判断。 |

```mermaid
flowchart TD
    X["同一二阶前缀"] --> F["三角方程的固定点"]
    X --> L["给定层数的 CKD 输出"]
    F --> P["与下一状态比较"]
    L --> P
    F --> S["两种读出相比较"]
    L --> S
    X --> W["用已揭晓标签更新算子"]
    W --> Q["冻结后查询其他方向"]
```

## 7.2 有限深度与浮点精度 · I03、I04

M3 给两头输入相同的因果状态对。负头加权累积各位置的预测，正头通过移位累积已揭晓标签。对 row(source)，正头的首端零值项须补足分母，使两头使用相同的行权重。手工构造、直接矩阵更新和高精度参照由此可以逐位置、逐层比较。第 5 章给出等式及其条件。[M3 逐层结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

| 实验条件 | 已有实验 | 能解释什么 |
| --- | --- | --- |
| 19 条输入、380 个配置 | $T\leq16$ 时，token 实现与矩阵更新的最大缩放差为 $2.48\times10^{-15}$。整个网格中 19 个配置至少有一项 FP64 等价检查越过预定阈值，全部位于 $T=64$、source 求和、$\eta=1$。 | 逐层等价在短前缀得到数值支持。长前缀的精度问题集中在一个可复查的设置。 |
| A5 单位常值轨迹，$T=64$、source、零初始化 | $\ell=31$ 的精确二项式误差幅值为 $\binom{62}{31}=465428353255261088$。本层最大坐标算术偏差为 FP64 的 161 和 FP32 的 $70\,731\,275\,823$。两条 token 实现在第 63 层均返回正确末值 1。 | 中间放大和舍入误差可以直接测到；这个例子的终点仍然准确。 |
| 同一常值真值，换匹配分母的 row(source)，$\eta=1$ | 第 1 层真实末位误差为 $1/T$；$T=64$ 的一步误差矩阵谱半径为 $63/64$，64 层末位误差约 $1.45\times10^{-4}$。 | 整行同步缩放保持固定点，同时改变达到固定点的路径。谱半径刻画误差传播的一方面；真实标签、初值和读出决定实际预测误差。 |

对每个固定 $T$，source 的单位对角和 $\eta=1$ 在精确算术下给出有限步终止。反过来固定层数 $L$ 再增长 $T$，A5 的末位二项式可以很大。这是规定权重的 CKD 递推的深度结论。训练网络有独立的注意力与前馈参数，外推表现另见 7.6。[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) · [M3 精确与浮点数据](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

## 7.3 归一化、轨迹方向与算子恢复 · I01、I02

M1 在同一条周期轨迹上切换来源列的归一化。取 $\kappa_t=K(z_t,z_t)>0$，source 的有效标签是 $h_t=y_t$，raw 的有效标签是 $h_t=\kappa_t y_t$，后者的预测还要除以当前自核。若 $\Phi_P$ 的各行是一个周期内的特征，乘它所能得到的逐相位值构成 $\operatorname{ran}\Phi_P$。只须检查有效标签列是否落在这个空间，就能在拟合前判断该周期的相容性。[02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) · [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)

| 已完成的比较 | 结果 | 对二阶预测的解释 |
| --- | --- | --- |
| M1，288 个周期、振幅和相位组合 | 仿射特征下，source 有 288 格目标相容，raw 有 96 格相容。另一个六周期对照只改初始相位，raw 稳态残差便可由交替的 $\pm1/130$ 变为全零。 | 分子是可以共同表示全部相位目标的格数。变化自核允许成功和失败两种结果。 |
| M2，144 个留出系统，每系统两个初态 | 288 条轨迹都满足各自的理论残差预算，单位能量最大漂移为 $1.27\times10^{-13}$。非零 $\tau$ 的四个参数格在 $T=16$ 的平均预测误差均以共享核较小，$T=4$ 时其中两格次序反转。 | 在指定系统族上，已知 $\tau$ 即可为所有未知 $Q$ 事先选定同一个 $G_\tau$。有限前缀的性能还取决于访问的方向。 |
| R1，20 个标量系统参数点，线性特征 | 399 次更新后，自然下一步绝对误差最大 $4.78\times10^{-11}$，冻结系数的谱范数误差仍为 0.121461–2.010443。同历史因果最小二乘（OLS）的最大系数误差为 $5.99\times10^{-13}$。 | 两个根为 1 与 $\rho$，后期次模态衰减，状态通常趋于非零常量。早期数据已能辨识两项系数；后期预测主要检验接近同一直线的方向。 |
| R1，同一个算子快照，再投影 32 次 | 初始误差 0.487149。早期两样本交替重放后为 0.022693，相同样本分块重放后为 0.390121，交替重放末尾两样本后仍约为 0.487149。 | 两个早期组使用相同样本、多重数和末方向，区别在于访问顺序。早期和末期的比较另外改变了可用方向。 |

[M1 与 R1 原始结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md) · [重放夹角](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/replay_angles_001/summary.json) · [M2 几何、预算与短前缀](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md)

对 R1 的线性特征，指定的物理矩阵 $B=[A_1\ A_2]$ 就能与冻结系数直接比较。对指数特征，轨迹访问的是特征闭张成空间 $S$，同一物理规律的指定表示 $W_g$ 还作用于 $S$ 之外。比较测试结果时要分别说清轨迹预测、$S$ 上恢复、完整 $W_g$ 恢复及后者的定量速度。[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)

## 7.4 训练后的 Transformer 如何使用两个状态 · I07

训练任务为 $x_{t+1}=a\tau(Q-I)x_t+a^2Qx_{t-1}$，$d=4$、$\tau=0.4$。每组有 256 个训练、64 个验证、128 个互不重叠的留出系统。恒能量组（T_CONST）取 $a=\alpha=1$，主测试有 1,024 条轨迹。变能量组（T_VAR）交叉取 $a\in\{0.98,0.995,1\}$ 与初始幅度 $\alpha\in\{0.5,1,2\}$，主测试有 9,216 条轨迹。各模态共同按 $a$ 阻尼，其方向演化有别于 R1 的快慢模态分离。[生成器](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

普通模型可读原始状态流（raw）、显式状态对（pair）、或附带状态对、已揭晓标签及能量的输入（prepared）。下表的 raw 指模型输入；7.3 的 raw 指 CKD 的核权重。绑定模型共享四层的参数，从 CKD 公式、其扰动或随机值初始化后均继续训练。两组七个模型各用五个正式种子，共 70 次正式训练和 84 次调参。训练长度为 16、32、64，主指标取 $T=32$ 的末八个预测位置，每步均给真实历史。[模型定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py) · [训练协议与权重](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)

| 无噪留出系统，末八步逐轨迹平均 NMSE | T_CONST | T_VAR |
| --- | ---: | ---: |
| 因果 OLS | $2.34\times10^{-30}$ | $2.39\times10^{-30}$ |
| 核岭回归（KRR） | 0.00297 | 0.01412 |
| 普通 Transformer，raw / pair / prepared | 0.00546 / 0.00624 / 0.00566 | 0.01555 / 0.01612 / 0.01313 |
| 绑定模型，CKD 初始化 / 10% 扰动初始化 / Xavier 初始化 | 0.11180 / 0.11181 / 0.19087 | 0.27063 / 0.27100 / 0.39738 |
| 小型普通 Transformer，prepared | 0.52754 | 0.60698 |

原始状态流保留前一步状态。raw 与 pair 的配对差异区间在两组均跨零。对于固定历史、只读当前状态的预测器，M2 构造了相同 $x_t$、相异 $x_{t-1}$ 且共享能量相同的两个查询。这两个查询的目标不同，可证明这对查询的平均平方向量误差至少为 $1/2$，5,184 个冻结配对核对了该界。普通 raw 网络能读完整历史。要为它分离前一步状态的作用，可以定义并检查只读查询接口；若保持原生连续序列输入，只能比较来自同一系统的合法前缀，差异中也包含历史的变化。[主成绩与配对区间](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/summary.md) · [M2 两滞后配对](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md)

T_VAR 的干预实验覆盖五个模型、每模型五个种子、八个查询位置及五种操作，共 1,000 份记录。在同一 prepared 输入上，置换自核通道 $\lambda_t=\log\kappa_t$，CKD 初始化后训练的绑定模型（tied_exact）平均响应为 0.294036，普通 prepared 网络为 0.004215。响应取相对完整输入预测的平方变化，再按目标能量归一。这个干预区分了两个模型对显式通道的依赖；状态通道仍含有重算能量所需的信息。同一输出在内部怎样计算，仍是待研究问题。[逐种子通道干预](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv) · [指标定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/rebuild_seed_tables.py)

```mermaid
flowchart TD
    X["同一族二阶系统"] --> B["按公式指定两个注意力头"]
    X --> C["在留出系统上测试已训练的网络"]
    B --> D["逐层与 CKD 递推比较"]
    C --> F["与因果 OLS 和核岭回归比较"]
    C --> G["干预能量或已揭晓标签通道"]
    F --> H["自然轨迹上的预测误差"]
    G --> I["同一查询的输出变化"]
```

## 7.5 过程噪声和观测噪声改变了什么 · I05

在 T_CONST 的同一批未见系统上，以干净数据训练的权重已在 $T=32$、末八步接受两类噪声测试。噪声标准差分别取干净训练坐标均方根的 1% 和 5%。过程噪声加入状态递推，对固定真实 $B$、准确可见状态及条件零均值创新，$Bz_t$ 是下一状态的条件均值。观测噪声加入测量，输入的两个滞后均含测量误差；评价时可另取无噪潜态作真值。[噪声设置与目标定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_eval_readme.md)

| 5% 噪声，128 个系统 × 8 个初态方向 | 观测噪声，对干净潜态的 NMSE / 原单位 RMSE | 过程噪声，对条件均值的 NMSE / 原单位 RMSE |
| --- | ---: | ---: |
| 因果 OLS | 0.005367 / 0.028005 | 0.000973 / 0.012106 |
| 同核 KRR | 0.018065 / 0.051149 | 0.008924 / 0.036710 |
| 普通 Transformer，raw（五种子均值） | 0.009144 / 0.036233 | 0.007627 / 0.033786 |
| 已知共享族结构的 Procrustes 回归 | 0.003637 / 0.023038 | 0.000145 / 0.004675 |

若改为预测带噪标签，raw 的原单位 RMSE 在观测噪声和过程噪声中分别为 0.041077、0.038975。表中的差异说明改变噪声进入点或评分目标就会改变误差大小。更长衰减轨迹还有一个独立问题：固定绝对测量噪声下，后续状态可能主要反映噪声，增加前缀能为辨识 $B$ 提供多少独立信息？[噪声条件逐项指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv)

## 7.6 长度外推与评价尺度 · I06

训练时已见 $T=64$，$T=128$ 超出训练位置分布。所有结果都在可见真实历史条件下逐步预测下一状态。普通 raw Transformer 的 T_CONST 末八步逐轨迹 NMSE 从 $T=64$ 的 0.005345 升至 $T=128$ 的 1.148604；这个系统的增广态共享能量沿轨迹守恒。T_VAR 还要考虑分母随阻尼与初始幅度变化。设 $m_i,e_i$ 是轨迹 $i$ 在同一末窗的每坐标均方误差与目标均方能量。[长度对照](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv)

| T_VAR，普通 raw Transformer | $T=32$ | $T=128$ |
| --- | ---: | ---: |
| 逐轨迹平均 NMSE，先算 $m_i/e_i$ 再平均 | 0.015551 | 39.936597 |
| 能量加权 NMSE，$\sum_i m_i/\sum_i e_i$ | 0.011785 | 1.437223 |
| 原单位 pooled MSE，先汇集平方误差 | 0.002108 | 0.161339 |
| 每个种子先开方再平均的原单位 RMSE | 0.045898 | 0.399502 |

按原单位的 pooled MSE 增加约 76.55 倍；逐轨迹平均 NMSE 增加约 2,568 倍。九个 $(a,\alpha)$ 条件的平均 NMSE 均升高，其中 $(0.98,0.5)$ 和 $(0.98,1)$ 两格占测试轨迹的 $2/9$，贡献 $T=128$ 宏 NMSE 总和的 89.06%。这同时说明实际误差增大，以及逐轨迹归一后误差集中于哪些条件。要区分绝对位置、可见历史和物理状态幅度的作用，需要对同一物理尾段逐项改变输入。[逐种子、逐条件原值](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv) · [汇总口径](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/plot_length.py)


<details>
<summary>展开原有完整推导</summary>

早期复现实验、精确算例与四任务对照

| 来源 | 保留的测量或证书 |
| --- | --- |
| 原稿 Fig.1 与 Table 1 | Fig.1 按原三周期重建，六列各 400 个值与归档逐位相同。Table 1 用 $d=4$、$\tau=0.2,0.4,0.7$、各 16 个提示重建；几何与双头差在浮点舍入尺度，原表共 4/15 格逐位相同。原始随机提示未逐条留存。 |
| 六周期的精确对照 | 同一 $x_{t+1}=x_t-x_{t-1}$、$(x_0,x_1)=(2,1)$。仿射核的 raw 周期映射收缩常数为 $359/972$，稳态残差依次为 $(-4/5,4/5,-4/5,4/5,-4/5,4/5)$。齐次线性核为 $(-1,1,-1,1,-1,1)$，source 尾残差趋零。指数核在相异有限相位上提供可插值的成功对照。 |
| Fig.12 与深度网格 | 399 次更新后，持续覆盖轨迹与近共线轨迹的末残差均为浮点零，系数误差分别为 0、0.4871488245。R03 网格含 B1、A5、仿射及共享几何等 614 行；A5 另有 117 个参数组合与 1,225 个坐标的精确证书。B1 历史文件名 source_exp 对应线性核来源校正。 |
| Product v0.2 四任务 | 两个有限温度位置头分别抽取并单位化当前及前一步状态，使用指数乘积核的行归一化。各任务 320 条提示按 192/64/64 划分。$T=32$、末八位，KRR 独立调参；Transformer 按任务所选 Product 深度配平成本。见下表。 |

| 末八位 NMSE | Product CKD | 同核 KRR | 配平成本的 Transformer | 零预测 |
| --- | ---: | ---: | ---: | ---: |
| delayed AR(2) | 0.06818 | 0.00446 | 0.96540 | 1.00000 |
| additive harmonic AR(2) | 0.43188 | 0.23753 | 0.15247 | 0.98987 |
| Volterra interaction | 0.18725 | 0.12564 | 0.48745 | 1.00000 |
| noisy stable VAR(2) | 1.08005 | 1.08559 | 1.07712 | 1.06777 |

四任务配对检验按 Holm 校正，KRR 在三个确定性任务上优于 Product，含噪任务的差异未定。该档案另含 16 个核组合、三种绑定初始化、单线程 CPU 耗时与逐层等价数据。原始精确算例及定义见 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)、[R03｜实验协议与结果](https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a)、[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028)、[R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce)、[R02 B｜Attention 与深度](https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf)。精确论证收录于 [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)，原始材料索引见 [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)。[R03 数据与脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/RESULTS.md) · [Product 冻结结果](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/corrected_benchmark_v3.json)

</details>


## 7.7 从已测结果到下一项区分性检查

| 问题与理论位置 | 已有结果 | 尚待区分的问题 | 备选检查，待作者决定 |
| --- | --- | --- | --- |
| I04 · §5.2、5.4–5.5 双头与分母 | M3 长前缀出现中间算术偏差。 | 误差来自层间放大还是同层求和相消？ | 同固定点、同层，比较原实现、严格过去的覆写实现和高精度递推。 |
| I03 · §5.5、5.7 深度误差 | A5 精确终止与固定层的二项式误差可以并存。 | 真实二阶标签需要多少层？ | 在数值可控的常值与非常值轨迹上，分别测固定 $T$ 的层曲线和固定 $L$ 的长度曲线。 |
| I05 · §3.7 偏差标签、§7.5 双噪声 | 在指定尾窗已有分别针对潜态和条件均值的成绩。 | 偏差和缺乏持续信息各占什么地位？ | 固定绝对噪声，比较单条衰减轨迹与同系统独立重置，分别评分预测与参数。 |
| I06 · §7.6 长度与评价尺度 | T_VAR 原单位误差增大，宏 NMSE 的贡献集中；T_CONST 也退化。 | 历史数和位置编号哪项改变输出？ | 固定同一物理尾段与训练权重，分别改变位置和可见历史。 |
| I01 · §2.2–2.3 有效标签、§3.2 预算 | M1 已有相容与失配对照。 | 接近相容时，实际相位偏差有多大？ | 同核、同轨迹，同时读有效标签的投影距离与固定点的有符号残差。 |
| I02 · §6.2、6.5–6.6 可见空间及速率 | R1 中，单遍与同历史 OLS 的冻结系数差异显著。 | 换成训练族的共同阻尼后，方向覆盖足以恢复什么？ | 保留一个冻结估计，分别查询可见方向与未见方向，记录窗口最弱激励。 |
| I07 · §5.1–5.4 两头构造、§7.4 训练模型 | 短程成绩及自核通道响应已有实测。 | 普通网络怎样用前一状态及其替代线索？ | 在经验证的只读查询接口中固定历史与当前状态，比较换前一状态所得预测差与 $A_2$ 给出的目标差。 |

各项的依赖、读出和选择见 [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

<a id="source-s08"></a>

# S08｜专题 A｜周期相容性与稳态残差

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)。

同一个二阶周期，能否被 raw CKD 长期准确预测，取决于缩放标签 $\kappa_i y_i$ 是否保留了周期特征之间的线性关系。三个相位就能看出差别：同一轨迹用齐次线性核时留下 $9/7$ 的误差，加入常数特征后，各相位的极限误差都为零。本专题从这个相容性问题导出一般有限周期的逐相位残差，并说明哪些结论只适用于重复访问。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) · [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)



## A.1 给定一个周期，要预测什么

取实 Hilbert 特征 $\phi_t$ 与标签 $y_t\in\mathbb R^d$，固定访问顺序，假设从起点起 $\phi_{t+P}=\phi_t$、$y_{t+P}=y_t$，各相位 $\kappa_i=\|\phi_i\|^2>0$。二阶确定性系统的周期输入 $z_t=(x_t,x_{t-1})$ 自然带有同周期标签 $y_t=x_{t+1}$。只在特征层面给定序列时，标签重复是额外条件。

对每个有限前缀先取因果方程的固定点，利用前缀一致性读出 $v_t^*$。零初值 $W_0=0$ 对应原 CKD，其 raw 在线表示为

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_t},\qquad
r_t=y_t-v_t^*,\qquad W_t=W_{t-1}+r_t\phi_t^* .
$$

这里 $\phi_t^*(u)=\langle\phi_t,u\rangle$。观测目标后有 $W_t\phi_t=h_t=\kappa_ty_t$。本专题求各相位**更新前**预测残差的极限 $r_i^\infty=\lim_{k\to\infty}r_{kP+i}$。它与原标签单位相同。约束残差为 $\delta_i^\infty=\kappa_i r_i^\infty$。即使稳态残差全为零，零初始化的第一个预测仍是 $0$，早期可以有误差。

## A.2 用一次线性代数检验缩放目标是否相容

在周期特征张成的子空间 $S_P=\operatorname{span}\{\phi_1,\ldots,\phi_P\}$ 选正交坐标，令 $n=\dim S_P$。把坐标逐行堆成 $\Phi\in\mathbb R^{P\times n}$，把标签逐行堆成 $\mathbf y\in\mathbb R^{P\times d}$。周期 Gram 矩阵为 $\Gamma=\Phi\Phi^\top$，自核矩阵为 $D=\operatorname{diag}(\kappa_1,\ldots,\kappa_P)$，缩放目标为 $\mathbf h=D\mathbf y$。所有共同算子的周期取值组成评价空间

$$
\operatorname{ran}\mathrm{Ev}_P=\{\Phi W^\top: W\in\mathbb R^{d\times n}\}\subseteq\mathbb R^{P\times d}.
$$

取 $Z\in\mathbb R^{P\times k_0}$ 为左零空间 $\mathcal N=\ker\Phi^\top$ 的正交基矩阵，$k_0=P-n$。它的每列 $\xi$ 代表特征间的一条关系 $\sum_i \xi_i\phi_i=0$。以下四种表述等价：

1. 存在 $W_h$ 使 $W_h\phi_i=h_i$ 对所有相位成立。有限维张成上的表示可在 $S_P^\perp$ 上取零延拓。
2. $\mathbf h\in\operatorname{ran}\mathrm{Ev}_P$。
3. $Z^\top\mathbf h=0$。
4. 每条特征关系 $\sum_i \xi_i\phi_i=0$ 都给出同系数的标签关系 $\sum_i \xi_i\kappa_i y_i=0$。

若另有原目标表示 $\mathbf y=\Phi W_g^\top$，可先计算 $U_\kappa=Z^\top D\Phi$，再检验 $U_\kappa W_g^\top=0$。常自核时 $W_h=\kappa W_g$ 自动可用。原目标可实现时，变动自核和秩亏都是失配的必要条件，两者合在一起仍须结合具体标签检验。状态空间线性核 $z_i\in\mathbb R^{2d}$ 有 $P>2d$ 时必然秩亏。实际判据始终是 $\operatorname{rank}\Phi<P$，轨迹也可能提前落在更低维子空间。


<details>
<summary>展开原有完整推导</summary>

CMP-02 ｜特征关系必须被目标关系保留

在所选坐标中，$\mathrm{Ev}_P(W)=\Phi W^\top$。因此评价算子的值域是每个输出列都属于 $\operatorname{col}\Phi$ 的矩阵集合。有限维线性代数给出

$$
\operatorname{col}\Phi=(\ker\Phi^\top)^\perp=\mathcal N^\perp.
$$

故 $\mathbf h$ 可实现，当且仅当它的每一列都与 $\mathcal N$ 正交，即 $Z^\top\mathbf h=0$。由于 $Z$ 的列张成所有特征关系，该条件等价于每个 $\sum_i \xi_i\phi_i=0$ 都导出 $\sum_i \xi_ih_i=0$。代入 $h_i=\kappa_i y_i$ 即得第四条。

若 $\mathbf y=\Phi W_g^\top$，则

$$
Z^\top\mathbf h=Z^\top D\Phi W_g^\top=U_\kappa W_g^\top.
$$

对任意常数 $\bar\kappa$，又有

$$
U_\kappa=Z^\top(D-\bar\kappa I)\Phi,
$$

因为 $Z^\top\Phi=0$。所以判据看的是自核偏差与特征关系、目标方向共同产生的分量，而不只是自核的最大值和最小值。

</details>


## A.3 从周期更新到逐相位残差的闭式

记录一个周期中谁先于谁。令 $J_{ij}=\langle\phi_j,\phi_i\rangle$ 对 $j<i$ 成立，其余置零，$M=D+J$。于是 $\Gamma=D+J+J^\top$。令 $M_{\mathcal N}=Z^\top MZ$，将各相位残差逐行堆为 $\mathbf r^\infty\in\mathbb R^{P\times d}$。

**有限周期的可见稳态。**对任意 HS 初值，一个周期的更新在 $S_P$ 支持的算子分量上严格压缩。在 $S_P^\perp$ 上的初值保持不变，各相位读出不受它影响。若 $k_0>0$，$M_{\mathcal N}$ 可逆，且

$$
\boxed{\displaystyle
\mathbf r^\infty=Z\,M_{\mathcal N}^{-1}Z^\top\mathbf h,\qquad
\boldsymbol\delta^\infty=D\mathbf r^\infty.}
$$

若 $k_0=0$，取 $\mathbf r^\infty=0$。压缩保证每隔一个周期同相位的残差几何收敛。常数取决于该周期。稳态时一轮净更新为零，故残差的每一列都属于 $\mathcal N$。该条件与逐相位的预测方程联立，得到上面的闭式。于是 $r_t\to0\iff Z^\top\mathbf h=0$。失配时至少一个相位持续出错，也可能是不同符号的周期。

循环平移只会给稳态相位重新编号。一般改变访问顺序时，线性相容性保持不变，$J$ 随之改变，各相位残差的幅度可能变化。


<details>
<summary>展开原有完整推导</summary>

CMP-03 ｜投影积严格压缩、稳态闭合与尺度

令 $\nu_i=\phi_i/\sqrt{\kappa_i}$，$P_i=I-\nu_i\nu_i^*$。raw 更新可写成

$$
W_i=W_{i-1}P_i+y_i\phi_i^*.
$$

一个周期后，

$$
W_P=W_0\mathcal P_P+D_{\rm cyc},
\qquad
\mathcal P_P=P_1P_2\cdots P_P,
\qquad
D_{\rm cyc}=\sum_{i=1}^P y_i\phi_i^*P_{i+1}\cdots P_P.
$$

这里 $W$ 是行作用算子，因而按时间顺序在右边乘 $P_1,\ldots,P_P$。若转成列向量检验，乘积顺序反过来：$\mathcal P_P^*=P_P\cdots P_1$。以下压缩证明使用列向量形式，避免混淆。

每个 $P_i$ 保持 $S_P$，并在 $S_P^\perp$ 上等于恒等映射。对任意 $f$，

$$
\lVert P_i f\rVert^2
=\lVert f\rVert^2-\lvert\langle f,\nu_i\rangle\rvert^2.
$$

假设某个单位 $f\in S_P$ 满足 $\lVert \mathcal P_P^*f\rVert=1$。依次作用 $P_1,\ldots,P_P$，每步范数不增。首尾范数相同迫使每步取等。第一步取等说明 $f\perp\nu_1$，因此第一步没有改变 $f$。继续归纳，$f$ 与全部 $\nu_i$ 正交，且始终不变。因为这些向量张成 $S_P$，只能 $f=0$，矛盾。

有限维单位球面紧，因此

$$
\rho=\lVert \mathcal P_P|_{S_P}\rVert
=\lVert \mathcal P_P^*|_{S_P}\rVert<1.
$$

周期仿射映射在 $S_P$ 支持的算子分量上严格压缩，具有唯一不动点。任意初值的该分量以周期数的几何速率收敛。$S_P^\perp$ 分量不被更新，也不被 $\phi_i$ 读出。故每个相位的预测残差有唯一极限，且与初值的不可见分量无关。

现在在周期稳态写 $W_P=W_0$。求和更新得

$$
0=\sum_{i=1}^P r_i^\infty\phi_i^*.
$$

逐输出坐标看，$\mathbf r^\infty$ 的每一列都属于 $\mathcal N$，所以可写 $\mathbf r^\infty=Z\Theta$。

令 $b_i^{(0)}=W_0\phi_i$，并将其堆叠成 $\mathbf b^{(0)}\in\operatorname{ran}\mathrm{Ev}_P$。在相位 $i$ 预测之前，

$$
W_{i-1}\phi_i
=b_i^{(0)}+\sum_{j<i}\langle\phi_j,\phi_i\rangle r_j^\infty.
$$

又 $\kappa_i r_i^\infty=h_i-W_{i-1}\phi_i$，所以

$$
(D+J)\mathbf r^\infty=\mathbf h-\mathbf b^{(0)}.
$$

左乘 $Z^\top$，利用 $Z^\top\mathbf b^{(0)}=0$，得到

$$
M_{\mathcal N}\Theta=Z^\top\mathbf h.
$$

$M_{\mathcal N}$ 的可逆性来自其对称部分。由 $\Gamma=D+J+J^\top$ 及 $\Gamma Z=0$，

$$
M_{\mathcal N}+M_{\mathcal N}^\top
=Z^\top(D+\Gamma)Z
=Z^\top DZ\succ0.
$$

若 $M_{\mathcal N}a=0$，则

$$
0=a^\top M_{\mathcal N}a
=\tfrac12a^\top Z^\top DZa,
$$

严格正定性迫使 $a=0$，故可逆。于是 $\Theta=M_{\mathcal N}^{-1}Z^\top\mathbf h$，代回得到精确公式。

最后，该公式给出

$$
\mathbf r^\infty=0
\iff Z^\top\mathbf h=0
\iff \mathbf h\in\operatorname{ran}\mathrm{Ev}_P.
$$

这将周期稳态预测成功与缩放目标相容性严格连接。全过程用的是更新前预测残差。若换成 $\delta_i^\infty$，须另乘 $D$。

</details>


```mermaid
flowchart TD
P["一周期的投影积"] --> C["可见空间上严格压缩"]
  C --> U["周期稳态首尾相接"]
  U --> N["净更新为零：残差属于左零空间"]
  O["一个周期的访问次序"] --> J["严格下三角 Gram 部分 J"]
  J --> S["按相位展开更新前读出"]
  N --> R["左零空间内的稳态残差（I01）"]
  S --> R
```

## A.4 能给出多大的误差下界

在 $k_0>0$ 时，实际失配距离为 $\varepsilon_{\rm mis}=\operatorname{dist}_F(\mathbf h,\operatorname{ran}\mathrm{Ev}_P)=\|Z^\top\mathbf h\|_F$。$Z$ 的列正交，故上式中的 $M_{\mathcal N}$ 把未被共同算子解释的目标部分换成原标签单位的残差：

$$
\frac{\varepsilon_{\rm mis}}{\sigma_{\max}(M_{\mathcal N})}
\le\|\mathbf r^\infty\|_F\le
\frac{\varepsilon_{\rm mis}}{\sigma_{\min}(M_{\mathcal N})},\qquad
\max_i\|r_i^\infty\|\ge\frac{\varepsilon_{\rm mis}}{\sqrt{P}\,\sigma_{\max}(M_{\mathcal N})}.
$$

这给出**具体实例**的幅度保证。若 $\mathbf y=\Phi W_g^\top$，则 $\varepsilon_{\rm mis}=\|U_\kappa W_g^\top\|_F$。当 $U_\kappa,W_g$ 均非零时，记 $\gamma_g=\|\Pi_{\operatorname{row}(U_\kappa)}W_g^\top\|_F/\|W_g\|_F$ 为目标在失配方向上的比例，则 $\varepsilon_{\rm mis}\ge\sigma_{\min}^{+}(U_\kappa)\gamma_g\|W_g\|_F$。若 $U_\kappa=0$ 或 $W_g=0$，实际失配即为零。反方向，对任意常数 $\bar\kappa$，

$$
\varepsilon_{\rm mis}\le\|\kappa-\bar\kappa\mathbf1\|_\infty\,\|\Phi\|_2\,\|W_g\|_F .
$$

因此，自核偏差小，在其余因子和逆矩阵范数有统一控制时可以保证残差小。下面的实例显示，自核变化幅度本身无法保证残差大。


<details>
<summary>展开原有完整推导</summary>

CMP-04 ｜奇异值界与目标方向

$Z$ 的列正交，故

$$
\lVert\mathbf r^\infty\rVert_F
=\lVert M_{\mathcal N}^{-1}Z^\top\mathbf h\rVert_F.
$$

对 $M_{\mathcal N}^{-1}$ 应用最大、最小奇异值界，即得到双边不等式。再用 $\lVert\mathbf r^\infty\rVert_F\le\sqrt P\max_i\lVert r_i^\infty\rVert$ 得到单相位下界。

当原目标 $\mathbf y=\Phi W_g^\top$ 时，失配量为

$$
\varepsilon_{\mathrm{mis}}=\lVert U_\kappa W_g^\top\rVert_F.
$$

即使 $W_g\ne0$、$U_\kappa\ne0$，$W_g^\top$ 的各列也可能位于 $\ker U_\kappa$，使实际失配为零。因此只知道 $\lVert W_g\rVert$ 不足以给严格正下界。

若 $U_\kappa\ne0$ 且 $W_g\ne0$，可定义

$$
\gamma_g=
\frac{\lVert\Pi_{\operatorname{row}(U_\kappa)}W_g^\top\rVert_F}
{\lVert W_g\rVert_F}.
$$

将每个目标方向正交分解到 $\operatorname{row}(U_\kappa)$ 和 $\ker U_\kappa$，可得

$$
\varepsilon_{\mathrm{mis}}
\ge\sigma_{\min}^{+}(U_\kappa)\gamma_g\lVert W_g\rVert_F.
$$

这条形式保留了目标沿失配方向的分量。$U_\kappa=0$ 或 $W_g=0$ 时，实际失配为零，单独按零失配处理。

上界同样来自 $Z^\top\Phi=0$。对任意 $\bar\kappa$，

$$
\begin{aligned}
\varepsilon_{\mathrm{mis}}
&=\lVert Z^\top(D-\bar\kappa I)\Phi W_g^\top\rVert_F\\
&\le\lVert Z\rVert_2\lVert D-\bar\kappa I\rVert_2\lVert\Phi\rVert_2\lVert W_g\rVert_F\\
&=\lVert\kappa-\bar\kappa\mathbf1\rVert_\infty\lVert\Phi\rVert_2\lVert W_g\rVert_F,
\end{aligned}
$$

其中用了 $Z$ 的列正交与对角矩阵的谱范数公式。结合正文的 $M_{\mathcal N}$ 奇异值界，即得到残差上界。

</details>


## A.5 在两条二阶轨迹上区分换核与换归一化

取标量系统，输入为 $z_t=(x_t,x_{t-1})$，$y_t=x_{t+1}$。轨迹 I 为 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$。轨迹 II 为 $x_{t+1}=x_t-x_{t-1}$、$(x_0,x_1)=(2,1)$。下表保持 raw 读出规则，分别使用齐次线性特征 $z$ 与仿射特征 $(1,z)$。

| 轨迹与特征 | 周期 / 秩 | 缩放目标的判别证据 | raw 稳态预测残差 |
| --- | --- | --- | --- |
| I，齐次线性 | 3 个相位，秩 2 | 三个输入之和为零，缩放目标之和为 $18$ | 各相位 $9/7$ |
| I，仿射 | 3 个相位，秩 3 | 评价矩阵可逆，$W_h=(6,-8,-8)$ | 全部为零 |
| II，仿射 | 6 个相位，秩 3 | $\xi=(-1,1,-1,1,-1,1)^\top$ 满足 $\Phi^\top \xi=0$，$\xi^\top\mathbf h=12$ | $-4/5,+4/5$ 交替 |
| II，齐次线性 | 6 个相位，秩 2 | 正交投影周期的唯一可见起点为 $(10/3,-5/3)$ | $-1,+1$ 交替 |

**三相位的精确反例。**轨迹 I 的三个输入依次为 $a=(2,1),b=(-3,2),c=(1,-3)$，原目标由 $(-1,-1)$ 读出。取线性核后，自核为 $(5,13,10)$，缩放标签为 $(-15,13,20)$。$a+b+c=0$，但标签之和非零。选 $\eta=1/13$ 时每个有限前缀的深度迭代都收敛，固定点残差仍满足 $4r_{3k+2}+10r_{3k+3}=18$。稳态净更新要求三个相位的残差相等，故极限为 $9/7$。深度迭代已把同一前缀的方程求准，留下的是用这个解预测下一状态时的误差。


<details>
<summary>展开原有完整推导</summary>

CMP-01 ｜深度收敛、逐周期恒等式与精确极限

先核对内积：

$$
a^\top b=-4,\qquad a^\top c=-1,\qquad b^\top c=-9.
$$

对任意有限前缀，因果 raw 矩阵的对角按 $5,13,10$ 重复。深度误差矩阵 $I-\mathsf{A}/13$ 下三角，其特征值只来自

$$
\frac8{13},\quad0,\quad\frac3{13}.
$$

谱半径严格小于一，所以每个固定前缀的深度迭代都收敛到其唯一固定点。以下残差分析直接针对这个解。

接着令 $w$ 为一轮周期开始前的行参数，$\rho_i=r_{3m+i}$。raw 时间更新每步加 $\rho_iz_i^\top$。由更新前预测定义依次得到

$$
\begin{aligned}
wa&=-15-5\rho_1,\\
wb&=13+4\rho_1-13\rho_2,\\
wc&=20+\rho_1+9\rho_2-10\rho_3.
\end{aligned}
$$

例如第二式中，在读出 $b$ 前参数已经加了 $\rho_1a^\top$，所以 $13(1-\rho_2)=wb+\rho_1a^\top b=wb-4\rho_1$。第三式同理同时扣除前两次更新。

三式相加，左端为 $w(a+b+c)=0$。$\rho_1$ 的系数抵消，得到

$$
4\rho_2+10\rho_3=18.
$$

于是每个三位置块至少有一个残差的绝对值不小于 $18/(4+10)=9/7$，已经排除了残差趋零。

为取得精确极限，写

$$
P_i=I-\frac{z_iz_i^\top}{\kappa_i}.
$$

列参数的一步映射为 $w_{\mathrm{col,new}}=P_iw_{\mathrm{col,old}}+y_iz_i$。完整周期的线性部分为 $P_3P_2P_1$。在二维中 $P_1,P_2$ 是到两条直线的正交投影，因此

$$
\lVert P_3P_2P_1\rVert
\le\lVert P_2P_1\rVert
=\frac{\lvert a^\top b\rvert}{\lVert a\rVert\lVert b\rVert}
=\frac4{\sqrt{65}}<1.
$$

周期映射是严格仿射压缩，有唯一周期起点，任意初始化的周期起点都收敛到它。每个相位残差因而有极限。

在稳态，一个周期的净参数更新为零：

$$
\rho_1a+\rho_2b+\rho_3c=0.
$$

$a,b$ 线性无关，且 $c=-a-b$，故唯一的特征关系是等系数关系，得到 $\rho_1=\rho_2=\rho_3=\rho$。再代入 $4\rho_2+10\rho_3=18$，得到 $14\rho=18$，即 $\rho=9/7$。三个相位的极限相同，故整个残差序列收敛到 $9/7$。

</details>


**同一仿射核的对照。**在轨迹 I 上加入常数特征后，三相位可插值。在轨迹 II 上同样加入常数特征，自核为 $(6,3,6,6,3,6)$，缩放目标为 $(-6,-6,-6,6,6,6)$，破坏表中所示线性关系。若保持轨迹 II 和仿射特征，改用 source，则 $W_g=(0,1,-1)$ 实现全部原标签。$\sup_i\kappa_i=6$、$\|W_g\|_F^2=2$ 给出 $\sum_t\|r_t^{\rm src}\|^2\le12$。这里有两个独立对照：在同一轨迹上改变特征，检验缩放标签是否可表示。在同一特征上改变来源校正，检验约束目标本身的作用。已有 M1 扫描在 288 个周期、相位与振幅配置中，仿射核的 raw 缩放目标有 96 个相容，source 原标签有 288 个相容。两项计数都按线性相容性判别。[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)


<details>
<summary>展开原有完整推导</summary>

CMP-05 ｜仿射三周期的满秩评价与显式插值

仍取 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，则

$$
\Phi=
\begin{pmatrix}
1&2&1\\
1&-3&2\\
1&1&-3
\end{pmatrix},
\qquad
\det\Phi=21.
$$

原目标的表示为

$$
W_g=(0,-1,-1),
\qquad
\mathbf y=(-3,1,2)^\top.
$$

自核与缩放目标为

$$
\kappa=(6,14,11),
\qquad
\mathbf h=(-18,14,22)^\top.
$$

评价矩阵满秩，因此缩放目标可实现。显式插值行是

$$
W_h=(6,-8,-8).
$$

逐行代入得到 $W_h\phi_1=-18$、$W_h\phi_2=14$、$W_h\phi_3=22$。由第 A.3 节，raw 的三个稳态预测残差都为零。这给出了自核变化而预测成功的显式实例。

在轨迹 I 的仿射核表示里，$W_h\ne W_g$：$W_h$ 表示缩放目标，$W_g$ 表示原目标，raw 读出再除以 $\kappa$。比较算子系数时，应先采用共同的目标和读出。[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) 的 source 算子恢复问题使用这种一致的表示语义。

</details>



<details>
<summary>展开原有完整推导</summary>

CMP-05 ｜显式周期参数见证给出精确交替残差

本例的二阶输入依次为 $(1,2),(-1,1),(-2,-1),(-1,-2),(1,-1),(2,1)$，原标签依次为 $(-1,-2,-1,1,2,1)$。特征在每个输入前加常数 $1$。取一轮开始前的 raw 行参数

$$
W_0^\infty=\left(\frac25,\frac{64}{15},-\frac{44}{15}\right).
$$

按 $v_i=W_{i-1}\phi_i/\kappa_i$、$r_i=y_i-v_i$、$W_i=W_{i-1}+r_i\phi_i^\top$ 逐步计算：

| 相位 | 更新前预测 $v_i$ | 残差 $r_i$ | 更新后 $W_i$ |
| --- | --- | --- | --- |
| 1 | $-1/5$ | $-4/5$ | $(-2/5,\ 52/15,\ -68/15)$ |
| 2 | $-14/5$ | $4/5$ | $(2/5,\ 8/3,\ -56/15)$ |
| 3 | $-1/5$ | $-4/5$ | $(-2/5,\ 64/15,\ -44/15)$ |
| 4 | $1/5$ | $4/5$ | $(2/5,\ 52/15,\ -68/15)$ |
| 5 | $14/5$ | $-4/5$ | $(-2/5,\ 8/3,\ -56/15)$ |
| 6 | $1/5$ | $4/5$ | $(2/5,\ 64/15,\ -44/15)$ |

第六步回到 $W_0^\infty$，所以这是一条精确周期解。六个特征张成整个 $\mathbb R^3$。由 CMP-03 的严格周期压缩，周期起点唯一，任意初始化都趋向该周期。因此，原始 $W_0=0$ 出发的固定点残差也趋向上述交替值。

对同一轨迹使用 source 校正，目标变回 $y_i=W_g\phi_i$，自核满足 $\kappa_i\le6$，且 $\lVert W_g\rVert_F^2=2$。第 3 章的 source 预算给出

$$
\sum_{t\ge1}\frac{\lVert r_t^{\mathrm{src}}\rVert^2}{\kappa_t}\le2,
\qquad
\sum_{t\ge1}\lVert r_t^{\mathrm{src}}\rVert^2\le12,
\qquad
r_t^{\mathrm{src}}\to0.
$$

这就在相同仿射核、相同轨迹上给出了 raw 失败与 source 修复的对照。

</details>


同一六周期若改用齐次线性核，极限残差为 $-1,+1$ 交替。算出表中第四行只需一个二维行参数。仿射版本的 $-4/5,+4/5$ 对应上面的三维行参数。齐次线性核的周期矩阵与逐相位计算见 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)。这些有理数是指定核和轨迹的精确结论。实验安排见 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。

## A.6 指数核为什么改变了有限周期的答案

对 $G=G^\top\succ0$，核 $K_G(z,q)=\exp(z^\top Gq)$ 在任意有限组**两两不同的输入**上有严格正定的 Gram 矩阵。因而评价空间可以插值这些输入上的任意标签，包括 raw 的缩放目标。若周期中有重复输入，还须这些输入对应相同标签。确定性动力学正满足这一条件。重复输入在检验可实现性时可以合并，在计算收敛速度时仍须保留原来的访问次序。


<details>
<summary>展开原有完整推导</summary>

CMP-06 ｜指数特征的严格正定性与周期结论

写 $G=R^\top R$，$R$ 可逆，令 $w_i=Rz_i$。指数核的特征分解为

$$
\phi_G(z)=\bigoplus_{m\ge0}\frac{(Rz)^{\otimes m}}{\sqrt{m!}}.
$$

对任意系数 $a_1,\ldots,a_P$，

$$
\sum_{i,j}a_ia_j e^{w_i^\top w_j}
=\sum_{m\ge0}\frac1{m!}
\left\lVert\sum_i a_i w_i^{\otimes m}\right\rVert^2
\ge0.
$$

若左侧为零，每个非负项都为零，因此对任意多项式 $f$ 都有 $\sum_i a_if(w_i)=0$。由于点两两相异，对每个 $j$ 可以选取

$$
f_j(w)=
\prod_{i\ne j}
\frac{\langle w-w_i,w_j-w_i\rangle}
{\lVert w_j-w_i\rVert^2},
$$

它满足 $f_j(w_j)=1$、$f_j(w_i)=0$（$i\ne j$）。于是 $a_j=0$。因此 Gram 二次型仅在零系数处为零，Gram 矩阵严格正定。

严格正定性说明周期特征线性无关，$\mathcal N=\{0\}$，评价空间覆盖全部有限目标。也可直接用可逆 Gram 矩阵构造插值：每个输出坐标的函数取有限核展开，系数解为 Gram 逆乘该坐标的目标向量，因而有有限范数。

再用 CMP-03，周期稳态 raw 预测残差为零。若周期内不同相位取同一输入，只要该输入各次对应的标签一致，重复约束一致，可以先合并相同输入。结论仍针对实际有限的相异点集。

</details>


有限点集的满秩只解决了这一组约束。点数增多时，插值器范数可能增大，周期压缩率也可逼近 $1$，于是有限上下文仍可能有明显瞬态。对于一般标签，若重复输入有互相冲突的标签，评价矩阵的相同行已足以判定失配。

```mermaid
flowchart TD
K["有限周期与给定核"] --> I["相异输入的 Gram 满秩"]
  I --> X["重复输入标签一致"]
  X --> Z["缩放标签可插值，稳态误差为零"]
  K --> L["低秩评价空间"]
  L --> G["检验目标保留的特征关系"]
  G -->|全部保留| Z
  G -->|存在冲突| E["关系被破坏，留下非零相位误差（I01）"]
```

## A.7 两个不能推广的下界

**包含全部可实现原目标。**若要求对每个实例都有 $(1/P)\sum_i\|r_i^\infty\|^2/\kappa_i\ge c\|W_g\|_{\rm oz}^2$，且常数 $c>0$ 只依赖自核比与 Gram 条件数，轨迹 I 的仿射情形立即反驳：两参数分别为 $7/3,7$，$W_g\ne0$，稳态误差为零。


<details>
<summary>展开原有完整推导</summary>

CMP-07 ｜有限条件数下的零残差反例

取第 A.5 节中轨迹 I 的仿射核实例，即可检验该候选的“所有实例”量词：

$$
\Gamma=
\begin{pmatrix}
6&-3&0\\
-3&14&-8\\
0&-8&11
\end{pmatrix},
\qquad
\operatorname{spec}(\Gamma)=\{3,7,21\}.
$$

它的自核比为 $7/3$，Gram 条件数为 $7$，均有限。原目标表示 $W_g=(0,-1,-1)$ 满足 $\lVert W_g\rVert_{\mathrm{op}}^2=2$，但 $\mathbf r^\infty=0$。候选不等式要求 $0\ge2c(7/3,7)>0$，矛盾。

反例针对的量词是“全部精确可实现实例”，其中包含缩放目标相容的实例。加入实际失配或目标方向条件后，可以使用 CMP-04 的实例级下界。

</details>


**只包含失配实例。**进一步限制到 $Z^\top\mathbf h\ne0$，也不可能找到与实例无关的 $c>0$，使 $\max_i\|r_i^\infty\|\ge c\|\mathbf h\|_\infty$。可构造一族三相位特征，使 $\|\mathbf h\|_\infty=1$，实际失配始终非零却任意接近零。这里 $\|\mathbf h\|_\infty=\max_i\|h_i\|$。该反例是一般特征序列，不要求来自二阶轨迹。


<details>
<summary>展开原有完整推导</summary>

CMP-07 ｜不相容有理族的残差可以任意小

取 $P=3$、$b\in\mathbb Q$、$0<b<1$，

$$
\phi_1=(1,0),\quad
\phi_2=(-1/2,b),\quad
\phi_3=(-1/2,-b),
\qquad W_g=(1,0).
$$

于是

$$
\mathbf y=(1,-1/2,-1/2)^\top,\qquad
\kappa=(1,1/4+b^2,1/4+b^2).
$$

特征左零空间由 $\xi=(1,1,1)^\top$ 张成。计算

$$
\xi^\top\mathbf h=\frac34-b^2,
\qquad
\xi^\top M\xi=\frac34+b^2.
$$

第二个等式可由 $\xi^\top\Gamma \xi=0$ 和 $M+M^\top=D+\Gamma$ 得出。对于一维零空间，CMP-03 的公式不依赖基是否归一化，直接给出

$$
r_i^\infty=\frac{3/4-b^2}{3/4+b^2},
\qquad i=1,2,3.
$$

取有理 $b$ 趋近 $\sqrt3/2$。因 $\sqrt3/2$ 无理，所取有理点始终有 $b^2\ne3/4$，故每个实例都不相容。同时 $r_i^\infty\to0$。在此范围

$$
\lVert\mathbf h\rVert_\infty=1.
$$

因此任何与实例无关的正 $c$ 最终都会被违反。

</details>


第一个反例覆盖有有限 Gram 条件数的相容实例，第二个反例在秩亏、失配的实例内部取极限。保留实际失配距离与有序几何常数的 A.4 双边界，与两个反例均相容。

## A.8 离开周期后还能说什么

若轨迹最终进入一个有限周期，判据应用于尾部：早期数据只决定进入周期时的参数，尾部重复约束决定稳态。一般无限轨迹可能永不重访早期冲突，即使全部历史的缩放目标没有共同表示，尾部残差也可能趋零。


<details>
<summary>展开原有完整推导</summary>

CMP-08 ｜一次早期失配不强迫尾部残差非零

在一般特征序列层面，取 $e=(1,0)$，

$$
\phi_1=2e,\qquad \phi_t=e\ (t\ge2),
\qquad W_g=(1,0).
$$

于是 $y_1=2$、$y_t=1$（$t\ge2$），$\kappa_1=4$、其余自核为 $1$。缩放目标为 $h_1=8$、$h_t=1$（$t\ge2$）。

不存在共同 $W$ 同时插值全部缩放目标：尾部要求 $We=1$，却会使第一位置 $W(2e)=2\ne8$。

从 raw 的 $W_0=0$ 出发，第一步 $r_1=2$，更新后 $W_1=(4,0)$。

第二步 $r_2=1-4=-3$，更新后 $W_2=(1,0)$。

以后所有预测都为 $1$，所以 $r_t=0$ 对 $t\ge3$ 成立。

因此，这个一般特征序列的全局缩放目标不相容，而预测残差从第三步起为零。它给出了特征层面的非周期边界。

</details>


另一方向有一个与访问顺序无关的充分条件。若同一个 HS 算子 $W_h$ 实现整条轨迹的缩放目标，则以 $W_h$ 为参照应用第 3 章的一步勾股恒等式。raw 的约束残差是 $\delta_t=\kappa_t r_t$，因此

$$
\sum_{t\le N}\kappa_t\|r_t\|^2
=\|W_h-W_0\|_{\rm HS}^2-\|W_h-W_N\|_{\rm HS}^2 .
$$

若 $\inf_t\kappa_t>0$，这给出原单位的残差平方可和。度量指数核自核至少为 $1$，此时真正需要检查的是无限多个约束能否共用有限范数表示。每个有限子集可插值不足以直接给出该控制。访问激励在需要计算速度或恢复整个算子时另起作用。

对轨迹 I，还可以选度量线性核 $K_G(z,q)=z^\top G_{1/2}q$，使 $\kappa_t\equiv7$。此时原目标的表示整体乘 $7$ 就实现 raw 的缩放目标。source 直接修改 $c_t$，度量核则改变特征几何。两种办法都可消除这个例子的目标失配。


<details>
<summary>展开原有完整推导</summary>

延伸阅读与证明出处

[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文主要结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [附录 A.2–A.3](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [有限周期相容性证明稿](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory/03_compatibility.md) · [周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal) · [论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb) · [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)

</details>


本专题已把有限周期的 raw 长期误差化为一次相容性检验和一次小矩阵求解，并给出了原单位残差。无限非周期轨迹的必要条件与有限深度瞬态仍需分别处理。回到主线，[03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 说明沿任意轨迹怎样获得预算，[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) 说明怎样为整族二阶动力学构造控制自核的共同度量，[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) 进一步处理有限层输出与前缀固定点的关系。

## 本专题问题定位

| 问题 | 逻辑位置 | 已有结论或证据 | 尚待回答 | 备选方案（待作者决定） |
| --- | --- | --- | --- | --- |
| I01 有效目标与特征 | §A.2 的评价空间与 §A.3 的有序周期方程 | 有限周期可直接检验 $Z^\top\mathbf h=0$。闭式给出各相位极限，已有 288 个配置的相容性扫描 | 在非周期轨迹上，哪些尾部条件可取代重复访问？ | 保留 §A.8 的一次早期失配反例，先比较最终周期与永不重访两种情况。 |
| I03 有限深度 | §A.5 先求精确固定点，再考察随周期数的极限 | 三相位 raw 的深度求解收敛，长期预测残差仍为 $9/7$ | 给定实际深度，瞬态与目标失配各占多少？ | 在相同前缀分别用精确三角解和有限层输出计分。 |


---

<a id="source-s09"></a>

# S09｜专题 B｜实例与反例详算

原始来源：[打开来源](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · 主线：[02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)、[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43)、[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)、[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) · 协议与结果：[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)

这些实例分别检验二阶 CKD 分析中的三步推理。输入特征给出的约束能否表示真实标签？指定的 Attention 层要多深才能达到固定点？冻结已经获得的算子后，预测误差小能否延伸到其他输入方向？每个实例都给定轨迹、特征、更新规则和读出。

一般结果见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)、[03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 与 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。各条轨迹均按更新前读出评分，实验协议见 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。



## B.1 统一记号与实例之间的关系

未另写时，$z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$、$W_0=0$。两种在线表达为

$$
\text{raw: }v_t^*=\frac{W_{t-1}\phi_t}{\kappa_t},\quad
r_t=y_t-v_t^*,\quad W_t=W_{t-1}+r_t\phi_t^*;
$$

$$
\text{source: }v_t^*=W_{t-1}\phi_t,\quad
r_t=y_t-v_t^*,\quad W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*.
$$

$r_t$ 一律在**更新前**计算。两种规则都是正交投影，当前约束目标分别为 $\kappa_ty_t$ 与 $y_t$；更新后恒等式分别是 $W_t\phi_t=\kappa_ty_t$、$W_t\phi_t=y_t$。预测一致性由更新前残差判断。

$T$ 是末位预测位置，$L$ 是总深度，$\ell$ 是层索引，$N$ 是已经揭晓标签的更新数。$\eta$ 是深度求解步长；下列在线递推均采用完整增益 $\omega_t=1$。仅在 source 物理目标可实现时写 $E_t=W_g-W_t$，其中 $y_t=W_g\phi_t$。raw 的有效标签为 $h_t=\kappa_t y_t$，若相容则用 $W_h$ 表示该目标。Fig12 的 $\lambda$ 是范数极限，预算缺口 $\Delta$ 是平方 HS 误差极限。

```mermaid
flowchart TD
    A["轨迹与原标签 y"] --> B["特征与自核 κ"]
    B --> C["I01 raw 约束 κy"]
    B --> D["source 约束 y"]
    C --> E["更新前预测残差"]
    D --> E
    D --> F["I02 指定算子误差"]
    G["前缀 T 与总深度 L"] --> H["I03 有限层到固定点误差"]
    H --> I["I04 同层浮点与精确结果比较"]
```

这些量固定以后，同一数字才有确定的理论意义。例如 $9/7$ 属于三周期线性 raw 预测残差，$\lambda$ 属于另一条 source AR(2) 轨迹的算子范数极限，$\Delta$ 则记录平方 HS 误差。后面的每组对照都保持所比较对象的定义一致。

## B.2 同一三周期中的目标失配与特征扩展

考虑 $x_{t+1}=-x_t-x_{t-1}$、$(x_0,x_1)=(1,2)$，取 $z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$。我们先在齐次线性特征上运行 raw，再在同一轨迹上加入常数特征。二者都从 $W_0=0$ 开始，记录更新前残差。

**齐次线性特征的结论。** $\phi(z)=z$、$K(z,q)=z^\top q$ 时，一个周期的三个输入之和为零，缩放标签之和却为 $18$。相容性条件因此失败，raw 残差趋于 $9/7$。固定前缀在 $\eta=1/13$ 下的层迭代收敛到该固定点。对应实例：CASE-LIN3。

**增加常数特征后的结论。** $\phi(z)=(1,z)$、$K(z,q)=1+z^\top q$ 时，三个评价行满秩，缩放标签可以由 $W_h=(6,-8,-8)$ 实现；真实原标签对应 $W_g=(0,-1,-1)$。raw 的周期稳态更新前残差为 $(0,0,0)$，自核仍随相位变化。对应实例：CASE-AFF3。

```mermaid
flowchart TD
    A["同一三周期轨迹"] --> B["二维线性特征"]
    A --> C["加入常数的三维特征"]
    B --> D["缩放标签超出评价值域"]
    C --> E["评价矩阵满行秩"]
    D --> F["raw 残差趋于 9/7"]
    E --> G["raw 周期稳态残差为零"]
```

计算思路是写出周期评价矩阵和缩放标签，检查它们的线性关系，再用周期投影的收缩确定极限。这组对照说明自核变化的影响要通过目标可实现性判定。[论文 Proposition 2 与附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)、[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028)。


<details>
<summary>展开原有完整推导</summary>

三周期轨迹与 $9/7$ 的精确计算

$A_1=A_2=-1$，$W_0=0$；$K(z,q)=z^\top q$，$\phi=z\in\mathbb R^2$，无 row-normalization。一个周期为

$$
z=((2,1),(-3,2),(1,-3)),\quad y=(-3,1,2),
$$

$$
\kappa=(5,13,10),\quad h=D_\kappa y=(-15,13,20),\quad W_g=(-1,-1).
$$

残差为 $r_t=y_t-W_{t-1}z_t/\kappa_t$，按标量绝对值记录。固定前缀的深度步长为 $\eta=1/13$；每个固定 $T$ 随 $\ell\to\infty$ 收敛。Fig.1 给出前 400 个固定点预测位置。

三个输入满足 $z_1+z_2+z_3=0$，而 $h_1+h_2+h_3=18$。因此缩放标签离开特征评价值域。Gram 矩阵为

$$
G=\begin{pmatrix}5&-4&-1\\-4&13&-9\\-1&-9&10\end{pmatrix}.
$$

对固定前缀，层误差矩阵 $I-\mathsf A/13$ 的对角依次为 $8/13,0,3/13$，故谱半径小于 $1$。这给出每个固定 $T$ 的深度收敛。

令 $w$ 为一个周期开始前的参数列，$\rho_i=r_{3m+i}$，并记 $a=z_1,b=z_2,c=z_3$。将三次 raw 更新逐项展开：

$$
w^\top a=-15-5\rho_1,\qquad
w^\top b=13+4\rho_1-13\rho_2,\qquad
w^\top c=20+\rho_1+9\rho_2-10\rho_3.
$$

由 $a+b+c=0$ 相加得到 $4\rho_2+10\rho_3=18$，从而每个三位置块至少有一个残差的绝对值不小于 $9/7$。

再令 $P_i=I-z_iz_i^\top/\kappa_i$。一个周期的参数列映射线性部分为 $P_3P_2P_1$，其范数满足

$$
\|P_3P_2P_1\|_2\le\|P_2P_1\|_2
=\frac{|z_2^\top z_1|}{\sqrt{\kappa_2\kappa_1}}
=\frac4{\sqrt{65}}<1.
$$

因此周期映射有唯一全局吸引的不动点。在周期稳态，净更新 $\sum_{i=1}^3r_iz_i=0$。输入之间唯一的线性关系由 $(1,1,1)$ 张成，所以 $r_1=r_2=r_3=\rho$。把周期三步写成 $h=\Phi_PW_{\rm start}^{\top}+(D+J)r$，其中 $D=\operatorname{diag}G$、$J$ 为 $G$ 的严格下三角部分，左乘 $(1,1,1)$ 得

$$
4r_{3m+2}+10r_{3m+3}=18,\qquad 14\rho=18,\qquad \rho=\frac97.
$$

周期映射为仿射压缩，周期初态行向量为 $(-310/49,-430/49)$。source 控制保留同一线性核、把约束目标恢复为 $y$；CASE-G-METRIC 则改变几何。这里的失败条件由具体低秩特征与缩放标签共同给出。

参见 [论文 Proposition 2 与附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)；[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) `T3/results.json` 的 `A_9_7_linear`。

</details>



<details>
<summary>展开原有完整推导</summary>

满秩计算、插值行与参数含义

$A_1=A_2=-1$，$(x_0,x_1)=(1,2)$，$W_0=0$；$\phi(z)=(1,z^{[1]},z^{[2]})\in\mathbb R^3$，无 row-normalization。目标 $y=(-3,1,2)$，自核 $\kappa=(6,14,11)$，raw 约束为 $h=(-18,14,22)$；真实目标的表示为 $W_g=(0,-1,-1)$。

评价矩阵与行列式为

$$
\Phi_P=\begin{pmatrix}1&2&1\\1&-3&2\\1&1&-3\end{pmatrix},\qquad
\det\Phi_P=21\ne0.
$$

故 $\operatorname{rank}\Phi_P=3=P$。直接代入 $W_h=(6,-8,-8)$ 得

$$
\Phi_PW_h^{\top}=(-18,14,22)^\top=h.
$$

raw 的预测器用当前 $\kappa_t$ 除回，所以得到零预测残差；其参数对应缩放目标，真实 $W_g$ 对应原目标。结论对象是 **3 相周期稳态的更新前残差**，有限前缀层数另行研究。

三周期插值证书（CE-02）见 [R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028)。

</details>


## B.3 同核六周期中的 source 目标校正

考虑 $x_{t+1}=x_t-x_{t-1}$、$(x_0,x_1)=(2,1)$，采用 affine 特征 $\phi=(1,z)$ 与同一核 $K(z,q)=1+z^\top q$。raw 和 source 共用轨迹、标签、核与零初值，分别把当前约束设为 $\kappa_ty_t$ 和 $y_t$。

**结论。** raw 的六相稳态残差为 $(-4/5,4/5,-4/5,4/5,-4/5,4/5)$；source 的更新前残差趋零，加权预算为 $2$。raw 的六步有理矩阵严格收缩，因此周期极限由一个可精确检查的不动点决定。有限层检查另比较层输出与固定点、固定点与下一标签。对应实例：CASE-AFF6。

```mermaid
flowchart TD
    A["六周期与同一 affine 核"] --> B["raw 目标 κy"]
    A --> C["source 目标 y"]
    B --> D["六步仿射压缩"]
    D --> E["交替稳态残差 ±4/5"]
    C --> F["原目标有限范数可实现"]
    F --> G["source 残差趋零"]
```

显式合成六次更新，求解周期不动点并逐相代回。source 一侧由精确目标及 $\kappa_t\le6$ 的预算定理获得预测收敛。[R03 同核脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/matched_affine_counterexample.py)、[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028)。


<details>
<summary>展开原有完整推导</summary>

完整轨迹、六步有理矩阵与残差证书

$A_1=1,A_2=-1$，$W_0=0$；$K(z,q)=1+z^\top q$，$\phi=(1,z)$，raw/source 均无 row-normalization。周期数据为

$$
z=((1,2),(-1,1),(-2,-1),(-1,-2),(1,-1),(2,1)),
$$

$$
y=(-1,-2,-1,1,2,1),\quad \kappa=(6,3,6,6,3,6),
$$

$$
W_g=(0,1,-1),\qquad h=(-6,-6,-6,6,6,6).
$$

source 约束目标为原 $y$。两者记录更新前标量残差；source 预算使用 $\sum r_t^2/\kappa_t$。在线计算共更新 $N=600$ 次；有限层网格另取 raw $\eta=.25$、source $\eta=1$，包含 $T=24,\ell\le512$。

记 $w_n$ 为每个周期开始前参数行的转置。由六次 raw 更新得到 $w_{n+1}=Mw_n+c$，精确矩阵为

$$
M=\begin{pmatrix}
-1399/11664&1151/11664&31/2916\\
31/2916&-359/2916&41/729\\
1151/11664&1721/11664&-359/2916
\end{pmatrix},\qquad
c=\begin{pmatrix}113/1944\\2407/486\\-7705/1944\end{pmatrix}.
$$

逐行或逐列求绝对值和得

$$
\lVert M\rVert_\infty=\lVert M\rVert_1=\frac{359}{972}<1,\qquad
(I-M)\begin{pmatrix}2/5\\64/15\\-44/15\end{pmatrix}=c.
$$

唯一周期初态因此为 $(2/5,64/15,-44/15)$。按上述六个输入代入，残差精确等于

$$
(-4/5,4/5,-4/5,4/5,-4/5,4/5).
$$

仿射特征矩阵的秩为 3，周期为 6。严格收缩把有限矩阵证书连接到渐近周期；600 步浮点轨迹提供附加一致性。深度误差趋零时，真实预测误差趋向该前缀的固定点残差。

参见 [R03 脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/ffa002bc843b2b69de609da060483c0996adb3a9/experiments/round-03/matched_affine_counterexample.py)；[R03｜实验协议与结果](https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a) `R03/D_experiments/outputs/affine_counterexample.{csv,json}`；[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) `B_pm4_5_affine`。

</details>



<details>
<summary>展开原有完整推导</summary>

CASE-AFF6-LIN · 同轨迹的 homogeneous-linear 变体

只去掉常数特征、保留六周期轨迹，得到 $\kappa=(5,2,5,5,2,5)$。合成六次有理数更新，得到参数列的周期映射

$$
w_{n+1}=Mw_n+c,\qquad
M=\frac1{625}\begin{pmatrix}2&-1\\-4&2\end{pmatrix},\qquad
c=(I-M)\begin{pmatrix}10/3\\-5/3\end{pmatrix}.
$$

$\lVert M\rVert_\infty=6/625<1$，故周期初态唯一且全局吸引。把 $(10/3,-5/3)$ 逐相代回，精确得到更新前预测残差 $(-1,1,-1,1,-1,1)$。六周期的齐次线性核与仿射核因此分别给出 $\pm1$ 与 $\pm4/5$。

见[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) `B_prime_pm4_5_linear`。

</details>


## B.4 指数核的有限周期成功控制

设两两相异的点 $z^{(1)},\ldots,z^{(P)}$ 从开始就按固定顺序重复，标签也具有同一周期。采用 $K_G(z,q)=\exp(z^\top Gq)$、$G\succ0$，运行 raw，$W_0=0$。严格正定的有限 Gram 阵可实现任意周期缩放标签 $h_i=K_G(z^{(i)},z^{(i)})y_i$。

**结论。** 周期投影的更新前残差趋于零稳态。对 $P=3,5$ 的数值检查得到 $10^{-16}$ 量级残差；这是对一般有限周期可实现性论证的数值核对。这里假设一般周期特征输入。要用于具体二阶动力学或有限层网络，还须分别核对状态拼接与深度条件。对应实例：CASE-EXP-PER。

```mermaid
flowchart TD
    A["相异有限周期点"] --> B["指数核 Gram 严格正定"]
    C["同周期缩放标签 h"] --> D["核展开精确插值"]
    B --> D
    D --> E["周期投影相容"]
    E --> F["稳态更新前残差为零"]
```

证明先用不同指数函数的线性无关性得到 Gram 可逆，再构造插值算子，最后应用周期投影收敛。重复点按相异点合并时，标签须保持一致。[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028)（CK-05）与 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2) 给出一般周期框架。


<details>
<summary>展开原有完整推导</summary>

Gram 可逆性、插值与检查范围

$W_0=0$，目标 $y_t=W_g\phi_t$，无额外 row-normalization。残差为 $y_t-W_{t-1}\phi_t/\kappa_t$。严格正定性可以直接核对。若 $\sum_i c_i\phi(z^{(i)})=0$，对任意 $q$ 取内积便有 $\sum_i c_i e^{z^{(i)\top}Gq}=0$。选取一个方向 $z$，避开有限个超平面，使 $\lambda_i=z^{(i)\top}Gz$ 两两相异；令 $q=sz$，在 $s=0$ 对 $s$ 连续求导 $0,\ldots,P-1$ 次，得到 Vandermonde 系统 $\sum_i c_i\lambda_i^k=0$。其行列式非零，所以所有 $c_i=0$。这证明特征线性无关，也就证明有限 Gram 阵 $G_P$ 严格正定且可逆。

给定 $h=D_\kappa y$，取核展开系数 $b=G_P^{-1}h$ 即得到逐点插值。评价矩阵满行秩，再结合周期投影结论，得到周期稳态零残差。

CK-05 核对 $P=3,5$ 的浮点满秩与零残差。误差对象为有限周期残差向量的坐标最大值等；本例取一般周期特征输入，未指定统一 AR(2) 系数或有限网络深度。非周期情形另行分析。含重复点时先按相异点合并并核对标签一致性，特征秩按合并后的评价矩阵计算。

参见 [R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) `T3/results.json` CK-05、`proof.md`、`limitations.md`；[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)；非周期扩展见[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。

</details>


## B.5 共享二阶几何中的统一预算与尺度

固定 $|\tau|<1$、$Q\in O(d)$，取 $A_2=Q$、$A_1=\tau(Q-I)$。共享度量 $G_\tau$ 使伴随状态的能量恒定。采用度量指数核与 source 后，单位能量轨迹的自核恒为 $e$，目标的一次块表示具有 $Q$ 无关的平方 HS 范数 $d/(1-\tau^2)$。

**结论。** 单位能量协议的残差平方和至多 $ed/(1-\tau^2)$。精确 prepared tokens、source-only 指数头和 $\eta=1$ 把每个前缀 $T$ 的固定点在深度 $T$ 实现，网络族参数只依赖 $d,\tau$；推论 2 采用固定 $0<|\tau|<1$。原尺度输入的指数自核为 $e^{s_\tau^2}$，尺度还原后的输出预算相应变化。对应实例：CASE-SHARED。

Fig.1 的 metric 曲线是同一几何的线性核控制：$d=1,\tau=1/2,Q=-1$、$(x_0,x_1)=(1,2)$，使用 $z^\top G_{1/2}q$ 与 raw。其自核恒为 $7$，缩放目标为 $7y$，由原坐标行 $(-7,-7)$ 实现。对应实例：CASE-G-METRIC。

```mermaid
flowchart TD
    A["共享伴随几何"] --> B["轨道能量 sτ² 恒定"]
    B --> C["原尺度指数自核 exp sτ²"]
    B --> D["单位能量指数自核 e"]
    A --> E["目标表示范数独立于 Q"]
    D --> F["统一 source 预测预算"]
    E --> F
    B --> G["三周期线性度量 自核 7"]
```

完整计算只需对 $BG_\tau^{-1}B^\top$ 展开并取迹；同一计算同时给出原尺度、单位能量和输出还原的对应关系。[论文共享几何](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)、[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43)、[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。


<details>
<summary>展开原有完整推导</summary>

几何、表示范数与两个尺度的计算

$z_1\ne0$，$s_\tau^2=z_1^\top G_\tau z_1$，

$$
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\qquad
C^\top G_\tau C=G_\tau.
$$

核 $K_G(z,q)=e^{z^\top G_\tau q}$。取 $R^\top R=G_\tau$、$B=[\tau(Q-I)\ Q]$，指数特征的一次块投影记为 $\pi_1$，则 $W_g=BR^{-1}\pi_1$。由 $A_1=\tau(Q-I)$，有

$$
G_\tau^{-1}=\frac1{1-\tau^2}
\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix},
$$

$$
BG_\tau^{-1}B^\top
=\frac{A_1A_1^\top+I-\tau(A_1Q^\top+QA_1^\top)}{1-\tau^2}
=\frac{I}{1-\tau^2},
$$

因为 $A_1A_1^\top=\tau^2(2I-Q-Q^\top)$、$A_1Q^\top+QA_1^\top=\tau(2I-Q-Q^\top)$。取迹得 $\lVert W_g\rVert_{\rm HS}^2=d/(1-\tau^2)$。

| 运行尺度 | 目标与自核 | 残差平方和上界 |
| --- | --- | --- |
| 先除以 $s_\tau$ 的单位能量输入 | $\bar x_{t+1}$；$\kappa=e$ | $ed/(1-\tau^2)$ |
| 原尺度输入与其指数核 | $x_{t+1}$；$\kappa=e^{s_\tau^2}$ | $e^{s_\tau^2}d/(1-\tau^2)$ |

两种尺度对应不同的指数核矩阵。若运行单位能量协议后把预测乘回 $s_\tau$，输出残差平方和界相应乘 $s_\tau^2$。

推论 2 使用 exact tokens、source-only 指数头、$\eta=1$，每个 $T$ 使用深度 $T$；row-softmax 另列为有限层变体。推论 2 的范围为固定 $0<|\tau|<1$，几何分类本身允许 $\tau=0$。$Q=I$ 或 $\tau=0$ 时第一 lag 系数为零；展示两 lag 同时作用时需选非退化参数。

论文表 1 在 $d=4$、三个 $\tau$、每个 **16 个** $Q$/初态上核对恒等式。该表承担构造核验；高维预测性能、训练识别 $Q$ 与算子恢复由各自协议回答。

参见 [论文共享几何与协议](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；[R02 B｜Attention 与深度](https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf)；[参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7) `R02/C_budget_scale/`；[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。

</details>



<details>
<summary>展开原有完整推导</summary>

线性 metric 与两种指数尺度的区别

实际使用特征 $Rz$、$R^\top R=G_{1/2}$，输入保留原能量。三个状态对 的 $z^\top G_{1/2}z$ 都等于 **7**，故周期约束 $Wz=7y$ 可由原坐标行 $(-7,-7)$ 实现。

曲线采用线性 metric 自核 **7**。若在原能量上改用指数核，自核为 $e^7$；若先归一化至单位能量再用指数核，自核为 $e$。后两者属于 CASE-SHARED 的尺度协议。

参见 [论文共享几何与协议](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)；[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)；[R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) CK-14。

</details>


## B.6 常值轨迹上的精确深度公式

在共享族中取 $d=1,Q=1,A_1=0,A_2=1$、$x_0=x_1=\alpha=[2(1+\tau)]^{-1/2}$，其中 $|\tau|<1$。source-only 指数核得到全 $1$ 下三角矩阵 $\mathsf A_{\rm src}$；固定前缀使用步长 $1$ 和零预测初值。

**结论。** 对 $2\le t\le T$、$\ell\ge1$，

$$
[V^{(\ell)}-V^*]_t=(-1)^{\ell+1}\alpha\binom{t-2}{\ell}.
$$

因此，对任意固定 $\ell\ge1$，按第 1 章明确的末位读出预测下一状态，有 $v_T^*=y_T=\alpha$（$T\ge2$），从而

$$
|v_T^{(\ell)}-y_T|=|\alpha|\binom{T-2}{\ell}.
$$

固定 $\ell\ge1$ 并让 $T\to\infty$，这项误差按次数 $\ell$ 增长；$\ell=0$ 时误差恒为 $|\alpha|$。这一固定深度预测边界针对本节的权重、步长、初值与末位读出。

零预测初值下，此例在 $T-1$ 层首次全前缀精确。任意初误差的一般 source 界为 $T$ 层。M3 在同一递推的单位幅值版本（$\alpha=1$）上对照精确整数：$T=64$、$\ell=31$ 时，最大坐标算术偏差 FP64 为 161，FP32 为 70,731,275,823；第 63 层两条 token 路径的末位均回到 1。该数值检验与下面的全层公式分别记录。对应实例为 CASE-A5 与 CASE-A5-ALIGN。[M3 逐层数值结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

```mermaid
flowchart TD
    A["常值轨迹与 source"] --> B["来源权重在下三角均为 1"]
    B --> C["严格下三角幂的路径计数"]
    C --> D["二项式坐标误差"]
    D --> E["固定 ℓ 的真实端点误差不趋零"]
    D --> F["本族 T 减 1 层终止"]
    G["第 1 章末位读出定义"] --> E
    H["其他标签对齐"] --> I["D1 与 D2 语义另行限定"]
```

先逐行相减求出 $V^*$，再对严格下三角矩阵 $N=\mathsf A_{\rm src}-I$ 的幂计数，最后用二项式求和得到公式。[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)、[R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) §8–9。


<details>
<summary>展开原有完整推导</summary>

从全 1 下三角矩阵到二项式公式

$|\tau|<1$，度量指数核的 source-corrected 分数全为零，$(\mathsf A_{\rm src})_{ts}=\mathbf1_{s\le t}$；$\eta=1$，$V^{(0)}=0$。真实下一状态恒为 $\alpha$，三角右端使用 $\widehat y_s=\alpha$（$s<T$），$\widehat y_T$ 未使用。对象是 $V^{(\ell)}-V^*$ 的坐标或最大范数。

固定点方程 $\mathsf A_{\rm src}V^*=(\mathsf A_{\rm src}-I)\widehat y$ 逐行相减给出

$$
V^*=\alpha(0,1,\ldots,1)^\top,\qquad
v_t^*=\widehat y_{t-1}\quad(t\ge2).
$$

写 $\mathsf A_{\rm src}=I+N$，其中 $N_{ij}=\mathbf1_{i>j}$。层误差满足

$$
V^{(\ell)}-V^*=(-N)^\ell(-V^*).
$$

严格递增中间索引的计数给出

$$
(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}\quad(i-j\ge\ell),
$$

其余位置为零。对 $j=2,\ldots,t-\ell$ 求和并用曲棍球棒恒等式，得到

$$
[V^{(\ell)}-V^*]_t
=(-1)^{\ell+1}\alpha\sum_{j=2}^{t-\ell}\binom{t-j-1}{\ell-1}
=(-1)^{\ell+1}\alpha\binom{t-2}{\ell}.
$$

公式适用于 $T\ge2,\ell\ge1,2\le t\le T$，约定越界二项式为零。取 $T=\ell+2$ 得末位有符号误差 $(-1)^{\ell+1}\alpha$、绝对误差 $\alpha$；取 $\ell=T-1$ 则全向量为零。适用条件是常值轨迹、全 1 下三角矩阵、零初值与步长 1。

完整证明见[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)；参见 [R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) `T1C/proof.md` §8–9、`ERRATA.md`；[R03｜实验协议与结果](https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a) `R03/D_experiments/outputs/a5_exact_check.csv`。

</details>



<details>
<summary>展开原有完整推导</summary>

CASE-A5-ALIGN｜不同读出所比较的位置

本节固定 $y_T=x_{T+1}=\alpha$，比较末位输出 $v_T^{(\ell)}$。另两项读出只考察是否已达到三角系统固定点。

D1 表示全向量固定点精确终止，D2 为前 $T-1$ 位与固定点相等。$T=6,\ell=4$ 时

$$
V^{(4)}-V^*=(0,0,0,0,0,-\alpha),
$$

所以 D2 成立而 D1 失败。固定点实际读出为 $v_t^*=\widehat y_{t-1}$；更换标签对齐后，末位也可能对应已观察标签。常值轨迹无法区分这些语义，更广的读出解释仍是条件性命题。引用时保留“与固定点相等”的定义，本节的真实下一状态读出固定在末位。

</details>


## B.7 满秩 AR(2) 上的预测收敛与参数平台

考虑 $x_{t+1}=\frac65x_t-\frac15x_{t-1}$、$(x_0,x_1)=(3/10,1)$，采用 source 线性核、完整在线增益 $\omega_t=1$ 与 $W_0=0$。线性特征下真实参数行是 $W_g=B=(6/5,-1/5)$；记录更新前残差 $r_t$ 与行误差 $E_t=W_g-W_t$。

**结论。** 前两条输入已经张满 $\mathbb R^2$。随着轨迹接近常数，$r_t\to0$，同时 $\|E_t\|_2\downarrow\lambda\approx0.4871488244649378679$。解析推导给出 $\lambda>364/(545\sqrt2)$、余弦乘积和误差不超过 $11.4\,25^{-t}$ 的可计算夹逼。完整归纳见第 6 章。对应实例：CASE-GAP12。

```mermaid
flowchart TD
    A["前两输入满秩"] --> B["真实参数唯一确定"]
    C["后续方向快速趋于共线"] --> D["投影损失可求和"]
    D --> E["算子误差保留正极限 λ"]
    F["有界自核与精确目标"] --> G["更新前残差趋零"]
    B --> H["数据条件与算法条件的比较"]
    E --> H
    G --> H
```

本例的证明依次计算轨迹闭式、初始秩、误差坐标和相邻方向转角。数值曲线与解析夹逼共享同一范数定义。[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)、[R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce)、[公开诊断](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/residual_operator_summary.json)。


<details>
<summary>展开原有完整推导</summary>

轨迹、满秩与预算的精确计算

闭式为 $x_t=47/40-(7/8)5^{-t}$，$W_0=0$。核 $K(z,q)=z^\top q$，$\phi=z\in\mathbb R^2$，source-only，无 row-normalization。真实参数行是 $W_g=B=(6/5,-1/5)$，$r_t=y_t-W_{t-1}z_t$，$E_t=W_g-W_t\in\mathbb R^{1\times2}$。

$$
z_1=(1,3/10),\quad z_2=(57/50,1),\quad
\det[z_1\ z_2]=1-\frac3{10}\frac{57}{50}=\frac{329}{500}\ne0.
$$

所有状态对的张成为 $\mathbb R^2$。本例仅有一个输出，行向量的欧氏范数、谱范数与 Frobenius 范数相同。令 $\nu_t=z_t/\sqrt{\kappa_t}$，则

$$
E_t=E_{t-1}(I-\nu_t\nu_t^\top),\qquad
\sum_{s=1}^t\frac{r_s^2}{\kappa_s}
=\frac{37}{25}-\lVert E_t\rVert_2^2.
$$

原始系数诊断取 $T=400$，另有 120 步高精度记录。末期观测的累计加权残差约为 1.242686，与正的算子误差满足同一能量恒等式。R1 同快照的 32 次重放将此锚点的误差从 0.487149 降至 0.022693（早期两方向交替），或降至 0.390121（同样样本分块）。若改用末期两方向交替，误差仍约为 0.487149。[R1 恢复与重放结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)

设 $w=(1,-1)^\top/\sqrt2$，极限为

$$
E_t\longrightarrow\lambda w^\top,\qquad
W_t\longrightarrow(0.8555337627738,0.1444662372262).
$$

该极限是 $1\times2$ 行向量，$\lambda$ 是范数；预算中的极限扣除项为 $\lambda^2$。

参见 [公开诊断](https://github.com/AlexenderSokolov/two-lag-ckd-experiments/blob/dc72523e19b0a85f292e5c43cf2267b76b0d5bd8/results/residual_operator_summary.json)；[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。

</details>



<details>
<summary>展开原有完整推导</summary>

首步坐标、余弦乘积与严格夹逼

取 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，写 $z_t=\alpha_tv+\beta_tw$，$\nu_t=k_tv+s_tw$，$E_t=A_tv^\top+B_tw^\top$。投影代数给出

$$
A_t=s_t^2A_{t-1}-k_ts_tB_{t-1},\qquad
B_t=k_t^2B_{t-1}-k_ts_tA_{t-1}.
$$

其中 $A_0=1/\sqrt2$、$B_0=7/(5\sqrt2)$，首步

$$
k_1^2=\frac{169}{218},\quad k_1s_1=\frac{91}{218},\quad s_1^2=\frac{49}{218},
$$

$$
A_1=-\frac{196}{545\sqrt2},\qquad
B_1=\frac{364}{545\sqrt2},\qquad
\lVert E_1\rVert_2=\frac{28\sqrt{109}}{545}.
$$

归纳利用 $s_t/s_{t-1}<1/5$ 与 $k_tk_{t-1}\ge169/218>1/5$，得到 $A_t<0$、$B_t\ge B_1$；进一步得到 $B_t\uparrow\lambda$、$A_t\to0$。方向角 $\vartheta_t=\operatorname{atan2}(\beta_t,\alpha_t)$ 递减至零。二维投影给

$$
\lVert E_t\rVert_2=\lVert E_1\rVert_2
\prod_{s=1}^{t-1}\left|\cos(\vartheta_{s+1}-\vartheta_s)\right|.
$$

转角平方和有限，乘积保留正值。坐标界 $|A_t|\le(7\sqrt{37}/65)5^{-(t-1)}$ 又给出

$$
B_t\le\lambda\le\lVert E_t\rVert_2,\qquad
0\le\lVert E_t\rVert_2-B_t
=\frac{A_t^2}{\lVert E_t\rVert_2+B_t}
\le11.4\,25^{-t}.
$$

因此可用有理坐标逐步夹逼极限。$364/(545\sqrt2)$ 在首步坐标 $B_1$ 取到；范数极限的下界严格大于它。完整归纳及误差界见[R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) `T1C/{statement.md,proof.md,ERRATA.md,results.json}` 与[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。

</details>


## B.8 覆盖条件的三个可计算边界

下面依次考察常值 AR 轨道、越来越慢的整圈旋转和长驻留方向。这三个构造分别检查数据秩、长期平均覆盖与每窗覆盖。共同更新为 source 正交投影，行误差始终按时间右乘 $E_t=E_0P_1\cdots P_t$。

**常值 AR 轨道。** 取 $A_1=3/2,A_2=-1/2$、$x_0=x_1=1$、线性核与零初值。一步得到 $W_1=(1/2,1/2)$，此后更新前残差为零；真实参数 $W_g=B=(3/2,-1/2)$ 对应的误差为 $(1,-1)$，范数 $\sqrt2$。数据始终只覆盖一个方向。对应实例：CASE-PE-CONST。

**慢转方向。** 对抽象二维单位特征，第 $k$ 块按整圈均匀访问 $4^k$ 或 $8^k$ 个方向。两者都有长期平均正定性而窗口逐渐退化；SLOW8 明确取 $E_0=e_2^\top$，其余弦乘积保留正值。SLOW4 的首块含正交相邻方向，用于平均条件与窗口条件的分离。对应实例：CASE-PE-SLOW。

**长驻留方向。** 第 $k\ge2$ 块先重复 $k$ 次 $e_1$，再重复 $k$ 次 $\nu_k=((k-1)/k,\sqrt{2k-1}/k)$。每个固定长度窗口都会遇到秩 $1$ 驻留段，完成第 $K$ 块后却有 $\|E\|\le\|E_0\|/K\to0$。对应实例：CASE-PE-LONG。后两个构造的输入是抽象方向序列，其向具体 AR(2) 相邻状态的实现需要另行构造。

```mermaid
flowchart TD
    A["常值 AR"] --> B["秩一观测与零预测残差"]
    B --> C["参数误差为正"]
    D["慢转整圈"] --> E["平均正定与窗口退化"]
    E --> F["SLOW8 保留正误差"]
    G["长驻留与反复切换"] --> H["窗口退化"]
    G --> I["累计收缩使误差归零"]
```

证明分别使用一步投影、整圈 Gram 恒等式和块乘子的望远镜上界。三种条件的证明与 PE-2/3/5 的量词见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)；见 [R04 T1A｜PE 与投影积](https://app.notion.com/p/425b41f6f15281128b1adc549f067941)。


<details>
<summary>展开原有完整推导</summary>

一步更新、误差方向与数据可辨识性

$x_t\equiv1$、$z_t=(1,1)$、$y_t=1$，$\kappa=2$，无 row-normalization。首步 $r_1=1$，所以

$$
W_1=0+\frac12(1,1)=(1/2,1/2),\qquad
r_t=0\quad(t\ge2).
$$

统一用 $E=W_g-W$，则

$$
E_t=(1,-1),\qquad \lVert E_t\rVert_2=\sqrt2.
$$

窗口 Gram 始终秩 1，全空间 PE 失败；两组系数对该数据给出相同标签。本例比较更新前逐样本预测与真实系数范数，有限层网络及前缀训练性能另行定义。

参见 [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7) `R04/T1A/statement.md` §7（X3）及相关精确检查。

</details>



<details>
<summary>展开原有完整推导</summary>

SLOW4 / SLOW8 的构造与余弦乘积

$\nu_t\in\mathbb R^2$ 为单位方向，$\kappa_t=1$，$P_t=I-\nu_t\nu_t^\top$，行误差按

$$
E_t=E_{t-1}P_t=E_0P_1\cdots P_t
$$

递推，使用谱/行 Euclidean 范数。时间为累计访问次数；本构造无 row-normalization、无网络深度，输入是抽象方向序列。

**SLOW4。** 第 $k$ 块长 $N_k=4^k$，依次访问角度 $2\pi j/N_k$，$j=0,\ldots,N_k-1$。每整块 Gram 等于 $(N_k/2)I$，长期前缀平均最小特征值有正下界。任意固定窗口长度 $m$ 在晚期块中均能遇到任意接近共线的方向，故一致滑动窗口 Gram 下界失败。这分离 PE-2 与 PE-3/5；第一块有正交相邻方向，因此该变体专用于条件分离。

**SLOW8。** 改取 $N_k=8^k$，首方向 $\nu_1=e_1$、初误差 $E_0=e_2^\top$。相邻转角避开正交零因子，误差范数为相邻法向夹角余弦的乘积。块内转角平方总和满足

$$
\sum_k N_k\left(\frac{2\pi}{N_k}\right)^2
=4\pi^2\sum_k\frac1{N_k}<\infty,
$$

块间转角平方和也有限，故余弦乘积保留正值。取 $W_0=0,W_g=e_2^\top,y_t=W_g\nu_t$ 即为线性可实现 source 问题。该构造作用于抽象单位特征；用于二阶轨迹时须另验相邻状态的一致性。

参见 [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7) `R04/T1A/{statement.md,proof.md}` §4.3。

</details>



<details>
<summary>展开原有完整推导</summary>

块乘子与望远镜上界

输入为抽象单位方向，$\kappa=1$，无 row-normalization；可取 $E_0=e_2^\top$、$W_0=0,W_g=E_0$、$y_t=W_g\nu_t$。行误差 $E_t=E_{t-1}P_t$，$K$ 为已完成的块编号。

重复同一方向的投影满足 $P^k=P$，因此第 $k$ 块乘子为 $P_{e_1}P_{\nu_k}$。二维秩一投影的乘积范数为方向夹角余弦，故

$$
\lVert P_{e_1}P_{\nu_k}\rVert_2
=\frac{k-1}{k},\qquad
\lVert E\rVert_2
\le\lVert E_0\rVert_2\prod_{k=2}^{K}\frac{k-1}{k}
=\frac{\lVert E_0\rVert_2}{K}.
$$

任意固定 $m$ 在足够长的 $e_1$ 驻留段遇到秩 1 窗口，因此 PE-3/5 失败。该式是逐块误差上界。它与 CASE-PE-SLOW 分别对应窗口条件的非必要性、平均条件的不充分性。

参见 [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7) `R04/T1A/proof.md` §4.4、`statement.md` R6。

</details>


## B.9 指数核点列的静态投影量与截断误差

取一般输入点列 $z_t=(1,2^{-t})$（$t\ge1$），使用 $K(z,q)=e^{z^\top q}$、source、$W_0=0$ 与目标 $y_t=1$。目标算子是一次特征块的首坐标泛函，平方 HS 范数为 $1$。该点列属于抽象非周期特征问题，其跨时坐标关系独立于标量 AR(2) 相邻状态要求。

**结论与证据。** 静态投影距离有解析值 $\|W_g(I-\Pi_S)\|_{\rm HS}^2=1-e^{-1}\approx0.6321205588$。截断计算在总次数 $M=10,12,14,16$ 的截断特征上各运行 $400$ 步，观察到约 $0.7071718039$ 的尾部平方误差，$M=14,16$ 在报告精度内稳定。脚本以完整自核 $\kappa_t=e^{1+4^{-t}}$ 作分母；因此总缺口的无限维极限仍按待认证数值结果处理。完整无限维模型的预测残差趋零来自有界自核与 source 预算。对应实例：CASE-GAP-CE03。

```mermaid
flowchart TD
    A["点列趋向 z∞"] --> B["极限核特征属于 S"]
    B --> C["解析正交分解"]
    C --> D["静态缺口 1 减 1/e"]
    E["有限次数特征与完整自核分母"] --> F["400 步截断计算"]
    F --> G["尾值约 0.70717"]
    G --> H["待补截断尾项与时间误差证书"]
```

直接求出首坐标函数在 $S$ 上的正交投影；数值研究则追踪单遍投影的总剩余能量。每个投影在 $S^\perp$ 上保持恒等，超出静态缺口的候选剩余项归于 $S$ 内尚未消除的误差。[R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21)（CE-03），[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。


<details>
<summary>展开原有完整推导</summary>

解析投影量的推导与截断协议

$G=I_2$，$z_1=(1,1/2)$；$W_g$ 为指数特征一次块首坐标泛函，$\lVert W_g\rVert_{\rm HS}^2=1$。$W_0=0$，无 row-normalization，$r_t=1-W_{t-1}\phi(z_t)$，$\kappa_t=e^{1+4^{-t}}$。记

$$
S=\overline{\operatorname{span}}\{\phi(z_t)\},\qquad
\Delta=\lim_t\lVert W_g-W_t\rVert_{\rm HS}^2.
$$

自核有界且目标有限范数可实现，source 预算给出 $r_t\to0$。令 $z_\infty=(1,0)$、$\nu_\infty=\phi(z_\infty)/\sqrt e$，用 $e_1$ 表示一次块首坐标向量。特征连续性给 $\nu_\infty\in S$，而对每个 $t$，

$$
\left\langle e_1-e^{-1/2}\nu_\infty,\phi(z_t)\right\rangle
=1-e^{-1}e^{z_\infty^\top z_t}=0.
$$

因此 $e_1-e^{-1/2}\nu_\infty\in S^\perp$，正交分解得到

$$
\lVert W_g(I-\Pi_S)\rVert_{\rm HS}^2
=1-e^{-1}\approx0.6321205588.
$$

数值协议以总次数 **$M=10,12,14,16$** 截断多项式特征，每次 **$T=400$**。$M=14,16$ 均报告 $\Delta_N\approx0.7071718039$，在报告精度内稳定。脚本分母保留完整自核 $e^{z_t^\top z_t}$，预算两侧做浮点容差比较；有限 $M$ 的更新因此使用完整核分母与截断特征。无限维截断尾项尚缺严格误差证书，$0.7071718$ 保留数值标签。

输入为非周期收敛特征序列，未满足同一标量 AR(2) 相邻 pair 的跨时一致性；$G=I$ 的首坐标目标亦非 shared companion 的 $B$。本例范围为一般指数核 source 投影，无网络层数或 AR 训练协议。

参见 [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7) `R04/T1B/{counterexamples.py,counterexamples.log,limitations.md,proof.md}` CE-03；[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。

</details>


## B.10 满空间慢旋转中的严格正缺口

在 $\mathcal H=\mathbb R^2$ 中取单位特征 $\nu_t=(\cos\vartheta_t,\sin\vartheta_t)$，其中 $\vartheta_1=0$、$\vartheta_{t+1}-\vartheta_t=2^{-(t+1)}$。采用线性核、source、$\kappa_t=1$、$W_0=0$、$W_g=e_2^\top$，所以初误差明确为 $E_0=e_2^\top$，标签为 $y_t=\sin\vartheta_t$。

**结论。** 前两方向已张成 $S=\mathbb R^2$，静态投影缺口为零，而实际平方误差极限为

$$
\Delta=\prod_{j\ge2}\cos^2(2^{-j})
=4\sin^2(1/2)=2(1-\cos1)
\approx0.9193953883>0.
$$

这给出需要额外投影积条件的解析反例：完整的静态观测空间与严格正的动态剩余误差可以同时出现。已有 $N=200$ 的模拟用于核对同一乘积。对应实例：CASE-GAP-CE04。

```mermaid
flowchart TD
    A["前两方向张满平面"] --> B["静态投影缺口为零"]
    C["相邻转角平方可和"] --> D["余弦乘积保留正值"]
    D --> E["倍角恒等式求闭式"]
    E --> F["实际平方误差极限为正"]
    B --> G["投影积条件控制动态恢复"]
    F --> G
```

完整计算利用二维秩一投影逐次相乘，再用正弦倍角公式求无穷乘积。[R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21) 的 CE-04；[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) 解释该构造对一般恢复判据的作用。


<details>
<summary>展开原有完整推导</summary>

二维投影乘积、正性与闭式计算

$\phi_t=\nu_t$，$\kappa=1$，$W_0=0$，$W_g=e_2^\top$，$y_t=\sin\vartheta_t$，无 row-normalization。raw 在 $\kappa=1$ 时与 source 同式。更新前残差为 $r_t=y_t-W_{t-1}\nu_t$，$E_t\in\mathbb R^{1\times2}$，$\Delta$ 为平方范数极限；本例无 AR 系数或网络深度设定。

首方向 $\nu_1=e_1$ 与 $E_0=e_2^\top$ 正交，首步误差不变。之后每次投影把误差范数乘以相邻方向夹角的余弦，故

$$
\lVert E_t\rVert_2^2=\prod_{j=2}^{t}\cos^2(2^{-j}),\qquad
\Delta=\prod_{j\ge2}\cos^2(2^{-j})>0.
$$

正性由转角平方可和且各因子为正得到。倍角恒等式还给出一项直接计算：

$$
\prod_{j=2}^{n}\cos(2^{-j})
=\frac{\sin(1/2)}{2^{n-1}\sin(2^{-n})}
\longrightarrow2\sin(1/2),
$$

$$
\Delta=4\sin^2(1/2)=2(1-\cos1)\approx0.9193953883.
$$

该闭式由既有余弦乘积等价化简而来，保留同一归一化 $\kappa=1$、初误差 $E_0=e_2^\top$ 和平方误差缺口 $\Delta$。模拟采用 **$N=200$**，用于数值一致性。由于 $S=\mathbb R^2$，有 $\operatorname{ran}(W_g^*)\subseteq S$、$\lVert W_g(I-\Pi_S)\rVert=0$，但投影积未趋向 $\Pi_{S^\perp}=0$。因此需要保留投影积条件，才能使用 $\Delta=0\iff\operatorname{ran}(W_g^*)\subseteq S$ 一类判据。

本例缺口是初始目标平方范数为 1 时的平方误差极限；CASE-GAP12 的 $\lambda\approx0.4871$ 则来自另一轨迹的范数极限。

参见 [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7) `R04/T1B/counterexamples.py` 的 `ce04()`、`counterexamples.log`、`proof.md` CE-04。

</details>


## 实例索引

各行沿用 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567) 各节给定的轨迹与读出。

| 实例 | 核心结果 |
| --- | --- |
| CASE-LIN3 / CASE-AFF3 | 同三周期换特征：raw 从 $9/7$ 残差变为零残差 |
| CASE-AFF6 | 六周期 affine：raw 残差 $\pm4/5$，source 残差趋零 |
| CASE-GAP12 | 满秩 source AR(2)：预测残差趋零，算子误差范数趋正值 |
| CASE-SHARED / CASE-G-METRIC | 共享指数核族 / 三周期线性度量控制 |
| CASE-A5 | 常值共享轨迹的二项式误差与当前末位读出的固定深度预测边界 |
| CASE-EXP-PER | 相异有限周期点上的指数核零残差控制 |
| CASE-PE-SLOW / CASE-PE-LONG / CASE-PE-CONST | 平均覆盖、窗口 PE 与恢复的三个边界 |
| CASE-GAP-CE03 / CASE-GAP-CE04 | 指数核截断观测 / 有限维严格缺口反例 |

**证明与条件。** 三周期仿射例的真实目标的表示为 $(0,-1,-1)$（CASE-AFF3-ERR）；Fig12 的行误差极限为 $\lambda w^\top$（CASE-GAP12-ERR）；SLOW8 的非恢复实例采用 $E_0=e_2^\top$（CASE-PE-SLOW-ERR）。CE-03 的静态缺口为解析值，若无限维总缺口确实大于该值，额外误差属于 $S$ 内未恢复部分（CASE-GAP-CE03-ERR）。REC-06、REC-07 与 REC-10 的研究推导及待复核范围集中列在第 6 章。[01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) · [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)

## 实例对应的问题

| 问题 | 逻辑位置 | 已有结果 | 剩余问题 | 备选核验（待作者决定） |
| --- | --- | --- | --- | --- |
| I01 有效标签与特征 | B.2–B.4，周期评价矩阵 | 同一周期可因特征改变而相容；同一核下 raw 和 source 可有不同稳态残差 | 非周期轨迹上如何检验全时域相容 | 在指定轨迹上分别比较原始标签和缩放标签的评价残差 |
| I03 深度与 I04 精度 | B.6，A5 的逐层输出 | 末位有二项式精确公式；M3 已比较中层与终点 | 非常值标签、不同归一化下的末位误差与浮点误差 | 固定轨迹及读出，对照高精度解、逐层求解误差与真实预测 |
| I02 可见与完整算子 | B.7–B.10，冻结后的方向误差 | 满秩 AR 仍可留动态缺口；CE-03 静态项解析，CE-04 动态项有闭式 | CE-03 的无限时间、无限维总缺口；具体系统的窗口覆盖 | 核验 CE-03 的截断尾项与时间尾项，或在指定二阶轨迹检查冻结误差 |


---

<a id="source-s10"></a>

# S10｜论文成果与论证关系

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb)。

本页把论文的原始编号、当前论证和已有证据对应起来，便于选择主文内容、安排证明和讨论研究增量。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)

## 1. 论证围绕什么展开

**主线是二阶 CKD 对 Transformer 上下文计算的分析。** 二阶动力学确定输入和真实规律；目标机制确定学习规则在解什么约束；预测预算和共享几何给出正面保证；Attention 构造说明这些更新怎样由网络执行。恢复、有限精度、噪声与长度问题刻画这套解释能够到达的范围。

```mermaid
flowchart TD
  A["二阶表示与逐层等价"] --> B["有效目标与相容性"]
  B --> C["预测预算"]
  D["共享二阶几何"] --> E["统一范数与常数"]
  C --> F["指定深度的 Attention 预测保证"]
  E --> F
  G["双头实现与深度收敛"] --> F
  C --> H["预测与恢复的条件"]
  F --> I["机制实验与训练证据"]
  H --> I
```

## 2. 原稿九项结果与当前正文

| 原稿结果 | 具体内容与必要条件 | 当前正文 |
| --- | --- | --- |
| Theorem 1：direct/lifted 等价 | 相同权重、步长和投影一致的初值下，$v_t^\ell=\Pi_xu_t^\ell$，对每层每位置成立 | [第 1 章](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) REP-02 |
| Proposition 1：Attention 实现 | 精确准备特征和两类因果头分别计算预测项、移位目标项；row 版本使用匹配分母及零值边界项 | [第 5 章](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) |
| Lemma 1：有效约束目标 | $\mathsf A_{t,s}=\mathbf1_{s\le t}d_tK(z_t,z_s)c_s$，正标度与正自核下，有效目标为 $h_t=\kappa_tc_ty_t$ | [第 2 章](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) TAR-01–04 |
| Proposition 2：raw 失败例 | $x_{t+1}=-x_t-x_{t-1}$，$(x_0,x_1)=(1,2)$，线性核与原稿步长 $1/13$；深度迭代趋向的固定点仍有非零预测残差 | [专题 A](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)；[专题 B](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567) |
| Theorem 2：source 预测预算 | 同一个 HS 算子满足 $y_t=W_g\phi_t$，$\kappa_t>0$，$W_0=0$；$\sum_{t=1}^N\lVert r_t\rVert^2/\kappa_t=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2$。原单位残差平方和由自核上界进一步控制 | [第 3 章](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) |
| Corollary 1：有限阶有界递推 | 对有界拼接状态 $\zeta_t$ 用仿射核与 source；若 $\lVert\zeta_t\rVert\le R$，预算为 $(1+R^2)\sum_j\lVert A_j\rVert_F^2$ | [第 3 章](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) |
| Proposition 3：固定前缀深度收敛 | $\max_{t\le T}\lvert1-\eta\mathsf A_{tt}\rvert<1$；source、$\eta=1$ 在精确算术下至多 $T$ 层到达固定点 | [第 5 章](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) |
| Theorem 3：共享几何 | 对实矩阵及 $\lvert\tau\rvert<1$，$C^\top G_\tau C=G_\tau$ 当且仅当 $A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$ | [第 4 章](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) |
| Corollary 2：共享参数网络族 | 固定 $d,0<\lvert\tau\rvert<1$，归一化非零初态，精确准备特征、source 指数头、$\eta=1$、$L=T$；对每个固定 $Q$ 及轨迹预测一致 | [第 5 章](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) |

原稿的源码标签依次为 `thm:equivalence`、`prop:attention`、`lem:target`、`prop:counterexample`、`thm:budget`、`cor:porder`、`prop:depth`、`thm:geometry`、`cor:fixedtau`。

## 3. 扩展结果接在哪些环节

| 研究结果 | 对主线的作用 | 理论与证据入口 |
| --- | --- | --- |
| 周期评价空间与相容性判据 | 将单个 raw 反例解释为目标与特征表达范围之间的关系；同时包含 raw 成功控制 | 第 2 章、专题 A；M1 |
| 统一表示范数 | 在共享族中给出 $B G_\tau^{-1}B^\top=(1-\tau^2)^{-1}I_d$，从而把几何接入显式预算 | 第 4 章；M2 |
| 预测—恢复分离 | 满秩二阶历史能确定参数，单遍投影仍可能留下误差；冻结查询和重放揭示访问顺序的作用 | 第 6 章；R1 |
| 静态与动态误差分解 | 分别定位特征中不可见的延拓，以及可见部分尚未消去的误差 | 第 6 章 REC-07 |
| 窗口激励与投影收缩 | 将充分覆盖条件变成指定有限维空间内的恢复速度 | 第 6 章 REC-08–10 |
| A5 的真实末位公式 | 把固定深度限制写到实际预测目标上；为有限精度测试提供可计算例子 | 第 5 章、专题 B；M3 |
| 训练与功能检验 | 比较原始状态、成对状态、准备特征和 CKD 相关参数化；检查模型输出怎样依赖各通道 | [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a) |

REC-06、REC-07、REC-10 的作者复核点集中在 [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。后续选择哪一条结果作为主结论，由 [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0) 中的主张选择决定。

## 4. 与既有工作的连接

Sander 与 Peyré 的 CKD 工作提供因果核下降、Kaczmarz 联系、Attention 构造及有限阶状态拼接的基础。当前研究据此讨论二阶结构的具体作用：变自核时的目标机制、共享 companion 几何、定量预算，以及合法二阶轨迹上的恢复和实现边界。[原论文](https://arxiv.org/abs/2410.03011)

周期投影、持续激励和核空间几何分别有自己的既有理论。论文写作应让“采用的工具”和“本任务中进一步得到的结果”对应清楚。逐项文献对照保留在 [文献比较材料](https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368)；主文的取舍由作者审定。

## 5. 原稿与源码

| 材料 | 入口 |
| --- | --- |
| 作者稿 PDF | [完整原稿](https://chatgpt.com/library?file_id=libfile_dcf2bb8bfc008191b68c9502492906c7&account_id=personal) |
| 问题与方法 | [02_framework.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) |
| 主结果 | [03_main_results.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) |
| 完整附录 | [appendix_core.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) |
| 数值示例 | [04_numerical_illustration.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/04_numerical_illustration.tex) |


---

<a id="source-s11"></a>

# S11｜结论与证明索引

原始来源：[打开来源](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。

本页集中回答两件事：一项结论的完整证明在哪里，以及它目前采用什么条件。符号以 [第 1 章](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) 为准；待开展的问题见 [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。

## 1. 证明入口

| 编号 | 数学内容 | 完整陈述与证明 |
| --- | --- | --- |
| REP-01–03 | 状态拼接、direct/lifted 逐层等价、固定点与前缀一致性 | [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) |
| TAR-01–06 | 有效目标、更新前读出、来源校正与行缩放、固定点的优化刻画 | [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) |
| PRED-01–06 | 精确预测预算、初值、失配与预测一致性 | [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) |
| GEO-01–08 | 共享度量、系统族刻画、表示范数和尺度预算 | [04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) |
| IMP-01–07 | 双头实现、分母与边界、深度收敛、整体保证 | [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) |
| REC-01–10 | 预测与恢复、周期极限、静态/动态缺口、持续激励 | [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) |
| CMP-01–08 | 周期评价空间、相容性、稳态残差与正反例 | [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2) |
| 实例与计算 | 三周期、六周期、共享几何、A5、R1、覆盖反例及指数特征 | [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567) |

原稿的九项编号与这些稳定编号的对应关系见 [论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb)。

## 2. 关键结论的准确条件

| 结论 | 采用的条件与对象 | 目前状态 |
| --- | --- | --- |
| source 的预测预算 | 同一个 $W_g$ 对全部研究时刻实现 $y_t=W_g\phi_t$，$W_0=0$，$\kappa_t>0$；由加权预算推出原单位残差趋零时使用自核上界 | 已建立 |
| raw 的目标机制 | 更新约束为 $W\phi_t=\kappa_ty_t$；预测通过除以 $\kappa_t$ 读出。周期相容性检查缩放标签的评价空间 | 已建立 |
| 共享二阶几何 | $\lvert\tau\rvert<1$，$A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$；公共度量、表示范数和预算在该族中成立 | 已建立 |
| 指定深度网络保证 | 固定 $d,0<\lvert\tau\rvert<1$，在守恒 $Q$ 族中归一化非零初态至单位能量；精确特征、正确因果边界、无行分母的 source 指数头、精确算术下取 $\eta=1,L=T$；对该族每个固定成员与初态得到端点一致性 | 已建立 |
| A5 固定深度边界 | 非零常值轨迹、source、零深度初值和 $\eta=1$；真实末位误差有二项式闭式 | 已建立；M3 已有精度实验 |
| REC-07 静态下界取等 | 无噪精确 source、零在线初值、有限维输出；伴随投影积在指定目标伴随值域上的收敛给出充要条件 | 完整推导已在正文，待作者复核 |
| REC-10 窗口反向界 | 实有限维单位特征；给定每窗投影积的 2-范数收缩，推出同窗 Gram 下界 | 完整推导已在正文，待作者复核 |
| REC-06 指数特征的单壳缺口 | 对称 Fock 空间、统一白化坐标、非零指定一次块目标；二次多项式满足 $q(z_t)=0$ 且 $q(0)\ne0$，非零能量壳属于这一情形 | 修正后的候选证明已保留，待作者复核 |

守恒指数特征的可见空间极限，以及同模阻尼族在线性特征下的逐窗恢复，已有候选衔接推导。其系统、初态和激励常数的条件列在第 6 章，待作者复核后决定如何纳入主结果。

### 静态与动态误差

令 $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$P_t=I-\phi_t\phi_t^*/\kappa_t$，$\mathcal P_N=P_1\cdots P_N$。在上表 REC-07 的条件下，

$$
\lVert W_g-W_N\rVert_{\mathrm{HS}}^2
=\lVert W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}^2
+\lVert W_g\mathcal P_N\Pi_S\rVert_{\mathrm{HS}}^2.
$$

第一项取决于历史在特征空间里看见了什么；第二项取决于更新是否把看得见的部分学好。第二项趋零，当且仅当 $\mathcal P_N^*h\to\Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 成立。具体动力学仍需要检验这一条件。

### 窗口收缩与持续激励

在 $r$ 维空间内取长度 $m$ 的单位特征窗口，令

$$
\Gamma_{t,m}=\sum_{j=t}^{t+m-1}\nu_j\nu_j^\top,
\qquad
\mathcal R_{t,m}=P_{t+m-1}\cdots P_t.
$$

若每个窗口满足 $\lVert\mathcal R_{t,m}\rVert_2\le1-\gamma$，$0<\gamma\le1$，则

$$
\Gamma_{t,m}\succeq\frac{2\gamma-\gamma^2}{4}I_r.
$$

这里使用 Gram **和**；若改用窗口平均矩阵，右侧应再除以 $m$。第 6 章保留结构引理与正反方向的完整证明。

## 3. 全文的表述约定

| 事项 | 全文采用的写法 |
| --- | --- |
| 二阶输入 | 统一为 $z_t=(x_t,x_{t-1})$；$B$ 是物理矩阵，$W_g$ 是指定特征表示，$W_t$ 是历史得到的估计，$f_\theta$ 是训练网络的函数 |
| 预测时序 | 预测 $y_t$ 使用此前标签形成的 $W_{t-1}$；$W_t\phi_t=h_t$ 描述看见标签之后的约束拟合 |
| 收敛 | 分别写明固定上下文上的深度收敛、沿轨迹的预测一致性，以及指定算子的恢复与恢复率 |
| 归一化 | source 改变来源标度与有效目标；正行缩放同时作用于方程两侧。状态单位化还需定义幅值保存与读出 |
| 四层目标 | L1 沿轨迹预测；L2 可见特征空间恢复；L3 指定完整 $W_g$ 恢复；L4 指定完整 $W_g$ 的定量恢复率 |
| 度量与阻尼 | 守恒族取 $a=1$。训练中的 $a<1$ 族单列其缩放几何；R1 的根 $1,\rho$ 单列为恢复反例 |
| 持续激励 | 窗口一致下界、历史平均下界和一次满秩分别定义；恢复速度使用与实际递推匹配的条件 |
| 数值证据 | 数学固定点、有限层输出和浮点实现分别计误差；中间幅值与最终预测分别报告 |
| 模型名称 | `transformer_raw` 指原始状态输入；CKD 的 raw 指核权重规则。`tied_exact` 指 CKD 初始化后继续训练的模型 |
| 外推指标 | 同时报原单位误差、逐轨迹归一化误差和能量加权误差；真实历史预测与闭环滚动分开 |

## 4. 作者需要复核和选择的事项

| 事项 | 需要确认的内容 | 对应研究问题 |
| --- | --- | --- |
| 恢复命题 | REC-06 的对称特征坐标；REC-07 的伴随乘序与目标值域；REC-10 的窗口定义、常数及文献归属 | I02 |
| 正面主结果 | 以哪条二阶族保证为主；恢复结论承担到 L2、L3 还是 L4；训练实验支持何种机制表述 | I02、I07 |
| 深度与可靠计算 | 采用哪种同目标的求解实现，怎样统一精度与深度的比较对象 | I03、I04 |
| 噪声与外推 | 首先研究哪种噪声、哪种预测目标；长度研究先检验哪个机制 | I05、I06 |

每项后续工作的具体选择、依赖和完成标准见 [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。较早的修订记录集中保存在参考资料下的历史文本中。


---

<a id="source-s12"></a>

# S12｜参考资料与原始材料

原始来源：[打开来源](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)。

这里按研究问题连接正文、证明、代码和数据。当前阅读从 [CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) 开始。

## 1. 当前结果与证据

| 用途 | 入口 |
| --- | --- |
| 原稿编号与当前论证关系 | [论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb) |
| 证明位置、准确条件和待复核点 | [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) |
| 已完成实验 | [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a) |
| 实验代码与运行结果 | [冻结实验汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md) · [训练评测](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/summary.md) |
| 两轮外部建议逐项评议 | [完整分析文档](https://chatgpt.com/library?file_id=libfile_6cbef5c4f3a481919373d791d288a5f7&account_id=personal) |
| 待讨论的研究计划 | [08｜研究问题与计划（讨论稿）](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0) |

## 2. 按问题查原始推导

| 研究主题 | 当前正文 | 原始推导 |
| --- | --- | --- |
| 目标与归一化 | 第 2 章 | [R01 A｜目标与归一化](https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb) · [R02 A｜固定点与优化](https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0) |
| 周期相容性与失配 | 专题 A | [R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) |
| 预测预算与共享几何 | 第 3、4 章 | [R02 C｜预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499) · [R01 C｜共享几何](https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e) |
| Attention 与深度 | 第 5 章 | [R02 B｜Attention 与深度](https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf) · [R03 A｜证明修正与边界](https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e) |
| 预测与算子恢复 | 第 6 章 | [R01 B｜算子恢复反例](https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574) · [R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) · [R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21) |
| 持续激励与投影积 | 第 6 章 | [R04 T1A｜PE 与投影积](https://app.notion.com/p/425b41f6f15281128b1adc549f067941) · [R02 D｜PE 初始推导](https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125) |
| 早期实验与文献 | 第 7 章、成果对应页 | [R03｜实验协议与结果](https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a) · [R04 T2｜文献比较](https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368) |

## 3. 作者稿与完整原件

- [作者稿 PDF](https://chatgpt.com/library?file_id=libfile_dcf2bb8bfc008191b68c9502492906c7&account_id=personal) · [作者稿源码](https://chatgpt.com/library?file_id=libfile_eeb00093c3cc81919792f67a4007679c&account_id=personal)。
- [研究材料目录](https://github.com/AlexenderSokolov/CKD_paper/tree/main/research_materials) · [命题与证明索引](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reference/proofs.md)。
- [来源文件索引](https://app.notion.com/p/425b41f6f152812d86c0cae1340921be) 连接原始路径、归档文件及各轮材料。

原始材料保留当时的记号和表述；当前研究使用各章的统一定义和条件。


<details>
<summary>展开原有完整推导</summary>

原始包与早期阅读稿

| 材料 | 入口 |
| --- | --- |
| 第一轮原始材料 | [round-01 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-01.md) |
| 第二轮原始材料 | [round-02 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-02.md) |
| 第三轮原始材料 | [round-03 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-03.md) |
| 第四轮原始材料 | [round-04 来源](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/rounds/round-04.md) |
| 完整理论与证明包 | [早期完整整理包](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) |
| 历史 two-lag 实验 | [实验包](https://chatgpt.com/library?file_id=libfile_93653494d5d08191ad428c35933b910c&account_id=personal) |
| 来源映射与原包 | [provenance](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/provenance/README.md) · [packages](https://github.com/AlexenderSokolov/CKD_paper/tree/main/research_materials/archive/packages) |

[早期补强计划](https://app.notion.com/p/422b41f6f152813e83f6c19544bd51d1) · [早期原论文重读](https://app.notion.com/p/422b41f6f152814bbeadf1c7cc84410f)。

</details>



<details>
<summary>展开原有完整推导</summary>

证明与成果索引

<page url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">
论文成果与论证关系
</page>

<page url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">
结论与证明索引
</page>

</details>



<details>
<summary>展开原有完整推导</summary>

历史讨论与执行方案

<page url="https://app.notion.com/p/425b41f6f15281ec86c0ce529107d5c5">
历史讨论与执行方案
</page>

</details>



<details>
<summary>展开原有完整推导</summary>

原始推导全文

<page url="https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb">
R01 A｜目标与归一化
</page>

<page url="https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0">
R02 A｜固定点与优化
</page>

<page url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">
R04 T3｜周期相容性
</page>

<page url="https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e">
R01 C｜共享几何
</page>

<page url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">
R02 B｜Attention 与深度
</page>

<page url="https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499">
R02 C｜预算与尺度
</page>

<page url="https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574">
R01 B｜算子恢复反例
</page>

<page url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">
R04 T1C｜算子误差与固定深度
</page>

<page url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">
R04 T1B｜周期缺口与 RKHS
</page>

<page url="https://app.notion.com/p/425b41f6f152814f9a53db1f29849143">
R03–R04｜独立复核记录
</page>

<page url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">
R04 T1A｜PE 与投影积
</page>

<page url="https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125">
R02 D｜PE 初始推导
</page>

<page url="https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e">
R03 A｜证明修正与边界
</page>

<page url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">
R03｜实验协议与结果
</page>

<page url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">
R04 T2｜文献比较
</page>

<page url="https://app.notion.com/p/425b41f6f152812d86c0cae1340921be">
来源文件索引
</page>

</details>



---

<a id="source-s13"></a>

# S13｜08｜研究问题与计划（上轮讨论稿）

原始来源：[打开来源](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)

**二阶 CKD 能解释 Transformer 的哪一步计算？** 我们有一套能逐层写出的更新、一个可在相同输入上执行它的双头构造，以及一批在未见二阶系统上训练和测试过的普通网络。现在可以问得更具体：模型预测对了什么，靠哪些历史信息，增加深度、延长前缀或加入噪声后，这个解释还保留多少？

数值稳定性、收敛、噪声和长度外推各自需要不同的对照。下列方案供作者选择；准备证明哪条命题、用哪个系统族检验、是否开展新的训练或实验，均由作者决定。M1、M2、M3、R1 及两组正式训练的结果已列在第 7 章。[已完成实验](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)

**供讨论的推进顺序。** 各方向共用 I01 的起点：先定有效标签、特征、读出和评分单位。若研究计算，I04 先确认浮点参照可靠，再由 I03 问真实标签需要多少层。若研究恢复，I02 先指定物理矩阵 $B$ 或特征表示 $W_g$，再问轨迹覆盖哪些方向。作者可据此选 I05 考察噪声怎样改变可用信息，或选 I06 考察延长前缀怎样改变表现。I07 把选中解释变成对两滞后或层输出的具体预言，回到普通 Transformer 的配对数据检验。



## 8.1 有限精度下，双头实现可以信到哪一层？ · I04

**理论位置。** §5.2 的正负两头对同一因果权重求和；§5.4 要求边界分母匹配；§5.5 的深度递推在精确算术下成立。M3 中，$T=64$、source、$\eta=1$ 的 A5 锚点在第 31 层产生约 $4.65\times10^{17}$ 的精确误差幅值，FP64 算术偏差已达 161，两条 token 实现到第 63 层仍返回正确末值。[M3 数值实验](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

**备选的最小对照。** 固定同一前缀、零初值、步长、目标和读出，以高精度逐层递推作每层参照，以高精度三角解作固定点参照。在同一个 A5 例与一个非常值二阶例上，配对考察原双头与严格过去掩码的预测槽覆写。若另加入 row(source)，先确认两侧同步行缩放确有同一固定点，再对照它自己的逐层递推。

**怎样辨别原因。** 每层保留中间最大幅值、对本层高精度值的差、方程残差与到高精度固定点的距离，末位另报对真实下一状态的误差。若精确层值已很大，说明递推有中间放大；若相同精确层值下某条实现偏差明显更大，说明算术路径还引入了额外误差。这样才知道一个看似很小的末位残差能说明什么。

## 8.2 “收敛”指增加计算层数，还是看到更多方向？ · I03、I02

**随深度收敛。** §5.5 固定前缀 $T$，考察 $V^\ell$ 到 $V^*$ 的距离。§5.7 的常值例能给出每层末位读出的精确值。固定层数 $L$ 改变 $T$ 是另一个问题。在 I04 的参照可靠后，一个备选对照是用相同非常值轨迹做两张表：固定 $T$ 改 $L$；固定 $L$ 改 $T$。同时列出有限层到固定点、固定点到真值、有限层到真值三种误差。作者可以选择研究指定二阶轨迹所需的 $L(T)$，或研究任意初始扰动的最坏传播；两者的判据分别涉及实际读出与矩阵幂范数。[A5 与 M3](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

**随上下文恢复。** §6.2 的 R1 满秩轨迹上，OLS 使用同一历史可恢复物理系数，单遍 source 留下约 0.487 的锚点误差；交替重放两个早期方向后降至约 0.023。§6.5 把指定表示 $W_g$ 的误差分成 $S$ 外不可见的部分，以及 $S$ 内尚未学到的部分。§6.6 的定量率还需窗口激励。备选理论工作是分别给出：R1 型谱隙下，哪一部分实际初始误差在完整前缀后保留；共同阻尼族在何种线性特征、无噪完整 source 投影和窗口张成条件下，可在 $S$ 上逐窗收缩。后者的方向分析已有候选推导，作者可复核其常数和适用范围。[R1 与重放](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md) · [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)

最小实验可各取一个谱隙系统和一个训练族的共同阻尼系统，指定相同的主衰减尺度、估计初值和误差范数。对各自同一快照测自然尾部、可见空间基与其线性组合、可见空间外的合法查询，并记录归一化窗口 Gram 的最小特征值及张成维数。同次序重放固定次数后，比较剩余误差所在方向。若 $S$ 未覆盖全空间，结论只涉及已覆盖方向。指数特征层面的指定 $W_g$ 与物理矩阵 $B$ 可各自成为研究目标。

## 8.3 噪声改变了预测目标，还是限制了可辨识信息？ · I05

§3.7 给出标签偏离比较算子时的能量关系。§7.5 已在恒能量组 $T=32$ 分开测过过程噪声和观测噪声。以训练坐标 RMS 的 5% 为例，OLS 对过程噪声下条件均值的原单位 RMSE 为 0.01211，对观测噪声下干净潜态则为 0.02800。下一步的物理目标和模型可见的信息须成对指定。[噪声评测协议](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_eval_readme.md) · [原始指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv)

| 若作者选择研究 | 能区分解释的最小比较 | 何种证据足以推进这条解释 |
| --- | --- | --- |
| 过程创新怎样影响 source 的更新？ | 固定 $B$、真状态可见、创新对历史条件均值为零。在同一驱动下比较常增益与递减在线增益 $\omega_t$；若使用 CKD 深度递推，其求解步长 $\eta$ 另行固定。 | 分别写出条件均值目标 $Bz_t$ 与已实现的下一状态；给出误差能量账、创新方差与激励条件，并列不同目标的误差。若要主张恢复率，还须给出增益常数与激励下界。 |
| 固定观测误差下，延长轨迹还能辨识什么？ | 同一严格稳定系统、固定绝对测量噪声，同样观测次数分配给单条无驱动衰减轨迹，或多个独立初态重置。两种设计都不向估计器透露真实状态或 $B$。 | 并列干净潜态、带噪标签的原单位误差、干净冻结方向的误差、参数误差和最弱信息方向。若去偏仅在持续获得独立信息时有效，结论就带上该信息条件。 |

OLS 与验证集选参的 ridge 可共享历史。若比较工具变量（IV），须给出工具与潜在回归量相关、与误差正交的理由及强度；偏差补偿若使用真实噪声协方差，须注明这项额外信息。已知真实系统与噪声模型的滤波器可单列为知情参照。如此可以同时讨论预测与辨识，又能逐项解释方法差距。

## 8.4 长上下文退化来自位置、历史数量，还是状态尺度？ · I06

§7.6 中，普通 raw Transformer 在 T_VAR 的 $T=32\to128$ 上，原单位 pooled MSE 约增 76.55 倍，逐轨迹平均 NMSE 约增 2,568 倍。T_CONST 的增广态能量守恒，$T=64\to128$ 同样出现退化。因而既要解释原单位误差为何上升，也要说明归一后的误差为何集中在部分轨迹。[长度原表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv) · [分条件指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv)

**可用已有权重作成对比较。** 固定 $T=128$ 的同一物理尾段、同一个训练种子、相同读出和真值，下面三次读数产生两个可解释的差。

| 条件 | 可见历史 | 位置编号 | 与哪一行比较，回答什么 |
| --- | --- | --- | --- |
| A | 完整前缀 | 原绝对位置 | 为该物理尾段提供普通长前缀成绩。 |
| B | 只许访问相同的末段短历史 | 保留原绝对位置 | 与 A 比较，同位置下加入早期历史对预测有何作用。 |
| C | 与 B 相同 | 仅重置位置编号 | 与 B 比较，内容和可见历史相同，位置本身改变多少。 |

截取短历史时保留构造首个 $z_t$ 所需的前一状态，正确重建起始标记、移位标签、自核通道。遮蔽历史要在每一层阻断早期 token 传递。另在匹配的早、晚物理尾段重复 B/C 才能考察状态分布和位置的交互。报告同种子的配对差、原单位误差、两种 NMSE，按 $(a,\alpha)$ 和实际末窗能量分别分层。若仅位置重置有一致效果，可讨论位置敏感性；若仅遮蔽早期历史有效，可讨论历史干扰。两者均未解释的变化仍可检验尺度或计算深度。[模型与位置编码](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py) · [已训练权重索引](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/weights_index.csv)

是否补训取消显式位置编码的网络、改变 attention 温度或增加循环深度，取决于作者要区分的原因。若同时考虑位置与温度，可保留各自单独改变的一组对照；深度另作一个因素。训练分布基线包括 16、32、64 三种长度。

## 8.5 如何把这些结果接回 Transformer 的二阶机制？ · I01、I07

**有效标签。** §2.2–2.3 决定给定核究竟要表示什么，§3.2 把可实现目标接到残差预算。已有 M1 的 288 格中，raw 相容 96 格、source 相容 288 格。若要解释一个具体 Transformer 的持续偏差，可以取同一周期、同一组特征，选一对相近的初始相位，让 raw 有效目标跨过相容点。计算有效标签到特征评价空间的距离，同时比较固定点逐相位有符号残差与有限层求解差，就能把目标失配和求解不足分开。[M1 周期对照](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md) · [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)

**两滞后与能量通道。** §5.1–5.4 给出两头在指定权重下怎样算 CKD。§7.4 的训练模型在显式自核通道置换下表现出不同的输出响应。若作者要研究它们怎样使用第二个滞后，可以先指定只读查询接口：保持历史、当前 $x_t$ 和共享能量相同，分别给出两个合法的 $x_{t-1}$，两次均从同一上下文独立发问。真目标之差恰为 $A_2\Delta x_{t-1}$。与构造 CKD、同历史 OLS 及只能读当前状态的对照比较，可看模型是否响应了这一分量。查询的答案不写回。标准序列 Transformer 没有天然的这类接口；若另加断点掩码或查询槽，需要和训练时原生输入的成绩对照，并检验不会把新初态边界当作已揭晓的转移。若保留原生输入，可取同一系统的两个合法前缀比较，所得差异同时包含历史变化。[两滞后配对](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md) · [训练通道干预](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv)

若要把“用到了第二个滞后”推进到“行为符合某个更新规则”，可再比较同一历史与同一层的预测变化，并用显式 $\lambda_t$ 和移位通道的配对干预排查替代解释。查询 $z$ 单独缩放，检验冻结读出的一次齐次性；历史和查询一起缩放，检验整个适应过程的等变性。后者需将状态、标签乘同一倍数，平方能量通道乘其平方，其他特征按定义重算。对一般非线性网络，还要检查留出方向和加法性，结论落在实际测过的范围内。


<details>
<summary>展开原有完整推导</summary>

选择主张时可用的三个解析对照

1. 设 $D=\operatorname{diag}(\sqrt{\kappa_t})$，$\mathsf H_{\rm unit}$ 为双侧单位化的因果核矩阵。$\mathsf A_{\rm src}=D\mathsf H_{\rm unit}D^{-1}$。同步变换预测、初值、标签后两种递推逐层对应。只把输入变为单位方向时，还须说明幅度如何保留和读回。
2. 在单位共享能量壳，$K(z,z')=\exp(z^\top G_\tau z')$ 的自核恒为 $e$。raw 的步长取 source 步长的 $1/e$ 时，两者逐层相同。该族适于检验共同几何，单条恒自核轨迹不能区分来源校正。共享几何在原坐标给出统一表示和预算常数，短前缀误差由 M2 单独测量。
3. 无噪线性二阶系统在 $2d$ 维伴随空间中演化，最早 $2d$ 个输入已张成该轨迹的后续输入。用已揭晓标签作精确因果 OLS，可从第 $2d+1$ 个预测位置起精确预测同轨迹。恢复任意物理矩阵还需要相应的全空间秩；有已知共同结构时可另加 Procrustes 回归。

相关基础包括有限阶拼接与 CKD 的 Attention 构造、连续投影及其收敛、周期不相容约束的行为。本文具体比较的是变自核下的物理读出、合法二阶轨迹的恢复条件，以及已训练 Transformer 的实测行为。[Sander & Peyré](https://proceedings.iclr.cc/paper_files/paper/2025/file/d846c59be138a704e800f36e7fcb696a-Paper-Conference.pdf) · [Kwapień & Mycielski](https://www.impan.pl/shop/en/publication/transaction/download/product/90510?download.pdf=) · [Haller & Szwarc](https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf) · [Censor、Eggermont & Gordon](https://math.haifa.ac.il/yair/numermath1983reprint.pdf)

</details>


## 8.6 作者需决定的研究取舍

| 问题与位置 | 已有依据 | 待选择的主张或对象 | 最小可判别结果 |
| --- | --- | --- | --- |
| I04 · §5.2、5.4–5.5 | M3 层间放大，部分终点仍准确 | 优先解释原双头的误差来源，还是给一种同固定点实现的可靠范围？ | 同一层的高精度差、方程残差和末位预测；row(source) 使用自己的层参照。 |
| I03 · §5.5、5.7 | 固定 $T$ 的终止；A5 的末位二项式 | 研究实际任务方向的 $L(T)$，还是任意扰动下的计算界？ | 用 I04 的可靠参照分开画固定 $T$、固定 $L$ 两组误差。 |
| I05 · §3.7、7.5 | 恒能量组已有双噪声评分 | 先讨论过程创新下的预测方差，还是测量误差下的参数辨识？ | 前者分条件均值与创新；后者同观测量比较衰减和独立重置。 |
| I06 · §7.6 | T_CONST、T_VAR 均有长度退化 | 首先解释位置通道、可见历史，还是低能尾段？ | 冻结权重做 A/B/C，观察同尺度的配对差及能量分层。 |
| I01 · §2.2–2.3、3.2 | 有精确相容和失配正反例 | 保留已有周期结论，还是研究近相容的误差大小？ | 相邻相位的值域距离、逐相位预测残差和有限层差同表。 |
| I02 · §6.2、6.5–6.6 | R1 重放、可见投影分解、激励条件 | 目标是可见空间上的收敛，还是完整指定算子的速率？ | 在选定系统族验证方向覆盖；给相应受限或全空间的冻结误差。 |
| I07 · §5.1–5.4、7.4 | 双头公式与两类训练模型的响应均已记录 | 只主张功能性两滞后依赖，还是检验特定 CKD 层更新？ | 在经验证的只读接口测两滞后成对差；更强主张另需逐层、逐通道的可区分预测。 |


---

<a id="source-r00"></a>

# R00｜两轮外部建议的综合审查

原始来源：本项目 2026-11-29 至 2026-11-30 建议审计。

# 两轮 Gemini 建议合并审查：二阶系统中的预测、算子恢复与可靠实现

**项目：ICML-transformer / CKD_paper**  
**审查日期：2026 年 11 月 30 日（北京时间）**  
**性质：研究判断与下一步工作建议；不是新增训练结果，也不替代作者对候选证明的审阅。**

## 阅读方式

正文先回答“现在可以相信什么、还缺什么、接下来先做什么”。后面的两轮逐项表保留每个建议的来源、前提、现有理论和实验状态、评价及后续动作；旧编号完整保留。数学推导和复算记录用于追溯，不需要第一次阅读时逐式检查。

全文把四类证据分开：**仓库中的正式结果、本轮对原始表和公式的复核、Gemini 自报而本轮未复跑的算例、尚未执行的建议**。同一观点在新 PDF 前后重复出现时合并审查，但保留全部相关页码；内容或假设改变时另列。

## 一、先给判断：值得推进的主线是什么

**两轮 Gemini 抓住了一个值得继续做深的问题：一个模型顺着眼前的轨迹预测得很好，到底有多少是在掌握规律，有多少只是适应了这条轨迹？我们的研究应该把这个区别说明白，并给出能够检验它的条件和方法。**

第二轮比第一轮更接近这条主线。它把早期样本重放、冻结后的查询、噪声类型、长度干预放到了一起，也开始使用已经完成的训练实验。这些进展有价值。

但第二轮有些结论比证据走得更远：把一组诊断条件写成一般性的“当且仅当”；把不同动力学族当作同一种衰减机制；把最坏方向的误差传播下界当作实际预测误差下界；把输入通道敏感性当作内部算法身份；把 EIV 的偏差问题说成换成 IV/BCLS 就能保证恢复。我们应保留问题和有效实验设计，重新限定这些结论。

我的建议是把论文问题收拢为：

> **对同一段二阶动力学历史，什么条件使预测准确足以支持算子恢复？当条件不满足时，误差藏在哪里？相应在线学习规则又能否被有限深度、有限精度的 Attention 可靠地实现？**

数值稳定性、收敛、噪声、长度外推，都放在这条问题链上。它们并非四个互不相关的项目：数值误差可能让我们误判收敛；归一化可能改变所拟合的目标；噪声会改变可辨识的信息和最优预测目标；长度变化可能同时改变信息、信噪比和模型计算方式。

### 1.1 目前最稳固的认识

| 认识 | 现有支持 | 对研究的含义 |
|---|---|---|
| 自然轨迹预测准确，不足以证明完整算子恢复 | R1 正式实验、同快照重放，以及投影递推解析式 | 预测指标必须配冻结后的方向探针；同时说明目标算子与表示 |
| 历史中有足够信息，不保证单遍更新会把信息利用好 | 同历史 OLS 近精确；早期交替、早期分块、末期交替重放显著不同 | 要区分数据可辨识性与算法对数据的使用方式 |
| 归一化会影响“解什么问题”和“怎样求这个解” | M1 的兼容性结果；source/raw 目标差异；行缩放固定点关系 | 先写清目标、特征、标签与读出，再讨论收敛或稳定 |
| 有限精度问题真实存在，但不能据此否定整个 CKD 构造 | M3 在中间层出现巨大幅值及算术误差；部分终点仍能回到正确值 | 比较数学递推、实现误差与最终预测，不能只报其中一个 |
| 标准 Transformer 的长度退化真实存在 | T_CONST 也显著退化；T_VAR 的原单位误差和能量加权误差也上升 | 小分母放大不是全部解释；具体机制尚待干预 |
| 已训练 prepared 与 CKD 初始化后继续训练的 tied_exact，通道响应明显不同 | 相同 prepared 输入下，λ 与 shifted 通道干预结果不同 | 可以说功能响应不一致；不能把 tied_exact 当作完全未训练的公式网络，也不能唯一确定另一套内部算法 |
| 噪声要区分进入动力学还是进入观测 | 现有双噪评测、回归残差结构、公开辨识理论 | 预测、去噪、参数恢复应分开评分，不能共用一个“噪声鲁棒”结论 |

以上项目事实均以 [冻结实验汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)、[训练评测汇总](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/summary.md)及后附逐项源文件为准。

## 二、证据范围与当前进度

### 2.1 两轮材料如何合并

第一轮材料是 [Notion《gemini建议一》](https://app.notion.com/p/gemini-427b41f6f15280cb997df6b79ee7ca1c)。本轮重新读取后，其最后编辑时间仍为 2026-11-29T03:59:38.279Z。上一轮审查拆出的 **121 项**全部保留，编号为 R01–R18、N01–N30、G01–G26、Z01–Z36、P01–P11。

第二轮材料是用户上传的 52 页 PDF《二阶动力系统中的上下文学习：何时“下一步预测准确”才能保证学到了真实动力学？》。这里的页码指 PDF 物理页码。它内部还分两段：第 1–29 页前半声明未直接读取十个附件；第 29 页中段起又声明已核验附件，并新增逐种子数值、机制解释和不同的实验排序。两段不能自动合成一次统一、已完成的实证核验。本报告逐项回到仓库核对；只在 PDF 中出现的补充算例明确保留其来源身份。

本轮重新检查实验分支，提交仍为 **`68dfcbe609d47c9437132970b9fb252772a807f4`**。因此新变化主要是对证据的理解与核对，不是项目又完成了一批训练。

### 2.2 已经做过什么

| 模块 | 完成内容 | 不能据此声称的内容 |
|---|---|---|
| M1：归一化与周期兼容性 | 288 个周期扫描；source 目标兼容 288/288，raw 兼容 96/288 | “兼容率”不是预测准确率；不能说全部模型已有同幅度优势 |
| R1：单遍恢复与重放 | 20 个参数点；预测、算子误差、同历史 OLS；同快照三类重放 | 这组根为 1 与 ρ，通常趋于非零常量；不是 20 个状态都衰减到零的系统 |
| M2：共享几何 | 288 条轨迹；预算、短前缀、失配与能量扰动比较 | 预算成立不等于每个有限样本误差都更小；288 也不是神经网络测试轨迹数 |
| M3：深度与精度 | 380 个配置；19 个配置至少一次 FP64 等价检查失败，集中在 T=64/source/η=1 | 不能把中间误差、终点误差、溢出、数学不收敛混称为“崩溃” |
| 正式神经训练 | 7 种模型 × 2 个训练臂 × 5 个种子，共 70 次；此前有 84 次调参运行 | 5 个种子可观察稳定性，不能证明优化动力系统的局部吸引域 |
| 长度、干预与噪声评测 | T=16/32/64/128；λ 与 shifted 通道；T_CONST 的过程/观测噪声及不同目标 | 还不是冻结全空间算子恢复证书，也不是长时间闭环 rollout 可靠性证明 |

训练实际抽取 **16、32、64** 三种长度；T=32 的 tail-8 是主选择/汇报窗口，不是唯一训练长度。标准 Transformer 用固定正弦绝对位置编码，位置缓冲区覆盖当前 T=128 评测。因此“位置越界”只能指超出训练位置分布，不能说程序索引越界或位置向量不存在。主评测使用真实历史逐步预测（teacher forcing），不是让模型不断吃自己的输出。

训练族为

\[
x_{t+1}=a\tau(Q-I)x_t+a^2Qx_{t-1},\quad Q\in O(d),\quad d=4,\ \tau=0.4.
\]

T_CONST 取 a=u=1；T_VAR 的 a 为 0.98、0.995、1，初态幅度 u 为 0.5、1、2。对可逆 a>0，伴随矩阵满足 \(C_a=aD C_1D^{-1}\)，\(D=\operatorname{diag}(aI,I)\)；由于 \(C_1\) 在共享度量下正交，**训练族各模态的特征值模同为 a**。它的阻尼不是 R1 中快慢模态谱隙的直接复制。这个区别会影响恢复与长度外推的归因。[训练数据定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py) · [模型定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py)

### 2.3 原来的“四层”是什么，现在到哪里了

| 层级 | 人话解释 | 理论进度 | 实验进度 |
|---|---|---|---|
| L1：沿轨迹预测 | 接着眼前这段历史，下一步能否答对？ | source 累计误差预算在对应目标和自核条件下成立 | M1/M2/R1、主训练和长度面板已做 |
| L2：可见空间恢复 | 把学习结果冻结，在历史真正涉及的方向上是否都答对？ | REC-07 有一般目标相关判据；固定守恒正交轨道的精确 source 可借平稳纯点谱得到可见投影极限 | 部分 R1/replay 验证；一般神经网络的统一冻结探针尚缺 |
| L3：指定完整算子恢复 | 连历史未充分检验的方向，指定的 W_g 是否也恢复？ | 可拆成静态不可见部分和动态更新部分；单壳指数特征可能存在严格静态缺口 | R1 有动态失败证据；表示层与物理算子层的探针需补齐 |
| L4：完整算子的定量恢复率 | 为把完整 W_g 误差压到指定值，需要多少样本？ | REC-10 与有限维激励条件建立联系；不能越过 L3 的静态缺口直接许诺趋零 | 尚缺覆盖主系统族、明确激励常数和噪声条件的统一验收 |

**L4 仍是定量恢复率，不是计算深度或算力。** 深度、精度和成本另列。REC-07/REC-10 已有研究补证，REC-06 已有修正后的对称 Fock 候选；目前需要作者复核和版本同步，不能写成“都没做”，也不能写成“已经定稿”。[恢复补证](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) · [项目状态](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)

## 三、从第一性原理把问题拆开

### 3.1 首先说明我们究竟想恢复什么

设 \(z_t=(x_t,x_{t-1})\in\mathbb R^{2d}\)，无噪动力学为 \(x_{t+1}=Bz_t\)。至少有三个不同对象：

| 对象 | 含义 | 常见误读 |
|---|---|---|
| 物理矩阵 B | 真正控制系统下一步的线性规律 | 把某个核表示恢复失败，误读成物理规律无法辨识 |
| 特征空间算子 W_g | 在选定特征 Φ 中实现目标函数的指定表示 | 忘记许多算子可以在已见轨道上输出相同，壳外却不同 |
| 训练网络的函数 f_θ(C,z) | 给定上下文 C 和查询 z 时实际输出的函数 | 凭少数输出或通道干预，就给它指定唯一内部算法 |

物理 B 可以在充分、精确的历史上由线性模型识别；一个更宽的指数特征模型仍可能选择壳外不同的延拓。这两个事实能够同时成立。

### 3.2 为什么轨迹上误差小不够

先冻结一个线性估计 \(\widehat B\)，令 \(E=\widehat B-B\)。在 n 个测试方向上，

\[
\frac1n\sum_{i=1}^n\|Ez_i\|^2
=\operatorname{tr}(E\Gamma_nE^\top),
\qquad \Gamma_n=\frac1n\sum_i z_iz_i^\top.
\]

如果 \(\lambda_{\min}(\Gamma_n)\ge\mu>0\)，则

\[
\|E\|_F^2\le \frac{\frac1n\sum_i\|Ez_i\|^2}{\mu}.
\]

这就是“预测误差可以推出算子误差”的一条干净条件：**同一个冻结估计、足够覆盖且不过分扁平的测试方向、明确的线性假设。** 若样本都越来越短，或越来越挤在一个方向，预测误差可以很小，矩阵在其他方向却仍然很错。若每一步都换一个估计 \(\widehat B_t\)，也不能直接把各步误差拼成上述同一 E 的证书。

这是线性代数恒等式，不需要五条笼统的“当且仅当”。在非线性网络中，有限个基向量测试也不足以证明全局线性；还要查加法性、幅度缩放、随机组合及其他方向，并把结论写成经测试区域内的功能证据。

### 3.3 把静态缺口与动态缺口分开

在目标可由 Hilbert–Schmidt 算子 W_g 表示、零初始化、精确 source 更新的相应条件下，设 S 为整条历史特征的闭线性张成空间。每步只沿已见特征更新，故 W_NΠ_{S⊥}=0，两项由此正交，可写

\[
\|W_g-W_N\|_{HS}^2
=\|W_g\Pi_{S^\perp}\|_{HS}^2
+\|W_g\Pi_S-W_N\|_{HS}^2.
\]

第一项是**数据在该表示中没有检验到的部分**；第二项是**可见部分还没被学习规则学好**。二者对应不同改进：补方向、改变表示或加入结构先验，针对第一项；改善样本利用、重放、增益和更新顺序，针对第二项。增加求解深度不能自动填补第一项。

单能量壳指数特征的 Fock 缺口属于指定表示的问题；R1 的单遍投影失败主要展示动态问题。两者可以共同支持“预测与恢复有区别”，但不能合并成同一条机制。

### 3.4 归一化之后，算法到底在拟合什么

用一个共同写法说明：设特征为 Φ_t，自核 κ_t=‖Φ_t‖²，算法每次尝试满足的标签为 h_t。完整归一化投影更新是

\[
W_t=W_{t-1}+\frac{(h_t-W_{t-1}\Phi_t)\Phi_t^*}{\kappa_t}.
\]

第一件事不是问这步“会不会下降”，而是问：**是否存在一个符合我们算子类别与范数要求的固定 W，使所有合法输入都满足 WΦ_t=h_t？** 不存在时，反复更新也未必能让所有约束一起满足；有一个解时，还需问历史是否确定了它，以及更新是否会到达所指定的那个解。

在本项目所比较的 source 规范下，h 是原物理标签；对应 raw 规范拟合的是 κ_t 乘标签，最终读出另有相应除数。若 Φ 是有限维线性特征，κ_t 随输入幅值变化时，κ_tBz_t 一般已不是线性特征能表达的目标。M1 的周期不相容与倍频正是可检验的后果。恒自核时两规范可在匹配尺度与步长后对应，但不能把这件事推广到变范数轨迹。

| 做了什么归一化 | 首先需要检查什么 | 它不能自动保证什么 |
|---|---|---|
| source 的自核归一与对应标签/读出 | 实际拟合 h 是否还是物理目标，目标是否属于特征空间 | 全空间恢复、有限样本快收敛 |
| 整个三角方程左右两侧同步正行缩放 | 固定点是否保持，移位头与 BOS 是否匹配 | 相同深度输出相同、对所有合法核都没有暂态 |
| 将状态单位化 | 幅值是否作为独立信息保存，目标如何还原 | 若丢失幅值，不能由相同单位方向恢复不同大小的线性输出 |
| 输出加一次齐次外包装 | 参考尺度和查询协议是否一致 | 只能约束同一射线；角向偏差、非加法性与错误方向仍可能存在 |

持续误差也至少分五类：**目标超出表达范围；数据只约束部分方向；在线更新未用好已有方向；噪声改变可预测部分或使信息不足；有限深度与浮点只算出了近似解。** 对应修复不同，不能统一叫“训练还不够”。[归一化与恢复正式实验](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)

### 3.5 四个迫切问题怎样连在一起

```mermaid
flowchart TD
    A["确定目标、特征和观测信息"] --> B["数据是否足以辨识目标"]
    B --> C["在线更新是否收敛到目标"]
    C --> D["有限深度与浮点计算是否可靠"]
    D --> E["换长度、方向、尺度后是否仍可靠"]
    N["噪声进入动力学或观测"] --> A
    N --> B
    N --> C
```

这张图给出检查顺序，不是说研究必须全部串行。廉价的长度干预和噪声基础核验可以并行；但解释结果时，必须知道自己检查的是哪一层。

## 四、四个迫切问题的具体判断

### 4.1 数值稳定性：先分清问题本身与求解方法

Gemini 第一轮提出覆写、行缩放、松弛、分块求解，第二轮强调 A5 的巨大中间值。两轮共同的正确提醒是：**精确数学下有限步到解，并不保证逐层浮点实现可靠。**

不过，“源核方程本身病态”“当前迭代放大中间量”“双头计算发生相消”“实际输出不准确”是四个不同命题。单位特征的下三角 Gram 系统已有 \(\|L^{-1}\|_2\le2\) 一类界；这不等于条件数与长度无关，但足以说明不能只凭一个巨大中间值就断定目标方程不可可靠求解。

M3 的 A5/T=64/L=31 中间残差为 \(\binom{62}{31}=465428353255261088\)，FP64 与 FP32 最大坐标算术差分别为 161 与约 \(7.07\times10^{10}\)。这些数值证实实现有严重中间误差。它没有超过 FP64 的数值范围；超过 \(2^{53}\) 只是不能精确表示每个整数。原始报告还显示 L=63 时两条 token 实现回到正确末值 1。因此不能写“FP64 溢出”，也不能把中间失真一概写成终点失败。[M3 结果及逐项原件见后表]

建议每种实现同时报四个量：**方程残差、相对高精度固定点的误差、中间最大幅值、最终物理预测误差**。同一目标的稳定求解方法，必须和改变学习目标或增益的方法分开。

| 方案 | 是否保留相同固定点 | 本轮建议 |
|---|---|---|
| 匹配的整行缩放 / row(source) | 正行缩放同时作用方程两侧时保留 | 第一优先级；另检查真实目标误差与长度，不把最坏谱界直接当实际误差 |
| 严格过去掩码、预测槽覆写 | 正确实现下可保持代数目标 | 第一优先级；能减少特定相消，但不消除所有中间增长 |
| 改变在线增益 ω 或加泄漏 | 通常改变有限历史学习结果 | 作为新的统计学习规则评估；与求解步长 η 区分 |
| 分块直接解、稳定三角求解 | 可以针对同一线性系统 | 先作参考实现；若要转成架构贡献，须另算层数、通信、内存及误差 |
| Chebyshev、DeltaNet/MBH/MXR 等 | 依实际构造而定 | 先保留为后续；非正规性、无限维特征与标准 Attention 实现条件不能跳过 |

**数值稳定不是“所有长序列都能预测好”的承诺。** 它保证的是：我们更可信地计算了某个指定算法；算法本身还可能有统计偏差或表示缺口。

### 4.2 收敛：到底是哪一个量，随着什么增加而收敛

至少需要分四个问题：

| 增加的量 | 研究对象 | 当前能说什么 |
|---|---|---|
| 上下文样本数 N | 在线 W_N 是否趋于可见投影或完整 W_g | 已有条件性理论、守恒轨道结论和 R1 反例；一般阻尼/含噪族仍需条件 |
| 计算深度 L | 固定上下文的迭代是否解出指定固定点 | 固定 T 的收敛与对所有 T 一致的深度复杂度不同 |
| 训练更新数 K | θ 的优化是否找到某种解 | 70 次有限训练给经验表现；没有证明标准网络的优化收敛或吸引域 |
| 观测数量/重复次数 | 统计估计是否一致 | 取决于激励、噪声、独立信息增长；不能只看时间轴变长 |

R1 同快照结果仍值得放到主文：算子误差由 0.487149 出发，32 次早期交替重放降至 0.022693；早期分块为 0.390121；末期交替仍约 0.487149。它把“选哪些方向”和“按什么顺序用”部分分开了。但这一结果是一维物理状态、二维伴随空间的具体例子。高维需要说明欲恢复的误差子空间、样本秩与条件数，不能只写“样本数达到 2d 就充要”。

如果已知动力学受共享 Q 结构约束，辨识物理 Q 所需秩条件又可低于任意 \(d\times2d\) 矩阵。结构先验、指定初始误差与“对任意初始误差保证恢复”不能混用。

第二轮的“严格衰减 + 两个不同模长 + 张满 ⇒ 单遍一定有正的算子误差极限”也需要修正。特定初态可能在第一步就让目标与更新方向对齐，或者早期正交方向已消去误差。二维证明需保留首步目标法向分量非零、所有相邻余弦非零及其乘积为正的条件；高维证明还需核对实际前缀留下的横向误差。后附审计给出可精确核算的反例。

同时，本轮得到一条值得保留的正向推导：对实际共享族固定 Q、a>0 和非零初态，在无噪、线性特征、精确算术、每步除以输入平方范数的完整 source 投影下，单遍估计可在该轨道张成的可见空间上按窗几何恢复。去掉共同阻尼并白化后，每个满秩窗口都是首个窗口的正交旋转；映回原坐标再单位化仍有统一正下界。只有可见空间为整个伴随空间时，才得到任意线性目标的全空间恢复。速率依赖系统与初态；它不自动适用于指数特征、浮点下溢或训练网络。这是可复核的理论推导与实验预言，尚待作者并稿审阅。

### 4.3 噪声：既要问目标变了没有，也要问信息还够不够

**过程噪声**：状态本身受到新的随机扰动。对固定真实 B（或条件于 B 的 oracle），若状态可准确观察、当期创新相对于历史均值为零，Bz 是条件均值预测；未知系统的 ICL 只条件于提示时，还含对 B 的估计不确定性。常增益会持续吸收噪声，衰减增益可能减小方差，但速率还要看激励强度和增益常数。任何 \(c/t\) 都自动得到算子 MSE \(O(1/t)\) 的说法不成立。

**观测噪声**：看到的是 \(y_t=x_t+v_t\)。用 \((y_t,y_{t-1})\) 回归 \(y_{t+1}\)，误差项包含 \(v_{t+1}-A_1v_t-A_2v_{t-1}\)，与回归量相关。这就是 EIV；普通 OLS 可能偏，但其偏差公式依赖噪声独立性、平稳性和矩条件，不能直接套给所有 Ridge/CKD。[Söderström 等原始来源见文献审查；Kuang–Lin 的连续时间边界见后表]

预测目标还要单列：带噪下一观测、真实递推的条件均值、下一时刻干净潜态、物理参数 B，四者不是同一道题。已知系统、线性高斯设定下的 Kalman 预测是重要 oracle；一个未知系统的 ICL 模型还要识别系统参数。低预测误差不等于“就是某个收缩 Kalman 增益”，也不等于不能同时进行参数估计与滤波。[Goel–Bartlett 原始论文](https://arxiv.org/abs/2312.06937)

更紧迫的一点是：**严格稳定、没有持续驱动的单条轨迹，后期信号越来越弱；固定强度测量噪声不会跟着消失。更长的尾巴未必带来越来越多关于原动力学的信息。**

一个最简单的核对是 \(y_t=\rho^t x_0+v_t\)，\(|\rho|<1\)，已知 x₀，独立高斯测量噪声方差为 σ²。关于 ρ 的 Fisher 信息为

\[
\mathcal I_N(\rho)=\frac{x_0^2}{\sigma^2}\sum_{t=1}^N t^2\rho^{2t-2}
\longrightarrow \frac{x_0^2}{\sigma^2}\frac{1+\rho^2}{(1-\rho^2)^3}<\infty.
\]

这是本报告的解析说明：时间延长了，信息却可能饱和。它提示我们不能承诺 IV/BCLS 在原协议下无条件一致。相关方法需要有效工具变量、协方差知识、非退化矩条件，或更多独立的激励/重置轨迹；去偏不能凭空制造信息。

现有 1%、5% 噪声是相对于训练坐标 RMS 的强度，主要在 T_CONST/T=32 测试。下一步应把“固定绝对观测噪声”和“随状态幅度缩放的噪声”分开，不然所谓长度影响可能被 SNR 定义偷偷改变。

### 4.4 长度外推：现象明确，机制还没有定案

这是当前最适合先做廉价诊断的实验问题，因为已有 70 份训练权重。正式数据中，T_VAR/raw/T=32→128：逐轨迹平均 NMSE 从约 0.01555 到 39.9366，能量加权 NMSE 从约 0.011785 到 1.43722，种子平均 RMSE 从约 0.0459 到 0.3995。三个量都变差，足以排除“只有指标幻觉”。

但表中 RMSE 是 **mean_run_rmse**。把它先取种子平均再平方，不等于先算所有样本的 MSE 再平均。按原始逐种子 MSE 复算，pooled MSE 约从 **0.00210761 增至 0.16133904，增长 76.55 倍**；不是 PDF 直接平方均值所得的 75.8 倍。

可以做一个透明的代数分解。令 M 为平均原单位 MSE，E 为平均目标能量，H 为逐轨迹平均 NMSE，C=H/(M/E)。则

\[
\frac{H_{128}}{H_{32}}
=\frac{M_{128}}{M_{32}}\frac{E_{32}}{E_{128}}\frac{C_{128}}{C_{32}}
\approx76.55\times1.593\times21.058\approx2568.14.
\]

它说明原单位误差、目标能量与等权归一汇总都参与了倍率变化。**这是记账恒等式，不是三种机制的因果贡献率。** 误差与能量可能相关；“小分母解释了 21.1 倍”需要改成“两个汇总口径的相对放大为约 21.1 倍”。

进一步按实际 (a,u) 分层，T=128 的低能配置 (0.98,0.5) 与 (0.98,1) 占 2/9 轨迹，却贡献约 89.06% 的总宏 NMSE；同时九个配置的平均分数相对 T=32 **全部变差**，最温和的 (1,2) 也约增加 73.94 倍。这说明不只是两个低能条件格退化，宏指标的贡献又高度集中；各格内究竟多少条轨迹恶化，仍需逐轨迹配对，不能从条件均值推出。该分层也不是按逐轨迹实际能量排序的四分位，二者不能混称。

T_CONST 中 raw 的 NMSE 从 T=64 约 0.005345 上升到 T=128 约 1.1486；prepared、pair 也显著变差。共享 G 能量守恒，排除了阻尼导致尾部信号系统性衰减这个解释；它不意味着每个输出尾窗的欧氏能量完全相同。tied_exact 在 T_CONST 改善，但在 T_VAR 的宏 NMSE 从 T=64 约 0.26685 到 T=128 约 0.36013，能量加权值却改善。因此不能笼统写“绑定 CKD 在所有口径单调改善”。[逐长度原表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv)

接下来应区分位置、可见历史数、状态分布、计算深度四项。NoPE 和 log-length 温度是可检验方案，不是已证实修复；它们的先行工作支持提出对照，不能直接解释本项目。尤其不能将两项一起改变后，把改善归因给其中一项。[Chiang–Cholak §5.3](https://aclanthology.org/2022.acl-long.527.pdf)

## 五、两轮建议合并后，哪些采纳、哪些收窄

| 议题 | 第一轮重点 | 第二轮变化 | 合并评价 |
|---|---|---|---|
| 预测与恢复 | Fock 静态缺口、跨壳 Bessel 曲线 | R1、早期重放、冻结探针成为中心 | **优先采纳**；静态表示缺口和动态更新缺口分别证明 |
| 归一化 | raw/source、整行缩放、单位化丢幅度 | 三倍频、目标兼容性、共享度量 | **作为理论前置条件**；不能只把归一化当数值小技巧 |
| 共享几何 | 强调单壳缺口及多壳修复 | 强调二阶结构、滞后噪声与统一预算 | **保留并精化贡献**；预算不保证有限样本胜出，线性核和结构 OLS 是必要对照 |
| 数值实现 | 覆写、松弛、分块、MBH 等较多方案 | “无归一化不可扩展，只能 row” | **采纳问题，收窄排他判断**；先完成同固定点的小比较，再决定是否扩架构 |
| 收敛条件 | PE、有效序列、衰减增益 | 五条件 iff、谱隙不恢复、2d 探针 | **重写为条件命题**；删去不成立的必要性和无条件结论 |
| 过程噪声 | 能量恒等式、松弛、衰减、早停 | 与 EIV 对照 | **优先补基础理论**；固定增益噪声项不是普遍算子误差下限 |
| EIV | 偏差、IV、Kalman、延长 lag | 长时衰减 OLS 变差、BCLS/IV 修复 | **方向正确但需信息条件**；不能承诺“越长必越差”或“换 IV 必一致” |
| 长度外推 | 少量长度相关数值建议 | 滑窗、位置平移、NoPE/log(t)、循环深度 | **优先复用权重做拆分干预**；先定义接口与公平对照，再小规模补训 |
| 神经机制 | 功能干预显著分化才提类 CKD | 直接宣称“根本没学 CKD”“跳过 CKD 到高阶算法” | **退回功能证据表述**；现有通道响应排除不了等价编码或其他实现 |
| 投稿和扩展 | 多条原创闭式定理、很低成本、录用骨架 | 双重分离首页图、两命题三实验 | **保留组织方法，删除保证性承诺**；以已验证结果决定叙事与实验规模 |

## 六、理论工作建议：按重要性排序

### T0：统一对象、归一化与指标（最高优先）

先用一页定义表钉住 B、W_g、W_N、f_θ；写清 source/raw 的实际标签、特征和读出；区分在线增益 ω 与线性系统求解步长 η。把 L1–L4、teacher forcing/rollout、宏 NMSE/能量加权 NMSE/pooled MSE 统一。

验收不是“文字顺了”，而是任何图的纵轴、任何定理的目标、任何代码更新都能在这页找到唯一对应。它能直接避免两轮中最反复的误读。

### T1：形成一条窄而完整的恢复命题

以固定无噪系统、明确特征、明确读出为起点，连起来证明：可见空间是什么；实际更新趋向何处；冻结后哪些查询正确；哪些查询有可观测偏差。已有 REC-07 和守恒轨道工具可以复用；壳上球谐、Kaczmarz 有效性等先行结果必须明确署名。

对 R1 型谱隙例，保留精确投影乘积中的目标因子，排除“首次即恢复”“早期正交已经恢复”等例外，再给适用的下界。对当前训练族的等模阻尼，另查方向覆盖，不能搬用 R1 结论。

**可投稿贡献候选**是明确动力学条件下的预测—恢复边界及可检验后果，不是把经典提升或投影定理改写成新定理。

### T2：把数值实现与固定深度误差接到同一目标上

为一个可落地的 source 实现给出固定点等价、有限深度误差和浮点误差的分开控制。先解决实际需要的一条实现，不必同时发展四套加速架构。

新 PDF 的 row-softmax 谱半径下界，可保留为**最坏扰动方向**结论；需要另分析动力学实际标签及读出方向。A5 常值行归一在 η=1 时一层末位误差为 a/T，已经说明最坏误差传播范数的下界趋近 1，不等于每个合法预测任务都失败。一般非正规矩阵的范数本身还需上界，不能由下界代替。

### T3：补齐噪声的两条边界

第一条是准确观测状态、鞅差过程创新下的条件期望能量关系；第二条是观测噪声下哪些参数/预测目标可辨识，哪些信息条件缺失。先给条件明确的小命题和反例，再谈统一噪声框架。

衰减增益速率明确依赖 PE 与增益常数；“有限深度可减噪”先作为待验证的偏差—方差现象。非对称三角 Richardson 不应直接称为 Landweber 或引用其滤波结论。

### T4：条件化的长度结论

在诊断实验分辨机制后再立定理：若主要是位置分布，分析位置方案；若主要是固定迭代深度，分析真实目标方向上的 L(T)；若是振幅/SNR，分析尺度与噪声协议。不要先选一个热门长度理论，再把实验解释塞进去。

## 七、实验工作建议：先用最小比较回答最重要的问题

以下是下一步设计，不是本轮已经执行。核心推理阶段可复用已有权重；更改模型并重训的部分另记预算。按可回答问题而非“预计几分钟”安排。

| 优先级 | 最小实验包 | 需要保持不变/单独改变什么 | 必须报什么 | 什么结果会改变判断 |
|---|---|---|---|---|
| P0 | 原始统计与目标清单固定 | 同一提交、同一轨迹、同一尾窗与权重 | 原单位误差、两种 NMSE、按 (a,u) 和实际能量分层 | 聚合口径变化不能被误称为模型机制 |
| P1-A | 同固定点数值核验 | source 原实现、覆写、匹配 row；高精度/直接三角解参照 | 求解残差、实现差、中间幅值、真实预测；T 与精度 | 若误差主要来自实现，先修实现；若稳定后仍有偏差，转向目标或统计 |
| P1-B | 冻结上下文的方向与尺度探针 | 同一 C；query-only 缩放与 C+query 同缩放分开 | 正交方向、随机线性组合、加法性/齐次性、最坏方向；线性/结构 OLS 对照 | 同壳通过但跨壳失败支持局部延拓问题；不能凭少量点给全局证书 |
| P1-C | 现有权重长度干预 | 位置索引 × 可见历史；同一物理尾段；一致 BOS/lag/归一尺度 | 每种子配对变化、T_CONST 与 T_VAR、同物理尺度误差 | 位置重置救回、短历史救回、两者均不救回，分别改变机制假设 |
| P2-A | 等模与谱隙的恢复对照 | 同主衰减率、已知方向条件数；含实际训练族；零初始化实测与人工匹配初误差的机制对照分开 | 归一/未归一、早期/末期重放、秩、最小奇异值与相对初误差 | 归一后等模成功而谱隙失败，才支持方向退化区别；特殊初态单列 |
| P2-B | 双噪与信息增长对照 | 固定绝对 σ；单条严格衰减、持续驱动或多次独立重置分开 | 带噪预测、条件均值/clean target、干净冻结探针、参数误差；OLS/Ridge、合规 IV/BCLS、oracle | 如果去偏只在有持续信息时有效，应写成条件边界，而非失败方法排名 |
| P3 | 有证据支持后的小规模修复训练 | NoPE × log(t) 拆成 2×2；训练长度匹配；深度再单独改变 | 同预算、多种子、短窗回归和长窗提升 | 单项修复可重复、且不牺牲主目标，再决定并入论文 |

### 7.1 长度实验怎么防止“同时改了好几件事”

对同一 T=128 真值尾段，至少比较：完整历史/原位置；固定短历史/原绝对位置；相同短历史/重置位置；保留位置和 token 布局但屏蔽部分历史。成对查询的相邻状态不能在截断边界丢失；prepared 特征的归一尺度、BOS 与移位通道要保持定义一致。

仅把前 32 步平移到位置 97–128，会同时改变状态时刻与位置时刻的对应；它是有用干预，但不能独立代替所有尾段实验。滑窗救回说明该干预组合有用，不自动证明唯一原因就是位置；滑窗未救回也可能来自状态分布、边界处理或训练外组合。

先得到这组功能证据，再决定补 NoPE、温度或循环深度训练。当前已训练长度含 64，不能把“加上 T_train=64”写成此前没做过的唯一补救。

### 7.2 冻结探针必须真的“冻结”

在 CKD/OLS 中可直接固定 W 或 B 再查询。普通 Transformer 要先约定 f_θ(C,z) 的只读查询接口，避免把换初态后的拼接边界当作新的动力学训练样本，也避免泄露查询的答案。

“固定 C、仅缩放 z”检验同一个读出；“C 与 z 一起缩放”检验整个适应过程的尺度等变。这两项都值得测，含义不同。后一协议的状态与标签按 c 缩放，平方能量通道按 c²，其他派生特征按其定义重算；每个查询独立复位，不回填查询答案。普通非线性网络通过 2d 个基向量，只能说明这些点通过；加法性、随机混合、径向多尺度应作为独立检查。若最坏方向使用真 B 选择，标为 oracle 诊断；非线性有限搜索只报告已测最大误差。

### 7.3 噪声实验必须有公平的 oracle

Kalman oracle 使用真实系统参数与噪声模型，标为带额外知识的参照；不能把它与未知系统学习器的差全部归因于算法劣势。去偏方法若使用真实测量噪声协方差，也要显式标注。只测无噪训练权重的噪声测试，回答的是零样本鲁棒性；不能据此说“含噪训练自动学会了滤波/IV”。

P2-B 先做小网格，确认目标、工具变量与信号条件，再扩大 T、σ。对严格衰减的单条轨迹，应允许“信息有限，各方法都不能持续改善”成为正常结论。

## 八、论文叙事与主图如何调整

我赞成保留两种区分：**预测准确不等于指定算子恢复；一种网络可以执行某算法，不等于普通训练必然学到该算法。** 第二句是证据要求，不应直接改成“标准 Transformer 根本没学 CKD”或“已经跳到 Newton/KRR”。

输入 λ 置换的平均归一平方输出变化约为 tied_exact 0.2940、prepared 0.004215；差异很大。两者都是训练后的模型，tied_exact 的区别在于初始化时按 CKD 公式指定。该指标是相对完整输入预测的平方输出变化，再按目标能量归一；**不是干预后的 NMSE**，也不是唯一内部算法的测量仪。逐种子正式表重算 T_VAR 的相关系数为 tied_xavier −0.8980、prepared +0.8834；与 PDF 的 −0.9526、+0.8668 不同。五个点的相关图只能作探索性说明，不能据此划分“算法相区”。[干预逐种子表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv) · [主分数逐种子表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/formal_seed_nmse.csv)

第二轮第36页也明确保留了“全局算子还是壳内插值尚待裁决”的问题，这个判断应采纳。摘要、第39页和引言中更强的“完全不同算法”“跳过CKD逼近高阶求解器”措辞，宜收回到这一证据强度。

主图建议先把已经最扎实的 R1/重放证据放清楚：分开的预测误差和算子误差坐标，附同快照三种重放。两种误差单位和归一化不同，不将它们的数值差直接宣传为“精度提高十个数量级”。另一块画 T_CONST 长度曲线，训练范围标为 16/32/64，并给逐种子点；T_VAR 的能量分层作为补图或并排小图。

冻结探针若补齐，可升级为主图的关键部分；完成前不能画成已有实测。每个面板注明系统族，不能让 R1、M2 和神经训练看起来是同一组样本。λ 散点最多作功能差异补充，不承担整个机制判决。

## 九、我们目前最需要改进的地方

1. **对象与证据还没有完全对齐。** B、W_g、冻结读出、网络内部算法经常在一句话里切换，这是误读的主要来源。
2. **已有强结果尚缺一条完整连接。** 预算、恢复反例、共享几何、实现和训练都有材料，但需在同一合法系统与同一查询协议下连接起来。
3. **对失败原因的识别落后于现象测量。** 长度退化已充分值得重视，位置、历史窗口、幅度和深度的拆分还没完成。
4. **噪声的评价目标与信息条件需更细。** clean/label、条件均值、参数识别、oracle 权限不应混写。
5. **研究证明、候选推导和可发表主张要同步。** 正确的新解析推导需要复核并稿；文献中的经典部分、项目新增条件和未证猜想应有明确归属。
6. **扩展方向要有进入条件。** MBH、DeltaNet、Mesa、循环架构、多 lag、Huber、遗忘都可保留；只有能回答当前主线缺口时再投入。与此同时，已有 70 份权重应先被用于更有解释力的检验。

可以先把以上工作做成一个小而完整的结果：**在明确的二阶系统和观测条件下，说明预测何时足以支持恢复、何时不能；用冻结探针看见差别；用可靠实现确认差别不是算错；再以长度和噪声实验界定其适用范围。** 这比堆积更多模型或声称已经找到通用修复，更接近当前证据能够承担的研究贡献。



---

<a id="source-r01"></a>

# R01｜恢复与几何审计：候选推导与逐项评价

原始来源：本项目 2026-11-29 至 2026-11-30 建议审计。

# 二轮报告逐项核查 · 收敛、恢复、二阶结构与几何

本分表含 C01–C39，ID 按物理页首次出现顺序排列。页 1–29 上半的版本 A 以提问摘要及另造算例为依据，页 29 下半至 45 的版本 B 改称逐一核对附件，并重排命题与实验。页 46–52 为公共引文。以冻结 SHA `68dfcbe609d47c9437132970b9fb252772a807f4` 的项目结果表作一手实测，按已出版论文或预印本各自范围作理论对照。参考条目 18 仅写 `unknown_url`。第 12 页图中两处机器精度、两类衰减和第 22–23 页分支条件等均经页面图像核对。另造算例可从数学独立复算的部分另标出。以下“已证明”仅指给出的推导，项目候选附录保持待作者审阅状态。

### 哪些数可用作同一证据

| 证据单位 | 可进入正文的结果 | 必须同时写明的限制 |
|---|---|---|
| R1，20 个标量参数点 | 399 个已揭晓标签后，自然下一步绝对误差最大 4.78×10⁻¹¹，冻结系数谱误差 0.121461–2.010443，同历史 OLS 最大 5.99×10⁻¹³ | 一根为 1、一根为 ρ。次模态与转角消退，状态趋向非零常数。不能称这些点靠输入振幅趋零预测 |
| R1，同一标量锚点、额外 32 次更新 | 初始 0.487149，早交替 0.022693、早分块 0.390121、末交替 0.487149 | 早期两臂样本多重集、总更新数、最后方向均匹配。早晚对比同时改变方向内容与快照对齐 |
| M1，288 个周期/相位/振幅格 | 仿射 raw 目标相容 96/288，source 288/288；另有定向 P6 零点 | 不是 288 个未见系统或准确率。P6 指定分母 64、相位由低到高走过 π/6 时，首残差由负穿零变正 |
| M2，144 个保守测试系统 × 2 个独立初态 | 288/288 条守预算，最大能量漂移 1.27×10⁻¹³。5184 个冻结 lag-1 配对达到理论下界约束 | 这些配置不是 5184 个独立系统。短前缀与度量错设两处幅值以正式表为准，见 C35/C36 |
| 正式训练，两个组各有 128 个未见 Q | 恒能量主测试 1024 条，变能量 9216 条；按条件、方向、系统及种子聚合 | 同模阻尼生成族不同于 R1；p18 另造的 288 条衰减模拟也并非正式长度面板 |

来源：[M1/R1 正式结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)、[夹角事后复核](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/replay_angles_001/summary.json)、[M2 正式结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md)、[正式训练的实验单位](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)。

### 命题 1 中可保留的证明

写 zₜ=(xₜ,xₜ₋₁)，νₜ=zₜ/‖zₜ‖≠0，Pₜ=I−νₜνₜᵀ，Eₜ=W−Wₜ。要求固定无噪线性目标、完整步长、每次更新前读出。此时 Eₜ=Eₜ₋₁Pₜ，Eₜνₜ=0。两块互相正交，Frobenius 范数平方之差即 ‖rₜ‖²/‖zₜ‖²。求和得到能量预算。对某个 W，预算饱和等价于该 W 的误差消失。只有对所有目标行都饱和时才是序列有效。如果 κₜ=‖zₜ‖² 无统一上界，先得到的是归一化残差趋零。单步界与 d=1 等号见 C24。

d=1 时，uₜ 是 νₜ 的单位法向，Pₜ=uₜuₜᵀ。零初始化给 ‖E_T‖=‖Wu₁‖∏_{t<T}|νₜᵀνₜ₊₁|。要保证极限严格正，须首因子非零、没有相邻正交，且 ∑ₜ(1−|νₜᵀνₜ₊₁|)<∞。实根谱隙与非零主分量给末项可和。项目锚点 x₀=3/10、x₁=1、W=(6/5,−1/5)，前两输入行列式 329/500，首投影保留正误差。真实轨迹 xₜ=47/40−(7/8)5⁻ᵗ 给一个可计算的正极限 0.4871488244649379… 。这已证明“存在可辨识轨迹使单遍算法失败”。[项目恢复章 §6.2](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)

**针对 p22 的反例。** 令 r₁=1/2、r₂=1/4，W=(3/4,−1/8)，取 (x₀,x₁)=(−1,6)。则 xₜ=25·2⁻ᵗ−26·4⁻ᵗ，两个特征模态有非零分量，且两极点实、正、互异、严格小于 1。z₁=(6,−1)=8Wᵀ，z₂=(37/8,6)，det[z₁,z₂]=325/8，⟨z₁,z₂⟩=87/4。对 t≥1，xₜ>0，故以后相邻 zₜ 两分量均正、夹角不正交。零初始化下 W₁=(Wz₁)z₁ᵀ/‖z₁‖²=W，首步已恢复。第22页的明确条件“相邻永不正交”以及第40页引述的相同条件对此例均满足。缺少的假设是 W 对首方向法向的作用非零。此例不损害 R1 已核实的存在性主张。

**针对 p22、40 的尾积推论。** 令 V 为主不变空间，Q⊥为其欧氏正交补投影，不要求快不变空间本身就是正交补。当 α_s=‖Q⊥ν_s‖ 可和时，从 t₀ 起令 v∈V⊥ 为单位向量，x_{t₀}=v，x_s=P_s x_{s−1}。有 ‖Q⊥x_s−Q⊥x_{s−1}‖≤α_s，故 ‖Q⊥x_T‖≥1−∑_{s>t₀}α_s>0。结论是尾段重新注入的某些误差保留下来。换回实际前缀，对某输出方向 h，令 w=E_{t₀}ᵀh，则可证明 ‖E_Tᵀh‖≥‖Q⊥w‖−‖w‖∑_{s>t₀}α_s。只有右端为正，才得此初始估计的不可恢复下界。

继续沿用上述两个极点，改取 (x₀,x₁)=(1,0)。z₁=(0,1)，z₂=(−1/8,0)，前两方向构成正交基，P₂P₁=0。两模态均有初始分量，系统可对角化、历史满列秩、尾段仍有严格正下界；整个序列却对任何目标有效。这一例只反驳“一般 d≥1 的尾积推出完整序列非有效”的分支，它没有“相邻不正交”假设；另一个实根例才用于带该假设的 d=1 指定目标结论。两种漏洞无需用数值精度来区分。

**重放。** 对冻结快照和同一组两样本，b=‖E_TP₁‖，c=|ν₁ᵀν₂|。在二维下，按 A,B,…交替 2K 步后为 bc^(2K−1)；按 A 重复 K 次、B 重复 K 次后为 bc。若 bc≠0，误差比为 c^(2K−2)。用早角 c=0.9095427012159679，得角 24.557767° 及 c³⁰=0.0581691602。项目原始结果精度下的末角为 7.692×10⁻²⁷⁹ rad，FP64 首次相邻共线发生在 N=27。固定样本在高维时，U=span{z_i}。循环整块在线性有限维将 U 分量几何消除，极限为 E_TΠ_(U⊥)。若初始误差已完全支撑在 U 上，m<2d 也可以恢复真实 W。应测这个理论余量，而非规定低于 10⁻⁶ 就推翻维数。随机按行平方范数抽样的 (1−κ_F⁻²)^K 是期望平方误差界，需要不同的采样协议。[交替投影 §1B](https://arxiv.org/pdf/1006.2047) [随机 Kaczmarz Thm.2](https://arxiv.org/pdf/math/0702226)

### 已知结构、同模阻尼与可观察的二阶增量

**三种秩问题。** 无结构 W 的唯一性要求行设计矩阵 Z 满列秩 2d。若只有轨内预测，任何目标在相同历史下都对 Span(Zᵀ) 内的查询给同一值；需查下一查询是否已在该空间。使用已知共享结构且 a=1 时，y+τx=Q(τx+x_prev)。d 个独立的 (τx+x_prev) 足够定 Q。反过来，对整个未知 O(d) 类，若这些向量未张满，可以取固定其张成空间、在正交补反射的 R，Q 与 QR 产生完全相同观测。已知 a>0 时用 y+aτx=Q(aτx+a²x_prev) 作相同论证。若另限制 Q 的类、未知 τ 或 a，需另行分析。三种秩判据给出不同范围的恢复保证。

**真实训练族没有 R1 类型模长谱隙。** C₁ 为 [τ(Q−I),Q; I,0]，满足 C₁ᵀGτ C₁=Gτ。令 O=Gτ^{1/2} C₁ Gτ^{-1/2}、D=diag(aI,I)，C_a=aDC₁D⁻¹=a S O S⁻¹，其中 S=DGτ^{-1/2}。对每个 a>0，全部特征值的模恰是 a。原始 Gτ 一般不为 C_a 保能，但 G_a=D⁻ᵀGτD⁻¹ 满足 C_aᵀG_a C_a=a²G_a。此处区分“全部模式共同阻尼”“不同模长导致方向锁向慢空间”和“结构写作增广矩阵”。[正式训练生成器](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

由此还有一个可检验的正向预测。在有限维 W 的**线性特征**模型上，令 yₜ=Oᵗy₀，取 q 个相继 yₜ 张成访问空间 V。后续任一 q 步块都是固定块整体经 Oᵗ 旋转，故在 V 内有同一个正帧下界。映回 Syₜ 并逐样本单位化，S 可逆且 ‖Syₜ‖ 有统一正上下界，因此原坐标访问空间仍具统一块激励。可从紧致性看窗口投影积在该空间上的范数严格小于 1，或用项目短窗收缩界。故逐步归一化 Kaczmarz 在其可见空间上几何恢复，另需可见空间等于全空间才恢复任意 W。该推导不涉及指数 RKHS 高阶次数和训练网络，不能拿来预言它们的全空间恢复。二维旋转 r S Rθ S⁻¹ 是直接特例，|sin∠(z,Cz)|≥|sinθ|/κ₂(S)，0<θ<π。固定步长规则的有效步权 η‖z‖² 会随 r²ᵗ 消退，故不能仅凭“阻尼”解释归一化单遍失败。

**伴随非正规性的边界。** 标量实根 λ,μ 的两特征向量为 (λ,1) 和 (μ,1)，夹角正弦正是 |λ−μ|/√((1+λ²)(1+μ²))。状态维度大于 1 时，取两个解耦坐标块、给第一块与第二块各配一个相近根。它们的物理模态 u₁=e₁、u₂=e₂ 正交，增广特征向量依然正交。即使两根相同也不强制跨通道共线。接近谱、特征向量基条件数、给定初态的 Hankel 条件数以及投影访问次序应分别测。正式核对仅确认 p14 列出的三个角；Hankel 的条件数倍率缺少可重建的起始系数。

**lag-1 下界。** 设 ‖x‖²=1/[2(1−τ²)]、‖v‖²=1/2，取 p±=(x,−τx±v)。两点均有 ‖p±‖²_G=1；目标为 −τx±Qv。固定同一历史 H，任何给两次相同当前 x 同一输出 g_H(x) 的预测器，其两点平均平方向量误差均为 ‖g_H(x)+τx‖²+‖v‖²≥1/2，且取 g=−τx 可达。按坐标平均的 MSE 须除以 d。若把不同过去传入隐藏状态，两个输出可能不同；此下界针对仅看当前 x 的任务接口，不能作为原始序列 Transformer 的下界。[M2 两 lag 冻结协议](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md)

### 冻结探针应回答的两个问题

| 量 | 比较对象 | 负面结果可否定的说法 |
|---|---|---|
| 查同一推断出的读出 | H 固定，每个 z 或 cz 独立从同一只读状态查询，比较 f_H(cz)/c 与 f_H(z) | 在这些方向和幅度上读出是一次齐次；对明确线性类，满秩探针进一步控制全空间谱误差 |
| 查跨提示尺度适应 | H 中状态与标签、查询、所有派生能量通道同步正确缩放，比较 f_{cH}(cz)/c 与 f_H(z) | 整套适应算法在这些提示上尺度等变 |

若将两步新初态附在 raw 流末端，第一步可能已被网络当作已揭晓的延续，从而把一条不存在的转移写入上下文。保持同一上下文应先定义只读查询或断点掩码，且验证该接口的合法基线和模型对照。若接口改变训练时的表示，应同步报告普通连续输入结果。同壳 G 正交单位基在白化坐标的最小奇异值为 1，原坐标的一般条件数是 √κ(G)。对固定线性 E 有 E=EZᵀ(Zᵀ)†，可用最小奇异值界。对一般网络，h(z)=z₁z₂ z/‖z‖²（h(0)=0）在两条坐标轴上恒零，对所有实数 c 满足 h(cz)=c h(z)，但 h(1,1)≠0。在二维线性目标上叠加 h 的一个坐标，全部基向量与跨幅实验仍可通过。建议用随机组合、加性及留出方向明确测量支持域；不把通过有限测试写成逻辑认证。

将整条同壳轨道乘一个固定 c，轨内所有自核仍相等，其共同值从 exp(βs²) 变成 exp(βc²s²)。对任意固定壳分别证明常对角，与在一条半径随 t 变化的轨道上使用同一常数不同。

完整单位圆上的指数 RKHS 最小范数延拓提供数值阳性对照。将核的方向第一傅里叶系数从 I₁(1) 换为 I₁(c)，对线性目标的相对误差为 |I₁(c)/(c I₁(1))−1|。这给出 p18 的四项数字；不能推广为任何同壳测试优秀的模型都须如此。[球面核谱](https://math.pku.edu.cn/teachers/yaoy/publications/MinNiyYao06.pdf)

### 公开引文及可迁移范围

- [Kwapień–Mycielski](https://doi.org/10.4064/sm148-1-7) 给平稳稠密单位序列的谱条件。[Haller–Szwarc](https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf) 定义所有目标行有效，含一般序列的刻画。Sander–Peyré 的 Thm.2 已讨论几乎处处的线性核参数收敛，Thm.3 与 App.A.6 给正交轨道指数核的可见空间结论；项目贡献应以上述范围为起点。[Sander–Peyré](https://arxiv.org/html/2410.03011v2)
- Boyd–Sastry 在 MRAC 分析外生参考的谱和部分参数收敛。Willems 等给可控 LTI 的输入 L+n 阶 PE 充分条件。报告第9页的“特殊初态”条目对应 2023 年三作者的单输入分析；2021 年两作者的论文为综述。二者都不能把自治单条轨道的恢复直接化为五项充要条件。[Boyd–Sastry](https://web.stanford.edu/~boyd/papers/pdf/para_conv_adaptive.pdf) [Willems et al.](https://eprints.soton.ac.uk/262195/1/PersistencyExcitation.pdf) [Markovsky 等 2023](https://doi.org/10.1016/j.automatica.2022.110657)
- Petrov 等证明带适当选择提示/维数、域和正则性条件的球面逼近。Cohen 的新论文研究全查询球上 attention 核心集规模与球面提升。二者均未证明当前训练网络必定出现径向畸变。提到 Brody 的注 56 链接实际指向 2024 综述，替换为原论文。[Petrov 等 Thm.1、3](https://arxiv.org/html/2402.14753v1) [Cohen](https://arxiv.org/abs/2609.06327) [Brody、Alon、Yahav](https://aclanthology.org/2023.findings-acl.895/)
- Bao 等于特定预测任务观测延迟嵌入和转移算子；Tsiamis–Pappas 讨论可控性指数结构的最坏可学习性。对过程噪声 H=[I;0]，两步可控矩阵 [H,CH]=[I,A₁;0,I] 可逆，所以全维创新下指数恰为 2；引用最坏类不足以给当前族指数困难或 Transformer 额外一层下界。[Bao、Lai、Gilpin](https://arxiv.org/abs/2602.18679) [Tsiamis–Pappas](https://arxiv.org/abs/2104.01120)

### 可直接运行的有限复算

下面脚本使用有理数精确验证两个反例和一个二维非平凡 Q 的共享族恒等式。额外四个 Bessel 值与早角用双精度函数核实。没有运行训练或广域扫描。


```python
from math import acos, degrees
import sympy as s
from scipy.special import iv

F, M, I = s.Rational, s.Matrix, s.eye
W = M([[F(3, 4), -F(1, 8)]])
C = W.col_join(M([[1, 0]]))

def projection(z):
    return I(2) - z*z.T / z.dot(z)

z1 = M([6, -1])
z2 = C*z1
assert C.eigenvals() == {F(1, 2): 1, F(1, 4): 1}
assert M.hstack(z1,z2).det() == F(325, 8)
assert z1.dot(z2) == F(87, 4)
assert W*projection(z1) == s.zeros(1, 2)
z1 = M([0, 1])
assert projection(C*z1)*projection(z1) == s.zeros(2)

tau, a = F(2, 5), F(49, 50)
Q = M([[F(3, 5), -F(4, 5)], [F(4, 5), F(3, 5)]])
G = I(2).row_join(tau*I(2)).col_join((tau*I(2)).row_join(I(2)))
B = (tau*(Q-I(2))).row_join(Q)
C1 = B.col_join(I(2).row_join(s.zeros(2)))
Ca = (a*tau*(Q-I(2))).row_join(a*a*Q).col_join(I(2).row_join(s.zeros(2)))
D = s.diag(a, a, 1, 1)
assert C1.T*G*C1 == G
assert B*G.inv()*B.T == I(2)/(1-tau**2)
assert Ca == a*D*C1*D.inv()
Ga = D.inv().T*G*D.inv()
assert Ca.T*Ga*Ca == a*a*Ga

c = 0.9095427012159679
print(round(degrees(acos(c)), 8), round(c**30, 10))
print([round(100*abs(iv(1,t)/(t*iv(1,1))-1), 5)
       for t in (0.5, 1.5, 2., 3.)])
```

核对输出为角度 24.55776747°、32步之比 0.0581691602，以及 [8.73568, 15.79824, 40.72470, 133.17152] %。

### 逐条覆盖与旧号索引

JSON 同时给出每一行的第一原理、理论状态、经验状态、判定理由、动作与来源。表内的旧编号直接取自 121 项的 canonical combined_items.json。无直接对应的项目标“新增”。

| 本轮项 | 物理页 | 本轮评估 | 第一轮对应 | 关系 |
|---|---|---|---|---|
| C01 摘要、§II、命题1 | 1, 4, 5, 6, 9, 17, 22, 23, 40, 41 | 已反驳 | R03、R08、G05、G13、Z03、Z04 | 冲突 |
| C02 实测锚点、证据表C1 | 1, 2, 4, 7, 12, 13, 15, 30, 31, 34, 35, 43, 44 | 数值已核实，状态收缩归因已反驳 | R03、R08 | 修正 |
| C03 附件3、§5.2、证据表C4 | 1, 2, 3, 9, 18, 28, 32, 34, 35 | 口径已纠正 | R06、G02、G20 | 修正 |
| C04 同壳和跨壳探针 | 1, 3, 4, 9, 17, 18, 23, 27, 31, 41, 42 | 建议采纳；全局认证越界 | R12、G13、G23、G25、G26 | 细化并修正 |
| C05 附件9、命题1 | 1, 3, 5, 8, 9, 12, 13, 23, 30, 31, 32, 35, 40, 43, 44 | 已核实，建议进入正文 | R08 | 细化 |
| C06 §II 可辨识、§IV 状态拼接 | 2, 4, 5, 9, 13, 15, 37, 38 | 数学成立 | R01、R03、R08 | 延续 |
| C07 PE、系统行为、平稳投影 | 4, 5, 7, 9, 37, 38, 47, 48 | 引文成立；原文泛化已反驳 | R03、R08 | 修正 |
| C08 谱隙与方向 | 4, 5, 7, 13, 15, 22, 23, 31, 40 | 部分成立，跨族推广已反驳 | R08 | 细化并修正 |
| C09 共享几何与欧氏坐标 | 4, 5, 13, 14, 32, 35, 41 | 有条件成立 | R01、R06、G01、G02 | 修正 |
| C10 投影定理与先行工作 | 5, 7, 32, 37, 47 | 数学成立，需限定应用 | R01、R08、G04、G05 | 延续 |
| C11 循环和随机投影的速率 | 5, 8, 9, 13, 23, 37, 40, 47 | 数学成立，须分清算法 | R08、G05 | 细化 |
| C12 指数核、尺度与球面逼近 | 5, 9, 10, 18, 38, 48, 50, 51 | 部分成立，机制实测待核 | G07、G08、G13、G22、G23 | 细化 |
| C13 协方差迁移与归一化 | 5, 10, 18, 38, 39, 46, 48, 51, 52 | 经验待核 | G20、G23、G26 | 细化 |
| C14 原始token与延迟绑定 | 8, 14, 15, 33, 37, 39, 46, 47, 51 | 经验待核 | R01、G26、P10 | 新增 |
| C15 高维重放 | 8, 9, 13, 23, 31, 32, 35, 40, 42, 43 | 条件化采纳 | R03、R08 | 细化 |
| C16 换初态的最坏方向 | 9, 17, 18, 22, 23, 41 | 条件成立，数值为另造示例 | R12、G25 | 细化 |
| C17 图：精确投影递推算例 | 12, 13, 18, 31, 35 | 经验待核 | R08 | 新增 |
| C18 等模阻尼与固定步长 | 12, 13, 15, 25, 26, 27, 31, 35 | 理论可证；配对设计需修正 | Z17、Z19、R08 | 细化 |
| C19 伴随非正规性与谱聚集 | 13, 14, 15 | 全称已反驳 | R01、R06、R08 | 新增 |
| C20 伴随条件数定量表述 | 13, 14 | 部分解析核实 | 无直接对应 | 新增 |
| C21 二阶伴随的间接激励与共享误差 | 14, 15, 38, 48 | 数学成立，因果延伸待核 | Z01、Z02、Z17 | 细化 |
| C22 冻结查询与整个提示缩放 | 17, 18, 23, 26, 27, 31, 41, 42 | 建议采纳，修正协议 | G13、G20、G23、G25、G26、P07 | 修正 |
| C23 球面插值离壳算例 | 18, 20, 21 | 特定模型解析核实 | G08、G13、G14、G16、G17、G25 | 细化 |
| C24 命题1的单步界 | 22, 23, 31, 35, 40 | 数学成立 | R08 | 细化 |
| C25 命题1：d=1严格正极限 | 22, 23, 31, 40 | 原严格正性已反驳；加条件成立 | R08 | 修正 |
| C26 命题1：高维尾积下界 | 22, 23, 40 | 完整序列推论已反驳 | R08、G05、G09 | 修正 |
| C27 实验1A/2B，方向、幅度、阻尼 | 25, 26, 27, 31, 42 | 建议采纳，拆分优先顺序 | G21、G23、G25、G26、P07、Z34 | 细化 |
| C28 首页图A、引言两版 | 28, 29, 43, 44 | 建议采纳并修图 | R09、R12、P02 | 细化 |
| C29 命题1：预算饱和/Parseval | 31, 32, 39, 40, 44 | 限定量词后成立 | R08、G05、G09、Z05 | 修正 |
| C30 复核重放角及精度 | 31, 32, 35, 40, 44 | 已核实 | R08 | 细化 |
| C31 共享几何/命题2B（一） | 32, 35, 41 | 数学成立，延续旧理论 | R06、R10、G01、G02、G04、G05、G21 | 延续 |
| C32 保守与阻尼族 | 32, 35, 41 | 条件明确后成立 | R06、G02、G20、Z17 | 修正 |
| C33 lag-1非退化下界 | 33, 35, 41 | 数学与实测成立 | R06、G02 | 细化 |
| C34 M1：三倍频与定向相位 | 33, 35 | 主体已核实，近零两侧符号已纠正 | R01、R02、R05、R18 | 修正 |
| C35 M2：共享与欧氏短前缀反转 | 33, 35 | 方向已核实，指定正式数值需改 | R06、G01、G02 | 修正 |
| C36 M2：错设度量的有限样本比较 | 33, 35 | 定性已核实，指定正式数值需改 | R06、G01、G02 | 修正 |
| C37 M2：扰动增强能量 | 33, 35 | 已核实 | R06、G01、G02 | 延续 |
| C38 前后两版命题组合 | 39, 40, 41, 42 | 建议拆开，放弃“全部已证” | R09、R10、R11、G24、P11 | 修正 |
| C39 维数实验与证伪标准 | 42, 43 | 建议采纳实验，改判据 | R03、R08、Z34 | 修正 |


---

<a id="source-r02"></a>

# R02｜数值与长度审计：候选推导与逐项评价

原始来源：本项目 2026-11-29 至 2026-11-30 建议审计。

# 数值稳定性、有限层求解、长度外推与通道干预

第二轮 PDF 首稿在第 1–28 页，第二种叙述从第 29 页中部开始，第 46–52 页为引文索引。表内 L01–L45 依发行页码排序。原始论文能证明的结论、项目冻结数据的观测和 Gemini 自报算例分别核查。项目基准固定在提交 `68dfcbe609d47c9437132970b9fb252772a807f4`。本次复算只读已有结果，未训练新模型。第 16 页图、第 24–25 页公式、第 41–42 页重述和数值图采用渲染页核读。

## 数字决定了可以写多强的结论

| 检查对象 | 可直接写进结果 | 仍需单独检验 |
|---|---|---|
| M3 常值 A5 | 无行归一精确算术在指定零初值和读出下有带符号二项式暂态；单位幅、T64、第31层中央项为465,428,353,255,261,088。此层相对整数真值的最大坐标差FP64为161、FP32为70,731,275,823。两条token路径第63层末位都回到正确的1。 | 大数会造成舍入与相消。指定锚点不支持“所有长前缀的最终输出都会崩溃”或“发生浮点溢出”。 |
| 匹配的行归一 | 稳定步长下每个固定前缀收敛，A5、η1的一步谱半径为63/64，64层末位误差 .0001454335。 | 谱半径表征最坏方向；真实标签、初始化、读出不同会有不同误差，非正规暂态还涉及奇异值。 |
| 神经网络长窗 | 原始状态普通网络在恒能量组T64→128的逐轨迹NMSE由.005345升至1.148604，在变能量组原单位RMSE、EW-NMSE与逐轨迹NMSE都上升。 | 阿尔法衰减本身解释不完数据；单凭长度曲线还无法判定位置、温度、绑定或深度。恒定的是增广态能量，输出末8步的目标能量可在轨迹间变化。 |
| 同prepared输入的通道干预 | 标准网络的显式λ置换响应为.004215，tied_exact为.294036；归一指标是相对完好预测的平方输出变化。 | 可写两个模型在这个输入接口上的依赖不同；隐状态能从原始状态对重算能量。当前测试未确定训练网络在内部执行何种算法。 |

[M3 精确与浮点记录](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)；[冻结长度表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv)；[逐种子输入干预](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv)；[干预指标复算](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/rebuild_seed_tables.py)；[模型实际定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py)

## 命题 2 的三层量词

固定长度T，设A为球面点积指数核行归一后的下三角阵，M=I−ηA。对β≥0，任一行最后自项的权重满足

$$
1/T \le A_{TT}=\frac{e^\beta}{e^\beta+\sum_{j<T} e^{\beta\langle u_T,u_j\rangle}}
\le\frac{e^{2\beta}}{e^{2\beta}+T-1}.
$$

在右式乘η后小于1时，由三角阵对角谱可得

$$
\lVert M^L\rVert_2\ge\rho(M^L)\ge \left(1-\frac{\eta e^{2\beta}}{e^{2\beta}+T-1}\right)^L .
$$

1. **矩阵的命题。** β=η=1、T128、L4右端为 .7975524791。常值轨迹各行相同分数，任意β均有A_tt=1/t，谱半径正好为(127/128)^4=.9691143073。若希望固定β下最坏误差随T趋零，L/T→∞是该谱判据给出的必要条件；允许固定非零容差时条件不同。非正规情形还需控制幂范数的上界。
2. **实际目标的命题。** 给定的右端与读出涉及末位投影e_TᵀM^L(v⁰−v*)；算子范数的下界不能规定该量。A5行归一、零初始化、η=1时，第一层末位是(T−1)a/T，真实误差a/T随T趋零，而最坏方向收缩率趋近1。无行归一版本的同一轨迹却给真实误差a·C(T−2,L)。方向趋同可产生渐近结论，有限T精确取等应单列常值情形。
3. **训练网络的命题。** 标准网络有四个不同的Pre-LN块、多头、独立Q/K/V、残差、GELU和末端LayerNorm，没有上述单一M的传播式。Pre-LN也不使每行的每个点积自动落入[−1,1]。同一输出精度可由其他机制达到；若要给架构下界，须另给可容许权重/范数、宽度、精度、输入族和最坏或平均风险定义。

[Sander–Peyré，ICLR 2025，Prop. 2、5](https://arxiv.org/html/2410.03011v2)；[M3 精确与浮点记录](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)；[模型实际定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py)；[Fu 等，NeurIPS 2024，Thm. 5.1](https://papers.neurips.cc/paper_files/paper/2024/hash/b2d4051f03a7038a2771dfbbe5c7b54e-Abstract.html)；[Cole 等，NeurIPS 2025，Thm. 1–2](https://proceedings.neurips.cc/paper_files/paper/2025/hash/f7ae4fe91d96f50abc2211f09b6a7e49-Abstract-Conference.html)；[Yan 等，2026 预印本，Thm. 1](https://arxiv.org/pdf/2605.08475)

## 三种长度指标及其复算

令s_i为轨迹/种子的末8步原单位平均平方误差，e_i为同窗目标平均平方能量。令N=mean(s_i/e_i)、W=mean(s_i)/mean(e_i)。五个优化种子看到相同真值。冻结表中的mean_run_rmse是每个种子的RMSE再求平均。

| T_VAR raw、末8步 | T32 | T128 | T128/T32 |
|---|---:|---:|---:|
| 逐轨迹NMSE，N | .0155507635 | 39.9365973 | 2568.1438 |
| 能量加权NMSE，W | .0117845933 | 1.43722307 | 121.9578 |
| 种子平均的RMSE | .0458981535 | .399502486 | 8.704108 |
| 上一行先平均再平方 | .00210664 | .15960224 | 75.76150 |
| 对种子RMSE先平方再平均（pooled MSE） | .0021076099 | .1613390393 | 76.55071 |
| 同窗真值每坐标的均方能量 | .178844518 | .112257480 | .62768 |

原文的33.9=2568.14/75.76是特定汇总顺序得到的商；采用pooled MSE则得到33.5483。如果把目标能量和逐轨迹加权都显式保留，则增长率精确分解为 2568.1438=76.5507×1.5932×21.0576（末位取整）。第一因子为pooled MSE变化，第二因子为平均目标能量比e₃₂/e₁₂₈，第三因子为N/W比值的变化。最后一因子同时取决于分母异质性与误差向哪些轨迹集中。T128截面上，相同测试真值对应的N/W因模型不同可取27.79、51.98、60.51或3.29，已足以看出其不能单纯归因给分母。

在固定同组轨迹、全窗嵌套、保持各轨迹绝对MSE不变的反事实下，E32/E128至多为4（128步总能量至少等于前32步总能量）。故PDF第18页模拟的 .0162→4.87 不能仅由32步变128步的全窗平均产生。末8步窗口非嵌套；此上界不适用于正式测试，这正是区分两种窗口的必要性。

[冻结长度表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv)；[逐种子、逐条件原始指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv)；[长度指标聚合代码](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/plot_length.py)；[正式样本生成器](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

### 已有条件格揭示的误差集中

正式变能量测试使用128个未见Q、8个初态方向、9个等重(a,u)条件，共9,216条。下表为raw五种子相同条件的平均值。贡献列为该条件的NMSE除以九格之和，同每格1,024条的正式平均完全相容。它不是逐轨迹能量四分位。

| 衰减a / 初始幅度u | T32 NMSE | T128 NMSE | 占T128总分 | T128平均种子原单位RMSE |
|---|---:|---:|---:|---:|
| a=0.98,u=0.5 | 0.02951 | 243.38918 | 67.72% | 0.23233 |
| a=0.98,u=1.0 | 0.01453 | 76.71082 | 21.34% | 0.26155 |
| a=0.98,u=2.0 | 0.01138 | 23.22202 | 6.46% | 0.28808 |
| a=0.995,u=0.5 | 0.01939 | 7.03633 | 1.96% | 0.26562 |
| a=0.995,u=1.0 | 0.01198 | 2.80230 | 0.78% | 0.33715 |
| a=0.995,u=2.0 | 0.01142 | 1.35273 | 0.38% | 0.47258 |
| a=1.0,u=0.5 | 0.01777 | 2.65521 | 0.74% | 0.30736 |
| a=1.0,u=1.0 | 0.01175 | 1.35761 | 0.38% | 0.44274 |
| a=1.0,u=2.0 | 0.01222 | 0.90319 | 0.25% | 0.72490 |

九个条件全部退化。在(.98,.5)与(.98,1)两个条件上，2/9的轨迹贡献了89.06%的尾窗均值；能量最高的(1,2)也从 .012215 恶化至 .903189。由此可以同时保留总体预测退化和归一后低能条目占比高两条结论。建议按真实逐轨迹目标能量另分Q1–Q4时明示分箱窗及轨迹能否跨箱，不能把这两组条件直接叫Q1。

[逐种子、逐条件原始指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv)；[正式样本生成器](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

### 冻结权重的长度干预应控制什么

| 对同一末端合法状态与目标的配对 | 有资格回答的问题 | 需保持或另报的量 |
|---|---|---|
| 取相同32步尾窗，原索引 vs 归零索引 | 相同内容和同一可见历史下，绝对正弦索引变化的条件效应 | 控制所有层使用同一合法位置ID、相同mask、BOS、shifted标签/能量、边界上一步lag。raw比pair/prepared多一个物理输入token。 |
| 保留原索引，全128 vs 同索引同尾窗且每层硬隔离前缀 | 增减早期历史的净作用 | 仅屏蔽末层最后一行不能阻断早层传递；逐层滑动窗口可通过中间token取得更远历史。全遮蔽行应有数值安全实现。 |
| 早/晚同长度尾段分别运行原位与移位 | 接近相同内容/年龄条件下，位置主效应与交互的方向 | 分层匹配(a,u,Q,方向)，保持目标窗、可见token数、变能量特征单位一致；截断不应把同一标签移进可见前缀。 |
| 推理时显式位置P=0或仅打乱位置向量 | 对已训练位置通路的分布外敏感性 | 与从头训练NoPE区分；与打乱物理观察顺序区分。后者会破坏合法轨迹、滞后和目标关系。二者均不能单独排除位置线索。 |
| 保持训练分布、深度和预算，PE有/无×温度固定/随长度调节 | 两种修改的训练后主效应与交互 | 冻结试验有信号才考虑重训。若测试训练长度另设因素，原基线支持16/32/64而非只到32。 |
| 窗口、随机键子集、top-k或核心集 | 稀疏化的敏感性或代价 | 后三者在原文不是同一项实测；top-k依赖查询，核心集可有统一查询保证，SWA是滑窗注意力。匹配可见数量、位置和预处理；报告误差及算时，避免作为主线新增架构。 |

在余弦图或相关散点上应注明干预是改变可见输入后相对完好预测的归一平方变化。T_VAR、五个种子、八个查询位置，λ置换响应与正式NMSE的Pearson为tied_xavier −.89803、prepared +.88338；改作λ置零为 −.90655、−.50788。采用置换指标时，留一法的相关范围分别约−1.000至−.838、+.850至+.941。可报告这些小样本的描述性规律，不宜按两条回归线给模型划分内部算法。显式λ可由状态重新计算，置换/清零还可使通道与状态不再物理一致。

[模型实际定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py)；[训练协议与样本划分](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)；[正式种子 NMSE](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/formal_seed_nmse.csv)；[逐种子输入干预](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv)；[干预指标复算](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/rebuild_seed_tables.py)；[Hayase–Karakida，2026 预印本](https://arxiv.org/abs/2605.12697)；[Cohen，Query-Oblivious Coresets，2026 预印本](https://arxiv.org/abs/2609.06327)

## 与第一轮 N01–N30 的覆盖关系

| 第一轮条目 | 本轮对应及处置 |
|---|---|
| N01–N03，R04 | L06、L09、L30–32。方程条件、求解暂态和真实目标分开；新档没有重做N02的元素界或N03的随机Q矩阵，原审计继续适用。 |
| N04–N08 | L19、L30–32。新档给单位幅A5，旧档部分图用a=1/√2.8；当前提交可证中层不稳、该锚终点准确。严格过去覆写、BF16专门结论并未得到新测。 |
| N09–N13 | L06、L12、L18–19、L21–24、L32。匹配行缩放与BOS、Cesàro真误差正例、旧慢旋转欧氏放大反例必须保留。 |
| N14–N21 | L09、L29、L32。新档仅提降低η及遗忘RLS，未重测Chebyshev、超松弛、泄漏、键偏置、ω_s或双因子门控。旧稿对改变固定点的警告继续有效。 |
| N22–N26 | L07–09、L14、L32。新档列Newton/Richardson与核心集等其他计算路径，未验证旧稿分块逆、MBH/MXR、DeltaNet或外部模型硬件数值。 |
| N27–N30 | L19、L21–24、L29–32、L45。新档用另一版命题2争取正文位置，但没有执行旧S1/S2的精度×长度扫描或测速；优先保留指定构造和现成反例。 |
| G26，P07、P10 | L05、L13、L25–29、L33–44。合法跨幅度与同查询换上下文能推翻候选函数；外部λ响应和五个种子不能独立识别更新算法。 |
| R09，P02、P04、P11 | L26、L43–45。首页可呈现冻结结果，强首创、绝对定理、硬阈值决定机制的表述须降级。 |

## 逐条清单

以下为45条各自的判断索引。完整字段另存同目录 `numerics_length_items.json`。同一主张在两个稿段重复的页码并列；行动栏内标为评审补充的P=0、仅打乱位置、top-k和额外匹配对照不作为原文已做实验。

| 项 | 新PDF页 | 原判断 | 判定、依据与去向 |
|---|---|---|---|
| L01 | 1,2,3,7,10,15,16,27,28,29,34 | 把提供统一几何预算的288条未见轨迹当作两臂训练模型长度测试的同一批轨迹。 | **纠正。** M2：144个留出系统×2初态=288。神经主测试：128个未见Q×8方向，恒能量1,024条，变能量再×9条件=9,216条。M1另有288个参数格。 逐图列系统数、方向数、条件数、种子数；不同轨迹集不画一一配对线。 |
| L02 | 1,3,26,28,34,42,44 | 将T=32作为唯一训练窗口，称64已超出训练、建议T_train=64补训作为新长度。 | **纠正。** 正式训练每条轨迹等概率抽16/32/64，选模与主表是T32末8，T128才超出支持；固定正弦位置表有130格。 标清训练16/32/64和选模32；训练长度消融在匹配预算下新训或明确借用原混合臂。 |
| L03 | 1,3,10,15,16,18,29,30,34,36,39,44 | raw从T32到128逐轨迹NMSE .01555→39.94（约2568倍），原单位RMSE .0459→.3995（约8.70倍）。 | **成立。** 冻结表精确倍数2568.1438、8.70411，RMSE是五个优化种子的各自RMSE再求均值。 保留两个倍数与EW-NMSE，图注写teacher forcing及五种子口径。 |
| L04 | 1,10,15,16,18,24,25,34,36 | 将两项均值RMSE平方称原单位MSE .002107→.1596、增长75.8倍，再把2568/75.8=33.9倍全归小分母。 | **修正。** 按冻结逐种子RMSE平方再平均得到 .00210761→.16133904，增长76.5507；相应商33.5483。逐条件误差与能量均变化。 以原始s_i、e_i或同一(a,u)条件分列，使用交叉分母反事实时写明配对/基点。 |
| L05 | 1,6,10,15,16,17,18,24,34,36,42 | 把注意力弥散、位置编码、深度不足或非齐次残差视为四项同时成立的必要原因。 | **尚未证实。** 绝对单位和恒能量面板证明退化超出变能量归一化的解释；本身不识别哪条计算路径。 将已见的退化与候选原因分开，先做冻结同权重的配对干预。 |
| L06 | 5,6,7,17,24,25,41,42 | 未归一恒对角核的指定因果递推在选定步长有限层精确，行归一固定前缀在稳定步长下随深度收敛。 | **成立。** M3核验A5的501个有理整数槽/深度组合；全1初始化首次精确为T。 引用原命题；把原文A.5和内部A5常值锚分清。 |
| L07 | 6,7,15,17,39,46,47 | 预处理GD、Newton–Schulz等可绕开指定三角消去的层数。 | **有条件成立。** 未对冻结四层标准网络解码Newton/GD中间状态。 以“存在其他计算方式”表述；如主张算法身份，补可区分逐层预测。 |
| L08 | 6,7,15,17,39,47 | Cole等O(log T)层逼近OLS且单层失败；Yan等softmax+MLP可实现预处理Richardson。 | **有条件成立。** 仓库生成族及训练架构与这些定理不同。 做定理假设对照；不要把文献复杂度代入本实验。 |
| L09 | 6,7,13,15,17,39,47 | 块伴随Gram条件数足够大时任何固定深度就不足，表明有限层求逆不足是训练网络的硬墙。 | **修正。** M3是下三角核系统，正式网络无已定位的Gram逆；短前缀OLS达到机器精度，仅表明历史含足够信息。 清楚分离输入回归矩阵、Gram矩阵和核三角系统；若验证，分层配对Gram谱/有效秩与真实预测，不把相关当因果。 |
| L10 | 6,10,11,39,49 | 以Hahn的O(1/n)敏感度及Chiang–Cholak的log n缩放为固定温度动力预测普遍失败的定理。 | **有条件成立。** 冻结模型有残差、偏置和GELU，未报告单头分数或单token敏感度随长度。 先量各头logit跨度、近邻质量/熵及输出对遮蔽的变化。 |
| L11 | 6,10,11,15,17,24,26,28,39,42,49 | 统一临界β≈log T，固定温度必进秩坍缩或熵坍缩；调温即可消除长度墙。 | **修正。** 内部实测尚无熵、分差或温度干预；本模型常规缩放是1/√d_head。 把乘log t的系数用于受控候选实验，保持训练基准处尺度并预注册β、BOS和t=1。 |
| L12 | 6,17,24,41,42 | 把单位球点积夹在[−1,1]得到的e²界用于真实标准Transformer、任意row(source)核或任意步长/读出。 | **修正。** 普通4层4头、宽64，Pre-LN后独立Q,K,V、按√d_head缩放、多层残差并有末端LN；tied是4次合成递推，正负分母和移位特设。 报告实测Q/K范数、有效logit跨度、BOS流量和各层位置；标准网络只做行为诊断。 |
| L13 | 7,8,14,15,33,37,39,47 | 原始流必须先用特定层/头拷贝滞后项，且长度外推先破坏此电路，由此导致raw比pair/prepared差约两倍。 | **部分支持。** 恒能量T128 raw/pair=2.31、raw/prepared=1.82；变能量逐轨迹raw/pair≈1.04、raw/prepared≈1.25，T32 raw–pair配对区间跨零。 匹配历史及参数预算，比较移除/换置真实相邻滞后后的增量，结合跨层滞后拷贝可解码性。 |
| L14 | 9,10,38,48,51,52 | 以球面提升和核心集代价e^ρ说明变能量时普通Transformer离壳误差上升。 | **不支持该推论。** 项目没有任何核心集、top-k删键或SWA拟合误差测量。 列入可选近似计算背景；若做稀疏对照，固定位置、可见数及因果掩码，区分SWA（滑动窗口注意力）、随机子集、top-k和带保证核心集。 |
| L15 | 10,18,39,46,47 | 单层线性注意对协方差移位脆弱，深层非线性/循环预处理GD可缓解，从而解释本任务的长时幅度漂移。 | **有条件成立。** 当前网络的四层通常不共享权重；绑定模型四步共享，但并非该预处理GD训练。 把协方差与径向幅度分开，在同方向同位置成对测，循环模型另列可选。 |
| L16 | 10,11,15,16,28,39,49 | 以NoPE/T5/ALiBi/RoPE/APE在10个任务的MRR .69/.55/.50/.33/.22给本任务的NoPE优先级与位置失效归因。 | **有条件成立。** 本模型用固定正弦位置表，T128在130行缓存范围内，测试的是未训练位置和相位组合。 写“未训练索引”并做同权重输入位置平移；NoPE从头训练应单独成臂。 |
| L17 | 11,39,49 | 以RASP-L浮点累加限制、Furuya等跨长度一致性及位置下界解释二阶序列延长。 | **限于背景。** 当前T16→128按固定系统步长延长；并非该紧类上的时间重采样。 如要援引下界逐项核对输入族、时间参数化、参数界与目标；否则精简。 |
| L18 | 16 | 单位圆二维旋转例的4/6/8/12层在T128算子2范数约.967/.951/.935/.904，图称完整勾勒本实验崩溃原因。 | **待复现。** 图中T16四层.729、12层.381，T32四层.865、12层.646；未提供可复用脚本/角度，项目无对应直接观测。 有生成脚本才附录复现；不得把三图之间画成已观测因果链。 |
| L19 | 17,24,25,41,42 | 分开讨论逼近CKD不动点、该不动点恢复真算子，以及标准网络长序列输出误差。 | **采纳。** M3六周期T4、η=.25，L0→1求解误差.7550→.5323，而真预测误差1.0000→1.2226。A5本身是常值而非谱隙衰减实例。 三张标签分别写“arithmetic error / solver error / true-next error”；对真实网络使用其自身预测指标。 |
| L20 | 18,25 | 指数衰减时全窗均方能量Θ(1/T)，尾窗指数下降；报告模拟288条时全窗NMSE .0162→4.87。 | **修正。** 报告的约301倍模拟没有可审参数/原始数据；不可能仅靠同一轨迹全窗扩长和固定绝对MSE。正式网络用tail8、含a=1。 说明窗、轨迹耦合、绝对误差生成方式及种子；保留可证的几何和与实际分层。 |
| L21 | 24,25,41,42 | 任意单位输入、β=1，T>(η−1)e²+1时，‖(I−ηA)^L‖op≥ρ≥(1−η e²/(e²+T−1))^L，T128/L4/η1约.7975。 | **成立但限算子。** 重算下界.7975524791；T128常值η1的实际谱半径为(127/128)^4=.9691143。没有冻结训练网络的同一个A。 附录写证明、正号条件、核/层/范数与先行工作；勿称全架构深度下界。 |
| L22 | 24,25,41,42 | 称方向趋同即把通用有限T下界收紧为(1−1/T)^L并与文献上界相等。 | **有条件成立。** 常值A5、η1、T64的单步ρ为63/64；L步要写(63/64)^L。 将有限T精确等号限定A5等满足等号的序列；其余写渐近或上下界。 |
| L23 | 24,25,41,42 | 把谱界推出实际CKD极限解逼近或真实下一步误差下界，并声称除非L=ω(T)或β随log T增长，否则所有网络长窗必败。 | **拒绝强推论。** 合法常值A5，行归一η1、零初始化：一层末位误差a/T→0；T64/64层.0001454335，同时ρ(I−A)=63/64。 用该反例紧随谱界；另列确有定深真实误差的无行归一A5，以及指定行归一交替轨道，不把它们混用。 |
| L24 | 24,25 | 以低能子集占比p与绝对MSE底噪δ²下界得到NMSE≥pδ²/max e_i；近似等误差时约为总MSE/调和能量。 | **有条件成立。** 现有九个条件绝对RMSE异质，未验证统一底噪或常数对所有轨迹和T成立。 将其作为指标定义后的引理；用按能量的条件均方误差、配对真值和九个(a,u)格检验。 |
| L25 | 26,27,28,31,34,42 | W=16/32/64索引归零滑窗、保持32个可见token移至[97,128]、完整前缀屏蔽早期，以此无歧义分离窗口、位置与长度。 | **优先采纳并修正。** 已有固定正弦buffer支持所提索引；raw/pair/prepared的token个数与边界不同，原前向仅接受从0递增的切片，须增加offset/mask评测入口。tied无位置项。 冻结同一模型、末8标签、实际时刻和输入精度，在原轨迹先构造特征再切，单列BOS/跨边界lag处理。比较同尾32原位/重置、同原位全128/全层硬屏蔽；在早/晚状态各做offset对照。P=0或仅打乱位置向量属分布外敏感性检查，若打乱观测顺序会破坏二阶标签。 |
| L26 | 26,27,28,31,34,42 | W32若T_VAR原单位RMSE<.06且NMSE降幅>90%即可推翻缺深度/未学规律；若T_CONST仍≥.02即可判定尾段分布偏移。 | **改作效应量。** 当前冻结表只给完整前缀；截窗、移位和遮蔽尚无结果。 T_VAR W32<.06是额外提议，不能把筛选门槛当冻结注册。 预先报告五种子配对Δ及系统级重采样区间、短窗和未变基线；用.06/.02/90%作辅助实用门槛。 |
| L27 | 26,27,28,34,42 | 分能量Q1–Q4，另报全局EW及T128尾[97,128]；若Q4增长<10倍且Q1贡献>85%就推翻全组一致失效。 | **采纳诊断。** 冻结9个等大(a,u)条件：T128 raw最小两条件(.98,.5)/(.98,1)的NMSE 243.389/76.711，占等权总均值67.72%/21.34%，合89.06%；九格全部变差，最轻的(1,2)仍由.01222至.90319，约73.94倍。条件格非逐轨迹能量四分位。 优先呈现现成9格矩阵；再按预先选定的目标尾窗能量分位统计n、NMSE贡献、原单位误差以及固定分位随T的配对变化。 |
| L28 | 26,28,31,34,42 | 只改NoPE+log(t)，若成功即可把崩溃归因注意力弥散/PE；若失败而加深或训至64成功就推翻弥散。 | **拆分后采纳。** 已有训练支持到64，且没有NoPE或温度对照训练。 若冻结局部测试有指向，再做PE有/无×温度固定/按长度缩放2×2，训练长度分布、种子、步数、取样、验证及参数匹配；另立训练长度变量。 |
| L29 | 26,28,42,47 | 另训共享权重looped网络，训练L步测试L/4L，再比λ=.95/1的因果RLS/Mesa-Layer；认为可无歧义区分深度墙与弥散。 | **有条件开展。** 已有OLS/KRR/四步tied及小网络；未提交这些looped和RLS新训练或W匹配比较。 优先现有OLS/KRR/tied参照；按需做训练循环数×测试循环数、显式因果RLS与遗忘因子，报告参数量和MAC/延迟。 |
| L30 | 30,33,35,41,42,44 | source在T64,L31出现C(62,31)=465428353255261088，约为2^53的51.67倍，故必然FP64/32灾难或溢出。 | **整数正确，溢出说法错误。** 冻结M3用单位幅，首个全前缀精确为L63，上一轮约2.78e17是a=1/√2.8的不同幅值。 图分列峰值、距整数真值、最终预测；报告a、初始化、dtype。 |
| L31 | 30,33,35,41,42,44 | FP64长上下文误差161、FP32约7.07×10¹⁰，说明理论构造在实数以外不可用。 | **保留压力测试，收窄结论。** 上述为L31所有坐标对整数真值的最大算术误差，精确FP32值70,731,275,823。A5两条token路径L63末位均正确取1。全网格FP64容差超标19/380，全在T64/source/η1；其他轨迹L63最大偏离仍可为1.5933e−4（FP64）、160215.72（FP32）。 附录同时报告A5中层和终点、非恒定轨迹、独立高精度参照。 |
| L32 | 30,33,35,41,42 | row(source)彻底稳定、一般球面轨迹无中间放大；实际只可采用row分支，减小η也只能得到同一种慢收敛。 | **局部成立，普遍性不成立。** row在M3网格通过相应FP64检查；A5 L64末位.0001454335、单步ρ=63/64。原数据有直接三角解及高精度参照。 附N10–13限定、N22的三角直接解对照；较激进的松弛/遗忘/分块广泛工程比较另列。 |
| L33 | 30,33,35,36,43,44 | tied_exact/.perturbed在两臂分别约.1118/.2706、.1118/.2710，接近解析行归一，证明局部吸引子并稳定复现机制。 | **支持局部稳健性，机制/吸引子尚缺。** 70=2臂×7模型×5种子。exact样本CV为.1027%/.0825%；perturbed为.1114%/.0977%，把两者均说<.11%依CV定义不严。row_source约.1094/.2862；row_source_d4_b1 .3285/.4813，fixedpoint_b1 .1035/.2329，不同参照有不同超参。 写明无训练构造、初值附近训练与无结构训练三者；用逐层读出、BOS/两头响应和匹配带宽深度比较。 |
| L34 | 30,33,35,36,43,45 | tied_xavier有2/5种子自发重发现CKD的λ通道，表现双峰，另2个失败。 | **观察成立，身份/双峰待证。** T_VAR种子2001–2005 NMSE依次.34827/.28651/.53669/.28674/.52869；置换变化.31165/.23087/.00849/.22258/.01418。2001响应最大但成绩居中。 配对列五点、多种合法响应和候选参照距离；多峰/成功率如需主张才增加独立种子。 |
| L35 | 30,33,36,39,43,44 | 相同prepared输入使标准网络在T32的NMSE约低20倍；seen/unseen差<4%（变能量<1%），称其确属恢复规律、媲美KRR/OLS或Newton。 | **采纳比较，收窄解释。** 两臂prepared/tied均值.005664/.111802、.013130/.270631，误差比19.74和20.61。以seen为分母，三大模型恒组差3.28–3.95%，变组.30–.89%；KRR为.00297/.01412、OLS约2.3e−30，故只在变组接近或略优KRR。 与source_fixedpoint_b1的变能量比约17.7，不能把全部参照统一写20。 主表以误差比和配对区间呈现；上下文置换应保留当前合法状态，避免打乱标签，另测固定查询对支持集依赖。 |
| L36 | 30,33,36,43,44,45 | tied_exact .1424/.2940、prepared .0131/.0042，perm/zero为2.065与.323，置换敏感度约低70倍，证明两个内部算法完全相反。 | **支持功能区分，身份不成立。** 冻结T_VAR五种子/8个查询复算：exact zero .142417、perm .294036；prepared .013075、.004215；置换均值比69.76，perm/zero比2.0646与.3224。指标是normalized output change，绝非干预后的任务NMSE。 画同种子配对响应并标纵轴；保留roundtrip零值，真支持集换幅、参数保持与评分损失另测。 |
| L37 | 30,33,36,43,45 | 报告tied_xavier的r=−.9526、prepared的r=+.8668，称好种子分别更用/忽略λ或处在不同算法相区。 | **纠正数字并弱化。** 按arm、method、seed连接正式T_VAR tail8 NMSE与mean_normalized_output_change，置换Pearson分别−.898030和+.883381；置零分别−.906551和−.507884。报告的两数与指定列不符；本页这两项未报告.977；如另有.977或−.95，须给相应模型、数据列及聚合。 报告原五个散点与行键；不画宣示机制的拟合线，不把任一r当干预因果量。 |
| L38 | 30,34,36,39,44,45 | T_VAR raw的EW-NMSE .0118→1.437约121.8倍；小分母解释额外21.1倍，T128截面NMSE/EW在raw/pair/prepared/tied为27.8/52.0/60.5/3.29。 | **数据成立，因果措辞须改。** 精确W倍数121.9578，2568.1438/121.9578=21.0576。T128四个截面比27.7873/51.9849/60.5136/3.2908；raw的加权误差也已超过零预测1。 称作相对能源加权口径的增幅差，并列九格误差；可进一步以实际SSE和目标能量分解。 |
| L39 | 30,34,36,39,43,44,45 | T_CONST在T64前稳定，T128标准raw/prepared/pair为1.1486/.6327/.4969、约80–210倍，5种子集体失守。 | **成立，校正口径。** T64→128精确约214.9/111.0/76.2倍；prepared在128的五种子范围.3899–1.1923；raw .9408–1.4412。三模型每个种子均比自身T64差，并非每个都比零差。 图中标训练16/32/64，报告每个种子或区间，零预测1依所选指标定义。 |
| L40 | 30,33,34,36,39,43,44,45 | 无位置编码tied_exact与KRR持续改善且CV<.15%，与标准网络形成相反长度轨迹。 | **分组成立。** T_CONST tied .28915/.11180/.06654/.05063，KRR终值1.284e−6；T_VAR tied逐轨NMSE .44677/.27063/.26685/.36013（128反升），EW .36428/.17230/.11755/.10944（持续改善）。CV需指明臂、窗口和ddof；T_CONST T128样本CV约.276%。 T_VAR T128 EW的样本CV约.631%，同长度逐轨NMSE的样本CV约.036%。 成对展示同一模型同一指标，注明KRR一条确定曲线；捆绑结构无显式正弦位置的差异仅作观察。 |
| L41 | 31,34,36,42 | 70份权重都能用于核心长度归因，几分钟出结论，此外只需一组轻量补训。 | **有条件可行。** 70份权重存在，原训练包含84次调参；运行时长依设备、样本数/对照格数，未测。 先用少量配对系统验证索引、BOS、遮蔽，再冻结全数据和预算；区分额外训练成本与推理成本。 |
| L42 | 34,36,39 | 在T32参数外推a≈.97、u≈1.48时三大模型NMSE .0118–.0144；small恒组.5275→.5426近乎平稳，由此排除尺度或固定深度。 | **保留观察，不能排除。** 评测生成器明确a=.97、u=1.5。T32 OOD prepared .011822、raw .013606、pair .014376。small恒组.527545→.542568约1.0285；变组.60698→3.39285，自身也退化。 同系统同方向同T控制a/u，显示short/long×in/out参数格；在表内注明真实OOD点。 |
| L43 | 34,36,44,45 | 图中将raw/pair/prepared标作长窗前均稳健、KRR五种子下降至约1.3e−6，训练窗画T≤32。 | **修正图注。** KRR恒组128=1.28388e−6，为一个确定性参照；tied和普通模型各5种子。恒组raw长度16/32/64/128全曲线为.01219/.00546/.00534/1.14860，图中三值省略了16。 标训练支持{16,32,64}和选模32；每条随机曲线带五点，确定性参照一条线；只在对应样本与度量上给zero线。 |
| L44 | 39,43,44,45 | 称首次证明标准网络跳过CKD、学习更高阶批量解法并为短窗精度付出长窗代价；右图和五点相关可定论。 | **保留功能差异，删除强宣称。** 同prepared词元对照与上述外部干预是明确实验资产；比较的是两个容量、结构不同的模型，有强OLS、KRR参照。 右面板先画恒能量长度及零基线，用合法干预附图检验特定CKD参照；公允呈现五种子和纯解析基线，删除“算法相区”。 |
| L45 | 41,42 | 把全族共享度量预算、A5源分支暂态及任意单位球面行归一长度谱界合成第二条主定理，声称必须退回行归一。 | **拆开呈现。** A5有中层/终点实测，常值row目标误差小；标准网络没有受此递推约束。 主文保留一个A5数值框及指向附录；将谱引理、反例和数值方法留在附录。 |

## 第46–52页文献索引中的工程方法

第49页另列 ALiBi、RoPE、YaRN、StreamingLLM。它们分别改变相对位置偏置、点积相位、RoPE长上下文扩展方式或流式缓存策略。StreamingLLM保留初始注意力汇点的做法不能视为本实验存在该汇点的证明。旧文件中也没有用top-k取代全部历史的受控修复。在这篇二阶辨识论文中，这些工作的直接作用是界定后续干预的可选机制。若比较，仅使用与本协议相同的teacher-forced目标，记录预算、初始token和绝对索引处理方式。[Press等，ALiBi](https://arxiv.org/abs/2108.12409) · [Su等，RoPE](https://arxiv.org/abs/2104.09864) · [Peng等，YaRN](https://arxiv.org/abs/2309.00071) · [Xiao等，StreamingLLM](https://arxiv.org/abs/2309.17453)


---

<a id="source-r03"></a>

# R03｜噪声审计：候选推导与逐项评价

原始来源：本项目 2026-11-29 至 2026-11-30 建议审计。

# 两轮 Gemini 的噪声与系统辨识审查

对应新 PDF 的 NQ01–NQ39。每条的原页、旧项、证据与行动在同目录 `noise_items.json`，17 条文献与出处身份在 `noise_literature_status.json`。下面的公式与反例为本次核查推导，Gemini 报告的数值另予标识。

## 当前项目确实测到了什么

固定实验提交为 `68dfcbe609d47c9437132970b9fb252772a807f4`。原表 `runs/route_a/train_eval/results/metrics.csv` 的 Git blob 为 `797f39c51bd4ee4f8bec56f5b6d948be1933e5ba`。本次取了全部 1,272 行过程/观测噪声记录，统计代码表明 `nmse` 是逐 prompt 的 SSE/真值能量作层级平均，`rmse` 先池化种子内的平方和再按坐标、时间与 prompt 数归一开方。下表 raw 是五个优化种子指标的算术平均，解析模型无种子重复。数据为 128 个系统 × 8 个方向，T_CONST、T=32，尾八位置。σ=.05 在项目中是清洁训练坐标 RMS 的 5%，过程和观测各有独立随机流，同一机制内不同方法/σ共享抽样。[原始指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv) [评测协议](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_eval_readme.md)

|方法|观测噪声，对无噪潜态的宏 NMSE / 原单位 RMSE|过程噪声，对条件均值的宏 NMSE / 原单位 RMSE|观测/过程宏 NMSE 倍数|同样改对带噪标签的原单位 RMSE（观测 / 过程）|
|---|---|---|---:|---|
|OLS|.0053669 / .0280049|.0009730 / .0121056|5.52|.033914 / .022868|
|KRR|.0180647 / .0511487|.0089243 / .0367095|2.02|.054620 / .041395|
|普通 Transformer，raw|.0091444 / .0362328|.0076274 / .0337857|1.20|.041077 / .038975|
|Procrustes|.0036374 / .0230377|.0001445 / .0046745|约 25.2|.029994 / .019892|

p36 C8 的三组点值符合项目原表。raw 的退化倍率更小；观测噪声下绝对尾窗分数以 Procrustes、OLS 更好。改为 `observation_0.05/clean_latent/all`，宏 NMSE 是 OLS 4.667546、raw .093180、Procrustes .139754，原单位 RMSE 各 .766623、.115943、.142295；三者所针对的实体都是同一个无噪状态。全窗覆盖秩不足、病态和冷启动，分数不能作算子误差或机制证据。换目标、换 T_CONST 为衰减族、换噪声物理单位，都会改变比较。缺少参数估计与同分布 oracle 检验；这些数字不能支持“标准 Transformer 已经自动学成滤波器”。既有项目是不同系统和训练随机种子的有层级数据；不能把噪声副本与神经网络种子都当独立系统或拿点值宣称显著。

## 正确的三个统计对象

写 $z_t=(x_t,x_{t-1})$，$x_{t+1}=Wz_t+w_t$，$y_t=x_t+v_t$，$R=\operatorname{Cov}(v_t)$，$D=\operatorname{diag}(R,R)$。以下先固定一个 W，各时间测量误差独立同分布、零均值且与潜在系统独立，过程创新外生。未知系统的跨任务条件分布需再对 W 积分。

1. **给真实状态的预测。** $E[w_t\mid z_{0:t}]=0$ 给出条件均值 $Wz_t$。给定 W 与真实状态时，对下一真实状态的向量平方预测风险是 $\operatorname{tr} Q$，每坐标 RMSE 地板是 $\sqrt{\operatorname{tr}Q/d}$；对已知条件均值这个误差地板为零。训练器只观察到含噪历史时，输入信息不同。
2. **只用两个带噪滞后的线性预测。** 残差 $w_t+v_{t+1}-A_1v_t-A_2v_{t-1}$ 与设计 $\tilde z_t$ 相关。稳定驱动、中心化正定稳态协方差 Σ 时，两滞后总体线性解为 $W\Sigma(\Sigma+D)^{-1}$。不能把它直接指认为所有 CKD/Ridge 的极限，更不能称为 Kalman 状态更新增益。此矩阵公式也不保证每一个系数、每一个方向或所有范数按同一系数收缩。
3. **给完整带噪历史的预测。** 对已知 W 的独立线性高斯状态空间模型，一步观测的条件均值为 $W E[z_t\mid y_{0:t},W]$。Kalman 在滤波状态估计中仍使用真实 W；增益 K 与动力学 W 的角色、通常连形状都不同。W 未知时一般是 $E[Wz_t\mid y_{0:t}]$，不能拿固定真 W 的单一滤波器声称普通学习器的公平可达基线。非高斯的能量壳初态下，使用均值/协方差的线性 KF 一般只保证线性最优。若明确提供精确干净新状态作为重置，且 W 已知，最优预测立即为 W 作用于新状态。把相同数值作为噪声传感器的新读数会得到另一条件预测。连续新观测、告知的干净重置与突兀拼接是不同实验。对有限个干净探针得到的线性拟合还要用留出方向、加性/奇对称或幅度检验。

## 稳定无驱动的反例为何成立于无限 T，又不要求有限时间单调

在严格稳定自治系统、固定有限能量初态、单条轨迹、无过程驱动、满秩固定白测量噪声下，$\sum_t\|z_t\|^2<\infty$。设 $S_n=n^{-1}\sum \tilde z_t\tilde z_t^\top$，$C_n=n^{-1}\sum y_{t+1}\tilde z_t^\top$。白噪声滞后积的强大数律与衰减信号项给出 $S_n\to D\succ0$、$C_n\to0$，故 $\widehat W_{OLS}=C_nS_n^{-1}\to0$（几乎处处）。这里估计误差最终趋 $\|W\|$；无需在每一有限 n 跨步增大。固定的非白传感器噪声可给非零的噪声预测极限；过程驱动足够时则通常有非零的潜态协方差 Σ。不同初态幅度或坐标单位可移动进入尾噪主导的时间。期望正规方程之比也不等于有限样本 OLS 的期望。

这一趋零极限不能直接套给项目 R1。R1 的 20 个标量系统极点为 $1,\rho$，本次扫描的初态使其趋于非零常数，衰减的是第二模态。若 $z_t\to z_\infty\ne 0$ 且 OLS 不设截距，极限交叉矩给 $\widehat W\to W z_\infty z_\infty^\top(z_\infty z_\infty^\top+D)^{-1}$，一般非零。长期重复的常量方向可获得信息，其他瞬态方向的信号能量仍有限。把图 B 的严格 Schur 稳定族与已有 R1 并列有价值，不能声称直接复用 20 条 R1 就得到同一种统计问题。[固定提交 R1 原报告](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)

一个可独立核对的单路径反例采用报告同样的实根 .85、.55，$W=(1.4,-.4675)$、$x_{-1}=0,x_0=1$。用 NumPy `default_rng(0).normal(0,.02,258)` 按时序向含这两个初态的 258 个值加噪，嵌套前缀各做普通无截距最小二乘。16、32、64、128、256 条回归样本时 $\|\widehat W-W\|_2$ 分别为 .00656034、.00080154、.02016959、.06982518、.16564098。16→32 明显改善，同一条轨迹之后恶化。这个小算例只否定逐路径普适单调，不能否定 Gemini 的特定 100 次中位数。

**去偏和可用信息。** 若已知 R，BCLS 用累计 Gram 减 $nD$ 清除平均测量贡献；干净累计信息仅 $O(1)$，高斯白噪样本协方差的累计随机波动典型是 $O_p(\sqrt n)$，去偏矩阵可变成不定。滞后工具 $q_t=(y_{t-2},y_{t-3})$ 避开当前有效残差中的白测量误差，但 $n^{-1}\sum \tilde z_t q_t^\top$ 的总体信号也趋零；矩条件的有效性不产生强工具。高阶 Yule–Walker 或另一求解器不能凭空增加信息。即便某维的过程创新存在也不保证任何固定工具都充分相关，例如独立白潜在状态的非零滞后互相关为零。

**一个所有估计器都面对的二点界。** 取同样已知初态 $x_{-1}=0,x_0=1$ 的两个稳定二阶系统，$x_{t+1}=b x_{t-1}$，$b=.25$ 或 $.26$。两者早期两个无噪滞后向量分别为坐标基，均已满秩。偶数时刻 $x_{2k}=b^k$、奇数为 0。独立 $N(0,.02^2)$ 测量误差下，任意长单轨的两假设 KL 不超过
$$
\frac{(1-.25^2)^{-1}+(1-.26^2)^{-1}-2(1-.25\cdot .26)^{-1}}{2(.02)^2}\approx0.163.
$$
由 Pinsker 不等式，总变差小于 .286，所以对这对系统等概率的最佳二元判别平均出错率至少约 .357，对两个参数都一致的估计器将违反该界。这里两个数据分布仍然不同，讨论的是固定噪声、一次衰减轨迹的**统计一致性**；结构可区分性与有限次无噪代数可辨识性都不等于随 T 一致。若增加同一 W 的独立激发/重启轨迹、获得外部激励或改善噪声精度，实验随样本量增长的信息机制就变了。

**过程驱动的对照。** 对伴随矩阵 $C$ 与 $H=[I;0]$，$[H,CH]=[[I,A_1],[0,I]]$，故当前创新满秩时可控性指数恰为 2。严格稳定时单时刻有限时可控性 Gramian $\Gamma_t$ 收敛到有限正定 $\Gamma_\infty$，预期累计信息 $\sum_{s<t}\Gamma_s$ 以 $t$ 为量级，实测设计还需集中。对确实观察状态、鞅差、充分激励与适当矩条件，OLS 逐渐一致；固定维度的稳态估计误差典型为 $O_p(t^{-1/2})$。固定非零初态、其他附加噪声或二者混合时，创新 σ 的简单相消不自动成立。

## PDF 图 B 与实验验收

p20–21 的下图自述为 100 次 Monte Carlo 中位数，$d=1$、极点 $(.85,.55)$、固定标准差 $.02$。**它既不是公式的精确闭式计算，也未在本次核查复跑原 100 次。** 观测噪声的 5 个图上标数约 .034/.051/.101/.198/.348，文字的端点 .0336→.3481 倍率 10.36；过程噪声两端 .0249→.0223。报告的真算子范数 1.4760 可由 $\sqrt{1.4^2+.4675^2}$ 独立复算，末值 1.1411、算子误差中位数以及 p19 的 CKD 1.68–1.95 都属自报数值。未提供对应脚本、完整初态/噪声采样与配对、每次估计、区间，图 B 也没有 BCLS/IV 或一步预测原单位 RMSE。故不能用其证明固定倍率、跨 W 的普遍单调或 $1/\sqrt T$ 的实测率。正文把 #18 当来源，末尾是 `unknown_url`。

- **第一版 p27–28，实验 3。** 20 个衰减系统，σ×T 双网格、过程/观测分别注入；p28 的五档 σ 没有 p27 的 .02 判据。固定原始幅度、σ 单位、无噪加 4 个正噪声节点、5 个前缀后报告配对误差；包含 .02 需作为独立锚点或修改网格。以 T=32→256 增大 >3 倍、BCLS/IV 优于 OLS >3 倍、网络范数 <85% 定义“成功”均不成立。长端 OLS 偶然较好不能反驳 EIV，逼近 IV 也不能确认网络真的运行 IV。
- **第二版 p31、42–43。** 第 2 项是用现有权重冻结上下文并做无噪/obs_0.05 的干净初态与跨幅度探针；第 3 项合并高维重放与长时域 EIV，.02 的过程与观测对照，列 16–256、另作 32→256 解释。前者适合检测行为，但需告知重置、匹配全体模型所获得的合法状态、验证线性拟合。主线的冷启动/已知状态探针可以先做，噪声是附加面板。新噪声条件训练与对已有干净权重的零样本评测须分别授权预算、分组记录。不要以单个轻量训练种子判别机制。
- **最小辨别对照。** 一条无过程驱动轨迹与同预算有可控创新或同 W 多个独立初态的轨迹；在相同输入/目标下比较零预测、OLS、验证选参的 ridge/无遗忘 RLS、结构适用时 Procrustes、已给 R 的 BCLS、滞后 IV（含弱工具诊断）与受限历史/全历史滤波。给 true W、噪声协方差、初始先验的 oracle 单列，保持真状态不可见；另以同数据估参滤波器或同任务先验的 Bayes 参照作匹配。记录原单位 latent、noisy_label、conditional_mean 的风险、已知可得的超额风险，以及冻结拟合算子、留出方向误差和最弱信息特征值。$W$ 是矩形，无谱半径；若要统计稳定性，比较伴随 $C,\widehat C$ 的谱半径及方向误差。

## 文献可用范围

- [Kuang & Lin，2025](https://arxiv.org/pdf/2504.05525) 的对象是连续时间非线性 ODE。Assumption 4 要归一化协变量矩阵的最小奇异值不坍缩；Thm 11/12/15 在双极限下分别刻画 LS、偏差补偿、特制交叉工具。把定理写成离散 AR(2) 滞后 2SLS 的直接一致性证据是误引。更接近离散噪声 AR 的原研究也要求互不相关白驱动/测量误差、遍历性和已知阶数。[Diversi、Guidorzi & Soverini，CDC/ECC 2005](https://skoge.folk.ntnu.no/prost/proceedings/cdc-ecc05/pdffiles/papers/0886.pdf)
- [Needell，BIT 2010](https://arxiv.org/pdf/0902.0958) 与 [Bergou 等，SIMAX 2024](https://arxiv.org/pdf/2308.16904) 处理固定矩阵的随机 Kaczmarz；后者允许系数与右端同时受扰，给含最小奇异值的期望逼近上界。此处不能证明按时间顺序读取新带噪样本的 CKD 有同一不可逾越地板。
- 固定真实状态充分观测与过程激励是非渐近辨识工作的核心。Simchowitz 的推广回归定理允许检验相应块小球与鞅假设；Jedra 的主模型假设稳定、单位协方差创新。高可控性指数或不规则爆炸的已知困难不等价于这个低阶伴随族很难。[Simchowitz 等](https://arxiv.org/pdf/1802.08334) [Jedra & Proutiere](https://arxiv.org/pdf/2003.07937) [Sarkar & Rakhlin](https://arxiv.org/pdf/1812.01251) [Tsiamis & Pappas](https://arxiv.org/pdf/2104.01120)
- Goel–Bartlett Thm 2 是已知模型下专门构造能近似给定滤波器的存在性命题。Vladarean 等 Thm 4.1 解单层线性 AR(1) 型输入的最优权重，Lemma 4.1 指出一般阶驻点条件的结构性零元，更高阶 PCG 联系含实证。GD-2SLS 工作使用可用工具；都不证明本项目的标准 Transformer 自动学成任何指定方法。[Goel & Bartlett](https://arxiv.org/pdf/2312.06937) [Vladarean 等](https://proceedings.iclr.cc/paper_files/paper/2026/file/0edcce16f918256cd3992c8a6f4afd79-Paper-Conference.pdf) [GD-2SLS](https://proceedings.iclr.cc/paper_files/paper/2025/file/78ed45281dd746a265fff16ff75a02e5-Paper-Conference.pdf)
- 同一篇论文多个入口不可重复计数。#8/33/34 同作、#9/51 同作、#10/55 同作、#36/37 同作、#42/54 同作。#42 的特制 Mesa-Layer 解每头正则最小二乘，是可比较算法。#57 是带数值比较的 AR 加性噪声方法综述，#63 也是综述。#38 是 Söderström 的职员页；#64 是 Gubarev 等 2023 的另一论文，不能作该作者 2007 年 EIV 文献。#18 不是 URL。[Mesa-Layer 原文](https://arxiv.org/html/2309.05858v2) [#57 文章](https://www.mdpi.com/2227-7390/11/3/607) [Söderström 作者原文](https://user.it.uu.se/~ts/eivplenaut02.pdf) [#64 作者题名目录](https://jnas.nbuv.gov.ua/article/UJRN-0001397890)

## 第一轮遗产与本地证据路径

第一轮的 Z01–Z36 是旧报告/建议，不因新 PDF 再次讨论相同方法而变成新实测。旧 Z07–08 的特定松弛数值/精确构造、Z12–13/33 的 Landweber 解释与早停 U 形、Z15 的 Huber、Z18–19 的尺度及仿射核机制、Z24 因果短卷积、Z25–28/36 的 v0.2 重建与对照均未被第二轮复现。Z35 的切换 Q 追踪也未复验（只重复了遗忘因子这类基线）。旧 Z05–06 鞅能量账、Z09–11 递减步长、Z14 遗忘、Z16–17 强基线与驱动能量、Z20–23 滤波与 lag、Z29–32/34 的实验设计，通过 NQ 相应条目按条件保留。旧 v0.2 原过程任务是每坐标创新 .05、热身 24，Zero=1.06777、Product=1.08005、KRR=1.08559、任务成本 Transformer=1.07712，Product 对 Zero 配对 CI 包含 0；既非第二轮 .02 衰减算例，也与当前恒能量 σ=.05×训练 RMS 不同。

|资料|可复核位置|
|---|---|
|新报告 PDF|/workspace/scratch/5d57c90a1df7/upload/二阶系统上下文学习规律辨识.pdf|
|当前项目原表的全部噪声行|/workspace/scratch/5d57c90a1df7/research_notes/gemini_two_rounds_2026_11_30/noise_sources/metric_rows.csv|
|当前项目的噪声生成、计分以及协议、总表说明|/workspace/scratch/5d57c90a1df7/research_notes/gemini_two_rounds_2026_11_30/noise_sources/ 下的 train_eval_data.py、train_eval_stats.py、train_eval_readme.md、summary.md|
|旧条目与原历史结果|/workspace/scratch/5d57c90a1df7/research_notes/gemini_item_audit_2026_11_29/combined_items.json 及 historical_v02/historical_evidence_excerpt.json、corrected_benchmark_v3.json、extension_analysis_v1.json|
|旧原页版面与口径|/workspace/scratch/5d57c90a1df7/research_notes/gemini_item_audit_2026_11_29/noise_coverage.md|
|本次逐项表与文献原文核对|/workspace/scratch/5d57c90a1df7/research_notes/gemini_two_rounds_2026_11_30/noise_items.json、noise_literature_status.json|


---

<a id="source-r04"></a>

# R04｜第一轮数值审计：交替轨迹的候选推导

原始来源：本项目 2026-11-29 至 2026-11-30 建议审计。

# Q1 核查：定深预测、浮点计算与三角方程是三个不同问题

2026-11-29。对照 Gemini §1.1–1.3、项目 2026-11-29 研究简报与固定提交 68dfcbe609d47c9437132970b9fb252772a807f4 的 M3 汇总。只在 CPU 上核对小矩阵、解析公式和一个定向区间算术见证。没有运行新增训练。文末说明尚未独立复现的实验数值。

| 判断 | 结论 |
|---|---|
| 成立 | 单位特征的因果 Gram 三角矩阵的逆元绝对值至多 1。旧 Kaczmarz 文献给出更强的逆范数控制，导出条件数 O(T)。A5 中间层有二项式峰值。matched row-softmax 保持固定点，A5 上一层真实误差 a/T，误差算子的欧氏范数可精确计算。 |
| 缺条件 | 严格覆写消除显式对角项，仍可能受中间溢出、舍入、非有限数传播及具体架构影响。固定松弛、衰减及遗忘各有不同目标与代价。三角递归的层数、矩阵乘深度、标量电路深度及网络层数不能互换。 |
| 可被反例推翻 | 单位壳指数核的一般 row-softmax 欧氏收缩性。A5 的单层预测一致性推广到全共享族。固定正松弛或 1/s 源步长统一消去固定层误差或暂态。未区分对角项的键偏置与松弛等价。T=64 的二项式峰值必然使 bf16 溢出。 |
| 未独立复现 | Gemini 随机种子、BFGS 搜索、特定原实现浮点终点、Chebyshev 与超松弛排名、私有问题上的分块精度与外部模型收益。项目 M3 已完成，足以佐证既有暂态现象。 |

## 1. 三角 Gram 界的适用域

取单位 Hilbert 特征的完整 Gram 矩阵 H，令 L 为含对角的因果下三角部分，则 H=L+L*−I≽0。令 U=L⁻¹−I，直接相乘给出

    I−U*U = L⁻* H L⁻¹ ≽ 0.

因此 ‖U‖₂≤1，逆阵非对角元的绝对值≤1，对角为 1，且 ‖L⁻¹‖₂≤2。再用 ‖L‖₂≤‖L‖F≤√[T(T+1)/2]，有 κ₂(L)≤2√[T(T+1)/2]。T≥2 时这比 T² 紧；T=1 时 κ₂=1。该推导已见 Haller–Szwarc §2 Prop. 1 的有限截断证明，也与项目已有 REC-10 的三角 Gram 证明相连。外部 DeltaNet 工作允许门控与单位键，范围不同。常值 A5 上三角前缀和矩阵的条件数本来即随 T 线性增长，故不能将 O(T) 说成长度一致良态。

单位壳上指数核 K(p,q)/κ 符合上述条件，更一般地对称单位化的任意 PSD 核也符合。变范数 source L=H_causal diag(κ)⁻¹ 只是与对称单位核三角阵 S 对角相似，L=D¹ᐟ² S D⁻¹ᐟ²。相似关系可能把逆元乘以 √(κ_i/κ_j)，条件数受核尺度比影响。仅有 |L_ij|≤1 也不够，例如单位对角、所有严格下三角为 −1 的一般矩阵可有指数逆元。若使用同一方程改写 R=Y−V，L R=Y，结构界还能控制固定点标签扰动。它不能控制某种 Richardson 实现的逐层中间大小。

一手来源：[Haller–Szwarc, 2005，§2 Prop. 1](https://www.math.uni.wroc.pl/~szwarc/pdf/rainis.pdf)。[Sobczyk 等，arXiv:2605.21325v2，§2.2–2.3 Def. 2.2、Prop. 2.1、Cor. 2.1 与 App. B.1](https://arxiv.org/pdf/2605.21325)。

## 2. A5 与浮点实现

在 L=I+N 为全 1 因果三角阵、标签恒 a 且从零开始时，对 t≥2，

    v_t^(ℓ)−a = a(−1)^(ℓ+1) binom(t−2,ℓ).

T=64 在 ℓ=31、单位标签时，精确误差约 4.65×10¹⁷；取 Gemini 的 a=1/√2.8 时约 2.781466417×10¹⁷。有限深度真实误差、全层整数暂态与求解到终止深度的浮点误差不可互代。严格覆写 v_t←Σ_{s<t}L_ts(y_s−v_s) 与原残差层精确算术等价，但如果要保持标准残差连接，必须明示怎样取消这一预测槽的残差。纯粹缩紧负头遮罩会保留多余的 v_t。用逐行严格依赖和确定性算术，在先前位置数值均已稳定且有限后，该位置一次更新也稳定，最终得到自身算术约定下的前代结果。这解释了覆写为何可能改善终点，仍未给任意输入的精度保证。相同有限浮点数直接相减得零；出错的是大项与其余项求和、舍入或权重不再精确为 1 后再抵消，不能解释成“x−x 自身每层注入规定量级”的恒等式。

fp16 最大有限值为 65,504，bf16 约 3.39×10³⁸，二者在 1 附近的相邻数间距分别是 2⁻¹⁰ 和 2⁻⁷。上述 T=64 峰会超出 fp16 范围，但远低于 bf16 上限；在 Gemini 的标度下精确末位中央二项式峰首次超过 bf16 上限是 T=135。计算顺序、输入/累加/输出 dtype、低精度舍入和更大中间量可以使实际首次失败位置不同。溢出为 Inf、后续出现 NaN、以及计算过程有限但失去精度也应分别记录。

项目 M3 正式结论为 380 配置中 19 个某项 FP64 等价检查越阈，全部是 T64/source 求和/η1，对应 19 个测试输入全部越阈。T≤16 的 token 与矩阵路径最大缩放差为 2.48×10⁻¹⁵。M3 已有整数锚、严格因果高精度参照及 matched row 控制，故不应把重复 M3 当作新成果。一手来源：[M3 固定提交结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)。[NVIDIA CUDA Programming Guide，支持的浮点格式表](https://docs.nvidia.com/cuda/cuda-programming-guide/pdf/cuda-programming-guide.pdf)。

## 3. A5 的 matched row-softmax 与两种族内反例

令 C_ts=1/t (s≤t)，其余为零，M=I−C。matched 表示方程两侧同乘行和逆、移位标签与零值 BOS 的分母亦匹配。精确固定点不变。直接内积给出

    MM* = diag(1−1/t)，    ‖M‖₂=√(1−1/T)，    ρ(M)=1−1/T.

这也是 Brown–Halmos–Shields 1965 Thm. 2 对离散 Cesàro 算子的计算的有限形式。C 自身的谱半径恒等于 1。一般单位对角、非负的 row(source)，ρ(I−D_Z⁻¹L)=max_t(1−1/Z_t)；只有当 Z_T 是最大行和时能用 Z_T 代替。给末位误差方向初值 e_T，有 M e_T=(1−1/T)e_T；但 A5 的特定标签和零初始化只能由相应输入分量来分析。

A5 的 v*=a(1−e₁)，又 M1=0。t≥2、ℓ≥1 时真实误差等于 a(M^ℓe₁)_t。第一层 −a/t，第二层 a(H_t−2)/t，更一般地对固定 ℓ，在 t→∞ 下主项为 a(−1)^ℓ(log t)^(ℓ−1)/[(ℓ−1)! t]。证明是 C e₁(t)=1/t，反复前缀求和得到 C^j e₁(t) 的主项为 (log t)^(j−1)/[(j−1)!t]，再展开 (I−C)^ℓ。这些结论针对固定 ℓ，未给 ℓ 随 T 增长时的同一渐近式。

**实际预测的解析反例。** 共享族 Q=I₁ 内改取 x_t=(−1)^t a，a=[2(1−τ)]⁻¹ᐟ²。此时 p_t 交替为 ±p，单位壳指数核在同相为 1、异相为 c=e⁻²。对单位步长、零初始化和任意预先固定的 ℓ，匹配双头读出满足

    lim_{T→∞} v_T^(ℓ)/y_T = 1−(1−λ)^ℓ，
    λ=(1−c)/(1+c)=tanh(1).

因为两种相位在每个长前缀各占一半，归一化因果行均值在交替标签上的极限增益为 λ，移除当前标签的贡献为 O(1/T)。若前层 v_t^(ℓ)=b_ℓ y_t+o(1)，有 b_{ℓ+1}=(1−λ)b_ℓ+λ，b₀=0。故任意固定深度的真实末位相对误差趋于 (1−tanh(1))^ℓ>0。原始 source 数据时间固定点仍然预测一致。取 ℓ=1，极限约 0.238406。这与 A5 常值的一层 1/T 同时成立。

**欧氏算子普遍压缩的区间反例。** 取 T=256、θ=π/256，定义 k_h=exp(cos(hθ)−1)，L_ts=k_{t−s} (s≤t)，M=I−diag(L1)⁻¹ L。它来自一个合法共享族单位能壳轨迹。具体而言，将二维状态写为复数，令 r=exp(iθ)，x_t=b r^t，b=[2(1+τcosθ)]⁻¹ᐟ²，令 Q 为复数 q=(r²+τr)/(1+τr) 的旋转。由于 |q|=1 且 r²=τ(q−1)r+q，轨迹符合共享 AR(2)，其度量内积是 cos((t−s)θ)，可取任意 |τ|<1，包括 0 和 0.4；补零即可升至 d=4。匹配 row 的任意扰动方向可与法定真实标签不同。对显式测试向量 j=0,…,255，u_j=j/255，x_j=u_j cos(5πu_j)，45 位带外舍入的区间算术得

    1.0020738850324606144564687849744628898373137463771
    ≤ ‖Mx‖₂/‖x‖₂ ≤
    1.0020738850324606144564687849744628898373137654698.

所以即使在共享、单位、PSD 的指数核内，统一的 ‖M‖₂≤1 也为假。FP64 独立 SVD 值为 1.0055419076170862。该见证是方向放大约 0.2%，并不表明真实标签发散、任意初始化最终发散或 A5 暂态重新达到二项式尺度。可进一步研究限定频率、加权范数、长度一致但大于 1 的暂态上界，或只分析真实标签方向。以下简短代码复核区间见证。

```python
from mpmath import iv

iv.dps = 45
T = 256
w = [iv.exp(iv.cos(iv.pi*k/T) - 1) for k in range(T)]
u = [iv.mpf(j)/(T-1) for j in range(T)]
x = [a * iv.cos(5*iv.pi*a) for a in u]
z, ss, sx = iv.mpf(0), iv.mpf(0), iv.mpf(0)
for j in range(T):
    z += w[j]
    y = sum(w[j-k] * x[k] for k in range(j+1)) / z
    ss += (x[j] - y)**2
    sx += x[j]**2
print(iv.sqrt(ss/sx))
```

[Brown–Halmos–Shields, 1965，pp. 128–130，Thm. 2](https://acta.bibl.u-szeged.hu/14062/1/math_026_fasc_001_002_125-137.pdf)。

## 4. 位置偏置、松弛与遗忘

常数 ω=1/(1+λ) 时，(L+λI)V=NY 与 (I+ωN)V=ωNY 代数等价。这是改成松弛在线残差后得到的三角系统。在线的无噪监督标签 y 不变，但有限历史的估计器与预测固定点改变，它也不是通常的批量核岭回归。变量松弛 Ω=diag(ω_s) 必须是 V=NΩ(Y−V)，即只缩放严格过去贡献。原双头范式若对所有源列直接加 log ω_s，求和模式实际得到 LΩ V=NΩY，对角成为 ω_t。常数 ω 时全式约去即回到原固定点。仅两个位置、L₂₁=1、y₁=a 已可检查普通列缩放的 v₂=a 和真正松弛的 v₂=ωa。标准 softmax 中对同一行所有 logits 加正常数的对数也会在归一化中抵消，BOS 或对角若走不同处理则需单列证明。引入泄漏和匹配的 η=ω 能令迭代矩阵 −ωN 幂零，但“最优”还需指定目标。

在 A5 上，单层 v_T=ω(T−1)a，固定 ℓ 层有

    v_T^(ℓ)/a=Σ_{j=1}^ℓ (−1)^(j−1) ω^j binom(T−1,j).

对任何固定 ω>0，这仍以 T^ℓ 增长。尽管在线固定点 v_T*=a[1−(1−ω)^(T−1)]，迭代暂态在一般扰动方向满足 ‖(ωN)^ℓ‖∞=ω^ℓ binom(T−1,ℓ)，因而跨层峰值至少为 (1+ω)^(T−1)/T。ω=0.1 的 T=64 小峰不能外推。源步长 ω_s=1/s 时，第一层 v_T=a H_{T−1}，真实误差约 a log T，且 ‖NΩ‖∞=H_{T−1}。其 ℓ 次幂的最后行绝对和是 e_ℓ(1,1/2,…,1/(T−1))，固定 ℓ 的主阶为 (log T)^ℓ/ℓ!。因此“固定 T 的第 16 层很小”不能支持长度无关。固定 ω 的无噪加权预算可从标准投影能量恒等式得到，附加有界自核等条件才有普通预测误差一致性。衰减步长的加权平方可和本身不能推出逐点预测误差趋零。

若刻意改成严格过去权重 ωγ^(t−1−s)L_ts 且 |L_ts|≤1、0≤γ<1，则无穷范数≤ω/(1−γ)；小于 1 时新系统长度一致收缩。若 L_ts 未受 1 控制，应乘统一界。普通 ALiBi 加上行 softmax、或者递归 DeltaNet 的更新前后加门，可能实现不同方程。固定遗忘在常值 A5 例的新稳态满足 v/a→ω/(1−γ+ω)，存在确定的偏差，不能无条件转移原固定点的保证。

## 5. 分块与稳定性的计算模型

递归块逆恒等式正确。采用稠密经典 GEMM 的自适应块尺寸递归，递归树高度 ⌈log₂T⌉，每次合并依赖两个串行矩阵乘，普通有界扇入标量算术电路每次点积另需 O(log T) 树归约，该直接构造总深度 O(log²T)。按块尺寸安排工作，经典完整逆需 O(T³) 标量工作，显式结果本身占 Θ(T²)；若把每一级直接实现为两次全尺寸 GEMM 并连零块一起计算，成本上界为 O(T³ log T)，实际硬件可能偏好这种安排。单右端 r 个输出的稠密前代只需 O(T²r) 工作。按块前代时，预制块内逆不消除约 T/C 个块间顺序依赖。有限维特征可传递 DeltaNet 的固定宽状态；精确点积指数核一般无限秩，跨块需保留历史/系数、计算交叉 Gram，或引入另行分析的低秩近似。“一层矩阵乘”与标准有限宽共享 softmax Transformer 一层不是同一计算模型，若要宣称解决 OPEN-08，需给 token 编码、通道宽度、通信/点积、精度和总预算。

Sobczyk 等 v2（2026-11-04，文首注明 NeurIPS 2026 已接收，v2 含评审期间扩展）§2.2 Def. 2.1 的 f-stability 指相对逆误差界中有条件数 κ₂(A)^f、维数多项式和机器误差 u。§3.3 Prop. 3.1 给达到指定 ε 所需位数 log(1/ε)+O(log^c n)。§3.4 的 MXR 是小块 MCH 加后续 MBH，不等于“MBH 加迭代精化”，精化另在 §3.6。App. B.2 Lemma B.1 在全尺寸 GEMM 作一原语时给约 2log₂ n 次。4.3× 是特定 NPU 逆内核相对 SGLang 实现的最好加速，§5.4 单独替换逆内核的端到端 prefill 中位吞吐提升约 4% 或 1.3%。这些不能外推到私有 CKD 问题或任何固定精度的 10⁻¹⁵ 前向误差。Yang 等 §3.2 式 (8)–(11) 与 App. B.2 提供有限维 DeltaNet 的确切 UT/状态项。

一手来源：[Sobczyk 等，§2.2–2.3、§3.3–3.4、§5.2–5.4、App. B.2](https://arxiv.org/pdf/2605.21325)；[Yang 等，NeurIPS 2024，§3.2 式 (8)–(11)](https://papers.neurips.cc/paper_files/paper/2024/file/d13a3eae72366e61dfdc7eea82eeb685-Paper-Conference.pdf)；[Sameh–Brent，1977，原文](https://maths-people.anu.edu.au/brent/pd/rpb041.pdf)。

## 6. 最小增量与证据分级

如果作者决定验证，先取常值 A5、上述交替相位和慢旋转各一条。对齐同一前缀、相同单位能量和同一零值 BOS，记录末位真实误差、与高精度前代固定点之差、扰动方向算子放大、峰值、原位/累加/输出精度。三者分别检验定理正例、真实预测反例、欧氏范数反例，无需重复大规模 M3 或新训练。把前代（可直接解 L R=Y）作为第一条基线，只有主张工程加速时再测试分块后端的算时、峰值内存、块间成本。Gemini 的 100/2,000 个随机实例、BFGS、FP64 终点 128.5、零额外开销、Chebyshev 与固定超松弛优劣尚缺私有可重复脚本或数据。其 T=64 脊松弛峰值在图说与正文采用的 ω/数值并不一致，应按参数逐项列明。主文优先保留算子界、A5 单层与交替固定深度分离，实际影响和私有模型获益须单独测量。


---

<a id="source-f00"></a>

# F00｜T1 与 T3 的定向起点、索引和符号映射

来源：本轮交接整理；用于固定已有例子的定义，不包含新实验。

# T1、T3 的定向起点：已有样例与候选推导

本页固定本轮任务的起点，供新 Work 独立阅读。下面给出既有生成器、原表和既有候选推导；本轮新的证明目标见任务计划。

## F00.1　T1：M1 定向六周期

取标量二阶系统

$$
x_{t+1}=x_t-x_{t-1},\qquad
x_t=\cos(t\pi/3+\vartheta),\quad t=0,1,\ldots.
$$

第 t 个预测位置为 t=1,...,6，输入 z_t=(x_t,x_{t-1})，目标 y_t=x_{t+1}。定义

$$
\phi(z_t)=\left(1,\frac{x_t}{8},\frac{x_{t-1}}{8}\right),\qquad
K(z,z')=1+\frac{z^\top z'}{64},\qquad
\kappa_t=1+\frac{x_t^2+x_{t-1}^2}{64}.
$$

该定义来自冻结生成器 periodic.py 的 orbit、run_case、run_all：按 t=0,...,5 生成状态，再通过移位得到 t=1,...,6 的当前输入和目标。核标签 affine64 指上述分母 64。

raw 的有效标签为 h_t=kappa_t y_t，更新前预测为 W_{t-1}phi_t/kappa_t，物理残差定义为 y_t减预测；source 的有效标签与读出则按主计划。

| 原表 case | 相位 vartheta | 既有 raw 稳态残差 |
| --- | --- | --- |
| six_zero | 0 | (-1,+1,-1,+1,-1,+1)/130 |
| six_below | pi/6-.01 | 首相位约 -0.00023073461694，随后符号交替 |
| six_null | pi/6 | 解析相容点；浮点原表约 1e-15 的舍入尺度 |
| six_above | pi/6+.01 | 首相位约 +0.00023073461694，随后符号交替 |

本轮固定相容点 vartheta_0=pi/6，研究 delta=vartheta-vartheta_0 的局部有符号主项、余项及适用范围。原表已经包含上述零点和两邻点，它们作为回归核对；新增推导需写出全六相的量化关系。

**原表读法。** limit_signed 是投影闭式计算的稳态候选值；cycle256_signed 是在线更新到第 256 个周期时的残差；transient 是两者的最大差。相容点附近 256 周期的暂态仍约 0.0043，不能拿该列代替稳态系数。

**不同例子单列。** 初态 (x_0,x_1)=(2,1) 的六周期在未缩放仿射核 K=1+z^Tz 下有正负 4/5 的残差；原始缩放分母 16 的版本有另一幅度。这些均与此处振幅 1、分母 64 的定向例分别标记。

冻结来源：

- [生成器 periodic.py](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/periodic.py)
- [正式周期复核脚本](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/m1r1_periodic.py)
- [四个相位的原始 CSV](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/tables/m1_directed_six.csv)

生成器和 CSV 全文另附 E02、E03。它们是已有计算材料，本页没有运行新实验。

## F00.2　T3：matched row 的合法交替轨迹

取共享系统族中的 d=1、Q=1、阻尼 a=1、|tau|<1。因此 A_1=0，A_2=1，系统为 x_{t+1}=x_{t-1}。

令

$$
b_\tau=[2(1-\tau)]^{-1/2},\qquad
x_t=(-1)^t b_\tau,\qquad z_t=(x_t,x_{t-1}).
$$

则 z_t^T G_tau z_t=1。这里 b_tau 是状态振幅，系统阻尼仍为 a=1，避免把旧审计中的振幅字母 a 误作阻尼。

温度 beta=1 的指数核 K(z,z')=exp(z^T G_tau z') 有恒定自核 e。来源校正后的同相权重为 1，异相权重为 c=e^{-2}。记

$$
k_{ts}=
\begin{cases}
1,&t-s\ \text{为偶数},\\
c,&t-s\ \text{为奇数},
\end{cases}
\quad
\mathsf A_{ts}=
\frac{\mathbf1_{s\le t}k_{ts}}{\sum_{j\le t}k_{tj}}.
$$

取 eta=1、v^0=0、y_t=x_{t+1}，逐层更新按计划 §2.1。正负分支使用同一行分母；移位标签和首端零值项匹配。原始 source 与 matched row 有同一个数学固定点，但有限层路径不同。

第一轮数值审计 R04 §3 已提出以下固定层数候选推导，供本轮独立复核：

$$
\lambda=\frac{1-c}{1+c}=\tanh(1),\qquad
\lim_{T\to\infty}\frac{v_T^L}{y_T}=1-(1-\lambda)^L
\quad\text{（每个预先固定的 }L\text{）}.
$$

其思路是两种相位在长前缀中各占一半，行权重对交替标签的极限增益为 lambda，严格过去相较含对角的差为 O(1/T)；若前层比例趋于 b_L，则 b_{L+1}=(1-lambda)b_L+lambda。

本轮先逐式复核这条固定 L 推导，再研究有限 T、L 的明确余项。只有余项在指定的 L(T) 范围内一致可控，才进一步给联合深度结论。该轨迹针对指定 matched row CKD，普通非绑定 Transformer 的行为由后续实验另查。

第一轮数值审计原文已完整附入 R04。旧文里的某些符号与主计划不同，采用前按本页与主计划映射。


---

<a id="source-e00"></a>

# E00｜冻结实验总览

原始来源：[打开来源](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/README.md)。

# CKD 二阶预测实验｜结果与复现

给定一条由未知二阶线性系统生成的连续状态序列，在时刻 $t$ 只看已经揭晓的状态，预测下一步。每条轨迹开始时清空在线估计器。我们考察三个问题：因果核下降（CKD）能学到什么，指定的 Attention 能否执行它，以及普通 Transformer 经过训练后有什么表现。

## 实验对象、数据和训练方法

**二阶指数据生成规律。** 每一步的真实状态是四个连续数，下一步取决于最近两步。模型输出下一状态的四个坐标。网络深度、已经看到的时间步数、优化器更新次数是三个不同的量。

| 这份报告里的对象 | 参数从哪里来 | 解决的问题 |
|---|---|---|
| CPU 机制实验 M1、M2、R1 中的 CKD | 给定核与更新公式，每条新轨迹重新从空历史开始；同一轨迹内用已揭晓样本更新估计 | 归一化、共享几何和访问方向怎样影响预测与算子恢复？ |
| CPU 实验 M3 中的 Attention | 按理论公式指定权重，在同一前缀上改变迭代深度，逐层与矩阵算法对照 | 构造能否执行 CKD，有限精度会出现多大的误差？ |
| GPU 训练实验 | 模型跨训练系统用梯度下降学习参数。测试时冻结参数，只给新轨迹的可见前缀 | 普通网络能学会多少？把 CKD 结构或初始化交给模型会怎样？ |

### 一条训练样本如何生成

1. 随机抽一个 $4\times4$ 正交矩阵 $Q$。代码从标准高斯矩阵做 QR 分解并校正符号。$Q$ 决定这个系统如何变换状态方向，在一条轨迹中固定。所有系统共用 $\tau=0.4$。
2. 抽八维高斯向量，归一化后变换到共享度量的单位球面，拆成 $(x_1,x_0)$，再乘初始幅度 $u$。于是初始能量 $E_1=\|x_1\|^2+\|x_0\|^2+0.8\,x_1^\top x_0=u^2$。
3. 选衰减因子 $a$，从这两个初态递推，保存 $x_0,\ldots,x_{129}$。训练和主测试都是无噪合成轨迹，生成用 FP64。模型只收到从可见状态计算的输入，真实 $Q$ 和参数标签 $a,u$ 留在生成器一侧。

$$
x_{t+1}=a\tau(Q-I)x_t+a^2Qx_{t-1},\qquad x_t\in\mathbb R^4.
$$

| 组别 | 每个系统的条件 | 训练轨迹 | 验证轨迹 | 主测试轨迹 |
|---|---|---:|---:|---:|
| 恒能量 | $a=u=1$，沿轨迹保持共享能量 | 256 个 $Q$ × 32 个初态 = **8,192** | 64 × 8 = **512** | 128 × 8 = **1,024** |
| 变能量 | $a\in\{0.98,0.995,1\}$，$u\in\{0.5,1,2\}$，共 9 种组合 | 256 个 $Q$ × 4 个初态方向 × 9 = **9,216** | 64 × 8 × 9 = **4,608** | 128 × 8 × 9 = **9,216** |

划分单位是 $Q$。训练、验证、主测试使用互不重叠的系统，两组之间则配对使用相同的 $Q$。九个条件沿用同一初态方向，因而统计时保留配对。其他测试单独考察已见系统的新轨迹、未见参数组合、带噪观测和过程噪声。CPU 实验另有自己的生成器：M1 扫描周期、振幅和相位；R1 包含衰减与秩亏对照；M2 扫描维数与 $\tau$；M3 复用指定锚点与部分共享几何轨迹。

**实际样本。** 第一个恒能量测试系统、第一个初态产生 $x_0=(-0.8523,0.0919,0.2105,-0.4311)$ 和 $x_1=(0.3053,-0.3486,0.1183,-0.0510)$。此时应预测 $x_2=(0.3188,0.8861,-0.0980,0.2468)$。揭晓真实 $x_2$ 后，下一次才预测 $x_3$。整个序列可并行计算损失，因果掩码保证每个位置只看到当时可见的信息。数值为四舍五入后的展示值。[数据生成器](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

### 七个训练模型分别长什么样

| 模型（代码名） | 每个位置的输入 | 网络结构 | 可训练参数 |
|---|---|---|---:|
| 原始状态 Transformer（transformer_raw） | 单个 $x_t$，4 维；保留从 $x_0$ 开始的完整历史 | 4 层，宽 64，4 个注意力头 | 200,644 |
| 双状态 Transformer（transformer_pair） | $p_t=(x_t,x_{t-1})$，8 维 | 同上 | 200,900 |
| 构造特征 Transformer（transformer_prepared） | 23 维因果特征，显式提供状态对和能量 | 同上 | 201,860 |
| 小型构造特征 Transformer（transformer_prepared_small） | 同一组 23 维特征 | 1 层，宽 8，2 个头；按 $T=32$ 的前向乘加量从候选架构中选取 | 1,116 |
| 受限 CKD 网络（tied_exact、tied_perturbed、tied_xavier） | 同一组 23 维特征；两个注意力分支各读取指定通道 | 4 次迭代共享同一套投影，预测状态为 4 维 | 各 293 |

普通网络的前向顺序是**输入线性投影 → 加固定正弦位置编码 → 因果 Transformer 块 → LayerNorm → 线性输出 4 个数**。每块先对归一化后的隐藏状态做多头注意力并加残差，再做归一化、两层 GELU 前馈网络并加残差。宽 64 的模型前馈层为 $64\to256\to64$。原始状态版在完整前缀中也能访问上一步；双状态版把这一对直接放进同一位置。

23 维输入依次是当前状态对（8）、前一状态对（8）、上一预测位置已揭晓的答案（4）、当前与上一个状态对的能量（各 1）、常数（1）。首个位置缺少的历史项补零。例如预测 $x_3$ 时，“已揭晓的答案”是 $x_2$。能量按已知共享度量计算，所以带构造特征的模型得到了原始状态版没有显式收到的先验。

受限网络有一个共享查询投影、两个键投影和两个值投影，共 $9\times9+2(9\times10)+2(4\times4)=293$ 个参数。预测状态从零开始，两个因果注意力分支分别读取已揭晓标签和当前预测状态。**在精确初始化时**，对整个前缀的一次更新可写成 $V^{(\ell+1)}=V^{(\ell)}+S_{<}Y-SV^{(\ell)}$。$S$ 是由状态对及共享几何计算的因果归一化权重，$S_{<}$ 只保留严格过去，$Y$ 是各位置的真实下一步。由同一组权重执行四次更新。三个版本分别从理论矩阵、加相对范数 10% 扰动的理论矩阵、Xavier 随机矩阵开始；进入训练后，五个投影矩阵都可以更新。[模型定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_models.py)

### 怎样训练，怎样选出最终模型

每轮打乱本组的全部训练轨迹，为每条轨迹等概率抽一个前缀长度 $L\in\{16,32,64\}$。一次取 64 条。长度 $L$ 代表 $L$ 次预测，实际输入 $x_0,\ldots,x_L$，依次监督 $x_2,\ldots,x_{L+1}$。每个位置读取真实历史，填充位置不计分。记第 $i$ 条轨迹的长度为 $L_i$，训练损失为

$$
\mathcal L=\frac1B\sum_{i=1}^B\frac1{L_i}\sum_{t=1}^{L_i}\frac{\|\hat x_{i,t+1}-x_{i,t+1}\|_2^2}{4},\qquad B=64.
$$

| 环节 | 实际做法 |
|---|---|
| 优化 | AdamW，$\beta=(0.9,0.999)$，$\epsilon=10^{-8}$。矩阵权重衰减为 $10^{-4}$，一维参数不衰减。梯度范数裁到 1。前 5% 步线性预热，其后余弦衰减至峰值的 10%。使用 FP32。 |
| 选择学习率 | 每组每个模型比较 $10^{-4},3\times10^{-4},10^{-3}$。每个学习率用 2 个种子各跑 10 轮，按第 10 轮的平均验证成绩选择。两组七个模型最终均选 $10^{-3}$。共 **84 次调参**。 |
| 正式训练 | 每个组、每个模型独立用 5 个种子训练 100 轮。每个种子在恒能量组更新 12,800 步，在变能量组更新 14,400 步。共 **70 次正式训练**。 |
| 选权重与测试 | 每轮在 64 个验证系统上计算 $T=32$ 最后 8 步的 NMSE；保存验证值最低的轮次，同分取较早轮。冻结权重，在 128 个未见系统上前向预测。训练最小化所有有效位置的原单位 MSE，选模与主测试使用逐轨迹能量归一后的末 8 步误差。 |

[训练循环与损失](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_engine.py) · [冻结训练配置](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/training/prereg/locked_spec.json) · [正式模型与权重](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/weights_index.csv)

**最直接的发现来自同一条轨迹。** 一个模型可以把下一步预测到约 $10^{-11}$ 的误差，换一个合法初态，仍可能暴露出很大的算子误差。另一个边界出现在训练实验里：普通 Transformer 在未见系统上的 32 步预测很准，把上下文延长到 128 步后会显著退化。

## 四项机制实验

| 实验与问题 | 我们怎样测 | 观察到了什么 |
|---|---|---|
| M1 · 核归一化改变了什么？ | 在周期、振幅和相位的 288 个组合中，比较原核权重 raw 与按源样本自核归一化的 source。检验待拟合目标能否由同一组核特征表示。 | source 的目标在 **288/288** 格相容，raw 在 **96/288** 格相容。另做的六周期对照中，只改初始相位，raw 的稳态残差就从正负 $1/130$ 交替变为全零。128 组振幅加倍对照中，非零目标失配均变为 8 倍。这个倍数衡量目标失配。 |
| M2 · 未见系统能否沿用同一几何？ | 同一参数 τ 下，让不同系统共用状态度量。比较 144 个留出系统、每系统两个初态上的共享核和欧氏核，同时检查能量与残差预算。 | 288 条测试轨迹均满足预算，单位能量最大漂移 $1.27\times10^{-13}$。非零 τ 的四个参数格在 $T=16$ 均由共享核取得更低的平均预测误差，在 $T=4$ 有两格排序相反。 |
| R1 · 预测准确后，学到了多少动力学？ | 在 20 个历史数据足以辨识的衰减系统上，只在线更新一遍。冻结同一个估计器，分别检查原轨迹的自然下一步和整个空间的算子误差。 | $N=399$ 时，自然下一步绝对误差最大 **4.78×10⁻¹¹**，全域算子误差却在 **0.121–2.010**。用相同历史做批量最小二乘，全域误差最大 **5.99×10⁻¹³**。 |
| M3 · 指定的 Attention 构造是否执行 CKD？ | 用两套独立实现逐层比较 token 输出和矩阵更新，在 19 条输入、380 个配置上做深度与精度检查。 | $T\le16$ 的逐层比较最大缩放差 **2.48×10⁻¹⁵**。长前缀压力测试中，19/380 个配置至少有一项等价性检查超过 FP64 阈值，均为 $T=64$、source 求和、步长 1。有限精度的中间层可以放大误差。 |

**R1 的对照尤其能解释原因。** 在同一个冻结快照上额外做 32 次更新，交替重放早期两个样本，算子误差从 **0.487149** 降到 **0.022693**。把同样两个早期样本分块重放，误差为 **0.390121**。交替重放末尾两个样本，误差仍为 **0.487149**。衰减轨迹后期的输入几乎沿同一方向，后续观测对其他方向的约束很弱。这个例子还说明，样本的访问顺序会影响单遍算法最终学到的算子。

逐项证据见 [M1 与 R1](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)、[M2](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m2_formal/RESULTS.md)、[M3](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)。[原实验设计](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/CKD_Route_A_Experimental_Design_v1_1.md)记录了扫描范围、对照和预设判据。

## 训练结果

训练用四维状态。每个实验组有 256 个训练系统、64 个验证系统和 128 个未见测试系统。这两组使用配对的系统。**恒能量组**保持初始幅度和衰减因子固定。**变能量组**交叉取三个衰减因子和三个初始幅度。每组完成 42 次调参和 35 次正式训练，后者覆盖 7 个模型、每个 5 个随机种子。原训练、先导试验、评测与相关开销合计占用一张 GPU 约 3.44 小时。

主指标是长度 32 的最后 8 个位置。对每条轨迹，用预测平方误差之和除以目标平方和，再对条件、方向、系统和正式种子取平均。**NMSE 越低越好，始终预测零的分数为 1。**

| 方法 | 恒能量 NMSE | 变能量 NMSE |
|---|---:|---:|
| 因果普通最小二乘（OLS），只用已揭晓的历史 | 2.34×10⁻³⁰ | 2.39×10⁻³⁰ |
| 核岭回归（KRR），正则系数在验证集选取 | 0.00297 | 0.01412 |
| 普通 Transformer，输入原始状态序列 | **0.00546** | **0.01555** |
| 普通 Transformer，输入相邻两步状态 | 0.00624 | 0.01612 |
| 普通 Transformer，输入按构造准备的因果特征 | 0.00566 | 0.01313 |
| 共享参数的受限模型，按 CKD 构造初始化后训练 | 0.11180 | 0.27063 |
| 同一受限模型，随机初始化后训练 | 0.19087 | 0.39738 |
| 小型普通 Transformer，构造特征输入 | 0.52754 | 0.60698 |

普通 Transformer 可以学会这些未见线性系统的短程预测。大模型约 20 万参数，受限模型 293 参数，小型普通模型 1,116 参数；三者的架构与容量均影响解释。对同一受限架构，随机初始化减去 CKD 初始化的配对 NMSE 差分别为 **0.0791**（95% 区间 0.0260–0.1328）与 **0.1267**（0.0284–0.2260）。原始状态与显式两步输入的普通 Transformer 之差在两组的区间都跨零。在线 OLS 在无噪线性任务上达到数值精度，是理解这些分数时最重要的参照。

![未见系统上的上下文长度实验](https://raw.githubusercontent.com/AlexenderSokolov/CKD_paper/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.png)

训练长度为 16、32、64，图中阴影处的 128 超出训练范围。原始状态 Transformer 在恒能量组从 $T=32$ 的 **0.00546** 变为 $T=128$ 的 **1.149**，在变能量组从 **0.01555** 变为 **39.94**。后一个数对低能量轨迹的分母敏感；同一比较的能量加权 NMSE 也从 **0.0118** 升至 **1.437**，五个种子的平均原单位 RMSE 从 **0.0459** 升至 **0.3995**。KRR 在该组的 tail-8 NMSE 则从 **0.01412** 降至约 **0.00007**。这组结果衡量随前缀延长的因果下一步预测，每一步都能看到真实历史。

**模型是否学到了 CKD 的更新规则？** 变能量组里对 5 个可干预模型、各 5 个种子，在 8 个查询位置分别执行 5 种操作，得到 1,000 个干预文件。以完整输入为参照，清零能量通道后，按目标能量归一的输出变化在 CKD 初始化受限模型为 **0.1424**，在普通构造特征 Transformer 为 **0.0131**。这些数测量输入依赖。当前证据支持指定网络可执行 CKD，也支持普通 Transformer 能在未见系统上预测；其内部是否自行形成同一更新规则仍未确定。

## 从哪里复核

| 想查什么 | 入口 |
|---|---|
| 整套代码与执行顺序 | [实验代码导航](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/README.md) |
| 主成绩、逐种子误差和统计区间 | [完整主表](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/primary_table.csv) · [70 个种子结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/formal_seed_nmse.csv) · [配对区间](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/paired_contrasts.json) |
| 长度、噪声、参数外推、每个位置的误差 | [长度对照](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/length_generalization.csv) · [全部评测指标](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/metrics.csv) · [逐位置分位数](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/position_errors.csv) |
| 模型依赖了哪些输入 | [逐种子干预](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/intervention_response_by_seed.csv) · [与解析参照的输出距离](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/functional_distances.csv) |
| 权重、审计与运行成本 | [70 份推理权重索引](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/weights_index.csv) · [重新推理的成绩](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/final_review/weight_replay.csv) · [原始归档校验清单](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/raw_sha256.json) · [训练成本](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/training_resources.csv) · [推理成本](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/costs.csv) |

本轮从逐轨迹预测重新计算了 70 个正式种子成绩，核对 1,515 个原始归档，并在全部 70 份导出的权重上重新生成各组的 128 个测试系统，重做长度 32 的前向推理。逐种子 NMSE 与原表的最大绝对差为 **9.31×10⁻⁹**。CPU 侧重做 M1/R1 原始数组核查，核对 M2 全部 384 条开发和测试轨迹的哈希，并从 M3 已有记录重建数值检查和图表。原始逐轨迹预测和逐轮优化器快照保留在实验工作区；仓库保存推理权重、生成器、结果表、校验记录及复现程序。此次复核复用已训练的模型。



---

<a id="source-e01"></a>

# E01｜冻结正式训练评测摘要

原始来源：[打开来源](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/train_eval/results/summary.md)。

# Frozen training evaluation

The primary panel uses unseen systems, clean T=32 trajectories, and the last eight prediction positions. NMSE averages the dimensionless SSE/target-energy ratio across conditions, directions, systems and optimization seeds. RMSE and MAE are in the original state units.

| Arm | Tuning complete / planned | Formal complete / planned | Verified intervention files |
| --- | ---: | ---: | ---: |
| T_CONST | 42 / 42 | 35 / 35 | 0 |
| T_VAR | 42 / 42 | 35 / 35 | 1000 |

## Primary results

| Arm | Method | Runs | NMSE | Energy-weighted NMSE | RMSE | MAE |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| T_CONST | krr | 1 | 0.00296878 | 0.00287 | 0.020673 | 0.0144195 |
| T_CONST | krr_b1 | 1 | 0.0126363 | 0.0122935 | 0.0427858 | 0.030617 |
| T_CONST | lag2 | 1 | 1.69153 | 1.65844 | 0.49695 | 0.393096 |
| T_CONST | ols | 1 | 2.33586e-30 | 2.32391e-30 | 5.88264e-16 | 3.75942e-16 |
| T_CONST | persistence | 1 | 2.73242 | 2.80424 | 0.646203 | 0.531228 |
| T_CONST | procrustes | 1 | 7.22484e-31 | 6.92253e-31 | 3.21066e-16 | 1.91229e-16 |
| T_CONST | ridge | 1 | 1.12696e-15 | 1.05757e-15 | 1.25492e-08 | 4.59044e-09 |
| T_CONST | row_raw | 1 | 0.109375 | 0.10678 | 0.126098 | 0.100544 |
| T_CONST | row_raw_b1 | 1 | 0.125679 | 0.121999 | 0.134785 | 0.108779 |
| T_CONST | row_raw_d4_b1 | 1 | 0.328475 | 0.324578 | 0.219848 | 0.178929 |
| T_CONST | row_source | 1 | 0.109375 | 0.10678 | 0.126098 | 0.100544 |
| T_CONST | row_source_b1 | 1 | 0.125679 | 0.121999 | 0.134785 | 0.108779 |
| T_CONST | row_source_d4_b1 | 1 | 0.328475 | 0.324578 | 0.219848 | 0.178929 |
| T_CONST | source_depth_T_b1 | 1 | 0.103452 | 0.100173 | 0.122134 | 0.0974386 |
| T_CONST | source_fixedpoint_b1 | 1 | 0.103452 | 0.100173 | 0.122134 | 0.0974386 |
| T_CONST | source_only | 1 | 132.627 | 104.598 | 3.94661 | 1.53722 |
| T_CONST | source_only_b1 | 1 | 629.041 | 525.063 | 8.84235 | 4.5854 |
| T_CONST | tied_exact | 5 | 0.111802 | 0.108383 | 0.12704 | 0.102183 |
| T_CONST | tied_perturbed | 5 | 0.111805 | 0.108386 | 0.127042 | 0.102186 |
| T_CONST | tied_xavier | 5 | 0.190872 | 0.183069 | 0.163256 | 0.130464 |
| T_CONST | transformer_pair | 5 | 0.00623555 | 0.0059474 | 0.0297575 | 0.0225053 |
| T_CONST | transformer_prepared | 5 | 0.00566366 | 0.00540328 | 0.0282563 | 0.0211475 |
| T_CONST | transformer_prepared_small | 5 | 0.527545 | 0.514595 | 0.276759 | 0.221293 |
| T_CONST | transformer_raw | 5 | 0.0054583 | 0.00523566 | 0.0277869 | 0.0210239 |
| T_CONST | zero | 1 | 1 | 1 | 0.385889 | 0.31722 |
| T_VAR | krr | 1 | 0.0141165 | 0.0334371 | 0.0773308 | 0.0353394 |
| T_VAR | krr_b1 | 1 | 0.0529603 | 0.1218 | 0.147592 | 0.0704011 |
| T_VAR | lag2 | 1 | 1.72076 | 1.67497 | 0.54732 | 0.372673 |
| T_VAR | ols | 1 | 2.38611e-30 | 2.37874e-30 | 6.52246e-16 | 3.55506e-16 |
| T_VAR | persistence | 1 | 2.75678 | 2.81868 | 0.710004 | 0.502008 |
| T_VAR | ridge | 1 | 1.47296e-14 | 1.79273e-15 | 1.79059e-08 | 5.337e-09 |
| T_VAR | row_raw | 1 | 0.342938 | 0.232624 | 0.203969 | 0.140695 |
| T_VAR | row_raw_b1 | 1 | 0.342938 | 0.232624 | 0.203969 | 0.140695 |
| T_VAR | row_raw_d4_b1 | 1 | 0.458932 | 0.241351 | 0.20776 | 0.158736 |
| T_VAR | row_source | 1 | 0.286163 | 0.353502 | 0.25144 | 0.156942 |
| T_VAR | row_source_b1 | 1 | 0.309861 | 0.185939 | 0.182357 | 0.132753 |
| T_VAR | row_source_d4_b1 | 1 | 0.481322 | 0.265044 | 0.217719 | 0.166458 |
| T_VAR | source_depth_T_b1 | 1 | 0.232884 | 0.169904 | 0.174317 | 0.121752 |
| T_VAR | source_fixedpoint_b1 | 1 | 0.232884 | 0.169904 | 0.174317 | 0.121752 |
| T_VAR | source_only | 1 | 1310.2 | 153.238 | 5.23505 | 2.38797 |
| T_VAR | source_only_b1 | 1 | 2573.55 | 399.178 | 8.4493 | 4.36229 |
| T_VAR | tied_exact | 5 | 0.270631 | 0.1723 | 0.175542 | 0.127057 |
| T_VAR | tied_perturbed | 5 | 0.271004 | 0.172286 | 0.175534 | 0.127083 |
| T_VAR | tied_xavier | 5 | 0.397379 | 0.243887 | 0.207061 | 0.153195 |
| T_VAR | transformer_pair | 5 | 0.0161215 | 0.0121005 | 0.0465045 | 0.0314221 |
| T_VAR | transformer_prepared | 5 | 0.0131303 | 0.00921409 | 0.0404619 | 0.0275108 |
| T_VAR | transformer_prepared_small | 5 | 0.606977 | 0.521822 | 0.305483 | 0.214556 |
| T_VAR | transformer_raw | 5 | 0.0155508 | 0.0117846 | 0.0458982 | 0.0311255 |
| T_VAR | zero | 1 | 1 | 1 | 0.4229 | 0.298779 |

## Paired differences

Differences subtract the second method from the first. Each marginal 95% interval uses 10,000 paired draws of systems, within-system directions and global training seeds. The nine variable-arm conditions share a direction draw. The practical difference threshold is 0.01 NMSE.

| Arm | First | Second | Difference | Marginal 95% interval |
| --- | --- | --- | ---: | --- |
| T_CONST | source_only | krr | 132.624 | 61.847, 242.929 |
| T_CONST | tied_xavier | tied_exact | 0.0790701 | 0.0259735, 0.132845 |
| T_CONST | transformer_prepared | tied_xavier | -0.185208 | -0.237712, -0.132492 |
| T_CONST | transformer_raw | transformer_pair | -0.000777255 | -0.00182196, 0.00019059 |
| T_CONST | source_only_b1 | krr_b1 | 629.029 | 432.608, 879.797 |
| T_VAR | source_only | krr | 1310.19 | 1049.02, 1606.74 |
| T_VAR | tied_xavier | tied_exact | 0.126748 | 0.0283854, 0.226007 |
| T_VAR | transformer_prepared | tied_xavier | -0.384248 | -0.481848, -0.286655 |
| T_VAR | transformer_raw | transformer_pair | -0.000570786 | -0.00183, 0.000697632 |
| T_VAR | source_only_b1 | krr_b1 | 2573.5 | 2111.06, 3088.49 |

## Scope and supporting data

The release recorded 0 failed formal runs. Each trained-method headline requires all five planned seeds. Zero-energy prompts have no normalized score. Numerical failures suppress the complete-sample estimate. Deterministic references contribute one prediction per trajectory.

The functional distance table uses true target energy to normalize output differences. Its development-set separation flag uses a distinct threshold of 0.01. Prefix-local lambda modifications probe trained-model output dependence. A mechanism interpretation requires distinguishable references, consistent legal-input responses, and compatible interventions. Free-hidden-state Transformers have no designated CKD update state.

The secondary panels cover lengths 16, 64 and 128, seen systems with new trajectories, variable-arm parameter extrapolation, and constant-arm noise. Process-noise comparisons use the noisy next state and conditional mean. Observation-noise comparisons use noisy and clean next states.

The inference costs include full-prefix feature construction and dense forward execution, with ten warmups and thirty timed repeats. Training-resource rows separate measured run time, exact dense forward MAC counts, and estimated training matrix-operation FLOPs. Runtime and memory depend on the recorded hardware.

See metrics.csv, position_errors.csv, functional_distances.csv, paired_contrasts.json, costs.csv, training_resources.csv and audit.json for the underlying measurements.



---

<a id="source-e02"></a>

# E02｜M1 原始周期生成器（冻结代码）

原始来源：[打开来源](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/periodic.py)。

~~~python
"""Periodic CKD: compare online errors, triangular fixed points, and phase limits."""
import numpy as np
from scipy.linalg import solve_triangular

TOL = 1e-10


def triangle(gram, labels, source, row):
    kappa = gram.diagonal()
    weights = np.tril(gram.copy())
    if source:
        weights /= kappa[None, :]
    if row:
        totals = weights.sum(axis=1)
        if np.any(totals <= 0):
            raise ValueError("row normalization requires positive row sums")
        weights /= totals[:, None]
    rhs = np.tril(weights, -1) @ labels
    return solve_triangular(weights, rhs, lower=True)


def orbit(period, amplitude, angle):
    t = np.arange(period)
    states = amplitude * np.cos(2 * np.pi * t / period + angle)
    return states


def projected_limit(features, labels, source):
    gram = features @ features.T
    kappa = gram.diagonal()
    h = labels if source else kappa * labels
    left, s, _ = np.linalg.svd(features, full_matrices=True)
    cutoff = np.finfo(float).eps * max(features.shape) * s[0]
    rank = int(np.count_nonzero(s > cutoff))
    z = left[:, rank:]
    rhs = z.T @ h
    # For source the internal residual has units of label / self-kernel.
    if z.shape[1]:
        coeff = np.linalg.solve(z.T @ np.tril(gram) @ z, rhs)
        limit = z @ coeff
        if source:
            limit = limit * kappa
    else:
        limit = np.zeros_like(labels)
    return np.linalg.norm(rhs), limit, rank


def run_case(key, states, scale, cycles, arrays, angle=None, amplitude=None):
    period = len(states)
    current = np.roll(states, -1)
    labels = np.roll(states, -2)
    features = np.column_stack([np.ones(period), current/scale, states/scale])
    kappa = np.einsum("ij,ij->i", features, features)
    gram = features @ features.T
    idx = np.arange(2 * period) % period
    short_gram = gram[np.ix_(idx,idx)]
    rows = []
    arrays[key + "_states"] = states
    arrays[key + "_labels"] = labels
    for source, method in [(False, "raw"), (True, "source")]:
        mismatch, limit, rank = projected_limit(features, labels, source)
        read_scale = np.ones(period) if source else kappa
        update_scale = 1 / kappa if source else np.ones(period)
        errors = np.empty((cycles, period))
        w = np.zeros(features.shape[1])
        for cycle in range(cycles):
            for i, feature in enumerate(features):
                err = labels[i] - (w @ feature) / read_scale[i]
                errors[cycle, i] = err
                w += (update_scale[i] * err) * feature
        prefix = labels[idx] - errors[:2].ravel()
        ref = triangle(short_gram, labels[idx], source, False)
        ref_row = triangle(short_gram, labels[idx], source, True)
        short_gap = max(float(np.max(np.abs(ref - prefix))),
                        float(np.max(np.abs(ref_row - prefix))))
        assert short_gap < TOL
        tag = key + "_" + method
        arrays[tag + "_online_residual"] = errors
        arrays[tag + "_steady"] = limit
        record = dict(case=key, method=method, rank=rank, mismatch=float(mismatch),
                      max_short_gap=short_gap, cycles=cycles, phase_limit=limit.tolist(),
                      tail=errors[-1].tolist(), transient=float(np.max(np.abs(errors[-1]-limit))))
        if angle is not None:
            omega = 2*np.pi/period
            theta = omega*np.arange(1, period+1) + angle
            hz = np.cos(3*theta)
            projection = hz - features @ np.linalg.lstsq(features, hz, rcond=None)[0]
            expected = 0 if source else amplitude**3*abs(np.cos(omega))*np.linalg.norm(projection)/128
            record["harmonic_gap"] = float(abs(mismatch-expected))
            assert record["harmonic_gap"] < TOL
        rows.append(record)
    return rows


def run_periodic(arrays):
    rows = []
    rows.extend(run_case("integer_three", np.array([1., 2., -3.]), 4, 256, arrays))
    rows.extend(run_case("integer_six", np.array([2., 1., -1., -2., -1., 1.]), 4, 256, arrays))
    for phase_name, phase in [("zero",0.), ("null",np.pi/6),
                              ("below",np.pi/6-.01), ("above",np.pi/6+.01)]:
        rows.extend(run_case("six_"+phase_name, orbit(6,1.,phase), 8, 256, arrays, phase, 1.))
    for p in [3,4,5,6,8,12]:
        for j in range(16):
            seed = np.random.SeedSequence([12064,p,j])
            u = np.random.Generator(np.random.PCG64(seed)).random()
            for a in [.5,1.,2.]:
                key = f"grid_P{p}_j{j}_A{a:g}"
                cases = run_case(key, orbit(p,a,2*np.pi*u), 8, 256, arrays, 2*np.pi*u, a)
                for row in cases:
                    row.update(period=p, amplitude=a, phase_index=j, phase_u_hex=float(u).hex())
                rows.extend(cases)
    for tau, seed, p in [(.5,12031,3),(-.5,12032,6)]:
        rng = np.random.Generator(np.random.PCG64(seed))
        metric = np.array([[1,tau],[tau,1]])
        for j in range(32):
            first = rng.standard_normal(2)
            x1,x0 = first / np.sqrt(first @ metric @ first)
            states = [x0,x1]
            for _ in range(p-2):
                states.append(-2*tau*states[-1]-states[-2])
            rows.extend(run_case(f"init_P{p}_{j}", np.array(states), 4, 64, arrays))
    for key, expected in [("six_zero",np.tile([-1,1],3)/130),
                          ("six_null",np.zeros(6)), ("integer_six",np.tile([-1,1],3)/5)]:
        np.testing.assert_allclose(arrays[key+"_raw_steady"], expected, atol=1e-12)
    return rows


~~~


---

<a id="source-e03"></a>

# E03｜M1 定向六周期原表（冻结 CSV）

原始来源：[打开来源](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/tables/m1_directed_six.csv)。

~~~csv
case,mismatch,limit_signed,cycle256_signed,transient
six_zero,0.009568319307746976,"[-0.007692307692307866, 0.007692307692306895, -0.007692307692306873, 0.007692307692307819, -0.00769230769230879, 0.007692307692308813]","[-0.0071674412617513394, 0.004230911003059834, -0.011650035717038376, 0.007127764422767857, -0.004329780033655917, 0.011591449123994124]",0.003957728024731503
six_below,0.00028700652373432167,"[-0.00023073461694240663, 0.00023073461694284996, -0.00023073461694373063, 0.00023073461694416765, -0.0002307346169437238, 0.00023073461694284332]","[-0.0018763318689275499, -0.004060673727447561, -0.002845480313409027, 0.0017972682359783665, 0.003969315649237748, 0.0028333488874241163]",0.004291408344390411
six_null,6.544525646953754e-16,"[2.081730760279394e-16, -7.164611948274739e-16, 7.653684362660227e-16, -3.059875589050372e-16, -2.023005598944966e-16, 2.5120780133304575e-16]","[-0.0016857419228262227, -0.004296550452476122, -0.002580913775520777, 0.001606080175015956, 0.004205597195802824, 0.0025697515587035777]",0.004296550452475406
six_above,0.00028700652373210854,"[0.00023073461694153818, -0.00023073461694165766, 0.00023073461694162763, -0.00023073461694147769, 0.00023073461694135775, -0.00023073461694138805]","[-0.0014949999758500088, -0.004531989089590516, -0.0023161064536111, 0.0014147478495099008, 0.004441449917344853, 0.0023059143340323027]",0.0043012544726488584


~~~
