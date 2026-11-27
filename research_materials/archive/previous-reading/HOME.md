
<callout icon="🧭" color="blue_bg">
这份研究总纲把原 CKD 论文与四轮补强材料组织成同一条可追踪的研究主线：<b>状态表示 → 固定点的隐含目标 → 可实现性与预测预算 → 共享几何 → 网络实现；算子恢复作为另一层保证单独检验。</b> 每个专题都有当前陈述、条件、证明、反例及来源。已有实验和未来实验直接挂在它们检验的主张下。

本轮整理与复查已完成：7 个科学专题、原稿 9 项编号结果对照、完整证明档案及实验位置均已接入。覆盖范围和复查结果见 <mention url="https://app.notion.com/p/425b41f6f15281ec86c0ce529107d5c5">13｜整理复查：覆盖、链接与内容质量</mention>。
</callout>

<table-of-contents />

## 1. 研究问题

研究对象是有限阶线性递推中的 causal kernel descent（CKD），以二阶系统

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad p_t=(x_t,x_{t-1}),\qquad y_t=x_{t+1}
$$

为主。把状态拼接后，动力学已经是一阶系统；

接下来的科学问题是：<b>因果核算法究竟拟合什么，在什么条件下能正确预测，几何结构如何保证同一套构造适用于整个系统族，以及预测正确是否意味着真实算子被恢复。</b>

当前材料给出的清晰主线是：

raw CKD 在原特征中拟合的目标是 $\kappa_ty_t$；

source normalization 将目标改回 $y_t$。

两者都具有相应目标下的正交投影解释。

目标缩放会不会破坏可实现性，需要检查特征和轨迹，不能仅由自核是否变化判断。

精确可实现的 source 更新有能量恒等式；有界自核再把它变成预测一致性。

共享不变度量提供了一个结构明确、常数可计算的二阶系统族。

网络实现还要另外检查 prepared tokens、边界、归一化和深度。沿轨迹预测正确，本身不足以推出完整算子恢复。

以上陈述的完整条件分别在下列专题中维护；原稿位置见 <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">10｜原稿对照：章节、定理与新增成果位置</mention>，跨轮勘误见 <mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>。

## 2. 科学问题树：按问题进入材料

```mermaid
flowchart TD
  A["CKD：何时预测正确，何时恢复算子"] --> B["表示与固定点"]
  A --> C["预测保证与共享结构"]
  B --> B1["01 状态拼接与算法等价"]
  B --> B2["02 隐含目标与归一化"]
  B2 --> B3["03 可实现性与周期失配"]
  C --> C1["04 源校正与误差预算"]
  C --> C2["05 共享几何与尺度"]
  C1 --> D1["06 算子恢复与PE边界"]
  C2 -->|"二次曲面与完整RKHS"| D1
  C2 --> D2["07 双头实现与有限深度"]
```

| 专题入口 | 要回答的核心问题 | 本页最重要的成果位置 |
| --- | --- | --- |
| <mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜动力学与表示：二阶、升维与四种保证</mention> | 二阶与升维各解决了什么？哪些“收敛”不能混写？ | 原 Theorem 1；状态、输出、深度与时间的对象定义 |
| <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention> | CKD 固定点实际拟合 $y$ 还是 $\kappa y$？ | 原 Lemma 1；四种归一化；R02 优化表述勘误 |
| <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention> | 目标缩放何时真的造成失败？ | 原 Proposition 2；R04 周期相容性和稳态残差；成功对照与已撤回下界 |
| <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">04｜源校正与预测预算：条件、恒等式与有限阶推论</mention> | 为什么源校正能控制整条轨迹的预测误差？ | 原 Theorem 2、Corollary 1；完整能量证明；初始化与失配边界 |
| <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> | 如何为一个二阶系统族选同一套几何？ | 原 Theorem 3；结构分块证明；defect、唯一性、Q 无关预算与两种尺度 |
| <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> | 哪些误差能留下来？什么额外激励保证恢复？ | Fig12 解析反例；周期投影缺口；PE；指数 RKHS 候选与非周期缺口 |
| <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention> | 数学更新如何实现成 attention，多少层才有保证？ | 原 Proposition 1、3、Corollary 2；完整双头；边界分母；A5 深度反例 |

