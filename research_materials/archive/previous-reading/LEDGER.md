
<mention url="https://app.notion.com/p/425b41f6f15281afa383d702658bc28f">CKD 研究总纲｜问题树、理论依赖与实验证据</mention> · <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">10｜原稿对照：章节、定理与新增成果位置</mention> · <mention url="https://app.notion.com/p/425b41f6f152814694ecf89e812658e7">12｜完整证明与原始材料：按主题追溯四轮来源</mention> · <mention url="https://app.notion.com/p/425b41f6f15281ec86c0ce529107d5c5">13｜整理复查：覆盖、链接与内容质量</mention>

<callout icon="🧾" color="blue_bg">
本页维护当前采用的结论范围和跨轮勘误。详细陈述、条件及完整证明留在各专题，历史文本留在来源档案。数学成立范围、复核状态和文献地位分别记录；本次整理不把已有 AI 推导升级为人类数学审签，也不根据某轮总体裁决宣布最终贡献数。
</callout>

<table-of-contents />

## 1. 三条状态轴

| 状态轴 | 这里记录什么 | 不能代替什么 |
| --- | --- | --- |
| 数学状态 | 已有证明且条件明确；条件性命题；待补论证；已被反例否定；纯数值观察 | 不能凭曲线、程序检查或摘要句把一个缺失方向写成定理 |
| 审核状态 | 原稿证明、AI 新推导、独立 AI 复核、具体勘误；是否有最终人类审签记录 | AI review 的整体 PASS 不能覆盖随后查出的局部错误 |
| 文献状态 | 经典机制/直接应用/待比较的具体强化；已读和未读先行工作 | “我们的材料里新增”不能直接等同于“文献首创” |

现有包中未见这批 AI 新证明已经全部取得最终人类数学审签的记录。各页保留具体推导，便于下一步逐行审签。这是材料状态，不改变已经可以直接检验的代数恒等式或反例计算。

## 2. 当前成果的采用范围

| 结果组 | 可以采用的当前陈述 | 主要条件和范围 | 当前证据与来源 |
| --- | --- | --- | --- |
| 表示与逐层等价 | 二阶状态可精确拼接；同权重 direct/lifted 输出逐层投影相同 | 同权重、步长、深度和投影初值；表示等价不自动给预测保证 | <mention url="https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3">01｜动力学与表示：二阶、升维与四种保证</mention>；原 Theorem 1 |
| 固定点与隐含目标 | $h_t=\kappa_tc_ty_t$；raw/source 各为对应目标约束的正交投影 | 因果正对角，$d_t,c_t>0$；原标签和缩放标签分别检查可实现性 | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention>；<mention url="https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb">R01 A｜目标与归一化：陈述、证明和限制</mention>、<mention url="https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0">R02 A｜固定点与优化表述：完整修订材料</mention> |
| 周期相容性与稳态 | 有限周期可用左零空间判据及精确稳态残差公式；有失败也有成功情形 | 周期、指定特征、明确残差缩放；相异周期点的严格正定核满行秩 | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>；<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention> |
| source 预测预算 | 精确投影能量恒等式；自核有界时非加权平方可和与预测残差趋零 | 精确可实现、HS 表示、正自核、指定在线初值 | <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">04｜源校正与预测预算：条件、恒等式与有限阶推论</mention>；原 Theorem 2/Corollary 1；<mention url="https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499">R02 C｜预算与尺度：完整陈述和证明</mention> |
| 共享二阶几何 | 充要结构、公共度量及显式 Q 无关表示范数；原尺度与单位尺度各有预算 | 固定 $d,\tau$；$\lvert\tau\rvert<1$；族为 $A_2=Q,A_1=\tau(Q-I)$ | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention>；原 Theorem 3；<mention url="https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e">R01 C｜共享几何、defect与唯一性：完整材料</mention> |
| 明确的算子不恢复反例 | Fig12 的预测残差趋零而算子误差趋于非零行向量；周期情形可给精确缺口 | 核、轨道、算子空间和初始化均固定；不把非周期结论扩大为普遍等式 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention>、<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention> |
| PE 与有限维恢复 | 一致固定窗口 Gram 下界与窗口投影积压缩有定量联系，足以推出恢复；长期平均正定不够 | 有限维精确投影、单位回归量；固定窗口及统一常数；乘序对应 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">R04 T1A｜PE条件与投影积：完整材料</mention> |
| 指数 RKHS 二次曲面候选 | 已有候选论证及共享能量曲面的连接，应以修正后的对称特征空间与明确坐标继续审查 | 完整 RKHS 算子与物理系数分开；非周期恢复推论另有条件 | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention>、<mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention>、<mention url="https://app.notion.com/p/425b41f6f152814f9a53db1f29849143">R03–R04｜算子与PE独立第二审原文</mention> |
| attention 与深度 | 两个精确指数头实现 source 更新；匹配边界后 row-softmax 同固定点；source 的 $T$ 层精确性 | exact prepared tokens、正确 BOS、$\eta=1$、每个 $T$ 对应深度 $T$；row 版本有限层不同 | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>；<mention url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">R02 B｜双头实现与Corollary 2：完整材料</mention> |
| 固定深度边界 | A5 常值共享族给出二项式误差，否定与上下文无关的统一精确到达固定点 | 指定初始化、source-only、指定轨迹及层数范围；不否定所有固定深度预测一致性 | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>；<mention url="https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e">R03 A｜旧稿证明修正与边界：完整材料</mention>、<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention> |

