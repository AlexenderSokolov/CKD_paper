# 无噪 CKD 的预测、可见恢复与完整恢复：L1—L4

```mermaid
flowchart TD
  N0["固定目标与协议"]
  N1["L1 能量预算"]
  N2["静态覆盖和动态消去"]
  N3["L2 可见恢复"]
  N4["L3 重启完整恢复"]
  N5["L4 定量分布与速度"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
  N3 --> N4
  N4 --> N5
```


本章把在线 source 算法的四个目标放在同一套符号和协议下：L1 控制新标签揭晓前的预测残差；L2 恢复固定观察协议可见的部分；L3 恢复预先指定的全域物理表示；L4 给出达到该完整目标精度的标签数。结论既包含自然单轨上的正面定理，也保留静态覆盖和动态访问不足的反例。所有主张针对精确算术下的在线固定点算法；有限层和有限精度如何接到这些目标，由计算章节另行控制。

## R0. 对象、协议和统一符号

固定实二阶系统

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad
z_t=(x_t,x_{t-1})^\top\in\mathbb R^n,\quad n=2d,
$$
$$
B=[A_1\ A_2],\qquad
C=\begin{pmatrix}A_1&A_2\\I&0\end{pmatrix},\qquad y_t=Bz_t.
$$

实际核度量为 $G\succ0$，$R=G^{1/2}$，白化坐标为 $w=Rz$。对称 Fock 空间及其标准特征为

$$
\mathcal H=\bigoplus_{k\ge0}\operatorname{Sym}^k(\mathbb R^n),\qquad
\phi(z)=\bigoplus_{k\ge0}\frac{(Rz)^{\otimes k}}{\sqrt{k!}},
$$
$$
K_G(z,z')=e^{z^\top Gz'},\quad
\kappa(z)=\|\phi(z)\|^2=e^{\|Rz\|^2},\quad
\nu(z)=\frac{\phi(z)}{\sqrt{\kappa(z)}}.
$$

各阶使用完整 Hilbert 张量积诱导的内积。$\pi_1$ 读取一次块，$\iota_1=\pi_1^*$，$H_1=\iota_1\mathbb R^n$。指定物理目标固定为

$$
W_g=BR^{-1}\pi_1,\qquad W_g\phi(z)=Bz,\qquad
a_0=\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top).
\tag{R0.1}
$$

这里的 $W_g$ 是在所有状态对上实现同一物理函数的指定算子。只在访问集上给出相同值的其他核表示，不自动等于这个 $W_g$。

单位增益 source 更新按以下顺序进行：在标签揭晓前计算 $\widehat y_t=W_{t-1}\phi_t$，揭晓 $y_t$ 后计算并使用

$$
r_t=y_t-W_{t-1}\phi_t,\quad
W_t=W_{t-1}+\frac{r_t\phi_t^*}{\kappa_t},\quad
E_t=W_g-W_t,
\tag{R0.2}
$$
$$
P_t=I-\nu_t\nu_t^*,\qquad
E_t=E_{t-1}P_t,\qquad
E_N=W_g\mathcal P_N,\quad
\mathcal P_N=P_1\cdots P_N
\tag{R0.3}
$$

其中默认 $W_0=0$。伴随列误差的真实顺序是 $\mathcal P_N^*=P_N\cdots P_1$。本章的默认在线增益为 $\omega=1$；一般增益用 $\omega_t$，层步长 $\eta$ 不在本章承担在线增益的含义。

| 协议 | 固定可见空间 $S$ | 资源计数及应用 |
| --- | --- | --- |
| 自然单轨 | $S=\overline{\operatorname{span}}\{\phi(z_t):t\ge1\}$ | 同一初态持续演化；单遍时 $M=N$；L1、自然 L2 |
| i.i.d. 单行重启 | $S=\overline{\operatorname{span}}\operatorname{supp}\mathcal L(\nu(Z))$ | 每次独立准备同一系统的合法状态对，只揭晓一条真实标签，保留累计的 $W$；$M=N$；L3、L4 |
| 固定有限集重放 | $S_N=\operatorname{span}\{\phi_1,\ldots,\phi_N\}$ | $N$ 条标签固定，更新次数 $M$ 可增大；只直接保证恢复 $W_g\Pi_{S_N}$ |

$N$ 计新标签，$M$ 计在线更新，$T$ 计前缀末位置，$L$ 计计算层数，$p$ 计有效比特数。有限样本空间 $S_N$ 随样本增长；定义 L2 时的 $S$ 必须先按协议固定。后文的窗口长度写作 $m_{\rm w}$ 或 $m_\Lambda$，不占用更新次数 $M$。

## R1. L1：精确能量预算及其结论强度

### 定理 L1-E：source 能量恒等式

设 $\mathcal H$ 为实 Hilbert 空间，$\phi_t\ne0$，全部标签由同一个有限 HS 算子 $W_g$ 实现，即 $y_t=W_g\phi_t$。对 (R0.2) 的单位增益更新和任意 HS 初值 $W_0$，每个 $N\ge0$ 都有

$$
\boxed{
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
=\|E_0\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2.}
\tag{R1.1}
$$

因此 $\sum_t\|r_t\|^2/\kappa_t<\infty$，且归一化残差 $r_t/\sqrt{\kappa_t}\to0$。若另外有 $\kappa_t\le\kappa_{\max}<\infty$，则

$$
\sum_{t\ge1}\|r_t\|^2\le C_{\rm pred},\qquad
r_t\to0,\qquad
\frac1N\sum_{t=1}^N\|r_t\|^2\le\frac{C_{\rm pred}}N,
\quad C_{\rm pred}=\kappa_{\max}\|E_0\|_{\rm HS}^2.
\tag{R1.2}
$$

**证明。** $P_t$ 与 $\nu_t\nu_t^*$ 是互补正交投影，故
$$
E_{t-1}=E_{t-1}P_t+E_{t-1}\nu_t\nu_t^*.
$$
两项的 HS 内积为零：把第二项的定义域限制到 $\nu_t$ 后，第一项在该方向的作用为零。于是
$$
\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2
=\|E_{t-1}\nu_t\|^2
=\frac{\|E_{t-1}\phi_t\|^2}{\kappa_t}
=\frac{\|r_t\|^2}{\kappa_t}.
$$
求和即得 (R1.1)。加权非负部分和有界，故归一化残差平方可和。自核有界时，$\|r_t\|^2\le\kappa_{\max}\|r_t\|^2/\kappa_t$，再求和得到 (R1.2)。非负可和数列的通项趋零，完成证明。有限输出维度下，任意有界 $W_g:\mathcal H\to\mathbb R^d$ 自动为 HS，因为 $\|W_g\|_{\rm HS}^2=\sum_{j=1}^d\|W_g^*e_j\|^2$。[R-S01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) [R-S02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/baseline/L1_CANONICAL_ERRATUM.md)

这也是 source 仿射约束投影的能量式：更新是把 $W_{t-1}$ 正交投到 $\{W:W\phi_t=y_t\}$。由于 $r_t$ 使用更新前的 $W_{t-1}$，左端计量的是在线预测；它不等于同一前缀的批量最小二乘最小残差。

**一般增益的接口。** 若把更新改为 $W_t=W_{t-1}+\omega_t r_t\phi_t^*/\kappa_t$，直接展开得到
$$
\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2
=\omega_t(2-\omega_t)\frac{\|r_t\|^2}{\kappa_t}.
\tag{R1.3}
$$
$0\le\omega_t\le2$ 给非扩张；若 $c_\omega:=\inf_t\omega_t(2-\omega_t)>0$，则 (R1.2) 的常数可换成 $\kappa_{\max}\|E_0\|_{\rm HS}^2/c_\omega$。后文正交投影、精确最近方向拟合和对应 L2—L4 证明仍统一使用 $\omega=1$。

### R1.1 绝对、平均、末步和相对误差

(R1.2) 中的 $O(N^{-1})$ 是**前缀平均平方误差**。若已经另证 L2 包络 $D_N\le U_N$，则有逐末步接口
$$
\|r_t\|\le\sqrt{\kappa_t}\,D_{t-1}\le\sqrt{\kappa_t}\,U_{t-1}.
\tag{R1.4}
$$
它需要同时追踪特征尺度和可见恢复速度。

相对误差定义在 $I_y=\{t:\|y_t\|>0\}$ 上。当 $I_y$ 无界时，相对一致性指
$$
\lim_{t\to\infty,\ t\in I_y}\frac{\|r_t\|}{\|y_t\|}=0.
$$
若非零标签在足够大的位置统一远离零，绝对一致性推出相对一致性；一般则必须控制 $\sqrt{\kappa_t}U_{t-1}/\|y_t\|$。零标签位置使用绝对误差。$I_y$ 有限时没有这个相对渐近指标。[R-S02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/baseline/L1_CANONICAL_ERRATUM.md)

以下四个反例都是抽象 Hilbert 特征例，用来精确隔离结论之间的推理，不宣称它们本身都是二阶物理轨道。

| 不能省略的区别 | 精确反例 |
| --- | --- |
| 加权平方和有限不推出原单位残差趋零 | 在 $\ell^2$ 中取 $\phi_t=t e_t$、$W_ge_t=1/t$。目标为 HS，过去预测恒为零，故 $r_t=1$，但加权和为 $\sum_t t^{-2}$。 |
| 平均率不自动成为末步率 | 给定任意 $N>1$，令 $\phi_t=e_1$ 对 $t<N$，$\phi_N=e_2$，$W_ge_1=0,W_ge_2=1$。全部预算集中在第 $N$ 步：$\Vertr_N\Vert^2=C_{\rm pred}=1$。 |
| 平方可和不等于绝对可和 | 取 $\phi_t=e_t$、$W_ge_t=1/t$，则 $r_t=1/t$，平方和有限而绝对和发散。 |
| 绝对一致不推出相对一致 | 取 $\phi_t=e_t$、$W_ge_t=2^{-t}$，则 $r_t=y_t=2^{-t}$，所有相对误差等于 1。 |

### R1.2 指数核与仿射核的物理预算

指数核下，若 $\sup_t\|Rz_t\|\le s_{\max}$，从零初值有
$$
\sum_t\|r_t\|^2\le e^{s_{\max}^2}\operatorname{tr}(BG^{-1}B^\top).
\tag{R1.5}
$$
该条件对固定实际 $G$ 下的任何有界二阶轨迹成立。共享守恒几何的族统一常数及输入尺度归一化，沿用基础章节；改变输入尺度后必须为改变后的算法重新计算自核。

已有有限阶推广同样保留。为避免把滞后阶数误作有效比特数，用 $q_{\rm AR}$ 记递推阶数。若 $x_{t+1}=\sum_{j=1}^{q_{\rm AR}}A_jx_{t-j+1}$、拼接状态 $\zeta_t$ 满足 $\|\zeta_t\|\le s_{\rm AR}$，取仿射特征 $(1,\zeta_t)$ 和目标 $[0,A_1,\ldots,A_{q_{\rm AR}}]$，则
$$
\sum_t\|r_t\|^2\le(1+s_{\rm AR}^2)\sum_{j=1}^{q_{\rm AR}}\|A_j\|_F^2.
\tag{R1.6}
$$
仿射核在零状态仍有正自核；齐次线性特征在 $z_t=0$ 时须显式跳过该零方向。[R-S01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md)

## R2. L2 与 L3 的精确分界：静态覆盖和动态消去

### 定理 L2-D：正交分解与目标相关充要条件

固定一个观察协议的闭空间 $S$，使每个更新方向 $\nu_t\in S$。从 $W_0=0$ 开始，定义
$$
\Delta_{\rm stat}=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2,\qquad
D_N=\|W_N-W_g\Pi_S\|_{\rm HS}.
$$
则每个有限 $N$ 都有
$$
\boxed{\|W_g-W_N\|_{\rm HS}^2=\Delta_{\rm stat}+D_N^2.}
\tag{R2.1}
$$
$D_N$ 单调不增。以下三项等价：

1. $D_N\to0$，即 L2 可见恢复；
2. $W_N\to W_g\Pi_S$ 于 HS 范数；
3. 对每个 $h\in\operatorname{ran}W_g^*$，有
   $$
   P_N\cdots P_1h\longrightarrow\Pi_{S^\perp}h.
   \tag{R2.2}
   $$

在这些等价条件成立时，L3 完整恢复 $W_N\to W_g$ 的充要条件为
$$
\boxed{\operatorname{ran}W_g^*\subseteq S
\quad\Longleftrightarrow\quad W_g\Pi_{S^\perp}=0.}
\tag{R2.3}
$$

