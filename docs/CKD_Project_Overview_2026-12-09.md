# 二阶 CKD 与 Transformer 课题总览

**2026 年 12 月 9 日。** 给一段由未知规律生成的历史，预测器可能把下一步猜得很准。如果换个初态，它还会预测吗？它究竟识别了系统的规律，还是只学会了这条轨迹上反复出现的状态？本项目用二阶动力系统和因果核下降（causal kernel descent，CKD）把这两个问题分开检验。进一步的问题是，注意力能否实现这套计算，以及实际训练出来的 Transformer 在多大程度上表现出相同的行为。

普通 Transformer 的补充实验已收尾。当前推进的是**精确、无噪、单位增益的 CKD 理论**。冻结的 62 个原题中，51 项已通过结构验收，余下 8 个数学问题和 3 个整编问题。[阶段状态与证据](../research_materials/theory_work/exact_closure_2026-12-09/02_STATUS_AND_EVIDENCE.md)

## 1. 从一条真实轨迹出发

固定两个实矩阵和一对初始状态。系统逐步产生数据

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}),\qquad y_t=x_{t+1}=Bz_t,\quad B=[A_1\ A_2].
$$

“真实”指每个标签都由选定的 AR(2) 方程生成。实验在评分端保存真值。预测第 $t$ 槽时，只给预测器 $x_0,\ldots,x_t$，让它交出对 $x_{t+1}$ 的估计。把两个相邻状态拼成 $z_t$ 是为了保留两项滞后的信息。生成下一状态的是 $A_1,A_2$。CKD 接收已经观测到的状态，利用历史预测误差估计下一状态。[数据生成与预测时序](../research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md)

```mermaid
flowchart TD
    D["真实 AR(2) 与初态"] --> P["自然轨道的同一段前缀"]
    D --> R["同系统独立抽取合法初态对"]
    P --> O["按时揭晓标签并更新读出"]
    P --> F["固定历史反复做因果层迭代"]
    O --> V["比较在线预测与前缀固定点读数"]
    F --> V
    O --> S["轨道预测与可见恢复"]
    R --> C["跨重启保留读出，检验完整恢复与速率"]
```

### 在核空间里，“学对规律”有什么真值？

固定实际正定度量 $G$。指数核 $K_G(z,z')=\exp(z^\top Gz')$ 给出状态对之间的相似度。其特征空间（对称 Fock 空间）依次容纳常数、一次、二次及所有更高次特征。令 $w=G^{1/2}z$，$\pi_1$ 取一次块，则

$$
\phi(z)=\bigoplus_{k\ge0}\frac{w^{\otimes k}}{\sqrt{k!}},\qquad
W_g=BG^{-1/2}\pi_1,\qquad W_g\phi(z)=Bz.
$$

$W_g$ 给出了所有合法输入上的物理答案。一次特征已足以表达 AR(2)，算法却在整个无限维特征空间中更新。几种读出可能在训练轨道上完全一致、换个初态就给出不同答案。预先指定 $W_g$ 才能问“恢复了多少”。实际 $G$ 同时决定核、轨道能量和目标的坐标表示，每个定理都要保留它的取值条件。[规范对象与访问协议](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/canonical/00_OBJECTS_AND_PROTOCOLS.md)

### 二阶结构与共享几何为什么放在同一课题里？

相邻状态对把递推写成一阶状态转移 $z_{t+1}=C_{\rm sys}z_t$，其中 $C_{\rm sys}=\begin{pmatrix}A_1&A_2\\I&0\end{pmatrix}$。接下来要问：一整族未知系统能否共用同一个核度量，而不用先知道每个系统的具体矩阵？

本项目实验主族为 $A_1=a\tau(Q-I)$、$A_2=a^2Q$，$Q^\top Q=I$，$\tau=0.4$。守恒分支 $a=1$ 的所有 $Q$ 共用

$$
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\qquad
C_{\rm sys}^{\top}G_\tau C_{\rm sys}=G_\tau.
$$

它让同一个指数核几何适配这一族未知动力学；初始能量也统一时，可以把预测预算按共同条件表述，再接入 Attention 构造。二阶结构在这里提供了可分析的相邻状态几何。后续各定理分别写明是否要求该共享守恒条件，当前 B 线还处理一般实际 $G$ 的非守恒情形。[共享几何理论](../research_materials/theory/05_geometry.md) · [主族定义与实验](CKD_Research_Overview.md)

## 2. CKD 如何利用已揭晓的标签

令 $\phi_t=\phi(z_t)$，$\kappa_t=K_G(z_t,z_t)$。在线 source 从 $W_0=0$ 起步。先用 $W_{t-1}\phi_t$ 预测，揭晓 $y_t$ 后才做一次更新

$$
r_t=y_t-W_{t-1}\phi_t,\qquad W_t=W_{t-1}+r_t\phi_t^*/\kappa_t.
$$

