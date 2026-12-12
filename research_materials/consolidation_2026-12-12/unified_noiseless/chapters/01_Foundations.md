# CKD 无噪整合：问题、表示、有效目标、共享几何与固定前缀

```mermaid
flowchart TD
  N0["系统与时序"]
  N1["实际核与目标"]
  N2["四种权重与固定点"]
  N3["目标相容与能量"]
  N4["共享几何与有限层"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
  N3 --> N4
```


本章采用 2026-12-12 的研究范围：无噪 L1–L4 与一般数值精度均已有相应结果，当前工作是统一对象、条件、证明和接口。特殊周期、固定根式频率、算术端点与低谷的旧任务保持历史状态。这里完整整理基础论证；L1 的系统陈述及 L2–L4 的恢复证明、一般传播与浮点精度分别接在后续章节。来源编号及原稿九项结果对应表见章末；原始材料不改写。

## F.1 研究问题与预测时序

### F.1.1 系统、算法与实现

固定未知的真实二阶线性系统

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad
x_t\in\mathbb R^d,\quad A_1,A_2\in\mathbb R^{d\times d}.
$$

定义

$$
n:=2d,\quad z_t:=\begin{pmatrix}x_t\\x_{t-1}\end{pmatrix}\in\mathbb R^n,\quad
B:=[A_1\ A_2],\quad y_t:=x_{t+1}=Bz_t,\quad
C:=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
\tag{F.1}
$$

物理系统决定真实数据；CKD 是给定数据后规定的核权重与更新；Attention 在明确的输入字段、时间移位、分母和读出条件下实现这套更新。训练后的普通 Transformer 属于另行分析的模型，其经验对应不能替代对规定 CKD 的证明。（[F01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/02_framework.tex)；[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)；[F04](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md)）

“二阶”指使用两个时刻；$d$ 是每一时刻的状态维数，$n=2d$ 是拼接维数，核特征维数可以无限。两条 lag 系数均非零也不保证每个初态都激励全部模态：系统结构、初态与轨道实际跨度须分别说明。

### F.1.2 更新前预测与更新后拟合

初始观测是 $x_0,x_1$。在位置 $t\ge1$，已知 $x_0,\ldots,x_t$，所以可用查询 $z_t$ 和旧标签 $y_s=x_{s+1}$、$s<t$。当前 $y_t=x_{t+1}$ 尚未揭晓。先形成预测，再观察 $y_t$，然后在线更新。更新后的当前约束拟合不能计为更新前预测准确。

前缀 $x_0,\ldots,x_T$ 有 $T$ 个查询位置，末位预测 $y_T$ 仅用 $T-1$ 个旧标签。在单遍 source 接口上，

$$
N=T-1,\qquad v_T^*=W_{T-1}\phi_T=W_N\phi_{N+1}.
\tag{F.2}
$$

这里 $N$ 计新增标签，$T$ 计末查询位置。预算求和至 $N$ 则表示 $y_N$ 已在预测后揭晓并完成第 $N$ 次更新；这时下一待预测位置为 $N+1$。（[F02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) 对象表、§1.1；[F14](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) E08）

### F.1.3 观察协议与计算资源

| 协议或操作 | 哪个量增长 | 数据与学习器的关系 |
| --- | --- | --- |
| 自然单轨单遍 | $N$、$M=N$ | 同一初态持续产生数据；先预测，后更新 |
| 独立单行重启 | $N$、$M=N$ | 同一未知 $B$，每次独立准备合法状态对，观察一个下一状态；保留此前 $W$ |
| 重放已有标签 | $M$ 增长，$N$ 不变 | 第 $k$ 次更新使用样本索引 $i_k$，改变动态访问次数与次序 |
| 固定前缀加深 | $L$ 增长，$T,N$ 不变 | 求解同一个因果三角方程 |
| 提高算术精度 | 有效位数 $p$ 改变 | 改变计算误差，不增加标签或可见方向 |

重放用 $W^{[k]}$ 记更新后的估计。独立重启的样本索引是访问顺序，不要求状态对在自然时间中首尾相接。恢复结论必须先固定协议、实际核与目标，再讨论极限。（[F02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) 对象表；[F04](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md) §2）

## F.2 全局符号与量纲

### F.2.1 系统、特征与几何

| 符号 | 定义、空间与固定口径 |
| --- | --- |
| $d,n=2d$ | 每时刻物理维数、二阶拼接维数；$n$ 不表示层数或标签数 |
| $x_t,z_t,y_t$ | 物理状态、$(x_t,x_{t-1})$、下一状态 $x_{t+1}$ |
| $A_1,A_2,B,C$ | lag 系数、$B=[A_1\ A_2]$、伴随推进器；$C$ 不作无下标常数 |
| $\Pi_x$ | 取拼接向量第一块，$\Pi_xz_{t+1}=y_t$ |
| $G\succ0,R=G^{1/2},w=Rz$ | 实际核度量、对称正定平方根、白化状态 |
| $G_\tau$ | $\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}$，正定条件 $\vert\tau\vert<1$ |
| $Q\in O(d)$ | 共享系统族正交参数；与 source 矩阵 $\mathsf Q_T$ 区分 |
| $a,D_a$ | 共同尺度 $a>0$、$D_a=\operatorname{diag}(aI_d,I_d)$ |
| $\mathcal H$ | 特征 Hilbert 空间；指数核固定为 $\bigoplus_{m\ge0}\operatorname{Sym}^m(\mathbb R^n)$ |
| $m$ | Fock 次数；每块继承标准 Hilbert 张量内积 |
| $\phi(z),\phi_t$ | 原特征；指数核为 $\bigoplus_m(Rz)^{\otimes m}/\sqrt{m!}$ |
| $K_G(z,z'),K_{ts},\kappa_t$ | 指数核 $e^{z^\top Gz'}$、$K(z_t,z_s)$、$\Vert\phi_t\Vert^2>0$ |
| $\nu_t$ | 单位特征 $\phi_t/\sqrt{\kappa_t}$，不等于原特征 |
| $\lambda_t^{\rm self}$ | 对数自核 $\log\kappa_t=z_t^\top Gz_t$，与算术下溢参数区分 |
| $\pi_1,\iota_1=\pi_1^*$ | 一次块投影、一次块嵌入 |
| $S_N$ | $\operatorname{span}\{\phi_1,\ldots,\phi_N\}$，有限数据跨度 |
| $S,\Pi_S$ | 固定协议可见闭空间及正交投影；自然轨道用整轨闭张成，随机重启用固定采样支撑闭张成 |
| $P_i$ | $I-\nu_i\nu_i^*$，当前单位方向的正交补投影 |
| $\mathcal P_N$ | $P_1\cdots P_N$，真实访问顺序；伴随为 $P_N\cdots P_1$ |

实矩阵的 $^*$ 等于转置；复化谱分析时统一指共轭伴随。证明常数写 $c_*,C_*$ 并说明依赖。

### F.2.2 因果矩阵与归一化

| 符号 | 定义与作用 |
| --- | --- |
| $K_T$ | 完整核 Gram 矩阵 $[K_{ts}]_{t,s=1}^T$ |
| $K_T^\triangle$ | $\operatorname{tril}K_T$，含对角原始因果核 |
| $D_{\kappa,T}$ | $\operatorname{diag}(\sqrt{\kappa_1},\ldots,\sqrt{\kappa_T})$；$\operatorname{diag}(\kappa_t)=D_{\kappa,T}^2$ |
| $\Gamma_T$ | $D_{\kappa,T}^{-1}K_TD_{\kappa,T}^{-1}=[\langle\nu_t,\nu_s\rangle]$ |
| $H_T$ | $\operatorname{tril}\Gamma_T$，满足 $H_T+H_T^*=I_T+\Gamma_T$；不表示原始核 |
| $c_s,d_t$ | 正来源列尺度、正查询行尺度 |
| $D_{c,T},D_{d,T}$ | $\operatorname{diag}(c_s)$、$\operatorname{diag}(d_t)$ |
| $\mathsf A_T$ | 一般因果矩阵 $D_{d,T}K_T^\triangle D_{c,T}$ |
| $D_{A,T},\mathsf A_{T,<}$ | $\operatorname{diag}(\mathsf A_{T,tt})$、$\mathsf A_T-D_{A,T}$ |
| $\mathsf Q_T$ | source 矩阵 $K_T^\triangle D_{\kappa,T}^{-2}=D_{\kappa,T}H_TD_{\kappa,T}^{-1}$，单位对角 |
| $Z_t^{\rm raw},Z_t^{\rm src}$ | $\sum_{s\le t}K_{ts}$、$\sum_{s\le t}K_{ts}/\kappa_s$ |
| $D_{Z,T}$ | $\operatorname{diag}(Z_t^{\rm src})$；row(source) 为 $D_{Z,T}^{-1}\mathsf Q_T$ |
| $\mathsf b_T$ | 严格过去目标项 $\mathsf A_{T,<}Y$ |
| $\mathsf M_{T,\eta}$ | 层传播矩阵 $I_T-\eta\mathsf A_T$；无歧义时写 $\mathsf M_T$ |

### F.2.3 输出、目标、误差与计数