## 3. 数学依赖图：把假设放在箭头上

```mermaid
flowchart TD
  T["隐含目标公式"] --> C["选择source：目标为y"]
  C -->|"另需假设"| R["精确可实现与HS表示"]
  R --> E["投影递推与能量恒等式"]
  E -->|"自核有上界"| P["预测残差趋零"]
  G["共享几何族"] -->|"有界轨迹与统一范数"| R
  P --> N["端点网络预测一致"]
  H["精确双头与source迭代"] -->|"每个T取T层"| N
  E --> O["算子恢复问题"]
  G -->|"二次曲面与完整RKHS"| O
  O -->|"周期载体或窗口PE等条件"| Q["相应范围内的恢复结论"]
```

存在三个问题。

第一，状态拼接没有自动证明缩放目标可实现。

第二，预测预算是固定点对应的在线序列性质，有限层网络需另接深度证明。

第三，周期情形的精确投影缺口不能直接复制到一般非周期情形。

相关反例和当前未决部分见 <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>、<mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>、<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>。

## 4. 原论文与新增材料分别处在什么位置

原稿已经包含一个完整的理论骨架：direct/lifted 等价、固定点目标公式、三周期失败例、source 预测预算、固定前缀深度、共享二阶几何以及随上下文增长的网络族。四轮工作主要把这条骨架的<b>机制、条件、边界与可复核性</b>补齐。

| 工作层次 | 在当前结构中的作用 | 代表内容 |
| --- | --- | --- |
| 原稿骨架 | 定义研究问题与正面保证 | 9 项编号结果及其附录证明，逐项见 <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">10｜原稿对照：章节、定理与新增成果位置</mention> |
| 机制补强 | 从单个失败例走向可检查的条件 | 四种归一化、周期左零空间判据、精确稳态公式 |
| 结构与定量补强 | 把“存在有限范数表示”变成显式常数 | $B_QG_\tau^{-1}B_Q^\top=I/(1-\tau^2)$，两种尺度预算，公共不变型 |
| 边界补强 | 明确正面结果没有覆盖的对象 | 算子不恢复、平均激励不足、固定深度精确性反例 |
| 证明和实现补强 | 让公式可以逐行检查、程序可以对照 | 分块展开、Q/K/V、BOS 分母、读出与误差口径 |
| 文献与证据审查 | 决定哪些结论可以怎样写进论文 | 勘误、贡献定位风险、复现实验和证据来源 |

这里不把“新增到我们的材料”直接等同于“相对文献的新定理”。数学成立范围、审核状态、文献归属分别记录；现有文献裁决本身含已知错误依据，仍须针对修正后的具体命题复核。详见 <mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention> 与 <mention url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">R04 T2｜文献定位、勘误与未决优先权原文</mention>。

## 5. 三条阅读路线

<b>重新理解整篇论文。</b> 先读 <mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜动力学与表示：二阶、升维与四种保证</mention> → <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention> → <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>，弄清表示、目标与失败机制；再读 <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">04｜源校正与预测预算：条件、恒等式与有限阶推论</mention> → <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> → <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>，得到从预算到结构再到网络的正面链条；最后读 <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>，把预测与恢复分开。随时用 <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">10｜原稿对照：章节、定理与新增成果位置</mention> 对回原编号。

<b>核查某条数学结论。</b> 从专题中的稳定编号进入“当前陈述”，检查对象、假设、量词、证明与边界，再用页末来源跳到完整来源档案。遇到跨轮冲突先看 <mention url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">11｜当前命题与勘误：采用版本、条件和未决问题</mention>。需要原始字节、LaTeX 或代码时进入 <mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention>。