**证明。** 更新增量的定义域方向都在 $S$，所以 $W_N\Pi_{S^\perp}=0$。每个 $P_t$ 保持 $S$，在 $S^\perp$ 上恒等。因此
$$
E_N\Pi_{S^\perp}=W_g\Pi_{S^\perp},\qquad
E_N\Pi_S=W_g\Pi_S-W_N.
$$
两个定义域正交，HS 范数平方相加得到 (R2.1)。对输出正交基 $(e_j)_{j=1}^d$，
$$
D_N^2=\sum_{j=1}^d
\|(P_N\cdots P_1-\Pi_{S^\perp})W_g^*e_j\|^2.
\tag{R2.4}
$$
有限个非负项的和趋零当且仅当每一项趋零；有限线性组合恰覆盖 $\operatorname{ran}W_g^*$，得到 (R2.2)。可见向量每步被正交投影，故 $D_N$ 非增。最后，完整误差的极限由 (R2.1) 等于静态项，静态项为零恰等价于 (R2.3)。证毕。[R-S02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/baseline/L1_CANONICAL_ERRATUM.md) [R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

从零初始化得到的 $W_g\Pi_S$ 还是所有与全部研究标签相容的 HS 延拓中范数最小的一个：任一相容 $W$ 由连续性在 $S$ 上等于 $W_g$，所以
$$
\|W\|_{\rm HS}^2=\|W_g\Pi_S\|_{\rm HS}^2+\|W\Pi_{S^\perp}\|_{\rm HS}^2.
$$
“最小范数相容延拓”不等于预先指定的物理全域表示。反过来，单遍更新也不保证在有限 $N$ 时等于 $W_g\Pi_{S_N}$：新投影可以改变早期样本上的拟合。

对非零初值，同样的证明把初误差 $E_0=W_g-W_0$ 代替 $W_g$：不可见误差为 $E_0\Pi_{S^\perp}$。若可见部分消去，则极限为 $W_g\Pi_S+W_0\Pi_{S^\perp}$。

能量预算可进一步写成
$$
D_N^2=D_0^2-\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}.
\tag{R2.5}
$$
故可见恢复等价于在线累计归一化预测损失最终恰好用完可见初能量；仅有标签相容或特征闭张成条件仍不足以保证这一取等。

## R3. 有限维窗口、周期重放和线性核对照

### 引理 WIN：同一窗口的双向关系

取实或复有限维空间 $V$，窗口内单位方向 $\nu_1,\ldots,\nu_{m_{\rm w}}\in V$。记
$$
U=[\nu_1\ \cdots\ \nu_{m_{\rm w}}],\quad
\Gamma_{\rm w}=UU^*,\quad
\mathcal R_{\rm w}=P_{m_{\rm w}}\cdots P_1.
$$
则存在单位上三角矩阵 $J_{\rm w}$，满足
$$
(J_{\rm w})_{ij}=\langle\nu_j,\nu_i\rangle\quad(i<j),\qquad
J_{\rm w}+J_{\rm w}^*=I+U^*U\succeq I,
$$
以及
$$
\frac14(I-\mathcal R_{\rm w}^*\mathcal R_{\rm w})
\preceq\Gamma_{\rm w}
\preceq C_{\rm win}(I-\mathcal R_{\rm w}^*\mathcal R_{\rm w}),
\quad C_{\rm win}=\frac{m_{\rm w}(m_{\rm w}+1)}2.
\tag{R3.1}
$$
因此，对同一窗口，
$$
\Gamma_{\rm w}\succeq\mu I_V
\ \Longrightarrow\ 
\|\mathcal R_{\rm w}|_V\|\le\sqrt{1-\mu/C_{\rm win}},
\tag{R3.2}
$$
$$
\|\mathcal R_{\rm w}|_V\|\le q<1
\ \Longrightarrow\ 
\Gamma_{\rm w}|_V\succeq\frac{1-q^2}{4}I_V.
\tag{R3.3}
$$

