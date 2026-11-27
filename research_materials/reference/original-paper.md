# 10｜原论文与新增成果

← [09｜实例与反例](../experiments/cases.md) · [研究总纲](../README.md) · [命题与证明索引](proofs.md) · [11｜结论版本与开放问题](versions-and-open-questions.md) →

[返回首页](../README.md) · [状态与勘误](versions-and-open-questions.md) · [来源](../provenance/README.md)

原稿从表示等价进入隐含目标，再由 source 预算连接共享二阶几何与网络构造。本页把 **9 项编号结果**接回当前专题，并标出新增成果最适合进入的三个接口。读索引可掌握结构，展开各项可核对条件、原标签与完整去向。


## 1. 原稿基准与论证顺序

对照基准是 `AlexenderSokolov/CKD_paper` 的作者稿快照，完整阅读入口为[原稿 PDF](https://chatgpt.com/library?file_id=libfile_dcf2bb8bfc008191b68c9502492906c7&account_id=personal)。原稿的唯一 Figure 是 normalization 图；研究材料中的“Fig12”沿用后续算子恢复诊断的历史名称。实例与实验身份分别见[实例册](../experiments/cases.md)和[实验页](../experiments/README.md)。

```mermaid
flowchart TD
  A["递推与 direct/lifted 定义"] --> B["Thm1 同权重逐层等价"]
  A --> C["Lemma1 隐含目标"]
  C --> D["Prop2 raw 失败例"]
  C --> E["Thm2 source 预算"]
  E --> F["Cor1 有限阶应用"]
  G["Thm3 共享几何"] --> H["Cor2 共享网络族"]
  E --> H
  I["Prop1 实现与 Prop3 深度"] --> H
```

Theorem 1 处理表示与算法的相容性，Theorem 2 给出预测误差的耗散，Theorem 3 确定具有共同几何的二阶系统族。Corollary 2 将这三条线与实现、深度结论汇合。


<a name="page-detail-01"></a>

<details>
<summary>冻结快照与原始源码入口</summary>


基准为 `main` 快照 `8d0414a544d90751ce9dbe70d647232ca51b187c`，核对材料包括完整作者稿源码与 PDF。

| 原文部分 | 作用与源码 |
|---|---|
| Introduction | 二阶动力学、升维接口与动机：[01_introduction.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/01_introduction.tex) |
| Problem and Causal Kernel Descent | direct/lifted、核与归一化、同权重等价、双头实现：[02_framework.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) |
| Main Results | 隐含目标、反例、预算、深度、共享几何与网络族：[03_main_results.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) |
| Numerical Illustration | normalization 图及解释：[04_numerical_illustration.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/04_numerical_illustration.tex) |
| Core appendix | 反例、attention、几何表示与实验协议：[appendix_core.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) |


</details>


## 2. 九项结果的阅读索引

| 原稿编号 | 回答的问题与当前入口 |
|---|---|
| Theorem 1 | direct 与 lifted 如何逐层对应？[表示页 REP-02](../theory/01_representation.md) |
| Proposition 1 | 一步 CKD 怎样由双头实现？[实现页 IMP-02/03](../theory/07_realization.md) |
| Lemma 1 | 固定点实际拟合什么目标？[隐含目标页](../theory/02_targets.md) |
| Proposition 2 | 哪个有界 AR(2) 给出 raw 失败？[相容性页](../theory/03_compatibility.md) |
| Theorem 2 | source 如何耗散预测误差？[预测页 PRED-01/02](../theory/04_prediction.md) |
| Corollary 1 | 预算怎样应用到有界 AR(p)？[预测页 PRED-03](../theory/04_prediction.md) |
| Proposition 3 | 固定前缀需要怎样的深度？[实现页 IMP-04/06](../theory/07_realization.md) |
| Theorem 3 | 哪些 companion 系统共享 $G_\tau$？[几何页 GEO-03](../theory/05_geometry.md) |
| Corollary 2 | 如何构造对未知 $Q$ 共享参数的网络族？[IMP-05](../theory/07_realization.md)、[GEO-08](../theory/05_geometry.md) |


<a name="page-detail-02"></a>

<details>
<summary>Theorem 1 · Exact direct–lifted equivalence</summary>


**原标签：** `thm:equivalence`。

**结果：** 在同一组标量权重下，direct 预测等于 lifted 预测第一块的逐层投影。

**条件：** attention 矩阵、步长和深度相同，初值满足投影一致。

**当前位置：** [REP-02](../theory/01_representation.md)。新增说明区分时间阶数、状态维数、核特征维数，以及表示等价、深度收敛、预测一致、算子恢复四类保证。


</details>



<a name="page-detail-03"></a>

<details>
<summary>Proposition 1 · Attention realization</summary>


**原标签：** `prop:attention`。

**结果：** 两个指数头实现一次 CKD 更新；row-softmax 版本采用匹配分母。

**条件：** exact prepared tokens、source-corrected scores；移位头含零分数、零 value 的边界源。

**当前位置：** [IMP-02/03](../theory/07_realization.md)。展开完整 Q/K/V、BOS 分母，以及 direct/lifted 的值映射。


</details>



<a name="page-detail-04"></a>

<details>
<summary>Lemma 1 · The fixed-point interpolation target</summary>


**原标签：** `lem:target`。

**结果：** 行缩放保持固定点，列缩放决定隐含目标。

**条件：**

$$
A_{t,s}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s,\qquad
d_t,c_t>0,\quad\kappa_t>0.
$$

**当前位置：** [隐含目标页](../theory/02_targets.md)。接四种归一化与 raw 的缩放目标投影表达；R02 最小化表述的修正统一见[状态页](versions-and-open-questions.md)。


</details>



<a name="page-detail-05"></a>

<details>
<summary>Proposition 2 · A bounded AR(2) counterexample</summary>


**原标签：** `prop:counterexample`。

**结果：** 一条有界二阶轨道上，raw 深度迭代收敛，而固定点预测保留非零残差。

**条件：** $x_0=1,x_1=2$，$x_{t+1}=-x_t-x_{t-1}$，齐次线性核；固定前缀步长 $\eta=1/13$。

**当前位置：** [相容性页](../theory/03_compatibility.md)。接同三周期 affine 成功、同 affine 核六周期失败、周期一般判据与指数核成功控制。它们把原来的具体反例组织成目标可实现性机制。


</details>



<a name="page-detail-06"></a>

<details>
<summary>Theorem 2 · Direct pair-kernel residual budget</summary>


**原标签：** `thm:budget`。

**结果：** source 固定点满足精确投影能量恒等式。

**条件：** $y_t=W_g\phi_t$，$W_g$ 为 HS 算子，$\kappa_t>0$，在线初值 $W_0=0$。从加权预算推出非加权残差趋零时，另需自核上界。

**当前位置：** [PRED-01/02](../theory/04_prediction.md)。接一般初值、噪声/不精确可实现以及预算缺口；[恢复页](../theory/06_recovery.md)进一步研究剩余算子误差。


</details>



<a name="page-detail-07"></a>

<details>
<summary>Corollary 1 · Bounded linear recursions of finite order</summary>


**原标签：** `cor:porder`。

**结果：** 将抽象预算用于有界 AR(p)。

**条件：** 拼接状态 $\zeta_t$ 有界，使用仿射核 $1+\zeta^\top\xi$ 与 source 规则。

**当前位置：** [PRED-03](../theory/04_prediction.md)。若 $B=[A_1\ \cdots\ A_p]$、$\lVert\zeta_t\rVert\le R$，表示矩阵为 $(0,B)$，残差平方和界写成

$$
(1+R^2)\sum_j\lVert A_j\rVert_F^2.
$$


</details>



<a name="page-detail-08"></a>

<details>
<summary>Proposition 3 · Fixed-context depth convergence</summary>


**原标签：** `prop:depth`。

**结果：** 每个固定前缀的迭代收敛到唯一固定点；source 在匹配步长下至多 $T$ 层精确到达。

**条件：** 下三角矩阵具有正对角，且

$$
\max_{t\le T}|1-\eta A_{tt}|<1.
$$

精确 $T$ 层终止使用 $A=L,\eta=1$。

**当前位置：** [IMP-04/06](../theory/07_realization.md)。接 A5 二项式误差与固定深度量词，并分别登记 row-softmax 和 source-only 的层递推。


</details>



<a name="page-detail-09"></a>

<details>
<summary>Theorem 3 · Companion isometries of Gτ</summary>


**原标签：** `thm:geometry`。

**结果与条件：** 对实矩阵、$|\tau|<1$，

$$
C^\top G_\tau C=G_\tau
\quad\Longleftrightarrow\quad
A_2=Q\in O(d),\quad A_1=\tau(Q-I).
$$

**当前位置：** [GEO-03](../theory/05_geometry.md)。补齐四块矩阵证明、defect、全族公共度量唯一性及统一表示范数。


</details>



<a name="page-detail-10"></a>

<details>
<summary>Corollary 2 · Fixed-τ causal realization</summary>


**原标签：** `cor:fixedtau`。

**结果：** 同一组仅依赖 $(d,\tau)$ 的构造参数，对任意未知 $Q$ 形成端点预测一致的网络族。

**条件：** 固定 $d,0<|\tau|<1$；非零初始 pair 先做能量归一化；使用 exact tokens、source-only、$\eta=1$。量词为**每个前缀 $T$ 使用深度 $T$**，参数共享于 $Q$。

**当前位置：** [IMP-05](../theory/07_realization.md)、[GEO-08](../theory/05_geometry.md)。接两种尺度、$Q$ 无关预算、读出定义，以及 A5 所说明的固定深度边界。


</details>


## 3. 三个接口：新成果接入原稿的位置

### 接口一｜由隐含目标进入周期可实现性

Lemma 1 把固定点预测与在线投影写成

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\qquad
h_t=\kappa_tc_ty_t,\qquad
W_t=W_{t-1}+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

raw 取 $c_t=1$，source 取 $c_t=1/\kappa_t$。这一步确定拟合目标；Proposition 2 展示三周期线性特征与缩放标签的不相容。R04 周期判据再把具体计算推广为评价值域条件，用左零空间定位失配方向。

因此，周期判据与稳态残差公式适合紧接 Lemma 1、Proposition 2。配图可同时放 raw 失败与成功实例：严格正定指数核在相异有限周期点上插值任意缩放标签，为可实现性机制提供正面控制。完整条件与证明见[相容性页](../theory/03_compatibility.md)。

### 接口二｜由预算中的剩余项进入算子恢复

Theorem 2 的恒等式为

$$
\sum_{t=1}^N\frac{\lVert y_t-v_t^*\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

右端把初始能量分为已消耗的预测误差与剩余算子误差。预算是否耗尽，正是恢复研究的入口。Fig12、周期缺口、PE 及 RKHS 条件都接在这里，说明同一预算恒等式下的不同恢复行为。

主文可选最清楚的边界命题，附录保留具体充分条件与反例。引用时区分周期/非周期、有限维/无限维、物理系数/完整 RKHS 算子；当前各项范围与状态见[恢复页](../theory/06_recovery.md)及[状态页](versions-and-open-questions.md)。

### 接口三｜由共享几何进入统一预算与网络族

Theorem 3 确定 $G_\tau$-等距族，使轨道能量恒定。四轮材料进一步计算

$$
B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2},\qquad
\lVert W_g\rVert_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
$$

单位能量轨迹的指数自核为 $e$，从而得到统一预算 $ed/(1-\tau^2)$；原尺度轨迹使用自己的指数核，自核为 $e^{s_\tau^2}$。这组定量结果适合放在 Theorem 3 与 Corollary 2 之间。

Corollary 2 随后接入精确双头与深度幂零性，得到“每个 $T$ 采用深度 $T$、参数独立于未知 $Q$”的网络族。A5 的固定深度边界紧随这一量词；完整 Q/K/V、尺度换算与读出计算放在附录。见[几何页](../theory/05_geometry.md)、[实现页](../theory/07_realization.md)。

## 4. 下一稿的内容位置

下面的编排围绕各节需要回答的问题展开；每项新增结果在进入正文时同时携带它的条件、证明与证据入口。

| 位置 | 内容与作用 |
|---|---|
| Problem / notation | 统一二阶与维数、固定点/深度/时间/算子误差及四种归一化，建立后文共用对象 |
| Mechanism | 隐含目标、周期相容性、raw 失败与成功、source 校正，形成可检验的机制主线 |
| Prediction | 能量恒等式、AR(p)、共享族显式预算，集中呈现正面保证与条件 |
| Structured realization | 共享几何充要结构、参数共享、网络族量词；详细构造进入附录 |
| Limits / discussion | 预测与恢复分离、周期/PE 充分条件、固定深度边界；待定部分列为开放问题 |
| Experiments | 控制核与目标的机制图、预测/恢复双指标、深度资源图，各图连接相应理论条件 |
| Appendix / archive | 完整推导、原始证明、精确实例、复现协议与文献矩阵，保持可追溯性 |


<a name="page-detail-11"></a>

<details>
<summary>研究版本、数学审签与论文采纳状态</summary>


本页对照冻结作者稿和四轮研究材料，以上位置用于下一稿编排。作者稿中的原编号结果、后续候选成果与最终采纳状态分别保留，统一回链[状态与勘误](versions-and-open-questions.md)。

周期残差公式、PE 定量界、公共度量唯一性和 RKHS 候选的论文地位，还取决于逐条数学审签及针对修正版本的先行工作比较。编排据此更新。文献定位见[文献档案](../provenance/modules/literature-r04.md)，实验组织与已有成果见[实验页](../experiments/README.md)。


</details>

---

← [09｜实例与反例](../experiments/cases.md) · [研究总纲](../README.md) · [命题与证明索引](proofs.md) · [11｜结论版本与开放问题](versions-and-open-questions.md) →