| 符号 | 定义与计量尺度 |
| --- | --- |
| $T,L,\ell$ | 前缀末位置、总计算层数、当前层 $0\le\ell\le L$ |
| $N,M,k,i_k$ | 新标签数、累计更新数、更新编号、该次访问的样本编号 |
| $p$ | 数值有效位数；有限阶推广用 $r_{\rm AR}$ 表示递推阶数 |
| $\eta,\omega_i$ | 层求解步长、在线松弛增益；原固定点接口取 $\omega_i=1$ |
| $v_t^{(\ell)},u_t^{(\ell)}$ | direct 的 $d$ 维预测、lifted 的 $2d$ 维预测 |
| $V^{(\ell)},Y$ | 按行堆叠的预测与物理标签；运行时 $Y_T$ 可任意占位 |
| $V^*,v_t^*$ | 唯一因果固定点与位置读出 |
| $\mathsf R_T,r_t$ | $Y-V^*$、$y_t-v_t^*$，物理单位残差 |
| $h_t,\delta_t$ | $\kappa_tc_ty_t$、$h_t-W_{t-1}\phi_t=\kappa_tc_tr_t$ |
| $W_g$ | 指定物理目标；指数核为 $BR^{-1}\pi_1$ |
| $W_h$ | 实现全部有效标签的共同有限 HS 表示，存在性另查 |
| $W_N,W^{[k]}$ | 单遍估计、重放的第 $k$ 次更新估计 |
| $E_N,E_i^h$ | $W_g-W_N$、$W_h-W_i$，两种参照目标不混同 |
| $a_0$ | 零初始化目标能量 $\VertW_g\Vert_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top)$ |
| $\Xi_0$ | $W_g^*W_g$；随机二阶矩采用 $\Xi_N$，不占用 $Q$ |
| $s_\tau$ | 非零初态能量尺度 $\sqrt{z_1^\top G_\tau z_1}$ |
| $\theta$ | 网络参数；不同于上下文诱导的在线估计 $W_N$ |
| $\Vert\cdot\Vert,\Vert\cdot\Vert_F,\Vert\cdot\Vert_{\rm op},\Vert\cdot\Vert_{\rm HS}$ | 向量 Hilbert 范数、Frobenius 范数、算子范数、HS 范数 |

恢复章与精度章新增的谱、分布及舍入参数应接在此表后，保留上述符号。

## F.3 从二阶系统到固定的核空间目标

### 定理 F-REP1：状态拼接的双向等价

给定 $x_{t+1}=g(x_t,x_{t-1})$ 和初态 $(x_1,x_0)$，令 $F(a,b)=(g(a,b),a)$。原轨道与 $z_{t+1}=F(z_t)$、$z_1=(x_1,x_0)$ 的拼接轨道一一对应。线性情形为 $F(z)=Cz$。（[F06](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/01_representation.md)，REP-01）

**证明。** 正向有
$$
z_{t+1}=(x_{t+1},x_t)=(g(x_t,x_{t-1}),x_t)=F(z_t).
$$
反向写 $z_t=(a_t,b_t)$。第二块推进为 $b_{t+1}=a_t$，与初态一起保证第二块始终保存第一块的前一时刻；第一块则满足 $a_{t+1}=g(a_t,a_{t-1})$，重建原递推。线性情形逐块相乘给出 $C$。有限 $r_{\rm AR}$ 阶情形将相邻 $r_{\rm AR}$ 个状态拼接，首块行放全部 lag 系数，其余块行以次对角的 $I_d$ 移动历史，相同归纳成立。证毕。

### 定理 F-REP2：实际指数核、全域物理表示与唯一性

固定 $G\succ0$、$R=G^{1/2}$。在对称 Fock 空间
$$
\mathcal H=\bigoplus_{m\ge0}\operatorname{Sym}^m(\mathbb R^n)
$$
中使用普通张量内积的限制，因此
$\langle w^{\otimes m},v^{\otimes m}\rangle=(w^\top v)^m$。定义
$$
\phi(z)=\bigoplus_{m\ge0}\frac{(Rz)^{\otimes m}}{\sqrt{m!}},
\qquad W_g=BR^{-1}\pi_1.
\tag{F.3}
$$
对全部输入，
$$
\langle\phi(z),\phi(z')\rangle=e^{z^\top Gz'},\qquad
\kappa(z)=e^{z^\top Gz},\qquad W_g\phi(z)=Bz,
\tag{F.4}
$$
$$
\|W_g\|_{\rm HS}^2=\|BR^{-1}\|_F^2
=\operatorname{tr}(BG^{-1}B^\top),\qquad
W_g^*=\iota_1R^{-1}B^\top.
\tag{F.5}
$$
在这个固定特征及整个 $\mathbb R^n$ 定义域上，$W_g$ 是物理线性目标的唯一有界线性表示。（[F12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md)，R1–R5）

**证明。** 特征的范数平方为
$$
\sum_{m\ge0}\|Rz\|^{2m}/m!=e^{\|Rz\|^2}<\infty,
$$
故特征良定。逐块内积等于绝对收敛级数
$\sum_m(z^\top Gz')^m/m!=e^{z^\top Gz'}$。一次块为 $Rz$，因此表示恒等式成立。$W_g$ 在一次块外为零，在一次块上的矩阵为 $BR^{-1}$，HS 范数就是该矩阵的 Frobenius 范数；利用 $R^{-1}R^{-\top}=G^{-1}$ 得迹公式。复合算子取伴随反转次序，得 $W_g^*=\pi_1^*R^{-1}B^\top$。

若另一个有界 $W$ 对全部 $z$ 满足 $W\phi(z)=Bz$，令
$$
P_m(z)=W\big((Rz)^{\otimes m}/\sqrt{m!}\big).
$$
对固定 $z$ 和标量 $\lambda$，
$$
\sum_{m\ge0}\lambda^mP_m(z)=W\phi(\lambda z)=\lambda Bz.
$$
级数在 $\lambda$ 的紧区间上一致绝对收敛，因为控制级数
$\|W\|_{\rm op}\sum_m(|\lambda|\|Rz\|)^m/\sqrt{m!}$ 收敛。比较一元幂级数系数，得 $P_0=0$、$P_1(z)=Bz$、$P_m(z)=0$（$m\ge2$）。由于 $R$ 可逆，一次块的作用确定为 $BR^{-1}$。对角张量 $w^{\otimes m}$ 张成整个对称张量块；等价地，对称多线性形式由其对角多项式经极化唯一确定。因此其他块的作用均为零，$W=W_g$。证毕。

唯一性的量词是全部输入。只要求在可见空间 $S$ 的样本上匹配时，解集为
$$
W_g+\{F:F\Pi_S=0\},
$$
唯一最小 HS 范数解为 $W_g\Pi_S$，因为相容 $W$ 满足
$$
\|W\|_{\rm HS}^2
=\|W_g\Pi_S\|_{\rm HS}^2+\|W\Pi_{S^\perp}\|_{\rm HS}^2.
$$
后续 L3/L4 不得以较小的轨上延拓替换事先指定的 $W_g$。（[F12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md) §4.3）

| 所选特征 | 同一物理 $Bz$ 的表示 | 自核 |
| --- | --- | --- |
| $z$ | $B$ | $\Vertz\Vert^2$，零状态另处理 |
| $(1,z)$ | $(0,B)$ | $1+\Vertz\Vert^2$ |
| 指数 Fock 特征 | $BR^{-1}\pi_1$ | $e^{z^\top Gz}$ |

这张表比较不同核空间，不否定固定全域 Fock 表示的唯一性。若 $G=\beta G_0$，$\beta>0$，温度已进入实际目标：
$$
W_g=B(\beta G_0)^{-1/2}\pi_1,\qquad
\|W_g\|_{\rm HS}^2=\beta^{-1}\operatorname{tr}(BG_0^{-1}B^\top).
$$
有限输出维数保证有界 $W$ 自动为 HS：
$\|W\|_{\rm HS}^2=\sum_{j=1}^d\|W^*e_j\|^2\le d\|W\|_{\rm op}^2$。
这要求先存在一个实现全部标签的有界算子；有限前缀各自可插值不能代替它。（[F12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md) §3.2、§3.4）

## F.4 因果固定点与四种权重

### F.4.1 统一因果方程

