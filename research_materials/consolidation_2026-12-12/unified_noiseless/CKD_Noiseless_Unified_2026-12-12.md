# 二阶 CKD：无噪精确求解、恢复与有限计算统一稿

**版本：2026-12-12。固定来源提交：fcf87735d7104f99476d8081290d318a2044ff94。**

这份稿件把同一研究链条写到一个地方：真实二阶系统怎样产生任务，CKD 怎样定义预测，归一化怎样改变目标，哪些条件保证预测与算子恢复，以及有限层、有限精度怎样实现这些保证。它保留定理、证明、反例、实现条件、既有实验及历史来源。

本稿作为当前无噪主线的统一阅读入口。原始证明和审稿记录按原字节保存；文中每章保留旧编号和来源。所有结论都随其适用条件一起陈述。当前成果状态依据最新仓库入口及 2026-12-12 数值专题，见[固定版本入口](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/START_HERE.md)。

## 0.1 一条贯穿全文的研究链

```mermaid
flowchart TD
  A["真实二阶系统：B、C、初态与协议"] --> B["固定实际核 G、特征 φ 与物理目标 W_g"]
  B --> C["CKD 权重与严格因果固定点"]
  C --> D["在线投影：有效标签与能量预算"]
  D --> E["L1 预测"]
  D --> F["L2 可见恢复 → L3 完整恢复 → L4 速度"]
  C --> G["固定前缀的有限层求解"]
  G --> H["误差传播、有效位数与指数范围"]
  E --> I["Attention 构造与可计算的预测保障"]
  F --> I
  H --> I
```

全文固定三类对象：

| 对象 | 数学定义 | 它回答的问题 |
| --- | --- | --- |
| **物理系统** | $x_{t+1}=A_1x_t+A_2x_{t-1}$，$B=[A_1\ A_2]$ | 真正想预测、识别什么 |
| **学习算法** | CKD 因果方程与相应在线投影 | 给定上下文后怎样得到预测 |
| **计算实现** | $L$ 个网络层、具体算术图和精度 $p$ | 用有限计算怎样逼近规定的结果 |

训练出的普通 Transformer 的机制与行为由既有冻结模型实验讨论。指定权重的 Attention 构造有逐项数学对应，两类证据在 D 章分别登记。

## 0.2 本轮整合后的成果表

| 主题 | 当前可用结论 | 使用时首先核对 |
| --- | --- | --- |
| **表示与目标** | 实际指数核的唯一全域物理表示；四权重的有效目标；因果固定点与在线投影等价 | 实际 $G$、定义域、标签时序、共同有限 HS 表示 |
| **共享几何** | $G_\tau$ 的完整伴随矩阵分类；共同尺度族；统一物理目标预算 | $\vert\tau\vert<1$、正交参数、初态尺度、核温度 |
| **L1 预测** | 精确能量恒等式；有界自核时更新前残差趋零；平均平方界 | 固定目标、source、单遍/重放协议、自核上界 |
| **L2 可见恢复** | 静态/动态分解；一般守恒有限维轨道上的可见 HS 恢复；条件性定量包络 | 真实访问顺序、实际几何、固定轨道、频谱预算 |
| **L3 完整恢复** | i.i.d. 单行重启下几乎必然与均方恢复；完整目标恢复当且仅当目标覆盖 | 同一个系统、独立新方向、保留估计器、目标覆盖 |
| **L4 恢复速度** | 真实双侧二阶矩；样本与目标低谱条件；椭球混合族全标签数界 | 分布厚度、几何尺度、目标规模、均方/RMS单位 |
| **固定前缀求解** | 一般步长判据；source 零初始化在至多 $T-1$ 层达到因果固定点 | 初值、对角、自项、严格过去；$N=T-1$ |
| **有限层与精度** | 一般深度充分界、全深度缺陷传播、显式位数与指数范围；source 强终点界 | 算术图、核尺度、状态反馈、上下溢合同 |
| **Attention 接口** | prepared token 双头逐层实现；共同分母的 row(source)；共享网络构造 | 输入准备、移位标签、边界质量、参数共享量词 |
| **既有实验** | 原控制实验、70份冻结推理权重、响应拆分与归一化对照归位 | 实验设计、模型名称、评价量及原始归档范围 |

数值稳定性与计算精度已经有一般结果，在本稿中作为已完成的无噪计算章节整理。历史特殊周期、算术端点和最优首达深度任务按原状态留档；一般充分计算条件与这些更细的最优性问题分别登记。

## 0.3 四层恢复问题怎样读

令 $E_N=W_g-W_N$，固定协议的可见闭空间为 $S$。

| 层级 | 精确问题 | 本稿对应 |
| --- | --- | --- |
| **L1** | 当前更新前的 $\VertE_{t-1}\phi_t\Vert$ 是否趋零 | R1 |
| **L2** | $\VertE_N\Pi_S\Vert_{\rm HS}$ 是否趋零 | R2—R5 |
| **L3** | $\VertE_N\Vert_{\rm HS}$ 是否趋零 | R6 |
| **L4** | 指定协议和实例族上，达到给定误差需要多少新标签 | R7—R9 |

三条接口贯穿这些问题：

$$
\|E_N\|_{\rm HS}^2
=
\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\text{静态：数据看不到的目标部分}}
+
\underbrace{\|E_N\Pi_S\|_{\rm HS}^2}_{\text{动态：访问与投影尚未消去的部分}}.
$$

$$
\sum_{t=1}^N\frac{\|E_{t-1}\phi_t\|^2}{\kappa_t}
=
\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2
\qquad\text{（source、零初值、精确标签）}.
$$

$$
\|\widehat v_T^{\,L}-y_T\|
\le
\underbrace{\|v_T^*-y_T\|}_{\text{学习误差}}
+
\underbrace{\|v_T^L-v_T^*\|}_{\text{有限层求解误差}}
+
\underbrace{\|\widehat v_T^{\,L}-v_T^L\|}_{\text{准备与算术误差}}.
$$

因此，增加标签、重复使用标签、增加网络层、提高有效位数有各自作用。把这四种资源分开，才能准确解释收敛与成本。

## 0.4 全文阅读顺序与证明位置

| 部分 | 阅读目标 | 内容 |
| --- | --- | --- |
| **F 基础** | 把研究对象与算法完整定义 | 符号、表示、四权重、有效目标、相容性、几何、固定前缀 |
| **R 恢复** | 看清预测和恢复的条件及边界 | L1–L4、自足证明、反例、定量常数、旧编号 |
| **C 计算** | 把理论变成可计算条件 | 三项误差、传播增益、深度、舍入、准备、范围、显式精度 |
| **D 实现与实验** | 连接 Transformer 构造和已有证据 | prepared token、两头实现、冻结实验、论文组织 |
| **附录 P/M** | 保存仍有用的一般历史工具 | 真实强迫、同预算合成、严格与临界联合尾 |
| **整合说明** | 检查覆盖、修正和来源 | 旧结论映射、符号冲突处理、审核范围和归档边界 |
| **独立噪声准备稿** | 确定下一阶段对象与第一步 | 四入口、固定目标、含噪能量式、任务顺序 |

每个主要定理给出完整假设与论证；少量外部已发表定理明确标出引用接口。所有历史专门证明可沿固定版本、来源清单与附带原件回溯。

## 0.5 统一计数与尺度速查

| 符号 | 全文含义 |
| --- | --- |
| $d$、$n=2d$ | 物理维数、二阶拼接维数 |
| $T$ | 前缀的末查询位置；已见 $x_0,\ldots,x_T$ |
| $N$ | 已揭晓的新标签数；末位预测 $y_T$ 时为 $T-1$ |
| $M$ | 包括重放在内的更新次数 |
| $L$、$\ell$ | 总计算层数、当前层 |
| $p$ | 浮点有效位数 |
| $G$、$R=G^{1/2}$ | 实际核度量、正定白化矩阵 |
| $\phi$、$\nu=\phi/\sqrt\kappa$ | 原特征、单位特征 |
| $W_g$、$W_h$ | 固定物理目标、固定有效标签目标 |
| $a_0$、$A_g$、$a_\star$ | $\VertW_g\Vert_{\rm HS}^2$、$\sqrt{a_0}$、声明实例族的能量上界 |
| $\eta$、$\omega$ | 层求解步长、在线松弛增益 |
| $Q$、$\mathsf Q_T$、$\Xi_N$ | 共享族正交参数、source 因果矩阵、随机误差二阶矩 |

后续局部常数都在首次使用处定义。旧来源中同名符号通过章末映射翻译，不直接拼接。



---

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


---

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



---

# 第三部分｜有限计算、误差传播与计算精度

```mermaid
flowchart TD
  N0["同一固定前缀"]
  N1["Gram 与层传播"]
  N2["指定算术图"]
  N3["误差反馈闭合"]
  N4["深度、位数、数值范围"]
  N0 --> N1
  N1 --> N2
  N2 --> N3
  N3 --> N4
```


## C0. 目标、对象和统一记号

**目标：把每一步计算误差变成实际末槽的输出误差界，再反解层数、有效位数和指数范围。**

真实系统和标签保持无噪。对同一个前缀定义

$$
\mathcal E_{\rm learn}(T)=\|v_T^*-y_T\|,\quad
\mathcal E_{\rm depth}(T,L)=\|v_T^L-v_T^*\|,\quad
\mathcal E_{\rm num}(T,L,p)=\|\widehat v_T^L-v_T^L\|.
$$

于是

$$
\boxed{\|\widehat v_T^L-y_T\|
\le\mathcal E_{\rm learn}(T)+\mathcal E_{\rm depth}(T,L)+\mathcal E_{\rm num}(T,L,p).}
\tag{C.1}
$$

三项均在**相同前缀、相同实际末槽、相同物理输出单位**下定义。source 严格过去覆写进入稳定深度尾后，可把后两项合为相对固定点的数值误差。

```mermaid
flowchart TD
  A["系统、核、前缀与已见标签"] --> B["精确固定点"]
  B --> C["有限层求解"]
  C --> D["有限精度输出"]
  E["L1–L4 的信息条件"] --> B
  F["传播定理与层数"] --> C
  G["字段、运算和数制条件"] --> D
  B --> H["真实末槽总误差"]
  C --> H
  D --> H
```

统一记号：

$$
K_T=[K(z_t,z_s)]_{t,s\le T},\quad
D_{\kappa,T}=\operatorname{diag}(\sqrt{\kappa_t}),\quad
\Gamma_T=D_{\kappa,T}^{-1}K_TD_{\kappa,T}^{-1},\quad
H_T=\operatorname{tril}(\Gamma_T),
$$

$$
\mathsf Q_T=\operatorname{tril}(K_T)\operatorname{diag}(\kappa_t)^{-1}
=D_{\kappa,T}H_TD_{\kappa,T}^{-1},\qquad N_T=H_T-I.
$$

$N_T$ 是带下标的严格下三角矩阵；无下标 $N$ 始终为新标签数。定义

$$
\|X\|_\kappa=\|D_{\kappa,T}^{-1}X\|_F,\quad
U=D_{\kappa,T}^{-1}Y,\quad X^\ell=D_{\kappa,T}^{-1}V^\ell.
$$

$Y_s=y_s$ 对 $s<T$，$Y_T=0$ 为计算占位。真实残差预算只对 $s<T$ 使用。归一化只用于分析；物理输出界最后乘回 $\sqrt{\kappa_T}$。

以下采用已知尺度界 $0<\kappa_-\le\min_{t\le T}\kappa_t$、$\kappa_+\ge\max_{t\le T}\kappa_t$；固定前缀时可直接取最小值和最大值。白化矩阵为 $R=G^{1/2}$，白化状态为 $w_t=Rz_t$。

本部分来源为固定提交的精度专题 [数值专题00–06](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_precision_2026-12-12/00_README.md)。原文的重名符号在此按用途更名。$A_g=\|W_g\|_{\rm HS}=\sqrt{a_0}$ 专指目标规模；$C$ 保留给物理伴随矩阵。

## C1. 因果 Gram 结构与固定点稳定性

### 命题 NUM-01：逆范数、预测映射与末行证书

