# A0 的独立逐式复核

**通过，E05、E06、E10 及真实扩张见证的替换表述可采用。** 核对者 @cobalt。受审作者为 Director，受审提交 **424b7df762e55f7fe5880046c9f0aa7c0d60421e**，Git blob **8125e9fe4852021bf3430adbb33af80f97dcf06c**，共享正文 SHA-256 **fdd8fd1e0b64e6cf0699be4bf33a6e9c40fc39f5c249153ae0b16542f6132547**。共享正文与所列 blob 字节一致。本次独立重推下列四项。本人曾审阅历史 REP-HS、撰写历史单频 C-L2-RATE，本次对单频结果只核 A0 的引用范围，历史证明采用其既有非作者审查。[受审 A0 规范稿](../A_L1_L2/A0_errata.md) · [单频原稿独立审查](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/reviews/C-L2-RATE-review-prism.md)

## E05 和 REC-07

**采用。** 在原 source 协议下，$E_N=W_gQ_N$，$Q_N=P_1\cdots P_N$。每个 $P_t$ 保持 $S$ 并在 $S^\perp$ 上恒等。故 $E_N\Pi_{S^\perp}=W_g\Pi_{S^\perp}$，而 $E_N\Pi_S=W_g\Pi_S-W_N$。由 HS 范数平方在这两个正交定义域上的可加性得到每个有限 $N$ 的分解。投影收缩使 $\Delta_N\downarrow\Delta$。对有限个输出基向量 $e_j$，余项恰为

$$
\Delta_N-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_j\|(Q_N^*-\Pi_{S^\perp})W_g^*e_j\|^2 .
$$

非负有限和趋零等价于每个被加项趋零。左侧的极限取等恰好等价于在 $\operatorname{ran}W_g^*$ 上的指定强收敛。$W_g=0$ 时有限和与静态缺口都为零。旧页面第 792 行的待补必要方向由这一步解决。

**二维反例通过。** 取 $P_1=\operatorname{diag}(0,1)$、$P_2=\tfrac12\begin{psmallmatrix}1&-1\\-1&1\end{psmallmatrix}$，初始伴随行为 $(0,1)^\top$。两步后得到 $(-1/2,1/2)^\top$。之后只用 $P_2$ 时，幂等性固定该行。两方向交替时，第 $2k$ 步为 $(-2^{-k},2^{-k})^\top$（$k\ge1$），第 $2k+1$ 步为 $(0,2^{-k})^\top$（$k\ge0$）。所以交替序列的 $\Delta$ 为零，有限投影积在每一步仍作用出非零目标残差。两种后续访问都有 $S=\mathbb R^2$ 和同一 $\Delta_2=1/2$，但极限不同。[原 L1 §5](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) · [旧 REC-07](../../inputs/source_snapshot/research_materials/theory/06_recovery.md) · [勘误 C.1](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)

## E06

**采用。** 由于 $\|EP_t\|_{\rm HS}^2=\|E\|_{\rm HS}^2-\|E\nu_t\|^2$，每步损失正是 $\|r_t\|^2/\kappa_t$。逐步求和得文中的有限预算。有界自核给 $\sum_t\|r_t\|^2\le C_{\rm pred}$，从而有绝对残差趋零和前缀平均平方误差 $C_{\rm pred}/N$。以 $\phi_t=t e_1$ 的无界自核精确例说明该条件的充分性限度。把方向改成 $\phi_t=t e_t$，取 $W_g e_t=1/t$，则 $\sum_t1/t^2<\infty$ 保证目标为 HS，而每个 $r_t=1$。给定 $N>1$，前 $N-1$ 次均读 $e_1$ 而最后一次读 $e_2$ 的例子给 $\|r_N\|^2=C_{\rm pred}=1$，所以预算本身无法推出统一的末步 $C_{\rm pred}/N$。取正交单位特征、$W_g e_t=2^{-t}$ 的例子则给出绝对误差趋零、相对误差恒为 1。三例的特征域均明确为抽象 Hilbert 空间。[原 L1 §§3、7](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) · [复核 §3](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md) · [勘误 C.2](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)

成稿可把「该和是平方可和」写为「残差序列平方可和」。例如在抽象特征域取 $\phi_t=e_t$、$W_g e_t=1/t$，有界自核下仍有 $\sum_t\|r_t\|=\sum_t1/t=\infty$。相对误差的极限建议直接标明沿全体非零标签位置 $t\to\infty$，这些位置须无界。这样可以排除只择一条有利子序列的读法。

## E10 的三个窗口命题

**REC-08 采用。** 固定同一窗口，记 $v_0=v$、$v_j=P_jv_{j-1}$、$d_j=\langle\nu_j,v_{j-1}\rangle$，取 $\|v\|=1$。投影能量恒等式给 $\sum_j|d_j|^2=\delta=1-\|\mathcal Rv\|^2$。由 $v=v_{j-1}+\sum_{i<j}d_i\nu_i$，有

