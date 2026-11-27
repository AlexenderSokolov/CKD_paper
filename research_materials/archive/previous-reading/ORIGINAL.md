
<mention url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f">CKD 研究总纲｜问题树、理论依赖与实验证据</mention> · <mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention> · <mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>

<callout icon="📖" color="blue_bg">
本页把原 CKD 作者稿的论证顺序、9 项编号结果与当前研究专题一一对应。它同时说明新增成果应接在哪个逻辑接口，方便回到论文写作。正文数学以原稿及四轮材料为依据；此页的章节安排建议属于组织判断，不代表已经修改作者稿。
</callout>

<table-of-contents />

## 1. 原稿基准与身份

原稿基准为 <code>AlexenderSokolov/CKD_paper</code> 的 <code>main</code> 快照 <code>8d0414a544d90751ce9dbe70d647232ca51b187c</code>。核对时使用完整作者稿源码及[原稿 PDF](https://chatgpt.com/library?file_id=libfile_dcf2bb8bfc008191b68c9502492906c7&account_id=personal)。四轮研究回传没有因此自动成为原稿中的已采纳结果。

| 原文部分 | 作用 | 原始源码 |
| --- | --- | --- |
| Introduction | 二阶动力学、升维的适用接口与研究动机 | [01\_introduction.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/01_introduction.tex) |
| Problem and Causal Kernel Descent | direct/lifted 定义、核与归一化、同权重等价、两头实现 | [02\_framework.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) |
| Main Results | 隐含目标、反例、预算、深度、共享几何、网络族 | [03\_main\_results.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) |
| Numerical Illustration | 原 normalization 图及其解释 | [04\_numerical\_illustration.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/04_numerical_illustration.tex) |
| Core appendix | 反例、attention、几何表示与实验协议的细节 | [appendix\_core.tex](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) |

原稿唯一的 Figure 是 normalization 图；研究材料中沿用的“Fig12”是后续算子不恢复实例的历史名称。它不是作者稿的第 12 幅图。统一实例名见 <mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>，实验身份见 <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>。

## 2. 原始论证的推进方式

原稿先固定数据与因果算法的对象，再说明表示等价；随后揭示固定点的目标，展示目标缩放可能失败，用 source 校正得到预算；最后把这条抽象保证接到共享二阶几何和具体 attention 构造上。

```mermaid
flowchart TD
  A["递推与direct/lifted定义"] --> B["Thm1 同权重逐层等价"]
  A --> C["Lemma1 隐含目标"]
  C --> D["Prop2 raw失败例"]
  C --> E["Thm2 source预算"]
  E --> F["Cor1 有限阶应用"]
  G["Thm3 共享几何"] --> H["Cor2 共享网络族"]
  E --> H
  I["Prop1 实现与Prop3深度"] --> H
```

Theorem 1 回答表示和算法是否相容；Theorem 2 回答预测误差能否耗散；Theorem 3 回答哪个二阶系统族具有共同的几何结构。它们证明的对象不同，不能合并成一句未加条件的“二阶 CKD 收敛”。

## 3. 9 项编号结果逐项对照

| 原稿结果与 label | 原稿的精确逻辑角色 | 必须保留的条件 | 当前阅读页与新增位置 |
| --- | --- | --- | --- |
| <b>Theorem 1</b> — Exact direct–lifted equivalence；<code>thm:equivalence</code> | 同一标量权重下，direct 预测是 lifted 预测第一块的逐层投影 | 同一 attention 矩阵、步长、深度；初值满足投影一致 | <mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜动力学与表示：二阶、升维与四种保证</mention> REP-02。补上时间阶数/状态维数/核特征维数和四种保证的区别 |
| <b>Proposition 1</b> — Attention realization；<code>prop:attention</code> | 两个指数头实现一次 CKD；row-softmax 需匹配分母 | exact prepared tokens、source-corrected scores；移位头有零分数、零 value 的边界源 | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention> IMP-02/03。展开完整 Q/K/V、BOS 分母及直接/升维值映射 |
| <b>Lemma 1</b> — The fixed-point interpolation target；<code>lem:target</code> | 行缩放不改固定点；列缩放决定隐含目标 | $A_{t,s}=\mathbf1_{s\le t}d_tK(p_t,p_s)c_s$，$d_t,c_t>0$，$\kappa_t>0$ | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention>。接四种归一化、raw 仍为缩放目标的投影、R02 最小化表述勘误 |
| <b>Proposition 2</b> — A bounded AR(2) counterexample；<code>prop:counterexample</code> | 有界二阶轨道上，raw 深度收敛但固定点预测不一致 | $x_0=1,x_1=2$，$x_{t+1}=-x_t-x_{t-1}$；齐次线性核；固定前缀步长 $1/13$ | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>。接仿射三周期成功、同仿射六周期失败、周期一般判据与指数核成功边界 |
| <b>Theorem 2</b> — Direct pair-kernel residual budget；<code>thm:budget</code> | source 固定点满足精确投影能量恒等式 | $y_t=W_g\phi_t$，$W_g$ 为 HS 算子，$\kappa_t>0$，在线 $W_0=0$；非加权残差趋零另需自核上界 | <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">04｜源校正与预测预算：条件、恒等式与有限阶推论</mention> PRED-01/02。接初值、噪声/不精确可实现、预算缺口；<mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> 接算子边界 |
| <b>Corollary 1</b> — Bounded linear recursions of finite order；<code>cor:porder</code> | 抽象预算应用到有界 AR(p) | 拼接状态 $\zeta_t$ 有界；仿射核 $1+\zeta^\top\xi$；source | <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">04｜源校正与预测预算：条件、恒等式与有限阶推论</mention> PRED-03。明确表示矩阵 $(0,B)$ 与 $(1+R^2)\sum_j\lVert A_j\rVert_F^2$ |
| <b>Proposition 3</b> — Fixed-context depth convergence；<code>prop:depth</code> | 对固定前缀，迭代收敛到唯一固定点；source 在 $T$ 层精确到达 | 下三角正对角；$\max_{t\le T}\lvert1-\eta A_{tt}\rvert<1$；精确 $T$ 层需 $A=L,\eta=1$ | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention> IMP-04/06。接 A5 二项式误差；区分 row-softmax 和 source-only |
| <b>Theorem 3</b> — Companion isometries of $G_\tau$；<code>thm:geometry</code> | 共同二次型与二阶系数结构的充要关系 | 实矩阵，$\lvert\tau\rvert<1$；$C^\top G_\tau C=G_\tau\iff A_2=Q\in O(d),A_1=\tau(Q-I)$ | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> GEO-03。补完整四块证明、defect、全族公共度量唯一性、统一表示范数 |
| <b>Corollary 2</b> — Fixed-$\tau$ causal realization；<code>cor:fixedtau</code> | 同一组依赖 $(d,\tau)$ 的构造参数，对任意未知 $Q$ 形成端点预测一致的网络族 | 固定 $d,0<\lvert\tau\rvert<1$；非零初始 pair 的能量归一化；exact tokens、source-only、$\eta=1$；每个前缀 $T$ 采用 $T$ 层 | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention> IMP-05；<mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> GEO-08。补两种尺度、Q 无关预算、读出与量词边界 |

## 4. 原稿三个关键接口应该怎样读

### 接口一：从目标公式到失败判据

Lemma 1 给出

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\qquad
h_t=\kappa_tc_ty_t,\qquad
W_t=W_{t-1}+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

raw 取 $c_t=1$，source 取 $c_t=1/\kappa_t$。该代数本身说明“拟合什么”，还没有说明“是否拟合不了”。Proposition 2 用三周期齐次线性特征给出具体不相容。R04 的周期判据把这一步一般化：检查缩放目标在特征评价矩阵像空间中的位置，并由左零空间看见失配方向。

这个位置适合接周期判据与稳态残差公式，也适合放失败和成功的成对例子。严格正定指数核在相异有限周期点上能插值任意缩放标签，说明非常数自核并不构成一般失败定理。细节与完整证明见 <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>。

### 接口二：从预算到恢复

Theorem 2 的核心恒等式是

$$
\sum_{t=1}^N\frac{\lVert y_t-v_t^*\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2.
$$

右端保留一项可能非零的算子误差。因此它既证明预测误差的耗散，也给出了研究“预算是否耗尽”的入口。Fig12 的严格反例、周期缺口、PE 和 RKHS 条件都应接在这个接口之后，避免被误读成预算定理的反例。

这一节可以有边界性主文命题和详细附录，但恢复结论的周期/非周期、有限维/无限维以及物理系数/完整 RKHS 算子必须分清。当前允许采用的范围见 <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> 与 <mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>。

### 接口三：从共享几何到网络

Theorem 3 确定 $G_\tau$-等距族，保证轨道能量不变。四轮材料进一步把表示范数算成

$$
B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2},
\qquad \lVert W_g\rVert_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
$$

单位能量轨迹的指数自核为 $e$，因此预算常数为 $ed/(1-\tau^2)$。这些是 Theorem 3 到 Corollary 2 之间很有用的定量接口。原尺度轨迹需使用自己的指数核和 $e^{s_\tau^2}$，不能只把单位尺度残差乘一个常数。

Corollary 2 再接上精确双头与深度幂零性。它给的是“对每个 $T$ 使用深度 $T$”的网络族，参数不依赖未知 $Q$。A5 的固定深度边界应紧随这一量词说明，完整 Q/K/V 与边界证据保留在附录。见 <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention>、<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>。

## 5. 新成果在未来稿件中的建议位置

以下是依据现有逻辑作出的编排建议，便于下一轮讨论；并未执行论文重写，也未宣布优先权结论。

| 建议位置 | 应放入的内容 | 作用与取舍 |
| --- | --- | --- |
| Problem / notation | 二阶与维数，固定点/深度/时间/算子误差；四种归一化 | 让后续主张具有统一对象，减少读者反复回查 |
| Mechanism 主节 | 隐含目标、周期相容性、raw 失败与成功对照、source 校正 | 让主叙事从“一个例子”变为有条件、可证伪的机制 |
| Prediction 主节 | 抽象能量恒等式、AR(p)、显式共享族预算 | 把正面保证与适用范围放在同一处 |
| Structured realization | 共享几何的必要充分结构、参数共享、网络族量词 | 表明结构贡献和构造范围；详细实现移入附录 |
| Limits / discussion | 预测不推出恢复、周期/PE 的充分条件、固定深度边界 | 为正面保证画出清楚边界；未定部分保留为开放问题 |
| Experiments | 控制核与目标的机制图、预测/恢复双指标、深度资源图 | 各图只承担一项证据任务，与理论条件对应 |
| Appendix / archive | 全部推导、原始证明、精确实例、复现协议、文献矩阵 | 主文保持推进感，同时使每一条结论可追溯 |

周期残差公式、PE 定量界、公共度量唯一性与 RKHS 候选的论文地位，还依赖逐条数学审签和针对修正版本的先行工作比较。不要先按“贡献一二三”固定，再让证明与实验去填空。文献定位资料入口 <mention url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">R04 T2｜文献定位、勘误与未决优先权原文</mention>；实验位置与已有成果入口 <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>。