这一笔更新恰好校正当前样本的误差。对另一个位置，它贡献多少，由该位置与当前样本的核相似度决定。每步投影给出精确预算 $\sum_{t=1}^N\|r_t\|^2/\kappa_t=\|W_g\|_{\rm HS}^2-\|W_g-W_N\|_{\rm HS}^2$。当 $\kappa_t$ 有统一上界，原单位预测误差趋零。扩张轨道上的 $\kappa_t$ 可能急剧增大，这正是 A 线还需直接研究真实残差的原因。这里 HS 指 Hilbert–Schmidt 范数，用来度量读出算子的整体误差。

历史材料比较过四种权重。下表的 $K_{ts}=K_G(z_t,z_s)$，只取 $s\le t$。“有效标签”是写成在线投影后读出所拟合的量。

| 规则 | 因果行中的权重 | 有效标签 |
| --- | --- | --- |
| raw | $K_{ts}$ | $\kappa_t y_t$ |
| source | $K_{ts}/\kappa_s$ | $y_t$ |
| row(raw) | raw 权重除以本行权重之和 | $\kappa_t y_t$ |
| row(source) | source 权重除以本行权重之和 | $y_t$ |

源样本的自核归一化决定学习目标。整行同步缩放保留固定点，改变到达它的过程。raw 一系须再除以查询自核 $\kappa_t$ 才回到物理读数。当前在线理论采用 source。同前缀深度理论比较 source 和 **matched row(source)**，其中两条注意力支路共用含对角项的行分母。实验名称里的 raw / pair 则指网络每个 token 是一个状态还是相邻状态对。[四规则的固定点与读出](../research_materials/theory_work/2026-11-30/01_definitions_and_baseline.md)

## 3. 同一个目标，四种强度的问题

记 $S$ 为实际能访问到的特征的闭线性张成，$\Pi_S$ 为正交投影。自然单轨的 $S$ 由整条轨道决定。独立重启时，每次从同一分布抽一个合法初态对，在同一系统上取其真实标签，读出跨重启保留。这时 $S$ 由分布支撑决定。

| 层级 | 要回答什么 | 已核验的结果及适用范围 |
| --- | --- | --- |
| L1 预测 | 真实下一步的原单位误差能否趋零？非零标签上的相对误差呢？ | 已有能量预算、指定衰减及常值轨道分类。扩张族已有孤立的共同成功参数，尚缺全部参数分类。 |
| L2 可见恢复 | $D_N=\lVert W_N-W_g\Pi_S\rVert_{\rm HS}$ 能否趋零，多快？ | 已有单频分类与界、有限多频充分界、指定扩张轨道上的可见误差下界。两频中，逐长度可选最坏系统的界与一条固定轨道的低谷要分别判定。 |
| L3 完整恢复 | 在所有特征方向上，读出是否趋近指定的 $W_g$？ | i.i.d. 单行重启时，读出几乎必然且均方趋近 $W_g\Pi_S$。完整恢复当且仅当 $\operatorname{ran}W_g^*\subseteq S$。单条确定轨道另须研究访问顺序。 |
| L4 率与复杂度 | 达到完整恢复的指定误差，需要多少个真实标签？ | 指定均匀偶维球已有真实均方包络，指定分布族有可核充分界。单位盘基准的实际均方首次不超过 $1/2$、$1/4$ 分别是第 4、8 步。后者对应均方根（RMS）容差 $1/2$。 |

四层的联系可以从误差分解看出。$\|W_g-W_N\|_{\rm HS}^2=D_N^2+\|W_g\Pi_{S^\perp}\|_{\rm HS}^2$。右侧第一项是已访问方向里算法还没学到的量，第二项是再多同支撑数据也看不到的量。预测只读当前的一个方向。转回原单位还要考虑特征范数的大小。早期恢复实验中，399 次更新后的自然下一步误差小于 $4.8\times10^{-11}$，冻结系数误差仍在 0.121–2.010 之间。这个例子解释了为何要单列 L2、L3。[恢复实验与历史总览](CKD_Research_Overview.md) · [L3/L4 成果及适用域](../research_materials/theory_work/exact_closure_2026-12-09/tasks/C_REUSABLE.md)

## 4. 层数能否跟上上下文长度？

前缀长 $T$ 时，末槽能看到 $N=T-1$ 个已揭晓标签。在线单遍算法每多见一个标签更新一次。同前缀迭代从零开始，做 $L$ 层计算，始终只用这 $T-1$ 个标签。令 $H$ 取 source 或 matched row(source) 的下三角权重矩阵，$D_H$ 为其对角部分，$y$ 堆叠各槽的真实标签。分析用的残差满足 $r^{(0)}=y$ 和 $r^{(\ell+1)}=(I-H)r^{(\ell)}+D_Hy$。实际预测只读严格过去的标签。

这里固定同一实际 $G$、同一前缀与标签、零初值和相同的因果读出；source 使用 $Q_{ts}=\mathbf1_{s\le t}K_{ts}/\kappa_s$，matched row 使用 $A_{ts}=Q_{ts}/\sum_{j\le t}Q_{tj}$，两支路共用含对角项的分母。在这些匹配条件下，两规则共享末槽固定点 $v_T^*=W_{T-1}\phi_T$，其中 $W_{T-1}$ 是同一前缀上的精确 source 在线读出。

