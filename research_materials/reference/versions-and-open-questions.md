# 11｜结论版本与开放问题

← [10｜原论文与新增成果](original-paper.md) · [研究总纲](../README.md) · [命题与证明索引](proofs.md) · [12｜材料与完整来源](../provenance/README.md) →

每个专题维护一份当前陈述。本页记录跨轮修订与后续问题，便于修改论文、核对证明和安排下一轮工作。

[CKD 研究总纲](../README.md) · [10｜原论文与新增成果](original-paper.md) · [12｜材料与完整来源](../provenance/README.md)

## 1. 当前采用的口径

**目标与归一化。** 用同一套符号区分原标签 $y_t$ 和缩放标签 $h_t=\kappa_tc_ty_t$。raw、source 的预测读出分别按各自定义计算；四种归一化的对应关系在 [02｜目标与归一化](../theory/02_targets.md) 统一维护。

**预测与恢复。** 预测预算采用精确可实现、正自核和明确初始化的条件。周期算子缺口、一般非周期条件、PE 和指数 RKHS 候选各有自己的命题位置，详见 [04｜预测误差预算](../theory/04_prediction.md) 与 [06｜预测与算子恢复](../theory/06_recovery.md)。

**几何与实现。** 共享族固定 $d,\tau$，在整个 $Q\in O(d)$ 上讨论公共结构；原尺度和单位能量尺度分别使用对应核。网络构造的 token、步长与深度写在 [05｜二阶共享几何](../theory/05_geometry.md)、[07｜Attention 实现与深度](../theory/07_realization.md) 的命题条件中。

版本变化按下面五组保存。展开后可看到原表述、采用公式和来源。

## 2. 版本记录


<a name="page-detail-01"></a>

<details>
<summary>目标、归一化与周期失配</summary>


| 编号 | 修订主题 | 当前采用写法 | 位置 |
|---|---|---|---|
| ERR-01 | “raw CKD 不是正交投影，因此在 Kaczmarz 理论之外” | 撤回。raw 是到 $W\phi_t=\kappa_ty_t$ 的正交投影；source 是到 $W\phi_t=y_t$。核心差别是目标 | [02｜目标与归一化](../theory/02_targets.md) TAR-03；[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md)、[R04 T2｜文献比较](../provenance/modules/literature-r04.md) |
| ERR-02 | “固定点不最小化任何标量损失” | 撤回。可逆因果系统的 $\frac12\lVert Av-b\rVert^2$ 有唯一最小点；这通常不是原 CKD Richardson 迭代的普通梯度下降 | [02｜目标与归一化](../theory/02_targets.md) TAR-05/06；[R02 A｜固定点与优化](../provenance/modules/normalization-r02.md) |
| ERR-03 | 把 raw/source、是否 row-softmax、是否采用指数头混成同一维度 | 使用四格表：row scaling 保留对应固定点；source column scaling 改隐含目标；同固定点不表示同有限层输出 | [02｜目标与归一化](../theory/02_targets.md) TAR-04；[07｜Attention 实现与深度](../theory/07_realization.md) |
| ERR-04 | signed 线性核直接套用正行和的 row-normalization 结论 | 保留正行缩放假设；行和为零、负数或不符合 softmax 时不能自动使用该结论 | [02｜目标与归一化](../theory/02_targets.md)；[09｜实例与反例](../experiments/cases.md) |
| ERR-05 | “自核变化一定引起 raw 非零残差” | 撤回。精确可实现的周期设定中，变化是可能失配的必要因素之一，不能替代像空间判据；严格正定核在相异有限周期点可插值缩放标签 | [03｜可实现性与周期失配](../theory/03_compatibility.md)；[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) |
| ERR-06 | 由 $\operatorname{rank}\Phi<P$ 直接写出“必须 $P>2d$” | 区分必要条件与常用充分条件；秩也可能在 $P\le2d$ 时退化。实际条件是评价矩阵的秩与缩放标签方向 | [03｜可实现性与周期失配](../theory/03_compatibility.md)；[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) |
| ERR-07 | 只依赖自核变化比和 Gram 条件数的普适正残差下界 | 已被 R04 T3 反例否定。保留依赖具体失配方向的表述；不得复用被撤回的候选主定理 | [03｜可实现性与周期失配](../theory/03_compatibility.md)；[R04 T3｜周期相容性](../provenance/modules/periodic-compatibility-r04.md) 的 STOP |
| ERR-08 | 三周期 affine 成功例 A′ 写成 $B=(0,1,-1)$ | 依 $y=(-3,1,2)$ 和特征 $(1,p)$，采用 $W_g=(0,-1,-1)$；raw 缩放参数 $(6,-8,-8)$ 与原目标参数不是同一语义下的恢复误差 | [03｜可实现性与周期失配](../theory/03_compatibility.md)；[09｜实例与反例](../experiments/cases.md) CASE-AFF3 |
| ERR-09 | 周期推导里混用约束残差与 raw 预测残差 | 显式写出尺度关系，尤其 raw 预测残差为约束残差除以 $\kappa_t$。表、图和公式统一口径 | [02｜目标与归一化](../theory/02_targets.md) TAR-03；[03｜可实现性与周期失配](../theory/03_compatibility.md) |