若 $K_T$ 对称半正定且 $\kappa_t>0$，则

$$
H_T+H_T^*=I+\Gamma_T\succeq I,
$$

$$
\boxed{\|H_T^{-1}\|_2\le2,\quad
\|I-H_T^{-1}\|_2\le1,\quad
\|e_t^*H_T^{-1}\|_2\le\sqrt2.}
\tag{C.2}
$$

允许 Gram 矩阵奇异；本命题亦允许核值有符号。

**证明。** 对任意 $x$，

$$
2\operatorname{Re}\langle H_Tx,x\rangle
=\|x\|^2+\langle\Gamma_Tx,x\rangle\ge\|x\|^2.
$$

Cauchy–Schwarz 给 $\|H_Tx\|\ge\|x\|/2$。令 $J_T=H_T^{-1}$、$F_T=I-J_T$，则

$$
I-F_TF_T^*=J_T\Gamma_TJ_T^*\succeq0.
$$

因此 $\|F_T\|\le1$。$J_T$ 为单位下三角，$F_T$ 严格下三角，同一行的单位对角与严格过去部分正交，故

$$
\|e_t^*J_T\|^2=1+\|e_t^*F_T\|^2\le2.
$$

证毕。

source 的精确固定点满足下式；若全部行分母 $Z_t\ne0$，matched row(source) 也有同一固定点。C3 的正核假设保证这一分母条件。

$$
H_TX^*=(H_T-I)U,\quad X^*=F_TU,\quad
\boxed{\|V^*\|_\kappa\le\|Y\|_\kappa.}
\tag{C.3}
$$

给定任意近似输出 $\widehat V$，定义归一化三角残差

$$
b=H_TD_{\kappa,T}^{-1}\widehat V-(H_T-I)U.
$$

由 $D_{\kappa,T}^{-1}(\widehat V-V^*)=J_Tb$ 得

$$
\boxed{\|\widehat v_T-v_T^*\|\le\sqrt{2\kappa_T}\|b\|_F.}
\tag{C.4}
$$

若残差本身用浮点计算，把其认证误差加进 $\|b\|$ 的上界。同一核下，已见标签的归一化变化经过固定点预测映射至多保持原幅度。

## C2. 任意逐层缺陷的传播

在同一个旧状态上比较实际层映射和理想层映射，把全部差异记为 $\delta_\ell$。它可包含字段、核、分母、权重和本层算术误差，也可依赖当前计算状态。令 $d^\ell=\widehat V^\ell-V^\ell$，用波浪号表示左乘 $D_{\kappa,T}^{-1}$。逐层代入给

$$
\widetilde d^{\ell+1}
=\widetilde{\mathsf M}_T\widetilde d^\ell+\widetilde\delta_\ell,
$$

$$
\boxed{\widetilde d^L=\widetilde{\mathsf M}_T^L\widetilde d^0
+\sum_{\ell=0}^{L-1}\widetilde{\mathsf M}_T^{L-1-\ell}\widetilde\delta_\ell.}
\tag{C.5}
$$

无需误差独立、零均值或符号随机。

### 命题 NUM-02：source 的有限路径界

source 单位步长有 $\widetilde{\mathsf M}_T=-N_T$。设
$\varrho=\max_{s<t}|(\Gamma_T)_{ts}|\le1$；$T=1$ 时取 $\varrho=0$。对 $0\le k<T$，其中 $k=0$ 的右侧约定为 $1$，

$$
\|\widetilde{\mathsf M}_T^k\|_2
\le\varrho^k\binom{T-1}{k},\qquad
\widetilde{\mathsf M}_T^T=0.
\tag{C.6}
$$

**证明。** 矩阵幂的各项对应长度 $k$ 的严格因果路径。每条路径乘积至多 $\varrho^k$，每一行及每一列的路径数至多 $\binom{T-1}{k}$。使用
$\|M\|_2\le\sqrt{\|M\|_1\|M\|_\infty}$。

零初值且 $\|\delta_\ell\|_\kappa\le\delta$ 时，

$$
\|d_T^L\|\le\sqrt{\kappa_T}\,\mathfrak G^{\rm src}_{T,L}\delta,\quad
\mathfrak G^{\rm src}_{T,L}
=\sum_{k=0}^{\min(L-1,T-1)}\varrho^k\binom{T-1}{k}
\le(1+\varrho)^{T-1}.
\tag{C.7}
$$

$L=0$ 时该空和定义为 $0$。这是任意缺陷的通用界。确定性严格过去覆写还能使用 C6 的更强终点结构。

## C3. matched row(source) 的全深度传播

本节另假设全部核值严格为正。令

$$
Z_t=\sum_{s\le t}(\mathsf Q_T)_{ts}\ge1,\quad
D_{Z,T}=\operatorname{diag}(Z_t),\quad Z_*=\max_tZ_t,
$$

$$
\mathsf A_T=D_{Z,T}^{-1}\mathsf Q_T,\quad
\widetilde{\mathsf M}_T=I-D_{Z,T}^{-1}H_T.
$$

正头、负头采用共同分母；单位质量边界槽与负头对角匹配。定义

$$
\mathfrak r_T=1+\frac1{4Z_*},\quad \beta_T=\frac{\mathfrak r_T}{1+\mathfrak r_T},\quad
\mathfrak P_T=\prod_{j=2}^{T-1}(1-\beta_T/Z_j)^{-1},
$$

$$
c_T^{\rm out}=\frac{20}{9}\mathfrak P_T
\left(\sum_{s=1}^TZ_s^2\right)^{1/2},\qquad
c_T^{\rm state}=\sqrt T\,c_T^{\rm out}.
\tag{C.8}
$$

空积为 $1$；$T=1$ 时实际输出恒为零。

### 定理 NUM-03：全部矩阵幂与累计增益

对所有 $k\ge0$，

$$
\boxed{\|e_T^*\widetilde{\mathsf M}_T^k\|_2
\le c_T^{\rm out}\mathfrak r_T^{-k},\quad
\|\widetilde{\mathsf M}_T^k\|_2
\le c_T^{\rm state}\mathfrak r_T^{-k}.}
\tag{C.9}
$$

全深度累计增益为

$$
\mathfrak G_T=c_T^{\rm state}(4Z_*+1),\quad
\mathfrak G_T^{\rm out}=c_T^{\rm out}(4Z_*+1).
\tag{C.10}
$$

任意局部缺陷满足

$$
\|d_T^L\|\le\sqrt{\kappa_T}c_T^{\rm out}
\left[\mathfrak r_T^{-L}\|d^0\|_\kappa+
\sum_{\ell=0}^{L-1}\mathfrak r_T^{-(L-1-\ell)}\|\delta_\ell\|_\kappa\right].
\tag{C.11}
$$

零初值、每层缺陷至多 $\delta$ 时，

$$
\boxed{\|d_T^L\|\le
\sqrt{\kappa_T}\mathfrak G_T^{\rm out}(1-\mathfrak r_T^{-L})\delta.}
\tag{C.12}
$$

**证明。** 令 $\mu_t=1-1/Z_t$，在 $|w|=\mathfrak r_T$ 上研究
$\mathscr R(w)=(I-w\widetilde{\mathsf M}_T)^{-1}$。有
$\mathfrak r_T^2\mu_t<1$，且

$$
d_t(w)=1-\mu_tw,\quad |d_t(w)|^{-1}\le4Z_t/3.
$$

定义

$$
p_t(w)=\frac{w}{Z_td_t(w)},\qquad
a_t(w)=1-p_t(w)=\frac{1-w}{d_t(w)}.
$$

代入 $w=\mathfrak r_Te^{i\theta}$、$x=\cos\theta$，直接求导：

$$
\frac{d}{dx}|a_t(w)|^2
=-\frac{2\mathfrak r_T(1-\mu_t)(1-\mathfrak r_T^2\mu_t)}
{(1+\mathfrak r_T^2\mu_t^2-2\mathfrak r_T\mu_tx)^2}\le0.
$$

故最大值位于 $w=-\mathfrak r_T$，等于 $(1-\beta_T/Z_t)^{-1}$。取单位特征 $f_t$ 使 $(\Gamma_T)_{ts}=f_t^*f_s$。解 resolvent 方程，令 $u_{t-1}=\sum_{s<t}f_sx_s$，得到精确递推

$$
u_t=(I-p_t(w)f_tf_t^*)u_{t-1}+\frac{b_t}{d_t(w)}f_t.
$$

正交投影给 $\|I-p_tf_tf_t^*\|\le\max\{1,|1-p_t|\}$。逐项展开：

$$
|\mathscr R(w)_{ts}|
\le\frac{\mathfrak r_T}{Z_t|d_t(w)||d_s(w)|}
\prod_{j=s+1}^{t-1}(1-\beta_T/Z_j)^{-1}
\le\frac{20}{9}\mathfrak P_TZ_s.
$$

最后一行的 Euclidean 范数给 $c_T^{\rm out}$，全部三角元素的 Frobenius 范数给 $c_T^{\rm state}$。resolvent 在该闭圆盘附近解析，Cauchy 系数公式给 (C.9)。代入 (C.5)，使用
$\sum_{k=0}^{L-1}\mathfrak r_T^{-k}=(4Z_*+1)(1-\mathfrak r_T^{-L})$，得到其余结论。[C-SRC-01](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_precision_2026-12-12/01_GENERAL_PROPAGATION.md) 保存全部行列项及更紧的全矩阵常数。

## C4. 核尺度、有限深度及既有精细轨道界

设 $0<q_-\le(\mathsf Q_T)_{ts}\le q_+$ 对所有 $s\le t\le T$ 成立，且 $q_-\le1\le q_+$。则

$$
1+(t-1)q_-\le Z_t\le q_+t,\quad
\mathfrak P_T\le
\left[1+\frac94(T-2)_+q_-\right]^{5/(9q_-)}.
\tag{C.13}
$$

**证明。** 对乘积取对数，用 $\log(1+x)\le x$ 及递减函数的积分比较：

$$
\log\mathfrak P_T\le
\beta_T\sum_{k=1}^{T-2}\frac1{1-\beta_T+kq_-}
\le\frac{\beta_T}{q_-}
\log\left(1+\frac{(T-2)q_-}{1-\beta_T}\right),
$$

再用 $\beta_T\le5/9$。结合
$\sum Z_s^2\le q_+^2T(T+1)(2T+1)/6$，传播常数至多按明确多项式增长。

对指数核，若 $\|Rz_t\|\le R_0$，则

$$
\boxed{1\le\kappa_t\le e^{R_0^2},\quad
q_-=e^{-2R_0^2},\quad q_+=e^{R_0^2/4}.}
\tag{C.14}
$$

上界来自
$w_t^\top w_s-\|w_s\|^2=\|w_t\|^2/4-\|w_s-w_t/2\|^2$。
适用于任意满足半径条件的输入前缀。

### 推论 NUM-04：一般充分深度

零初值时，

$$
\mathcal E_{\rm depth}(T,L)
\le\sqrt{\kappa_T}c_T^{\rm out}\mathfrak r_T^{-L}\|Y\|_\kappa.
$$

给定 $\varepsilon_{\rm depth}>0$，充分选择

$$
\boxed{L\ge\left\lceil
\frac{\log_+(\sqrt{\kappa_T}c_T^{\rm out}\|Y\|_\kappa/\varepsilon_{\rm depth})}
{\log(1+1/(4Z_*))}
\right\rceil.}
\tag{C.15}
$$

$Y=0$ 时分子取零。固定维度、核尺度和目标能量后，
$\|Y\|_\kappa\le A_g\sqrt{T-1}$，因此

$$
L=O\!\left(T[\log T+\log(1/\varepsilon_{\rm depth})]\right).
\tag{C.16}
$$

**较窄轨道类的更细结果同时保留。** 固定紧致有限频真实轨道、任意实际 $G\succ0$，已审深尾定理给

$$
\|v_T^L-v_T^*\|
\le C_{\rm orb}(1+\log(2+T))
\left(1+\frac1{K_{\rm orb}T}\right)^{-L}.
\tag{C.17}
$$

在 (C.17) 的适用范围内，直接可用的充分整数为