**证明。** 设 $v_j=P_1\cdots P_{j-1}\nu_j$，$V_{\rm w}=[v_1\ \cdots\ v_{m_{\rm w}}]$。投影积望远镜展开给 $U=V_{\rm w}J_{\rm w}$。对窗口初始向量 $h$，第 $j$ 次损失为 $|v_j^*h|^2$，于是
$$
I-\mathcal R_{\rm w}^*\mathcal R_{\rm w}=V_{\rm w}V_{\rm w}^*,\qquad
\Gamma_{\rm w}=V_{\rm w}J_{\rm w}J_{\rm w}^*V_{\rm w}^*.
$$
由 $J_{\rm w}+J_{\rm w}^*\succeq I$，
$\|J_{\rm w}x\|\|x\|\ge\operatorname{Re}(x^*J_{\rm w}x)\ge\|x\|^2/2$，故最小奇异值至少 $1/2$。另一方面所有严格上三角元的模至多 1，所以 $\|J_{\rm w}\|^2\le\|J_{\rm w}\|_F^2\le C_{\rm win}$。代入即得 (R3.1)，再取谱界得到两个推论。证毕。[R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

该上三角矩阵是归一化因果 Gram 矩阵 $H_T=\operatorname{tril}(\Gamma_T)$ 的对应伴随窗口形式，不是新的物理伴随矩阵。$C$ 仍只表示系统的伴随矩阵。若报告窗口 **平均** $\Gamma_{\rm w}/m_{\rm w}$，(R3.3) 的常数必须再除以 $m_{\rm w}$。

全轨道几何率要求下界覆盖全部所使用的窗口起点。如果长度 $m_{\rm w}$ 的所有整块均有 $\Gamma_{\rm w}\succeq\mu I_V$，则
$$
D_N\le q^{\lfloor N/m_{\rm w}\rfloor}D_0,
\quad q=\sqrt{1-\mu/C_{\rm win}}<1.
\tag{R3.4}
$$
余下不足一个窗口的投影非扩张。若 $m_{\rm w}<\dim V$，窗口方向有非零公共正交补，Gram 不可能正定，投影积也不可能严格收缩；无限维完整 Fock 空间同样不能由有限秩窗口得到正的全空间 Gram 下界。

### R3.1 从头周期与有限集重放

若单位方向从第一步起以有限周期重复，其周期方向张成 $V$，则一个周期的投影积在 $V$ 上范数严格小于 1。否则由有限维紧性存在单位 $h$ 在整周期不损失长度；每一步的正交投影都必须不损失长度，于是 $h$ 与周期内全部方向正交，与 $h\in V$ 矛盾。因此 $W_M\to W_g\Pi_V$ 且有逐周期几何率。该结论也适用于固定 $N$ 条标签的循环重放，届时极限为 $W_g\Pi_{S_N}$，增长的是更新次数 $M$。[R-S04](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/06_recovery.md)

### 定理 LIN：共同尺度二阶族的线性特征恢复

取 $Q\in O(d)$、$|\tau|<1$、$a>0$，令
$$
A_1=a\tau(Q-I),\quad A_2=a^2Q,\quad
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\quad z_1\ne0.
$$
本小节只使用线性特征 $\phi_t=z_t$ 与物理目标 $B$。写 $R_\tau=G_\tau^{1/2}$、$D_a=\operatorname{diag}(aI,I)$、$F_a=D_aR_\tau^{-1}$。$C_1$ 在 $G_\tau$ 下等距，所以 $O=R_\tau C_1R_\tau^{-1}$ 正交，且
$$
C=aF_aOF_a^{-1},\qquad
z_t=a^{t-1}F_aO^{t-1}u,\quad u=F_a^{-1}z_1.
$$
设 $\mathcal V=\operatorname{span}\{O^ju:j\ge0\}$、$r=\dim\mathcal V$、$s=\|u\|$，并令
$$
\mathsf K_r=[u\ Ou\ \cdots\ O^{r-1}u],\quad
\sigma_r=\sigma_r(\mathsf K_r)>0,\quad
\mu=\frac{\sigma_r^2}{\kappa_2(F_a)^2s^2},\quad
q=\sqrt{1-\frac{\mu}{r(r+1)/2}}.
$$
则 $S=F_a\mathcal V$，每个长度 $r$ 的归一化方向窗口都在 $S$ 上具有 Gram 下界 $\mu I_S$，从而
$$
\|(W_N-B)\Pi_S\|_{\rm HS}\le q^{\lfloor N/r\rfloor}\|B\Pi_S\|_{\rm HS},
\tag{R3.5}
$$
$$
\|W_N-B\|_{\rm HS}^2\le\|B\Pi_{S^\perp}\|_{\rm HS}^2
+q^{2\lfloor N/r\rfloor}\|B\Pi_S\|_{\rm HS}^2.
\tag{R3.6}
$$

**证明。** 一旦 $O^ru$ 落入前 $r$ 个 Krylov 向量的张成，该空间便对 $O$ 不变；有限维且 $O$ 可逆，使 $O\mathcal V=\mathcal V$。因此首 $r$ 列已张满 $\mathcal V$，各后续窗口为 $O^{t-1}\mathsf K_r$，拥有相同正奇异值。逐点归一化消去 $a^{t-1}$。令 $f_-$、$f_+$ 为 $F_a|_{\mathcal V}$ 的极端奇异值；对 $v\in S$，
$$
\sum_{j=0}^{r-1}\left|\left\langle v,
\frac{F_aO^{t+j-1}u}{\|F_aO^{t+j-1}u\|}\right\rangle\right|^2
\ge\frac{\sigma_r^2f_-^2}{f_+^2s^2}\|v\|^2
\ge\mu\|v\|^2.
$$
这里限制映射伴随 $\Pi_{\mathcal V}F_a^*|_S$ 也有最小奇异值 $f_-$。引理 WIN 和静态分解给 (R3.5)–(R3.6)。条件数可检查地满足
$$
\kappa_2(F_a)\le\max(a,a^{-1})\sqrt{\frac{1+|\tau|}{1-|\tau|}}.
$$
常数仍依赖初态方向与系统；整体初态幅度在 $\sigma_r/s$ 中消去。证毕。[R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

对本族的**实际物理** $B$，完整恢复条件还能加强为
$$
B\Pi_{S^\perp}=0\iff S=\mathbb R^{2d}.
\tag{R3.7}
$$
为证明非平凡方向，若 $S^\perp\ne0$，则其复化对 $C^*$ 不变，可取非零特征向量 $(p,h)$，特征值 $\bar\lambda$，$|\lambda|=a$。第二块给 $A_2^*p=\bar\lambda h$，故 $p\ne0$、$\|h\|=a\|p\|$。假设 $B(p,h)=0$，便有 $A_1p=-a^4p/\bar\lambda$。$A_1=a\tau(Q-I)$ 正规，所以 $A_1^*p=-a^4p/\lambda$。第一块随后给 $h=(\bar\lambda+a^4/\lambda)p$，其范数等于 $(a+a^3)\|p\|$，矛盾。一般的无结构读出只有逐目标条件 (R2.3)，不能未经本段伴随结构论证就推出物理空间满覆盖。

若已知 $a,\tau$ 并在 $Q\in O(d)$ 中作结构批量辨识，则
$$
y_t+a\tau x_t=Q(a\tau x_t+a^2x_{t-1}).
$$
右侧输入张满 $\mathbb R^d$ 恰保证 $Q$ 唯一；未张满时可在其正交补反射，构造同历史的另一 $Q$。这是使用结构先验的辨识任务，与无结构线性 source 的更新目标不同。

即便每个实例都物理满覆盖，仍不能省去统一非退化参数。例取 $d=1,Q=1,\tau=0,a=1$、$z_1=(1,1+\epsilon)$、$\epsilon>0$，有固定 $B=(0,1)$。令 $D_\epsilon=2+2\epsilon+\epsilon^2$、$c_\epsilon=1-\epsilon^2/D_\epsilon$。两方向交替且张满 $\mathbb R^2$，但
$$
\|E_N\|=D_\epsilon^{-1/2}c_\epsilon^{N-1}\quad(N\ge1).
$$
对固定 $N$ 令 $\epsilon\downarrow0$，误差趋于 $1/\sqrt2$。因此整个满覆盖子族没有共同趋零的绝对包络。另两个保留的核对例是：$Q=-1,\tau=0,a=4/5,z_1=(1,0)$ 的线性 source 两步完整恢复；$Q=1,\tau=0,a=4/5,z_1=(4/5,1)$ 只有一维可见空间，静态平方缺口为 $4096/25625$。[R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

线性自然残差满足
$$
\|r_t\|\le a^{t-1}f_+s\,q^{\lfloor(t-1)/r\rfloor}\|B\Pi_S\|_{\rm HS}.
$$
所以 $0<a\le1$ 给绝对 L1；$a>1$ 时，归一化残差仍收敛，原单位绝对收敛可由 $aq^{1/r}<1$ 保证。

## R4. 自然守恒单轨：任意固定有限活动频数的 L2

### 定理 L2-C：守恒有限维轨道的可见恢复

固定实际二阶系统、初态、核度量 $G$。假设 $C$ 在实际轨道线性张成上对 $G$ 等距，即该空间内任意 $u,v$ 满足 $\langle Cu,GCv\rangle=\langle u,Gv\rangle$。使用指数核、零初值、单位增益、单轨单遍 source 更新，则
$$
\boxed{W_N\longrightarrow W_g\Pi_S\quad\text{于 HS 范数}.}
\tag{R4.1}
$$
因此 $D_N\to0$，且完整误差平方趋于 $\Delta_{\rm stat}$。该定性结论允许任意固定有限活动频数、共振、常值和实符号分量，不要求丢番图频距条件。

**证明及唯一外部函数分析接口。** 白化后，$C$ 在有限维轨道空间上成为正交变换；把它在该空间正交补上延拓为任意正交变换 $O$，则 $w_t=O^{t-1}w_1$。设 $s=\|w_1\|$。定义
$$
\mathcal U=\bigoplus_{k\ge0}\operatorname{Sym}^k O.
$$
每一阶都是有限维酉算子，且 $\nu_t=\mathcal U^{t-1}\nu_1$。复化后各阶的特征基合起来是可数特征基，故 $\nu_1$ 的谱测度是总质量为 1 的纯点测度。序列 $(\nu_t)$ 平稳，并按 $S$ 的定义在 $S$ 中线性稠密。

此处使用如下已发表定理：**线性稠密的平稳单位序列，若其谱测度相对于圆周 Lebesgue 测度奇异，则按给定顺序作 Kaczmarz 正交投影是有效的，即 $P_N\cdots P_1h\to0$ 对每个 $h\in S$ 成立。** 这是 Kwapień–Mycielski 的平稳序列定理；Herr–Weber 的 Theorem 1、Theorem 3 给出当前所用的奇异测度版本与解释。[R-EXT1](https://www.mdpi.com/2075-1680/6/2/7) 纯点测度满足奇异性，因此该定理适用。再逐个输出行应用 (R2.4)，得到 HS 收敛。若 $w_1=0$，实际轨道和标签全零，结论直接成立。证毕。[R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md) [R-S05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md)

这一证明完整核对了物理轨道到平稳纯点谱、访问乘序和 HS 范数的所有接口；没有在本章重新证明上述已发表的无限维 Kaczmarz 定理。自核恒为 $e^{s^2}$，所以 L1 绝对一致性也成立。极限算子在所有轨道点及其闭包上给出正确物理标签，但单壳的正静态缺口仍可阻止完整 $W_g$ 恢复。

### R4.1 真实有限多频谱像与共振合并

为把 (R4.1) 定量化，将实际白化轨道写成
$$
w_{t}=c+\sum_{i=1}^{m}r_i
\big(a_i\cos(2\pi(t-1)\alpha_i)+b_i\sin(2\pi(t-1)\alpha_i)\big).
\tag{R4.2}
$$
非零旋转平面彼此正交，$a_i,b_i$ 在各平面正交归一，$r_i>0$；$c$ 为静态分量。活跃的实 $-1$ 分量可另设 $\alpha_i=1/2,b_i=0$，其合成初向量为 $r_i a_i$；该坐标计入 $m$。零振幅删除，零频分量并入 $c$，实际初相位吸收到 $a_i,b_i$。记
$$
s^2=\|c\|^2+\sum_i r_i^2,\quad D_B=BR^{-1},\quad
p_k=\prod_{i=1}^m e^{-r_i^2}I_{|k_i|}(r_i^2),\quad
\zeta_k=e^{2\pi i k\cdot\alpha},\quad k\in\mathbb Z^m.
$$
这里 $p_k$ 是谱质量；带下标的 $p_k$ 不表示有效比特数 $p$。Bessel 级数由
$e^{(r_i^2/2)u}e^{(r_i^2/2)u^{-1}}$ 逐项相乘得到，故全部质量正且和为 1。归一化 Gram 等于
$$
\langle\nu_t,\nu_s\rangle=
\prod_i e^{-r_i^2+r_i^2\cos(2\pi(t-s)\alpha_i)}
=\sum_kp_k\zeta_k^{t-s}.
\tag{R4.3}
$$
静态分量在归一化 Gram 中抵消，仍可在物理标签中产生非零常值项。采用复内积对第一个变量线性的约定，使
$$
e^{-s^2/2}y_{t}=\sum_k v_k\zeta_k^{-(t-1)},\quad
v_0=e^{-s^2/2}D_Bc,\quad
v_{\pm e_i}=\frac12e^{-s^2/2}r_iD_B(a_i\pm ib_i),
\tag{R4.4}
$$
其余 $v_k$ 为零。符号坐标的两个半系数在阶二角色上合为同一系数。

定义精确关系格与商类
$$
\mathcal L_{\rm rel}=\{h\in\mathbb Z^m:h\cdot\alpha\in\mathbb Z\},\qquad
\mathfrak G=\mathbb Z^m/\mathcal L_{\rm rel}.
$$
同一类对应同一谱原子；应先合并**完整质量**与物理系数，再作截断：
$$
\bar p_\gamma=\sum_{[k]=\gamma}p_k,\qquad
\bar v_\gamma=\sum_{[k]=\gamma}v_k,\qquad
\mu_{\rm sp}=\sum_{\gamma\in\mathfrak G}\bar p_\gamma\delta_{\zeta_\gamma},\qquad
f(\zeta_\gamma)=\frac{\bar v_\gamma}{\bar p_\gamma}.
\tag{R4.5}
$$
合并系数允许相消；相消只删除目标支撑，不删除核谱中的正质量。非饱和关系格可能包含有限扭结，不能把它擅自换成饱和格。[R-S05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md) [R-S06](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_RESONANCE.md)

由 (R4.3)，把 $\nu_t$ 送到 $e_{t-1}(\zeta)=\zeta^{t-1}$ 保持 Gram。其像在 $L^2(\mu_{\rm sp})$ 稠密：对任一原子 $\xi$，Cesàro 平均
$$
\frac1J\sum_{j=0}^{J-1}\bar\xi^j\zeta^j
$$
逐原子趋于 $\mathbf1_{\{\xi\}}$，模至多 1，因此由支配收敛在 $L^2$ 中收敛。原子指示函数张成稠密。这给出 $S$ 复化与 $L^2(\mu_{\rm sp})$ 的等距满射。(R4.4) 识别其目标行像恰为 $f$，所以
$$
V^2:=\|W_g\Pi_S\|_{\rm HS}^2
=\sum_\gamma\frac{\|\bar v_\gamma\|^2}{\bar p_\gamma},\qquad
H_f:=\sum_\gamma\frac{\|\bar v_\gamma\|}{\bar p_\gamma}<\infty.
\tag{R4.6}
$$
目标只有有限谱支撑，故 $H_f$ 有限。

### 定理 L2-F：保留完整谱原子的全 $N$ 包络

取非空有限 $\Lambda\subset\mathfrak G$，包含全部合并物理目标支撑。定义
$$
P_\Lambda=\sum_{\gamma\in\Lambda}\bar p_\gamma,\quad
p_{*,\Lambda}=\min_{\gamma\in\Lambda}\bar p_\gamma,\quad
\tau_\Lambda=1-P_\Lambda.
$$
令 $\delta_\Lambda$ 为不同保留原子的最小模 1 相位距离；单原子时约定 $\delta_\Lambda=1/2$。给定可用界
$$
0<d_0\le\delta_\Lambda,\quad
0<p_-\le p_{*,\Lambda},\quad
0<P_-\le P_\Lambda,\quad
\tau_+\ge\tau_\Lambda,
$$
置 $b_\Lambda=\lceil2/d_0\rceil$、$m_\Lambda=2b_\Lambda-1$。对所有整数 $N\ge0$，
$$
\boxed{
D_N\le\min\left\{V,
\frac{V}{\sqrt{P_-}}
\exp\!\left[-\frac{p_-}{16m_\Lambda}
\left\lfloor\frac N{m_\Lambda}\right\rfloor\right]
+H_f(1+d_0^{-1})\sqrt{\tau_+}\right\}.}
\tag{R4.7}
$$

**证明。** 定义 Cauchy 变换及归一化变换
$$
\mathfrak C_{\mu_{\rm sp}}h(z)
=\int\frac{h(\zeta)}{1-z\bar\zeta}\,d\mu_{\rm sp}(\zeta),\qquad
\mathfrak V_{\mu_{\rm sp}}h
=\frac{\mathfrak C_{\mu_{\rm sp}}h}{\mathfrak C_{\mu_{\rm sp}}1},\quad |z|<1.
$$
Herr–Weber Theorem 1 与 Proposition 1 给出：奇异概率测度下，按 $e_0,e_1,\ldots$ 顺序的真实消元系数是 $\mathfrak V_{\mu_{\rm sp}}f$ 的 Taylor 系数；其平方和等于 $\|f\|_{L^2}^2$。因此令 $\operatorname{Tail}_N$ 保留次数至少 $N$ 的系数，有
$$
D_N=\|\operatorname{Tail}_N\mathfrak V_{\mu_{\rm sp}}f\|_{H^2}.
\tag{R4.8}
$$
实际有限前缀损失与无限系数总和相减，直接给出此式；$N$ 条标签对应从次数 $N$ 开始的尾。[R-EXT1](https://www.mdpi.com/2075-1680/6/2/7) [R-S07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md)

设 $\widehat\mu_\Lambda=\mu_{\rm sp}|_\Lambda/P_\Lambda$、$F_\Lambda=\mathfrak V_{\widehat\mu_\Lambda}f$。完整保留目标支撑使两个分子相同，分式相减得到精确恒等式
$$
\mathfrak V_{\mu_{\rm sp}}f-F_\Lambda
=-F_\Lambda\mathfrak V_{\mu_{\rm sp}}\mathbf1_{\Lambda^c}.
\tag{R4.9}
$$
右端第二因子的 $H^2$ 范数恰为 $\sqrt{\tau_\Lambda}$。令最小弦距为 $\rho_\Lambda\ge4d_0$，并设
$A(z)=\sum_{\gamma\in\Lambda}\bar p_\gamma/(1-z\bar\zeta_\gamma)$。因每个分母倒数实部大于 $1/2$，$|A(z)|\ge P_\Lambda/2$。若 $z$ 距某原子至少 $\rho_\Lambda/2$，该原子所占分式的模至多 $4/\rho_\Lambda$；若距离小于该数，则其他原子都至少相距 $\rho_\Lambda/2$，用“1 减其他分式之和”得到 $1+4/\rho_\Lambda$。于是
$$
\|F_\Lambda\|_\infty\le H_f(1+d_0^{-1}),\qquad
\|\mathfrak V_{\mu_{\rm sp}}f-F_\Lambda\|_{H^2}
\le H_f(1+d_0^{-1})\sqrt{\tau_+}.
\tag{R4.10}
$$
单原子时 $F_\Lambda$ 为常数，同一较松界仍成立。

有限模型的窗口下界只需两两频距。对 $s=0,\ldots,2b_\Lambda-2$ 取三角权重
$$
\vartheta_s=b_\Lambda^{-1}
\#\{(i,j):0\le i,j<b_\Lambda,\ i+j=s\}\in[0,1].
$$
其傅里叶变换是 $b_\Lambda^{-1}(\sum_{i<b_\Lambda}e^{2\pi iiv})^2$。任一窗口起点和任一有限模型向量 $u$，展开加权配对平方和后，对角系数为 $b_\Lambda$；每个非对角系数的模至多 $1/(4b_\Lambda\|v\|_{\mathbb R/\mathbb Z}^2)$。按每个原子左右两侧的距离排序，最小间隔为 $d_0$，故逆平方距离和至多 $4/d_0^2$。用 $2|ab|\le|a|^2+|b|^2$ 控制交叉项，得加权和至少
$$
\left(b_\Lambda-\frac1{b_\Lambda d_0^2}\right)
\sum_\gamma|a_\gamma|^2
\ge\frac{m_\Lambda}4\sum_\gamma|a_\gamma|^2,
$$
其中 $a_\gamma=(\bar p_\gamma/P_\Lambda)u(\zeta_\gamma)$ 乘一个模 1 起点相位。由于权重至多 1，未加权窗口和至少为
$$
\frac{m_\Lambda p_-}{4}\|u\|_{L^2(\widehat\mu_\Lambda)}^2.
\tag{R4.11}
$$

若该窗口真实投影造成平方损失 $\Delta$，第 $j$ 个原始方向与窗口初向量的配对模至多 $(1+\sqrt{j-1})\sqrt\Delta$：当前修正贡献至多 $\sqrt\Delta$，过去修正之和由 Cauchy–Schwarz 至多 $\sqrt{j-1}\sqrt\Delta$。对窗口求平方和至多 $2m_\Lambda^2\Delta$。结合 (R4.11)，得 $\Delta\ge p_-\|u\|^2/(8m_\Lambda)$，所以一个完整窗口的范数收缩因子至多 $e^{-p_-/(16m_\Lambda)}$。有限模型的初目标范数是 $V/\sqrt{P_\Lambda}$。将此收缩用于 $F_\Lambda$ 的 Hardy 系数尾，再加 (R4.10)，得到 (R4.7)。$D_N\le V$ 来自投影非扩张。证毕。[R-S05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md)

这里截断的是证明中的有限谱模型；实际 source 算法仍在原无限维特征空间中运行。将有限窗口 Gram 下界直接写在完整 Fock 空间上，会越过已证明的条件。

### R4.2 一般条件率与可认证充分标签数

如果对某个固定活动频数 $m\ge1$，已给出共同常数 $\varkappa>0$、$\sigma$，满足
$$
\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}
\ge\varkappa\|h\|_\infty^{-\sigma}
\quad(h\notin\mathcal L_{\rm rel}),
\tag{R4.12}
$$
并对潜在物理目标原子的质量有共同正下界，则完整原子质量阈值截取给
$$
\frac{D_N^2}{V^2}
=O\!\left[
\left(\frac{\log N}{\log\log N}\right)^{4\sigma+m-1}
\frac{\log N}{N}\right]\quad(V>0).
\tag{R4.13}
$$
$V=0$ 时误差恒为零。常数可依赖 $m$、活动振幅上界、$\varkappa,\sigma$ 和目标原子质量下界；要得到原单位族一致界，还须给共同的 $V$ 上界。该结果是充分上界，不声明最优指数或匹配下界。[R-S05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md)

其可检查的有限 $N$ 版本如下，保留原定理的依赖而避开专门算术支线。写 $s_i=r_i^2/2$，取共同有理 $s_{\rm f,+}\ge\max(1,\max_i s_i)$，令
$$
j_0=\lceil2s_{\rm f,+}\rceil,\qquad
C_{\rm box}=4m\,2^{\lceil2s_{\rm f,+}^2\rceil},
$$
并选最小整数 $J_N\ge j_0$，使
$$
C_{\rm box}\frac{s_{\rm f,+}^{J_N+1}}{(J_N+1)!}<\frac1N.
$$
由 Bessel 阶乘尾，格点盒外质量小于 $1/N$，且 $J_N=O(\log N/\log\log N)$。对盒内不同商类取
$$
\frac12\min\{1/2,\varkappa(2J_N)^{-\sigma}\}\le d_N
\le\min\{1/2,\varkappa(2J_N)^{-\sigma}\},
$$
$$
m_N=2\lceil2/d_N\rceil-1,\quad
\ell_N=\lceil\log_2N\rceil,\quad
u_N=\frac{32m_N^2\ell_N}{N},\quad
A_{J_N}=4(m-1)+(2J_N+1)^{m-1}(2j_0+3).
$$
令 $p_{\rm tar}>0$ 为潜在目标格点 $0,\pm e_i$ 的共同质量下界。满足 $2u_N\le p_{\rm tar}$ 及 $N\ge2m_N$ 时，通过“完整类质量大于 $u_N$ 则保留，或小于 $2u_N$ 则删除”的交错认证，保留全部目标类，并有
$$
\frac{D_N^2}{V^2}\le
\min\left\{1,
\frac{2}{p_{\rm tar}N^2}
+\frac{4(2m+1)}{p_{\rm tar}}
(1+d_N^{-1})^2A_{J_N}u_N\right\}.
\tag{R4.14}
$$
未满足两个生效条件时使用 $D_N\le V$。尾估计的关键是 Bessel 质量的相邻比在坐标外尾至多 $1/2$：把前 $m-1$ 个坐标限制在盒内后，最后一维每条线的低于阈值质量由有限中央段加几何尾控制，得到删除总质量 $\tau\le2A_{J_N}u_N$；同时 $H_f^2/V^2\le(2m+1)/p_{\rm tar}$。代入 (R4.7) 并平方即得 (R4.14)。$m_N=O(J_N^\sigma)$、$A_{J_N}=O(J_N^{m-1})$ 给 (R4.13)。该阈值尾计数的完整逐项证明保存在 [R-S05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md)；本章复核了其窗口、质量、维数与最终率之间的接口，未把历史专门频率分类重新列为主线要求。

对固定系统，有两条不同的充分整数接口。

* **有限谱包络。** 若选得有限 $\Lambda$ 使 (R4.7) 的尾项至多 $\varepsilon/2$，再取整数 $k_{\rm w}$ 满足
  $$
  k_{\rm w}\ge\frac{16m_\Lambda}{p_-}
  \max\left\{0,\log\frac{2V}{\varepsilon\sqrt{P_-}}\right\},
  \quad N=m_\Lambda k_{\rm w},
  $$
  即有 $D_N\le\varepsilon$。单靠“穷尽原子”未必保证尾项趋零；需要可认证耗尽列满足 $(1+\delta_\Lambda^{-1})^2\tau_\Lambda\to0$，或使用 (R4.12) 的条件路线。
* **真实能量证书。** 若实际系统与谱数据有任意精度外向包围，并有精确关系格基或成员判定接口，则可计算 $V^2$ 及每个有限前缀的认证区间。写 $b_t=y_t/\sqrt{\kappa_t}$、$d_t=r_t/\sqrt{\kappa_t}$、$g_{ts}=\langle\nu_s,\nu_t\rangle$，有
  $$
  d_t=b_t-\sum_{s<t}g_{ts}d_s,\qquad
  D_N^2=V^2-\sum_{t\le N}\|d_t\|^2.
  $$
  用初能量上端减累计损失下端给认证上界，并交错增加前缀和精度。定理 L2-C 保证任意正容差最终有某个上端严格达标；$D_N$ 单调性保证之后全部前缀也达标。此路线不额外要求全局小除数常数。[R-S08](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/checks/A_L2_effective_search_contract.md)

两条路线返回的是充分整数。把某个整数称为真实误差的首次达标，必须另有前一整数的严格下界。常值轨道的可见误差一次更新即为零；整个谱有限周期时，可保留全谱令尾项为零并直接用完整周期窗口，无须追求特殊周期的最优常数。

## R5. 必须保留的静态与动态失败机制

### R5.1 有限点、单壳与一次物理目标的正静态缺口

在统一白化坐标 $w=Rz$ 中，一次函数 $b^\top z$ 的表示向量为 $R^{-1}b\in H_1$。任一有限阶多项式都有有限 Fock 范数；不同次数正交。

若多项式 $q$ 在访问点上满足 $q(z)=0$ 且 $q(0)\ne0$，则 $f(z)=q(z)b^\top z$ 在全部访问点为零，因而其表示向量属于 $S^\perp$，同时
$$
\langle f,b^\top z\rangle_{\mathcal H}
=q(0)\|R^{-1}b\|^2\ne0\quad(b\ne0).
\tag{R5.1}
$$
因此非零一次向量不能属于 $S$，即 $S\cap H_1=\{0\}$。这不表示一次块与 $S$ 全部正交；通常它在 $S$ 和 $S^\perp$ 都有分量。

有限个非零观测点可取
$$
q(z)=\prod_{z_i\ne0}\left(1-\frac{z_i^\top z}{\|z_i\|^2}\right).
$$
该多项式的常数项为 1；额外的原点由 $b^\top z$ 因子自动消去。因此有限点集即使在物理状态空间中满秩，也不能完整覆盖非零指定一次核目标。全零轨迹只访问常数块。

对单个非零能量壳 $\|w\|=s>0$，取 $f_v(w)=(\|w\|^2-s^2)v^\top w$。其一次块为 $-s^2v$，三次块为 $\sqrt6\operatorname{Sym}(I\otimes v)$，其中
$$
\operatorname{Sym}(I\otimes v)_{ijk}
=\frac{\delta_{ij}v_k+\delta_{ik}v_j+\delta_{jk}v_i}{3}.
$$
逐项求和给 $\|\operatorname{Sym}(I\otimes v)\|^2=(n+2)\|v\|^2/3$，于是
$$
\|f_v\|_{\mathcal H}^2=[s^4+2(n+2)]\|v\|^2.
$$
$f_v\in S^\perp$ 与投影 Cauchy–Schwarz 给
$$
\boxed{\|\Pi_{S^\perp}v\|^2
\ge\frac{s^4}{s^4+2(n+2)}\|v\|^2.}
\tag{R5.2}
$$
逐输出行相加得到
$$
\Delta_{\rm stat}\ge
\frac{s^4}{s^4+2(n+2)}\,a_0>0\qquad(a_0>0).
\tag{R5.3}
$$
这是自然守恒轨道上 L2 与指定全域 L3 的一般分离，即使线性特征已物理满覆盖仍然如此。[R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

保留的显式核对例是 $d=1,Q=-1,\tau=0,a=1,z_1=e_1$，状态按 $e_1,e_2,-e_1,-e_2$ 循环。指数核 Gram 的标签向量 $(0,-1,0,1)^\top$ 对应特征值 $e-e^{-1}$，故可见目标平方范数为 $1/\sinh1$，而 $a_0=1$。完整静态平方缺口恰为
$$
1-\frac1{\sinh1}\approx0.149082,
$$
大于一般下界 $1/9$。同一物理历史的线性 source 则两步完整恢复。

**冻结同一历史后的真实物理查询。** 在该四相例中，冻结 $W_N$ 后只读新合法初态 $z^\pm=(0,\pm u)$，不把查询真值加入历史。极限插值器为 $K^{-1}Y=Y/(e-e^{-1})$，所以
$$
f_\infty(z^+)=-\frac{\sinh u}{\sinh1},\qquad
f_\infty(z^-)=\frac{\sinh u}{\sinh1}.
$$
查询真值分别为 $-u,+u$。令 $\mathscr D_N(u)=[f_N(z^+)-f_N(z^-)]/2$，则 $\mathscr D_\infty(u)=-\sinh u/\sinh1$。$\sinh u/u$ 严格递增，故内侧 $0<u<1$ 的有符号半差误差为正，外侧 $u>1$ 为负，$u=1$ 时为零。由每周期单位方向 Gram 的最小特征值 $(1-e^{-1})^2$ 及上三角 Frobenius 平方 $4+4e^{-2}+2e^{-4}$，可得收缩因子小于 $24/25$。两查询特征半差的范数平方为 $\sinh(u^2)$，因此全部 $N\ge0$ 满足
$$
|\mathscr D_N(u)-\mathscr D_\infty(u)|
\le\sqrt{\frac{\sinh(u^2)}{\sinh1}}(24/25)^{\lfloor N/4\rfloor}.
\tag{R5.3a}
$$
该例把 HS 静态缺口变成可以观测的离壳预测偏差。原 N1 同时保留有限前缀的外向区间证书、全部周期余段的严格偏差下界，以及早窗/晚窗重放与 OLS 对照；本章保留其解析读出和全 $N$ 界，没有新增数值扫描。[R-S17](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/next_work/2026-11-30/01_recovery_queries.md)

### R5.2 有限完整球壳的精确缺口

给定互异正半径 $r_1,\ldots,r_m$，令 $S_{\rm full}$ 为这些**完整球面**的 Fock 特征闭张成。定义径向 Gram 矩阵，使用与实际核度量 $G$ 不同的记号
$$
(\mathsf G_{\rm rad})_{ij}
=\sum_{k=0}^\infty\frac{(r_ir_j)^{2k}}{4^k k!(n/2+1)_k}.
\tag{R5.4}
$$
则对任何一次块目标 $W_g$，
$$
\boxed{\|W_g\Pi_{S_{\rm full}^\perp}\|_{\rm HS}^2
=\delta_m a_0,\qquad
\delta_m=1-\mathbf1^\top\mathsf G_{\rm rad}^{-1}\mathbf1>0.}
\tag{R5.5}
$$
如果只访问这些壳上的子集，$\delta_m a_0$ 是下界，不再自动是等式。

**证明。** 对一次函数 $h_b(w)=b\cdot w$，设
$p_k(w)=(b\cdot w)\|w\|^{2k}$。Fock 多项式内积中乘 $\|w\|^2$ 的伴随是 Laplacian，且
$$
\Delta p_k=4k(k+n/2)p_{k-1},\qquad
\|p_k\|^2=\|b\|^2d_k,\quad d_k=4^k k!(n/2+1)_k.
$$
令 $\sigma$ 为单位球面的归一化面积测度，构造
$$
\psi_{i,b}=\frac n{r_i}\int(b\cdot u)\phi(R^{-1}r_i u)\,d\sigma(u).
$$
球面矩展开给出其再生函数
$$
\psi_{i,b}(w)=(b\cdot w)\sum_{k\ge0}\frac{r_i^{2k}\|w\|^{2k}}{d_k}.
$$
所以 $\langle\psi_{i,b},h_b\rangle=\|b\|^2$，且
$\langle\psi_{i,b},\psi_{j,b}\rangle=\|b\|^2(\mathsf G_{\rm rad})_{ij}$。半径互异使前 $m$ 个幂次构成 Vandermonde，故该矩阵严格正定。

还需证明有限 Gram 的投影就是完整球面投影。令 $\mathcal V_b=\overline{\operatorname{span}}\{p_k:k\ge0\}$。再生性质给
$$
\Pi_{\mathcal V_b}\phi(R^{-1}r_i u)
=\frac{r_i(b\cdot u)}{\|b\|^2}\psi_{i,b}.
$$
积分是球面特征有限和的范数极限，故 $\psi_{i,b}\in S_{\rm full}\cap\mathcal V_b$。因此把 $h_b$ 投到 $\operatorname{span}\{\psi_{i,b}\}$ 后的余项与每个球面特征正交，正是 $S_{\rm full}^\perp$ 分量。有限维投影公式给 (R5.5)。最后，$(b\cdot w)\prod_i(\|w\|^2-r_i^2)$ 在所有壳上为零且一次项非零，按 (R5.1) 得 $\delta_m>0$。证毕。[R-S09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md)

### R5.3 无限壳已有结果的保留范围

无限多壳本身不等于目标覆盖。已有径向 Fock 范数公式为
$$
\|(b\cdot w)F(\|w\|^2)\|_{\mathcal H}^2
=\|b\|^2\sum_{k\ge0}|a_k|^2\,4^kk!(n/2+1)_k,
\quad F(s)=\sum_{k\ge0}a_ks^k.
\tag{R5.6}
$$
历史结果按下表保留，不再作为论文一般主线的待解门槛。

| 壳设计 | 已有静态结论 | 必须保留的范围 |
| --- | --- | --- |
| $r_j=j_{n/2,j}/\sqrt a$，其中 $j_{n/2,j}$ 为 Bessel $J_{n/2}$ 正零点，$a>0$ | 非零一次目标正缺口 | 见证 $F_a(s)=\sum_{k\ge0}(-as/4)^k/[k!(n/2+1)_k]$ 有有限范数且 $F_a(0)=1$；完整球面及其子集均失败。 |
| $r_j^2=j/\rho$，$0<\rho<1/(2\pi)$ | 非零一次目标正缺口 | $F(s)=\sin(\pi\rho s)/(\pi\rho s)$ 的径向范数有限；旧稿一处缺口方向已由 C0 更正。 |
| 精确临界 $r_j^2=2\pi j$，$j\ge1$ | 非零一次目标正缺口 | 取整数 $J>n/4$，以 $F_J(s)=\frac{\sin(s/2)}{s/2}\prod_{j=1}^J(1+s/(2\pi j))^{-1}$ 消去有限个负零点，保留正壳零点。Cauchy 与 Stirling 给范数项 $O(k^{n/2-2J-1})$，故可和；该上界不判定 $J=n/4$。 |
| $r_j^2=j/\rho$，$\rho>1/(2\pi)$，每壳含全部正负坐标轴点 | $H_1\subseteq S_{\rm axes}$，指定一次目标没有静态缺口 | 仍可遗漏高阶方向，如 $w_1w_2$。完整球面不是覆盖一次块的必要条件。 |
| 同一严格超临界半径，覆盖完整球面 | $S_{\rm full}=\mathcal H$ | 沿所有直线分解整函数的奇偶部分，缩放后的指数型严格小于 $\pi$，Carlson 唯一性推出恒零。 |

表中“完整 Fock 覆盖”仅指严格超临界无限半径序列上全部完整球面的并集；它不适用于单一完整球面或任意有限个完整球面。单壳与有限壳的正缺口已由 (R5.3) 与 (R5.5) 明确给出。上述表格的完整证据在旧快照 §6.13、规范 C0 §4 及其独立审稿中保留。[R-S09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) [R-S10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) [R-S11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/audit_round2/C_review.md) 本章复核了径向规范、有限壳证明、临界系数可和性以及“坐标轴一次块覆盖/完整球面全空间覆盖”的不同量词；未重做 Carlson 定理本身或一般不规则半径的分类。静态覆盖仍须结合动态定理：确定顺序访问要另外控制投影积，i.i.d. 单行重启则可用下一节。

### R5.4 真实满秩 AR(2) 上的动态失败

取标量系统
$$
x_0=3/10,\quad x_1=1,\quad
x_{t+1}=(1+\rho)x_t-\rho x_{t-1},\quad0<\rho<1,
$$
使用线性特征 $z_t$ 与目标 $B=(1+\rho,-\rho)$。闭式为
$$
x_t=c-b\rho^t,\quad
c=\frac{1-3\rho/10}{1-\rho},\quad b=\frac7{10(1-\rho)}.
$$
前两个输入的行列式为 $7/10-21\rho/100>0$，所以 $S=\mathbb R^2$，同历史的无噪线性 OLS 从两条标签起已唯一识别 $B$。但单遍 source 仍不恢复。

写 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，并令
$$
\theta_t=\arctan\frac{x_t-x_{t-1}}{x_t+x_{t-1}},\quad
\nu_t=\cos\theta_t\,v+\sin\theta_t\,w,\quad
\xi_t=-\sin\theta_t\,v+\cos\theta_t\,w.
$$
直接代入闭式可知 $\theta_t\downarrow0$、$\theta_1=\arctan(7/13)<\pi/2$。真实初误差为 $E_0=B$，首步满足 $B\xi_1=(3+13\rho)/\sqrt{109}>0$。因为 $P_t=\xi_t\xi_t^\top$，有每个前缀的精确式
$$
E_N=\frac{3+13\rho}{\sqrt{109}}
\prod_{t=1}^{N-1}\cos(\theta_t-\theta_{t+1})\,\xi_N^\top.
\tag{R5.7}
$$
正角增量之和不超过 $\theta_1$，反复用 $\cos(A+B)\le\cos A\cos B$，得乘积极限至少 $\cos\theta_1>0$。因此
$$
E_N\longrightarrow\lambda w^\top,\qquad
\lambda\ge\frac{3+13\rho}{\sqrt{109}}\cos\theta_1>0.
\tag{R5.8}
$$
静态缺口为零，失败全部来自可见空间内未消去的误差。自然后续状态趋于 $c(1,1)^\top$，故 $r_t\to0$，而冻结早期查询满足 $E_Nz_1\to7\lambda/(10\sqrt2)>0$。原锚点 $\rho=1/5$ 的有理证书给 $\lambda\approx0.487148824464937867947365430250639933$；该数值证书在原 T4 及校验脚本中保存，本章没有重跑该脚本。[R-S03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md) [R-S04](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/06_recovery.md)

### R5.5 指数核的有限平方路径变化障碍及阻尼对照

对指数核，归一化方向的内积恰为
$$
\langle\nu_t,\nu_{t-1}\rangle
=e^{-\|w_t-w_{t-1}\|^2/2}.
$$
单位增益给 $E_{t-1}\nu_{t-1}=0$。将 $\nu_t=c_t\nu_{t-1}+q_t$、$q_t\perp\nu_{t-1}$ 分解，$\|q_t\|^2=1-c_t^2$，便有
$$
\|E_t\Pi_S\|_{\rm HS}^2
\ge c_t^2\|E_{t-1}\Pi_S\|_{\rm HS}^2.
$$
相乘得到
$$
\boxed{D_N\ge D_1
\exp\!\left[-\frac12\sum_{t=2}^N\|w_t-w_{t-1}\|^2\right].}
\tag{R5.9}
$$
所以平方路径变化可和且 $D_1>0$ 时，L2 失败。$r_2\ne0$ 是保证 $D_1>0$ 的便捷充分条件；漏掉初始可见误差条件会把首步已拟合完的例子误判为失败。

若 $w_t\to0$ 且至少一个真实线性标签非零，则必有 $D_1>0$。否则首步算子已在整个轨道正确，迫使
$$
D_Bw_t=D_Bw_1e^{w_1\cdot w_t-\|w_1\|^2}.
$$
令 $t\to\infty$ 得 $D_Bw_1=0$，继而全部标签为零，矛盾。有限维 Schur 稳定系统的状态指数衰减，平方路径变化有限。因此，其具有非零输出的自然轨道，在这里固定的指数特征与单遍单位增益算法下有动态 L2 障碍。这不判定它的静态缺口，也不自动给相对 L1 平台。[R-S09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md)

最清楚的零静态缺口反例是
$$
x_{t+1}=-a^2x_{t-1},\quad0<a<1,\quad x_0=0,x_1=s>0,\quad G=I_2.
$$
令 $r_k=(-a^2)^ks$，则 $z_{2k+1}=(r_k,0)$、$z_{2k+2}=(0,r_k)$。因为 $\phi(z_t)\to\phi(0)$，且
$$
\left\|\frac{\phi(re_i)-\phi(0)}r-\iota_1e_i\right\|^2
=\frac{e^{r^2}-1-r^2}{r^2}\to0,
$$
两条轴的差商证明 $H_1\subset S$，所以 $\Delta_{\rm stat}=0$。首标签为零，$W_1=0$，$D_1=\|W_g\|=a^2$。又
$$
\sum_{t\ge2}\|z_t-z_{t-1}\|^2
=\frac{s^2(3+a^4)}{1-a^4},
$$
于是所有 $N\ge1$ 都有
$$
\|E_N\|_{\rm HS}\ge a^2
\exp\!\left[-\frac{s^2(3+a^4)}{2(1-a^4)}\right]>0.
\tag{R5.10}
$$
自核不超过 $e^{s^2}$，所以 L1 绝对残差平方可和；同一历史的线性 source 在第二次更新就得到 $B=(0,-a^2)$。它明确区分了物理信息、核表示和访问动态。[R-S09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md)

### R5.6 平均激励既不充分，也非必要

令抽象二维单位方向组成 Gram 前缀和 $G_N^{\rm av}=\sum_{t\le N}\nu_t\nu_t^*$。一致窗口下界推出 $\liminf_N\lambda_{\min}(G_N^{\rm av}/N)>0$，但反向不成立，且恢复不要求这两种条件。

第一反例在第 $k$ 块使用 $8^k$ 个等角方向走完一圈。每完整块 Gram 恰为 $8^k I_2/2$，所以任意前缀的平均最小特征值的下极限至少 $1/16$。任意固定长窗口在足够晚的块内只跨越趋零小弧，窗口下界退化。取 $E_0=e_2^\top$、首方向 $e_1$，二维投影公式给误差长度为相邻余弦乘积；连续角增量平方和为 $4\pi^2/7$，且增量至多 $\pi/4$。由 $-\log\cos x\le x^2$，全部前缀有 $\|E_N\|\ge e^{-4\pi^2/7}>0$。因此长期平均 Gram 正定仍不保证单遍恢复。

第二反例在第 $k\ge2$ 块先重复 $k$ 次 $e_1$，再重复 $k$ 次
$$
u_k=((k-1)/k,\sqrt{2k-1}/k)^\top.
$$
任意固定窗口可落在足够长的单方向驻留段，所以一致窗口条件失败。每块投影积范数为 $(k-1)/k$，到第 $K$ 块末误差至多 $\|E_0\|/K$，块内非扩张给完整序列恢复。与此同时，$e_2$ 方向累计 Gram 至多 $2K$，而总样本数为 $K(K+1)-2$，平均 Gram 下界也失败。两者都是抽象可实现特征问题，标签可由固定线性目标产生；不把它们冒充特定 AR(2) 轨道。[R-S04](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/06_recovery.md)

### R5.7 真实扩张轨道的全前缀可见误差下界

还须保留与阻尼例不同的真实扩张见证。固定
$$
x_{t+1}=3x_t-2x_{t-1},\quad z_1=(2,1),\quad
G=(2\log2/5)I_2,\quad B=(3,-2).
$$
实际状态满足 $z_i=2^{i-1}z_1$，归一化 Gram 因而满足
$\langle\nu_i,\nu_1\rangle=2^{-(2^{i-1}-1)^2}$。写 $d_i=E_{i-1}\nu_i$，前两步精确为 $d_1=2,d_2=-1/2,E_2\nu_1=1/4$。L1 加权预算给
$$
\sum_i d_i^2\le a_0=\frac{65}{2\log2}<65,
\qquad
\sum_{i\ge3}|\langle\nu_i,\nu_1\rangle|^2
\le\frac{4^{-9}}{1-1/4}=\frac1{196608}.
$$
Cauchy–Schwarz 将所有后续修正作用于 $\nu_1$ 的绝对和控制在 $\sqrt{65/196608}<1/50$。由于 $\nu_1\in S$，每个 $N\ge2$ 都有
$$
D_N\ge|E_N\nu_1|>\frac14-\frac1{50}=\frac{23}{100}.
\tag{R5.11}
$$
这否定“所有真实二阶系统的自然单轨都可见恢复”的普遍断言。它不说明所有非守恒轨道都失败，不证明守恒是恢复的必要条件，也不对这个扩张例的原单位末步 L1 残差作未证的渐近断言。[R-S18](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/A_L1_L2/A0_errata.md)

## R6. L3：i.i.d. 单行重启的目标覆盖充要定理

### 定理 L3-R：几乎必然与均方完整恢复

固定同一 $B,G$，每次独立同分布抽取一个合法初始状态对 $Z_i$，先预测，再揭晓一条真实标签 $Y_i=BZ_i$，并保持此前已学到的 $W$。设 $\mu$ 为任意固定 Borel 重启分布，
$$
S=\overline{\operatorname{span}}\operatorname{supp}\mathcal L(\nu(Z)).
$$
使用零初值、单位增益 source 更新，则
$$
\boxed{W_N\longrightarrow W_g\Pi_S
\quad\text{几乎必然，且}\quad
\mathbb E\|W_N-W_g\Pi_S\|_{\rm HS}^2\to0.}
\tag{R6.1}
$$
完整恢复的充要条件是 $\operatorname{ran}W_g^*\subseteq S$。即使条件不成立，也有
$$
\|W_N-W_g\|_{\rm HS}^2\to\Delta_{\rm stat}\quad\text{几乎必然},\qquad
\mathbb E\|W_N-W_g\|_{\rm HS}^2\to\Delta_{\rm stat}.
\tag{R6.2}
$$
若状态分布支撑含非空实开集，则 $S=\mathcal H$，因而完整恢复所有指定有限 HS 目标，特别是 (R0.1) 的物理目标。[R-S10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) [R-S11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/audit_round2/C_review.md)

**自足随机投影证明。** $S$ 可分，方向分布在其支撑上有全质量。故几乎必然全部方向都在 $S$。先把所有算子限制到 $S$，令
$$
T_N=P_N\cdots P_1,\qquad A_N=\mathbb E[T_N^*T_N].
$$
逐路径的 $T_{N+1}^*T_{N+1}\preceq T_N^*T_N$ 给
$0\preceq A_{N+1}\preceq A_N\preceq I$，所以正算子单调列有强极限 $A$。利用最早一项与其后 i.i.d. 方向的独立性，还可写成
$$
A_{N+1}=\mathbb E[P A_NP].
$$
对任意固定向量，有界收敛允许把强极限送入期望，得到 $A=\mathbb E[PAP]$。记
$$
\mathcal C_\nu=\mathbb E[\nu\nu^*].
$$
展开该固定点等式：
$$
\mathcal C_\nu A+A\mathcal C_\nu
=\mathbb E[\langle\nu,A\nu\rangle\nu\nu^*].
\tag{R6.3}
$$
$\mathcal C_\nu$ 正、迹为 1，$A$ 有界，故等式两边均迹类，右侧的迹范数也可积。取迹得
$2\operatorname{tr}(\mathcal C_\nu A)=\operatorname{tr}(\mathcal C_\nu A)$，于是
$$
0=\mathbb E\|A^{1/2}\nu\|^2.
$$
连续性使 $A^{1/2}$ 在方向支撑上为零，其线性张成在 $S$ 中稠密，故 $A=0$。对固定 $h\in S$，$\|T_Nh\|^2$ 逐步不增，且期望 $\langle h,A_Nh\rangle\to0$，所以几乎必然趋零。对 $S$ 的可数稠密集取概率一事件的交，再用 $\|T_N\|\le1$ 延拓，得到同一个概率一事件上对所有 $h\in S$ 的强收敛。该事件只由固定方向分布和随机序列决定，可以与读出 $B$ 无关。

在 $S^\perp$ 上每个 $P_i$ 恒等。对 $\Pi_SW_g^*e_j$ 逐输出行应用上述共同事件，由有限输出维数得到 (R6.1) 的几乎必然 HS 收敛。动态误差平方不超过确定常数 $\|W_g\Pi_S\|_{\rm HS}^2$，支配收敛给均方收敛。正交分解 (R2.1) 立即给 (R6.2) 及完整目标的充要条件。该证明不假设 $\mathcal C_\nu$ 有正谱隙。

**开集覆盖证明。** 若 $h\perp S$，函数 $z\mapsto\langle h,\nu(z)\rangle$ 连续且在分布支撑上为零。去掉正的归一化因子后，
$$
F_h(w)=\sum_{k\ge0}\frac{\langle h_k,w^{\otimes k}\rangle}{\sqrt{k!}}
$$
在白化后的非空实开集上为零。复化级数在每个紧集上绝对一致收敛：对 $\|w\|\le r$，绝对和至多 $\|h\|e^{r^2/2}$，尾和把 $\|h\|$ 换成 $\|h_{>m}\|$。因此它实解析，恒等定理使其在 $\mathbb R^n$ 上恒零。沿直线 $w=tu$ 比较 Taylor 系数，再用对称张量极化，得到所有 $h_k=0$。故 $S=\mathcal H$。证毕。

本节允许一般有限实矩阵 $A_1,A_2$，不要求稳定、守恒或特定频率。关键是每次重启的一条真实转移独立；一次重启后连续取多条相关标签，或仅遍历而非独立的访问，不在本定理范围内。跨不同 $B$ 的标签不能共同套用同一个 $W_g$。

### R6.1 开集支撑本身不提供分布一致速度

固定 $B\ne0,G$，在白化坐标取
$$
\mu_\vartheta=(1-\vartheta)\delta_0+
\vartheta\operatorname{Unif}(\mathbb B_n(0,s_0)),\quad0<\vartheta<1.
$$
前 $N$ 次全从原点分量抽样的事件概率为 $(1-\vartheta)^N$，该事件上标签全零且 $W_N=0$。于是
$$
(1-\vartheta)^Na_0\le\mathbb E\|E_N\|_{\rm HS}^2\le a_0,
\quad
\sup_{0<\vartheta<1}\mathbb E\|E_N\|_{\rm HS}^2=a_0.
\tag{R6.4}
$$
每个固定 $\vartheta>0$ 都完整覆盖且最终恢复；整个族却没有共同趋零的均方包络。L4 必须增加定量分布和目标条件。[R-S10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)

## R7. L4 的真实双侧二阶矩与一般低谱定理

### R7.1 一阶均值和完整均方误差是两个对象

仍取固定 i.i.d. 单行重启协议、$W_0=0$、$\omega=1$。定义
$$
\mathcal C_\nu=\mathbb E[\nu\nu^*],\qquad
\Xi_N=\mathbb E[E_N^*E_N],\qquad
a_N=\operatorname{tr}\Xi_N=\mathbb E\|E_N\|_{\rm HS}^2,
$$
$$
\mathcal T(X)=\mathbb E[PXP],\qquad P=I-\nu\nu^*.
\tag{R7.1}
$$
下一样本与当前误差独立，故真实二阶矩严格满足
$$
\boxed{\Xi_{N+1}=\mathcal T(\Xi_N),\qquad
a_N-a_{N+1}=d_N:=\operatorname{tr}(\mathcal C_\nu\Xi_N).}
\tag{R7.2}
$$
展开双侧转移为
$$
\mathcal T(X)=X-\mathcal C_\nu X-X\mathcal C_\nu
+\mathbb E[\langle\nu,X\nu\rangle\nu\nu^*].
\tag{R7.3}
$$
最后一项是实际四阶方向项，通常不能用 $\mathcal C_\nu X\mathcal C_\nu$ 替代。

另一方面，只有一阶均值满足
$$
\mathbb E[E_N^*]=(I-\mathcal C_\nu)^NW_g^*.
\tag{R7.4}
$$
它通过 Jensen 给 $a_N\ge\|(I-\mathcal C_\nu)^NW_g^*\|_{\rm HS}^2$，是均方误差的下界接口。用它冒充 $a_N$ 的上界或确切递推，会丢失随机波动。[R-S12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md)

迹运算的合法性来自路径上的 $\|E_N\|_{\rm HS}^2\le a_0$：随机 $E_N^*E_N$ 是正迹类，且迹范数由可积常数支配。$P^2=P$ 使
$\operatorname{tr}(PXP)=\operatorname{tr}X-\langle\nu,X\nu\rangle$，对正 $X$ 积分即得 (R7.2)。

### 定理 L4-S：样本与目标负矩条件给全 $N$ 率

设 $\operatorname{ran}W_g^*\subseteq S$，并把 $\mathcal C_\nu$ 限制到固定方向支撑闭张成 $S$。它在 $S$ 上无零空间。固定 $0<\gamma<1$，假设存在有限常数 $K_\gamma,J_\gamma\ge1$，满足
$$
\sup_{\nu\in\operatorname{supp}\mathcal L(\nu(Z))}
\|\mathcal C_{\nu,S}^{-\gamma/2}\nu\|^2\le K_\gamma,
\tag{R7.5}
$$
$$
\|\mathcal C_{\nu,S}^{-\gamma/2}W_g^*\|_{\rm HS}^2
\le a_0J_\gamma.
\tag{R7.6}
$$
负幂按 $\mathcal C_{\nu,S}$ 的谱演算定义；两个条件同时断言相应向量处于负幂定义域。令
$$
H_\gamma=J_\gamma+(K_\gamma-2)_+.
$$
则 $a_0=0$ 时全部误差为零；$a_0>0$ 时，对全部整数 $N\ge0$，
$$
\boxed{a_N\le a_0
\left(1+\frac{N}{\gamma H_\gamma^{1/\gamma}}\right)^{-\gamma}.}
\tag{R7.7}
$$

**证明。** 以下都在 $S$ 内进行。为避免对无界负幂非法循环取迹，先取 $0<\delta\le1$ 并定义有界截断
$$
H_{\delta,\gamma}=(\mathcal C_{\nu,S}\vee\delta I)^{-\gamma}.
$$
$\operatorname{tr}\mathcal C_{\nu,S}=1$，故其谱位于 $(0,1]$；因此 $H_{\delta,\gamma}\succeq I$，且它与 $\mathcal C_{\nu,S}$ 交换。展开两侧投影并用 (R7.5)，
$$
\begin{aligned}
\mathbb E[PH_{\delta,\gamma}P]
&=H_{\delta,\gamma}-2\mathcal C_{\nu,S}H_{\delta,\gamma}
+\mathbb E[\langle\nu,H_{\delta,\gamma}\nu\rangle\nu\nu^*]\\
&\preceq H_{\delta,\gamma}+(K_\gamma-2)_+\mathcal C_{\nu,S}.
\end{aligned}
\tag{R7.8}
$$
以正迹类 $\Xi_N$ 配对，循环取迹仅涉及有界算子，得到
$$
\operatorname{tr}(H_{\delta,\gamma}\Xi_{N+1})
-\operatorname{tr}(H_{\delta,\gamma}\Xi_N)
\le(K_\gamma-2)_+d_N.
$$
初值由 (R7.6) 至多 $a_0J_\gamma$；求和并用 (R7.2)，得
$$
\operatorname{tr}(H_{\delta,\gamma}\Xi_N)
\le a_0J_\gamma+(K_\gamma-2)_+(a_0-a_N)
\le b_\gamma:=a_0H_\gamma.
\tag{R7.9}
$$

定义有限正谱测度
$$
\xi_N(D)=\operatorname{tr}
\big[\Xi_N^{1/2}\mathbf1_D(\mathcal C_{\nu,S})\Xi_N^{1/2}\big].
$$
它在零点无质量。令 $\delta\downarrow0$，单调收敛给
$\int\lambda^{-\gamma}\,d\xi_N\le b_\gamma$。又
$a_N=\int1\,d\xi_N$、$d_N=\int\lambda\,d\xi_N$。将
$1=\lambda^{\gamma/(1+\gamma)}\lambda^{-\gamma/(1+\gamma)}$
代入 Hölder，得
$$
a_N\le d_N^{\gamma/(1+\gamma)}b_\gamma^{1/(1+\gamma)},\qquad
a_{N+1}\le a_N-b_\gamma^{-1/\gamma}a_N^{1+1/\gamma}.
\tag{R7.10}
$$
没有任何一步要求 $\Xi_N$ 与 $\mathcal C_\nu$ 交换。

在 $a_{N+1}>0$ 的步骤，设 $u_N=a_N/b_\gamma$，则
$u_{N+1}\le u_N(1-u_N^{1/\gamma})$，其中 $u_N^{1/\gamma}<1$。由 $(1-v)^{-1/\gamma}\ge1+v/\gamma$，
$$
u_{N+1}^{-1/\gamma}\ge u_N^{-1/\gamma}+1/\gamma.
$$
若某步误差为零，后续由收缩保持为零。其他情形从真实初值 $u_0=H_\gamma^{-1}$ 累加，得到
$$
a_N\le b_\gamma
\left[H_\gamma^{1/\gamma}+\frac N\gamma\right]^{-\gamma}
=a_0\left(1+\frac{N}{\gamma H_\gamma^{1/\gamma}}\right)^{-\gamma}.
$$
这就是 (R7.7)。证毕。[R-S12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md)

**条件的含义。** (R7.5) 控制每次新方向进入低协方差谱处的能量；(R7.6) 控制目标本身在难学习方向上的能量。两者缺一时，当前证明不能建立全程统一负矩。无限维正迹类协方差可以无零空间而没有正谱隙；不能把“处处可见”替换为“存在有限维式的统一几何率”。如果完整目标覆盖失败，可把目标换成 $W_g\Pi_S$ 并重新验证两类条件，再在其率上加静态缺口。

### R7.2 RMS 标签数与旧包络的准确关系

若一族实例共享上述常数且 $a_0\le a_\star$，则
$$
\sup_{\text{声明族}}a_N\le a_\star
\left(1+\frac{N}{\gamma H_\gamma^{1/\gamma}}\right)^{-\gamma}.
\tag{R7.11}
$$
给定 RMS 容差 $\varepsilon>0$，要求 $a_N\le\varepsilon^2$。若 $a_\star=0$ 或 $\varepsilon^2\ge a_\star$，取 $N_{\rm suff}=0$；否则可取
$$
\boxed{N_{\rm suff}(\varepsilon)=
\left\lceil\gamma H_\gamma^{1/\gamma}
\left[\left(\frac{a_\star}{\varepsilon^2}\right)^{1/\gamma}-1\right]\right\rceil.}
\tag{R7.12}
$$
对固定实际目标可用 $a_0$ 代替 $a_\star$。若给的是均方容差 $t$，把 $\varepsilon^2$ 换成 $t$。可认证参数采用外向上界后向上取整，所得仍是充分整数。

原 C3 正文同时写有较松界 $a_N\le a_\star H_\gamma(1+N/\gamma)^{-\gamma}$。其反解为 $\lceil\gamma[(a_\star H_\gamma/t)^{1/\gamma}-1]\rceil$。本章采用的是原文第一条、保留真实零步初能量的更紧包络；(R7.7) 是其严格代数化简。两种反解不能混用。旧数值证书若认证较松曲线的首达整数，不能改写成实际误差或更紧曲线的首达整数。

## R8. L4 的可检查分布族：白化椭球混合采样

### 定理 L4-E：族统一的完整目标均方率

预先固定
$$
n=2d,\quad0<\vartheta_0\le1,\quad
0<s_-\le s_+<\infty,\quad0\le a_\star<\infty.
$$
对同一实例内固定的 $B,G$，要求 $a_0=\operatorname{tr}(BG^{-1}B^\top)\le a_\star$。在白化坐标独立采样
$$
\Omega=\mathsf L_\Omega\mathbb B_n(0,1),\qquad
s_-\le\sigma_{\min}(\mathsf L_\Omega)
\le\sigma_{\max}(\mathsf L_\Omega)\le s_+,
$$
$$
\mu=\vartheta\operatorname{Unif}(\Omega)+(1-\vartheta)\chi_\Omega,
\qquad\vartheta_0\le\vartheta\le1,
\tag{R8.1}
$$
其中 $\chi_\Omega$ 是任意支撑于同一闭椭球的概率分布，允许原子。每个样本通过 $Z=R^{-1}w$ 变成同一真实二阶系统的合法状态对，揭晓一条 $BZ$；$\mathsf L_\Omega$ 只描述采样几何，不替换实际核度量 $G$。

定义显式常数
$$
m_\Omega=\max\{1,\lceil6s_+^2\rceil\},\qquad
C_{\Omega,D}=2\,8^{n/2}
\big(\vartheta_0^{-1/2}e^{s_+^2/2}+1\big),
$$
$$
C_{\Omega,A}=(C_{\Omega,D}+1)^2,\qquad
C_{\Omega,J}=(2C_{\Omega,D}/s_-)^2,
\tag{R8.2}
$$
并对整数 $q\ge0$、$0<\gamma<1$ 令
$$
\mathscr F_q(\gamma)=
\sum_{j=0}^{q}\binom qj(m_\Omega+1)^{q-j}2^j j!
(1-\gamma)^{-j-1},
\tag{R8.3}
$$
$$
K_\gamma=1+\gamma C_{\Omega,A}\mathscr F_{3n}(\gamma),\qquad
J_\gamma=1+\gamma C_{\Omega,J}\mathscr F_{3n+6}(\gamma),\qquad
H_\gamma=J_\gamma+(K_\gamma-2)_+.
\tag{R8.4}
$$
则每个分布具有全空间覆盖，且满足定理 L4-S 的样本和目标条件。因而对每个固定 $0<\gamma<1$，全部 $N\ge0$ 都有
$$
\boxed{\sup_{\text{(R8.1) 声明族}}
\mathbb E\|W_N-W_g\|_{\rm HS}^2
\le a_\star\left(1+\frac N{\gamma H_\gamma^{1/\gamma}}\right)^{-\gamma}.}
\tag{R8.5}
$$
每个固定实例还满足几乎必然完整恢复；RMS 标签数由 (R7.12) 给出。族统一常数仅依赖 $n,\vartheta_0,s_-,s_+,\gamma$，绝对误差规模另由 $a_\star$ 给出。[R-S12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md) [R-S13](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_spectral_conditions.md) [R-S14](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_distribution_family.md)

### R8.1 几何覆盖与边界体积

正的均匀分量使闭椭球的每个点都属于 $\mu$ 的支撑，且内部含 $\mathbb B_n(0,s_-)$。因此定理 L3-R 的开集覆盖条件成立。

对任意 $w=\mathsf L_\Omega x$、$\|x\|\le1$、$0<h\le s_+$，取 $b=h/(2s_+)$。单位球中以 $(1-b)x$ 为中心、半径 $b$ 的小球包含于单位球，且其每点距 $x$ 至多 $2b$。施以 $\mathsf L_\Omega$ 后，小椭球位于 $B(w,h)\cap\Omega$，相对体积正好是 $b^n$，Jacobian 与均匀概率的归一化分母相消。因此包括边界点在内，
$$
\mu(B(w,h))\ge\vartheta_0\left(\frac h{2s_+}\right)^n.
\tag{R8.6}
$$
污染分量只增加概率，不需要密度或光滑性。

### R8.2 多项式截取给样本与物理目标的低谱尾

记 $\mathcal C_\nu=\mathbb E[\nu(w)\nu(w)^*]$、$\mathsf P_\lambda=\mathbf1_{[0,\lambda]}(\mathcal C_\nu)$、$0<\lambda\le1$。全空间覆盖使其零空间为零。取任意实单位 $f\in\operatorname{ran}\mathsf P_\lambda$，令 $F(w)=\langle f,\phi(R^{-1}w)\rangle$，$P_m$ 为其总次数至多
$$
m=m(\lambda)=\max\{m_\Omega,\lceil\log_2(1/\lambda)\rceil\}
$$
的多项式截取。对闭椭球中的 $w$，Cauchy–Schwarz 给
$$
|F(w)-P_m(w)|^2\le\sum_{k>m}\frac{s_+^{2k}}{k!}.
$$
因为 $k!\ge(k/e)^k$ 且 $k>m\ge6s_+^2$，每个右端项小于 $2^{-k}$，于是
$$
\|F-P_m\|_\infty^2\le2^{-m}\le\lambda.
\tag{R8.7}
$$
又因 $\langle f,\mathcal C_\nu f\rangle\le\lambda$ 和 $\mu\ge\vartheta_0\operatorname{Unif}(\Omega)$，
$$
\|P_m\|_{L^2(\operatorname{Unif}\Omega)}
\le\big(\vartheta_0^{-1/2}e^{s_+^2/2}+1\big)\sqrt\lambda.
\tag{R8.8}
$$

以下初等多项式界把该 $L^2$ 控制转成全部支撑点上的控制。对一元次数至多 $m$ 的多项式 $q$，展开 $q(\cos v)$ 为余弦级数，每个非零频率系数的绝对值至多 $2\|q\|_\infty$。由 $|\sin(kv)|\le k|\sin v|$，有
$$
\|q'\|_{L^\infty[-1,1]}\le
2\sum_{k=1}^m k^2\|q\|_\infty\le2m^3\|q\|_\infty.
\tag{R8.9}
$$
端点由连续性处理，缩到 $[0,1]$ 后常数为 $4m^3$。令 $x\in\bar\Omega$ 达到 $U=\|P_m\|_\infty$。把 $P_m$ 限制到从 $x$ 至任意 $y\in\Omega$ 的线段，并取 $b=1/(8m^3)$，得到
$$
|P_m((1-b)x+by)|\ge U/2.
$$
该缩小椭球占原体积的 $b^n$，所以由 (R8.8)
$$
U\le2(8m^3)^{n/2}\|P_m\|_{L^2}
\le C_{\Omega,D}m^{3n/2}\sqrt\lambda.
\tag{R8.10}
$$
对样本方向，$|\langle f,\nu(w)\rangle|\le |P_m(w)|+\sqrt\lambda$，由 $m\ge1$ 得
$$
\|\mathsf P_\lambda\nu(w)\|^2
\le C_{\Omega,A}\lambda m(\lambda)^{3n}
\quad\text{对全部 }w\in\operatorname{supp}\mu.
\tag{R8.11}
$$

对任意实单位向量 $e$，定义一次块向量 $g_e=\iota_1e$。由于 $m\ge1$，$F$ 与 $P_m$ 在原点的一次导数相同。区间 $[-s_-,s_-]e$ 位于椭球内；将 (R8.9) 缩放并使用 (R8.10)，
$$
|\langle f,g_e\rangle|=|\partial_eP_m(0)|
\le\frac{2m^3}{s_-}U.
$$
对低谱子空间的单位 $f$ 取上确界，得到
$$
\|\mathsf P_\lambda g_e\|^2
\le C_{\Omega,J}\lambda m(\lambda)^{3n+6}.
\tag{R8.12}
$$
这是对**实际同一协方差**的低谱子空间推导，未使用不交换算子谱投影的 Loewner 单调性。

### R8.3 从低谱尾到负矩与完整误差率

由 $\log2\ge1/2$，
$$
m(\lambda)\le m_\Omega+1+2\log(1/\lambda).
$$
对任意单位向量 $h$ 的正谱测度，用恒等式
$$
x^{-\gamma}=1+\gamma\int_x^1t^{-\gamma-1}\,dt
$$
非负换序可得
$$
\|\mathcal C_\nu^{-\gamma/2}h\|^2
=1+\gamma\int_0^1t^{-\gamma-1}\|\mathsf P_t h\|^2\,dt.
\tag{R8.13}
$$
代入 (R8.11)–(R8.12)，并作 $u=\log(1/t)$，所需积分是
$$
\int_0^\infty e^{-(1-\gamma)u}(m_\Omega+1+2u)^q\,du.
$$
二项式展开后，$\int_0^\infty e^{-cu}u^jdu=j!/c^{j+1}$，恰得到 (R8.3)。因此样本负矩至多 $K_\gamma$，单位一次方向负矩至多 $J_\gamma$。$W_g^*$ 每一行都在一次块，对单位方向界按行的平方尺度相加，得到 (R7.6)。现在直接应用已证明的 L4-S，即得 (R8.5) 和标签数公式。证毕。

本证明对所有 $0<\gamma<1$ 成立；当 $\gamma\uparrow1$ 时显式常数发散。当前定理不给端点 $\gamma=1$，也不宣称 $N^{-\gamma}$ 是固定分布的最优率。固定族参数与 $\gamma$ 后，RMS 的充分复杂度为 $O(\varepsilon^{-2/\gamma})$，前因子应保留完整的 $\gamma H_\gamma^{1/\gamma}$。

### R8.4 退化参数为什么不能直接删去

以下都用原单行重启、零初值和真实物理标签，量词先固定 $N$，再让族参数退化。[R-S15](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_boundaries.md)

| 删除或放松的条件 | 真实反例及所失结论 |
| --- | --- |
| 正的探索质量下界 $\vartheta_0$ | 固定 $B=(0,-1),G=I_2$，取 $\vartheta U_\Omega+(1-\vartheta)\delta_0$。全零事件给 $a_N\ge(1-\vartheta)^N$，故每个有限 $N$ 上对 $\vartheta>0$ 的上确界为 1。各固定分布仍完整恢复。 |
| 正的轴长下界 $s_-$ | 取 $\mathsf L_s=\operatorname{diag}(1,s)$、$s\downarrow0$，均匀采样。同一单位盘样本耦合下，有限路径的特征与标签连续；标签趋零、$W_N\to0$。误差由 1 支配，故每个固定 $N$ 的 $a_N\to1$。 |
| 目标覆盖 | 上例取 $s=0$，所有样本在第一坐标轴，第二坐标的一次目标与全部访问特征正交，完整静态平方缺口恰为 1。 |
| 目标能量上界 $a_\star$ | 固定物理 $B=(0,-1)$，令实际 $G_s=s^2I_2$，白化采样始终为单位盘。物理状态及目标表示按 $s^{-1}$ 缩放，$a_N=s^{-2}a_N^{\rm unit}$。单位盘协方差迹为 1、秩大于 1，故 $\Vert\mathcal C_\nu\Vert<1$，(R7.4) 的 Jensen 下界说明每个有限 $N$ 的 $a_N^{\rm unit}>0$。因此绝对均方误差不存在有限的族统一上界；按实际 $a_0$ 归一化的界仍可使用。 |

这些见证说明统一性所需的控制，不证明固定非退化分布上的最佳渐近指数。混合分布中的原点更新在一般路径上仍可能影响已学到的 $W$；全零事件证明不等于“把所有原点更新从算法删掉”。

## R9. 较早 C0/C1 的可用定量结果与当前主定理的关系

新椭球族定理把允许的固定指数扩展到任意 $0<\gamma<1$，并允许非均匀、含原子污染的分布。较早均匀白化球的显式常数及有限前缀校准仍有用途：较小指数可能配合较小常数，给更紧的具体有限 $N$ 包络。它们作为同一算法、同一目标的可比较上界保留。

### R9.1 均匀白化球的旧低谱常数

设 $w$ 在 $\mathbb B_n(0,s_0)$ 均匀采样。令
$$
\ell_0=\min(s_0,1/2),\quad
\alpha_0=\frac2{n+2},\quad
C_{\rm ball,A}=\left[4\left(\frac{2s_0}{\ell_0}\right)^n\right]^{\alpha_0},\quad
C_{\rm ball,J}=\left(\frac{\sqrt{C_{\rm ball,A}}}{\ell_0}+\ell_0^2\right)^2.
$$
对每个固定 $0<\gamma<2\alpha_0/3=4/[3(n+2)]$，可取
$$
K^{\rm ball}_\gamma=1+\frac{\gamma C_{\rm ball,A}}{\alpha_0-\gamma},\qquad
J^{\rm ball}_\gamma=1+\frac{\gamma C_{\rm ball,J}}{2\alpha_0/3-\gamma},
$$
$$
b^{\rm ball}_\gamma=a_0\big[J^{\rm ball}_\gamma+(K^{\rm ball}_\gamma-2)_+\big].
\tag{R9.1}
$$
其原全 $N$ 界为 $a_N\le b^{\rm ball}_\gamma(1+N/\gamma)^{-\gamma}$；保留真实初能量也可直接使用 (R7.7) 的较紧形式。[R-S10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)

旧证明的两条低谱尾是
$$
\|\mathsf P_\lambda\nu(w)\|^2\le C_{\rm ball,A}\lambda^{\alpha_0},\qquad
\|\mathsf P_\lambda g_e\|^2\le C_{\rm ball,J}\lambda^{2\alpha_0/3}.
$$
第一条由归一化特征的 $1$-Lipschitz 性与球内小球概率得到；第二条由两节点差分
$D_t=[\nu(te)-\nu(-te)]/(2t)$ 得到，其精确平方余项为
$$
\|D_t-g_e\|^2=(1-e^{-t^2/2})^2+
e^{-t^2}\frac{\sinh(t^2)-t^2}{t^2}\le\frac5{12}t^4.
$$
取 $t=\ell_0\lambda^{\alpha_0/6}$，平衡样本尾除以 $t$ 和差分余项，再按 (R8.13) 积分，得到 (R9.1)。真实二阶矩、截断负幂、Hölder 及离散递推与 R7 相同。因此这里的严格指数域来自两条特定尾估计，不是完整算法本身的已知最优端点。

原固定指数 $\beta=\alpha_0/(4C_{\rm ball,A}+2)$ 满足 $K^{\rm ball}_\beta<5/4$，于是正增量项消失。旧固定 $\beta$ 和后来的可调 $\gamma$ 均是同一证明链的合法版本。

### R9.2 短步校准与充分整数的含义

若同一过程已经认证 $a_m\le U_m$，且使用同一初能量导出的负矩常数 $b_\gamma$，则从第 $m$ 步累加 (R7.10) 给
$$
a_N\le b_\gamma
\left[\left(\frac{b_\gamma}{U_m}\right)^{1/\gamma}
+\frac{N-m}{\gamma}\right]^{-\gamma},\qquad N\ge m.
\tag{R9.2}
$$
若 $U_m=0$，之后误差为零。$N$ 包含前 $m$ 条标签；此处没有重新初始化算法，也没有把 $b_\gamma$ 偷换成由 $U_m$ 定义的新常数。对同一过程的有限多个合法指数和起点取包络最小值仍是上界。由一条分支反解均方阈值 $t$ 的充分整数为
$$
N_{\gamma,m}=m+\left\lceil
\gamma\left[
\left(\frac{b_\gamma}{t}\right)^{1/\gamma}
-\left(\frac{b_\gamma}{U_m}\right)^{1/\gamma}
\right]_+\right\rceil.
\tag{R9.3}
$$

固定单位盘、$B=(0,-1),G=I_2$ 的旧精确区间证书保存了
$$
a_1\in[0.86787944,0.86787945],\qquad
a_2\in[0.71356242,0.71356243].
$$
用认证起点 $U_2=0.71356243$ 和旧有限指数菜单，$a_N\le1/2$ 的包络首达整数为 $349{,}290{,}431$（选 $\gamma=5/18$）；RMS $1/2$，即 $a_N\le1/4$，的包络首达整数为 $5{,}629{,}989{,}288$（选 $\gamma=2/7$）。这些数是**给定有限包络的首达整数、真实误差的充分标签数**，不证明真实算法需要数亿或数十亿标签。该 56 分支证书及独立有理区间复核由原 C1 和 C 审稿保存；本章只核对其公式、阈值及计数接口，没有重跑数值证书。[R-S11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/audit_round2/C_review.md) [R-S16](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C1_FINITE_N.md)

## R10. 主线接口、旧编号映射与采用范围

同一数据和同一标签上的两种初始化之差满足 $\Delta W_t=\Delta W_{t-1}P_t$，所以 $\|\Delta W_t\|_{\rm HS}\le\|\Delta W_{t-1}\|_{\rm HS}$。这与 L1 的相容目标能量下降一起，构成在线学习层面的稳定性接口。固定前缀的层求解、输入和权重准备、舍入缺陷需要各自的传播界；在线非扩张不替代那些计算保证。

进入含噪理论时，本章保留下列不可变对象：同一个物理 $B$ 与指定 $W_g$、更新前预测时序、原特征与归一化方向之分、固定协议空间 $S$、静态与动态误差，以及真实双侧二阶矩 $\Xi_N$。新增噪声必须说明进入标签、状态、表征还是计算；若改变了独立性、目标相容性或投影形式，应从相应递推重新推导。无噪结果不通过修改其量词来代替含噪证明。

### R10.1 旧编号到本章的映射

| 原编号或名字 | 本章位置 | 保留或修正的核心内容 |
| --- | --- | --- |
| L1-SOURCE、PRED-01/02/03/04/05、L1_CANONICAL_ERRATUM | R1、R2、R10 | 能量、平方可和、平均/末步/相对边界、仿射有限阶、初值与静态取等 |
| REC-01、REC-02、REC-03；T4-R1-INTERVAL | R5.4 | 真实满秩 AR(2)、真实初误差全前缀乘积、正极限、冻结查询、OLS 对照 |
| REC-04 | R3.1 | 从头周期/有限集重放的可见极限与更新次数计数 |
| REC-05 | R2、R5.1–R5.2 | 目标伴随值域判据及严格静态缺口 |
| REC-06、REC-06-Q | R5.1–R5.3 | 统一 Fock 坐标、有限点/单壳分离、显式下界、完整球面精确缺口；旧“候选”页眉由后续证明覆盖 |
| REC-07 | R2、R5.4–R5.5 | 目标相关强极限充要条件；张满并不自动消去动态误差 |
| REC-08 | R3、R5.6 | 窗口充分条件及有限维限制；保留原较松常数所证明的结论 |
| REC-09 | R5.6 | 平均 Gram 不充分，窗口和平均条件也非恢复必要条件 |
| REC-10 | R3 引理 WIN | 反向同窗 Gram 和常数 $(1-q^2)/4$ 已有完整证明；平均另除窗口长度 |
| T4-LIN-FRAME、T4-LIN-STRUCT | R3 定理 LIN | 首 Krylov 窗口全时下界、逐轨几何率、实际 $B$ 全覆盖条件、结构识别对照及无统一率退化 |
| T4-EXP-LIMIT、L2-CONSERVATIVE | R4 定理 L2-C | 任意固定有限维守恒轨道的可见 HS 极限 |
| A-L2.1、A-L2.2、A-L2.4 | R4.1–R4.2、L2-F | 完整原子合并、全 $N$ 有限谱包络、固定有限频数条件率与有效整数；专门算术支线保持档案状态 |
| 历史 C1、HIST-C1-DYNAMIC | R5.5 | 有限平方路径变化、初始可见误差条件、Schur 稳定推论及零静态缺口阻尼例 |
| A-DIVERGENT、A0 扩张见证修正 | R5.7 | 指定真实扩张轨道的全前缀下界；不外推为守恒必要性 |
| N1-QUERY-LIMIT、N1-QUERY-FINITE、N1-R1-REPLAY | R5.1、R5.4、R3.1 | 冻结查询的离壳读出、全前缀收缩界，以及固定标签下重放与新观察的计数区别；原数值材料保留 |
| 历史壳层 C3、HIST-C3-SHELLS | R5.2–R5.3 | 有限完整壳公式、Bessel/次临界/临界正缺口，严格超临界覆盖 |
| REVIEW-C3-SPARSE | R5.3 | 严格超临界无限半径序列上的轴点可覆盖一次块；同一半径序列的完整球面并集可覆盖全 Fock；两者分开 |
| C0 §1、E07、L3-OPEN-SUPPORT、REVIEW-L3-IFF | R6 定理 L3-R | 任意 Borel i.i.d. 单行重启、共同概率一事件、指定目标 iff、a.s. 与均方 |
| C0 §2、REVIEW-L3-NOUNIFORM | R6.1 | 开集支撑族不存在无定量条件的一致速度 |
| C0 §3、E11、L4-BETA、REVIEW-L4-GAMMA | R7、R9.1 | 真二阶矩、负幂截断、均匀球旧常数与严格指数域 |
| C0 §4、E09 | R5.3 | 次临界缺口方向与超临界轴点/完整球面量词修正 |
| C1_FINITE_N（与动态 C1 不同） | R9.2 | 同一过程短步校准、有限菜单包络及充分整数证书的准确含义 |
| 最新 C3.1 | R8.1 | 椭球混合分布、全支撑边界体积、同一实际物理模型 |
| 最新 C3.2 | R8.2–R8.3 | 样本与一次目标低谱尾、显式负矩常数 |
| 最新 C3.3 | R7–R8、L4-S/L4-E | 非交换真实双侧递推、全部 $N$ 的完整均方率、准确 RMS 标签数 |
| 最新 C3.4 | R8.4 | 探索质量、轴长、覆盖和目标能量退化见证 |

### R10.2 来源及本次核对粒度

项目源文件固定于提交 `fcf87735d7104f99476d8081290d318a2044ff94`，原文按仓库路径保存在随附 `evidence/repository/` 中，`SOURCE_MANIFEST.json` 列出 Git blob、SHA-256、字节数与固定链接。引用原文中的“待审”历史页眉，须与匹配版本的后续复核一并阅读。

| 来源标识 | 原件 | 本章使用方式 |
| --- | --- | --- |
| R-S01 | [L1-SOURCE](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md) | 预算与边界原推导；本章采用规范勘误，不沿用旧“绝对可和”等错误措辞 |
| R-S02 | [L1_CANONICAL_ERRATUM](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/baseline/L1_CANONICAL_ERRATUM.md) | 平方可和、相对误差量词、静态取等和窗口乘序 |
| R-S03 | [T4 恢复理论](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/2026-11-30/05_operator_recovery.md) | 静态分解、窗口双向界、线性族、R1 全参数区间、单壳与守恒极限 |
| R-S04 | [REC-01—10 主题原稿](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/06_recovery.md) | 周期证明与 PE 反例；旧状态由后续 T4 修正 |
| R-S05 | [一般有限多频正文](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md) | 物理谱像、全 $N$ 包络、条件率、有效整数；对应两份第九轮复核所锁 SHA 已核对 |
| R-S06 | [共振合并正文](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_RESONANCE.md) | 完整类质量、非饱和关系格、有限扭结和全周期回退 |
| R-S07 | [冻结 C-L2-RATE](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | 真实投影与 Hardy 尾、归一化 Cauchy 截断恒等式；外部定理见 R-EXT1 |
| R-S08 | [认证搜索合同](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/checks/A_L2_effective_search_contract.md) | 无全局小除数常数时的能量区间停止接口 |
| R-S09 | 原始完整快照 §6.12–6.13 及 C1–C3 候选全文 | 动态阻尼例、有限壳和无限壳档案；原件随项目总包保留 |
| R-S10 | [C0 重启定理](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | 一般 L3、旧球分布 L4、球壳勘误 |
| R-S11 | [C0/C1 独立数学审稿](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/audit_round2/C_review.md) | 自足随机投影证明、旧数值证书的实际范围、错误历史回执的订正 |
| R-S12 | [C3 完整均方证明](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md) | 真双侧递推、负矩、离散率及零步校准 |
| R-S13 | [C3 谱条件](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_spectral_conditions.md) | 多项式截取、导数/体积、两类低谱尾和显式常数 |
| R-S14 | [C3 分布族](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_distribution_family.md) | 几何参数、污染支撑、真实状态对协议 |
| R-S15 | [C3 退化边界](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_boundaries.md) | 四类统一性反例 |
| R-S16 | [C1 有限样本包络](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C1_FINITE_N.md) | 历史短步起点、有限菜单和整数解释 |
| R-S17 | [N1 冻结查询](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/next_work/2026-11-30/01_recovery_queries.md) | 离壳物理查询的解析读出及全 $N$ 界，旧区间证书与重放数据的入口 |
| R-S18 | [A0 规范替换](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/A_L1_L2/A0_errata.md) | 真实扩张反例的全前缀证明与外推边界 |
| R-EXT1 | [Herr–Weber 2017](https://www.mdpi.com/2075-1680/6/2/7) | Theorem 1、Theorem 3、Proposition 1 的正式函数分析接口；本次读取公开主文核对，未声称重证该已发表定理 |

本次重写逐步展开了 L1、R2 分解、窗口两向界、线性 Krylov 下界、有限谱包络、有限壳投影、主要动态反例、L3 自足随机投影证明、L4 非交换二阶矩/负矩/标量递推及椭球低谱常数。复杂已发表函数分析接口、一般质量阈值尾计数、无限壳 Carlson 应用和旧数值整数证书保留精确源证据与上文各自声明的复核粒度。此稿是成果整合与数学核对，不是新增的人类审签或新颖性认定。