</details>



<a name="page-detail-02"></a>

<details>
<summary>共享几何与尺度</summary>


| 编号 | 修订主题 | 当前采用写法 | 位置 |
|---|---|---|---|
| ERR-10 | 将原 Theorem 3 的充分性压缩代入说成“原定理缺失或错误” | 原稿已给出结构论证；当前正文展开左上块计算，使读者可逐项核查 | [05｜二阶共享几何](../theory/05_geometry.md) GEO-03；[R01 C｜共享几何](../provenance/modules/shared-geometry-r01.md) |
| ERR-11 | $A_1\propto A_2\iff Q=\pm I$ 未排除 $\tau=0$ | 保留 $\tau\ne0$；当 $\tau=0$，$A_1=0$，不能继续用该非退化刻画 | [05｜二阶共享几何](../theory/05_geometry.md)；[R01 C｜共享几何](../provenance/modules/shared-geometry-r01.md) |
| ERR-12 | 原尺度与单位能量轨迹的残差可直接乘一个常数互换 | 分别定义两套指数核矩阵和两条算法轨迹；预算分别含 $e^{s_\tau^2}$ 与 $e$ | [05｜二阶共享几何](../theory/05_geometry.md) GEO-07；[R02 C｜预算与尺度](../provenance/modules/prediction-budgets-r02.md) |

</details>



<a name="page-detail-03"></a>

<details>
<summary>算子恢复与RKHS</summary>


| 编号 | 修订主题 | 当前采用写法 | 位置 |
|---|---|---|---|
| ERR-13 | Fig12 极限误差的维度或 $\sqrt2$ 归一化冲突 | 采用 $E_\infty=\lambda(1,-1)/\sqrt2$ 的 $1\times2$ 行向量，$\lambda\approx0.4871488244649378$；严格下界不是锐极限值 | [06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1C｜算子误差与固定深度](../provenance/modules/operator-depth-r04.md) |
| ERR-14 | 用更新后当点拟合残差冒充更新前预测误差 | source 使用 $r_t=y_t-W_{t-1}\phi_t$；raw 使用 $r_t=y_t-W_{t-1}\phi_t/\kappa_t$。更新后正交投影可当点满足相应约束，这不等于更新前预测无误差 | [04｜预测误差预算](../theory/04_prediction.md)、[06｜预测与算子恢复](../theory/06_recovery.md)、[08｜实验与后续研究](../experiments/README.md) |
| ERR-15 | 一般非周期情形无条件使用 $\Delta=\lVert W_g(I-P_V)\rVert^2$ 或载体充要条件 | 周期情形有投影积收敛证明；一般非周期需另证相应投影积/有效性条件。载体包含条件本身不保证消除 $V$ 内误差 | [06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md) |
| ERR-16 | 二次曲面证明在全张量空间声称特征映射单射；一次块坐标前后混用 | 改在对称 Fock/特征闭张成中写清楚；一致使用白化坐标与物理系数关系；候选最终证明和审签仍待统一 | [05｜二阶共享几何](../theory/05_geometry.md)、[06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md) |
| ERR-17 | CE-03 的 $p_t=(1,2^{-t})$ 被当作同一标量 AR(2) 的相邻状态对；截断数值被当作解析缺口 | 将它标为一般指数核输入序列。$1-1/e$ 是解析投影误差；约 $0.70717$ 只是有限特征截断与有限步数核对 | [06｜预测与算子恢复](../theory/06_recovery.md)；[09｜实例与反例](../experiments/cases.md) |
| ERR-18 | CE-03 用“投影积在 $V^\perp$ 上偏离恒等”解释额外缺口 | 撤回。每个 $P_t$ 在 $V^\perp$ 上恒等；从零出发的 $W_t$ 在其上恒零。超出投影缺口的误差来自 $V$ 内尚未消除部分 | [06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md) |
| ERR-25 | 由 $B_Q$ 满行秩推出 $B_Q^\top B_Q$ 在整个 $2d$ 维空间正定或单射 | $d\times2d$ 的 $B_Q$ 只秩 $d$，相应矩阵半正定且有核；恢复条件应使用正确的伴随值域或压缩形式 | [06｜预测与算子恢复](../theory/06_recovery.md) REC-05；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md) |