$$
L\ge\left\lceil\frac{\log_+\!\big(C_{\rm orb}(1+\log(2+T))/\varepsilon_{\rm depth}\big)}
{\log(1+1/(K_{\rm orb}T))}\right\rceil.
\tag{C.17a}
$$

固定常数后，其充分量级为 $T[\log\log T+\log(1/\varepsilon_{\rm depth})]$；系数按上式选取。
初值、真实强迫及轨道条件见 [C-DEP-ORB](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md)。(C.15) 覆盖一般有界前缀，(C.17) 使用额外轨道结构。两者均保留为充分计算预算。

## C5. 计算状态与舍入一起闭合

指定实现给局部合同

$$
\|\delta_\ell\|_\kappa\le
\eta_p\|\widehat V^\ell\|_\kappa+\zeta_p.
\tag{C.18}
$$

设理想状态全部层满足 $\|V^\ell\|_\kappa\le\mathcal V$，状态和末槽累计增益为 $\mathfrak G,\mathfrak G^{\rm out}$。

### 定理 NUM-05：显式反馈闭合

若 $\eta_p\mathfrak G<1$，同为零初值时，

$$
\boxed{\|\widehat V^L-V^L\|_\kappa
\le\frac{\mathfrak G(\eta_p\mathcal V+\zeta_p)}
{1-\eta_p\mathfrak G},}
$$

$$
\boxed{\mathcal E_{\rm num}(T,L,p)\le
\sqrt{\kappa_T}
\frac{\mathfrak G^{\rm out}(\eta_p\mathcal V+\zeta_p)}
{1-\eta_p\mathfrak G}.}
\tag{C.19}
$$

实际状态满足

$$
\sup_\ell\|\widehat V^\ell\|_\kappa
\le\frac{\mathcal V+\mathfrak G\zeta_p}
{1-\eta_p\mathfrak G}.
\tag{C.20}
$$

**证明。** 任意有限层区间的最大误差 $E$ 满足
$E\le\mathfrak G[\eta_p(\mathcal V+E)+\zeta_p]$。移项后，将同一闭合缺陷界代入末槽卷积。常数与该区间无关，因此覆盖全部层。

matched row 可取
$\mathcal V=(1+c_T^{\rm state})\|Y\|_\kappa$，
以及 (C.10) 的两种增益。若
$\eta_p\le C_\eta u$、$\zeta_p\le A_{\rm loc}u$、$u=2^{-p}$，充分条件为

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm prep},\,2C_\eta\mathfrak G,\,
\frac{2\sqrt{\kappa_T}\mathfrak G^{\rm out}
(C_\eta\mathcal V+A_{\rm loc})}{\varepsilon_{\rm num}}
\right\}\right\rceil.}
\tag{C.21}
$$

$K_{\rm prep}$ 汇总实际准备与局部算术估计的小量条件，C7 给完整公式。

## C6. source 的结构稳定终点

### 命题 NUM-06：实际浮点的因果稳定化

严格过去覆写实现为

$$
\widehat r_s^\ell=\operatorname{fl}(\bar Y_s-\widehat V_s^\ell),\quad
\widehat V_t^{\ell+1}
=\operatorname{seqsum}_{s<t}\operatorname{fl}(\bar q_{ts}\widehat r_s^\ell).
\tag{C.22}
$$

条件：静态权重和标签、固定来源顺序、每层所有行读同一旧快照、第一行直接写零、零初值、全部运算有限且确定。则第 $t$ 行自层 $t-1$ 起稳定，且

$$
\boxed{L\ge T-1\Longrightarrow
\widehat V^L=\widehat V^{\rm forward}.}
\tag{C.23}
$$

右侧为相同行公式和顺序的前代结果。

**证明。** 第一行从初始为零。第 $t$ 行只读严格过去行；这些行在层 $t-2$ 时已稳定，下一层及以后输入相同。归纳完成。任意初值一般需 $T$ 层。

### 定理 NUM-07：逐坐标有效系数的强终点界

设各输出坐标 $i$ 的实际终点满足

$$
(H_T+\Delta_i)\widehat X_i
=(N_T+\Delta_i)(U_i+e_i)+\xi_i,
$$

其中 $\Delta_i$ 严格下三角，
$\|\Delta_i\|_2\le h<1/2$，
$(e_i)_T=0$，
$\sum_i\|e_i\|^2\le\nu_Y^2$、
$\sum_i\|\xi_i\|^2\le\nu_{\rm abs}^2$。
真实标签由同一个 $W_g$ 实现，$A_g=\|W_g\|_{\rm HS}=\sqrt{a_0}$，source 单位增益、零初值。则

$$
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}\left[
\sqrt{\frac2{1-2h}}(hA_g+\nu_{\rm abs})
+\sqrt{\frac{1+2h}{1-2h}}\nu_Y\right].}
\tag{C.24}
$$

$h\le1/4$ 时，

$$
\boxed{\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}(2hA_g+\sqrt3\,\nu_Y+2\nu_{\rm abs}).}
\tag{C.25}
$$

**证明。** 令 $J_i=(H_T+\Delta_i)^{-1}$、$\alpha=1-2h$。有
$J_i+J_i^*\succeq\alpha J_iJ_i^*$。
$J_i$ 单位下三角，故末行范数至多 $\sqrt{2/\alpha}$，
$I-J_i$ 的末行范数至多 $\sqrt{2/\alpha-1}$。只取真实过去残差

$$
w=P_{<T}(U-X^*),\quad
\|w\|_F^2=\sum_{s<T}\frac{\|y_s-v_s^*\|^2}{\kappa_s}\le A_g^2.
$$

$\Delta_i$ 最后一列为零，受扰方程相减精确给

$$
\widehat X_i-X_i^*
=J_i\Delta_iw_i+(I-J_i)e_i+J_i\xi_i.
$$

逐坐标取末行，平方相加，再用 Minkowski 合并三类误差。共同的行范数界与真实残差预算给 (C.24)，无需额外 $\sqrt d$。证毕。

### 实际算术给出的三个误差半径

令 $\gamma_j=ju/(1-ju)$，对每个实际使用的 $j$ 要求 $ju<1$。若
$|\bar q_{ts}/q_{ts}-1|\le\rho_q$，每个真实差值的乘性路径至多 $T+1$ 次舍入，故

$$
h\le\sqrt{\frac{T(T-1)}2}
[(1+\rho_q)(1+\gamma_{T+1})-1].
\tag{C.26}
$$

每次基本运算附加绝对误差至多 $\lambda$ 时，

$$
\nu_{\rm abs}\le\lambda(1+\gamma_{T+1})(3+\rho_q)
\sqrt{\frac d{\kappa_-}\frac{T(T-1)(2T-1)}6},
\tag{C.27}
$$

$$
\nu_Y\le u\|U\|_F+
\lambda\left(d\sum_{s<T}\kappa_s^{-1}\right)^{1/2}.
\tag{C.28}
$$

逐项展开：差值的绝对误差后续乘 $\bar q_{ts}$；乘法和加法的绝对误差按次数相加；所有后续相对因子以 $1+\gamma_{T+1}$ 控制。准备与算术的乘性误差合并进各坐标 $\Delta_i$。

## C7. 字段、核准备与全部下溢的完整合同

### C7.1 数制和计算图

基本运算与字段存储：

$$
\operatorname{fl}(x)=x(1+\delta)+\eta,\quad
|\delta|\le u,\quad|\eta|\le\lambda,\quad u=2^{-p}.
$$

指数例程另满足

$$
\operatorname{exp}_p(x)=e^x(1+\delta_{\exp})+\eta_{\exp},\quad
|\delta_{\exp}|\le c_{\exp}u,\quad|\eta_{\exp}|\le\lambda_{\exp}.
\tag{C.29}
$$

采用单调 round-to-nearest，准备和运算范围内避免溢出。指数合同包含该函数自身实现误差。先存 $\bar z_t,\bar G,\bar Y$，固定顺序算

$$
\widehat g_s=\operatorname{fl}(\bar G\bar z_s),\quad
h_{ts}=\operatorname{fl}(\bar z_t^\top\widehat g_s),\quad
\widehat\sigma_{ts}=\operatorname{fl}(h_{ts}-h_{ss}),\quad
\bar q_{ts}=\operatorname{exp}_p(\widehat\sigma_{ts}).
$$

直接赋值 $\bar q_{tt}=1$。matched row 从精确 $1$ 加过去权重得 $\bar Z_t$，再算
$\bar a_{ts}=\operatorname{fl}(\bar q_{ts}/\bar Z_t)$、
$\bar b_t=\operatorname{fl}(1-\bar a_{tt})$。
层公式为缓存自项加同一组权重作用于过去差值。第一行单独写零。

### C7.2 给定数制的显式误差

拼接维度为 $n=2d$。令

$$
B_z=\max_t\|z_t\|_\infty,\quad G_1=\sum_{i,j}|G_{ij}|,
$$

$$
\epsilon_z=uB_z+\lambda,\quad
\bar B=(1+u)B_z+\lambda,\quad
\bar G_1=(1+u)G_1+n^2\lambda.
$$

字段误差：

$$
\beta_{\rm in}=2[G_1\epsilon_z(B_z+\bar B)
+\bar B^2(uG_1+n^2\lambda)].
$$

当 $2nu<1$，令

$$
a_n=2n\lambda(1+\gamma_n),\quad H_b=\bar B^2\bar G_1,
$$

$$
E_{\rm dot}=\gamma_{2n}H_b+a_n[1+n\bar B(1+\gamma_n)],
$$

$$
\beta_{\rm ar}=2(1+u)E_{\rm dot}+2uH_b+\lambda,\quad
\beta_\sigma=\beta_{\rm in}+\beta_{\rm ar}.
$$

完整 source 权重误差可取

$$
\boxed{\rho_q=e^{\beta_\sigma}(1+c_{\exp}u)-1+
\lambda_{\exp}/q_-.}
\tag{C.30}
$$

**推导。** 依次替换两个状态字段和度量字段得到 $\beta_{\rm in}$；matvec-dot 的相对误差用
$(1+\gamma_n)^2\le1+\gamma_{2n}$ 合并，绝对误差逐项累积得到 $E_{\rm dot}$；最后减法给 $\beta_{\rm ar}$；指数函数将 score 绝对误差变成乘性误差，指数例程的绝对误差除以 $q_-$。

共同分母和归一化系数：

$$
\theta_Z=\rho_q+\gamma_T(1+\rho_q)
+(T-1)\lambda(1+\gamma_T),
$$

$$
a_{\min}=\frac{q_-}{Tq_+},\quad
\rho_A=\frac{(1+\rho_q)(1+u)}{1-\theta_Z}-1+
\frac{\lambda}{a_{\min}},\quad\theta_Z<1.
\tag{C.31}
$$

从而
$|\bar a_{ts}-a_{ts}|\le\rho_Aa_{ts}$、
$|\bar b_t-b_t|\le\rho_A+u+\lambda$。

令

$$
L_Y=\left(d\sum_{s<T}\kappa_s^{-1}\right)^{1/2},\quad
L_\kappa=\sqrt{dT/\kappa_-},\quad
B_A=\left(\sum_{t=1}^Tt/Z_t^2\right)^{1/2},\quad
\gamma=\gamma_{T+1}.
$$

标签误差 $e_Y\le u\|U\|_F+\lambda L_Y$。matched row 的局部合同为

$$
\|\delta_\ell\|_\kappa\le
\eta_p\|\widehat V^\ell\|_\kappa+\zeta_p+\nu_{\rm layer},
$$

$$
\eta_p=(\rho_A+u+\lambda)+\rho_AB_A+
\gamma[1+(1+\rho_A)B_A],
$$

$$
\zeta_p=B_A[\rho_A+\gamma(1+\rho_A)]\|U\|_F+
(1+\gamma)(1+\rho_A)B_Ae_Y,
$$

$$
\nu_{\rm layer}=\lambda(1+\gamma)(1+\rho_A+2T)L_\kappa.
\tag{C.32}
$$

缓存自项使用绝对系数误差；下溢覆盖准备与层运算。把
$\zeta_p+\nu_{\rm layer}$ 代入 NUM-05 即得给定数制的结果。