取 $\phi_t\ne0$、$c_t,d_t>0$，令
$$
\mathsf A_{T,ts}=\mathbf1_{s\le t}d_tK_{ts}c_s,\qquad
D_{A,T}=\operatorname{diag}(d_t\kappa_tc_t).
$$
direct 层迭代为
$$
v_t^{(\ell+1)}=v_t^{(\ell)}
-\eta\sum_{s\le t}\mathsf A_{T,ts}v_s^{(\ell)}
+\eta\sum_{s<t}\mathsf A_{T,ts}y_s,
\tag{F.6}
$$
即
$$
V^{(\ell+1)}=V^{(\ell)}
-\eta(\mathsf A_TV^{(\ell)}-\mathsf A_{T,<}Y).
\tag{F.7}
$$
预测项包含当前旧预测，目标项仅含严格过去。证明中 $Y_T$ 可写真实值，运行中可任意占位。若误将目标项写成 $\mathsf A_TY$，唯一固定点变为 $Y$，引入当前待预测答案。（[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-01）

统一的矩阵关系为
$$
K_T^\triangle=D_{\kappa,T}H_TD_{\kappa,T},\qquad
H_T+H_T^*=I_T+\Gamma_T,\qquad
\mathsf Q_T=D_{\kappa,T}H_TD_{\kappa,T}^{-1}.
\tag{F.8}
$$
中间等式来自对称 Gram 的单位对角：非对角与 $\Gamma_T$ 相同，对角为 $2$。后续精度章沿用此规范。

### 定理 F-TAR1：唯一解、精确闭式与前缀一致性

$\eta\ne0$ 时固定点唯一，且
$$
\mathsf A_TV^*=\mathsf A_{T,<}Y,\qquad
V^*=\mathsf A_T^{-1}\mathsf A_{T,<}Y.
\tag{F.9}
$$
令 $\mathsf R_T=Y-V^*$，则
$$
K_T^\triangle D_{c,T}\mathsf R_T
=D_{\kappa,T}^2D_{c,T}Y,\qquad
\mathsf R_T=D_{c,T}^{-1}(K_T^\triangle)^{-1}D_{\kappa,T}^2D_{c,T}Y.
\tag{F.10}
$$
所以查询行尺度不改变固定点。前缀延长时，若共同位置使用相同核与来源尺度，则共同位置的固定点相同；共同整行的同步非零缩放同样可消去。（[F06](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/01_representation.md)，REP-03；[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-01）

**证明。** $\mathsf A_T$ 下三角且对角 $d_t\kappa_tc_t>0$，所以可逆。固定点条件给 (F.9)。相减得到
$\mathsf A_T\mathsf R_T=D_{A,T}Y$；左乘 $D_{d,T}^{-1}$ 后再按次序左乘 $(K_T^\triangle)^{-1}$、$D_{c,T}^{-1}$，得 (F.10)。这些矩阵通常不可交换。

逐行回代还给
$$
\kappa_tc_tv_t^*=\sum_{s<t}K_{ts}c_s(y_s-v_s^*).
\tag{F.11}
$$
首行是空和，故 $v_1^*=0$。前 $t-1$ 行已知时第 $t$ 行唯一确定。共同前缀上的式 (F.11) 相同，从第一行归纳即得前缀一致性。证毕。

### 定理 F-TAR2：有效目标、物理读出与在线正交投影

令
$$
r_t=y_t-v_t^*,\quad W_0=0,\quad
W_t=\sum_{s\le t}c_sr_s\phi_s^*.
$$
固定点序列恰等价于先读出、后更新：
$$
h_t=\kappa_tc_ty_t,\qquad
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\qquad
W_t=W_{t-1}+\frac{(h_t-W_{t-1}\phi_t)\phi_t^*}{\kappa_t}.
\tag{F.12}
$$
更新是 HS 空间中到 $\mathcal C_t(h_t)=\{W:W\phi_t=h_t\}$ 的唯一正交投影，即满足当前约束的唯一最小 HS 修正。raw 与 source 都具有该性质，但目标不同。（[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-02/03；[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)，Lemma 1）

**证明。** 由核内积表示，(F.11) 右侧为
$(\sum_{s<t}c_sr_s\phi_s^*)\phi_t=W_{t-1}\phi_t$。
所以 $\delta_t=h_t-W_{t-1}\phi_t=\kappa_tc_tr_t$，而定义中的增量是 $c_tr_t\phi_t^*$，代入即得 (F.12)。反过来，展开该在线递推即可恢复 (F.11)，由唯一性两者相同。

令 $\Delta_t=\delta_t\phi_t^*/\kappa_t$。它满足
$\Delta_t\phi_t=\delta_t$，故更新后 $W_t\phi_t=h_t$。任意其他可行增量是 $\Delta_t+Z$，其中 $Z\phi_t=0$。于是
$$
\langle\Delta_t,Z\rangle_{\rm HS}
=\langle\delta_t,Z\phi_t\rangle/\kappa_t=0,
$$
且 $\|\Delta_t+Z\|_{\rm HS}^2=\|\Delta_t\|_{\rm HS}^2+\|Z\|_{\rm HS}^2$，唯一最小值在 $Z=0$ 处。证毕。

### F.4.2 四种规则

两个 row 规则要求相应行和为正，且预测项和目标项使用同一个行分母。

| 规则 | $c_s,d_t$ | 因果权重（$s\le t$） | 对角 | 有效目标 $h_t$ | 更新前物理读出 |
| --- | --- | --- | --- | --- | --- |
| raw | $1,1$ | $K_{ts}$ | $\kappa_t$ | $\kappa_ty_t$ | $W_{t-1}\phi_t/\kappa_t$ |
| source | $1/\kappa_s,1$ | $K_{ts}/\kappa_s$ | $1$ | $y_t$ | $W_{t-1}\phi_t$ |
| row(raw) | $1,1/Z_t^{\rm raw}$ | $K_{ts}/Z_t^{\rm raw}$ | $\kappa_t/Z_t^{\rm raw}$ | $\kappa_ty_t$ | 与 raw 相同 |
| row(source) | $1/\kappa_s,1/Z_t^{\rm src}$ | $K_{ts}/(\kappa_sZ_t^{\rm src})$ | $1/Z_t^{\rm src}$ | $y_t$ | 与 source 相同 |

正行缩放保持固定点：
$$
\operatorname{FP}(\mathrm{raw})=\operatorname{FP}(\mathrm{row(raw)}),\qquad
\operatorname{FP}(\mathrm{source})=\operatorname{FP}(\mathrm{row(source)}).
\tag{F.13}
$$
**证明。** 正对角 $D$ 满足 $(D\mathsf A_T)_{<}=D\mathsf A_{T,<}$。新方程 $D\mathsf A_TV=D\mathsf A_{T,<}Y$ 左乘 $D^{-1}$ 即还原原式。层误差矩阵则变成 $I-\eta D\mathsf A_T$，故有限层路径一般不同。（[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-04）

列校正的影响由精确交换子给出：
$$
V^{*,\rm raw}=Y-(K_T^\triangle)^{-1}D_{\kappa,T}^2Y,\qquad
V^{*,\rm src}=Y-D_{\kappa,T}^2(K_T^\triangle)^{-1}Y,
$$
$$
V^{*,\rm src}-V^{*,\rm raw}
=\big((K_T^\triangle)^{-1}D_{\kappa,T}^2-
D_{\kappa,T}^2(K_T^\triangle)^{-1}\big)Y.
\tag{F.14}
$$
这些等式由 (F.10) 代入 $c_s=1$ 或 $1/\kappa_s$ 直接得到。自核恒定时差为零；自核变化时，还要看核耦合及目标方向，不能直接断言 raw 失败。两位置例为
$v_2^{*,\rm raw}=K_{21}y_1/\kappa_2$、
$v_2^{*,\rm src}=K_{21}y_1/\kappa_1$。

PSD 核允许负的非对角值。正行和不自动给 row 对角不超过 $1$：线性特征 $\phi_1=(1,-1)$、$\phi_2=(-2,1)$ 给 $\kappa_2=5,K_{21}=-3$，raw 第二行和为 $2$，对角为 $5/2$。指数核处处为正，两种 row 对角才都在 $(0,1]$。（[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md) §5.3）

### F.4.3 双头分数与分母接口

指数核 source 分数是
$$
\lambda_s^{\rm self}=\log\kappa_s=z_s^\top Gz_s,\qquad
\widetilde h_{ts}=z_t^\top Gz_s-\lambda_s^{\rm self},\qquad
e^{\widetilde h_{ts}}=K_{ts}/\kappa_s.
\tag{F.15}
$$
所以 $\widetilde h_{tt}=0$。预测头读取 $s\le t$；目标头在实际位置 $s>1$ 携带来源 $j=s-1$ 的键和标签 $x_s=y_j$，首位置携带零分数、零值边界。两个 softmax 分母都是
$$
1+\sum_{j<t}e^{\widetilde h_{tj}}.
$$
source 求和头实现 $\mathsf Q_T$，匹配 softmax 实现 $D_{Z,T}^{-1}\mathsf Q_T$。

若去掉来源修正但保留零分数边界，负头自项质量变为 $\kappa_t$，正头边界质量仍为 $1$，一般不匹配。实现 row(raw) 须实际提供共同分母或匹配边界质量。完整 prepared token 与 Q/K/V 构造接实现章。（[F11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/07_realization.md)，IMP-01–03；[F05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/appendix_core.tex) 附录 A.1）

## F.5 direct/lifted、层迭代与在线更新

### 定理 F-REP3：相同标量权重的逐层读出等价

direct 使用 (F.6)。lifted 使用同一组标量权重和步长：
$$
u_t^{(\ell+1)}=u_t^{(\ell)}
-\eta\sum_{s\le t}\mathsf A_{T,ts}u_s^{(\ell)}
+\eta\sum_{s<t}\mathsf A_{T,ts}z_{s+1}.
\tag{F.16}
$$
若 $v_t^{(0)}=\Pi_xu_t^{(0)}$ 对每个位置成立，则
$$
v_t^{(\ell)}=\Pi_xu_t^{(\ell)}\quad\text{对全部 }t,\ell.
\tag{F.17}
$$
该等价不需要正对角、可实现性或层收敛。（[F06](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/01_representation.md)，REP-02；[F01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/02_framework.tex)，Theorem 1）

**证明。** 对 lifted 更新施加线性 $\Pi_x$。标量权重与投影交换，且 $\Pi_xz_{s+1}=y_s$，故得到与 direct 完全相同的递推。匹配初值给归纳起点，逐层代入得到结论。两条迭代若都收敛，取极限后固定点第一块仍相同。证毕。

应用时必须匹配查询状态、核特征、来源和行尺度、掩码、步长、标签移位与初始化投影。若改变输出通道会反馈改变 Q/K、分母或归一化操作，须另证每层产生相同标量权重。lifted 第二块是否等于已观察的 $x_t$ 并非本定理结论。

### F.5.1 两种迭代及两个初始化

| 对象 | 状态与空间 | 一步使用的信息 | 数学形式 |
| --- | --- | --- | --- |
| 固定前缀层求解 | $V^{(\ell)}\in\mathbb R^{T\times d}$ | 同一已有前缀 | Richardson，(F.7) |
| 隐式在线 Kaczmarz | $W_i\in\operatorname{HS}(\mathcal H,\mathbb R^d)$ | 第 $i$ 个标签揭晓后 | (F.12)，标准增益 $1$ |
| 重放 | $W^{[k]}$ | 已揭晓样本 $i_k$ | 改变投影次数、次序，不等同原单遍固定点 |

固定点序列的读出与在线更新等价，不意味着一层就是一次新标签更新。$\eta$ 不等于在线增益 $\omega_i$。若另改在线算法为
$$
W_i=W_{i-1}+\omega_i
\frac{(h_i-W_{i-1}\phi_i)\phi_i^*}{\kappa_i},
$$
$\omega_i\ne1$ 时通常不再一次满足当前约束，也不再直接对应 (F.7) 的固定点；必须重新给出方程或实现接口。（[F02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) §1.8；[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-02/03）

改变层初值 $V^{(0)}$ 只改变求解起点。另设非零在线先验 $W_0$ 则引入新的因果右端：
$$
\kappa_tc_tv_t^{*,W_0}
=W_0\phi_t+\sum_{s<t}K_{ts}c_s(y_s-v_s^{*,W_0}).
\tag{F.18}
$$
这由展开 $W_{t-1}=W_0+\sum_{s<t}c_sr_s\phi_s^*$ 直接得到。其矩阵右端新增第 $t$ 行 $d_tW_0\phi_t$，与改变 $V^{(0)}$ 不同。（[F09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/04_prediction.md)，PRED-05）

### 定理 F-TAR3：Richardson 与优化刻画

固定点是强凸可行性损失
$$
\mathcal L_{\rm feas}(V)=\tfrac12\|\mathsf A_TV-\mathsf b_T\|_F^2
\tag{F.19}
$$
的唯一极小点，最小值为零。但其梯度是
$\mathsf A_T^*(\mathsf A_TV-\mathsf b_T)$，而实际层更新使用
$\mathsf A_TV-\mathsf b_T$。

单输出仿射场 $v\mapsto\mathsf A_Tv-b$ 是欧氏势的梯度当且仅当 $\mathsf A_T$ 对称；它可在某个固定正定内积中成为梯度当且仅当 $\mathsf A_T$ 可在实数域对角化且特征值为实数。非平凡 source 矩阵 $\mathsf Q_T\ne I_T$ 不满足后一条件。（[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-05/06）

**证明。** 按列求导，Hessian 为 $\mathsf A_T^*\mathsf A_T$。可逆性给
$$
u^*\mathsf A_T^*\mathsf A_Tu
\ge\sigma_{\min}(\mathsf A_T)^2\|u\|^2>0\quad(u\ne0).
$$
所以强凸，唯一残差为零的 $V=\mathsf A_T^{-1}\mathsf b_T$ 是极小点。

若 $\nabla\Psi(v)=\mathsf A_Tv-b$，Hessian 为 $\mathsf A_T$，必须对称；反向取 $\Psi(v)=\tfrac12v^*\mathsf A_Tv-b^*v$。固定内积 $\langle u,v\rangle_{H_0}=u^*H_0v$、$H_0\succ0$ 下，需要 $H_0\mathsf A_T$ 对称，等价于 $H_0^{1/2}\mathsf A_TH_0^{-1/2}$ 对称，故矩阵可实对角化。反向若 $\mathsf A_T=S_0\Lambda S_0^{-1}$ 且 $\Lambda$ 实对角，取 $H_0=S_0^{-\top}S_0^{-1}$。source 的全部特征值为 $1$，可对角化会迫使 $\mathsf Q_T=I_T$。证毕。

可行性损失为零只说明因果方程已解完，不等于物理预测残差为零。下一节给出原稿对此的严格反例。

## F.6 有效目标的可实现性与预算接口

### F.6.1 有限约束与同一个全程表示

给定有限样本，存在共同 $W_h$ 实现 $W_h\phi_i=h_i$，当且仅当每条特征关系都被目标保留：
$$
\sum_i a_i\phi_i=0\quad\Longrightarrow\quad\sum_i a_ih_i=0.
\tag{F.20}
$$
**证明。** 必要性来自线性性。充分性由定义
$W_h(\sum_i a_i\phi_i)=\sum_i a_ih_i$ 得到；(F.20) 保证不依赖系数表示。它在有限维跨度上自动有界，向正交补取零便得到有限秩 HS 延拓。等价地，在有限跨度正交坐标中以 $\Phi$ 的各行记录特征，以 $Z$ 的列构成 $\ker\Phi^*$ 的基，则相容性等价于 $Z^*Y_h=0$，其中 $Y_h$ 按行堆叠有效标签。证毕。（[F08](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/03_compatibility.md)，CMP-02）

每个有限前缀可插值不保证一个全程有限范数表示。例如 $\mathcal H=\ell^2$、$\phi_i=e_i$、$h_i=1$ 时，有限前缀均可插值，但全程线性泛函的系数将恒为 $1$，不平方可和，故不存在有界表示。无限时间预算必须使用同一个 $W_h$，不能每个前缀换一个比较算子而沿用同一个能量常数。

指数核在两两相异有限输入上严格正定，所以可以插值任意有限目标。完整证明如下：若
$$
\sum_{i,j}a_ia_j e^{w_i^\top w_j}
=\sum_{m\ge0}\frac1{m!}\left\|\sum_i a_iw_i^{\otimes m}\right\|^2=0,
$$
每个非负项均为零，因此对任意多项式 $f$，$\sum_i a_if(w_i)=0$。固定 $j$，取
$$
f_j(w)=\prod_{i\ne j}
\frac{\langle w-w_i,w_j-w_i\rangle}{\|w_j-w_i\|^2}.
$$
它在 $w_j$ 上为 $1$，在其他点上为 $0$，故 $a_j=0$。于是 Gram 正定，逆矩阵给出有限核展开插值。该有限点结论没有给前缀插值范数的统一上界。（[F08](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/03_compatibility.md)，CMP-06）

### F.6.2 raw 的全域边界、有限壳与衰减方向条件

在白化坐标 $w=Rz$ 中令 $\widetilde B=BR^{-1}$。source 目标是 $\widetilde Bw$，raw 目标是
$$
h(w)=e^{\|w\|^2}\widetilde Bw.
\tag{F.21}
$$
若 $B\ne0$，raw 目标在整个 $\mathbb R^n$ 上没有有限 Fock 表示；在有限个固定能量壳上则可表示。（[F02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) §2.6）

**证明。** 选单位 $u$ 使 $\widetilde Bu\ne0$。任意有界表示 $W$ 满足
$$
\|W\phi(R^{-1}tu)\|\le\|W\|_{\rm op}e^{t^2/2},
$$
但要求的目标范数是 $|t|e^{t^2}\|\widetilde Bu\|$，随 $|t|\to\infty$ 违反该界。若同一非零输出直线上有无穷相异约束点并有有限聚点，一变量解析恒等定理将约束延拓到整条直线，仍产生同一矛盾。

反向，若只需在有限能量壳 $\|w\|^2=r_j^2$ 上表示，选有限多项式 $p_0$ 使 $p_0(r_j^2)=e^{r_j^2}$。有限阶 Fock 多项式 $p_0(w\cdot w)\widetilde Bw$ 在全部这些壳上恰等于目标，且范数有限。允许再加入原点，因为目标在那里为零。证毕。

另一个已给出完整条件的边界是：设 $w_t=\rho_t\xi_t\ne0$、$\rho_t\to0$，$D_{\rm dir}$ 为单位方向 $\xi_t$ 的尾积累集；要求**每个实际方向** $\xi_t\in D_{\rm dir}$，且存在 $u\in D_{\rm dir}$ 使 $\widetilde Bu\ne0$。则 raw 同样没有共同 Fock 表示。（[F02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) §2.6）

**证明。** 假设有限范数函数 $F$ 实现全部 raw 标签，复化后令
$$
\mathcal F(w)=F(w)-e^{w\cdot w}\widetilde Bw
=\sum_{j\ge0}\mathcal F_j(w),
$$
其中 $\mathcal F_j$ 为 $j$ 次齐次多项式。该函数在原点解析，且 $\mathcal F(w_t)=0$。由 $w_t\to0$ 得 $\mathcal F_0=0$。假设低于 $j$ 次的项已在 $D_{\rm dir}$ 上为零；因每个实际 $\xi_t$ 都在该集合内，低阶项也在每个采样方向上为零。因此
$$
0=\rho_t^{-j}\mathcal F(\rho_t\xi_t)
=\mathcal F_j(\xi_t)+O(\rho_t).
$$
余项在单位球上一致，因为函数在原点解析。对任意 $u\in D_{\rm dir}$ 取 $\xi_{t_k}\to u$ 的尾子列，得 $\mathcal F_j(u)=0$。逐阶归纳后，全部齐次项在 $u$ 上为零，故整条复直线的 $\mathcal F(tu)$ 恒为零。选取非零输出的 $u$，又回到前述增长矛盾。证毕。

一般多变量点集有聚点不足以提供直线解析延拓；任意有界或任意稳定轨道不能直接套用最后这条方向回归命题。

### 命题 F-CMP：原稿有界二阶 raw 反例

取 $x_0=1,x_1=2$、$x_{t+1}=-x_t-x_{t-1}$，齐次线性核，raw 规则。三个状态对
$$
a=(2,1),\quad b=(-3,2),\quad c=(1,-3)
$$
周期重复，标签为 $-3,1,2$，自核为 $5,13,10$。每个固定前缀在 $\eta=1/13$ 下层收敛，但固定点物理残差满足
$$
4r_{3j+2}+10r_{3j+3}=18,\qquad
\lim_{t\to\infty}r_t=9/7.
\tag{F.22}
$$
这是已完成的原始机制例，保留它不意味着重启特殊周期研究。（[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)，Proposition 2；[F05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/appendix_core.tex)，counterexample）

**证明。** 层传播对角依次为 $8/13,0,3/13$，模均小于 $1$，所以固定前缀收敛（定理 F-DEP1）。特征满足 $a+b+c=0$，raw 有效标签却是 $-15,13,20$，和为 $18\ne0$，因而不可实现。

进入周期前记列参数为 $w$，当期残差为 $\rho_1,\rho_2,\rho_3$。由逐步 raw 读出和更新，
$$
w^\top a=-15-5\rho_1,\quad
w^\top b=13+4\rho_1-13\rho_2,\quad
w^\top c=20+\rho_1+9\rho_2-10\rho_3.
$$
三式相加即得 $4\rho_2+10\rho_3=18$。一周期更新为仿射映射，其线性部分是 $P_cP_bP_a$。二维正交直线投影给
$$
\|P_cP_bP_a\|_{\rm op}\le\|P_bP_a\|_{\rm op}
=|a^\top b|/(\|a\|\|b\|)=4/\sqrt{65}<1.
$$
故周期起点参数收敛到唯一仿射固定点，各相位残差亦收敛。稳态总增量为零，即
$\rho_1a+\rho_2b+\rho_3c=0$。$a,b$ 线性无关，三向量唯一关系是等系数关系，所以三个残差同为 $\rho$。由 $14\rho=18$ 得 $9/7$。证毕。

### 定理 F-EN：一般有效目标的投影能量

假设同一个 $W_h\in\operatorname{HS}(\mathcal H,\mathbb R^d)$ 实现全部 $h_i$，使用 (F.12) 的单位在线增益，允许任意 HS 先验 $W_0$。本条的物理残差按该先验的更新前读出定义为 $r_i=y_i-W_{i-1}\phi_i/(\kappa_ic_i)$；$W_0=0$ 时就是原零先验因果固定点残差。令 $E_i^h=W_h-W_i$，则
$$
E_i^h=E_{i-1}^hP_i,
$$
$$
\sum_{i=1}^N\kappa_i c_i^2\|r_i\|^2
=\sum_{i=1}^N\frac{\|\delta_i\|^2}{\kappa_i}
=\|W_h-W_0\|_{\rm HS}^2-\|W_h-W_N\|_{\rm HS}^2.
\tag{F.23}
$$
**证明。** 可实现性给 $\delta_i=E_{i-1}^h\phi_i$，代入更新得投影递推。分解
$E_{i-1}^h=E_{i-1}^hP_i+E_{i-1}^h(I-P_i)$，两项在 HS 内积下正交，故一次能量下降为
$$
\|E_{i-1}^h\nu_i\|^2
=\|\delta_i\|^2/\kappa_i
=\kappa_ic_i^2\|r_i\|^2.
$$
逐步望远镜求和即得。证毕。（[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-03；[F09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/04_prediction.md)，PRED-01 的同一投影论证）

source 取 $W_h=W_g,c_i=1/\kappa_i$，得到后续 L1 章使用的接口
$$
\sum_{i=1}^N\frac{\|r_i\|^2}{\kappa_i}
=\|W_g-W_0\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2.
\tag{F.24}
$$
$\kappa_i\le\kappa_{\max}$ 时，原单位平方和不超过
$\kappa_{\max}\|W_g-W_0\|_{\rm HS}^2$，所以 $r_i\to0$，前缀平均平方误差为 $O(1/N)$。raw 对应的左端是 $\sum_i\kappa_i\|r_i\|^2$，比较算子必须是 $W_h$。若仍以物理 $W_g$ 为参照，raw 的正确递推为
$$
E_i=E_{i-1}P_i+\left(\frac1{\kappa_i}-1\right)y_i\phi_i^*,
\tag{F.25}
$$
将 raw 更新及 $W_g\phi_i=y_i$ 代入即可验证。后续 L1 章统一说明平均、末步、相对误差及预算余量的区别。

**原稿 Corollary 1。** 对有限 $r_{\rm AR}$ 阶线性递推，拼接
$\zeta_t=(x_t,\ldots,x_{t-r_{\rm AR}+1})$。若 $\|\zeta_t\|\le R_0$，取仿射特征 $(1,\zeta_t)$，其表示矩阵为
$(0,[A_1\cdots A_{r_{\rm AR}}])$，自核不超过 $1+R_0^2$，范数平方为 $\sum_j\|A_j\|_F^2$。零初始化的 (F.24) 直接给
$$
\sum_{t\ge1}\|r_t\|^2
\le(1+R_0^2)\sum_{j=1}^{r_{\rm AR}}\|A_j\|_F^2.
\tag{F.26}
$$
常数特征保证零状态也有正自核，轨道有界性仍须由具体系统和初态核验。（[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)，Corollary 1；[F09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/04_prediction.md)，PRED-03）

## F.7 共享二阶几何的完整分类与全族预算

### 定理 F-GEO1：欧氏限制、块度量与白化

伴随矩阵满足
$$
C^\top C=I_{2d}\iff A_1=0,\quad A_2\in O(d).
\tag{F.27}
$$
$G_\tau$ 的特征值为 $1+\tau$ 与 $1-\tau$，各重数 $d$，故正定当且仅当 $|\tau|<1$。在该范围，
$$
G_\tau^{-1}=\frac1{1-\tau^2}
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix},
$$
$$
(1-|\tau|)\|z\|^2\le z^\top G_\tau z
\le(1+|\tau|)\|z\|^2.
\tag{F.28}
$$
若 $C^\top G_\tau C=G_\tau$，则
$O=G_\tau^{1/2}CG_\tau^{-1/2}$ 为欧氏正交矩阵，轨道的 $G_\tau$ 能量守恒。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-01/02）

**证明。** 直接相乘：
$$
C^\top C=
\begin{pmatrix}
A_1^\top A_1+I_d&A_1^\top A_2\\
A_2^\top A_1&A_2^\top A_2
\end{pmatrix}.
$$
左上块等于 $I_d$ 迫使 $A_1=0$，右下块给 $A_2\in O(d)$；反向代入即得。对 $z=(u,v)$，
$$
z^\top G_\tau z
=\frac{1+\tau}{2}\|u+v\|^2+\frac{1-\tau}{2}\|u-v\|^2.
$$
和、差子空间给出两组特征值、正定范围和范数等价；分块相乘验证逆矩阵。最后
$$
O^\top O=G_\tau^{-1/2}C^\top G_\tau CG_\tau^{-1/2}=I,
$$
且 $z_{t+1}^\top G_\tau z_{t+1}=z_t^\top G_\tau z_t$。迭代守恒式并用范数等价，得到物理轨道有界。证毕。

### 定理 F-GEO2：共享 $G_\tau$ 的全部伴随系统

固定 $d\ge1,|\tau|<1$。则
$$
C^\top G_\tau C=G_\tau
\iff A_2=Q\in O(d),\qquad A_1=\tau(Q-I_d).
\tag{F.29}
$$
这是固定 $G_\tau$ 下全部伴随系统的充要分类，无需额外频率或初态假设。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-03；[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)，Theorem 3）

**证明。** 四块乘法为
$$
C^\top G_\tau C=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d&(A_1^\top+\tau I_d)A_2\\
A_2^\top(A_1+\tau I_d)&A_2^\top A_2
\end{pmatrix}.
\tag{F.30}
$$
必要性：右下块给 $A_2^\top A_2=I_d$，方阵 $A_2$ 可逆，写为 $Q\in O(d)$。右上块给
$(A_1^\top+\tau I_d)Q=\tau I_d$，右乘 $Q^\top$ 再转置得到 $A_1=\tau(Q-I_d)$。

充分性：代入该形式，右下块为 $I_d$，右上块为 $\tau Q^\top Q=\tau I_d$，左下块是其转置。左上块超出 $I_d$ 的部分为
$$
\tau^2(Q^\top-I_d)(Q-I_d)+\tau^2(Q^\top+Q-2I_d)
=\tau^2(2I_d-Q^\top-Q)+\tau^2(Q^\top+Q-2I_d)=0.
$$
所以四块恰好等于 $G_\tau$。证毕。

固定 $\tau$ 时度量不依赖未知 $Q$。$\tau\ne0,Q\ne I_d$ 时 $A_1\ne0$，而 $A_2$ 总可逆，所以两条 lag 系数均非零。对 $\tau\ne0$，
$$
\exists b_0\in\mathbb R:\ A_1=b_0A_2
\iff Q\in\{I_d,-I_d\}.
\tag{F.31}
$$
确实 $(\tau-b_0)Q=\tau I_d$ 迫使 $Q$ 为标量单位阵，正交性使标量只能为 $\pm1$；反向分别取 $b_0=0,2\tau$。当 $\tau=0$ 时所有 $Q$ 都有 $A_1=0$；当 $d=1$ 时 $O(1)=\{1,-1\}$，成比例对全族成立。

### 定理 F-GEO3：全族公共对称不变型只差一个标量

若实对称 $H_{\rm com}$ 对**每个** $Q\in O(d)$ 都满足
$$
C_Q^\top H_{\rm com}C_Q=H_{\rm com},\qquad
C_Q=\begin{pmatrix}\tau(Q-I_d)&Q\\I_d&0\end{pmatrix},
$$
则 $H_{\rm com}=\rho_0G_\tau$，其中 $\rho_0\in\mathbb R$；正定当且仅当 $\rho_0>0$。量词是整族，不是单个固定系统。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-05）

**证明。** 写
$$
H_{\rm com}=\begin{pmatrix}S_0&T_0\\T_0^\top&U_0\end{pmatrix}.
$$
取 $Q=I_d$，推进器交换两块，得到 $U_0=S_0$、$T_0=T_0^\top$。一般 $Q$ 的右下块给 $Q^\top S_0Q=S_0$。对角符号变换迫使所有非对角元为零，坐标置换迫使全部对角元相同，所以 $S_0=\rho_0I_d$。右上块等式随后化为
$$
(T_0-\rho_0\tau I_d)(Q-I_d)=0\quad\text{对全部 }Q.
$$
取 $Q=-I_d$ 得 $T_0=\rho_0\tau I_d$，于是结论成立。反向由 F-GEO2 得出，正定性由 $G_\tau\succ0$ 得出。证毕。

单个 $d=1,Q=1$ 只有交换推进器，每个
$\begin{pmatrix}a_{\rm com}&b_{\rm com}\\b_{\rm com}&a_{\rm com}\end{pmatrix}$ 都是不变型，$a_{\rm com}>|b_{\rm com}|$ 时正定。因此固定系统的不变型空间可以多维。

### 命题 F-GEO4：结构化等距缺陷与共同尺度

在已满足 $A_1=\tau(A_2-I_d)$ 的子族内，令
$\Delta_{\rm geom}=A_2^\top A_2-I_d$，则
$$
C^\top G_\tau C-G_\tau
=\begin{pmatrix}\tau I_d\\I_d\end{pmatrix}
\Delta_{\rm geom}\begin{pmatrix}\tau I_d&I_d\end{pmatrix}
=\begin{pmatrix}
\tau^2\Delta_{\rm geom}&\tau\Delta_{\rm geom}\\
\tau\Delta_{\rm geom}&\Delta_{\rm geom}
\end{pmatrix}.
\tag{F.32}
$$
**证明。** (F.30) 右下块缺陷是 $\Delta_{\rm geom}$，右上块缺陷是
$\tau(A_2^\top A_2-I_d)$，左下由转置得到。左上块除去 $\tau^2$ 后是
$$
(A_2^\top-I_d)(A_2-I_d)+(A_2^\top+A_2-2I_d)
=A_2^\top A_2-I_d.
$$
合并四块即得。该公式要求先有所述系数关系，不适用于任意二阶系数。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-04）

已有共同尺度族为 $A_1=a\tau(Q-I_d), A_2=a^2Q$、$a>0$。令
$D_a=\operatorname{diag}(aI_d,I_d)$，则
$$
C_{a,Q}=aD_aC_{1,Q}D_a^{-1},\qquad
G_{\tau,a}=D_a^{-\top}G_\tau D_a^{-1},
$$
$$
C_{a,Q}^\top G_{\tau,a}C_{a,Q}=a^2G_{\tau,a}.
\tag{F.33}
$$
第一式直接分块相乘；代入第一式并用守恒式得到第三式。所以每步平方能量乘 $a^2$，全部模态模长为 $a$：$a<1$ 为共同阻尼，$a=1$ 为守恒。此处对应度量是 $G_{\tau,a}$，不能把结论改写为 $C_{a,Q}^\top G_\tau C_{a,Q}=G_\tau$。（[F15](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/consolidation_2026-12-12/unified_noiseless/source_context/03_CKD_Foundations.md)，T0-GEO）

### 定理 F-GEO5：对未知 $Q$ 一致的精确目标范数

令 $B_Q=[\tau(Q-I_d)\ Q]$。有
$$
B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2}.
\tag{F.34}
$$
所以实际指数核 $G=G_\tau$ 的指定目标
$W_g=B_QG_\tau^{-1/2}\pi_1$ 满足
$$
\|W_g\|_{\rm HS}^2=\frac d{1-\tau^2}.
\tag{F.35}
$$
实际核若为 $G=\beta G_\tau$，范数改为 $d/[\beta(1-\tau^2)]$。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-06；[F12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md) §3.1–3.2）

**证明。** 利用逆矩阵公式，
$$
B_QG_\tau^{-1}
=\frac1{1-\tau^2}
[-\tau I_d\quad(1-\tau^2)Q+\tau^2I_d].
$$
右乘 $B_Q^\top$，分子是
$$
-\tau^2(Q^\top-I_d)
+\big((1-\tau^2)Q+\tau^2I_d\big)Q^\top=I_d.
$$
得到 (F.34)，取迹并用 F-REP2 得 (F.35)。温度情形由
$(\beta G_\tau)^{-1}=\beta^{-1}G_\tau^{-1}$ 得出。证毕。

### 推论 F-GEO6：三种尺度预算

非零初态令 $s_\tau=\sqrt{z_1^\top G_\tau z_1}>0$，并定义
$\bar z_t=z_t/s_\tau,\bar y_t=y_t/s_\tau$。
核函数固定为 $K_G(z,z')=e^{z^\top G_\tau z'}$。从零在线初值分别在原尺度数据与共同缩放数据运行 source，或取 matched row(source) 的精确固定点，则：

| 实际运行与输出 | 自核 | 平方残差预算 |
| --- | --- | --- |
| 原尺度输入与标签，输出 $v_t^*$ | $e^{s_\tau^2}$ | $\sum_t\Verty_t-v_t^*\Vert^2\le e^{s_\tau^2}d/(1-\tau^2)$ |
| 单位能量输入与标签，输出 $\bar v_t^*$ | $e$ | $\sum_t\Vert\bar y_t-\bar v_t^*\Vert^2\le ed/(1-\tau^2)$ |
| 将第二种输出乘回 $s_\tau$ | 沿用第二种运行 | $\sum_t\Verty_t-s_\tau\bar v_t^*\Vert^2\le s_\tau^2ed/(1-\tau^2)$ |

**证明。** 守恒性给原尺度能量 $s_\tau^2$、归一化能量 $1$，故两条运行的自核如表。输入和标签共同缩放仍满足 $\bar y_t=B_Q\bar z_t$，因此同一个 $W_g$ 实现归一化标签。将各自自核与 (F.35) 代入 (F.24) 得前两行。第三行误差等于 $s_\tau(\bar y_t-\bar v_t^*)$，平方求和得到结论。证毕。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-07；[F12](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md) §3.3）

三行不是同一条算法误差的三种改写。其 source 权重满足
$$
e^{z_t^\top G_\tau z_s-s_\tau^2}
=\left(e^{\bar z_t^\top G_\tau\bar z_s-1}\right)^{s_\tau^2},
$$
所以改变输入尺度通常改变核矩阵和在线路径，一般
$v_t^*\ne s_\tau\bar v_t^*$。输入缩放也不同于另改实际 $G$；若改 $G$，须重新计算 $W_g$ 与范数。

### F.7.1 退化条件与量词边界

| 条件 | 准确含义 |
| --- | --- |
| $\tau=0$ | $G_0=I$、$A_1=0,A_2=Q$，分类与预算仍成立，奇偶子序列解耦 |
| $Q=I_d$ | $A_1=0$，推进器交换两块，仍属共享族 |
| $\tau\ne0,Q\ne I_d$ | 两个系数均非零；初态仍可能只激励小不变空间 |
| $z_1=0$ | 状态标签全零，指数自核 $1$，零初值预测全零；单位能量归一无定义 |
| $\vert\tau\vert=1$ | 度量奇异，逆与范数等价失效，现有预算常数不适用 |
| $\vert\tau\vert\to1$ | 条件数 $(1+\vert\tau\vert)/(1-\vert\tau\vert)$ 与目标范数发散，固定参数定理不给跨边界统一界 |
| 固定单个 $Q$ | 不变型空间可多维；一维性要求整个 $O(d)$ 族 |
| 实际 $G\ne G_\tau$ | 轨道仍可能有界，source L1 可用；恒自核和 $d/(1-\tau^2)$ 须按实际 $G$ 重查 |
| 一般二阶系数 | 拼接与目标公式适用；共享守恒几何须另满足其充要条件 |

端点可真实增长：$d=1,\tau=1,Q=-1$ 的特征方程为
$(\lambda+1)^2$，某些初态产生交替符号的线性增长。原稿 Corollary 2 取 $0<|\tau|<1$ 强调非平凡两 lag；代数定理允许 $\tau=0$，正定理论始终要求 $|\tau|<1$。（[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，参数边界）

## F.8 固定前缀精确求解与 source 层数

### 定理 F-DEP1：对所有初值收敛的充要条件

固定有限 $T$、下三角 $\mathsf A_T$ 且 $\mathsf A_{T,tt}>0$，实步长 $\eta$。下列等价：

1. 每个初值 $V^{(0)}$ 的层迭代都趋于唯一 $V^*$；
2. $\rho(\mathsf M_{T,\eta})<1$；
3. $0<\eta<2/\max_{t\le T}\mathsf A_{T,tt}$。

精确误差恒等式为
$$
V^{(L)}-V^*=\mathsf M_{T,\eta}^{\,L}(V^{(0)}-V^*).
\tag{F.36}
$$
对任意固定矩阵范数及 $0<\epsilon_\rho<1-\rho$，存在
$C_{\rm depth}=C_{\rm depth}(\mathsf M_{T,\eta},\|\cdot\|,\epsilon_\rho)<\infty$，使
$$
\|\mathsf M_{T,\eta}^{\,L}\|\le
C_{\rm depth}(\rho+\epsilon_\rho)^L\quad(L\ge0).
$$
常数要允许依赖谱余量，不能一般写成常数 $1$ 的 $\rho^L$ 界。（[F13](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) §2–3；[F14](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) E08；[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)，Proposition 3）

**证明。** 层更新与固定点式相减，归纳得到 (F.36)。对所有初误差趋零等价于有限矩阵幂趋零。若幂趋零，每个特征向量方向都趋零，故全部特征值模小于 $1$。反向在 Jordan 形式中，每个块的幂是有限阶多项式乘 $\lambda^L$，当 $|\lambda|<1$ 时趋零；零特征值块在有限步后归零。因此幂趋零等价于谱半径小于 $1$。

下三角矩阵的特征值是 $1-\eta\mathsf A_{T,tt}$，同时满足其模小于 $1$ 等价于所述正步长区间。Jordan 多项式可被稍大的底数 $\rho+\epsilon_\rho$ 吸收，有限多个块及固定换基矩阵给出带依赖的 $C_{\rm depth}$。证毕。

source 的阈值为 $0<\eta<2$。正核两个 row 版本的对角在 $(0,1]$，标准从位置 $1$ 开始的前缀第一对角恰为 $1$，故全初值精确阈值也为 $0<\eta<2$。raw 的阈值为 $0<\eta<2/\max_t\kappa_t$。这些都是固定 $T$ 的结论。

### 定理 F-DEP2：任意初值 $T$ 层、零初值 $T-1$ 层

source 取 $\mathsf A_T=\mathsf Q_T,\eta=1$，令
$\mathsf M_T=I_T-\mathsf Q_T$。则
$$
\mathsf M_T^T=0,\qquad V^{(T)}=V^*
\quad\text{对任意初值}.
\tag{F.37}
$$
若 $V^{(0)}=0$，则
$$
V^{(T-1)}=V^*,\qquad
v_t^{(L)}=v_t^*\quad\text{只要 }L\ge t-1.
\tag{F.38}
$$
$T=1$ 时零初值即固定点，所需层数为 $0$。零初值有显式有限和
$$
V^{(L)}=-\sum_{j=1}^{\min(L,T-1)}\mathsf M_T^jY,\qquad
V^*=-\sum_{j=1}^{T-1}\mathsf M_T^jY,
\tag{F.39}
$$
空和按零计。（[F13](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) §4；[F14](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) E08）

**证明。** source 对角为 $1$，所以 $\mathsf M_T$ 严格下三角。其 $j$ 次幂的非零项须对应
$t>i_1>\cdots>i_{j-1}>s$，只能在 $t-s\ge j$ 时出现。$j=T$ 时不存在这些位置，故 $\mathsf M_T^T=0$，由 (F.36) 得任意初值结论。

零初值误差为 $-\mathsf M_T^LV^*$。当 $L=T-1$，矩阵仅可能在 $(T,1)$ 非零，而严格过去条件给 $v_1^*=0$，故误差为零。对子前缀 $1,\ldots,t$ 用相同论证即得逐位置层数。最后更新可写为
$V^{(L+1)}=\mathsf M_TV^{(L)}-\mathsf M_TY$；从零初值展开得到 (F.39)，超过 $T-1$ 的幂均为零。证毕。

### F.8.1 锐性与中间层暂态

合法常值轨道 $x_t=\alpha\ne0$ 在指数核下有 $K_{ts}=\kappa$，source 每个允许条目为 $1$，固定点为
$$
V^*=(0,\alpha,\ldots,\alpha)^\top.
$$
令 $\mathsf U_T=\mathsf Q_T-I_T$，它是严格下三角全 $1$ 阵。选择严格中间指标的计数给
$$
(\mathsf U_T^j)_{ts}=\binom{t-s-1}{j-1}\quad(j\ge1,t>s).
$$
因 $\mathsf M_T=-\mathsf U_T$，零初值末位误差为
$$
v_T^{(L)}-v_T^*
=(-1)^{L+1}\binom{T-2}{L}\alpha,
\qquad T\ge2,\ L\ge0,
\tag{F.40}
$$
超出范围的二项式为零。$L\ge1$ 时，将第 $T$ 行对 $s=2,\ldots,T-L$ 求和，应用 hockey-stick 恒等式得到该式；$L=0$ 直接由初值核对。

所以 $L=T-2$ 仍可不精确，$T-1$ 的一般零初值上界是锐的。若任意初值的初误差仅第一位置非零，则
$(\mathsf M_T^{T-1})_{T1}=(-1)^{T-1}\ne0$，一般初值的 $T$ 层界也锐。同时中间二项式可以很大，有限终止不保证每层误差收缩。（[F13](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) §6；[F11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/07_realization.md)，IMP-06）

源文中的两个最大值层号要分开：$T=64$ 时，单个幂元素的最大值
$\binom{62}{31}$ 出现在 $\mathsf U_T^{32}$ 的 $(64,1)$ 元；零初值末位误差的同一数值出现在 $L=31$。本节仅保留精确代数，浮点效应由精度章处理。

matched row(source) 一般不有限终止。两位置 source 矩阵
$\begin{pmatrix}1&0\\c_0&1\end{pmatrix}$、$c_0>0$ 的第二位固定点为 $c_0y_1$。零初值 source 一层到达它；row(source) 则有
$$
v_2^{(L)}-v_2^*
=-c_0y_1\left(\frac{c_0}{1+c_0}\right)^L,
$$
$c_0y_1\ne0$ 时任何有限层都不精确。该式由第二行误差传播直接归纳。固定点相同不能继承 source 幂零性。（[F02](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/inputs/02_CKD_Current_Theory_Snapshot.md) §5.4；[F07](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/02_targets.md)，TAR-04）

### F.8.2 新标签数、前缀与层数的对接

任意精确有限层输出都有
$$
y_T-v_T^{(L)}
=\underbrace{y_T-v_T^*}_{\text{固定点预测误差}}
+\underbrace{v_T^*-v_T^{(L)}}_{\text{固定前缀求解误差}}.
\tag{F.41}
$$
固定 $T$ 后加深控制第二项；增加 $N$ 的学习理论控制第一项和 $W_N$。source 零初值路径 $T=N+1,L=T-1=N$ 使求解误差精确为零。这里 $L=N$ 是一种充分计算选择，不意味着层数与新标签属于同一资源。

共享族中，在单位能量数据、实际 $G_\tau$、精确准备字段、source 求和头、$\eta=1,V^{(0)}=0$ 条件下，几何预算给 $\bar r_T\to0$，F-DEP2 给
$$
\|v_T^{(T-1)}-\bar x_{T+1}\|\longrightarrow0.
\tag{F.42}
$$
保守选择原稿 $L=T$ 同样成立。层参数依赖 $d,\tau$ 和规定准备方式，不依赖未知 $Q$；预处理仍读取数据并用初态计算能量尺度。这是每个前缀选相应深度的网络族，不是固定深度对任意长度的结论。（[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)，Corollary 2；[F10](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/05_geometry.md)，GEO-08；[F11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/07_realization.md)，IMP-05）

## F.9 原稿与旧命题的完整映射

### F.9.1 原稿九项编号结果

| 原稿编号与原标签 | 新正文落点 | 保留的条件或修正 |
| --- | --- | --- |
| Theorem 1，thm:equivalence | F-REP3 | 共同标量权重、步长、因果标签、投影匹配初值；无需收敛才能逐层等价 |
| Proposition 1，prop:attention | F.4.3；主报告完整双头实现章 | exact prepared tokens、标签移位、source 自项质量 $1$、零分数零值边界、共同分母 |
| Lemma 1，lem:target | F-TAR2、四权重表 | 有效标签与物理读出成对；raw/source 都是正交投影 |
| Proposition 2，prop:counterexample | F-CMP | 原始 $9/7$ 三周期反例、正确步长 $1/13$，保留为已证机制例 |
| Theorem 2，thm:budget | F-EN 的 source 特例；后续 L1 完整章 | 同一全程有限 HS $W_g$、更新前误差、正自核；原单位趋零另需自核上界 |
| Corollary 1，cor:porder | (F.26) | 有界拼接状态、仿射核、source；阶数记 $r_{\rm AR}$ |
| Proposition 3，prop:depth | F-DEP1、F-DEP2 | 固定前缀全初值步长条件；一般 $T$ 层、零初值 $T-1$ 层 |
| Theorem 3，thm:geometry | F-GEO2 | $G_\tau\succ0$、四块必要与充分方向、全族共享 |
| Corollary 2，cor:fixedtau | (F.42)、主报告实现章 | 非零初态、输入标签共同归一、exact source 求和、逐前缀选择深度；原稿 $0<\vert\tau\vert<1$ |

九项清单由 [F16](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/reference/original-paper.md) 核对，原件在 [F01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/02_framework.tex)、[F03](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/03_main_results.tex)、[F05](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/paper/sections/appendix_core.tex)。后续一般 L2–L4 与新数值精度定理不反向归入原始九项。

### F.9.2 REP、TAR、GEO 及紧邻接口

| 旧 ID | 新正文位置 | 内容保留方式 |
| --- | --- | --- |
| REP-01 | F-REP1 | 双向拼接、有限阶推广 |
| REP-02 | F-REP3 | direct/lifted 完整归纳与严格实现条件 |
| REP-03 | F-TAR1 | 固定点唯一、前缀一致 |
| REP-HS R1–R5 | F-REP2、(F.5)、$\Xi_0$ 定义 | Fock 规范、全域表示、范数、唯一性、伴随与二阶矩初值 |
| TAR-01 | F.4.1、F-TAR1 | 对角目标排除、因果闭式 |
| TAR-02 | F-TAR2 | 有效目标、读出、在线接口 |
| TAR-03 | F-TAR2、F-EN | 最小 HS 修正、raw/source 各自参照目标 |
| TAR-04 | F.4.2–F.4.3 | 四格、行缩放、交换子、带符号核、分母匹配 |
| TAR-05 | F-TAR3 | Richardson、欧氏与固定内积梯度判据 |
| TAR-06 | F-TAR3 | 强凸可行性损失与实际更新方向 |
| GEO-01 | F-GEO1 | 欧氏正交迫使第一 lag 为零 |
| GEO-02 | F-GEO1 | 特征值、逆、范数等价、白化、有界性 |
| GEO-03 | F-GEO2 | 充要分类、成比例条件 |
| GEO-04 | F-GEO4 | 结构化等距缺陷 |
| GEO-05 | F-GEO3 | 全族公共不变型的一维性 |
| GEO-06 | F-GEO5 | 对未知 $Q$ 一致的目标范数 |
| GEO-07 | F-GEO6 | 三种尺度预算及不同运行的区别 |
| GEO-08 | F.8.2 | 几何、预算、实现、深度的条件性拼接 |
| DEP-FIXED、B0 E08 | F-DEP1、F-DEP2 | 谱余量常数、$T/T-1$ 索引 |
| PRED-01–03 | F-EN、(F.26)；后续 L1 章 | 原预算、原单位条件、有限阶应用 |
| PRED-04–06 | 后续恢复与噪声入口章；原件 [F09](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/04_prediction.md) | 预算余量、非零先验、失配交叉项原件保全 |
| CMP-01、CMP-02、CMP-06 | F-CMP、F.6.1 | raw 反例、有限约束相容、指数核有限点严格正定 |
| CMP-03–05、CMP-07–08 | 原件 [F08](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/03_compatibility.md)、历史机制附录 | 一般周期稳态与界、已证实例和非周期边界；不重启旧专项 |
| IMP-01–07 | F.4.3、F.8、主报告实现章及原件 [F11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/07_realization.md) | prepared token、Q/K/V、边界、softmax、A5、模型对象边界 |

## F.10 实读来源与固定版本

以下 GitHub 原件均从 AlexenderSokolov/CKD_paper 的固定提交
fcf87735d7104f99476d8081290d318a2044ff94 读取，base64 解码后原字节保存于
evidence/repository/。
每份内容都以 Git blob SHA-1 独立核验；完整 URL、绝对路径、blob SHA、SHA-256 与字节数见来源清单 SOURCE_MANIFEST.json。下表保留仓库相对路径与完整 blob SHA。源文中的旧计划和候选状态保持历史，当前范围以最新 AGENTS 与 consolidation 为准。

| 编号 | 仓库路径 | Git blob SHA |
| --- | --- | --- |
| F01 | paper/sections/02_framework.tex | ce3bcfc26f663d42e324778d2f2696fd582c9c2e |
| F03 | paper/sections/03_main_results.tex | 84510ad127811b6d79281ab5c6d8c1acd4b26ebb |
| F05 | paper/sections/appendix_core.tex | 43d03e69b2aa107305f88df20084075220accea3 |
| F06 | research_materials/theory/01_representation.md | 23ffe001eda0d7e0ab0290af740506ed64441c26 |
| F07 | research_materials/theory/02_targets.md | 4c36c04a17d8eea77a210e8e912abf61a4e8aaf6 |
| F08 | research_materials/theory/03_compatibility.md | 0ace3703954ea5facd062b3d85a1e823df3a8931 |
| F09 | research_materials/theory/04_prediction.md | f41f6e7e21b3580b4dc09d06116285eddcfc4af0 |
| F10 | research_materials/theory/05_geometry.md | 027ee13fbff453d7f0a719e5306ecfcc916366b1 |
| F11 | research_materials/theory/07_realization.md | 1a7fcd9b8fcc93119245c3d937322fa779b3c198 |
| F12 | research_materials/theory_work/noiseless_swarm/A_foundations/REP-HS.md | 69d8896f3c2a69580b46da374973a54a7ec256a1 |
| F13 | research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md | 466bfc2921c7d49547ae95b61b36e18edee90fa9 |
| F16 | research_materials/reference/original-paper.md | 2815122e2428f9cde9a92cc93817cce9547c50d6 |
| 额外保全 | paper/sections/01_introduction.tex | 037cecd13d85f98196cde1e67e403137b96a496a |

本章实读内容包括 F01/F03 的原稿结果、F05 的双头和反例证明、F06/F07/F09/F10 的相关基础全文、F08 的 CMP-02/CMP-06 与原反例段、F12/F13 的主张和证明、F16 的九项映射。F11 的完整原件交实现章，其本章所用 source 分数、prepared token、双头分母和深度内容亦通过 F02 第 5 章实读核对。已实读的 F06/F07/F09/F10 正文逐字包含在给定 F15 汇编中，另以本地字符串包含关系核对。

其余实际阅读的本地来源如下；“已读汇编”不表示已读其引用的全部更早文件。

| 编号 | 本地路径（相对 /workspace/scratch/1acde6259ac6） | SHA-256 |
| --- | --- | --- |
| F02 | sources/ICML-transformer/02_CKD_Current_Theory_Snapshot.md | a379e346ecbb4bbd0a8438878cccb690bca90c32a13728bb4d8278cec23d7943 |
| F04 | work/repository_current/research_materials/consolidation_2026-12-12/02_NOISELESS_GUARANTEES.md | 3cde0856385eaa861ef9979ed3013d680f27128f3469782bc7faf03ff231b750 |
| F15 | sources/ICML-transformer/03_CKD_Foundations.md | 2422690b100ad5427295c5777392c492301b72294edf2f92c070409ffa2da28f |

F14 是
sources/extracted/CKD_Research_Handoff_2026-12-11/CKD_Research_Handoff_2026-12-11/sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md，
SHA-256 为 f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c；
本章采用 E08 的一般修正，不据其中单频专项恢复研究。

范围核对另实读 work/repository_current/AGENTS.md、START_HERE.md、consolidation 的成果总表与研究计划，均确认无噪一般理论和一般精度已完成。sources/ICML-transformer/CKD_Results_Guarantees_and_Plan_2026-12-12.md 是较早汇编，其“精度待完成”等状态不覆盖最新提交。F15 内嵌基础原件标注提交 761c1880536f94b68d014fdf7ab9cdd5c0030eb8；本章以实际读到的文本及上述固定新原件追溯，不声称读取未提供的旧 Library ZIP。