## 3. 已修正、已撤回和必须限定的表述

这里的稳定勘误编号便于后续讨论。每一项均可回到对应专题和来源档案查看原式。

| 编号 | 原表述或冲突 | 当前处理 | 位置 |
| --- | --- | --- | --- |
| ERR-01 | “raw CKD 不是正交投影，因此在 Kaczmarz 理论之外” | 撤回。raw 是到 $W\phi_t=\kappa_ty_t$ 的正交投影；source 是到 $W\phi_t=y_t$。核心差别是目标 | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention> TAR-03；<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention>、<mention url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">R04 T2｜文献定位、勘误与未决优先权原文</mention> |
| ERR-02 | “固定点不最小化任何标量损失” | 撤回。可逆因果系统的 $\frac12\lVert Av-b\rVert^2$ 有唯一最小点；这通常不是原 CKD Richardson 迭代的普通梯度下降 | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention> TAR-05/06；<mention url="https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0">R02 A｜固定点与优化表述：完整修订材料</mention> |
| ERR-03 | 把 raw/source、是否 row-softmax、是否采用指数头混成同一维度 | 使用四格表：row scaling 保留对应固定点；source column scaling 改隐含目标；同固定点不表示同有限层输出 | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention> TAR-04；<mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention> |
| ERR-04 | signed 线性核直接套用正行和的 row-normalization 结论 | 保留正行缩放假设；行和为零、负数或不符合 softmax 时不能自动使用该结论 | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention>；<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention> |
| ERR-05 | “自核变化一定引起 raw 非零残差” | 撤回。精确可实现的周期设定中，变化是可能失配的必要因素之一，不能替代像空间判据；严格正定核在相异有限周期点可插值缩放标签 | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>；<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention> |
| ERR-06 | 由 $\operatorname{rank}\Phi<P$ 直接写出“必须 $P>2d$” | 区分必要条件与常用充分条件；秩也可能在 $P\le2d$ 时退化。实际条件是评价矩阵的秩与缩放标签方向 | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>；<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention> |
| ERR-07 | 只依赖自核变化比和 Gram 条件数的普适正残差下界 | 已被 R04 T3 反例否定。保留依赖具体失配方向的表述；不得复用被撤回的候选主定理 | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>；<mention url="https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028">R04 T3｜周期相容性、稳态残差与撤回候选</mention> 的 STOP |
| ERR-08 | 三周期 affine 成功例 A′ 写成 $B=(0,1,-1)$ | 依 $y=(-3,1,2)$ 和特征 $(1,p)$，采用 $W_g=(0,-1,-1)$；raw 缩放参数 $(6,-8,-8)$ 与原目标参数不是同一语义下的恢复误差 | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention>；<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention> CASE-AFF3 |
| ERR-09 | 周期推导里混用约束残差与 raw 预测残差 | 显式写出尺度关系，尤其 raw 预测残差为约束残差除以 $\kappa_t$。表、图和公式统一口径 | <mention url="https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05">02｜隐含目标与归一化：CKD 实际拟合什么</mention> TAR-03；<mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention> |
| ERR-10 | 将原 Theorem 3 的充分性压缩代入说成“原定理缺失或错误” | 原稿已给出结构论证；当前正文展开左上块计算，使读者可逐项核查 | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> GEO-03；<mention url="https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e">R01 C｜共享几何、defect与唯一性：完整材料</mention> |
| ERR-11 | $A_1\propto A_2\iff Q=\pm I$ 未排除 $\tau=0$ | 保留 $\tau\ne0$；当 $\tau=0$，$A_1=0$，不能继续用该非退化刻画 | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention>；<mention url="https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e">R01 C｜共享几何、defect与唯一性：完整材料</mention> |
| ERR-12 | 原尺度与单位能量轨迹的残差可直接乘一个常数互换 | 分别定义两套指数核矩阵和两条算法轨迹；预算分别含 $e^{s_\tau^2}$ 与 $e$ | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> GEO-07；<mention url="https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499">R02 C｜预算与尺度：完整陈述和证明</mention> |
| ERR-13 | Fig12 极限误差的维度或 $\sqrt2$ 归一化冲突 | 采用 $E_\infty=\lambda(1,-1)/\sqrt2$ 的 $1\times2$ 行向量，$\lambda\approx0.4871488244649378$；严格下界不是锐极限值 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention> |
| ERR-14 | 用更新后当点拟合残差冒充更新前预测误差 | source 使用 $r_t=y_t-W_{t-1}\phi_t$；raw 使用 $r_t=y_t-W_{t-1}\phi_t/\kappa_t$。更新后正交投影可当点满足相应约束，这不等于更新前预测无误差 | <mention url="https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d">04｜源校正与预测预算：条件、恒等式与有限阶推论</mention>、<mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>、<mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention> |
| ERR-15 | 一般非周期情形无条件使用 $\Delta=\lVert W_g(I-P_V)\rVert^2$ 或载体充要条件 | 周期情形有投影积收敛证明；一般非周期需另证相应投影积/有效性条件。载体包含条件本身不保证消除 $V$ 内误差 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention> |
| ERR-16 | 二次曲面证明在全张量空间声称特征映射单射；一次块坐标前后混用 | 改在对称 Fock/特征闭张成中写清楚；一致使用白化坐标与物理系数关系；候选最终证明和审签仍待统一 | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention>、<mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention> |
| ERR-17 | CE-03 的 $p_t=(1,2^{-t})$ 被当作同一标量 AR(2) 的相邻状态对；截断数值被当作解析缺口 | 将它标为一般指数核输入序列。$1-1/e$ 是解析投影误差；约 $0.70717$ 只是有限特征截断与有限步数核对 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention> |
| ERR-18 | CE-03 用“投影积在 $V^\perp$ 上偏离恒等”解释额外缺口 | 撤回。每个 $P_t$ 在 $V^\perp$ 上恒等；从零出发的 $W_t$ 在其上恒零。超出投影缺口的误差来自 $V$ 内尚未消除部分 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention> |
| ERR-19 | PE 平均正定不足的反例把乘序写反，或宣称“任意非零初始误差都不恢复” | 行误差采用 $E_t=E_0P_1\cdots P_t$；用明确初始方向给存在性反例。第一步已消去的方向不能再宣称永不恢复 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">R04 T1A｜PE条件与投影积：完整材料</mention> |
| ERR-20 | “经典 PE 不足以恢复”未区分平均与窗口定义 | 长期平均正定不足；一致固定窗口 PE 在所述无噪精确有限维设定下是充分条件，但不是必要条件 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">R04 T1A｜PE条件与投影积：完整材料</mention> |
| ERR-21 | 把 $T$ 层网络族写成单个固定深度网络的普遍预测保证 | 保留网络族量词；A5 否定统一固定深度精确到固定点。更强读出对齐分离若缺条件仍保持条件性 | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention>；<mention url="https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf">R02 B｜双头实现与Corollary 2：完整材料</mention>、<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention> |
| ERR-22 | 图号、复现和实验口径冲突 | Fig12 仅是研究材料历史名；Table 1 的 4/15 逐位与其余舍入量级差异分开；协议阈值有一项不一致；六周期线性核旧 $\pm2/3$ 与 R04 $\pm1$ 冲突保留登记 | <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention>；<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>；<mention url="https://app.notion.com/p/425b41f6f1528159bfa7e6cb54b55e2a">R03｜实验协议、复现结果与执行范围原文</mention> |
| ERR-23 | R03 B1 的 variant 列名 <code>source_exp</code> 被按字面解释为指数核 | 保留原数据字段，同时说明该 B1 脚本实际使用线性核；比较的是 source 与再除行和的版本 | <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention> EXP-05；<mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention> |
| ERR-24 | CE-03 的有限特征截断被视为截断空间中的精确正交投影 | 脚本截断特征却使用完整指数自核作分母；该运行只作数值核对，不能代替截断空间或无限维的极限证明 | <mention url="https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567">09｜实例与反例索引：核、轨迹、误差和版本</mention>；<mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention>；<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention> |
| ERR-25 | 由 $B_Q$ 满行秩推出 $B_Q^\top B_Q$ 在整个 $2d$ 维空间正定或单射 | $d\times2d$ 的 $B_Q$ 只秩 $d$，相应矩阵半正定且有核；恢复条件应使用正确的伴随值域或压缩形式 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> REC-05；<mention url="https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21">R04 T1B｜周期缺口与指数RKHS：完整材料</mention> |
| ERR-26 | 将更锐的数值常数或依赖未证引理的 PE 界当作已证明结果 | $\lambda$ 夹逼采用已证的 $11.4\,25^{-t}$，旧 $2.03$ 保留未证；PE 更强反向常数与其所需引理单列条件性 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> REC-10；<mention url="https://app.notion.com/p/425b41f6f15281128b1adc549f067941">R04 T1A｜PE条件与投影积：完整材料</mention>、<mention url="https://app.notion.com/p/425b41f6f1528139a163e2e894713cce">R04 T1C｜算子误差极限与固定深度：完整材料</mention> |