### C7.3 完全闭式的有效位数

选择

$$
\lambda\le u,\qquad\lambda_{\exp}\le u.
\tag{C.33}
$$

渐进下溢数制有 $\lambda=2^{e_{\min}-p}$，故 $e_{\min}\le0$ 保证第一项；指数例程单独满足第二项。定义

$$
B_0=2B_z+1,\quad G_0=2G_1+n^2,
$$

$$
C_{\rm in}=G_1(B_z+1)(B_z+B_0)+B_0^2(G_1+n^2),
$$

$$
C_{\rm dot}=4n[B_0^2G_0+1+2nB_0],
$$

$$
C_\sigma=2C_{\rm in}+4C_{\rm dot}+2B_0^2G_0+1,
$$

$$
C_q^{\rm all}=2C_\sigma+2c_{\exp}+q_-^{-1},\quad
C_Z^{\rm all}=C_q^{\rm all}+6T,\quad
C_A^{\rm all}=4C_q^{\rm all}+12T+4+a_{\min}^{-1}.
\tag{C.34}
$$

**matched row。** 令

$$
C_\eta^{\rm all}
=C_A^{\rm all}(1+B_A)+2+2(T+1)(1+2B_A),
$$

$$
A_{\rm loc}
=B_A\{[C_A^{\rm all}+4(T+1)+4]\|U\|_F+4L_Y\}
+4(T+1)L_\kappa,
$$

$$
K_{\rm all}=\max\{2,4n,2C_\sigma,2c_{\exp},
2C_q^{\rm all},2(T+1),2C_Z^{\rm all},C_A^{\rm all}\}.
$$

取 $\mathcal V=(1+c_T^{\rm state})\|U\|_F$。充分选择

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm all},\,2C_\eta^{\rm all}\mathfrak G_T,\,
\frac{2\sqrt{\kappa_T}\mathfrak G_T^{\rm out}
(C_\eta^{\rm all}\mathcal V+A_{\rm loc})}{\varepsilon_{\rm num}}
\right\}\right\rceil}
\tag{C.35}
$$

对全部 $L$ 保证 $\mathcal E_{\rm num}\le\varepsilon_{\rm num}$。

**source 严格过去覆写。** 令

$$
C_h=(T-1)[C_q^{\rm all}+4(T+1)],\quad
C_\xi=4[(T-1)q_++T]L_\kappa,
$$

$$
K_{\rm src}^{\rm all}
=\max\{2,4n,2C_\sigma,2c_{\exp},2C_q^{\rm all},2(T+1)\}.
$$

对全部 $L\ge T-1$，充分选择

$$
\boxed{p\ge\left\lceil\log_2\max\left\{
K_{\rm src}^{\rm all},\,4C_h,\,
\frac{\sqrt{\kappa_T}
[2C_hA_g+2C_\xi+\sqrt3(\|U\|_F+L_Y)]}{\varepsilon_{\rm num}}
\right\}\right\rceil.}
\tag{C.36}
$$

**证明闭合。** matched row 的 $K_{\rm all}$ 条件保证
$\rho_q\le1/2$、$\theta_Z\le1/2$、$\rho_A\le1$ 和所用各 $\gamma$ 有定义，其局部合同变为
$u[C_\eta^{\rm all}\|\widehat V^\ell\|_\kappa+A_{\rm loc}]$；
(C.35) 使反馈分母至少 $1/2$，并满足物理输出容差。
source 的 $K_{\rm src}^{\rm all}$ 条件保证 $\rho_q\le1/2$ 和 $\gamma_{T+1}\le1$；它不计算行分母，无需 $\theta_Z$、$\rho_A$ 条件。另有 $h\le C_hu\le1/4$、
$\nu_{\rm abs}\le C_\xi u$，代入 (C.25) 得 (C.36)。

固定维度、字段和核尺度、目标能量后，充分量级为

$$
\boxed{
p_{\rm row}=O(\log T+\log(1/\varepsilon_{\rm num})),\qquad
p_{\rm src}=2\log_2T+\log_2(1/\varepsilon_{\rm num})+O(1).}
\tag{C.37}
$$

精确引用使用保留全部常数的 (C.35)–(C.36)。$A_g=0$、$T=1$ 等退化情形按原式处理，不对零量取对数。

## C8. 数值范围与保留自槽的双头路径

有效位数控制相对误差，最小指数控制绝对下溢，最大指数控制暂态溢出。

### C8.1 最小指数

给定 $\lambda_{\rm req}$，取
$e_{\min}\le\lfloor p+\log_2\lambda_{\rm req}\rfloor$ 即足够。
使用闭式 (C.35)–(C.36) 时采用 (C.33)；给定硬件可把更小的实际 $\lambda$ 代入一般式。

### C8.2 最大指数

source 同步层：令
$q_*=\max_{s<t}q_{ts}$、$Y_b=\|\bar Y\|_{\max}$、
$d_{\rm uf}=4\lambda[(T-1)q_*+T]$。
在 $\rho_q,\gamma_T\le1$ 时，

$$
M_{\rm sync}=16(1+Tq_*)(Y_b+d_{\rm uf}+\lambda)(1+4q_*)^{T-1}
\tag{C.38}
$$

覆盖全部层的差值、乘积和顺序部分和；由严格下三角非负路径计数证明。所需最大指数可随 $T$ 线性增长。

顺序前代逐前缀使用已完成残差的能量界。令
$B_{\rm res}=(A_g+2\nu_Y+2\nu_{\rm abs})/(1-2h)$，一个充分范围为

$$
\begin{aligned}
M_{\rm fwd}={}&4\sqrt{\kappa_+}\big[
\|U\|_F+\nu_Y+B_{\rm res}\\
&+(1+\gamma_{T+1})(1+\rho_q)\sqrt T
((1+u)B_{\rm res}+\lambda\sqrt{dT/\kappa_-})
\big]+4T\lambda .
\end{aligned}
\tag{C.39}
$$

固定尺度下它随 $T$ 至多多项式增长。

matched row 在 $\rho_A\le1$、$\gamma_{T+1}\le1$ 下，过去系数行和至多 $2$，缓存自项属于 $[0,1]$。将 (C.32) 的全部加性项 $\zeta_p+\nu_{\rm layer}$ 代入 (C.20)，得到归一化状态界

$$
X_{\max}=\frac{\mathcal V+\mathfrak G_T(\zeta_p+\nu_{\rm layer})}{1-\eta_p\mathfrak G_T}.
$$

取

$$
M_{\rm row}=16(Y_b+\sqrt{\kappa_+}X_{\max}+T\lambda).
\tag{C.40}
$$

准备阶段另取

$$
W_{\max}=(1+\gamma_n)\bar B\bar G_1+a_n,\quad
H_{\max}=H_b+E_{\rm dot},\quad
S_{\max}=2(1+u)H_{\max}+\lambda,
$$

$$
Q_{\max}=q_+e^{\beta_\sigma}(1+c_{\exp}u)+\lambda_{\exp},\quad
Z_{\max}^{\rm fl}=(1+\theta_Z)Tq_+,
$$

$$
M_{\rm prep}=4\max\{1,Y_b,\bar B,\bar G_1,
W_{\max},H_{\max},S_{\max},Q_{\max},Z_{\max}^{\rm fl}\}.
\tag{C.41}
$$

最大有限数大于准备范围及相应层范围，指数例程在该范围内履行合同。证明采用“首次可能溢出之前”的前缀归纳，避免循环假设。

### C8.3 保留自槽的 source 双头

另一种实数等价计算图先算标签头、预测头，再算
$\operatorname{fl}(\operatorname{fl}(V-N_{\rm head})+P_{\rm head})$，
或 $\operatorname{fl}(V+\operatorname{fl}(P_{\rm head}-N_{\rm head}))$。
旧自槽参与实际相减，采用其独立算术常数。

设 $(T+3)u<1$。令 $a_T=\sqrt{T(T+1)/2}$、
$b_T=\sqrt{T(T-1)/2}$、
$\gamma=\gamma_{T+3}$。准备相对误差为 $\rho_q$ 时，

$$
\eta_p^{\rm dual}=\rho_qb_T+\gamma[1+(1+\rho_q)a_T],
$$

$$
\zeta_p^{\rm dual}
=b_T[\rho_q+\gamma(1+\rho_q)]\|U\|_F+
(1+\gamma)(1+\rho_q)b_Te_Y.
\tag{C.42}
$$

层绝对下溢项可取
$\lambda(1+\gamma_{T+3})(4T+2)\sqrt{dT/\kappa_-}$。
使用 source 的有限路径增益，代入 NUM-05 得充分 $p(T,L,\varepsilon)$。
该计算图与严格过去覆写分别保留保障。[双头算术原证明§11](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory_work/noiseless_precision_2026-12-12/02_roundoff_and_range.md) 给完整运算计数。

**双头分支自己的幅值合同。** 取 $B_{\rm src}=(1+\varrho)^{T-1}$，
$\mathcal V_{\rm src}=(1+B_{\rm src})\|U\|_F$。
由 (C.3)、(C.6)，全部理想零初值层均满足
$\|V^\ell\|_\kappa\le\mathcal V_{\rm src}$。
对给定 $L$，令 $\mathfrak G=\mathfrak G^{\rm src}_{T,L}$，并把上述层下溢项记为 $\nu_{\rm dual}$。若
$\eta_p^{\rm dual}\mathfrak G<1$，NUM-05 给
$$
X_{\max}^{\rm dual}
=\frac{\mathcal V_{\rm src}+\mathfrak G(\zeta_p^{\rm dual}+\nu_{\rm dual})}
{1-\eta_p^{\rm dual}\mathfrak G}.
\tag{C.42a}
$$
令 $V_b^{\rm dual}=\sqrt{\kappa_+}X_{\max}^{\rm dual}$、
$q_\diamond=\max\{1,\max_{s<t}q_{ts}\}$；空最大值取零。
若 $\rho_q\le1,\gamma_{T+3}\le1$，则两头绝对顺序和分别不超过
$4Tq_\diamond Y_b+4T\lambda$、
$4Tq_\diamond V_b^{\rm dual}+4T\lambda$。
再计入末尾两次加减，一个保守充分范围为
$$
M_{\rm dual}=64(1+Tq_\diamond)(Y_b+V_b^{\rm dual}+T\lambda).
\tag{C.42b}
$$
这个界由每个头的乘法/加法误差最多放大 $1+\gamma_{T+3}\le2$、以及准备权重至多 $2q_\diamond$ 直接得到。准备范围仍用 (C.41)。双头的范围使用本段的状态反馈界。


## C9. 合成实际预测保障

### 定理 NUM-08：给定容差与实际计算一致性

固定同一 $B,G,W_g$ 和合法观测协议。适用学习定理给
$\mathcal E_{\rm learn}(T)\le\varepsilon_{\rm learn}$。
选择层数与数制满足
$\mathcal E_{\rm depth}\le\varepsilon_{\rm depth}$、
$\mathcal E_{\rm num}\le\varepsilon_{\rm num}$，
并满足指定计算图的准备和范围条件。若三项预算之和≤$\varepsilon$，则

$$
\boxed{\|\widehat v_T^L-y_T\|\le\varepsilon.}
\tag{C.43}
$$

source 严格过去覆写取 $L\ge T-1$，深度项为零。
matched row 可用 (C.15)、(C.35)。
若仅要求渐近一致性，将已有
$\mathcal E_{\rm learn}(T)\to0$
与趋零的深度、数值预算相加即可。

**量词与误差口径。** L1 平方和预算给平均平方率及逐点趋零。反解指定末位的显式 $T(\varepsilon)$ 时，需要适用的逐末位学习界。L2/L4 的算子界可乘查询特征范数转成预测界；随机结论继续保留其均方或概率口径。

### 共享二阶族提供共同计算常数

若 $|\tau|\le\tau_0<1$、$Q\in O(d)$，固定维度与初态能量上界，则

$$
A_2=Q,\quad A_1=\tau(Q-I),\quad G=G_\tau,\quad
A_g^2=\frac d{1-\tau^2}\le\frac d{1-\tau_0^2}.
$$