<b>规划论文和实验。</b> 先在 <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">10｜原稿对照：章节、定理与新增成果位置</mention> 看主文位置，再在 <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention> 看每条主张已有何种证据、还缺什么观测。要选实验轨迹时使用 <mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>，避免把不同核、不同目标或不同输出误差混成同一个“反例”。

## 6. 实验在研究中承担什么角色

未来实验的地位按它回答的问题确定。精确恒等式和定理需要解析证明；实验用于发现边界、验证实现、展示机制、检验有限资源下的行为，或在超出定理的设定中建立新的经验性主张。

| 实验证据层次 | 当前已有基础 | 后续能补充什么 | 写作位置 |
| --- | --- | --- | --- |
| 实现与复现 | 原 Fig.1 数据恢复、Table 1 重建、双头和深度检查 | 实现误差、token 近似和边界处理的敏感性 | 方法验证、附录；不能替代证明 |
| 机制辨别 | 三周期齐次核、同仿射核六周期、指数核周期成功对照 | 把特征秩、缩放方向、核选择分开控制 | 主机制图与反例解释 |
| 预测与恢复 | Fig12 严格轨迹、有限维投影反例、PE 条件 | 同时画预测、算子误差和激励量，观察过渡 | 边界图；须注明所测算子 |
| 资源与近似 | 上下文 × 深度网格、A5 精确检查 | 深度需求、近似 tokens、噪声和几何偏差 | 定理外的有限资源行为 |
| 扩展与性能 | 历史 Product/KRR 支线单列 | 如继续该支线，需要清晰任务、基线和可复现数据 | 独立经验结果；与当前机制建立关系后再合并 |

当前已完成与计划中的实验逐项见 <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>。本次整理没有生成新实验数据。

## 7. 使用与维护约定

每条结论只在一个专题维护当前陈述，其他页面用编号和链接引用。旧版证明保留在来源档案，页首显式提示已知冲突。一个结果分别记录数学状态、复核状态和文献状态；“有解析证明文本”“AI 复核”“人类审签”“文献首创”不能互相替代。

新增材料进入时，先定位它影响哪个科学问题，再说明它是补强条件、证明新结论、给出反例、修正旧结论，还是增加一种实验证据。随后更新对应专题、账本、案例或实验记录。轮次只承担来源追溯功能。

本次材料覆盖与复查结果见 <mention url="https://app.notion.com/p/425b41f6f15281ec86c0ce529107d5c5">13｜整理复查：覆盖、链接与内容质量</mention>。来源入口提供 15 个全文档案模块、完整材料包及 403 个文件的可核对索引；准确数量和覆盖口径以 <mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention> 为准。

## 8. 全部页面

<page url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">
01｜动力学与表示：二阶、升维与四种保证
</page>

<page url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">
02｜隐含目标与归一化：CKD 实际拟合什么
</page>

<page url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">
03｜可实现性与失配：周期判据、失败与成功边界
</page>

<page url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">
04｜源校正与预测预算：条件、恒等式与有限阶推论
</page>

<page url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">
05｜二阶共享几何：结构、尺度与统一预算
</page>

<page url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">
06｜预测与算子恢复：反例、PE 与核空间限制
</page>

<page url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">
07｜双头实现与有限深度：算法如何成为网络
</page>

<page url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">
08｜实验证据：已有结果、主张对应与后续位置
</page>

<page url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">
09｜实例与反例索引：核、轨迹、误差和版本
</page>

<page url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">
10｜原稿对照：章节、定理与新增成果位置
</page>

<page url="https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa">
11｜当前命题与勘误：采用版本、条件和未决问题
</page>

<page url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">
12｜完整证明与原始材料：按主题追溯四轮来源
</page>

<page url="https://app.notion.com/p/425b41f6f15281ec86c0ce529107d5c5">
13｜整理复查：覆盖、链接与内容质量
</page>