因此有限层真实误差同时取决于 $v_T^{(L)}-v_T^*$（求解走了多远）和 $y_T-v_T^*$（历史本身够不够预测）。固定 $T$ 加深、固定 $L$ 拉长前缀、按 $L=L(T)$ 同时增长，各自要求不同的误差控制。source 在固定前缀上至迟 $T-1$ 层精确达到固定点。matched row 在已审的若干参数域有联合收敛，剩余非周期实际度量情形仍开放。B 线要找能保证指定物理读数的深度，也要说明哪些情形确实需要这么多层。[B 线的定理、反例与余域](../research_materials/theory_work/exact_closure_2026-12-09/tasks/B_REMAINING.md)

## 5. 与训练过的 Transformer 如何对照？

在特征、边界、分母及读出匹配时，显式设置的双头 Attention 可逐层实现 CKD。这给了一个能逐项计算的参照。训练线另外在四维 AR(2) 系统上完成两组数据、七种模型、每种五个种子的训练，共留存 70 份正式权重。后续实验冻结网络，并让网络与四步 CKD 接受相同的“换历史、换当前状态”干预。[原始实验与权重](../runs/route_a/README.md) · [复现材料](../research_materials/REPRODUCE_20261205.md)

两批各 32 个独立系统上，row(source) 对普通 raw Transformer **历史响应**的相对误差分别为 0.427、0.412，方向余弦为 0.909、0.914。第二批的当前输入响应误差为 0.654，交互误差为 2.166。改用 row(raw) 还使历史响应误差增加 25.1%。结论限于这些干预下的部分功能对应。网络内部是否采用同一算法仍开放。实验保留原参照后收尾。本轮精确理论沿用规定的更新和无噪标签。[普通模型分析](../research_materials/reviews/2026-12-05/CKD_Ordinary_Results_Analysis_2026-12-05.md) · [归一化收尾](../research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md)

要追溯原始论文、基础实验、构造和历轮诊断，可从[作者稿源码](../paper/)和[历史研究总览](CKD_Research_Overview.md)进入。12 月 7 日首轮复核中的勘误和结论范围汇集在[理论审查记录](../research_materials/reviews/2026-12-07/README.md)。

## 6. 当前交接与第一步

**51/62 计的是冻结原题的结构验收。** 通过项为 42 个 PROVED、3 个 CLASSIFIED、4 个 FIXED、2 个 INTEGRATED。分组为 R0 修正 5/5、A 15/17、B 10/16、C 21/21、I0 整编 0/3。每项数学结论的范围要查同版正文与两种独立审查。数值证书只覆盖它实际认证的量。论文采用另由作者审定。[冻结原题注册表](../research_materials/theory_work/exact_closure_2026-12-09/work/plan/04_QUESTION_REGISTER.json) · [逐题账本](../research_materials/theory_work/exact_closure_2026-12-09/work/outputs/CLOSURE_LEDGER.json)

| 开放原题 | 尚待回答或交付 |
| --- | --- |
| A3.4、A-L2.3 | 扩张族第十档剩余区间及无限高档。两频固定根式轨道的真实低包络、临界端点及其余冻结族的匹配。 |
| BP.2、BP.3 | 真实轨道上全长度、全层数的可计算物理界。一般非周期实际度量下，给定容差后所有足够晚前缀与足够深层的有效起点。 |
| B3.3-paths、B3.3-universal | 五类指定深度路径的成立与失败边界。matched row 剩余强小除数域上的联合全称结论或固定系统反例。 |
| B3.4、B3.6 | 真实末槽上必要的深度。同一系统、同一读数、同一路径下的上下界与物理谱边缘。 |
| I0.1、I0.2、I0.3 | 完成七卷规范稿逐题映射与终审，取得最终结果同步回执，完成干净解包复核、运行收尾与归档。 |

**新 agent 从[接续入口](../research_materials/theory_work/exact_closure_2026-12-09/00_START_HERE.md)开始。** 在其所在目录运行以下核验。

```bash
python3 -B tools/verify_handoff.py --phase intake
```

当前预期为 HANDOFF_VALID_RESEARCH_INCOMPLETE，退出码 2，11 项待办、零完整性错误。沿用现有账本。先补登记无直流四周期 source 子结果已有的同版逐式回执，两份审查都只接受所列子域。再复核 A 的第十档下端稿，以及 B 的放宽条带、较低谱阈值和短对数时间窗稿。C 的 21 项按原条件复用。整编时绑定 C2.6 的完整补充证明与 C1 的哈希勘误。[A 接手卡](../research_materials/theory_work/exact_closure_2026-12-09/tasks/A_REMAINING.md) · [B 接手卡](../research_materials/theory_work/exact_closure_2026-12-09/tasks/B_REMAINING.md) · [C 复用索引](../research_materials/theory_work/exact_closure_2026-12-09/tasks/C_REUSABLE.md) · [执行顺序与验收](../research_materials/theory_work/exact_closure_2026-12-09/03_REMAINING_PLAN.md)