共享几何同时给状态半径和目标能量上界，从而给整个未知 $Q$ 家族共同的层数、精度及范围条件。

## C10. 原编号与证明对应

| 本稿 | 原证明 | 本稿用途 |
| --- | --- | --- |
| NUM-01 | 01 Lemma 1–2；03 S1、S3–S4 | Gram 结构和后验末槽证书 |
| NUM-02 | 01 §3；02 P4 source | 任意缺陷有限路径 |
| NUM-03 | 01 Theorem 3、§5–6 | 全深度传播及完整 resolvent 证明 |
| NUM-04 | 01 §8；BUNIFORM 深尾 | 一般深度与更细轨道界 |
| NUM-05 | 01 §7；02 P3-row/P4；06 §4–5 | 局部算术与状态反馈 |
| NUM-06 | 02 P6；03 S19；旧 T2-FP-02 | 实际 source 稳定化 |
| NUM-07 | 03 S2、S14–S24；06 式15、22–23 | 准备到终点的完整精度 |
| NUM-08 | 01 式47；02 §9；03 §9 | 实际预测总精度 |
| 双头计算分支 | 02 §11 | 保留自槽的算术图 |
| 完整数制 | 02 §8；03 §8；06 §2–6 | 全部准备/层下溢和最大范围 |

原文与审读记录在证明附件中保留原字节；本文公式使用统一记号。



---

# 第四部分｜Attention 实现、既有实验与论文组织

## D1. 一个 CKD 层怎样成为两个 Attention 头

本节统一使用 $z_t=(x_t,x_{t-1})$；原实现稿的 $p_t$ 对应这里的 $z_t$。源文件为 [D-IMP](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/theory/07_realization.md)。

source 分数与权重为

$$
\lambda_s^{\rm self}=\log\kappa_s=z_s^\top Gz_s,\qquad
q_{ts}=\exp(z_t^\top Gz_s-\lambda_s^{\rm self}),\qquad q_{tt}=1.
$$

$\lambda_s^{\rm self}$ 为**对数自核**，与数制下溢常数 $\lambda$ 分别记号。

一个充分的 prepared token 为

$$
e_s^\ell=
(z_s,\ b_sz_{s-1},\ b_sx_s,\ \lambda_s^{\rm self},\ b_s\lambda_{s-1}^{\rm self},\ 1,\ v_s^\ell)
\in\mathbb R^{6d+3},\qquad b_s=\mathbf1_{s>1}.
\tag{D.1}
$$

边界 $s=1$ 直接准备零的移位键和值槽；带 $b_s$ 的写法表示这些已准备字段，不要求读取不存在的 $z_0$ 或其自核。$R=G^{1/2}$ 固定。两头共享查询，均对实际 token 位置使用 $s\le t$ 的因果掩码：

$$
q_t^-=q_t^+=(Rz_t,1),\quad
k_s^-=(Rz_s,-\lambda_s^{\rm self}),\quad a_s^-=-\eta v_s^\ell,
$$

$$
k_s^+=(Rz_{s-1},-\lambda_{s-1}^{\rm self}),\quad a_s^+=\eta x_s\ (s>1);
\qquad k_1^+=0,\quad a_1^+=0.
\tag{D.2}
$$

这里 $q_t^\pm$ 为查询向量，$q_{ts}$ 为 scalar source 权重，索引形式区分它们。所有 Q/K/V 映射只需线性读取准备好的字段。

### 定理 IMP-U1：精确逐层实现

无分母指数头的负头输出是
$-\eta\sum_{s\le t}q_{ts}v_s^\ell$。
正头换指标 $j=s-1$，使用 $x_s=y_j$，输出为
$\eta\sum_{j<t}q_{tj}y_j$。
加到原预测槽，得到

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}q_{ts}v_s^\ell
+\eta\sum_{s<t}q_{ts}y_s.
\tag{D.3}
$$

这逐项等于 source CKD。只有预测槽更新，其余字段保持静态。标准缩放注意力的 $1/\sqrt{d_k}$ 应吸收到固定 Q/K 缩放中，使最终进入指数的分数准确等于上式。

```mermaid
flowchart TD
  A["当前和移位状态、已见值、自核字段"] --> B["共享查询"]
  B --> C["负头：当前预测槽"]
  B --> D["正头：移位已见标签"]
  C --> E["同一预测槽更新"]
  D --> E
  E --> F["规定的 CKD 层"]
```

### 命题 IMP-U2：共同分母的 row(source)

source 自项分数为零，负头分母为
$Z_t^-=1+\sum_{s<t}q_{ts}$。
正头边界为零分数、零值，质量也为 $1$，故
$Z_t^+=1+\sum_{s<t}q_{ts}=Z_t^-$。
双头 softmax 精确实现

$$
\mathsf A_T=D_{Z,T}^{-1}\mathsf Q_T.
$$

raw 分数时，负头自项质量为 $\kappa_t$；同一零分数边界的正头质量仍为 $1$。raw row 的实现须另外匹配边界质量，条件与 source 构造分别写明。

### 准备与计算的责任边界

| 环节 | 直接提供的字段或条件 | 已有保障 |
| --- | --- | --- |
| 状态准备 | 当前 pair、前一 pair、已见值、边界槽 | 因果复制/延迟接口 |
| 二次字段 | $\log\kappa_s$、固定 $G$ | 精确构造时作为准备字段；数值实现按 C7 计误差 |
| Q/K/V | 共享线性选择矩阵与固定缩放 | IMP-U1 逐项验证 |
| 归一化 | 正负头共同分母、边界质量 | IMP-U2 |
| 实际算术 | 严格过去覆写、缓存自项或双头相减 | C6/C8 分别给计算条件 |
| 训练模型 | 学到的真实参数、实际架构 | 用既有冻结实验评价 |

若从只有原始状态的输入实现准备字段，所需复制和二次型运算的网络层数另计。温度变化同时改变实际核、目标表示、尺度常数和有限层计算。

## D2. 将共享几何、学习和网络构造接起来

固定 $d$、$|\tau|<1$，采用 $G_\tau$。对任意 $Q\in O(d)$，令

$$
A_2=Q,\quad A_1=\tau(Q-I),\quad
s_\tau=\sqrt{z_1^\top G_\tau z_1}>0,\quad
\bar x_t=x_t/s_\tau.
$$

定义 $\bar z_t=z_t/s_\tau$、$\bar y_t=y_t/s_\tau=\bar x_{t+1}$。prepared tokens 使用归一化轨迹；本节的 $\phi_t,\kappa_t,W_g,v_t^\ell$ 均指这次归一化运行。共享几何给
$\|\bar z_t\|_{G_\tau}^2=1$、
$\kappa_t=e$。
指定目标范数为
$\|W_g\|_{\rm HS}^2=d/(1-\tau^2)$。
在在线零先验 $W_0=0$ 下，source L1 给

$$
\sum_t\|\bar y_t-v_t^*\|^2\le\frac{ed}{1-\tau^2}.
$$

双头参数只依赖 $(d,\tau)$。对每个前缀 $T$，重复同一 source 无分母指数层，取层步长 $\eta=1$、层初值 $V^{(0)}=0$，用 $L\ge T-1$ 得精确固定点。共同分母的 row(source) 共享该固定点，其有限层求解另按行归一化的传播矩阵分析。因此

$$
\|v_T^L-\bar x_{T+1}\|\longrightarrow0
\quad(T\to\infty,\ L(T)\ge T-1).
\tag{D.4}
$$

原 Corollary 2 的保守构造采用 $L=T$，同样成立；原稿取 $0<|\tau|<1$，$\tau=0$ 的退化构造按基础章单独解释。$s_\tau=0$ 时轨迹为零，无需做除法归一化。

实际有限精度时，在共同尺度上再使用 NUM-08。原尺度读出乘 $s_\tau$，容差与预算同步换算。

**完整量词：** 构造参数共享于未知 $Q$；前缀 $T$ 对应允许增长的深度；学习结论逐条固定合法轨迹使用。固定深度的 A5 边界及新一般充分深度在统一稿中同时保留。

## D3. 既有实验沿理论问题归位

来源为 [D-REPRO](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/REPRODUCE_20261205.md)、[D-EXP](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/reviews/2026-12-05/CKD_Paper_Experiment_Section_2026-12-05.md) 和 [D-CLOSE](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/reviews/2026-12-05/CKD_Closeout_Report_2026-12-05.md)。本轮整合复用已保存的报告、协议、权重身份及端点；没有启动新训练或扫描。

### D3.1 对象与命名

| 名称 | 实际对象 | 在本文中的写法 |
| --- | --- | --- |
| CKD raw / source / row(raw) / row(source) | 四种核权重与归一化规则 | 使用完整规则名 |
| 普通网络 raw | token 为原始状态的普通 Transformer | 原始状态输入模型 |
| 普通网络 pair | token 为相邻状态对的普通 Transformer | 状态对输入模型 |
| Tied | 两头、四次共享迭代，Q/K/V 可训练 | Tied 模型，标注真实训练状态 |
| tied_exact | CKD 构造初始化后的训练分支 | 名称指初始化；参数以冻结权重为准 |

正式数据包含固定能量与变幅衰减两组，七类模型、各五个正式种子，合计 **70 份导出的冻结推理权重**。原始实验、T0–T7 理论、N0–N7 诊断、后续响应研究分别保留来源。

### D3.2 实验问题与已有证据

| 阶段 | 问题 | 已有发现/用途 |
| --- | --- | --- |
| M1 | 归一化拟合什么目标 | 已分析 288 组合中 source 全部相容、raw 96 组合相容；作为有限实验设计的结果 |
| M2 | 共享几何是否服务整个结构族 | 计算核对能量、几何关系和预算 |
| M3 | 有限网络实现怎样接到算法 | 分开指定权重的层对应、固定点求解和浮点偏差 |
| R1/冻结查询 | 自然预测与算子恢复 | 同历史预测、冻结新查询、重放分别评分 |
| N0–N7 | 冻结模型与理论条件 | 权重身份、数值、深度、长度、第二滞后与噪声信息诊断 |
| Tied 先导 | 训练怎样改变两头机制 | 值映射和来源配对会变化，若干偏差在有限步中相消 |
| CKD 参照拟合 | 小自由度参照能解释多少响应 | 开发面板拟合后锁定参数，独立面板检验 |
| 普通模型四格 | 历史、当前与交互响应 | 历史响应有稳定的部分对应，当前和交互仍有差距 |
| 归一化收尾 | 去掉来源自核校正会怎样 | 独立新面板四项误差均上升，保留 row(source) |

原始训练和长度、各模型完整结果仍按原报告的聚合口径引用。单步真实历史预测、冻结新查询和自由滚动预测分别定义。

### D3.3 四格响应的完整定义

对同一系统的两条历史 $H_a$ 和两种当前状态 $c_b$，令

$$
f_{ab}=f([H_a,c_b]),\quad
\bar H=\frac{f_{10}-f_{00}+f_{11}-f_{01}}2,
$$

$$
\bar P=\frac{f_{01}-f_{00}+f_{11}-f_{10}}2,\qquad
I=f_{11}-f_{10}-f_{01}+f_{00}.
\tag{D.5}
$$

两条对角输入来自原轨迹，交叉输入为拼接。历史替换同时改变最近一个旧状态，因此此设计的历史响应包含该状态的直接作用。比较 CKD 响应 $C_X$ 与网络响应 $N_X$：

$$
R_X=\|C_X-N_X\|/\|N_X\|.
$$

一个面板 32 个系统、每系统 8 个初态组成四对输入，原始状态/状态对模型各五个种子，合计 5,120 个网络端点。区间使用 4,000 次按系统与训练种子交叉的 bootstrap；系统内成组。

两个独立面板中，原始状态模型历史响应的相对差分别为 $0.4275,0.4116$，方向余弦分别为 $0.9093,0.9143$。这是输出响应层面的部分对应。

### D3.4 归一化末位差异的解析解释

