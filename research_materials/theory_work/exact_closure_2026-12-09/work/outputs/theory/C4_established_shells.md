# C4.0 既有完整球壳结果的规范入口

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本节整理历史静态结果。物理一次目标沿用 $W_g=BG^{-1/2}\pi_1$，给定实际 $G\succ0$，壳半径都在同一白化坐标中计。平方静态缺口与确定顺序或 i.i.d. 的动态误差各有其适用前提。

| 历史对象 | 可沿用结论与适用域 | 来源 |
| --- | --- | --- |
| 有限个正半径完整球壳 | 径向多项式 $\prod_j(1-s/r_j^2)$ 满足全部零点并有 $F(0)=1$，非零一次目标有正缺口。 | [C0 的 E09](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) |
| 单壳或有限壳的 Bessel 核 | 令 $h=p/2$、$s=r^2$，径向核 $K_{\rm rad}(s,t)=\sum_{k\ge0}(st)^k/[4^kk!(h+1)_k]$。对正 $s,t$ 为 $\Gamma(h+1)(2/\sqrt{st})^h I_h(\sqrt{st})$。有限正互异 $s_i$ 的归一化平方缺口为 $1-\mathbf1^\top K_{\rm rad}^{-1}\mathbf1$，单壳为 $1-1/K_{\rm rad}(s,s)$。 | [历史理论快照](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) |
| 等差正壳 $r_j^2=j/\rho$ | $\rho<1/(2\pi)$ 时用 sinc 零化见证，临界用保留全部正零点并消去有限负零点的见证。两处均对实际非零一次目标留下严格正缺口。 | [C0 的 E09](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)、[独立勘误 D.2–D.3](../../inputs/round2/inputs/audit/CKD_Proof_Corrections_2026-12-07.md) |
| 等差壳严格超临界 $\rho>1/(2\pi)$ | 沿每个坐标轴的正负点足以覆盖一次块，交叉二次方向可遗漏。完整球面沿每条线同时控制奇偶整函数，得到完整 Fock 覆盖。 | [C0 的 E09](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) |

有限壳 Gram 式来自 [径向接口](C4_radial_interface.md) 的零点子空间。有限正节点的评价向量 Gram 正定，因为前 $m$ 个系数给互异节点的 Vandermonde 矩阵。常数向量 $1$ 的评价在所有节点等于 1，故其投影到评价向量张成的能量为 $\mathbf1^\top K^{-1}\mathbf1$。Bessel 形式由 $I_h$ 的幂级数逐项代入。半径零的单点由原特征单独处理，在零点处一次角函数自动为零。

两壳运行证据只用于其固定实例，参数和有理区间见 [冻结日志](../../inputs/round2/inputs/source_snapshot/evidence/runs/C3-FINITE_b173906b-c9b4-46f7-a427-97516ec6bee5.log)。早期误述的缺口方向、临界阶乘和静态到动态强推分别以 [审查对齐](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) 的订正为入口。旧 HIST-C3-SHELLS 和 REVIEW-C3-SPARSE 的历史规范状态仍见旧账本。指定交替偏移完整壳的本轮新定理由 [C4](C4.md) 承担。
