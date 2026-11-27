# 命题与证明索引

[研究总纲](../README.md) · [材料与来源](../provenance/README.md) · [结论版本与开放问题](versions-and-open-questions.md)

按 01–07 专题定位稳定编号、结果陈述和可展开的证明、计算或说明。点击编号进入陈述，点击折叠标题进入相应展开入口。

共 **48 个稳定编号条目**，其中 **46 个**附有折叠内容，合计 **63 个证明、计算或说明折叠**。编号也用于定义、边界与研究接口，条目类型以正文为准。

七个专题保留 **390/390 条原展示公式**；当前共有 **395 条展示公式**。下表仅索引标题，完整正文位于对应专题。

## 01｜动力学与状态表示

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [REP-01](../theory/01_representation.md#rep-01) | 状态拼接精确重写动力学 | [01｜动力学与状态表示](../theory/01_representation.md) | [REP-01 证明：正向构造、反向恢复与有限阶推广](../theory/01_representation.md#rep-01-proof-1) |
| [REP-02](../theory/01_representation.md#rep-02) | 原稿 Theorem 1：direct 与 lifted 逐层等价 | [01｜动力学与状态表示](../theory/01_representation.md) | [REP-02 完整证明：投影与标量加权更新交换](../theory/01_representation.md#rep-02-proof-1) |
| [REP-03](../theory/01_representation.md#rep-03) | 固定点唯一与前缀一致 | [01｜动力学与状态表示](../theory/01_representation.md) | [REP-03 证明：逐行回代只读取过去](../theory/01_representation.md#rep-03-proof-1) |

## 02｜目标与归一化

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [TAR-01](../theory/02_targets.md#tar-01) | 因果方程给出唯一固定点 | [02｜目标与归一化](../theory/02_targets.md) | [TAR-01 证明：对角目标排除与三角回代](../theory/02_targets.md#tar-01-proof-1) |
| [TAR-02](../theory/02_targets.md#tar-02) | 原 Lemma 1：固定点插值的有效目标 | [02｜目标与归一化](../theory/02_targets.md) | [TAR-02 完整证明：从固定点方程导出在线投影](../theory/02_targets.md#tar-02-proof-1) |
| [TAR-03](../theory/02_targets.md#tar-03) | raw 与 source 都是正交 Kaczmarz | [02｜目标与归一化](../theory/02_targets.md) | [TAR-03 证明：可行修正与正交最小范数性质](../theory/02_targets.md#tar-03-proof-1)<br>[以原目标为参照的误差递推](../theory/02_targets.md#tar-03-proof-2) |
| [TAR-04](../theory/02_targets.md#tar-04) | source/row 四格与两组固定点 | [02｜目标与归一化](../theory/02_targets.md) | [TAR-04 证明：两边同步行缩放保留因果方程](../theory/02_targets.md#tar-04-proof-1)<br>[TAR-04 计算：重复单位特征的两位置例子](../theory/02_targets.md#tar-04-proof-2)<br>[TAR-04 计算：raw 与 source 的固定点之差](../theory/02_targets.md#tar-04-proof-3)<br>[TAR-04 计算：带符号核的正行和与零行和](../theory/02_targets.md#tar-04-proof-4) |
| [TAR-05](../theory/02_targets.md#tar-05) | 深度方向的 Richardson 迭代 | [02｜目标与归一化](../theory/02_targets.md) | [TAR-05 证明：欧氏梯度判据与固定内积的准确限定](../theory/02_targets.md#tar-05-proof-1)<br>[TAR-05 计算：两步终止前的误差放大](../theory/02_targets.md#tar-05-proof-2) |
| [TAR-06](../theory/02_targets.md#tar-06) | 固定点是强凸可行性损失的唯一最小点 | [02｜目标与归一化](../theory/02_targets.md) | [TAR-06 完整证明：强凸性、唯一最小点与更新方向](../theory/02_targets.md#tar-06-proof-1) |

## 03｜可实现性与周期失配

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [CMP-01](../theory/03_compatibility.md#cmp-01) | 原稿 $9/7$ 反例的完整结构 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-01 完整证明：深度收敛、逐周期恒等式与精确极限](../theory/03_compatibility.md#cmp-01-proof-1) |
| [CMP-02](../theory/03_compatibility.md#cmp-02) | 有限周期的评价空间相容性 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-02 完整证明：特征关系必须被目标关系保留](../theory/03_compatibility.md#cmp-02-proof-1) |
| [CMP-03](../theory/03_compatibility.md#cmp-03) | 周期稳态与 raw 预测残差的精确公式 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-03 完整证明：投影积严格压缩、稳态闭合与尺度](../theory/03_compatibility.md#cmp-03-proof-1) |
| [CMP-04](../theory/03_compatibility.md#cmp-04) | 由失配距离计算残差上下界 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-04 完整证明：奇异值界与目标方向](../theory/03_compatibility.md#cmp-04-proof-1) |
| [CMP-05](../theory/03_compatibility.md#cmp-05) | 同一个仿射核：三周期成功，六周期失败 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-05 计算：仿射三周期的满秩评价与显式插值](../theory/03_compatibility.md#cmp-05-proof-1)<br>[CMP-05 证明：显式周期参数见证给出精确交替残差](../theory/03_compatibility.md#cmp-05-proof-2) |
| [CMP-06](../theory/03_compatibility.md#cmp-06) | 严格正定指数核的有限周期边界 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-06 证明：指数特征的严格正定性与周期结论](../theory/03_compatibility.md#cmp-06-proof-1) |
| [CMP-07](../theory/03_compatibility.md#cmp-07) | 两类普适正下界的精确反例 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-07 计算：有限条件数下的零残差反例](../theory/03_compatibility.md#cmp-07-proof-1)<br>[CMP-07 证明：不相容有理族的残差可以任意小](../theory/03_compatibility.md#cmp-07-proof-2) |
| [CMP-08](../theory/03_compatibility.md#cmp-08) | 非周期轨迹上的相容性边界 | [03｜可实现性与周期失配](../theory/03_compatibility.md) | [CMP-08 严格反例：一次早期失配不强迫尾部残差非零](../theory/03_compatibility.md#cmp-08-proof-1) |

## 04｜预测误差预算

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [PRED-01](../theory/04_prediction.md#pred-01) | 每一步残差都对应一份能量下降 | [04｜预测误差预算](../theory/04_prediction.md) | [完整证明：固定点接口、正交投影与能量求和](../theory/04_prediction.md#pred-01-proof-1) |
| [PRED-02](../theory/04_prediction.md#pred-02) | 有界自核把预算转成预测一致性 | [04｜预测误差预算](../theory/04_prediction.md) | [完整证明：从加权预算到残差趋零](../theory/04_prediction.md#pred-02-proof-1) |
| [PRED-03](../theory/04_prediction.md#pred-03) | 有界 AR(p) 的仿射核预算 | [04｜预测误差预算](../theory/04_prediction.md) | [完整证明与这个核的作用](../theory/04_prediction.md#pred-03-proof-1) |
| [PRED-04](../theory/04_prediction.md#pred-04) | 剩余预算衡量尚存的算子误差 | [04｜预测误差预算](../theory/04_prediction.md) | [完整证明：能量剩余量与 HS 恢复](../theory/04_prediction.md#pred-04-proof-1) |
| [PRED-05](../theory/04_prediction.md#pred-05) | 在线初值和深度初值各自进入哪里 | [04｜预测误差预算](../theory/04_prediction.md) | [完整计算：有限输出维度下的 Hilbert–Schmidt 范数](../theory/04_prediction.md#pred-05-proof-1) |
| [PRED-06](../theory/04_prediction.md#pred-06) | 模型误差通过交叉项进入预算 | [04｜预测误差预算](../theory/04_prediction.md) | [完整计算：模型失配时的能量差](../theory/04_prediction.md#pred-06-proof-1) |

## 05｜二阶共享几何

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [GEO-01](../theory/05_geometry.md#geo-01) | 欧氏正交会消去第一 lag | [05｜二阶共享几何](../theory/05_geometry.md) | [完整证明：companion 矩阵的欧氏正交条件](../theory/05_geometry.md#geo-01-proof-1) |
| [GEO-02](../theory/05_geometry.md#geo-02) | 块度量给出正定能量与有界轨迹 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整计算：正定性、逆矩阵、范数等价与白化](../theory/05_geometry.md#geo-02-proof-1) |
| [GEO-03](../theory/05_geometry.md#geo-03) | 共享度量恰好刻画一个正交参数族 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整证明：必要方向与四个块的充分方向](../theory/05_geometry.md#geo-03-proof-1)<br>[完整证明：两个 lag 系数何时成比例](../theory/05_geometry.md#geo-03-proof-2) |
| [GEO-04](../theory/05_geometry.md#geo-04) | 等距缺陷由一个矩阵控制 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整计算：等距缺陷的四个块](../theory/05_geometry.md#geo-04-proof-1) |
| [GEO-05](../theory/05_geometry.md#geo-05) | 整族的公共对称不变型是一维的 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整证明与单个系统的反例](../theory/05_geometry.md#geo-05-proof-1) |
| [GEO-06](../theory/05_geometry.md#geo-06) | 目标表示的范数与 Q 无关 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整证明：矩阵恒等式与一次特征表示](../theory/05_geometry.md#geo-06-proof-1) |
| [GEO-07](../theory/05_geometry.md#geo-07) | 输入尺度决定两条具体预测预算 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整计算：原尺度、单位能量与物理单位的预算](../theory/05_geometry.md#geo-07-proof-1)<br>[完整计算：权重缩放关系与精确反例](../theory/05_geometry.md#geo-07-proof-2) |
| [GEO-08](../theory/05_geometry.md#geo-08) | 从几何预算连接到深度 T 的网络 | [05｜二阶共享几何](../theory/05_geometry.md) | [完整依赖证明：几何、预算、双头实现与幂零](../theory/05_geometry.md#geo-08-proof-1) |

## 06｜预测与算子恢复

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [REC-01](../theory/06_recovery.md#rec-01) | 前两输入已经确定参数的 AR(2) 轨迹 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整核对：闭式、边界与满秩](../theory/06_recovery.md#rec-01-proof-1) |
| [REC-02](../theory/06_recovery.md#rec-02) | 角乘积留下严格正的算子误差 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整证明：角度控制、乘积公式与正性](../theory/06_recovery.md#rec-02-proof-1) |
| [REC-03](../theory/06_recovery.md#rec-03) | 误差极限的下界与可计算夹逼 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整证明：首步、正下界、单调性和可复核误差界](../theory/06_recovery.md#rec-03-proof-1) |
| [REC-04](../theory/06_recovery.md#rec-04) | 从头周期时，投影积的极限可显式确定 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整证明与乘序核对](../theory/06_recovery.md#rec-04-proof-1) |
| [REC-05](../theory/06_recovery.md#rec-05) | 周期缺口由目标的伴随值域决定 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整证明：判据、压缩矩阵与角度下界](../theory/06_recovery.md#rec-05-proof-1)<br>[完整说明：恢复所需的值域与一次块的区别](../theory/06_recovery.md#rec-05-proof-2) |
| [REC-06](../theory/06_recovery.md#rec-06) | 指数 RKHS 中的有限点与二次曲面 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整核心论证：有限指数和不能表示非零线性函数](../theory/06_recovery.md#rec-06-proof-1)<br>[完整候选证明：在一致 R 坐标中构造正交多项式](../theory/06_recovery.md#rec-06-proof-2) |
| [REC-07](../theory/06_recovery.md#rec-07) | 非周期序列还需要控制投影积 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整反例：V 满空间时的正误差极限](../theory/06_recovery.md#rec-07-proof-1)<br>[完整计算：CE-03 的解析投影与数值协议](../theory/06_recovery.md#rec-07-proof-2) |
| [REC-08](../theory/06_recovery.md#rec-08) | 窗口 Gram 与投影积收缩的定量关系 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整证明：PE-3 推出窗口收缩与几何恢复](../theory/06_recovery.md#rec-08-proof-1)<br>[完整证明：PE-5 推出窗口 Gram 下界](../theory/06_recovery.md#rec-08-proof-2)<br>[完整说明：窗口维度、平均 Gram 与 AR 应用条件](../theory/06_recovery.md#rec-08-proof-3) |
| [REC-09](../theory/06_recovery.md#rec-09) | 平均激励的局限与恢复的其他路径 | [06｜预测与算子恢复](../theory/06_recovery.md) | [完整核对：平均下界、窗口退化与不恢复](../theory/06_recovery.md#rec-09-proof-1)<br>[完整核对：长驻留破坏 PE，累计投影仍归零](../theory/06_recovery.md#rec-09-proof-2) |
| [REC-10](../theory/06_recovery.md#rec-10) | 更强反向常数的研究接口 | [06｜预测与算子恢复](../theory/06_recovery.md) | 正文直接陈述（无独立折叠） |

## 07｜Attention 实现与深度

| 稳定 ID | 结果标题 | 主题页 | 证明、计算或说明折叠 |
|---|---|---|---|
| [IMP-01](../theory/07_realization.md#imp-01) | 因果更新、指数分数与归一化 | [07｜Attention 实现与深度](../theory/07_realization.md) | 正文直接陈述（无独立折叠） |
| [IMP-02](../theory/07_realization.md#imp-02) | 两个头精确实现一次 source 更新 | [07｜Attention 实现与深度](../theory/07_realization.md) | [完整构造：prepared token、边界与 Q/K/V](../theory/07_realization.md#imp-02-proof-1)<br>[完整证明：两头重索引与 direct/lifted 对应](../theory/07_realization.md#imp-02-proof-2) |
| [IMP-03](../theory/07_realization.md#imp-03) | 匹配分母使 row-softmax 保留固定点 | [07｜Attention 实现与深度](../theory/07_realization.md) | [完整计算：raw 分数与 source 分数的边界分母](../theory/07_realization.md#imp-03-proof-1)<br>[完整证明：同固定点与不同有限层输出](../theory/07_realization.md#imp-03-proof-2) |
| [IMP-04](../theory/07_realization.md#imp-04) | 固定前缀的深度收敛与幂零终止 | [07｜Attention 实现与深度](../theory/07_realization.md) | [IMP-04-P｜误差矩阵、谱条件与幂零终止的完整证明](../theory/07_realization.md#imp-04-proof-1) |
| [IMP-05](../theory/07_realization.md#imp-05) | 深度 T 的共享参数网络族实现预测一致性 | [07｜Attention 实现与深度](../theory/07_realization.md) | [IMP-05-P｜几何、可实现性、预算、实现、深度五步拼接](../theory/07_realization.md#imp-05-proof-1) |
| [IMP-06](../theory/07_realization.md#imp-06) | A5 常值轨迹的二项式误差 | [07｜Attention 实现与深度](../theory/07_realization.md) | [完整证明：固定点、矩阵幂计数与终止深度](../theory/07_realization.md#imp-06-proof-1) |
| [IMP-07](../theory/07_realization.md#imp-07) | 读出对齐与三类误差 | [07｜Attention 实现与深度](../theory/07_realization.md) | [完整核对：D1/D2 定义与六位置读出](../theory/07_realization.md#imp-07-proof-1) |

## 页级补充说明

| 主题页 | 折叠标题 |
|---|---|
| [01｜动力学与状态表示](../theory/01_representation.md) | [维数示例：标量、向量与有限阶递推](../theory/01_representation.md#page-detail-01) |
| [01｜动力学与状态表示](../theory/01_representation.md) | [对象字典：维度、作用空间与表示范数](../theory/01_representation.md#page-detail-05) |
| [05｜二阶共享几何](../theory/05_geometry.md) | [参数边界与适用对象](../theory/05_geometry.md#page-detail-11) |

## 覆盖统计

| 专题 | 主条目 | 条目所属折叠 | 原展示公式保留 | 当前展示公式 |
|---|---:|---:|---:|---:|
| [01｜动力学与状态表示](../theory/01_representation.md) | 3 | 3 | 18/18 | 18 |
| [02｜目标与归一化](../theory/02_targets.md) | 6 | 11 | 44/44 | 45 |
| [03｜可实现性与周期失配](../theory/03_compatibility.md) | 8 | 10 | 68/68 | 68 |
| [04｜预测误差预算](../theory/04_prediction.md) | 6 | 6 | 44/44 | 44 |
| [05｜二阶共享几何](../theory/05_geometry.md) | 8 | 10 | 66/66 | 68 |
| [06｜预测与算子恢复](../theory/06_recovery.md) | 10 | 15 | 129/129 | 129 |
| [07｜Attention 实现与深度](../theory/07_realization.md) | 7 | 8 | 21/21 | 23 |
| **合计** | **48** | **63** | **390/390** | **395** |

版本与来源折叠保留在各专题页，采用版本和未决问题集中见[结论版本与开放问题](versions-and-open-questions.md)。