为避免与核矩阵重名，本节将指数前的双线性 score 写作 $s_{ij}=z_i^\top Gz_j$、能量写作 $e_j=z_j^\top Gz_j$。比较 source 分数 $\beta(s_{ij}-e_j)$ 与 raw 分数 $\beta s_{ij}$，其余输入、参数和四步更新固定。

若严格历史满足 $e_j=1$，则历史行权重相同。末行可写为
$((1-a)p^\top,a)$，两规则的历史条件分布 $p$ 相同，且

$$
\frac{a_{\rm raw}/(1-a_{\rm raw})}
{a_{\rm source}/(1-a_{\rm source})}
=\exp\{\beta(e_T-1)\}.
\tag{D.6}
$$

设公共历史状态为 $V_H^k$、
$b_k=p^\top(Y_H-V_H^k)$。末位四步预测为

$$
u_4(a)=\eta(1-a)\sum_{k=0}^{3}(1-\eta a)^{3-k}b_k.
\tag{D.7}
$$

**证明。** 历史分数共同减去 $\beta$，softmax 平移不变性保持历史权重。末行 source 自质量为 $1$、历史质量整体乘 $e^{-\beta}$；raw 自质量为 $e^{\beta e_T}$。取自/历史 odds 得 (D.6)。因果性保持历史状态相同，再展开
$u_{k+1}=(1-\eta a)u_k+\eta(1-a)b_k$ 得 (D.7)。

若末槽也有 $e_T=1$，两种规则的全部权重及有限步输出相同。合法对角端点的规则差为零，因此四格变化满足
$\Delta\bar H+\Delta\bar P=0$。这给出了归一化对照的可检验解析不变量。

### D3.5 独立新面板结果

| 原始状态输入模型 | row(source) 相对差 | row(raw) 相对差 | 配对差的95%区间 |
| --- | ---: | ---: | --- |
| 历史响应 | 0.4116 | 0.5151 | [0.0810, 0.1249] |
| 当前响应 | 0.6536 | 0.7969 | [0.1027, 0.1867] |
| 交互响应 | 2.1657 | 2.3934 | [0.0656, 0.3768] |
| 中心化合成变化 | 0.5297 | 0.6438 | [0.0897, 0.1368] |

固定的 row(raw) 对照在四项上均增加误差。辅助状态对模型得到同方向结果。论文使用范围为四维任务、固定条件、长度32、四步CKD、既有锁定参数；结果描述模型的实际响应。

四格还满足精确分解

$$
\sum_{a,b}\|f_{ab}-\mu\|^2
=\|\bar H\|^2+\|\bar P\|^2+\tfrac14\|I\|^2,\quad
\mu=\tfrac14\sum_{a,b}f_{ab}.
$$

第一面板的两个主效应占中心化变化误差平方和85.6%，交互占14.4%。完整协议、数组、区间算法和其他模型数字保留在原报告及复现索引。

### D3.6 已有归档边界照实保留

[D-REPRO](https://github.com/AlexenderSokolov/CKD_paper/blob/fcf87735d7104f99476d8081290d318a2044ff94/research_materials/REPRODUCE_20261205.md) 已记录70份导出推理权重和后续实际端点/数组的保存情况，也记录早期训练现场原件的缺口：部分训练/验证/封存评测 NPZ、训练 checkpoint 与优化器状态、逐批日志和完整早期评测数组尚未取得原始字节。本轮沿用这一记录，保留既有哈希与恢复说明。

这次理论整合的附件包括已取得的原证明、报告和来源索引；大型数据和权重继续由原仓库复现索引定位。归档覆盖与数学结论采用分别登记。

## D4. 主文、附录与历史材料的位置

| 论文位置 | 统一内容 | 完整证明去向 |
| --- | --- | --- |
| 问题与方法 | 二阶任务、严格过去、四种权重、有效目标、两种迭代 | 基础章、原REP/TAR |
| 预测与结构 | L1能量、共享几何、统一预算、有限阶推论 | L1、GEO、原Thm1–3 |
| 恢复 | 静态/动态分解、L2、L3、L4、反例 | 恢复章、C0/C3与REC |
| 有限计算 | 固定前缀、一般深度、终点与全层精度 | NUM-01–08和精度原文01–06 |
| 实现 | prepared token、双头、分母、网络族量词 | IMP-U1/U2及原IMP |
| 实验 | 原始控制、冻结诊断、四格、归一化 | 已有报告与复现索引 |
| 后续噪声 | 明确入口和目标、原噪声成果、新任务 | 单独准备稿 |
| 历史专门支线 | P1/M1可复用工具；周期/频率/端点原状态 | 附录及原始档案 |

每条正文结论与假设共同出现；完整原证明按固定版本保存。原九项编号结果全部有对应，不重新用历史任务完成数评价当前论文范围。



---

# 附录：真实 matched-row 的一般传播工具与同预算联合收敛

本附录整合已经完成并按匹配版本复核的 P1／M1 成果。它们讨论真实紧致有限频二阶轨道上的传播误差和条件联合收敛，供无噪主线保留。这里的结论与 2026-12-12 新增的一般有限精度理论并存：本附录利用轨道结构得到更细的条件性计算路径；新理论对满足共同尺度的任意有限前缀给出统一深度、舍入与数值范围保障。

## PM.A. 对象、观察协议与符号映射

固定一个真实有限维二阶系统及实际相邻初态：

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}),\qquad y_t=Bz_t,\quad B=[A_1\ A_2].
$$

本附录假设该实际轨道紧致且只有有限个活动频率，允许精确频率关系、有限闭包因子和静态分量。实际指数核使用固定 $G\succ0$：

$$
w_t=G^{1/2}z_t,\quad K_{ts}=e^{w_t^\top w_s},\quad
\kappa_t=K_{tt},\quad \chi_t^{\rm norm}=\kappa_t^{-1/2},\quad
q_{ts}=K_{ts}/\kappa_s.
$$

对前缀 $T$，定义

$$
Q_{T,ts}=\mathbf1_{s\le t}q_{ts},\quad
Z_t=\sum_{s\le t}q_{ts},\quad
D_{Z,T}=\operatorname{diag}(Z_1,\ldots,Z_T),\quad
\mathsf A_T=D_{Z,T}^{-1}\mathsf Q_T,\quad \mathsf M_T=I-\mathsf A_T.
\tag{PM.A.1}
$$

每个前缀均重置零预测，使用单位层增益和共同分母 $Z_t$。分母含对角且 $q_{tt}=1$；标签头严格只用 $s<t$，所以预测位置 $T$ 仅可使用 $T-1$ 个已揭晓标签。

| 本附录记号 | 历史原记号／避免混淆之处 |
|---|---|
| $\mathsf Q_T$ | source 因果权重矩阵；不同于共享几何中的正交矩阵 $Q$ 和恢复分析中的误差二阶矩 $\Xi_N$ |
| $\mathsf A_T,\mathsf M_T$ | 历史 P1／M1 的 $A,M$；与物理 $A_1,A_2$ 分开 |
| $\mathscr S_T$ | 历史采样映射 $P_T$，作用为 $(\mathscr S_Tf)_t=f(\theta_t)$ |
| $\Pi_t^{\rm feat}$ | 历史勘误指定的特征秩一投影；不再与采样映射混用 |
| $h^{(j)}$ | 历史真实强迫 $H^{(j)}$，与数值专题的归一化因果 Gram $H$ 分开 |
| $\mathcal D(k),\Psi_i(k)$ | 历史小除数函数 $D(k)$ 及其迭代对数；$\mathcal D$ 不表示尺度对角矩阵 |
| $K$ | Fourier／字符截断阶；不是核矩阵，也不是计算层数 $L$ |
| $\vartheta\in\{1/2,1\}$ | P1 勘误中的合成指数 $p$；与有限精度的有效位数 $p$ 分开 |
| $A_0^{\rm syn}$ | 历史合成预算 $A_0$；与目标 HS 能量上界分开 |
| $\chi_\vartheta$ | 历史 $\kappa_p$；与自核 $\kappa_t$ 分开 |
| $\alpha_{\rm orb}$ | 实际相位步长，历史写作 $\alpha$；与含噪学习增益 $\alpha_t$ 分开 |

$T$ 始终是前缀长度和当前预测位置，$L$ 是固定历史上的计算层数。这里没有把增加层数计作增加标签。

## PM.B. 自足的代数不变量：真实强迫与固定点补项

为推导残差，可以在纸面上写完整向量 $y=(y_1,\ldots,y_T)$。这只是定义误差的分析变量；实际标签头仍严格过去。原 matched-row 预测与残差满足

$$
v^{(j+1)}=\mathsf M_Tv^{(j)}+(\mathsf A_T-D_{Z,T}^{-1})y,\quad v^{(0)}=0,
$$

$$
r^{(j)}=y-v^{(j)},\qquad
r^{(j+1)}=\mathsf M_Tr^{(j)}+D_{Z,T}^{-1}y,\qquad r^{(0)}=y.
\tag{PM.B.1}
$$

由于 $\mathsf A_T-D_{Z,T}^{-1}$ 严格下三角，上式没有末槽标签泄漏。source 固定点残差为

$$
r^*=\mathsf Q_T^{-1}y,\qquad \mathsf A_Tr^*=D_{Z,T}^{-1}y.
$$

因此全部整数层数都有精确恒等式

$$
\boxed{r^{(L)}=\mathsf M_T^Ly+r^*-\mathsf M_T^Lr^*.}
\tag{PM.B.2}
$$

令 $\mathbb H$ 为实际相位闭包，$m$ 为其 Haar 概率测度，$\mathcal A$ 为同一实际核在该闭包上的行归一积分算子，$F_j=(I-\mathcal A)^jy$。定义真实离散层与 Haar 层的差

$$
\rho^{(j)}=r^{(j)}-\mathscr S_TF_j.
$$

将 (PM.B.1) 与 $F_{j+1}=F_j-\mathcal AF_j$ 相减，得到

$$
\rho^{(j+1)}=\mathsf M_T\rho^{(j)}+h^{(j)},\qquad
h^{(j)}=D_{Z,T}^{-1}y+(\mathscr S_T\mathcal A-\mathsf A_T\mathscr S_T)F_j,
$$

$$
\boxed{\rho_T^{(L)}=
\left[\sum_{j=0}^{L-1}\mathsf M_T^{L-1-j}h^{(j)}\right]_T
=(\mathsf M_T^Ly)_T-F_L(\theta_T)+r_T^*-(\mathsf M_T^Lr^*)_T.}
\tag{PM.B.3}
$$

这里 $\rho^{(0)}=0$。式 (PM.B.3) 同时固定了真实强迫、因果传播、Haar 比较对象和物理读出。任何完整误差包络都须保留 $r_T^*-(\mathsf M_T^Lr^*)_T$ 的两项。

## PM.C. P1：同一预算下的有限包络与严格充分域

### PM.C.1 合成预算与算术代价必须绑定

在实际相位闭包上先合并相同字符，保留有限因子。以活动字符及其逆为字母表，$|\gamma|$ 为最短词长。定义

$$
\mathcal D(k)=\max\left(\{1\}\cup
\{|1-\gamma(\alpha_{\rm orb})|^{-1}:0<|\gamma|\le k\}\right),
\quad \Psi_2(k)=\log\log(e+\mathcal D(k)).
$$

先固定 Fourier 合成预算 $e^{A_0^{\rm syn}s_K}$，其中 $s_K=K\log(K+2)$。历史 $\eta_K$ 表示该预算内对真实平均 Fock 驱动的最小合成误差，合成字符支撑限于 $|\gamma|\le K$；向量输出取各物理坐标最小误差的最大值。真实有限驱动估计再由同一个预算给出传播整数 $J\ge1$ 与常数 $C_s>0$。不得把较好合成误差与另一预算的较小 $J,C_s$ 拼接使用。

取由外壳定理允许的固定 $0<c_0\le c_{\rm shell}$、$c_0<1/2$。在非深区 $L\le T\log T$ 令

$$
V=\min(L,T^{1-c_0}),
$$

$$
\boxed{\mathfrak m_{T,L,K}=
(\eta_K+e^{-s_K})\log(2L)
 +e^{C_ss_K}L^{-1/2}
 +e^{C_ss_K}\mathcal D(JK)\frac{V\log(2T)}{T}.}
