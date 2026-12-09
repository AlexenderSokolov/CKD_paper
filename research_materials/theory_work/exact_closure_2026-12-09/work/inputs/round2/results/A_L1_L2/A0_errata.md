# A0｜L1、REC 与真实轨道边界的替换稿

本稿由 Director 补位整理，待非作者核对。基线 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`，输入清单 SHA-256 `cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a`。修订 E05、E06、E10，并限定 A-DIVERGENT 的外推范围。已证内容沿用[独立复核](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md)和[勘误补证](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)，本文的采用状态与历史命题的数学状态分开。

## 设定与依赖

在原无噪 source 协议中，$\phi_t$ 是访问特征，$\kappa_t=\|\phi_t\|^2>0$，$\nu_t=\phi_t/\sqrt{\kappa_t}$，$P_t=I-\nu_t\nu_t^*$。固定有限维输出和能精确实现标签的 HS 目标 $W_g$，从 $W_0=0$ 以单位增益先预测、后揭示一条标签。写 $r_t=y_t-W_{t-1}\phi_t$，有 $E_t=W_g-W_t=E_{t-1}P_t$。自然轨道的物理目标为 $W_g=BG^{-1/2}\pi_1$，其中 $B=[A_1\ A_2]$，实际 $G\succ0$，$\phi_t$ 来自指数 Fock 核；每条标签只用一次，$M=N$。以下抽象 Hilbert 反例会单独标明。

REP-HS 给出真实目标及其有限 HS 范数，L1-SOURCE 给出单步能量差；REC-07 用投影不变子空间分解，REC-08／10 比较窗口方向和实际能量损失。真实扩张例只用同一物理目标和 L1 预算。

## E05｜L1-SOURCE §5，REC-07 的有限项与极限

**旧稿定位。** [L1-SOURCE.md §5](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) 在定义极限后写「一般只有 $\Delta=\|E_N\|^2$」，并要求有限投影积本身成为正交投影。两步访问只能确定 $\Delta_2$，还需要规定后续访问才能确定极限。

**替换。** 令 $Q_N=P_1\cdots P_N$，$S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$\Delta_N=\|E_N\|_{\rm HS}^2$。由投影收缩，$\Delta_N\downarrow\Delta$。对每个 $N$，

$$
\Delta_N=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+
          \|W_N-W_g\Pi_S\|_{\rm HS}^2 .
$$

证明：每个 $P_t$ 保持 $S$，在 $S^\perp$ 上恒等；故 $E_N\Pi_{S^\perp}=W_g\Pi_{S^\perp}$、$W_N\Pi_{S^\perp}=0$。两个定义域分量在 HS 范数平方中相加。取极限即得

$$
\Delta=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+
        \lim_N\|W_N-W_g\Pi_S\|_{\rm HS}^2 .
$$

对于输出正交基 $(e_j)_{j=1}^d$，定义 $h_j=W_g^*e_j$。有限步的可见平方误差还等于 $\sum_{j=1}^d\|(Q_N^*-\Pi_{S^\perp})h_j\|^2$。因此静态缺口在极限中取等，当且仅当 $Q_N^*h\to\Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 成立。必要方向由有限个非负项逐一趋零，再对 $h_j$ 取有限线性组合；充分方向由同一有限和得到。若 $W_g=0$，两侧条件都直接成立。

**核对旧措辞的二维反例。** 抽象特征取 $\phi_1=(1,0)$、$\phi_2=(1,1)$，目标行 $W_g=(0,1)$。第二步的伴随残差为 $(-1/2,1/2)^\top$，故 $\Delta_2=1/2$。若后来总重复第二个方向，投影幂等给 $\Delta=\Delta_2$。若交替重复两方向，第 $2k$ 步的伴随残差为 $(-2^{-k},2^{-k})^\top$：每对更新先去掉第一分量，再将第二分量折半并产生等幅反号的第一分量。此时 $S=\mathbb R^2$，$\Delta_{2k}=2^{1-2k}\to0$，单调性给出全序列极限。每个有限步残差仍非零，有限 $Q_N$ 无需已经等于 $\Pi_{S^\perp}=0$。

## E06｜L1-SOURCE §7，分开平均、末步和相对误差

**旧稿定位。** [L1-SOURCE.md §§3、7](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) 的「需要的条件」表把充分条件写成必要条件，并把「周期结构」「渐近系数与非消去」写成未具体限定的普遍要求。

**替换。** 对每个有限 $N$，直接由 $P_t$ 的正交分解得

$$
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
  =\|W_g\|_{\rm HS}^2-\Delta_N\le\|W_g\|_{\rm HS}^2 .
$$

其中一步能量下降为 $\|E_{t-1}\nu_t\|^2=\|r_t\|^2/\kappa_t$。额外假设 $\kappa_t\le\kappa_{\max}<\infty$，则 $\sum_{t\ge1}\|r_t\|^2\le C_{\rm pred}:=\kappa_{\max}\|W_g\|_{\rm HS}^2$，所以绝对末步误差趋零，前缀在线平均平方误差至多 $C_{\rm pred}/N$。该和是平方可和。自核有界给充分条件；即使在一般精确可实现 Hilbert 情形，也有 $\phi_t=t e_1$、$W_g=e_1^*$，第一步后准确而 $\kappa_t=t^2$ 无界。

- **原单位误差。** 加权预算单独不控制无权重一致性。旧 B1 取 $\phi_t=t e_t$、$W_g e_t=1/t$；正交性使先前投影不改变尚未访问的方向，故 $r_t=1$，但归一化能量和有限。
- **末步。** 上述平方预算不给一般末步 $C_{\rm pred}/N$。旧 B2 对每个给定 $N$，取前 $N-1$ 个方向为 $e_1$、第 $N$ 个为 $e_2$、$W_g=e_2^*$。所有能量可集中在末步，$r_N^2=C_{\rm pred}=1$。这是跨前缀的抽象反例；固定真实轨道上的定量末步率需另外给明确条件和证明。
- **相对误差。** 仅在 $y_t\ne0$ 的位置取 $\|r_t\|/\|y_t\|$；相对一致性作为极限，须沿这些位置的无界子序列讨论。零标签位置单列绝对误差。若这些非零标签最终有统一正下界，绝对一致性即可推出相对一致性。旧 B3 取互相正交的单位特征和 $y_t=2^{-t}$，则 $r_t=y_t$，绝对误差趋零、相对误差恒为 1。

这三组旧例只判断相应抽象 Hilbert 命题。真实指数 Fock 的 AR(2) 轨道还须满足相邻状态拼接、固定的物理标签和核度量；不能把抽象方向序列直接当成该类轨道。

## E10｜REC-07–10 的使用范围

**旧稿定位。** [06_recovery.md 的 REC-07 与页末待补记录](../../inputs/source_snapshot/research_materials/theory/06_recovery.md) 应注明：目标相关的取等充要条件已由[快照 §6.5](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md)的正交分解证明。它不需要为该方向另假设弱收敛，也不承诺任意非周期访问会取等。各向量型、窗口型与存在反例分列：

- **REC-07：** 固定指定目标行，取等当且仅当其伴随值域上的强收敛；公式及量词见 E05 替换段。
- **REC-08：** 在实际有限维投影递推内，若对同一整数窗长 $m\ge1$ 和全部起点，单位方向的 Gram 和 $\Gamma=\sum_{j=1}^m\nu_j\nu_j^*$ 满足 $\Gamma\succeq\mu I$（$\mu>0$），则相同窗口的 $\mathcal R=P_m\cdots P_1$ 满足 $\|\mathcal R\|\le\sqrt{1-\mu/c_m}$，其中 $c_m=\sum_{j=0}^{m-1}(1+\sqrt j)^2$。对单位初向量 $v$，逐步能量损失和为 $\delta=1-\|\mathcal Rv\|^2$；第 $j$ 次修正的振幅至多 $\sqrt\delta$，前 $j-1$ 次振幅的绝对值和至多 $\sqrt{j-1}\sqrt\delta$，故 $|\langle \nu_j,v\rangle|\le(1+\sqrt{j-1})\sqrt\delta$。平方求和给 $\langle v,\Gamma v\rangle\le c_m\delta$。
- **REC-10：** 同窗若 $\|\mathcal R\|\le1-\gamma$，$0<\gamma\le1$，则 $\Gamma\succeq(2\gamma-\gamma^2)I/4$。记 $U$ 的列为 $\nu_j$，$A_{\rm aux}$ 的列为 $P_1\cdots P_{j-1}\nu_j$。投影积望远镜给 $U=A_{\rm aux}T_{\rm aux}$，其中 $T_{\rm aux}$ 是单位上三角、严格上三角元为 $\langle\nu_i,\nu_j\rangle$。$T_{\rm aux}+T_{\rm aux}^\top=I_m+U^\top U\succeq I_m$，Cauchy–Schwarz 给 $\sigma_{\min}(T_{\rm aux})\ge1/2$。能量差给 $A_{\rm aux}A_{\rm aux}^\top=I-\mathcal R^\top\mathcal R$，故 $\Gamma=UU^\top\succeq(I-\mathcal R^\top\mathcal R)/4$。若改用窗口平均 $\Gamma/m$，下界还需除 $m$。要将这组常数用于全轨道，假设须覆盖全部窗口起点；无限维全空间上有限秩窗口不能给统一正 Gram 下界。
- **REC-09：** 快照 §6.7 的两条抽象二维序列分别说明：（一）按 $8^k$ 个方向慢转整圈，长期平均 Gram 下界为正，但对指定 $E_0=e_2^\top$，角增量平方可和使余弦乘积严格正，故可见误差不消失；（二）成对长驻留造成晚期整窗共线，长期平均 Gram 的最小特征值也沿块端点趋零，但第 $k$ 块收缩至多 $(k-1)/k$，对所有初始误差的乘积至多 $1/K$，其中 $K$ 是最后完成的块编号。前一例否定长期平均条件的充分性，后一例否定一律用统一窗口或长期平均作为恢复的必要条件。两例都是抽象方向序列。

## 真实扩张见证的替换表述

**旧稿定位。** [A-DIVERGENT.md §§5–6](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/A-DIVERGENT.md) 中「可见极限需要守恒」和「必要性一侧」应换成量词清楚的边界陈述。

**替换。** 固定实标量系统 $x_{t+1}=3x_t-2x_{t-1}$、初态 $z_1=(2,1)$、$G=(2\log2/5)I_2$ 和实际目标 $B=(3,-2)$ 所定义的 $W_g$。该轨道有 $z_i=2^{i-1}z_1$，因此 $\langle\nu_i,\nu_1\rangle=2^{-(2^{i-1}-1)^2}$。令 $d_i=E_{i-1}\nu_i$，前两步精确给 $d_1=2$、$d_2=-1/2$、$E_2\nu_1=1/4$。L1 预算给 $\sum_i d_i^2\le65/(2\log2)<65$，而 $i\ge3$ 的平方 Gram 和至多 $4^{-9}/(1-1/4)=1/196608$。由 Cauchy–Schwarz，作用到 $\nu_1$ 的全部后续修正绝对值和小于 $\sqrt{65/196608}<1/50$。由于 $\nu_1\in S$，

$$
\|W_N-W_g\Pi_S\|_{\rm HS}\ge |E_N\nu_1|>23/100,\qquad N\ge2 .
$$

所以任意真实系统与初态均可见收敛的普遍断言为假。该固定反例不给出守恒对可见收敛的必要性、所有非守恒轨道的失败、或对末位原单位 L1 残差的渐近结论。归档脚本检验有限前缀和尾界常数；从前缀扩展到所有 $N$ 的结论来自上面的解析尾和。

## 给 A1 的既有接口

L2-CONSERVATIVE 的单频显式保证仍以 $W_g\Pi_S$ 为目标。守恒多频的定性结果源于酉轨道上归一化 Gram 的纯点谱及有效性；它不提供两频的定量速率。[C-L2-RATE](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/C_visible_rate/C-L2-RATE.md)的 Clark 系数尾与有限窗口估计可用于 A1，但两频 Bessel 质量、频距和整数选参须单独证明。各改动应由非作者核对上述替换版本后登记。