</details>



<a name="page-detail-04"></a>

<details>
<summary>PE与有限深度</summary>


| 编号 | 修订主题 | 当前采用写法 | 位置 |
|---|---|---|---|
| ERR-19 | PE 平均正定不足的反例把乘序写反，或宣称“任意非零初始误差都不恢复” | 行误差采用 $E_t=E_0P_1\cdots P_t$；用明确初始方向给存在性反例。第一步已消去的方向不能再宣称永不恢复 | [06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1A｜PE 与投影积](../provenance/modules/persistent-excitation-r04.md) |
| ERR-20 | “经典 PE 不足以恢复”未区分平均与窗口定义 | 长期平均正定不足；一致固定窗口 PE 在所述无噪精确有限维设定下是充分条件，但不是必要条件 | [06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1A｜PE 与投影积](../provenance/modules/persistent-excitation-r04.md) |
| ERR-21 | 把 $T$ 层网络族写成单个固定深度网络的普遍预测保证 | 保留网络族量词；A5 否定统一固定深度精确到固定点。更强读出对齐分离若缺条件仍保持条件性 | [07｜Attention 实现与深度](../theory/07_realization.md)；[R02 B｜Attention 与深度](../provenance/modules/attention-realization-r02.md)、[R04 T1C｜算子误差与固定深度](../provenance/modules/operator-depth-r04.md) |
| ERR-26 | 将更锐的数值常数或依赖未证引理的 PE 界当作已证明结果 | $\lambda$ 夹逼采用已证的 $11.4\,25^{-t}$，旧 $2.03$ 保留未证；PE 更强反向常数与其所需引理单列条件性 | [06｜预测与算子恢复](../theory/06_recovery.md) REC-10；[R04 T1A｜PE 与投影积](../provenance/modules/persistent-excitation-r04.md)、[R04 T1C｜算子误差与固定深度](../provenance/modules/operator-depth-r04.md) |

</details>



<a name="page-detail-05"></a>

<details>
<summary>实验字段与复现口径</summary>


| 编号 | 修订主题 | 当前采用写法 | 位置 |
|---|---|---|---|
| ERR-22 | 图号、复现和实验口径冲突 | Fig12 仅是研究材料历史名；Table 1 的 4/15 逐位与其余舍入量级差异分开；协议阈值有一项不一致；六周期线性核旧 $\pm2/3$ 与 R04 $\pm1$ 冲突保留登记 | [08｜实验与后续研究](../experiments/README.md)；[09｜实例与反例](../experiments/cases.md)；[R03｜实验协议与结果](../provenance/modules/experiments-r03.md) |
| ERR-23 | R03 B1 的 variant 列名 `source_exp` 被按字面解释为指数核 | 保留原数据字段，同时说明该 B1 脚本实际使用线性核；比较的是 source 与再除行和的版本 | [08｜实验与后续研究](../experiments/README.md) EXP-05；[09｜实例与反例](../experiments/cases.md) |
| ERR-24 | CE-03 的有限特征截断被视为截断空间中的精确正交投影 | 脚本截断特征却使用完整指数自核作分母；该运行只作数值核对，不能代替截断空间或无限维的极限证明 | [09｜实例与反例](../experiments/cases.md)；[06｜预测与算子恢复](../theory/06_recovery.md)；[R04 T1B｜周期缺口与 RKHS](../provenance/modules/rkhs-recovery-r04.md) |