\tag{PM.C.1}
$$

这是 P1／M1 共用的同预算中段量。假设适用的合成率为 $\eta_K\le C_\eta e^{-b_\vartheta K^\vartheta}$。若下列四条余量都至少为 $u>0$，则直接逐项代入即得 $\mathfrak m\le(C_\eta+3)e^{-u}$：

$$
\begin{aligned}
b_\vartheta K^\vartheta-\log\log(2L)&\ge u,\\
s_K-\log\log(2L)&\ge u,\\
\tfrac12\log L-C_ss_K&\ge u,\\
\log(T/V)-\log\mathcal D(JK)-\log\log(2T)-C_ss_K&\ge u.
\end{aligned}
\tag{PM.C.2}
$$

特别地，两项传播开销都包含 $e^{C_ss_K}$；只检查截断阶下界或小除数不足以推出趋零。

### PM.C.2 两类严格窗口

令 $\chi_\vartheta=\limsup_{k\to\infty}\Psi_2(k)/k^\vartheta$。已有合成输入与其相容充分域为：

| 实际几何类别 | 合成输入与截断 | 严格充分条件 |
|---|---|---|
| 任意固定实际 SPD 度量，含角色关系、有限因子和静态分量 | $\vartheta=1/2$，$\eta_K\le C e^{-b\sqrt K}$，$K=\lceil a(\log\log L)^2\rceil$ | $\chi_{1/2}\sqrt J<b$ |
| 原有限驱动所规定的分离椭圆或耦合圆类 | $\vartheta=1$，$\eta_K\le C e^{-b_0K}$，$K=\lceil a\log\log L\rceil$ | $\chi_1J<b_0$ |

分离椭圆类保留活动旋转平面间及其与活动符号方向的实际度量正交条件，允许原文指定的静态交叉和精确角色关系。耦合圆类保留满二维环面闭包、无其他活动分量、静态正交和实际度量块 $a_cI_2,b_cI_2,c_cO$，其中 $a_c,b_c>0$、$0\le c_c<\sqrt{a_cb_c}$、$O$ 正交。指数合成率不能扩张到任意 SPD。

严格窗口的代数核对如下：存在 $\chi'_\vartheta>\chi_\vartheta$ 和 $a>0$ 满足

$$
b_\vartheta a^\vartheta>1,\qquad
\chi'_\vartheta J^\vartheta a^\vartheta<1
$$

当且仅当 $\chi_\vartheta J^\vartheta<b_\vartheta$。选取上述窗口后，$s_K=\Theta((\log\log L)^{1/\vartheta}\log\log\log L)$，故 $s_K=o(\log L)$。又在 $L\le T\log T$ 上，有固定 $\delta>0$ 使

$$
\log\mathcal D(JK)\le(\log T)^{1-\delta},\qquad
\log(T/V)\ge c_0\log T,
$$

从而 (PM.C.1) 四项同时趋零。这里的“当且仅当”只指两条严格余量可相容，不是物理收敛的必要条件。

P1 已审物理推论至少包括预先固定参数的两种整数路径：

$$
L=\max(1,\lfloor c\log T\rfloor),\quad c>0;
\qquad
L=\max(1,\lfloor cT^\beta\rfloor),\quad c>0,\ 0<\beta\le1.
$$

在各自同预算严格充分域与原围道条件下，$\rho_T^{(L)}\to0$，再加同一 Haar 项得 $r_T^{(L)}\to0$。常数和阈值可以依赖固定系统及预定路径参数，不声称跨系统或跨 $c,\beta$ 一致。

### PM.C.3 完整物理包络、后备界和深尾

P1 的中心与中段在 $0<\mathfrak m<e^{-1}$ 及合法切点下有已审包络

$$
C\left[L^{-1}+\frac1{\log(1/\mathfrak m)}
 +\sqrt{\mathfrak m\log(1/\mathfrak m)}\right].
$$

令 $\mathcal C,\mathcal T$ 为归一化齐次坐标上中心及外尾逐坐标界的欧氏合并，$I_L(P)$ 为原物理单位的 Haar 点值界。完整差的包络是

$$
\boxed{\|\rho_T^{(L)}\|_2
\le \chi_T^{\rm norm}^{-1}(\mathcal C+\mathcal T)+I_L(P)+\mathcal F_{T,L},
\quad \mathcal F_{T,L}\ge\|r_T^*-(\mathsf M_T^Lr^*)_T\|_2.}
\tag{PM.C.3}
$$

只对前两项的归一化坐标乘回 $\chi_T^{\rm norm}^{-1}$；$I_L(P)$ 和 $\mathcal F_{T,L}$ 已按物理单位表达。

写 $\widetilde r_t^*=\chi_t^{\rm norm} r_t^*$，对每个物理坐标 $i$ 定义

$$
a_{T,i}=T^{-1}\Big(\sum_{t<T}Z_t^2|\widetilde r_{t,i}^*|^2\Big)^{1/2},
\qquad h(a)=a(1+\log_+(1/a)),\quad h(0)=0.
$$

已审固定点稳定估计给 (PM.C.3) 的合法分量界

$$
\chi_T^{\rm norm}^{-1}\left(2|\widetilde r_{T,i}^*|
 +C_i[T^{-1/4}+h(a_{T,i})]\right).
\tag{PM.C.4}
$$

真实 source 投影能量给 $\sum_t|\widetilde r_{t,i}^*|^2<\infty$。紧致性给 $Z_t\le q_+t$，于是

$$
a_{T,i}^2\le q_+^2\sum_{t<T}(t/T)^2|\widetilde r_{t,i}^*|^2\longrightarrow0.
$$

有限头逐项趋零、平方可和尾一致小，因此 (PM.C.4) 对全部 $L\ge0$ 一致趋零。这一步控制晚槽全深度的真实固定点补项。

若有限切点或小量条件不齐，可按真实强迫上界 $F_t^{\rm bd}\ge\max_{j<L}\|h_t^{(j)}\|$ 使用

$$
R^{(0)}=0,\quad R^{(j+1)}=F^{\rm bd}+|\mathsf M_T|R^{(j)},
\qquad \|\rho_T^{(L)}\|\le R_T^{(L)}.
$$

额外假设 $F_t^{\rm bd}\le F/t$ 时，原有序路径估计给

$$
\|\rho_T^{(L)}\|\le\frac FT
\sum_{k=0}^{\min(L-1,T-1)}\binom L{k+1}\frac{(\gamma\mathcal H_T)^k}{k!}
\le\frac{FL}{T}e^{2\sqrt{\gamma L\mathcal H_T}},
$$

其中 $\gamma=q_+/q_-$、$\mathcal H_T=\sum_{s<T}s^{-1}$。$F/t$ 是附加条件。

此外，固定系统深尾定理给全部 $T\ge2,L\ge0$：

$$
\|r_T^{(L)}-r_T^*\|\le
C_{\rm d}(1+\log(2+T))e^{-Ld_T},\quad
d_T=\log(1+1/(K_{\rm d}T)),\quad K_{\rm d}\ge\max(4,8q_+).
$$

对已经认证 $\|r_T^*\|\le\varepsilon-\delta_{\rm d}$ 的前缀，$0<\delta_{\rm d}<\varepsilon$，取

$$
\boxed{L_{\rm d}(T,\delta_{\rm d})=
\max\left(0,\left\lceil
\frac{\log[C_{\rm d}(1+\log(2+T))/\delta_{\rm d}]}{d_T}
\right\rceil\right).}
\tag{PM.C.5}
$$

以后每个整数 $L\ge L_{\rm d}$ 都有 $\|r_T^{(L)}\|\le\varepsilon$。固定点门槛若已对所有 $T\ge T_0$ 认证，该结论同时适用于这些前缀各自的全尾。只计算有限个前缀不能单独认证所有未来前缀；有效 $T_0$ 及常数仍使用原证明指定的认证输入。该全尾保证直接来自深尾与固定点门槛，不由两条增长路径取并推出。

## PM.D. M1：有利次阶余量与全部充分大整数对的联合尾

### PM.D.1 临界整数窗口

固定同一个实际合成预算及其 $b,C_\eta>0$、传播整数 $J\ge1$。假设对所有充分大的整数 $k$，

$$
\eta_k\le C_\eta e^{-b\sqrt k-\theta(k)},\qquad
\Psi_2(k)\le\frac b{\sqrt J}\sqrt k-\omega(k),
\tag{PM.D.1}
$$

其中 $\theta,\omega$ 非负、非降，均为 $o(\sqrt k)$，且

$$
\theta(k)+\omega(Jk)\longrightarrow+\infty.
\tag{PM.D.2}
$$

令 $x=\log\log L$、$k_-=\lfloor x^2/(4b^2)\rfloor$，并取

$$
h_L=\frac{\omega(Jk_-)-\theta(k_-)}2,
\qquad K(L)=\left\lceil\frac{(x+h_L)^2}{b^2}\right\rceil.
\tag{PM.D.3}
$$

则 $h_L=o(x)$、$K(L)\sim b^{-2}(\log\log L)^2$。设取整误差 $e_x=b\sqrt K-(x+h_L)$，则 $0\le e_x=O(x^{-1})$。由单调性，两个余量分别至少为

$$
b\sqrt K+\theta(K)-x\ge\frac{\theta(k_-)+\omega(Jk_-)}2+e_x,
$$

$$
x-b\sqrt K+\omega(JK)\ge\frac{\theta(k_-)+\omega(Jk_-)}2-e_x.
$$

两者都趋于无穷，因而在同一整数截断阶上同时有

$$
\boxed{\eta_{K(L)}\log L\to0,\qquad
\frac{\log(e+\mathcal D(JK(L)))}{\log L}\to0.}
\tag{PM.D.4}
$$

### PM.D.2 真实 matched-row 联合收敛定理

在 A 节真实轨道、核、严格过去、零初始化与共同分母协议下，若同一实际预算的 $\eta_k,\mathcal D(k),J$ 满足 (PM.D.1)–(PM.D.2)，则

$$
\boxed{\forall\varepsilon>0\ \exists N\ \forall T,L\in\mathbb N,\
T,L\ge N:\quad\|r_T^{(L)}\|_2<\varepsilon.}
\tag{PM.D.5}
$$

阈值 $N$ 可依赖固定系统、合成预算、次阶余量和容差。

证明的连接如下。由 (PM.D.4)，$s_K=o(\log L)$，且

$$
\delta(L)=\frac{C_ss_{K(L)}+\log(e+\mathcal D(JK(L)))}{\log L}\to0.
$$

在非深区 $L\le T\log T$ 有 $\log L\le2\log T$，所以充分大时 (PM.C.1) 的末项不超过

$$
T^{-c_0+2\delta(L)}\log(2T)
\le T^{-c_0/2}\log(2T),
$$

其余各项也趋零，故 $\mathfrak m_{T,L,K(L)}\to0$ 对充分大的整数对成立。上游已审围道估计在取 $R=\sqrt L/g$、固定 $g\ge1$ 时，将中心段留为 $O(g^{-2})$；中段、肩部与四条连接线由同一个 $\mathfrak m$ 和 $O(e^{g^2/2}/R)$ 控制。外尾 $V=L$ 分支使用带符号外段联合尾；$V=T^{1-c_0}$ 分支使用 $c_0\le c_{\rm shell}$ 的外壳界。先固定 $g$ 并令 $T,L$ 进入共同尾，再令 $g\to\infty$，得到齐次末槽趋零。用 (PM.C.4) 加回真实固定点补项。

在深区 $L>T\log T$，(PM.C.5) 所依据的深尾上界本身趋零，再加 $r_T^*\to0$。取两区共同阈值即得 (PM.D.5)。证明中实际核、合成预算、读出和 $J$ 始终相同。

若把 (PM.D.1) 中的 $\Psi_2$ 换为
$\Psi_3(k)=\log\log\log(e^e+\mathcal D(k))$，同一窗口另给任意预定发散路径 $L\le C_d(\log T)^d$、固定 $C_d,d>0$ 上的真实残差趋零；该三重对数推论不声称覆盖所有整数对。