$$
|\langle \nu_j,v\rangle|\le |d_j|+\sum_{i<j}|d_i|
\le(1+\sqrt{j-1})\sqrt\delta .
$$

平方求和给 $\mu\le v^\top\Gamma v\le c_m\delta$，与 A0 的 $c_m$ 和收缩常数相符。逐窗口的结论用同窗假设，应用于全轨道时才要求全部起点满足同一正下界。

**REC-10 采用。** 在实有限维窗口，设 $a_j=P_1\cdots P_{j-1}\nu_j$。望远镜等式 $I-P_1\cdots P_{j-1}=\sum_{i<j}a_i\nu_i^\top$ 给 $U=A_{\rm aux}T_{\rm aux}$。$T_{\rm aux}+T_{\rm aux}^\top=I_m+U^\top U$ 蕴含 $\|T_{\rm aux}x\|\ge\|x\|/2$。投影损失也等于 $\sum_j|\langle a_j,v\rangle|^2$，故 $A_{\rm aux}A_{\rm aux}^\top=I-\mathcal R^\top\mathcal R$。于是

$$
\Gamma=A_{\rm aux}T_{\rm aux}T_{\rm aux}^\top A_{\rm aux}^\top
\succeq\tfrac14(I-\mathcal R^\top\mathcal R)
\succeq\tfrac{2\gamma-\gamma^2}{4}I .
$$

换成窗口平均需除以 $m$，且窗长与收缩假设中的相同。成稿可在该段首句明写「实有限维窗口」。该段使用实转置记号，后续引入复 Fourier 坐标时须用共轭伴随核对应用。

**REC-09 两个存在见证均采用。** 整圈块长为 $8^k$，完整块的 Gram 和为 $(8^k/2)I_2$。在第 $k$ 块结束前，已完成块的贡献给长期平均最小特征值的 liminf 至少 $1/16$。指定 $E_0=e_2^\top$ 后，误差范数为相邻角增量的余弦乘积。角增量至多 $\pi/4$，平方和为 $4\pi^2/7$，而 $-\log\cos x\le x^2$ 在该区间成立，故误差范数至少 $e^{-4\pi^2/7}$。第二个例子从 $k=2$ 起，在 $e_1$ 和 $\nu_k=((k-1)/k,\sqrt{2k-1}/k)^\top$ 各驻留 $k$ 步。同向投影幂等，整块算子范数为 $|e_1^\top\nu_k|=(k-1)/k$，整块积至多 $1/K$。块内收缩使全序列误差趋零。固定窗长可落在全 $e_1$ 段，使窗 Gram 缺秩且窗积范数为 1。块端点的 $e_2$ 方向 Gram 和至多 $2K$，总步数为 $K(K+1)-2$，所以长期平均 Gram 的最小特征值沿这些端点趋零。这两条分别否定抽象域的充分性和必要性，从而支持替换稿的量词。[理论快照 §§6.5–6.8](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) · [复核 §8.1](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md)

## 真实扩张见证与 A1 接口

**采用。** 合法固定初值取 $(x_1,x_0)=(2,1)$，由 $x_{t+1}=3x_t-2x_{t-1}$ 得 $z_i=2^{i-1}(2,1)^\top$、$Y_i=4\cdot2^{i-1}$。在 $G=(2\log 2/5)I_2$ 下，$\|\phi_1\|=2$、$\|\phi_2\|=16$、$\langle\nu_2,\nu_1\rangle=1/2$，独立代入得 $d_1=2$、$d_2=-1/2$、$E_2\nu_1=1/4$。固定目标 $\|W_g\|_{\rm HS}^2=65/(2\log2)<65$，所以能量预算给 $\sum_i d_i^2<65$。尾部平方 Gram 的第一项为 $4^{-9}$，之后的比至多 $1/4$，和至多 $1/196608$。Cauchy–Schwarz 控制所有后续修正的总影响，且 $65\cdot2500<196608$，因此这一影响小于 $1/50$。测试单位向量 $\nu_1\in S$，即严格得到每个 $N\ge2$ 的可见 HS 下界 $1/4-1/50=23/100$。这给出一个真实系统和初态的失败，足以推翻全称可见收敛。稿件在该处准确限定了结论。

A1 接口中的指标为 $W_g\Pi_S$，固定单频率与守恒多频的定性结论各自保留原适用范围。A0 的签核覆盖 E05、E06、E10、真实扩张见证及接口的限定。两频有限样本主张须由 A1 给出本域证明。[真实扩张原稿 §§1–5](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/A-DIVERGENT.md) · [复核 §§4、8](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md)