## 4. 文献与贡献定位：现阶段怎样使用旧裁决

R04 T2 提供了有价值的文献矩阵、页码线索、原文笔记和未读条目。但是它的部分论证沿用了 ERR-01、ERR-15 等错误或过强表述，且其普适下界候选已被 T3 反驳。因而本次采用其<b>文献线索和已记录的比较问题</b>，不将当轮“0 条独立定理/1 条候选”等总数字机械复制为现行结论。

目前最稳妥的写法是：清楚归属投影能量、Kaczmarz 及已有 CKD 构造的经典结构；把具体轨迹、条件刻画、显式常数、二阶几何与实现接口作为分别可审查的内容；逐条检查它们相对最接近先行工作的增量。不要把简单的“我们用了二阶”或“我们给了一个新常数”先写成贡献承诺。

| 待比较对象 | 已有材料给出的线索 | 仍需完成的具体判定 |
| --- | --- | --- |
| 有限周期失配判据与残差公式 | R04 T3 与不相容循环 Kaczmarz 存在直接关系 | 与相同更新、行缩放、残差定义的经典周期结果逐式比较 |
| PE 窗口 Gram 与乘积压缩的定量界 | T1A 给出保守证明，旧评估未完成系统比较 | 是否已有更强常数或相同条件的等价定理 |
| 共享 $G_\tau$ 族及公共不变型 | 伴随线性化、不变二次型与正交群是经典工具 | 区分一般框架、具体族刻画、全族唯一性和算法用途 |
| 指数 RKHS 二次曲面候选 | 现有证明草稿与独立审查指出空间和坐标问题 | 先完成统一证明，再比较已知解析核/消失多项式结论 |
| Fig12 与 A5 的定量边界 | 已有具体解析轨迹、极限和二项式公式 | 判断是说明性实例、定量强化还是已知结果的直接特化 |