### PM.D.3 已接受的真实临界实例与结论边界

后续独立稿已经构造一个固定真实守恒 AR(2)，含两个活动频率 $\alpha,2\alpha$，实际 SPD 度量有各向异性和交叉耦合。它先通过不变白化几何与输出正交变换固定同一 $A_0^{\rm syn},b,J$，再选择一个固定无理转角，使

$$
\Psi_2(k)\le(b/\sqrt J)\sqrt k-k^{1/4}
\quad\text{对全部充分大整数 }k,
\qquad
\limsup_k\Psi_2(k)/\sqrt k=b/\sqrt J>0.
$$

取 $\theta=0$、$\omega(k)=k^{1/4}$ 即满足 (PM.D.1)–(PM.D.2)，因此原真实 matched-row 具有 (PM.D.5) 的联合尾。该稿已有同版逐式与对抗复核及范围接受记录。等号相对于采用的已证合成指数和允许的传播整数；既未声称两者最优，也未解决缺少有利次阶余量的一般等号系统。原窗口 v03 的早期复核中“实际等号系统待证明”的句子，已由这一后续匹配版本结果在所述构造范围内补上。

## PM.E. 写入论文时的范围与证据

这些成果保留以下内容：真实传播代数、完整物理固定点补项、同预算有限包络、严格充分路径、临界次阶窗口、全部充分大整数对的条件联合尾、以及一个满足该条件的真实构造。旧 B3.4 所要求的全域最少同物理容差深度和必要／充分最优配对没有由这些上界自动解决。它们按历史状态留档，当前不恢复该专门研究。

来源均固定于仓库提交 `fcf87735d7104f99476d8081290d318a2044ff94`。下列路径相对于 `research_materials/archive/2026-12-11_swarm/`，原证明与审阅保留原字节；本附录只统一符号和组织论证。

| 编号与角色 | 原路径／版本 | 准确版本依据 |
|---|---|---|
| P1 完整尺度与包络勘误 | `results/P1/composite_scale_correction_v01.md` | SHA-256 `b6447995e157baeae1f65e8b8ac99ba45287d35acc4eac115c580e8eff89d484`；Git blob `50620cd46e5717b6bdf3f5c74fd5b1b45330d094` |
| P1 同版独立复核 | `results/P1/composite_scale_correction_independent_review_v01.md` | Git blob `a9909989d6443b3cba9842cba2be8b5a43d39fbe`；接受范围为同预算充分域、真实补项及固定点门槛后全尾 |
| M1 临界窗口最终稿 | `results/M1/critical_window_v03.md` | SHA-256 `873fa3fcbe432ffb73221634958389ddc416e7fe9087ebe9d238b2182d6585d9`；Git blob `7388e74fad588b0df4022ffa41bb95a42cc2748a` |
| M1 v03 常数修正复核 | `results/M1/constant_correction_review_v03.md` | SHA-256 `07619cfcc764c4c5d012e7005e15c3ad936050505f3254f615bc95ed370e5e69`；Git blob `128ecd5ceb17024610fa6f91246c84dab2a7c36a` |
| M1 v02 原完整复核 | `results/M1/revision_review_v02.md` | SHA-256 `fa7b611cba65ed4740c0bea7f525b95696f6c3ddf7181b362af3c98c35ed2a11`；与 v03 修订复核一起使用 |
| M1 真实临界构造 | `results/M1/director_actual_critical_system_v01.md` | SHA-256 `94c770fcfa1eeee330ee6e4e6d27e9b2181123f5ac726d26418f6a14ba740828` |
| M1 构造逐式复核 | `results/M1/actual_critical_system_equation_review_v01.md` | SHA-256 `c592162e3732903e18438edb46a6f9f7057ec3556a9402d17f004c71482dc5f9` |
| M1 构造对抗复核 | `results/M1/actual_critical_system_adversarial_review_v01.md` | SHA-256 `6ba5fb8b6c806f4a3b888e22aa3a81e7fd622d805eeafe596776550c999a5b0a` |
| M1 构造范围接受记录 | `results/M1/actual_critical_system_scoped_acceptance_v01.json` | 绑定上述正文、窗口、两个非作者回执；记录 `parent_closed: false` |

P1 勘误 §6 及其独立复核 §1 逐项绑定实际有限驱动、一般度量合成、跨块勘误、Haar 点值、深尾、真实固定点稳定、外壳和有序强迫共 16 项依赖。M1 v03 §5 绑定同一合成、围道与固定点输入。最终来源包应保留这些原证明及回执，不能只保存本附录摘要。



---

# 整合说明：覆盖、修正与下一阶段接口

## I.1 这次整理采用哪个版本

统一稿固定于 2026-12-12 main 的 fcf87735d7104f99476d8081290d318a2044ff94。这个版本在前一轮无噪汇总后增加了一般传播、舍入、source 终点、准备误差与上下溢的完整专题。本稿把这批结果纳入当前主线。

三类档案保留各自角色：

| 资料 | 在本稿中的用途 |
| --- | --- |
| 原始论文与 REP/TAR/CMP/PRED/GEO/REC/IMP 主题原稿 | 保留原九项结论、基本对象、后续机制与反例 |
| exact_closure 与 12/11 暂停/交接材料 | 接入一般 L2–L4、已接受条件定理、历史修正和完整原证据 |
| 最新 noiseless_precision 的00–06 | 完整接入一般计算深度、任意缺陷传播、有限精度、准备与数值范围 |

基线清单登记了此前仓库的3179个路径，暂停来源地图登记603项科研工件。它们作为逐文件来源目录保留。目录登记、旧审稿接受范围、本次实际阅读和本次重新展开证明，分别在随附审计中说明。

## I.2 结论覆盖怎样核对

| 成果群 | 主稿落点 | 原证据保留 |
| --- | --- | --- |
| 原论文全部九项编号结果 | F.9.1 逐条对应 | 原主文、附录、original-paper |
| REP、TAR、CMP、PRED | F.3–F.6、R1、噪声准备 | 四主题原件、REP-HS、规范勘误 |
| GEO及共同尺度 | F.7、R3、C9、D2 | 完整GEO原件与物理模型快照 |
| REC-01—10与静态/动态失败 | R2、R3、R5、R10 | T4、REC、早期完整快照 |
| 一般有限多频L2 | R4 | 完整谱原子、共振、认证接口及匹配复核 |
| C0/L3与旧球分布L4 | R6、R9 | C0、C审稿、C1有限样本证书 |
| 最新C3/L4 | R7、R8 | C3、谱条件、分布族、边界及两份复核 |
| 固定前缀与精确层数 | F.8、C1–C4 | DEP-FIXED、B0、Buniform深尾及接受记录 |
| 一般数值00–06 | C章 | 全部原文、论文节选、原审读与本次交叉核对 |
| IMP、共享网络与既有实验 | D章 | IMP原件、冻结实验报告、复现索引 |
| P1/M1一般可复用工具 | P/M附录 | 原尺度勘误、临界窗口、真实构造及各自回执 |
| 历史专项与未完义务 | 原状态留档 | 暂停包与原问题/范围记录 |
| 噪声既有T5/N6与后续入口 | 独立准备稿 | 原噪声信息理论和BCLS风险修正 |

“内容保留”包括详细主稿、精确来源映射和原件。专门周期及算术构造仍可从档案完整阅读，主稿优先展开一般主线及决定其边界的反例。

## I.3 已落实的关键统一与修正

| 项目 | 统一处理 |
| --- | --- |
| 拼接维数与精度位数 | $n=2d$；$p$只表示有效位数；AR阶数写$r_{\rm AR}$ |
| 物理目标与有效目标 | $W_g$、$W_h$；每项预算写清参照目标 |
| 目标范数与能量 | $A_g=\VertW_g\Vert_{\rm HS}$、$a_0=A_g^2$、$a_\star$为族能量上界 |
| 几何与因果矩阵 | 正交参数$Q$；source矩阵$\mathsf Q_T$；二阶矩$\Xi_N$ |
| 实际Gram与归一化Gram | $K_T$、$K_T^\triangle$、$\Gamma_T$、$H_T=\operatorname{tril}\Gamma_T$ |
| 核平方根与残差 | $R=G^{1/2}$；残差矩阵$\mathsf R_T$；解析圆半径$\mathfrak r_T$ |
| 对数自核与下溢 | $\lambda_t^{\rm self}$；数制绝对误差单位$\lambda$ |
| 新标签、重放、层数 | $N$、$M$、$L$独立计数；末位$T$只有$T-1$个旧标签 |
| 初始化 | 在线先验$W_0$与层初值$V^{(0)}$分别处理 |
| 原单位、归一化、RMS | 每条界标明自核因子、平方/开方与容差单位 |
| 有符号PSD核的row | 另外检查行分母非零；正指数核自动满足 |
| source与row准备 | 分开小量条件；source不引入它没有计算的row分母条件 |
| 溢出范围 | row计入层下溢；严格过去与保留自槽双头采用各自状态界 |
| 噪声二阶矩 | 固定标签揭晓前信息；增益可测性与对全部过去的独立性明确出现 |

原证明中有两处容易被传播的表述，本稿作了明确订正：

1. **半正定度量仍能产生指数核的Hilbert特征表示。** $G\succeq0$时正定核性质保留；$G\succ0$是本稿使用可逆白化与$BG^{-1/2}\pi_1$物理表示公式的条件。
2. **幂矩阵单元素峰值与零初值末位误差峰值的层号不同。** 在$T=64$的全1下三角例中，$\binom{62}{31}$分别出现在幂指数32和末位误差层数31。F.8保留两条正确公式。

这些修正在新整合稿中进行。原件及已有审核所绑定的字节保留。

## I.4 检查的范围与实际证据

本轮完成对象、量词、索引、符号和核心数学链条的交叉核对。基础稿含表示、有效目标、共享几何与固定前缀的完整证明；恢复稿展开L1、静态/动态分解、窗口、有限谱包络、主要反例、L3随机投影及L4真二阶矩/负矩/椭球低谱常数；计算稿展开Gram、resolvent、传播与舍入闭合，并以独立解析抽查和定向审读核对关键常数。

每个被直接取得的GitHub原件计算Git blob SHA和SHA-256。原始CSV的CRLF按原字节恢复后再校验。正文另检查公式编号唯一性、交叉引用、数学分隔符、表格和代码围栏。没有启动新的模型训练、扫描或恢复旧专项。

外部函数分析结果明确引用Herr–Weber/Kwapień–Mycielski的平稳Kaczmarz接口。历史无限壳定理、复杂质量尾计数和旧有理区间整数证书按各节注明的范围采用，保留原证明与复核；本轮未把旧接受记录描述成一次全新的逐份独立证明。

## I.5 仍按历史状态保留的内容

旧总报告的51/62与后续台账的53/62属于不同阶段。当前一般无噪与一般精度结论有各自已经成立的条件性定理；历史总题数继续记录旧问题合同。

B3.4的全域最少同物理容差深度、必要/充分最优配对等义务仍在原合同中保持PARTIAL。当前采用的一般充分深度及精度上界没有把它们改写为已解决。M1的一个真实临界构造已有匹配接受记录；其成立范围是给定有利次阶余量和采用的预算常数。旧特殊周期、固定频率、端点与低谷任务保持暂停。

既有冻结推理权重和后续诊断按复现索引保全。早期训练现场部分原始数据、训练checkpoint和逐批日志的缺口沿用原记录。大型权重和实验数组由原仓库索引定位，证据包主要保存本文采用的理论原件、报告与完整历史交接包。

## I.6 接到噪声研究的固定起点

下一阶段沿用同一个$B,G,W_g$、同样的更新前预测时序和同样的误差计量。首先采用干净特征、带噪标签、独立单行重启；第一步能量式、真实二阶矩噪声注入项和固定增益噪声地板见独立《噪声阶段准备稿》。

后续按顺序回答：噪声通过哪一项注入能量；固定/递减增益各自能保证什么；干净预测风险和完整算子风险如何下降；过程创新与观测误差会改变哪些条件；最后怎样把统计误差和已有数值误差预算组合。新模型的风险率、恢复和复杂度是下一阶段要证明的目标。

