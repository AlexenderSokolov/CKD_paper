# R0.3 L1 与静态取等的规范替换

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。

固定真实实值 AR(2) 系统、相邻拼接 $z_t=(x_t,x_{t-1})$、实际 $G\succ0$ 和同一物理 $W_g=BG^{-1/2}\pi_1$。使用零初值、单位增益、先预测后揭晓的单轨 source 协议，每个 $t$ 只更新一次。记 $\kappa_t=\|\phi_t\|^2$、$\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$、$Q_N=P_1\cdots P_N$，并约定 $E_t=W_g-W_t$。

## 原单位和相对误差

一步更新给 $E_t=E_{t-1}P_t$，原单位 $r_t=E_{t-1}\phi_t$。两项 $E_{t-1}P_t$ 和 $E_{t-1}\nu_t\nu_t^*$ 在 HS 内积下正交，故对每个 $N\ge1$，
$$
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2 .
$$
若对全部 $t$ 有 $\kappa_t\le\kappa_{\max}$，则残差**序列** $(r_t)$ 平方可和，$\|r_t\|\to0$，平均平方误差至多 $\kappa_{\max}\|W_g\|_{\rm HS}^2/N$。平方可和一般不保证绝对和有限，亦不给末步的 $1/N$ 速率。抽象 Hilbert 例取正交单位特征 $e_t$ 与读出 $W_ge_t=1/t$，有平方可和的原单位残差 $1/t$，但 $\sum_t1/t$ 发散。这只隔离平方可和措辞中的推理责任。

设 $I_y=\{t:\|y_t\|>0\}$。若 $I_y$ 无界，相对一致性为
$$
\lim_{t\to\infty,\ t\in I_y}\frac{\|r_t\|}{\|y_t\|}=0 .
$$
即每个 $\varepsilon>0$ 都存在 $T_\varepsilon$，对所有 $t\in I_y$ 且 $t\ge T_\varepsilon$ 都有比值小于 $\varepsilon$。若 $I_y$ 有限，保留其中有限比值和零标签位置的绝对误差，相对渐近指标不适用。若另有 $\inf_{t\in I_y,\ t\ge t_0}\|y_t\|>0$，绝对趋零推出该相对结论。

## 可见误差及取等

令 $S$ 为整条无限轨道的特征闭张成。每个 $P_t$ 保持 $S$，并在 $S^\perp$ 上为恒等。$E_N=W_gQ_N$，因此
$$
\|E_N\|_{\rm HS}^2
 =\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
  +D_N^2,\qquad
D_N=\|W_N-W_g\Pi_S\|_{\rm HS}.
$$
对有限输出空间的正交基 $(e_j)$，有
$$
D_N^2=\sum_j\|(P_N\cdots P_1-\Pi_{S^\perp})W_g^*e_j\|^2 .
$$
右边有限非负和趋零，恰当于每项趋零，进而等价于 $P_N\cdots P_1h\to\Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 强成立。故完整 HS 极限取到静态缺口的充要条件就是该目标值域上的投影积极限。有限步取到则要求该处逐项等于零。

真实非正交示例取实标量 $A_1=0,A_2=1,x_0=-1,x_1=1,G=I_2$，$S$ 为两个相反状态的 Fock 特征张成。其单位化内积是 $c=e^{-4}\in(0,1)$。每个投影在二维 $S$ 上投到对应特征的垂线，两条垂线的夹角余弦绝对值同为 $c$。沿交替序列，两个投影合成在 $S$ 上的范数为 $c$，因此可见误差趋零并在极限取到静态缺口。

## REC-10 窗口接口

正文采用实有限维窗口，所有算子界作用在所声明的窗口子空间。复化时用共轭转置及 Hermitian 序。令 $U$ 的列为 $\nu_j$，$J$ 的列为 $P_1\cdots P_{j-1}\nu_j$，$\mathcal R=P_m\cdots P_1$。投影积望远镜给 $U=JH$，$H_{jj}=1$，$H_{ij}=\nu_i^*\nu_j$（$i<j$），其余为零。于是 $H+H^*=I+U^*U\succeq I$，由 $\operatorname{Re}\langle v,Hv\rangle\ge\|v\|^2/2$ 得最小奇异值至少 $1/2$。窗口能量分解给 $JJ^*=I-\mathcal R^*\mathcal R$，从而
$$
\Gamma=UU^*\succeq\tfrac14(I-\mathcal R^*\mathcal R).
$$
若 $\|\mathcal R\|\le1-\gamma$，$0<\gamma\le1$，则窗口 Gram **和**满足 $\Gamma\succeq(2\gamma-\gamma^2)I/4$。窗口平均再除以 $m$。全轨道窗口结论需要量词覆盖全部所用起点。有限秩窗口在无限维全空间上不能有正的统一 Gram 下界。

| 历史位置 | 规范入口 |
| --- | --- |
| 旧 L1 §1 第 55 行及 A0 E06 第 44 行 | 本文原单位误差的平方可和陈述 |
| A0 E06 第 48 行 | 本文全部非零标签位置的相对极限 |
| 旧 L1 §5、§9 与 A0 E05 | 本文有限步分解、目标相关强极限及真实交替两点例 |
| A0 E10 的 REC-10 | 本文窗口接口，实坐标使用转置，复坐标使用伴随 |

来源为 [旧 L1](../../inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md)、[A0](../../inputs/round2/results/A_L1_L2/A0_errata.md) 与 [A 审计](../../inputs/audit_round2/A_review.md)。新稿等待两位非作者复核。