完整旧矩阵和勘误见 <mention url="https://app.notion.com/p/425b41f6f15281c180a9f885b90c2368">R04 T2｜文献定位、勘误与未决优先权原文</mention>。本次没有重新完成一次独立的全领域文献检索，因此此表是待研究任务的准确位置，不是优先权认证。

## 5. 未决问题与它们应产生的交付物

| 编号 | 未决问题 | 下一步应交付什么 | 接在哪一处 |
| --- | --- | --- | --- |
| OPEN-01 | 一般非周期算子缺口与恢复条件 | 明确条件的定理及完整证明，或满足目标系统假设的解析反例；不能只给截断曲线 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> 的周期结果之后 |
| OPEN-02 | 指数 RKHS 二次曲面候选最终版本 | 统一对称特征空间、坐标和算子对象；逐行审签；分开几何命题与非周期恢复推论 | <mention url="https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43">05｜二阶共享几何：结构、尺度与统一预算</mention> 与 <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> 的接口 |
| OPEN-03 | 非周期、自核变化的指数核目标失配 | 满足明确动力学约束的具体构造；将数值现象、极限存在性和非零下界分开证明 | <mention url="https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2">03｜可实现性与失配：周期判据、失败与成功边界</mention> 的有限周期边界之外 |
| OPEN-04 | PE 定量常数与必要性范围 | 核对现有保守常数；强常数若依赖未证引理则继续保留条件性；完成文献比较 | <mention url="https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd">06｜预测与算子恢复：反例、PE 与核空间限制</mention> 的充分条件部分 |
| OPEN-05 | 固定深度下更强预测分离 | 对齐读出位置、轨迹、网络族和误差定义的证明；不能用固定点精确性直接替代 | <mention url="https://app.notion.com/p/425b41f6f152814aa376da208d0317b6">07｜双头实现与有限深度：算法如何成为网络</mention> 的 IMP-06/07 之后 |
| OPEN-06 | 超出精确条件的实现与经验行为 | 按 <mention url="https://app.notion.com/p/425b41f6f15281639809e00c4b25268a">08｜实验证据：已有结果、主张对应与后续位置</mention> 的实验计划，分别报告近似 token、噪声、几何偏差和资源限制 | 对应定理的适用边界或独立经验节 |
| OPEN-07 | 最终论文贡献定位与数学审签 | 针对当前修正版的一条条审签及先行工作对照，随后确定主文主张 | <mention url="https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb">10｜原稿对照：章节、定理与新增成果位置</mention> 的稿件位置建议 |

## 6. 以后如何更新本页

当新证明、反例或实验回来时，应先写明它修改哪个稳定编号，再更新对应专题的陈述与证明。如果只修正一处符号，保留勘误记录；如果改变假设或结论范围，同时更新原稿映射、实验主张映射及案例身份。历史来源继续保留。一个未决问题只有在所列交付物真实完成后才改状态，不以“已讨论”或“有趋势图”代替。