</details>


## 3. 后续问题

下一轮可直接选择一个 OPEN 编号推进。每一项都有明确的证明或证据交付物。

| 问题 | 需要得到的结果 | 所在专题 |
|---|---|---|
| **OPEN-01：一般非周期恢复** | 明确投影积条件的定理与证明，或满足目标动力学设定的解析反例 | [06｜预测与算子恢复](../theory/06_recovery.md) |
| **OPEN-02：指数RKHS二次曲面** | 统一对称特征空间、一次块坐标和算子对象，完成候选证明的逐行审阅 | [05｜二阶共享几何](../theory/05_geometry.md)、[06｜预测与算子恢复](../theory/06_recovery.md) |
| **OPEN-03：非周期指数核失配** | 明确动力学构造、极限存在性和可辨认失配量；数值探索与解析论证分别记录 | [03｜可实现性与周期失配](../theory/03_compatibility.md) |
| **OPEN-04：PE定量界** | 检查更强反向常数所需引理，并与已有定量投影结果逐式比较 | [06｜预测与算子恢复](../theory/06_recovery.md) |
| **OPEN-05：固定深度预测边界** | 对齐读出位置、轨迹和网络族的证明，说明固定点误差与预测误差之间的关系 | [07｜Attention 实现与深度](../theory/07_realization.md) |
| **OPEN-06：近似条件与经验表现** | 近似token、噪声、几何偏差和资源限制的配对实验及逐步数据 | [08｜实验与后续研究](../experiments/README.md) |
| **OPEN-07：论文主张与最终审阅** | 当前修正版的数学审阅、先行工作对照与主文选题 | [10｜原论文与新增成果](original-paper.md) |

## 4. 文献与审阅记录

数学结果、证明审阅和文献归属分别更新。各专题呈现当前的公式与条件，本页承接最终审阅和贡献定位工作。


<a name="page-detail-06"></a>

<details>
<summary>文献比较的具体任务</summary>


R04 T2 的文献矩阵提供了逐篇线索、页码和阅读笔记。后续比较以当前修正版为对象，重点检查以下五处。

| 对象 | 比较重点 |
|---|---|
| 有限周期判据与残差公式 | 不相容循环Kaczmarz中的更新规则、行标度与残差定义 |
| PE与投影积压缩 | 窗口条件、定量常数及双向关系 |
| 共享几何与公共不变型 | 一般框架、具体族刻画、全族唯一性和算法用途 |
| 指数RKHS二次曲面 | 统一证明后的几何命题与解析核先行结果 |
| Fig12与A5 | 显式轨道、精确常数和深度公式相对已有边界结果的增量 |

完整笔记见 [R04 T2｜文献比较](../provenance/modules/literature-r04.md)。其中的历史裁决连同修订记录一并保留，便于按新的命题版本重新比较。

</details>



<a name="page-detail-07"></a>

<details>
<summary>证明审阅状态</summary>


原稿九项结果及四轮新增推导已形成当前阅读稿，已有AI独立复核与具体勘误记录。新增证明的最终人类数学审阅集中在 OPEN-07；D3、一般非周期恢复和部分更强常数的具体工作列在 OPEN-01–04。

证明草稿、独立复核和签字问题原文见 [R03–R04｜独立复核记录](../provenance/modules/independent-reviews.md) 与 [12｜材料与完整来源](../provenance/README.md)。每次完成一项审阅，更新对应专题和本页记录。

</details>


## 5. 更新方式

新材料进入时，先定位命题编号，再更新陈述、条件、证明或实验记录。随后同步相关实例与原稿位置，保留来源路径和本次变化。这样每一条结论都有稳定的阅读入口，也能追踪它的演进。

---

← [10｜原论文与新增成果](original-paper.md) · [研究总纲](../README.md) · [命题与证明索引](proofs.md) · [12｜材料与完整来源](../provenance/README.md) →
