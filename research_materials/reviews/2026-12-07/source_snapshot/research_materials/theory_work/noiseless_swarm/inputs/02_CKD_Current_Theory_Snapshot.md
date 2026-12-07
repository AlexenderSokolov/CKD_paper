# 二阶 CKD：当前理论快照

日期：2026-12-06（Asia/Shanghai）

这是当前 Notion 理论正文与审查材料的合并文本，供本地 agent 离线读取。正文、数学公式、证明展开、Mermaid 图与原命题编号保留；Notion 的折叠内容已展开为标题，链接已转换为普通 Markdown。章节中的历史任务与候选路线是研究材料；**当前执行范围与完成标准以配套 `01_CKD_Noiseless_Swarm_Plan.md` 为准。**

## 阅读规则与本轮边界

- 第一阶段只做无噪声、精确算术的收敛与 L1–L4，保留精确有限深度的联合 T,L。本文中的噪声、准备误差、舍入和精度部分为保留的第二阶段材料，不是当前任务。
- “已有推导”“新增补证”“独立审查通过”是不同状态。保存原稿不等于为每个证明背书；任务 A 应按计划逐式复核，而不是重新从零写一套。
- 普通 Transformer 的实验材料继续保留在仓库与 Notion 第 7 章，本轮不启动新训练。
- 两份原始报告保留各自形成时的判断；当前采用的条件和状态须与专题 C、正文及独立审查对照。原报告把 MV 窗口下界推出收缩称作 REC-10 的地方，按当前编号应为 REC-08；当前 REC-10 是反向关系。
- 仓库核对基线：`750cd0f4eb2560881828513a13d74d93779d0516`。部分当前补证只在本快照与 Notion 中，不能用旧仓库文本取代它们。后续本地提交应记录差异并保留。

## 入口与阅读分工

| 角色 | 首读内容 | 随后定位 |
| --- | --- | --- |
| Director | 配套计划、证明索引、专题 C | 研究契约、任务／命题状态与所有审查 |
| A | 第 1–4 章、第 6 章、证明索引 | L1、C1–C3、固定前缀、REC-07–10、完整 L3 |
| B | 第 1 章、第 5 章尤其 §5.11 | 第 4 章几何与第 6 章相关依赖 |
| C | 第 6 章、专题 C | 第 4 章共享几何、窗口与谱像相关原稿 |
| D | 第 6 章尤其 §6.14–6.15、配套计划 §8.4 | 对象与归一化、实际投影积与二阶矩 |

## 来源

仓库：[CKD_paper](https://github.com/AlexenderSokolov/CKD_paper)

两份完整报告：[目录](https://github.com/AlexenderSokolov/CKD_paper/tree/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06)。该目录包含 Gemini 原始 Word 与逐项数学审查全文。以下合并的是当前项目正文及采用意见，不冒充两份原报告的完整原件。



---

# 01｜问题设定与 CKD 方法

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3?pvs=204)。原编号保留。

本研究以二阶因果核下降（Causal Kernel Descent，CKD）为核心：它根据怎样的历史拟合什么目标，预测何时正确，可见方向与指定完整规律能否恢复，需要多少观察和计算。二阶动力学提供已知真值与合法轨迹，便于逐步证明和检验。Attention 构造及训练后 Transformer 分析是这套理论的实现与应用。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)


## 符号与读法

| 符号 | 在预测中指什么 |
| --- | --- |
| $x_t$，$z_t=(x_t,x_{t-1})$，$y_t=x_{t+1}$ | 当前状态、查询时可见的状态对，以及下一步才揭晓的答案。状态有 $d$ 个坐标。 |
| $A_1,A_2$，$B=[A_1\ A_2]$，$C$ | 线性二阶系统中，$Bz_t$ 产生下一状态，$Cz_t$ 还把 $x_t$ 移入下一对状态。 |
| $G_\tau,Q,a,\alpha$ | $G_\tau$ 衡量状态对的长度，$Q$ 选择族内的正交成员。训练任务中的 $a$ 与 $\alpha$ 分别指定阻尼和初始幅度。 |
| $\phi_t=\phi(z_t)\in\mathcal H$，$\kappa_t=K(z_t,z_t)$ | 核用特征内积比较两个输入，$\kappa_t=\lVert\phi_t\rVert^2$ 是当前特征的平方长度。 |
| $H,\mathsf{A},\mathsf{A}_{\rm src}$，$c_s,d_t$ | $H$ 存因果核值。$\mathsf{A}_{t,s}=d_t H_{t,s} c_s$ 给历史位置 $s$ 加权，其中 $c_s$ 调整来源列，$d_t$ 调整查询行。$\mathsf{A}_{\rm src}$ 表示只按来源自核校正。 |
| $T,L,\ell,\eta$ | $T$ 是前缀末位置，$L$ 是网络总深度，$\ell$ 是当前层，$\eta$ 是层间求解步长。在线更新若另用学习增益，记作 $\omega_t$。 |
| $v_t^\ell,u_t^\ell,V^\ell$ | 第 $\ell$ 层直接预测下一状态的 $d$ 维向量、预测下一状态对的 $2d$ 维向量，以及各位置直接预测按行堆成的矩阵。上标 $*$ 表示固定点。 |
| $r_t=y_t-v_t^*$，$h_t=\kappa_tc_ty_t$ | $r_t$ 用下一状态的物理单位计量预测误差。$h_t$ 是标签到来后，在线更新要求在当前特征上达到的值。 |
| $W_g,W_h,W_t,\theta$ | $W_g$ 是指定的物理标签表示，$W_h$ 表示有效标签。$W_t$ 是单遍吸收这条轨迹前 $t$ 个标签后的估计。$\theta$ 是执行预测的网络参数。 |
| $S,\Pi_S,\nu_t,P_t,\mathcal P_N$ | $S$ 是访问过的特征张成的闭子空间。$\Pi_S$ 投影到 $S$。$\nu_t$ 是当前单位特征，$P_t=I-\nu_t\nu_t^*$ 去掉这一方向。单遍吸收前 $N$ 个新标签时，有序积为 $\mathcal P_N=P_1\cdots P_N$。持续激励条件的窗口长度记作 $m$。 |

## 全文统一的对象、资源与结论状态

本研究的主对象是二阶 CKD。先确定拟合目标，再分析自然预测、可见恢复、完整恢复和恢复率。第一阶段同时处理精确有限深度；含噪与浮点误差理论待第一阶段核心验收后推进。Attention 的实现构造和已训练模型实验保留为应用证据。

固定 $G\succ0$，记 $R=G^{1/2}$、$w=Rz$、$n=2d$。指数核采用对称 Fock 空间

$$
K_G(z,q)=e^{z^\top Gq},\qquad
\phi(z)=\bigoplus_{k\ge0}\frac{(Rz)^{\otimes k}}{\sqrt{k!}},\qquad
W_g=BR^{-1}\pi_1.
$$

在比较恢复误差前固定 $G$、定义域、$B$ 和上述 $W_g$。$\pi_1$ 取一次特征块，$\iota_1$ 是其嵌入。核温度如单列为 $\beta>0$，就把它并入 $G$；改变 $\beta$ 时必须同步重写目标表示及范数。

| 对象 | 全文含义 | 评分尺度 |
| --- | --- | --- |
| $B=[A_1\ A_2]$ | 物理二阶线性规律 | 矩阵 Frobenius 范数 |
| $W_g$ | 预先指定的核空间物理目标 | Hilbert–Schmidt（HS）范数 |
| $S_N=\operatorname{span}\{\phi_1,\ldots,\phi_N\}$ | 有限前缀展示的方向 | 随 $N$ 改变 |
| $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$ | 整个指定观测协议的可见空间 | 在同一条恢复结论中固定 |
| $W_g\Pi_S$ | 与全部观测相容的最小范数延拓 | 可见目标，不替代事先指定的 $W_g$ |
| $W_h$ | 有效标签 $h_t=\kappa_tc_ty_t$ 的共同有限范数表示，若存在 | source 时可取 $W_g$；raw 必须另查存在性 |
| $E_N=W_g-W_N$ | 单遍吸收 $N$ 个新标签后的目标误差 | 无噪可实现、单位增益 source 下，$E_N=E_0P_1\cdots P_N$；伴随向量按反序左乘 |

| 计数或参数 | 含义 | 使用约定 |
| --- | --- | --- |
| $N$ | 不同的已揭晓标签数 | 重放旧标签不增加 $N$ |
| $T$ | 固定前缀的预测位置数 | 给定 $x_0,\ldots,x_T$，末位预测仅用 $T-1$ 个旧标签 |
| $M$ | 累计在线更新次数 | 单遍 $M=N$；重放后 $M>N$ |
| $L,\ell$ | 前缀求解的总层数与当前层数 | 同一三角方程上增加计算 |
| $p$ | 数值有效位数 | 泛化到 AR 阶数的旧局部记号 $p$ 只在对应推广段使用 |
| $\eta,\omega_t$ | 深度求解步长、标签到来后的在线增益 | 原 source 在线投影取 $\omega_t=1$ |
| $\boldsymbol\vartheta$ | 守恒轨道的旋转频率向量 | 与网络参数 $\theta$、局部算例的 $\alpha$ 区分 |

允许重放时，另按更新编号 $k$ 记估计 $W^{[k]}$ 和误差 $E^{[k]}=W_g-W^{[k]}$，$i_k$ 是第 $k$ 次更新使用的已揭晓标签索引。在同一无噪可实现、单位增益 source 设定下，

$$
E^{[k]}=E^{[k-1]}P_{i_k}
=E_0P_{i_1}\cdots P_{i_k},\qquad 1\le k\le M.
$$

此时应分别报告新标签数 $N$ 和累计更新数 $M$；重放同一标签只增加 $M$。单遍协议 $i_k=k$、$M=N$ 时，$W^{[N]}=W_N$，回到上面的记号。

原实验的 M1/M2/M3 编号保持原义。报告中的三个“修改方案”在正文统一写成“重放计算、独立重启、改变增益或先验”，避免与实验编号重名。

| 结论状态 | 怎样使用 |
| --- | --- |
| 已有完整证明 | 有明确假设、结论及可追溯证明；原有 REC、TAR、PRED 编号不改 |
| 本轮补充推导 | 正文附条件和推导；与报告原文分开署明来源，纳入后续证明复核 |
| 待闭合命题 | 写出已有引理、缺少的步骤及验收条件；不给出完成百分比 |
| 数值观察 | 指明算法、数据、精度和脚本；曲线不代替极限定理 |

## 1.1 预测时可见的信息

设状态 $x_t\in\mathbb R^d$ 由确定性的二阶递推产生：

$$
x_{t+1}=g(x_t,x_{t-1}),\qquad t\ge1.
$$

初始状态 $x_0,x_1$ 已知，函数 $g$ 在同一条轨迹上保持固定。二阶表示下一状态依赖当前和上一时刻。$d$ 表示每个时刻的状态维数。

在位置 $t$，我们已经观察到 $x_0,\ldots,x_t$。把当前预测输入和真实目标分别记为

$$
z_t=(x_t,x_{t-1})\in\mathbb R^{2d},
\qquad y_t=x_{t+1}\in\mathbb R^d.
$$

**任务是利用当前输入 ****$z_t$**** 和历史样本 ****$(z_s,y_s)_{s<t}$****，产生对 ****$y_t$**** 的预测。**历史目标 $y_s=x_{s+1}$ 已经出现在当前观测中，其中最近的一个是 $y_{t-1}=x_t$。当前位置的 $y_t$ 在下一状态到来时揭晓，随后进入下一次预测的历史。

例如 $x_{t+1}=-x_t-x_{t-1}$，从 $x_0=1,x_1=2$ 出发。预测 $x_2$ 时只有 $z_1=(2,1)$。等到 $x_2=-3$ 揭晓，预测 $x_3$ 就可以同时使用当前 $z_2=(-3,2)$ 和历史样本 $(z_1,y_1)=((2,1),-3)$。

用 $T$ 表示一个观测前缀的最后预测位置：给定 $x_0,\ldots,x_T$，算法同时维护位置 $1,\ldots,T$ 的预测，最终读取位置 $T$ 的输出。同一前缀上，第 $\ell$ 层使用前一层的结果。$L$ 是最终读取输出时选定的总层数。

```mermaid
flowchart TD
  O["观测 x₀ 至 xₜ"] --> P["当前输入 zₜ"]
  O --> H["历史样本 s＜t"]
  P --> M["预测方法"]
  H --> M
  M --> V["下一状态预测"]
  N["下一状态到来"] --> Y["真实目标 yₜ"]
  V --> E["评价预测误差"]
  Y --> E
  Y --> HN["扩充下一前缀的历史"]
```

## 1.2 状态拼接与 direct、lifted 两种预测方式

对拼接状态定义 $F(\xi,\zeta)=(g(\xi,\zeta),\xi)$，便有 $z_{t+1}=F(z_t)$。第一块产生新状态，第二块把当前状态留给下次预测。

在这套输入上，可以选择两种输出方式。令 $\Pi_x(a,b)=a$ 表示提取拼接向量的第一块。

| 方式 | 待预测对象 | 第 $\ell$ 层的变量 | 最终用于预测 $y_t$ 的读出 |
| --- | --- | --- | --- |
| direct | $y_t=x_{t+1}\in\mathbb R^d$ | $v_t^\ell\in\mathbb R^d$ | $v_t^\ell$ |
| lifted | $z_{t+1}=(x_{t+1},x_t)\in\mathbb R^{2d}$ | $u_t^\ell\in\mathbb R^{2d}$ | $\Pi_xu_t^\ell$ |

两种方式使用相同的历史输入。后面的逐层等价定理说明：当权重、步长和初值投影一致时，它们对下一状态给出完全相同的预测。

在线性二阶系统中，

$$
x_{t+1}=A_1x_t+A_2x_{t-1},
\qquad
B=[\,A_1\ \ A_2\,],\qquad y_t=Bz_t,
$$

$$
z_{t+1}=Cz_t,\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
$$

$A_1,A_2$ 是真实动力学的两个滞后系数，$B$ 读出下一状态，$C$ 推进整个拼接状态。第四章将研究 $C$ 在什么共同度量下保持长度。


### 状态拼接的完整证明与有限阶推广（REP-01）

从原递推出发，

$$
z_{t+1}=(x_{t+1},x_t)
=(g(x_t,x_{t-1}),x_t)=F(z_t).
$$

反过来，从 $z_1=(x_1,x_0)$ 迭代 $F$。写 $z_t=(a_t,b_t)$，则 $b_{t+1}=a_t$。结合初值逐步归纳，得到 $a_t=x_t$、$b_t=x_{t-1}$。第一块满足 $a_{t+1}=g(a_t,b_t)$，恢复原递推。因此两条序列一一对应。

有限阶线性递推

$$
x_{t+1}=\sum_{j=1}^p A_jx_{t-j+1}
$$

可用 $\zeta_t=(x_t,x_{t-1},\ldots,x_{t-p+1})\in\mathbb R^{pd}$ 表示。伴随矩阵的第一块行为 $[A_1\ \cdots\ A_p]$，其余块行在次对角放置 $I_d$，保存并移动历史。相同归纳给出一阶表示。

时间阶数、单步状态维数和核特征维数分别描述历史长度、每个时刻的坐标数和后续预测方法的表示空间。特定初值可使轨迹位于更小的不变子空间。最小实现阶数还取决于系数、定义域及允许的初始历史。


## 1.3 从核特征到因果权重

选定实半正定核 $K$，令 $\phi:\mathbb R^{2d}\to\mathcal H$ 为其特征映射。沿轨迹记

$$
\phi_t=\phi(z_t),\qquad
K(z_t,z_s)=\langle\phi_t,\phi_s\rangle_{\mathcal H},
\qquad
\kappa_t=K(z_t,z_t)=\|\phi_t\|_{\mathcal H}^2>0.
$$

核衡量当前位置与历史位置的特征关系。自核 $\kappa_t$ 则给出当前特征的平方长度。为使位置 $t$ 只读取自己和过去的位置，先构造因果核矩阵

$$
H_{t,s}=\mathbf1_{s\le t}K(z_t,z_s).
$$

再引入两类正标度：$c_s$ 作用在被读取的来源位置 $s$，$d_t$ 作用在当前查询位置 $t$。统一的 CKD 权重是

$$
\mathsf{A}_{t,s}=d_tH_{t,s}c_s
=\mathbf1_{s\le t}d_tK(z_t,z_s)c_s.
$$

对长度为 $T$ 的前缀，$\mathsf{A}\in\mathbb R^{T\times T}$ 下三角，且 $\mathsf{A}_{t,t}=d_t\kappa_tc_t>0$。标度从相应位置已经可见的信息计算。**$\mathsf{A}$**** 沿上下文位置加权。动力学矩阵 ****$A_1,A_2$**** 沿状态坐标作用。**这两个作用空间贯穿后面的分析。

完整 Gram 矩阵由半正定核生成。施加因果掩码后的 $H$ 一般不对称。半正定性也允许某些非对角核值为负。下一节对行归一化明确给出其所需的正行和条件。


### 同一线性目标的不同核表示

对于 $y_t=Bz_t$，线性特征 $\phi(z)=z$ 用 $W_g=B$ 表示目标。仿射特征 $\phi(z)=(1,z)$ 用 $W_g=(0,B)$ 表示目标。

度量指数核 $K_G(z,q)=\exp(z^\top Gq)$ 也能表示线性目标：在其 Fock 特征展开中，只让目标算子作用于一次分量，其余阶系数为零。第四章将计算对应的表示范数。

这些特征可以表示同一个 $g$，同时产生不同的自核、CKD 权重与有限样本评价空间。第二章会分别检查原目标和有效约束目标在所选特征中的可实现性。


## 1.4 原始核、来源校正与行归一化

raw 使用原始核值，即 $c_s=d_t=1$。source 在每个来源位置除以该位置的自核，即 $c_s=1/\kappa_s$、$d_t=1$。source 权重记为

$$
(\mathsf{A}_{\rm src})_{t,s}=\mathbf1_{s\le t}\frac{K(z_t,z_s)}{\kappa_s},
\qquad (\mathsf{A}_{\rm src})_{t,t}=1.
$$

row 再把整行除以行和。设

$$
S_t=\sum_{r\le t}K(z_t,z_r),\qquad
\widetilde S_t=\sum_{r\le t}\frac{K(z_t,z_r)}{\kappa_r}.
$$

在相应行和为正时，四种常用规则如下。

| 权重规则 | 来源标度 $c_s$ | 行标度 $d_t$ | 因果权重 $\mathsf{A}_{t,s}$ | 含义 |
| --- | --- | --- | --- | --- |
| raw | $1$ | $1$ | $H_{t,s}$ | 原始核权重 |
| source | $1/\kappa_s$ | $1$ | $H_{t,s}/\kappa_s$ | 每个来源除以自己的自核 |
| row(raw) | $1$ | $1/S_t$ | $H_{t,s}/S_t$ | 原始核权重进行行归一化 |
| row(source) | $1/\kappa_s$ | $1/\widetilde S_t$ | $H_{t,s}/(\kappa_s\widetilde S_t)$ | 先源归一化，再行归一化 |

**raw/source 选择来源位置的标度，row 调整当前整行的标度，direct/lifted 选择输出对象。**三项选择可以在统一框架中分别讨论。

令 $G=G^\top\succ0$，$\sigma_{t,s}=z_t^\top Gz_s$。度量指数核 $K_G(z_t,z_s)=\exp(\sigma_{t,s})$ 的每个核值都为正，故两类行和均为正，且 $\log\kappa_s=z_s^\top Gz_s$。

| 指数核规则 | 位置 $s\le t$ 的 Attention 权重 | 行和总为 1 | 对角总为 1 | 固定点与有效目标 |
| --- | --- | --- | --- | --- |
| raw | $\exp(\sigma_{t,s})$ | 否 | 否 | raw 固定点，$h_t=\kappa_ty_t$ |
| row(raw) | $\operatorname{softmax}_{s\le t}(\sigma_{t,s})$ | 是 | 否 | raw 固定点，$h_t=\kappa_ty_t$ |
| source | $\exp(\sigma_{t,s}-z_s^\top Gz_s)$ | 否 | 是 | source 固定点，$h_t=y_t$ |
| row(source) | $\operatorname{softmax}_{s\le t}(\sigma_{t,s}-z_s^\top Gz_s)$ | 是 | 否 | source 固定点，$h_t=y_t$ |

表中“否”表示该性质不对所有前缀恒成立。若同一有限范数算子实现所有物理标签且自核有统一上界，source 与 row(source) 的共同固定点都具有第 3 章的预测一致性。raw 需另检验缩放目标。固定前缀采用正核值时，两个 row 版本与 source 的对角均在 $(0,1]$，故 $0<\eta<2$ 保证逐层收敛。raw 按自己的最大对角选择步长。$\eta=1$ 时，未做行归一化的 source 对每个前缀都有至多 $T$ 层精确终止的保证。

| 归一化的位置 | 可直接检验的变化 |
| --- | --- |
| 来源列 | $c_s$ 从 $1$ 变为 $1/\kappa_s$，隐式算子的约束从 $h_t=\kappa_ty_t$ 变为 $h_t=y_t$。 |
| 查询行 | 正对角阵 $D$ 同时乘在 $\mathsf{A}V=b$ 的两边，得到 $D\mathsf{A}V=Db$。固定点相同，每层使用的求解矩阵改变。 |

## 1.5 层更新、历史残差与输出等价

固定观测前缀和权重 $\mathsf{A}$，选步长 $\eta>0$。默认从 $v_t^0=0$ 开始。第 $\ell+1$ 层同时读取上一层的全部预测，更新为

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
\bigl(v_s^\ell-\mathbf1_{s<t}y_s\bigr).
$$

把当前位置与历史位置分开，可以直接看出算法如何使用信息：

$$
v_t^{\ell+1}
=(1-\eta \mathsf{A}_{t,t})v_t^\ell
+\eta\sum_{s<t}\mathsf{A}_{t,s}(y_s-v_s^\ell).
$$

第一项调整当前位置的预测，第二项汇总已经观察到的历史目标与上一层预测之间的残差。预测值的加权和包含 $s=t$，历史目标的加权和限于 $s<t$。从零初值出发，第一层就是

$$
v_t^1=\eta\sum_{s<t}\mathsf{A}_{t,s}y_s.
$$

```mermaid
flowchart TD
  V["上一层全部预测"] --> P["加权预测：s≤t"]
  Y["已观察历史目标"] --> B["加权目标：s＜t"]
  A["共同位置权重 𝖠"] --> P
  A --> B
  P --> U["当前值 −η预测和 ＋η目标和"]
  B --> U
  V --> U
  U --> N["下一层全部预测"]
  N --> V
```

lifted CKD 从 $u_t^0=0$ 开始，用相同权重和步长预测整个下一拼接状态：

$$
u_t^{\ell+1}
=u_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
\bigl(u_s^\ell-\mathbf1_{s<t}z_{s+1}\bigr).
$$

**逐层等价定理。**更一般地，只要两种迭代使用相同标量权重 $\mathsf{A}$、相同步长，且初值满足 $v_t^0=\Pi_xu_t^0$，就有

$$
v_t^\ell=\Pi_xu_t^\ell
\qquad\text{对每个位置 }t\text{ 和每层 }\ell\ge0.
$$

证明的核心是 $\Pi_xz_{s+1}=y_s$，以及线性投影可以移入标量加权和。这让两种输出表示共用后面的预测分析。


### 逐层等价的完整证明（REP-02）

对 lifted 更新施加 $\Pi_x$：

$$
\begin{aligned}
\Pi_xu_t^{\ell+1}
&=\Pi_xu_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
 \bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}\Pi_xz_{s+1}\bigr)\\
&=\Pi_xu_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}
 \bigl(\Pi_xu_s^\ell-\mathbf1_{s<t}y_s\bigr).
\end{aligned}
$$

初始层的投影与 direct 初值一致。假设第 $\ell$ 层在所有位置一致，把 $\Pi_xu_s^\ell=v_s^\ell$ 代入上式，就得到第 $\ell+1$ 层的 direct 更新。归纳完成证明。

这条等价使用共同标量权重、相同步长与初始化投影。固定点唯一性还会用到对角非零。若两套深度迭代收敛，对逐层等式取极限即可得到固定点第一块等价。


实现时，两个 Attention 头分别提供加权预测项和移位后的历史目标项。第五章在已经定义清楚的这条更新上给出 token、分数、分母和读出构造，并讨论分块计算的问题。

## 1.6 固定前缀的三角方程与唯一解

令 $V^\ell\in\mathbb R^{T\times d}$ 的第 $t$ 行为 $(v_t^\ell)^\top$，并将已知的历史目标和记为

$$
b_t=\sum_{s<t}\mathsf{A}_{t,s}y_s,
\qquad b\in\mathbb R^{T\times d}.
$$

层更新可以写成

$$
V^{\ell+1}=(I-\eta \mathsf{A})V^\ell+\eta b.
$$

固定点 $V^*$ 指在同一前缀上再执行一层更新仍保持不变的预测集合。因为 $\eta>0$，它满足

$$
\mathsf{A}V^*=b,
\qquad
\mathsf{A}_{t,t}v_t^*=\sum_{s<t}\mathsf{A}_{t,s}(y_s-v_s^*).
$$

$\mathsf{A}$ 下三角且对角为正，因而可以按时间顺序唯一求解：第一行给出 $v_1^*=0$。前 $t-1$ 行已知后，第 $t$ 行确定 $v_t^*$。

代入 $\mathsf{A}_{t,s}=d_tK(z_t,z_s)c_s$，约去正行标度 $d_t$，得到

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(z_t,z_s)c_s(y_s-v_s^*).
$$

所以正行缩放保留固定点：raw 与 row(raw) 的固定点相同，source 与 row(source) 的固定点相同。行缩放后的有限层输出与收敛速度将在第五章讨论。

若不同长度前缀在共同位置上使用相同权重，上述递归也完全相同。因此，各个前缀的固定点能够接成同一条因果预测序列。这项前缀一致性使我们可以在后续章节沿时间讨论 $v_t^*$。


### 固定点唯一性、前缀一致性与矩阵写法（REP-03、TAR-01）

下三角矩阵的行列式为对角元素之积。由 $\mathsf{A}_{t,t}>0$ 可知 $\mathsf{A}$ 可逆，方程 $\mathsf{A}V^*=b$ 唯一可解。逐行写为

$$
v_t^*=\mathsf{A}_{t,t}^{-1}\sum_{s<t}\mathsf{A}_{t,s}(y_s-v_s^*).
$$

取两个前缀 $T'<T$，假设它们在共同位置的权重相同。第一行均为零。如果共同前 $t-1$ 行一致，第 $t$ 行回代式的权重、历史目标和历史预测也一致，故第 $t$ 行一致。由归纳，结论对全部共同位置成立。按每行可见数据计算的因果核权重满足这一前提。若标度依赖最终截断长度，则应检查其共同位置是否保持相同。

还可把目标按行排成 $Y$，令 $D_{\mathsf{A}}=\operatorname{diag}(\mathsf{A}_{11},\ldots,\mathsf{A}_{TT})$，写出

$$
b=(\mathsf{A}-D_{\mathsf{A}})Y,\qquad
V^{\ell+1}=V^\ell-\eta\bigl(\mathsf{A}V^\ell-(\mathsf{A}-D_{\mathsf{A}})Y\bigr).
$$

$\mathsf{A}-D_{\mathsf{A}}$ 严格下三角，因此乘积只读取已知历史目标。即使把最后一个待预测目标形式上列入 $Y$，它也不参与乘积。逐行的 $b_t$ 写法直接展示了同一个因果结构。


## 1.7 固定前缀的层数与增长的上下文

固定 $T$ 并增加 $\ell$，研究的是同一线性系统的求解。两次迭代作差得到

$$
V^\ell-V^*=(I-\eta \mathsf{A})^\ell(V^0-V^*).
$$

三角矩阵的特征值是对角元素。因此

$$
\max_{t\le T}|1-\eta \mathsf{A}_{t,t}|<1
$$

保证固定前缀上的深度迭代收敛。特别地，source 的 $\mathsf{A}=\mathsf{A}_{\rm src}$ 具有单位对角。当 $\eta=1$ 时，$I-\mathsf{A}_{\rm src}$ 严格下三角，$(I-\mathsf{A}_{\rm src})^T=0$，所以 $V^{T}=V^*$。

沿轨迹增加时间 $t$，研究的是固定点预测本身。定义预测残差

$$
r_t:=y_t-v_t^*.
$$

预测一致性要求 $\|r_t\|\to0$。这一结论需要结合真实目标的特征表示、核的自尺度和归一化选择，第二、三章将逐步给出条件。

对实际使用的深度路径 $L(T)$，最终误差分解为

$$
y_T-v_T^{L(T)}
=\underbrace{y_T-v_T^*}_{\text{固定点预测误差}}
+\underbrace{v_T^*-v_T^{L(T)}}_{\text{有限层求解误差}}.
$$

```mermaid
flowchart TD
  T["给定上下文 T"] --> L["选择总深度 L"]
  T --> F["求得固定点预测"]
  L --> V["有限层预测"]
  V --> S["有限深度求解误差（I03）"]
  F --> S
  F --> P["固定点预测误差"]
  Y["下一状态真实值"] --> P
  S --> E["实际输出总误差"]
  P --> E
```

第一项由轨迹上的预测预算控制，第二项由固定前缀上的计算深度控制。精确 source 构造采用 $L(T)=T$，先精确到达 source 固定点，再使用预测一致性。


### 三角收敛判据与有限步终止的证明

设 $M=I-\eta \mathsf{A}$。它是三角矩阵，谱半径为

$$
\rho(M)=\max_{t\le T}|1-\eta \mathsf{A}_{t,t}|.
$$

有限维矩阵在 $\rho(M)<1$ 时有 $M^\ell\to0$。由误差递推，$V^\ell\to V^*$。这也可从 Jordan 形式看出：每个 Jordan 块给出的多项式因子均由对应特征值的几何衰减压倒。

对于 source、$\eta=1$，$M=I-\mathsf{A}_{\rm src}$ 为 $T\times T$ 严格下三角矩阵。$M^k$ 的非零项只能出现在第 $k$ 条次对角线及以下。$k=T$ 时没有可用位置，故 $M^T=0$。于是任意初值都满足 $V^{T}=V^*$。

一般 $\mathsf{A}_{t,t}>0$ 时，可选择 $0<\eta<2/\max_{t\le T}\mathsf{A}_{t,t}$ 满足判据。source 的单位对角给出 $0<\eta<2$。row(source) 的对角由其行和决定，应按相应权重核验步长和深度结论。


## 1.8 用在线投影表示固定点

固定点递归还可以整理成沿时间更新的算子。令 $\phi_s^*$ 表示线性泛函 $f\mapsto\langle\phi_s,f\rangle_{\mathcal H}$，定义

$$
W_0=0,\qquad
W_t=\sum_{s\le t}c_sr_s\phi_s^*,
\qquad W_t:\mathcal H\to\mathbb R^d.
$$

其中 $r_s\phi_s^*$ 是秩一算子。预测位置 $t$ 时使用已经由历史构成的 $W_{t-1}$。从固定点方程得到

$$
\kappa_tc_tv_t^*=W_{t-1}\phi_t,
\qquad
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t}.
$$

再定义该算子更新的**有效约束目标**

$$
h_t:=\kappa_tc_ty_t.
$$

当真实目标 $y_t$ 到来后，$W_t-W_{t-1}=c_tr_t\phi_t^*$，从而

$$
W_t
=W_{t-1}
+\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

这就是后面比较归一化机制的核心公式。

| 选择 | 有效约束目标 $h_t$ | 对真实下一状态的预测 $v_t^*$ | 观测后增量 $W_t-W_{t-1}$ |
| --- | --- | --- | --- |
| raw | $\kappa_ty_t$ | $W_{t-1}\phi_t/\kappa_t$ | $r_t\phi_t^*$ |
| source | $y_t$ | $W_{t-1}\phi_t$ | $(r_t/\kappa_t)\phi_t^*$ |

预测任务的真实目标始终是 $y_t$。$h_t$ 描述隐式算子在当前特征方向上满足的线性约束，读出公式则把算子输出换回真实状态的尺度。

更新后直接计算可得 $W_t\phi_t=h_t$。在有限维特征的 Frobenius 几何、或一般特征的 Hilbert–Schmidt 几何中，这一步是把 $W_{t-1}$ 正交投影到仿射约束集

$$
\mathcal C_t=\{W:W\phi_t=h_t\}.
$$

这称为 Kaczmarz 更新。$V^\ell$ 记录固定前缀上的层计算，$W_t$ 则把这套计算的固定点序列表示为沿时间的投影过程。第五章将说明固定 Attention 参数怎样在输入上下文上实现前一种计算。

如果同一个有界算子 $W_g:\mathcal H\to\mathbb R^d$ 在整条研究轨迹上满足

$$
y_t=W_g\phi_t\qquad\text{对所有 }t,
$$

就称物理标签在选定特征中可实现。对 source 规则，定义 $E_t=W_g-W_t$，其读出满足

$$
r_t=E_{t-1}\phi_t.
$$

第三章由此推导能量下降和预测预算。第六章研究要把整个 $E_t$ 压到零，还需要哪些轨迹激励条件。


### 在线表示与正交投影的完整推导（TAR-02）

由固定点递归和核内积，

$$
\begin{aligned}
\kappa_tc_tv_t^*
&=\sum_{s<t}c_sr_sK(z_t,z_s)\\
&=\left(\sum_{s<t}c_sr_s\phi_s^*\right)\phi_t
=W_{t-1}\phi_t.
\end{aligned}
$$

因此 $h_t-W_{t-1}\phi_t=\kappa_tc_t(y_t-v_t^*)=\kappa_tc_tr_t$，代入秩一增量就得到 Kaczmarz 公式。它也说明该表示与固定点递归逐项一致。

令 $\delta_t=h_t-W_{t-1}\phi_t$，$\Delta_t=\delta_t\phi_t^*/\kappa_t$。因为 $\phi_t^*\phi_t=\kappa_t$，有 $(W_{t-1}+\Delta_t)\phi_t=h_t$。

任意其他可行增量 $D$ 都可写成 $D=\Delta_t+R$，其中 $R\phi_t=0$。Hilbert–Schmidt 内积满足

$$
\langle\Delta_t,R\rangle_{\rm HS}
=\frac{\langle\delta_t,R\phi_t\rangle_{\mathbb R^d}}{\kappa_t}
=0.
$$

于是 $\|D\|_{\rm HS}^2=\|\Delta_t\|_{\rm HS}^2+\|R\|_{\rm HS}^2$。$\Delta_t$ 是唯一最小范数增量，得到正交投影解释。

本项目输出空间为有限维 $\mathbb R^d$。有界线性表示算子自动具有有限 Hilbert–Schmidt 范数。后续预算使用的是同一算子对全部研究时刻的实现及其统一范数。有限周期的插值则在有限特征张成上建立，专题 A 将明确它的评价空间。


## 1.9 上下文改变了哪个预测器

本章出现了三类不同参数。动力学参数 $A_1,A_2$（或一般函数 $g$）属于产生数据的真实系统。历史算子 $W_t$ 是当前这条轨迹的历史残差所确定的隐式预测表示。第 5 章的网络参数 $\theta$ 决定如何计算核权重、汇总残差和读出结果。

**上下文增加时，隐式预测器 ****$W_t$**** 可以变化，而实现该计算的网络参数 ****$\theta$**** 可以保持固定。**这就是本构造所展示的上下文适应机制。固定点与 Kaczmarz 的等价说明这套隐式计算在做什么。训练所得模型的机制还要用同一历史上的输入干预和预测对照判断。

$W_g$ 是为理论比较选择的真实目标表示。沿一条有限覆盖的轨迹，可能有多个算子在已访问特征上输出相同标签。因此“恢复 $W_g$”需要先明确比较的是哪个特征空间、哪个指定表示，以及是在访问子空间上恢复还是在整个定义域上恢复。第 6 章会把这些对象分开定义。

下表给出四种陈述各自的量词。第 6 章另将恢复分成 L1（轨迹预测）、L2（可见空间）、L3（指定完整算子）和 L4（完整算子的定量速率）。其中 $L$ 单独出现在公式里时表示总深度。

| 保证 | 固定什么、改变什么 | 所需结论 |
| --- | --- | --- |
| 表示等价 | 同权重、同层数、同初值投影 | $v_t^\ell=\Pi_xu_t^\ell$ |
| 深度收敛 | 固定前缀 $T$，增加计算层数 $\ell$ | $V^\ell\to V^*$ |
| 预测一致性 | 沿同一轨迹增加时间 $t$ | $y_t-v_t^*\to0$ |
| 算子恢复 | 固定特征表示和指定目标算子 | $\lVert W_g-W_t\rVert\to0$，或其在指定子空间上的限制趋零 |


#### 延伸阅读与证明出处

[论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文 §2：问题与 CKD](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) · [论文 §3：主要结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)


下一章见 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。接下来以 $h_t=\kappa_tc_ty_t$ 为起点，解释 raw 与 source 为什么会进入不同的目标实现问题。

## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| 有效目标 | §1.4、§1.8；第 2 章 | source 约束物理标签，raw 约束自核缩放标签；新增四类输入域的可表示性分析 | WP0–1：固定对象与目标，封存基础定理 |
| 有限深度 | §1.7；第 5 章 | source 有限终止；交替与四周期证书；非周期粗联合界有明确证明链 | 第一阶段 WP5：精确联合长度与深度；第二阶段 WP8：有限精度 |
| 训练后模型 | §1.9；第 7 章 | 规定双头与普通模型四格分析已完成 | 应用证据保留；核心任务转为 CKD 自身 L1—L4 |

具体产出与完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

# 02｜固定点的目标机制

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05?pvs=204)。原编号保留。

为什么两组 Attention 权重都用来预测 $y_t=x_{t+1}$，却可能学到不同的映射？把 CKD 的固定点逐行展开，便能读出每个历史残差怎样更新算子。来源校正决定算子要满足的标签。同步缩放整个查询行决定达到固定点的计算过程。输入始终是二阶状态对 $z_t=(x_t,x_{t-1})$。[01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3)


## 2.1 前缀上的预测对象与因果方程

固定前缀 $T$，将预测 $v_t^\ell\in\mathbb R^d$ 和标签 $y_t$ 逐行堆成 $V^\ell,Y\in\mathbb R^{T\times d}$。$\ell$ 计同一个前缀上的计算层数。选实半正定核 $K$，特征 $\phi_t=\phi(z_t)\in\mathcal H$ 和自核 $\kappa_t=\|\phi_t\|^2>0$。记 $H_{t,s}=\mathbf1_{s\le t}\langle\phi_t,\phi_s\rangle$。$H$ 是完整 Gram 矩阵的因果下三角部分。查询行用正标度 $d_t$，来源列用正标度 $c_s$。写 $D_d,D_c,D_\kappa$ 为相应对角矩阵，则 $\mathsf{A}=D_dHD_c$，$D_{\mathsf{A}}=\operatorname{diag}(\mathsf{A}_{t,t})=D_dD_\kappa D_c$。

预测端读到当前位置，标签端只读严格历史。对非零步长 $\eta$，CKD 的更新及其固定点满足

$$
V^{\ell+1}=V^\ell-\eta\{\mathsf{A}V^\ell-(\mathsf{A}-D_{\mathsf{A}})Y\},\qquad \mathsf{A}V^*=(\mathsf{A}-D_{\mathsf{A}})Y .
$$

$\mathsf{A}$ 的对角元为 $d_t\kappa_tc_t>0$，所以固定点唯一。第 $t$ 个输出与 $y_t$ 和将来标签无关。前缀延长时，若既有各行的权重保持不变，旧位置的解也保持不变。于是可以沿数据时间讨论 $v_1^*,v_2^*,\ldots$。把真实预测残差记作 $r_t=y_t-v_t^*$，堆成 $R=Y-V^*$，其闭式为

$$
R=D_c^{-1}H^{-1}D_\kappa D_cY.
$$


#### TAR-01 ｜对角目标排除与三角回代

逐行展开原更新：

$$
v_t^{\ell+1}
=v_t^\ell-\eta\sum_{s\le t}\mathsf{A}_{t,s}v_s^\ell
+\eta\sum_{s<t}\mathsf{A}_{t,s}y_s.
$$

第一组和是 $(\mathsf{A}V^\ell)_t$，第二组和是 $((\mathsf{A}-D_{\mathsf{A}})Y)_t$，所以得到矩阵式。由于 $\mathsf{A}-D_{\mathsf{A}}$ 严格下三角，第 $t$ 行只读取过去目标，最后一行目标 $y_T$ 也被排除。

固定点要求 $\eta(\mathsf{A}V^*-(\mathsf{A}-D_{\mathsf{A}})Y)=0$。由于 $\eta\ne0$，等价于上述线性系统。$\mathsf{A}$ 下三角且 $\mathsf{A}_{t,t}=d_t\kappa_tc_t>0$，因此可逆，解唯一。

用 $R=Y-V^*$，有

$$
\mathsf{A}R=\mathsf{A}Y-\mathsf{A}V^*=D_{\mathsf{A}}Y.
$$

又 $D_{\mathsf{A}}=D_dD_\kappa D_c$ 且 $\mathsf{A}=D_dHD_c$，左乘 $D_d^{-1}$ 得

$$
HD_cR=D_\kappa D_cY.
$$

再依次左乘 $H^{-1}$、$D_c^{-1}$ 得到闭式。矩阵乘法次序决定这个结果，其中 $H^{-1}$ 与 $D_\kappa$ 或 $D_c$ 一般不可交换。

逐行也可写成

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(z_t,z_s)c_s(y_s-v_s^*).
$$

第一位置的右端为空，故 $v_1^*=0$。以后每一行由过去残差确定。这与 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) 的固定点递推一致。


```mermaid
flowchart TD
H["因果核 H 与标签 Y"] --> A["位置权重 𝖠 与历史标签和"]
  C["来源标度 c"] --> A
  D["查询行标度 d"] --> A
  A --> F["三角固定点 V*"]
  F --> R["消去行标度后的残差闭式"]
  R --> W["历史算子 W 与有效目标（I01）"]
  C --> W
  A --> E["有限深度误差矩阵（I03）"]
  D --> E
```

## 2.2 更新前读出、有效目标与正交投影

将因果固定点的第 $t$ 行除以 $d_t$。右端只含历史残差，恰能用一个算子打包。令 $\phi_s^*$ 为泛函 $f\mapsto\langle\phi_s,f\rangle$，$W_0=0$，$W_{t-1}=\sum_{s<t}c_sr_s\phi_s^*:\mathcal H\to\mathbb R^d$。则预测、目标到来后的约束残差和更新依次是

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\qquad
h_t=\kappa_tc_ty_t,\qquad
\delta_t=h_t-W_{t-1}\phi_t=\kappa_tc_tr_t,
$$

$$
W_t=W_{t-1}+\frac{\delta_t}{\kappa_t}\phi_t^*.
$$

$W_t$ 是表示固定点序列的历史算子。更新使 $W_t\phi_t=h_t$，且修改量是所有满足这一约束的修改中 Hilbert–Schmidt（有限维即 Frobenius）范数最小的一个。这就是对当前仿射约束的正交 Kaczmarz 投影。当前约束总能满足，以后对其他位置投影时仍可能改变当前方向上的取值。

| 规则 | 来源标度 $c_t$ | 约束目标 $h_t$ | 更新前预测 $v_t^*$ | 更新量 $W_t-W_{t-1}$ |
| --- | --- | --- | --- | --- |
| raw | $1$ | $\kappa_ty_t$ | $W_{t-1}\phi_t/\kappa_t$ | $r_t\phi_t^*$ |
| source | $1/\kappa_t$ | $y_t$ | $W_{t-1}\phi_t$ | $r_t\phi_t^*/\kappa_t$ |


#### TAR-02 ｜从固定点方程导出在线投影

令 $r_t=y_t-v_t^*$，$W_0=0$，并定义

$$
W_t=\sum_{s\le t}c_sr_s\phi_s^*.
$$

其中 $\phi_s^*:\mathcal H\to\mathbb R$ 是与 $\phi_s$ 对应的线性泛函，$c_sr_s\phi_s^*$ 是从特征空间到输出空间的秩一算子。

第 $t$ 行固定点方程除以 $d_t$ 后为

$$
\kappa_tc_tv_t^*
=\sum_{s<t}K(z_t,z_s)c_sr_s.
$$

由核表示和 $W_{t-1}$ 定义，右端正好是 $W_{t-1}\phi_t$，故

$$
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t}.
$$

从 $h_t=\kappa_tc_ty_t$ 中减去 $W_{t-1}\phi_t$：

$$
h_t-W_{t-1}\phi_t
=\kappa_tc_t(y_t-v_t^*)
=\kappa_tc_tr_t.
$$

又定义直接给出 $W_t-W_{t-1}=c_tr_t\phi_t^*$，代入即可得到

$$
W_t-W_{t-1}
=\frac{h_t-W_{t-1}\phi_t}{\kappa_t}\phi_t^*.
$$

正自核、正标度、核特征和因果方程保证每一步更新都定义良好。共同插值算子存在，意味着同一算子能同时满足所有已列约束。非周期访问中，一次早期冲突也可能与尾部残差趋零并存，见专题 A。


#### TAR-03 ｜可行修正与正交最小范数性质

令 $\delta_t=h_t-W_{t-1}\phi_t$。取

$$
U_0=\frac{\delta_t}{\kappa_t}\phi_t^*.
$$

因为 $\phi_t^*\phi_t=\kappa_t$，有 $U_0\phi_t=\delta_t$，所以 $W_{t-1}+U_0$ 满足当前约束。

任意另一修正 $U$ 若同样满足 $U\phi_t=\delta_t$，可写成 $U=U_0+Z$，其中 $Z\phi_t=0$。Hilbert–Schmidt 内积满足

$$
\langle U_0,Z\rangle_{\mathrm{HS}}
=\frac{\langle\delta_t,Z\phi_t\rangle}{\kappa_t}=0.
$$

于是

$$
\lVert U\rVert_{\mathrm{HS}}^2
=\lVert U_0\rVert_{\mathrm{HS}}^2+\lVert Z\rVert_{\mathrm{HS}}^2
\ge\lVert U_0\rVert_{\mathrm{HS}}^2.
$$

最小修正唯一地在 $Z=0$ 时取得，这就证明了正交投影性质。有限维时，它是 Frobenius 内积下的最小范数修正。


**共同表示决定比较对象。**若同一 $W_h$ 在全部研究时刻满足 $W_h\phi_t=h_t$，则令 $P_t=I-\phi_t\phi_t^*/\kappa_t$，有 $W_h-W_t=(W_h-W_{t-1})P_t$。原目标可实现 $W_g\phi_t=y_t$ 时，source 可直接取 $W_h=W_g$。raw 若仍与 $W_g$ 比较，会多出一个驱动项：

$$
W_g-W_t=(W_g-W_{t-1})P_t+(\kappa_t^{-1}-1)y_t\phi_t^* .
$$

在存在共同 HS 表示 $W_h$ 时，这个投影沿每一步消耗的能量为

$$
\|W_h-W_{t-1}\|_{\rm HS}^2-\|W_h-W_t\|_{\rm HS}^2
=\frac{\|\delta_t\|^2}{\kappa_t}=\kappa_t c_t^2\|r_t\|^2.
$$

这同时解释后续结果中的两个权重：raw 累加 $\kappa_t\|r_t\|^2$，source 累加 $\|r_t\|^2/\kappa_t$。两者都要求比较算子实现对应规则的有效目标。

常自核 $\kappa_t\equiv\kappa$ 时，raw 可取 $W_h=\kappa W_g$。当自核变化时，需检验缩放后的标签是否仍保留特征之间的线性关系。有限周期的充要判据见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)。


#### TAR-03 ｜以共同目标表示为参照的误差递推

在 source 情形记 $E_t=W_g-W_t$。其更新为 $W_t=W_{t-1}+(y_t-W_{t-1}\phi_t)\phi_t^*/\kappa_t$。代入 $y_t=W_g\phi_t$，得到

$$
W_g-W_t=(W_g-W_{t-1})\left(I-\frac{\phi_t\phi_t^*}{\kappa_t}\right)=E_{t-1}P_t.
$$

raw 更新可写成 $W_t=W_{t-1}P_t+y_t\phi_t^*$。利用 $W_g(I-P_t)=y_t\phi_t^*/\kappa_t$，有

$$
\begin{aligned}
W_g-W_t
&=(W_g-W_{t-1})P_t+W_g(I-P_t)-y_t\phi_t^*\\
&=(W_g-W_{t-1})P_t+\left(\frac1{\kappa_t}-1\right)y_t\phi_t^*.
\end{aligned}
$$

若存在 $W_h\phi_t=\kappa_ty_t$，则 $W_h(I-P_t)=y_t\phi_t^*$，从同一展开得到 $(W_h-W_t)=(W_h-W_{t-1})P_t$。以上均按行算子在右侧乘投影，乘法次序保持一致。


## 2.3 行缩放与列校正分别改变什么

前缀闭式消去了 $D_d$，所以固定 $c$ 后，两边同步乘任何正对角行缩放都保持 $V^*$。列标度 $D_c$ 留在闭式中。把 raw 和 source 分别代入，得到

$$
V^{\mathrm{raw}}-V^{\mathrm{src}}
=(D_\kappa H^{-1}-H^{-1}D_\kappa)Y .
$$

在第二个位置，raw 预测为 $K(z_2,z_1)y_1/\kappa_2$，source 为 $K(z_2,z_1)y_1/\kappa_1$。两者何时一致还取决于历史耦合和标签。例如第 1 章的标量轨迹上，$z_1=(2,1),z_2=(-3,2),y_1=-3$。选齐次线性核，$K(z_2,z_1)=-4$，两个自核分别为 $5,13$。于是 raw 预测 $12/13$，source 预测 $12/5$。两者都只用同一个已经揭晓的标签。

设 $\mathsf{A}_{\rm src}=HD_\kappa^{-1}$，$S_t=\sum_{s\le t}H_{t,s}$，$\widetilde S_t=\sum_{s\le t}(\mathsf{A}_{\rm src})_{t,s}$。下表的行归一化要求对应行和为正。

| 权重 | 第 $t$ 行第 $s$ 列 | 对角元 | 共享固定点的组别 |
| --- | --- | --- | --- |
| raw | $H_{t,s}$ | $\kappa_t$ | raw |
| row(raw) | $H_{t,s}/S_t$ | $\kappa_t/S_t$ | raw |
| source | $(\mathsf{A}_{\rm src})_{t,s}$ | $1$ | source |
| row(source) | $(\mathsf{A}_{\rm src})_{t,s}/\widetilde S_t$ | $1/\widetilde S_t$ | source |

特别地，未做行缩放的 source 满足 $D_{\mathsf{A}_{\rm src}}=I$。其层更新是 $V^{\ell+1}=V^\ell-\eta \mathsf{A}_{\rm src}V^\ell+\eta(\mathsf{A}_{\rm src}-I)Y$。当 $\eta=1$ 时，$I-\mathsf{A}_{\rm src}$ 严格下三角，任意初值至多 $T$ 层到达精确解。row(source) 的对角通常改变，终止层数应重新判断。


#### TAR-04 ｜两边同步行缩放保留因果方程

设 $R_d$ 为任意正对角矩阵。对新权重 $\widehat{\mathsf{A}}=R_d\mathsf{A}$，有

$$
D_{\widehat{\mathsf{A}}}=R_dD_{\mathsf{A}},
\qquad
\widehat{\mathsf{A}}-D_{\widehat{\mathsf{A}}}=R_d(\mathsf{A}-D_{\mathsf{A}}).
$$

故新固定点方程为

$$
R_d\mathsf{A}V=R_d(\mathsf{A}-D_{\mathsf{A}})Y.
$$

左乘 $R_d^{-1}$ 后恰好回到原方程。因此正行缩放保持全部固定点。在当前可逆条件下就是保持同一个唯一固定点。raw 与 row(raw)、source 与 row(source) 分别属于这种关系。

这一等价要求方程两侧同步缩放。对于两个 softmax 头，它对应预测端与目标端使用匹配的行分母。不同分母会改变两侧的相对比例。

有限深度更新分别由 $I-\eta \mathsf{A}$ 和 $I-\eta R_d\mathsf{A}$ 控制，通常沿不同路径到达共同固定点。


#### TAR-04 ｜重复单位特征的两位置例子

取

$$
\mathsf{A}_{\rm src}=\begin{pmatrix}1&0\\1&1\end{pmatrix},
\qquad
\overline{\mathsf{A}_{\rm src}}=\begin{pmatrix}1&0\\1/2&1/2\end{pmatrix},
\qquad y_1=1,\quad v^0=0,\quad\eta=1.
$$

source 的第一步为 $(v_1^1,v_2^1)=(0,1)$。row(source) 的第一步为 $(0,1/2)$。两者固定点都为 $(0,1)$，但到达方式不同。这个例子可以由重复的单位自核特征得到，是直接检查矩阵语义的最小算例。

两者对应的有限层预测、终止层数与数值稳定性，由各自的实际矩阵决定。


#### TAR-04 ｜raw 与 source 的固定点之差

由第 2.1 节的残差闭式得

$$
V^{\mathrm{raw}}=Y-H^{-1}D_\kappa Y,
\qquad
V^{\mathrm{src}}=Y-D_\kappa H^{-1}Y.
$$

于是

$$
V^{\mathrm{src}}-V^{\mathrm{raw}}
=\bigl(H^{-1}D_\kappa-D_\kappa H^{-1}\bigr)Y.
$$


核半正定允许非对角核值有负号。若要求归一化对角不超过 $1$，非负核值是充分条件。行和仅为正还不足。度量指数核 $K(z,q)=\exp(z^\top Gq)$ 满足该符号条件。


#### TAR-04 ｜带符号核的正行和与零行和

PSD 核允许非对角核值为负。以线性特征 $z_1=(1,-1)$、$z_2=(-2,1)$ 为例，$\kappa_1=2,\kappa_2=5,K(z_2,z_1)=-3$。第二行 raw 行和为 $2$，虽然为正，但 row(raw) 的第二对角为 $5/2>1$。因此，对角位于 $(0,1]$ 的结论使用非负权重这一附加条件。

若改用 $z_2=(-1,1)$，第二行核和为零，行归一化没有定义。对指数核，因果块中的权重严格为正，行和为正且归一化对角不超过一，因而适用于对应的行 softmax。


对应 Attention 时还须指定归一化的方向。source 指数分数为 $z_t^\top Gz_s-\log\kappa_s$。直接取指数加权求和实现 $\mathsf{A}_{\rm src}$。再做行 softmax 则实现 row(source)。两个头分别处理预测和严格历史标签时，后者在边界使用零值、零分数占位项，对应前者自分数为零的项，因此分母相同。只缩放方程一侧会改变固定点。raw 指数头的自分数则为 $z_t^\top Gz_t$。若要做同样的行缩放，边界分母必须补入该查询对应的自项，固定零分数一般不够。具体构造与深度终止条件见 [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。

## 2.4 同一个固定点的深度求解与优化刻画

前两节沿时间更新 $W_t$。若固定前缀，只增加计算层数，令 $b=(\mathsf{A}-D_{\mathsf{A}})Y$，则每层用 $\mathsf{A}V^\ell-b$ 修正位置矩阵，误差按 $I-\eta \mathsf{A}$ 传播。这是线性方程的 Richardson 迭代。同步行缩放改变该迭代矩阵，即使两个系统有相同固定点，有限层输出仍可能不同。

因果方程、标量损失和迭代方向有以下精确联系。

| 问题 | 条件或结果 |
| --- | --- |
| 能否用标量损失表征固定点？ | $\mathsf{A}$ 可逆时，对任意固定 $P=P^\top\succ0$，$\tfrac12\operatorname{tr}((\mathsf{A}V-b)^\top P(\mathsf{A}V-b))$ 强凸，其唯一最小点为 $\mathsf{A}^{-1}b$。 |
| $\mathsf{A}v-b$ 是否是某个欧氏势的梯度？ | 当且仅当 $\mathsf{A}=\mathsf{A}^\top$。对因果下三角阵，这要求它是对角阵。 |
| 换成固定内积 $\langle u,v\rangle_M=u^\top Mv$ 呢？ | 充要条件为 $M\mathsf{A}=\mathsf{A}^\top M$。这样的 $M\succ0$ 存在当且仅当 $\mathsf{A}$ 的谱全为实数且在实数域可对角化。这里 $\mathsf{A}$ 下三角且对角为正，已保证实谱。单位对角的 source 矩阵 $\mathsf{A}_{\rm src}$ 满足该条件当且仅当 $\mathsf{A}_{\rm src}=I$。 |

这里的 $P$ 是位置空间的损失权矩阵。取 $P=I$ 时，可行性损失梯度为 $\mathsf{A}^\top(\mathsf{A}V-b)$。在固定点处它的损失为零，而 $\sum_{t\le T}\|y_t-v_t^*\|^2$ 仍可为正。专题 A 中的线性三周期恰是一个因果方程可精确求解、预测残差却趋于 $9/7$ 的例子。


#### TAR-05 ｜欧氏梯度判据与固定内积的准确限定

若存在标量势 $\Psi$ 使 $\nabla\Psi(v)=\mathsf{A}v-b$，右端是光滑仿射函数，故 $\Psi$ 有常数 Hessian $\mathsf{A}$。Hessian 必须对称，所以 $\mathsf{A}=\mathsf{A}^\top$。反过来，若 $\mathsf{A}=\mathsf{A}^\top$，取

$$
\Psi(v)=\frac12v^\top \mathsf{A}v-b^\top v
$$

即有 $\nabla\Psi(v)=\mathsf{A}v-b$。这证明欧氏判据。

若改用固定正定内积 $\langle u,v\rangle_M=u^\top Mv$，$M\succ0$，则仿射向量场 $v\mapsto\mathsf{A}v-b$ 是某个标量势的 $M$-梯度的条件是 $M\mathsf{A}$ 对称。若存在这样的 $M$，矩阵 $M^{1/2}\mathsf{A}M^{-1/2}$ 对称，因此 $\mathsf{A}$ 可在实数域对角化。反过来，若 $\mathsf{A}=J\Lambda J^{-1}$，$\Lambda$ 为实对角阵，取 $M=J^{-\top}J^{-1}\succ0$，则 $M\mathsf{A}=J^{-\top}\Lambda J^{-1}$ 对称。

对 source-only 的 $\mathsf{A}=\mathsf{A}_{\rm src}$，所有特征值均为 $1$。如果它可对角化，便必有 $\mathsf{A}_{\rm src}=JIJ^{-1}=I$。所以当 $\mathsf{A}_{\rm src}\ne I$ 时，不存在任何固定正定内积使这一个位置空间向量场成为梯度。这个结论的范围是非平凡的单位对角 $\mathsf{A}_{\rm src}$ 和固定正定内积。随状态改变的度量与更一般的变分表示属于另一个问题。


#### TAR-05 ｜两步终止前的误差放大

取

$$
\mathsf{A}=\begin{pmatrix}1&0\\2&1\end{pmatrix},
\qquad\eta=1,
\qquad e^0=\begin{pmatrix}1\\0\end{pmatrix}.
$$

则 $e^1=(0,-2)^\top$，$e^2=0$。误差先从范数 $1$ 放大到 $2$，随后精确归零。原因是误差矩阵可以非正规。谱半径控制渐近行为，不要求每一步在欧氏范数下都是压缩。


#### TAR-06 ｜强凸性、唯一最小点与更新方向

按每个输出列求导，得到

$$
\nabla\Phi(V)=\mathsf{A}^\top(\mathsf{A}V-b).
$$

其 Hessian 在每个输出列上都是 $\mathsf{A}^\top \mathsf{A}$。因为 $\mathsf{A}$ 可逆，

$$
u^\top \mathsf{A}^\top \mathsf{A}u=\lVert \mathsf{A}u\rVert^2
\ge\sigma_{\min}(\mathsf{A})^2\lVert u\rVert^2>0
$$

对任何非零 $u$ 成立。因此 $\Phi$ 强凸，有唯一最小点。$V=\mathsf{A}^{-1}b$ 使残差为零，所以正是该最小点。

原 CKD 使用 $\mathsf{A}V-b$ 作为更新方向，这个损失的梯度下降使用 $\mathsf{A}^\top(\mathsf{A}V-b)$。两种方向通常不同，其步长和收敛条件应按各自迭代矩阵计算。

更一般地，对任意固定正定 $P$，

$$
\Phi_P(V)=\frac12\operatorname{tr}\bigl((\mathsf{A}V-b)^\top P(\mathsf{A}V-b)\bigr)
$$

具有同一个唯一最小点，因为 $\Phi_P\ge0$ 且等号当且仅当 $\mathsf{A}V=b$。这一整族损失都刻画同一个固定点。算法的更新方向则由所采用的迭代规则决定。


#### 延伸阅读与证明出处

[论文框架](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) · [Lemma 1 与 Proposition 3](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [双头构造](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [目标与归一化证明稿](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory/02_targets.md) · [R01 A｜目标与归一化](https://app.notion.com/p/425b41f6f152811aafc6d627b1e714cb) · [R02 A｜固定点与优化](https://app.notion.com/p/425b41f6f1528158a6b5f5d1d48a81d0) · [R04 T3｜周期相容性](https://app.notion.com/p/425b41f6f152812a9dced8f102c4c028) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb) · [参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)


[03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 将比较算子代入逐步投影，回答对一条任意访问轨迹能累计保证多少误差。周期失配的精确算例见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)，实现核验见 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。返回 [CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f)。

## 2.5 源能量校正在有限步中改变了什么

在恒能量任务的最后一项对照中，保持不含温度的基准度量 $G_0$、逆温度 $\beta$、步长 $\eta$、标签和四步 CKD 不变，只比较 row(source) 与 row(raw)。实际指数核的完整度量为 $G=\beta G_0$，目标表示及其范数按该 $G$ 计算。为区分双线性分数和指数核，记 $s_{ij}=z_i^\top G_0z_j$、$E_j=s_{jj}$。两种权重分别对 $\beta(s_{ij}-E_j)$ 和 $\beta s_{ij}$ 作含对角的因果行 softmax，统一记为 $\mathsf A^{\rm src}$、$\mathsf A^{\rm raw}$。

**严格历史能量均为 1 时，历史行完全相同。** 末行对历史来源的条件分布也相同。令

$$
Z_H=\sum_{j<T}e^{\beta s_{Tj}},\qquad p_j=\frac{e^{\beta s_{Tj}}}{Z_H},
\qquad \mathsf A^\nu_{T,:}=((1-\alpha_\nu)p^\top,\alpha_\nu).
$$

末位自权重为

$$
\alpha_{\rm src}=\frac{e^\beta}{Z_H+e^\beta},\qquad
\alpha_{\rm raw}=\frac{e^{\beta E_T}}{Z_H+e^{\beta E_T}},\qquad
\frac{\alpha_{\rm raw}/(1-\alpha_{\rm raw})}{\alpha_{\rm src}/(1-\alpha_{\rm src})}
=e^{\beta(E_T-1)}.
$$

两张权重矩阵只在末行不同，其差至多为秩一。历史旧预测 $V_H^\ell$ 在两种规则下逐步相同。记 $b_\ell=p^\top(Y_H-V_H^\ell)$，末位四步输出恰为

$$
v_T^4(\alpha)=\eta(1-\alpha)\sum_{\ell=0}^{3}(1-\eta\alpha)^{3-\ell}b_\ell.
$$

它同时包含历史读取和自反馈系数的变化。不同步的 $b_\ell$ 可以指向不同方向，所以这项变化通常不能化成一个统一输出缩放。该式是有限步恒等式，不需要渐近收敛假设。

**所有槽都在同一能量壳上时，两个有限步 CKD 完全相同。** 对本实验的合法轨迹，所有 $E_j=1$；source 只给每行分数减去同一个常数，softmax 后消失。两种规则的差别因此全部来自人工交叉拼接的端点。四格记号中，设 $\delta_{ab}=f_{ab}^{\rm raw}-f_{ab}^{\rm src}$，合法端点满足 $\delta_{00}=\delta_{11}=0$，故

$$
\Delta\bar H=\frac{\delta_{10}-\delta_{01}}2,\qquad
\Delta\bar P=-\Delta\bar H,\qquad
\Delta I=-\delta_{10}-\delta_{01}.
$$

这使归一化对照的作用可以准确定位：它检查 CKD 参照对拼接响应的敏感性。当前独立系统上的结果支持保留 row(source)，详细数值放在第 7 章；合法轨迹的两种 CKD 预测按上述恒等式相同。

[有限步命题、完整证明和实现依据](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_notes/ckd_closeout_2026_12_05/theory_note.md) · [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)

## 2.6 指数核 raw 目标：在哪些输入域上能够表示

在白化坐标 $w=Rz$ 中，令 $\widetilde B=BR^{-1}$。source 的目标是 $\widetilde Bw$，raw 的有效目标是

$$
h(w)=e^{\|w\|^2}\widetilde Bw.
$$

“每个有限前缀都能插值”与“全部样本共同拥有一个有限范数表示”是两种要求。后者才允许对所有 $N$ 使用同一个预测预算常数。以下结论采用固定的指数核及非零物理目标。

| 输入域 | 核对后的结论 | 原因 |
| --- | --- | --- |
| 有限个相异输入 | 可以用有限范数插值 | 严格正定 Gram 可逆；跨前缀的范数未必有统一上界 |
| 有限个固定能量壳 | 可以表示 raw 有效目标 | 对半径平方作有限多项式插值 |
| 整个实状态空间 | 非零线性物理目标对应的 raw 目标不属于该 RKHS | 沿非零输出直线的增长超过再生核允许的增长 |
| 一条非零输出直线上的无穷相异点，有有限聚点 | 不能表示 | 一变量解析唯一性把点列等式延拓到整条直线 |
| $w_t\to0$，各实际方向均在尾积累方向集内，且至少一个积累方向输出非零 | 不能表示 | 齐次展开逐阶消失，把轨道约束延拓到一条非零输出直线 |
| 一般有界或变幅轨道 | 逐域判断 | 单有多变量聚点不提供解析唯一性 |


### C2 核对版：三条短证明与回归方向条件

有限壳半径为 $r_1,\ldots,r_m$ 时，取多项式 $P$ 满足 $P(r_j^2)=e^{r_j^2}$。函数 $P(w\cdot w)\widetilde Bw$ 是有限阶 Fock 多项式，在每个壳上等于所需有效目标。允许加入原点，因为线性物理标签在那里为零。

全域情形沿单位方向 $u$ 取 $\widetilde Bu\ne0$。任一有限范数 Fock 函数满足 $|f(tu)|\le\|f\|e^{t^2/2}$；目标却沿该方向含 $t e^{t^2}$。二者不可能对所有实 $t$ 相等。在同一直线上有有限聚点的相异点列，由一变量恒等定理归约为同一矛盾。

回归方向情形设 $w_t\ne0$，写 $\rho_t=\|w_t\|>0$、$\xi_t=w_t/\rho_t$，并假定 $\rho_t\to0$。$D$ 为单位方向 $\xi_t$ 的尾积累集，并要求每个实际 $\xi_t\in D$。设存在 Fock 函数 $F$ 满足全部 raw 标签，复化后令

$$
H(w)=F(w)-e^{w\cdot w}\widetilde Bw=\sum_{k\ge0}H_k(w),
$$

其中 $H_k$ 为 $k$ 次齐次多项式。$H_0=0$。若低于 $k$ 的齐次项在 $D$ 上为零，它们也在每个实际 $\xi_t$ 上为零。将 $H(\rho_t\xi_t)=0$ 除以 $\rho_t^k$，沿任一 $\xi_t\to u\in D$ 的子列取极限，得到 $H_k(u)=0$。余项在单位球上是一致的 $O(\rho_t)$，因为 $H$ 在原点解析。逐阶归纳可知 $H(zu)=0$ 对所有复 $z$ 和 $u\in D$ 成立。只要存在 $\widetilde Bu\ne0$，再次得到一变量增长矛盾。

这补全了 Gemini 回归方向路线中被截断的论证。后一份审查把该条件直接判为“不足”，应当修正；不足的是仅有聚点、没有方向回归及非零输出条件的宽泛版本。共同尺度阻尼正交轨道的归一化方向满足这种回归性，但任意 Schur 稳定轨道未必满足。


这组结果说明来源归一化的理论作用：它让目标保持为具有有限范数表示的物理线性函数。行归一化则是在同一个目标下改变有限计算。两者分别由本章的有效标签公式与固定点不变性控制。

## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| 目标可表示性 | §2.2、§2.6 | 周期相容性；指数 raw 的全域、有限点、有限壳、回归方向分类 | WP1：统一有限范数目标与适用输入域；一般域继续分类 |
| 行归一化 | §2.3–2.5 | 同步行缩放固定点不变；恒历史能量的有限步差异已精确定位 | 已有应用比较保留；精确深度接第一阶段 WP5，数值精度接第二阶段 WP8 |
| 有限层误差 | §2.4；第 5 章 | 周期例的精确递推和证书 | WP5：真实非周期轨道闭包上的联合界 |

具体产出与完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

# 03｜预测预算与一致性

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d?pvs=204)。原编号保留。

source CKD 在时刻 $t$ 先用历史预测 $y_t$，标签揭晓后再修正算子。若所有物理标签由同一个有限范数算子产生，每次修正消去的算子误差能量恰等于这次预测的加权平方误差。这给出了整条轨迹的总误差预算，也明确了 Transformer 分析还需要补上的一项：实际网络在有限层数下，与这个固定点相差多少。


## 3.1 预测器、参照算子与计量尺度

输入可以是二阶状态 $z_t=(x_t,x_{t-1})$，也可以是更一般的输入序列。选实 Hilbert 特征空间 $\mathcal H$。记 $\phi_t=\phi(z_t)$，$\kappa_t=\langle\phi_t,\phi_t\rangle\in(0,\infty)$，$\phi_t^*(f)=\langle\phi_t,f\rangle$。输出标签 $y_t\in\mathbb R^d$。source 权重 $(\mathsf{A}_{\rm src})_{t,s}=\mathbf1_{s\le t}\langle\phi_t,\phi_s\rangle/\kappa_s$ 按来源位置校正。零在线初值下，精确固定点在位置 $t$ 的读出及更新为

$$
W_0=0,\qquad v_t^*=W_{t-1}\phi_t,\qquad
r_t=y_t-v_t^*,\qquad W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^* .
$$

先读出再见到 $y_t$，故 $r_t$ 评价一次预测。更新后总有 $W_t\phi_t=y_t$。前缀扩展保留旧权重和目标时，这些预测来自同一个因果序列。构造见 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) 与 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。

**精确可实现性。**假设存在同一有界线性算子 $W_g:\mathcal H\to\mathbb R^d$，使 $y_t=W_g\phi_t$ 对所有 $t\ge1$ 成立。有限维输出保证其 Hilbert–Schmidt（HS）范数有限。有限维特征时该范数就是 Frobenius 范数。以下 $E_t=W_g-W_t$ 全部采用同一个比较算子。每个有限前缀分别可以插值，并不能直接给出所需的共同有限范数表示。

## 3.2 一步正交分解给出精确总预算

令 $\nu_t=\phi_t/\sqrt{\kappa_t}$，$P_t=I-\nu_t\nu_t^*$ 为到当前方向正交补的投影。精确实现给出 $r_t=E_{t-1}\phi_t$。于是 $E_t=E_{t-1}P_t$。其中被消去的分量大小恰为 $\|r_t\|/\sqrt{\kappa_t}$。令 $N$ 表示已经观察标签并完成更新的位置数。对任意 $N$，

$$
\boxed{\displaystyle
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|W_g-W_N\|_{\rm HS}^2
\le\|W_g\|_{\rm HS}^2 .}
$$

左侧将预测误差按各时刻特征的平方长度归一化。随着 $N$ 增大，部分和单调且有界，因而 $\|r_t\|/\sqrt{\kappa_t}\to0$。这里既无需输入周期，也无需所有特征方向反复出现。


#### PRED-01 ｜固定点接口、正交投影与能量求和

**第一步：固定点与在线递推一致。**source 因果权重和固定点方程为

$$
(\mathsf{A}_{\rm src})_{t,s}=\mathbf1_{s\le t}\frac{K(z_t,z_s)}{\kappa_s},\quad (\mathsf{A}_{\rm src})_{t,t}=1,
\qquad v_t^*=\sum_{s<t}(\mathsf{A}_{\rm src})_{t,s}(y_s-v_s^*).
$$

从 $W_0=0$ 展开，

$$
W_{t-1}=\sum_{s<t}\frac{r_s}{\kappa_s}\phi_s^*.
$$

因此

$$
W_{t-1}\phi_t
=\sum_{s<t}\frac{\langle\phi_s,\phi_t\rangle}{\kappa_s}r_s
=\sum_{s<t}(\mathsf{A}_{\rm src})_{t,s}(y_s-v_s^*).
$$

令 $v_t^*=W_{t-1}\phi_t$，便得到固定点三角方程。反之，该方程先唯一确定 $v_1^*=0$，再依次唯一确定 $v_2^*,v_3^*,\ldots$。以这些残差构造的 $W_t$ 满足同一递推。因此固定点方程与在线递推等价。在既有核行与目标保持相同的前缀扩展中，对任何包含位置 $t$ 的有限前缀，前 $t$ 个三角方程相同，故同一个在线序列与不同前缀的固定点相容。

**第二步：每个算子均在所需空间中。**若 $u\in\mathbb R^d$、$\phi\in\mathcal H$，则秩一算子 $u\phi^*$ 的 HS 范数为

$$
\lVert u\phi^*\rVert_{\mathrm{HS}}^2
=\lVert u\rVert^2\lVert\phi\rVert_{\mathcal H}^2.
$$

有限个此类算子的和仍为 HS 算子，故每个 $W_t$ 和 $E_t:=W_g-W_t$ 都具有有限 HS 范数。所有后续能量差都因此良定。

**第三步：精确可实现性给出投影递推。**令

$$
\nu_t=\frac{\phi_t}{\sqrt{\kappa_t}},\qquad
P_t=I-\nu_t\nu_t^*.
$$

因为 $\lVert\nu_t\rVert=1$，有 $P_t^*=P_t$、$P_t^2=P_t$。它是到 $\nu_t^\perp$ 的正交投影。由精确可实现性，

$$
r_t=y_t-W_{t-1}\phi_t=(W_g-W_{t-1})\phi_t=E_{t-1}\phi_t.
$$

于是

$$
\begin{aligned}
E_t
&=E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\\
&=E_{t-1}\left(I-\frac{\phi_t\phi_t^*}{\kappa_t}\right)
=E_{t-1}P_t.
\end{aligned}
$$

精确可实现性在这一步给出了投影递推。

**第四步：计算一步减少的能量。**取一组包含 $\nu_t$ 的正交基。$P_t$ 消去 $\nu_t$ 分量并保持其正交补，所以

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_{t-1}P_t\rVert_{\mathrm{HS}}^2
=\lVert E_{t-1}\nu_t\rVert^2.
$$

也可以把 $E_{t-1}$ 分成 $E_{t-1}P_t$ 与 $E_{t-1}(I-P_t)$ 两个 HS 正交分量，得到同一个勾股恒等式。再用

$$
E_{t-1}\nu_t=\frac{r_t}{\sqrt{\kappa_t}},
$$

便得到

$$
\lVert E_{t-1}\rVert_{\mathrm{HS}}^2
-\lVert E_t\rVert_{\mathrm{HS}}^2
=\frac{\lVert r_t\rVert^2}{\kappa_t}.
$$

**第五步：望远镜求和。**对 $t=1,\ldots,N$ 求和，中间能量项相消。$E_0=W_g$，故

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert E_N\rVert_{\mathrm{HS}}^2.
$$

右侧不超过初始能量。左侧是非负项的单调部分和，因而收敛。收敛级数的通项趋零，得到加权残差结论。证明完毕。

**仿射约束的投影解释**

同一个 source 更新也是把 $W_{t-1}$ 正交投影到仿射集合

$$
\{W\in\mathrm{HS}(\mathcal H,\mathbb R^d):W\phi_t=y_t\}.
$$

其修正量 $r_t\phi_t^*/\kappa_t$ 使约束恰好满足，而且与所有满足 $U\phi_t=0$ 的可行方向 HS 正交。raw 更新对应约束 $W\phi_t=\kappa_ty_t$，两种目标的关系见 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)。


## 3.3 从加权预算到预测一致性

如果 $\kappa_t\le\kappa_{\max}<\infty$ 对整条轨迹成立，就能换回原标签的单位。令 $C_{\rm pred}=\kappa_{\max}\|W_g\|_{\rm HS}^2$，则

$$
\sum_{t\ge1}\|y_t-v_t^*\|^2\le C_{\rm pred},\qquad
\|y_t-v_t^*\|\to0,\qquad \frac1N\sum_{t\le N}\|r_t\|^2\le C_{\rm pred}/N .
$$

$C_{\rm pred}/N$ 同时上界前缀最小平方残差。它约束的是前缀平均，最后一个位置的误差可以远大于这份平均分配。固定 $N$ 时，网络只有 $\ell$ 层还应计入求解误差 $v_N^*-v_N^\ell$，即 $y_N-v_N^\ell=r_N+(v_N^*-v_N^\ell)$。第五章给出使末位置的有限层输出继承一致性的深度条件。[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)


#### PRED-02 ｜从加权预算到残差趋零

对每个 $N$，

$$
\sum_{t=1}^{N}\lVert r_t\rVert^2
=\sum_{t=1}^{N}\kappa_t\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
\le\kappa_{\max}\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

取单调极限可得非加权平方和有限。非负可和数列的通项趋零，故残差趋零。


#### 两个边界例子｜自核无上界及最后一个位置

在抽象特征空间 $\ell^2$ 中，取正交单位向量 $e_t$，令 $\phi_t=t e_t$，标量比较算子满足 $W_ge_t=1/t$。其 HS 范数平方为 $\sum_t1/t^2<\infty$。每个新特征都正交于全部历史特征，所以 $v_t^*=0$，$r_t=y_t=1$。加权平方和为 $\sum_t1/t^2$，但原单位的预测误差一直为 $1$。这是一般特征序列上的尺度反例。

即使自核恒为 $1$，给定任意 $N>1$，也可令 $\phi_t=e_1$ 对 $t<N$ 成立，$\phi_N=e_2$，$W_ge_1=0,\ W_ge_2=1$。此时 $C_{\rm pred}=1$，前 $N-1$ 个残差全为零，第 $N$ 个残差恰为 $1$。这说明单凭预算得不到对每个轨迹和每个末位置均成立的 $C_{\rm pred}/N$ 界。


```mermaid
flowchart TD
B["加权预算"] --> K["加上统一自核上界"]
  K --> C["原单位预测平方可和"]
  C --> M["前缀平均平方误差上界"]
  C --> T["末位置固定点误差趋零"]
  T --> F["有限层末位置预测"]
  V["有限深度求解误差趋零（I03）"] --> F
  B --> D["剩余算子误差"]
  D --> W["指定算子恢复要求剩余能量趋零（I02）"]
```

## 3.4 有界 AR(p) 轨迹的显式常数

给定有限阶线性递推 $y_t=x_{t+1}=\sum_{j=1}^p A_jx_{t-j+1}$，其中 $A_j\in\mathbb R^{d\times d}$。将历史拼成 $\zeta_t=(x_t,\ldots,x_{t-p+1})\in\mathbb R^{pd}$，记 $B=[A_1\ \cdots\ A_p]$，则 $y_t=B\zeta_t$。假设 $\sup_t\|\zeta_t\|\le R_0$，选仿射核 $K(\zeta,\xi)=1+\zeta^\top\xi$。求预算只需计算两个量：

| 所需量 | 对该递推的取值 |
| --- | --- |
| 标签的表示及其范数 | $\phi(\zeta)=(1,\zeta)$，$W_g=[0\ B]$，$\lVert W_g\rVert_F^2=\sum_j\lVert A_j\rVert_F^2$ |
| 沿轨迹的自核 | $1\le\kappa_t=1+\lVert\zeta_t\rVert^2\le 1+R_0^2$ |

从零初始化的 source 固定点因此满足

$$
\sum_{t\ge1}\|y_t-v_t^*\|^2\le(1+R_0^2)\sum_{j=1}^p\|A_j\|_F^2 .
$$

常数特征保证零状态也有正自核。轨迹有界则须由具体的动力学和初值验证。轨迹可以落在低维子空间，依然享有这条预测保证。


#### PRED-03 ｜目标表示、自核上界与 AR(p) 常数

定义表示矩阵

$$
W_g=[0\ B]\in\mathbb R^{d\times(1+pd)}.
$$

则对每个状态，

$$
W_g\phi(\zeta_t)=0+B\zeta_t=y_t.
$$

因此递推式与所选特征直接给出精确可实现性。特征空间有限维，$W_g$ 自动为 HS 算子，且

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\lVert B\rVert_F^2
=\sum_{j=1}^{p}\lVert A_j\rVert_F^2.
$$

同时

$$
1\le\kappa_t=1+\lVert\zeta_t\rVert^2\le1+R_0^2.
$$

第 3.2 节的全部假设满足，再以 $\kappa_{\max}=1+R_0^2$ 使用第 3.3 节，便得到所述预算。证明完毕。

仿射常数特征使自核至少为1，因此零状态不会产生分母为零。对齐次线性核 $\phi(\zeta)=\zeta$，若出现 $\zeta_t=0$，则更新公式中的 $\kappa_t$ 为零，必须另行定义跳过或退化规则。本推论没有这个问题。

轨迹有界是本推论的条件。它可由具体递推和初值进一步验证。阶数与输出维度通过 $\zeta_t$、$B$ 的尺寸进入同一预算。


## 3.5 预算余量与指定算子的恢复（PRED-04）

固定同一个 $W_g$，令 $\Delta_N=\|W_g-W_N\|_{\rm HS}^2$。能量恒等式使其非增、有非负极限。于是

$$
\Delta=\lim_N\Delta_N=\|W_g\|_{\rm HS}^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t},\qquad
\Delta=0\ \Longleftrightarrow\ W_N\longrightarrow W_g\ \text{于 HS 范数}.
$$

例如若特征始终等于同一个单位方向，第一次更新便能预测以后全部标签。比较算子在该方向正交补上的分量仍不可见。因此预测一致与 $\Delta>0$ 可以同时出现。若多个比较算子在轨迹上给出相同标签，应明确选定其中哪个作为恢复目标。

令 $S=\overline{\mathrm{span}}\{\phi_t:t\ge1\}$，$\Pi_S$ 为其正交投影。若访问从起点即按有限周期重复，投影积在 $S$ 上收缩，则 $\Delta=\|W_g(I-\Pi_S)\|_{\rm HS}^2$。一般轨迹要用这个空间公式，须先验证其投影积的相应收敛性质。仅有空间张成本身不能消除 $S$ 内的剩余误差。周期和非周期的严格区分见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

## 3.6 在线先验与深度初值（PRED-05）

若预测器带有先验 $W_0\in{\rm HS}(\mathcal H,\mathbb R^d)$，同一投影证明给出

$$
\sum_{t\le N}\|r_t\|^2/\kappa_t
=\|W_g-W_0\|_{\rm HS}^2-\|W_g-W_N\|_{\rm HS}^2 .
$$

展开 $W_{t-1}$ 可见先验向因果方程引入 $W_0\phi_t$：

$$
v_t^{*,W_0}=W_0\phi_t+\sum_{s<t}(\mathsf{A}_{\rm src})_{t,s}\bigl(y_s-v_s^{*,W_0}\bigr).
$$

若 $W_0$ 消去所有已访问特征，上式还原为原固定点。改变深度初值 $V^0$ 则保留同一 $V^*$，只改变求解起点。source-only 的有限层误差为 $(I-\eta \mathsf{A}_{\rm src})^\ell(V^0-V^*)$。


#### 有限输出维度下的 Hilbert–Schmidt 范数

对于当前有限输出空间 $\mathbb R^d$，一个**有界**线性算子 $W_g:\mathcal H\to\mathbb R^d$ 自动是 HS 算子。若 $(e_j)_{j=1}^d$ 是输出的标准正交基，则

$$
\lVert W_g\rVert_{\mathrm{HS}}^2
=\sum_{j=1}^{d}\lVert W_g^*e_j\rVert_{\mathcal H}^2
\le d\lVert W_g\rVert_{\mathrm{op}}^2<\infty.
$$

这里的有限范数结论适用于已经实现全部目标的有界算子。


## 3.7 标签与比较算子有偏差时

取任意 HS 比较算子 $W_{\rm ref}$，记 $F_t=W_{\rm ref}-W_t$ 及 $\epsilon_t=y_t-W_{\rm ref}\phi_t$，则 $r_t=F_{t-1}\phi_t+\epsilon_t$。对同一个在线更新展开平方，有

$$
\sum_{t\le N}\frac{\|r_t\|^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}
=\|W_{\rm ref}-W_0\|_{\rm HS}^2-\|W_{\rm ref}-W_N\|_{\rm HS}^2 .
$$

交叉项由标签偏差与更新前残差共同决定，符号可以变化。遇到噪声，先写清预测时能看到什么。若精确观察状态而过程创新在历史条件下均值为零，$Bz_t$ 是已知动力学的一步条件均值。预测实际下一状态还要承担创新方差。若传感器测得 $\tilde x_t=x_t+e_t$，把两个带误差的滞后代入回归会引入 $e_{t+1}-A_1e_t-A_2e_{t-1}$，它与带噪输入共享误差项。两种观测协议需要各自的统计假设。本节的代数恒等式在给定序列上成立。采用 raw 时则应首先检验缩放目标，且其约束残差为 $\kappa_t r_t$，相应能量项为 $\kappa_t\|r_t\|^2$。有限周期的相容性检验见 [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2)。


#### PRED-06 ｜模型失配时的能量差与望远镜求和

直接展开误差平方：

$$
\begin{aligned}
\lVert F_t\rVert_{\mathrm{HS}}^2
&=\left\lVert F_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*\right\rVert_{\mathrm{HS}}^2\\
&=\lVert F_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{2\langle F_{t-1}\phi_t,r_t\rangle}{\kappa_t}
+\frac{\lVert r_t\rVert^2}{\kappa_t}\\
&=\lVert F_{t-1}\rVert_{\mathrm{HS}}^2
-\frac{\lVert r_t\rVert^2-2\langle\epsilon_t,r_t\rangle}{\kappa_t}.
\end{aligned}
$$

对 $t=1,\ldots,N$ 求和，左侧的相邻误差能量依次相消，得到正文中的有限前缀恒等式。


#### 延伸阅读与证明出处

[论文框架](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex) · [论文主要结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [预测预算证明稿](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory/04_prediction.md) · [R02 C｜预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499) · [R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal) · [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)


表示范数与自核上界取决于所选的核、真实动力学和输入尺度。[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) 接着构造一族二阶系统共用的度量，并计算统一预算需要的两个常数。若关心的是哪些动力学参数可以辨识，后续条件见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

## 3.8 噪声下的能量收支与信息边界

**过程创新。** 准确观察状态，令 $y_t=Bz_t+w_t$，且新创新在预测时可见历史 $\mathcal F_t$ 下均值为零。在线更新另用事前可测的增益 $\omega_t$，令 $E_t=B-W_t$、$u_t=z_t/\sqrt{\kappa_t}$、$\kappa_t=\|z_t\|^2>0$。展开误差并取条件期望，得到

$$
\mathbb E[\|E_t\|_F^2\mid\mathcal F_t]
=\|E_{t-1}\|_F^2
-\omega_t(2-\omega_t)\|E_{t-1}u_t\|^2
+\omega_t^2\frac{\operatorname{tr}\Sigma_{w,t}}{\kappa_t}.
$$

这三项依次是旧参数误差、当前方向上消除的误差、创新注入的误差。零自核时约定不更新。有限累计预算需要相应归一化注入可积；一般矩阵均方收敛还需要条件方向覆盖。准确预测条件均值 $Bz_t$ 与预测真实下一状态分开评分，后者另含创新方差。已有符号过程诊断逐步核对了这个能量账，递减增益在该例中降低追随噪声的程度。

**测量误差。** 若只见 $s_t=x_t+v_t$，独立测量误差协方差为 $R$，则两滞后回归的复合误差含有 $-A_1v_t-A_2v_{t-1}$。它与带噪输入共享噪声，不能把前述条件零均值创新结论直接套用。给完整带噪历史时，已知系统的平方损失最优预测是 $B\mathbb E[z_t\mid s_0,\ldots,s_t,B]$；未知系统还需对系统的不确定性共同平均。

**信息量已有一个严格可比较的例子。** 两个候选系统 $x_{t+1}=bx_{t-1}$ 分别取 $b=0.25,0.26$，同初态、绝对测量噪声标准差 0.02，以 $J_{\rm blk}$ 表示每臂状态读数预算的四分之一，双方各读 $4J_{\rm blk}$ 个状态；重启臂对应 $J_{\rm blk}$ 个独立短轨块。该块数区别于 CKD 累计更新数 $M$。对知道两候选及噪声模型的等先验最优判别器，单轨与独立短轨重启的 KL 信息满足

$$
D_{\rm single}(J_{\rm blk})\le\frac{71000}{435897},\qquad
D_{\rm restart}(J_{\rm blk})=\frac{J_{\rm blk}}8,\qquad
P_{\rm error}=\Phi(-\sqrt{D/2}).
$$

$J_{\rm blk}=1$ 时两臂相同，所有整数 $J_{\rm blk}\ge2$ 时重启的判别错误率严格更低。它说明稳定系统的弱信号尾部并不持续提供足够的新辨识信息。比较控制的是状态读数预算；重启另有初态准备成本。这个判别定理与参数平方风险属于不同损失。

**估计风险的解释已作修订。** 原 BCLS 使用已知 $R$ 去偏 Gram，正定就直接求逆。在连续高斯模型与精确实数规则下，正定边界附近仍有近奇异极点，两臂每个有限样本数的参数平方风险和固定方向平方风险均为无穷。归档 128 次实现的均值、分位数和最大值仍是有限运行记录；不把它们当作有限总体 MSE 的估计。独立重启 BCLS 的几乎处处一致性、上述最优判别定理继续成立。若以后研究有限均方风险，应先明确谱阈值/截断后的估计规则。

[过程创新、测量误差与一致性证明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/06_noise_and_information.md) · [同预算判别证明与原始实验](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/06_noise_information.md) · [风险解释修订和近奇异证明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/reviews/2026-12-05/CKD_Next_Results_Review_2026-11-30.md)

## 3.9 L1 的强度与噪声：本轮采用的范围

source 的预算给出

$$
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
=\|E_0\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2.
$$

若 $\kappa_t\le K_0$，便有 $\sum_t\|r_t\|^2\le K_0\|E_0\|_{\rm HS}^2$、$r_t\to0$，以及前缀平均平方误差的 $O(1/N)$ 上界。仅凭平方可和，不能指定最后一步误差的统一下降率。对守恒轨道，可由另行证明的可见误差界读出

$$
\|r_t\|\le\sqrt{\kappa_t}\,\|E_{t-1}\Pi_S\|_{\rm HS}.
$$

在阻尼轨道上，$y_t$ 本身也趋零。相对误差 $\|r_t\|/\|y_t\|$ 应限定在 $y_t\ne0$ 的时刻；零标签时单列原单位误差或固定尺度误差。C1 的正算子残差不能单独推出某个相对预测平台：还需证明残差在自然输入方向上的渐近系数及非抵消条件。报告中的平台百分比和“相变”图仍按待复现观察登记。

噪声方面保留三种明确对象：准确输入下的过程创新、带噪输入产生的测量误差、离线去偏估计对照。对本研究指数核，$\kappa_t=e^{\|w_t\|^2}\ge1$，一般线性核的“小自核趋零”故障不属于这套主设定。固定增益追随噪声、覆盖条件和测量内生性仍需分别分析。

谱截断 BCLS 的有限风险属于离线统计对照，后续只在明确采样协议、噪声矩条件、截断阈值与浓缩假设后讨论。原 BCLS 的风险修订及已有过程噪声、信息下界证明继续保留；后续计划优先处理 CKD 自身。

## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| L1 预测保证 | §3.1–3.2、§3.9 | 共同可实现性下的预算；有界自核下绝对一致性 | WP1–2：平均、末步、相对误差分别写清 |
| L2—L4 恢复 | §3.5；第 6 章 | 静态／动态分解，成功条件与单遍反例 | WP2–7：动态分类、覆盖与同目标定量率 |
| 噪声与信息 | §3.7–3.9 | 过程噪声能量账、测量噪声信息界、独立块一致性与 BCLS 风险修订 | 第二阶段 WP9：无噪核心验收后再研究；既有噪声推导保留，条件与无噪结论分开 |

具体产出与完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

# 04｜二阶共享几何与统一预算

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43?pvs=204)。原编号保留。

要让同一组 Attention 分数适用于不同的二阶系统，先要找到这些系统共同保持的几何量。本章固定一个度量 $G_\tau$，求出所有保持它的线性二阶系统，再由度量指数核计算 source CKD 的误差预算。这里跨任务共享的是核与计算规则。每个系统仍有自己的物理矩阵 $B$ 和目标表示 $W_g$。单轨迹预算见 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)。


本章共享守恒几何针对 $a=1$ 的明确系统族。共同尺度阻尼 $a<1$、一般 Schur 稳定轨迹、R1 的根 $1,\rho$ 各按自己的条件使用。静态壳约束、单遍动态与定量率分别见第 6 章，不能由共享几何一项同时推出。当前统一核温度并入 $G$；旧推导中单列 $\beta$ 时同步采用对应的白化与目标范数。


## 4.1 二阶预测器需要什么样的共同能量

把两个滞后系数写成 $A_1,A_2\in\mathbb R^{d\times d}$。目标矩阵 $B=[A_1\ \ A_2]$ 产生下一状态，伴随矩阵 $C$ 还要把当前状态移入第二块：

$$
y_t=A_1x_t+A_2x_{t-1}=Bz_t,\qquad
z_{t+1}=Cz_t,\qquad
C=\begin{pmatrix}A_1&A_2\\I_d&0\end{pmatrix}.
$$

给定一个对称正定矩阵 $P$，能量 $E_P(z)=z^\top Pz$ 对任意初态逐步守恒，当且仅当 $C^\top PC=P$。这是对所有状态成立的矩阵恒等式。只在一条轨迹上测得能量不变，首先得到的是这些轨迹点上的等式。

若取 $P=I_{2d}$，则

$$
C^\top C=I_{2d}\quad\Longleftrightarrow\quad A_1=0,\quad A_2\in O(d),
\qquad O(d)=\{Q\in\mathbb R^{d\times d}:Q^\top Q=I_d\}.
$$

原因是第二块已原样保留 $x_t$。若第一块也通过 $A_1$ 接收它，单取 $z=(\xi,0)$ 就会多出平方长度 $\|A_1\xi\|^2$。为容纳两条滞后项同时起作用的情形，固定 $d\ge1$ 与 $|\tau|<1$，给当前状态与上一状态加入交叉项：

$$
P=G_\tau=\begin{pmatrix}I_d&\tau I_d\\\tau I_d&I_d\end{pmatrix},\qquad
E_{G_\tau}(\xi,\zeta)=\|\xi\|^2+2\tau \xi^\top \zeta+\|\zeta\|^2.
$$

对这个预先选定的 $G_\tau$，保持能量的系数恰好是 $A_2=Q\in O(d),\ A_1=\tau(Q-I_d)$。在每条非零轨迹上，把输入和标签同除以初始能量的平方根，再用度量指数核运行 source CKD。其固定点的下一状态平方误差之和至多为 $ed/(1-\tau^2)$。界对全族和所有非零初态相同。


### GEO-01｜伴随矩阵的欧氏正交条件

直接相乘：

$$
C^\top C=
\begin{pmatrix}
A_1^\top A_1+I_d&A_1^\top A_2\\
A_2^\top A_1&A_2^\top A_2
\end{pmatrix}.
$$

若它等于 $I_{2d}$，左上块给出 $A_1^\top A_1=0$。由于

$$
\operatorname{tr}(A_1^\top A_1)=\lVert A_1\rVert_F^2,
$$

必有 $A_1=0$。右下块则给出 $A_2^\top A_2=I_d$。反之，代入 $A_1=0$ 和 $A_2^\top A_2=I_d$，四个块分别为 $I_d,0,0,I_d$，结论成立。


## 4.2 正定性怎样把能量守恒变成轨迹有界

$G_\tau$ 在和方向 $(\xi,\xi)$ 与差方向 $(\xi,-\xi)$ 上分别乘以 $1+\tau$ 与 $1-\tau$。各方向子空间的维数为 $d$。$\tau=0$ 时两个值重合。于是 $|\tau|<1$ 恰好保证正定。若 $C$ 保持 $G_\tau$，记 $s_\tau^2=z_1^\top G_\tau z_1$，则每个 $t$ 都有

$$
z_t^\top G_\tau z_t=s_\tau^2,\qquad
\|z_t\|^2\le \frac{s_\tau^2}{1-|\tau|}.
$$

令 $R_\tau=G_\tau^{1/2}$，坐标 $R_\tau z$ 的欧氏平方长度恰是这个能量。同一个 $R_\tau$ 也用于后面的核分数。


### GEO-02｜正定性、逆矩阵、范数等价与白化

对 $z=(\xi,\zeta)\in\mathbb R^{2d}$，

$$
z^\top G_\tau z
=\lVert \xi\rVert^2+\lVert \zeta\rVert^2+2\tau \xi^\top \zeta.
$$

用和、差方向分解，

$$
z^\top G_\tau z
=\frac{1+\tau}{2}\lVert \xi+\zeta\rVert^2
+\frac{1-\tau}{2}\lVert \xi-\zeta\rVert^2.
$$

两组特征方向各有维数 $d$，上式给出

$$
G_\tau\succ0
\quad\Longleftrightarrow\quad
\lvert\tau\rvert<1.
$$

在这一范围，

$$
G_\tau^{-1}
=\frac1{1-\tau^2}
\begin{pmatrix}
I_d&-\tau I_d\\
-\tau I_d&I_d
\end{pmatrix},
$$

且

$$
(1-\lvert\tau\rvert)\lVert z\rVert^2
\le z^\top G_\tau z
\le(1+\lvert\tau\rvert)\lVert z\rVert^2.
$$

令 $R_\tau=G_\tau^{1/2}$ 为对称正定平方根，则 $\lVert R_\tau z\rVert^2=z^\top G_\tau z$。这套状态空间几何同时度量当前状态、上一状态及二者的交叉项。

若 $C^\top G_\tau C=G_\tau$，则白化后的矩阵

$$
O=R_\tau C R_\tau^{-1}
$$

满足

$$
O^\top O
=R_\tau^{-1}C^\top G_\tau C R_\tau^{-1}=I_{2d}.
$$

因此这个 $C$ 与欧氏正交矩阵相似。也可直接迭代等距恒等式得到

$$
z_t^\top G_\tau z_t=z_1^\top G_\tau z_1,
$$

再由范数等价推出该轨迹有界。


## 4.3 哪些系数保持这个度量

固定 $G_\tau$，让实方阵 $A_1,A_2$ 变化。对应的等距条件为

$$
C^\top G_\tau C=G_\tau
\quad\Longleftrightarrow\quad
A_2=Q\in O(d),\qquad A_1=\tau(Q-I_d).
$$

右下块检测第二个系数的正交性，非对角块随后唯一决定第一个系数。左上块在这两条条件下自动满足。

```mermaid
flowchart TD
    G["等距等式"] --> D["右下块"]
    G --> O["非对角块"]
    D --> Q["第二滞后项为正交 Q"]
    O --> A["A₁ = τ(Q − I)"]
    Q --> F["同一 Gτ 的完整系统族"]
    A --> F
```


### GEO-03｜等距系统族的必要性与充分性

先计算

$$
G_\tau C=
\begin{pmatrix}
A_1+\tau I_d&A_2\\
\tau A_1+I_d&\tau A_2
\end{pmatrix}.
$$

再左乘 $C^\top$，得到

$$
C^\top G_\tau C=
\begin{pmatrix}
A_1^\top A_1+\tau(A_1^\top+A_1)+I_d
&(A_1^\top+\tau I_d)A_2\\
A_2^\top(A_1+\tau I_d)
&A_2^\top A_2
\end{pmatrix}.
$$

**必要方向。**假设该矩阵等于 $G_\tau$。右下块给出

$$
A_2^\top A_2=I_d.
$$

因为 $A_2$ 是方阵，它可逆且 $A_2^{-1}=A_2^\top$。记 $Q=A_2\in O(d)$。右上块满足

$$
(A_1^\top+\tau I_d)Q=\tau I_d.
$$

右乘 $Q^\top$，

$$
A_1^\top+\tau I_d=\tau Q^\top,
$$

再转置即得 $A_1=\tau(Q-I_d)$。右下块同时给出了 $A_2$ 的可逆性。

**充分方向。**设 $A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$。

右下块为 $Q^\top Q=I_d$。右上块为

$$
(\tau(Q^\top-I_d)+\tau I_d)Q=\tau Q^\top Q=\tau I_d.
$$

左下块是它的转置，亦为 $\tau I_d$。左上块可直接展开。其超出 $I_d$ 的部分为

$$
\begin{aligned}
A_1^\top A_1+\tau(A_1^\top+A_1)
&=\tau^2(Q^\top-I_d)(Q-I_d)
+\tau^2(Q^\top+Q-2I_d)\\
&=\tau^2(2I_d-Q^\top-Q)
+\tau^2(Q^\top+Q-2I_d)\\
&=0.
\end{aligned}
$$

故左上块恰为 $I_d$，四块均与 $G_\tau$ 相同，充分方向成立。证明完毕。


固定 $\tau$ 后，成员为

$$
C_Q=
\begin{pmatrix}
\tau(Q-I_d)&Q\\
I_d&0
\end{pmatrix},
\qquad Q\in O(d).
$$

$G_\tau$ 不依赖 $Q$。当 $\tau\ne0$ 且 $Q\ne I_d$，$A_1,A_2$ 都非零，族内因此包含两条滞后项 同时作用的系统。

在 $\tau\ne0$ 时，两个系数成比例的条件为

$$
\exists c\in\mathbb R:\ A_1=cA_2
\quad\Longleftrightarrow\quad Q\in\{I_d,-I_d\}.
$$


### 两个滞后系数何时成比例

证明直接来自 $\tau(Q-I_d)=cQ$，即 $(\tau-c)Q=\tau I_d$。因 $\tau\ne0$，必有 $c\ne\tau$，所以 $Q$ 是标量倍数的单位阵。再用 $Q$ 正交，标量只能为 $1$ 或 $-1$。反向分别取 $c=0$ 与 $c=2\tau$。当 $\tau=0$ 时，任何 $Q$ 都有 $A_1=0=0A_2$。在 $d=1$ 时，$O(1)=\{1,-1\}$，所以该成比例条件对全族成立。


对三周期例 $x_0=1,x_1=2$、$A_1=A_2=-1$，可取 $\tau=1/2$。其拼接状态的 $G_{1/2}$ 能量恒为7。因此度量线性核的自核恒为7。raw 规则仍投影到缩放目标，但缩放变成常数，可由 $7W_g$ 表示。这个例子展示了不变度量怎样把自核变成常数，实例定义见 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)。

## 4.4 怎样计算偏离守恒的程度

如果系数仍满足 $A_1=\tau(A_2-I_d)$，但暂不要求 $A_2$ 正交，定义 $D=A_2^\top A_2-I_d$。对任意 $z=(\xi,\zeta)$，单步能量变化可直接在 $d$ 维计算：

$$
E_{G_\tau}(Cz)-E_{G_\tau}(z)=(\tau \xi+\zeta)^\top D(\tau \xi+\zeta).
$$

对应的整个矩阵是

$$
C^\top G_\tau C-G_\tau
=\begin{pmatrix}\tau I_d\\I_d\end{pmatrix}D\begin{pmatrix}\tau I_d&I_d\end{pmatrix}
=\begin{pmatrix}\tau^2D&\tau D\\\tau D&D\end{pmatrix}.
$$

这把指定系数关系内的单步检验化为对 $D$ 的检验。多步能量漂移还取决于沿途状态，迁移精确守恒时的无限时域预算需要另证。


### GEO-04｜等距缺陷的四个块

右下块直接是 $D$。右上块为

$$
(\tau(A_2^\top-I_d)+\tau I_d)A_2-\tau I_d
=\tau(A_2^\top A_2-I_d)=\tau D.
$$

左下块由转置得到 $\tau D$。左上块减去 $I_d$ 后，

$$
\begin{aligned}
&\tau^2(A_2^\top-I_d)(A_2-I_d)
+\tau^2(A_2^\top+A_2-2I_d)\\
&\hspace{1cm}=\tau^2(A_2^\top A_2-I_d)=\tau^2D.
\end{aligned}
$$

四块合并即得恒等式。


## 4.5 全族共享的正定度量有多少种

现在固定 §4.3 的整族 $\{C_Q:Q\in O(d)\}$，让度量变化。设 $\widetilde G$ 是任意实对称矩阵。则

$$
\bigl[\ \forall Q\in O(d),\ C_Q^\top\widetilde G C_Q=\widetilde G\ \bigr]
\quad\Longleftrightarrow\quad
\widetilde G=\rho G_\tau,\quad \rho\in\mathbb R.
$$

正定度量恰对应 $\rho>0$。只固定一个成员时可以有更多选择，例如交换矩阵保持所有对角块相同、交叉块对称的相应对称型。这里固定几何选系统（§4.3）和固定全族选几何（本节）的量词方向不同。


### GEO-05｜公共度量的唯一性与单个系统的反例

写

$$
\widetilde G=\begin{pmatrix}M_{11}&M_{12}\\M_{12}^\top&M_{22}\end{pmatrix},
$$

其中 $M_{11},M_{22}$ 对称。

**第一步：使用 ****$Q=I_d$****。**此时 $C_I$ 交换两块，

$$
C_I=\begin{pmatrix}0&I_d\\I_d&0\end{pmatrix},
\qquad
C_I^\top \widetilde G C_I=
\begin{pmatrix}M_{22}&M_{12}^\top\\M_{12}&M_{11}\end{pmatrix}.
$$

与 $\widetilde G$ 相等给出 $M_{22}=M_{11}$、$M_{12}=M_{12}^\top$。

**第二步：使用所有 ****$Q$**** 的右下块。**一般 $C_Q^\top \widetilde G C_Q$ 的右下块为 $Q^\top M_{11} Q$，所以

$$
Q^\top M_{11} Q=M_{11}\qquad\text{对所有 }Q\in O(d).
$$

取对角元为 $\pm1$ 的符号矩阵。对任何 $i\ne j$，可令两个符号相反，从而迫使 $(M_{11})_{ij}=0$。再取交换坐标的置换矩阵，迫使所有对角元相等。因此 $M_{11}=\rho I_d$。

**第三步：使用右上块。**代入 $A_1=\tau(Q-I_d)$、$A_2=Q$、$M_{11}=\rho I_d$，该块的等式为

$$
\rho\tau(Q^\top-I_d)Q+M_{12}Q=M_{12}.
$$

利用 $Q^\top Q=I_d$，等价于

$$
(M_{12}-\rho\tau I_d)(Q-I_d)=0
\qquad\text{对所有 }Q\in O(d).
$$

明确取 $Q=-I_d$，则 $Q-I_d=-2I_d$ 可逆，得到 $M_{12}=\rho\tau I_d$。故 $\widetilde G=\rho G_\tau$。反之，由 §4.3，任意标量倍数都对整个族不变。正定性由 §4.2 给出 $\rho>0$。

**单个系统的情形。**当 $d=1,Q=1$ 时，$C_Q$ 只是交换矩阵。每个

$$
\widetilde G=\begin{pmatrix}\xi&\zeta\\\zeta&\xi\end{pmatrix}
$$

都满足 $C_Q^\top \widetilde G C_Q=\widetilde G$。当 $\xi>\lvert \zeta\rvert$ 时它还是正定的。其中有与固定 $G_\tau$ 不成比例的度量。因此一维性来自整个 $O(d)$ 族的共同约束。


## 4.6 下一状态在共同指数核中怎样表示

选 $K_G(z,q)=\exp(z^\top G_\tau q)$，令 $\phi_G$ 为其特征映射。在长度为 $T$ 的前缀中，source CKD 的权重是 $(\mathsf{A}_{\rm src})_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)$。对角为一，固定点即再做一层 CKD 更新后保持不变的预测，满足 $v_t^*=\sum_{s<t}(\mathsf{A}_{\rm src})_{ts}(y_s-v_s^*)$。固定生成轨迹的 $Q$，其真实目标为

$$
y_t=B_Qz_t,\qquad B_Q=[\tau(Q-I_d)\ \ Q].
$$

为了对所有历史长度使用同一误差预算，要在一个固定特征空间上用一个算子表示整条轨迹。取各阶对称张量空间带标准张量内积的 Hilbert 直和（对称 Fock 空间）

$$
\mathcal H=\bigoplus_{m\ge0}\mathrm{Sym}^m(\mathbb R^{2d})
$$

及其特征实现

$$
\phi_G(z)=\bigoplus_{m\ge0}\frac{(R_\tau z)^{\otimes m}}{\sqrt{m!}},
\qquad R_\tau=G_\tau^{1/2},
$$

并令 $\pi_1$ 为一次分量投影，则

$$
W_g=B_QR_\tau^{-1}\pi_1
$$

满足

$$
W_g\phi_G(z)=B_Qz,\qquad
\lVert W_g\rVert_{\mathrm{HS}}^2=\frac{d}{1-\tau^2}.
$$

计算范数所用的矩阵恒等式是 $B_QG_\tau^{-1}B_Q^\top=I_d/(1-\tau^2)$。特征映射由 $d,\tau$ 决定。对每个 $Q$ 各有其表示 $W_g$。表示对所有 $z\in\mathbb R^{2d}$ 精确成立。等式中的 HS 指 Hilbert–Schmidt 范数。若只在某条轨迹上匹配标签，可以比较满足较少约束的其他表示。


### GEO-06｜矩阵恒等式与一次特征表示

由 §4.2 的逆矩阵，

$$
\begin{aligned}
B_QG_\tau^{-1}
&=\frac1{1-\tau^2}
[\tau(Q-I_d)\ \ Q]
\begin{pmatrix}I_d&-\tau I_d\\-\tau I_d&I_d\end{pmatrix}\\
&=\frac1{1-\tau^2}
[-\tau I_d\ \ (1-\tau^2)Q+\tau^2I_d].
\end{aligned}
$$

右乘

$$
B_Q^\top=
\begin{pmatrix}
\tau(Q^\top-I_d)\\Q^\top
\end{pmatrix}
$$

后，分子为

$$
\begin{aligned}
&-\tau^2(Q^\top-I_d)
+\big((1-\tau^2)Q+\tau^2I_d\big)Q^\top\\
&=-\tau^2Q^\top+\tau^2I_d
+(1-\tau^2)I_d+\tau^2Q^\top=I_d.
\end{aligned}
$$

故矩阵恒等式成立。

特征内积满足

$$
\langle\phi_G(z),\phi_G(q)\rangle
=\sum_{m\ge0}\frac{(z^\top G_\tau q)^m}{m!}
=e^{z^\top G_\tau q}.
$$

一次块是 $R_\tau z$。$W_g$ 只在该块非零，所以

$$
W_g\phi_G(z)=B_QR_\tau^{-1}R_\tau z=B_Qz.
$$

它只作用在 $2d$ 维一次块上，因此为有限秩 HS 算子，且

$$
\begin{aligned}
\lVert W_g\rVert_{\mathrm{HS}}^2
&=\lVert B_QR_\tau^{-1}\rVert_F^2\\
&=\operatorname{tr}(B_QR_\tau^{-1}R_\tau^{-\top}B_Q^\top)\\
&=\operatorname{tr}(B_QG_\tau^{-1}B_Q^\top)
=\frac{d}{1-\tau^2}.
\end{aligned}
$$

证明完毕。


这里使用点积指数核 $e^{z^\top Gq}$ 的对称 Fock 表示。完整 RKHS 的空间结构与一次块坐标约定见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。

## 4.7 同一物理轨迹的两种预测预算

固定 $Q$ 和非零 $z_1$。先在原坐标上运行 source CKD，再考虑另一次运行，把所有输入和目标换为

$$
\bar z_t=z_t/s_\tau,\qquad \bar y_t=y_t/s_\tau=B_Q\bar z_t,
\qquad s_\tau=(z_1^\top G_\tau z_1)^{1/2}.
$$

两次分别从零开始，每次都使用在本次输入上重新计算的权重。记 $r_t=y_t-v_t^*$、$\bar r_t=\bar y_t-\bar v_t^*$。单位能量和原尺度的自核不同，须分别代入投影预算。

| 输入和读出单位 | 自核 | 全时域平方误差上界 |
| --- | --- | --- |
| 原输入预测 $y_t$ | $e^{s_\tau^2}$ | $\sum_t\lVert r_t\rVert^2\le e^{s_\tau^2}d/(1-\tau^2)$ |
| 归一化输入预测 $\bar y_t$ | $e$ | $\sum_t\lVert \bar r_t\rVert^2\le ed/(1-\tau^2)$ |
| 归一化输入，输出乘回 $s_\tau$ 预测 $y_t$ | $e$ | $\sum_t\lVert y_t-s_\tau\bar v_t^*\rVert^2\le s_\tau^2ed/(1-\tau^2)$ |

对任一固定轨迹，两次运行的残差分别趋零。单位能量时，统一预算另给出前 $T$ 个位置的平均平方误差至多为 $ed/[T(1-\tau^2)]$。这是时间平均界。对某一指定末位 $T$ 的误差速率，需要更多信息。

```mermaid
flowchart TD
    P["同一物理轨迹"] --> U["原尺度输入"]
    P --> S["输入除以尺度 sτ"]
    U --> KU["自核为 exp(sτ²)"]
    S --> KS["自核为 e"]
    KU --> BU["原尺度残差预算"]
    KS --> BS["归一化残差预算"]
    BS --> PH["换回物理单位的预算（I06）"]
    U -. 权重逐项幂关系 .-> S
```


### GEO-07｜原尺度、单位能量与物理单位的预算

两次运行都从 $W_0=0$ 开始。以未加横线的符号说明恒等式。记 $\kappa_t=\|\phi_t\|^2$，单位特征 $\nu_t=\phi_t/\sqrt{\kappa_t}$，正交补投影 $P_t=I-\nu_t\nu_t^*$。由固定点递推逐项展开可得 $v_t^*=W_{t-1}\phi_t$、$W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$。写 $E_t=W_g-W_t$，精确表示给出 $r_t=E_{t-1}\phi_t$，于是 $E_t=E_{t-1}P_t$。在以 $\phi_t/\sqrt{\kappa_t}$ 开头的正交基上计算 HS 范数平方，有

$$
\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2
=\|r_t\|^2/\kappa_t.
$$

以下分别代入本次运行的常数自核并求和。

**原尺度轨迹。**

令 $y_t=B_Qz_t$、$W_0=0$，预测和残差记为 $v_t^*,r_t$。自核恒为 $e^{s_\tau^2}$。使用 §4.6 与 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 的 PRED-01/02：

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{e^{s_\tau^2}}
=\frac{d}{1-\tau^2}
-\lVert W_g-W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert r_t\rVert^2
\le e^{s_\tau^2}\frac{d}{1-\tau^2},
\qquad r_t\longrightarrow0.
$$

**单位能量轨迹。**

输入 $\bar z_t$，标签 $\bar y_t=B_Q\bar z_t$，预测、残差和在线算子记作 $\bar v_t^*,\bar r_t,\bar W_t$。自核恒为 $e$。同一个表示算子 $W_g=B_QR_\tau^{-1}\pi_1$ 仍满足 $W_g\phi_G(\bar z_t)=\bar y_t$。因此

$$
\sum_{t=1}^{N}\frac{\lVert\bar r_t\rVert^2}{e}
=\frac{d}{1-\tau^2}
-\lVert W_g-\bar W_N\rVert_{\mathrm{HS}}^2,
$$

$$
\sum_{t\ge1}\lVert\bar r_t\rVert^2
\le e\frac{d}{1-\tau^2},
\qquad\bar r_t\longrightarrow0.
$$

若将这一条归一化算法的输出换回物理单位，误差为

$$
\varepsilon_t:=y_t-s_\tau\bar v_t^*
=s_\tau\bar r_t,
\qquad
\sum_{t\ge1}\lVert\varepsilon_t\rVert^2
\le s_\tau^2e\frac{d}{1-\tau^2}.
$$

物理单位下的 $\varepsilon_t$ 对应归一化算法的输出。


### 完整计算：权重缩放关系与精确反例

对因果位置 $j\le t$，原尺度与单位能量 source 权重分别为

$$
(\mathsf{A}_{\rm src})_{t,j}
=e^{z_t^\top G_\tau z_j-s_\tau^2},
\qquad
(\overline{\mathsf{A}_{\rm src}})_{t,j}
=e^{\bar z_t^\top G_\tau\bar z_j-1}.
$$

由 $z_t=s_\tau\bar z_t$，

$$
(\mathsf{A}_{\rm src})_{t,j}=((\overline{\mathsf{A}_{\rm src}})_{t,j})^{s_\tau^2}.
$$

输入缩放因此转化为权重的逐项幂。第一位置预测为零，第二位置给出

$$
r_2=y_2-(\mathsf{A}_{\rm src})_{2,1}y_1,
\qquad
s_\tau\bar r_2=y_2-(\overline{\mathsf{A}_{\rm src}})_{2,1}y_1,
$$

所以

$$
r_2-s_\tau\bar r_2=((\overline{\mathsf{A}_{\rm src}})_{2,1}-(\mathsf{A}_{\rm src})_{2,1})y_1.
$$

只要权重不同且 $y_1\ne0$，两种残差便不同。

例如取 $d=1,\tau=1/2,Q=-1,z_1=(2,0)$。此时 $s_\tau=2$，

$$
z_2=(-2,2),\qquad
z_1^\top G_\tau z_2=-2,\qquad
y_1=-2,\quad y_2=0.
$$

于是

$$
(\mathsf{A}_{\rm src})_{2,1}=e^{-6},\qquad (\overline{\mathsf{A}_{\rm src}})_{2,1}=e^{-3/2},
$$

$$
r_2=2e^{-6},\qquad s_\tau\bar r_2=2e^{-3/2}.
$$

这给出了两条残差不同的精确例子。各自仍满足相应预算。实例入口为 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)。


## 4.8 从固定点预测到有限深度的输出（GEO-08）

第 4 章的预算针对固定点。给定长度 $T$ 的归一化输入，令 $V^{\ell}$ 为完成 $\ell$ 次迭代后的全部预测。把已知的 $\bar y_1,\ldots,\bar y_{T-1}$ 按行写入 $\widehat Y$，末行任取。单位下三角的 source 矩阵 $\mathsf{A}_{\rm src}$ 给出方程

$$
\mathsf{A}_{\rm src}\bar V^*=(\mathsf{A}_{\rm src}-I)\widehat Y,\qquad
V^{\ell+1}-\bar V^*=(I-\mathsf{A}_{\rm src})(V^{\ell}-\bar V^*)\qquad(\eta=1).
$$

$\mathsf{A}_{\rm src}-I$ 只读取严格过去的标签。由于 $(I-\mathsf{A}_{\rm src})^T=0$，在精确算术下，若每层忠实实现同一 source 更新，取总深度 $L=T$ 即有 $v_T^{T}=\bar v_T^*$。于是这条深度路径上的网络输出继承固定点预测预算。构造所需的 token、分数、边界和无行分母指数头见 [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6)。

```mermaid
flowchart TD
    G["共享能量与目标表示"] --> B["第3章 source 预算"]
    B --> R["固定点残差趋零"]
    H["第5章双头精确实现"] --> D["同一更新重复 T 层（I03）"]
    N["source 对角为一"] --> D
    D --> E["网络输出等于固定点"]
    R --> C["单位能量轨迹的预测一致性"]
    E --> C
```

## 4.9 预测预算的范围与应用

**可直接使用的结论。**已知 $d,\tau$ 且系统属于 §4.3 的族时，可以预设核 $e^{z^\top G_\tau q}$，用观测到的初始状态对计算 $s_\tau$，再在新轨迹上做因果预测。对单位能量输入，固定点的累计预算和时间平均界对 $Q,z_1$ 统一。末位结论的量词是每条固定轨迹上 $\bar r_T\to0$。仅凭统一累计界无法推出 $\sup_{Q,z_1\ne0}\|\bar r_T\|\to0$，因为误差出现的时刻可能随轨迹变化。

**与训练任务的对应。**守恒子族取 $a=1$。训练数据还包括 $0<a<1$ 的成员，其物理系数为 $A_1=a\tau(Q-I_d)$、$A_2=a^2Q$。这时各模态的特征值模同为 $a$。本章针对守恒轨迹的单位能量预算使用 $a=1$。共享几何的已有比较包含 288 条轨迹，检验了预算、短前缀预测和度量扰动。[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)

**对数据的启示。**如果观测序列近似满足守恒关系，可以测量 $E_{G_\tau}(z_{t+1})-E_{G_\tau}(z_t)$，并比较使用该度量前后的预测误差。把这项诊断用于带噪系统、由训练估计 $G$ 或跨系统选择 $\tau$，都需要另外验证。精确的系数关系、核选择与初始化是本页预算的前提。


### 参数边界与适用对象

| 参数或对象 | 数学作用 |
| --- | --- |
| $\tau=0$ | $G_0=I$，$A_1=0,A_2=Q$。等距刻画和预算仍成立，奇偶子序列按 $x_{t+1}=Qx_{t-1}$ 解耦。 |
| $Q=I_d$ | $A_1=0$，$C$ 交换两块，仍属于共享族。 |
| $z_1=0$ | 原尺度轨迹与标签恒零，指数自核为 $1$。$s_\tau=0$，单位能量归一化无定义。 |
| $\lvert\tau\rvert=1$ | $G_\tau$ 退化。平方根的逆、范数等价和现有预算常数失去适用性。 |
| $\lvert\tau\rvert\to1$ | 度量条件数 $(1+\lvert\tau\rvert)/(1-\lvert\tau\rvert)$ 和表示范数常数增大。它们描述上界中的常数。 |
| 一个固定 $Q$ | 不变型空间可以多维。公共不变型的一维结论以整个 $O(d)$ 为量词。 |
| 一般 AR(2) | 伴随状态表示适用。本页共享度量的系数条件为 $A_1=\tau(Q-I_d),A_2=Q$。 |
| 点积指数核 | 一次特征块给出有限范数的线性目标表示。 |

在 $\tau=1,Q=-I_d$ 的边界，每个坐标的标量递推的特征多项式为 $(\lambda+1)^2$，轨迹可出现带交替符号的线性增长。带两条非零滞后项的原结论取 $0<|\tau|<1$。$\tau=0$ 保留上述代数结构，并使第一滞后系数为零。


### 共享几何怎样引出第 6 章的算子恢复问题

记 $S=\overline{\operatorname{span}}\{\phi_G(z_t):t\ge1\}$ 为观察轨迹在指数 RKHS 中张成的闭子空间，$H_1=\mathrm{Sym}^1(\mathbb R^{2d})$ 为一次特征块。非零初态的轨迹位于二次曲面 $z^\top G_\tau z-s_\tau^2=0$。对称 Fock 坐标下的消失多项式论证已完成独立核验，给出 $S\cap H_1=\{0\}$，并得到指定一次块目标的静态平方缺口下界比例 $s_\tau^4/[s_\tau^4+2(2d+2)]$。对守恒指数轨道，平稳纯点谱进一步给出 $W_N\to W_g\Pi_S$ 的 HS 可见极限；对共同尺度线性特征，首个 Krylov 窗口给出逐系统可计算的几何率。利用已知参数族辨识 $Q$ 与恢复无结构读出 $B$ 各有自己的覆盖条件。完整命题、四周期冻结查询及边界见 [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)。


#### 延伸阅读与证明出处

[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa) · [论文 Theorem 3 / Corollary 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [companion geometry 附录](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [R01 C｜共享几何](https://app.notion.com/p/425b41f6f15281edba29c93d7431df4e) · [R02 C｜预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499) · [R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21) · [R03 A｜证明修正与边界](https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e) · [证明与数据资料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [推导与核验资料](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)


## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| 指定目标与覆盖 | §4.6、§4.9；06 §6.13 | 共享目标范数、单壳缺口；有限／无限壳的新分类 | WP3、WP7：静态覆盖与完整目标率 |
| 动态恢复 | 本章的系统族；06 §6.12–6.15 | 守恒可见极限、线性率、Schur 稳定轨动态障碍 | WP2、WP6：按系统族和核分别给条件 |
| 有限计算 | §4.8；05 §5.11 | 固定点预算和指定深度构造 | 第一阶段 WP5：精确联合深度；第二阶段 WP8：数值保证 |
| 已有长度诊断 | §4.7；第 7 章 | 普通网络的位置／历史干预与能量分层 | 现有证据保留；不把补训列入 CKD 理论任务 |

具体产出与完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

# 05｜Attention 实现、深度与整体保证

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6?pvs=204)。原编号保留。

给定前缀 $x_0,\ldots,x_T$，如何让 Transformer 的末位预测 $x_{T+1}$？在位置 $t$，两个因果 Attention 头分别读取旧预测和已经揭晓的标签。其查询和键来自二阶状态 $z_t=(x_t,x_{t-1})$ 及其移位。前缀固定后，时间位置 $t$ 不变，只有预测槽 $v_t^{(\ell)}$ 随层数 $\ell=0,\ldots,L$ 更新。

本章先给出一组显式共享层参数，再确定其在精确算术、有限深度和浮点实现下各自能保证什么。$W_t$ 表示从该上下文的前 $t$ 个标签推得的在线算子，$\theta$ 表示网络参数。求解步长 $\eta$ 作用在深度方向；以下固定点对应的在线投影取完整增益 $\omega_t=1$。

**当前执行顺序：**第一阶段推进精确算术下的固定前缀与联合 $T,L$；新有限精度理论放到第二阶段。以下既有浮点证据、误差分解和候选路线全部保留，高精度仍可用于本阶段核验。


## 5.1 一层究竟要计算哪两个和

记 $y_s=x_{s+1}$。在位置 $t$ 可见的最新标签是 $y_{t-1}=x_t$，当前目标 $y_t$ 尚待预测。对给定的因果权重 $\mathsf A_{ts}$ 和步长 $\eta>0$，第 $\ell+1$ 层应当计算

$$
v_t^{(\ell+1)}=v_t^{(\ell)}
-\eta\sum_{s\le t}\mathsf A_{ts}v_s^{(\ell)}
+\eta\sum_{s<t}\mathsf A_{ts}y_s.
$$

第一个和包含当前位置的旧预测，第二个和到前一位置为止。令 $V^{(\ell)}$ 将全部 $v_t^{(\ell)}$ 按行堆叠，$\widehat Y$ 的前 $T-1$ 行放置已知标签，末行任取。写 $\mathsf A_{<}$ 为 $\mathsf A$ 的严格下三角部分，固定点方程就是 $\mathsf A V^*=\mathsf A_{<}\widehat Y$。

**IMP-01｜来源自核写入分数。** 选实正定矩阵 $G=R^\top R$ 与核 $K_G(z,q)=\exp(z^\top Gq)$。除以每个来源自己的自核 $\kappa_s=K_G(z_s,z_s)$，在指数分数里等于减去 $\lambda_s=\log\kappa_s=z_s^\top Gz_s$。因而

$$
\widetilde h_{ts}=z_t^\top Gz_s-\lambda_s,\qquad
(\mathsf A_{\rm src})_{ts}=\mathbf1_{s\le t}\exp(\widetilde h_{ts}),\qquad (\mathsf A_{\rm src})_{tt}=1.
$$

在精确准备的 token 上，一对无行分母的指数头可以逐项实现 $\mathsf A=\mathsf A_{\rm src}$。步长为 $1$ 时，重复同一层 $T$ 次即可达到该前缀的固定点。在第 4 章定义的共享度量二阶系统族上（输入按初始能量归一化），这让实际末位读出继承固定点的预测一致性。若两头均采用标准行 softmax 并匹配分母，得到另一个迭代，固定点相同，有限深度行为需另算。[04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43)

| 权重 | 头内的分数及归一化 | CKD 权重和后果 |
| --- | --- | --- |
| raw | $z_t^\top Gz_s$，无行分母 | 使用原始核值，在线约束目标为 $\kappa_ty_t$ |
| source | $\widetilde h_{ts}$，无行分母 | $\mathsf A=\mathsf A_{\rm src}$，在线约束目标为 $y_t$，对角为 1 |
| row(source) | $\widetilde h_{ts}$，按行 softmax | 两头分母匹配时 $\mathsf A_{ts}=(\mathsf A_{\rm src})_{ts}/Z_t$，其中 $Z_t=\sum_{s\le t}(\mathsf A_{\rm src})_{ts}$ |

```mermaid
flowchart TD
    P["已观察的 pair"] --> K["核分数"]
    S["来源自核对数"] --> K
    K --> L["来源自核归一的因果权重"]
    V["当前层预测槽"] --> U["自项与历史残差更新"]
    H["严格过去的标签"] --> U
    L --> U
```

## 5.2 在实际 token 位置上放置键和值

两个头均使用普通因果掩码，查询 $t$ 只看实际 token $s\le t$。负头可以直接在 $s$ 读取当前层预测 $v_s^{(\ell)}$。正头面临一位错开：来源 $j$ 的标签 $y_j=x_{j+1}$ 到实际位置 $s=j+1$ 才被观察到。因此在该位置把 $z_j$ 和 $x_{j+1}$ 放在一起作为键和值，实际位置 1 留作零边界。

例如查询位置 $t=3$ 时，负头读取 $v_1^{(\ell)},v_2^{(\ell)},v_3^{(\ell)}$。正头的三个实际位置依次携带零、$(z_1,y_1=x_2)$、$(z_2,y_2=x_3)$；未知的 $y_3=x_4$ 没有进入 token。

在同一位置预先提供当前状态对、前一状态对、所需自核对数、移位观察值、常数槽与动态预测槽。对这两个无行分母的指数头，使用同一查询 $q_t=(Rz_t,1)$。各头先计算 $e^{q_t^\top k_s}$，再乘对应值并对允许位置求和。

| 头 | 键 | 值 | 对应来源 |
| --- | --- | --- | --- |
| 负头 | $k_s^-=(Rz_s,-\lambda_s)$ | $a_s^-=-\eta v_s^{(\ell)}$ | $s\le t$ |
| 正头，$s>1$ | $k_s^+=(Rz_{s-1},-\lambda_{s-1})$ | $a_s^+=\eta x_s$ | $s-1<t$ |
| 正头起始边界 | $k_1^+=0$ | $a_1^+=0$ | 零分数、零值 |

在这些条件下，两个头加到原预测槽后，精确得到

$$
v_t^{(\ell)}-\eta\sum_{s\le t}(\mathsf A_{\rm src})_{ts}v_s^{(\ell)}+\eta\sum_{s<t}(\mathsf A_{\rm src})_{ts}y_s.
$$

证明的核心是正头的重索引 $j=s-1$：键对应 $z_j$，值对应 $x_{j+1}=y_j$。起始边界在无分母加权和中的贡献为零，因此对每个 $t$ 都恰好得到所需的严格过去标签项（IMP-02）。详见 [原论文 Proposition 1 与附录 A.1](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) 及 [R02 B｜Attention 与深度](https://app.notion.com/p/425b41f6f15281d49432d840de5dfccf)。

```mermaid
flowchart TD
    Q["共同查询 Rz 与常数槽"] --> M["当前 pair 键"]
    Q --> P["前一 pair 键"]
    V["当前预测槽"] --> N["负头累加"]
    M --> N
    X["已观察 x 与零边界"] --> H["正头移位累加"]
    P --> H
    N --> U["预测槽残差更新"]
    H --> U
```


### IMP-02｜prepared token、边界与 Q/K/V

**token 的静态槽与预测槽。**

位置 $s>1$ 的静态内容至少允许线性读出 $z_s,z_{s-1},x_s,\lambda_s,\lambda_{s-1},1$，另含可更新的预测槽 $v_s^{(\ell)}$。位置 $s=1$ 把 shifted-key 槽和 shifted-value 槽预置为零，作为起始边界。当前 pair 与前一 pair 都是已观察数据；$\lambda_s$ 是 token 级二次型预处理。

若原始输入只有 $z_s$，取得 $z_{s-1}$ 需要一次因果延迟/复制或额外准备层。这些因果预处理属于 token 准备步骤；二次型、复制和边界槽取精确值时，以下构造逐层成立。近似预处理对应额外的实现误差。

一种宽度充分的 token 写法如下。令 $b_s=\mathbf1_{s>1}$，对 $s=1$ 直接准备零的移位槽，而不先计算不存在的历史再乘零：

$$
e_s^{(\ell)}=
\bigl(z_s,\;b_sz_{s-1},\;b_sx_s,\;\lambda_s,\;b_s\lambda_{s-1},\;1,\;v_s^{(\ell)}\bigr)
\in\mathbb R^{6d+3}.
$$

这里 $b_sz_{s-1}$ 和 $b_s\lambda_{s-1}$ 只是对准备后槽值的记号。所有位置共享同一组线性 Q/K/V 选择矩阵：从第二块和第五块读正头的键，从第三块读正头的值，从第一、第四块读负头的键，最后一块是唯一动态槽。边界处理因此由输入槽实现，全部位置共享同一套参数。此构造给出的充分宽度为 $6d+3$。

两个头共享查询，因果掩码均允许实际 token 位置 $s\le t$：

$$
q_t^- =q_t^+=(Rz_t,1),\qquad
k_s^-=(Rz_s,-\lambda_s),\qquad a_s^-=-\eta v_s^{(\ell)}.
$$

$$
k_s^+=(Rz_{s-1},-\lambda_{s-1}),\qquad a_s^+=\eta x_s\quad(s>1);
\qquad k_1^+=0,\quad a_1^+=0.
$$

这些就是 Q/K/V 映射：$W_Q$ 选择并线性变换当前 pair，再读取常数 1；$W_K^-$ 选择当前 pair 与负自核对数；$W_K^+$ 选择已经准备好的前一 pair 与前一负自核对数；$W_V^-$ 选择预测槽乘 $-\eta$，$W_V^+$ 选择观察槽乘 $\eta$。只有预测槽接收两头之和的残差更新，其他静态槽保持原值。标准实现若内置 $1/\sqrt{d_k}$，须将该因子吸收入固定 Q/K 缩放，使实际送入指数的分数仍恰为 $\widetilde h$。


### 完整证明：两头重索引与 direct/lifted 对应

负头的内积为

$$
(q_t^-)^\top k_s^-=(Rz_t)^\top Rz_s-\lambda_s=z_t^\top Gz_s-\lambda_s=\widetilde h_{ts}.
$$

因此无行归一化的负头输出是 $-\eta\sum_{s\le t}(\mathsf A_{\rm src})_{ts}v_s^{(\ell)}$。正头在实际 token $s>1$ 的分数对应来源 $j=s-1$，而值 $x_s=y_j$。换指标得到

$$
\sum_{s=2}^{t}e^{(q_t^+)^\top k_s^+}a_s^+
=\eta\sum_{j=1}^{t-1}\exp(z_t^\top Gz_j-\lambda_j)y_j
=\eta\sum_{j<t}(\mathsf A_{\rm src})_{tj}y_j.
$$

边界 token 的值为零，所以它不改变无分母加权和。把两头结果加到原预测槽，正好是

$$
v_t^{(\ell)}-\eta\sum_{s\le t}(\mathsf A_{\rm src})_{ts}v_s^{(\ell)}+\eta\sum_{s<t}(\mathsf A_{\rm src})_{ts}y_s.
$$

这就是 $\mathsf A=\mathsf A_{\rm src}$ 的 CKD。特别地，$t=1$ 时正头只看到零边界；$t=2$ 时仅引入已知 $x_2=y_1$，满足当前目标 $y_2=x_3$ 的因果掩码要求。

lifted 版本把负值改为 $-\eta u_s^{(\ell)}\in\mathbb R^{2d}$，把 $s>1$ 的正值改为 $\eta z_s$，在 $s=1$ 沿用零值边界；因 $\Pi_xz_s=x_s$，对值映射施加 $\Pi_x$ 就得到上述 direct 构造。这里 $\Pi_x(a,b)=a$。若每个位置都满足 $v_t^{(0)}=\Pi_xu_t^{(0)}$，逐层归纳给出 $v_t^{(\ell)}=\Pi_xu_t^{(\ell)}$。逐层等价采用同一 scalar attention matrix、同一步长和匹配初值。


## 5.3 分块时哪些量可以复用

在一份固定前缀上，$\mathsf A_{\rm src}$ 与严格过去的标签项 $b=(\mathsf A_{\rm src}-I)\widehat Y$ 全部由静态输入确定，每次更新只需重新加权预测槽：

$$
V^{(\ell+1)}=(I-\eta \mathsf A_{\rm src})V^{(\ell)}+\eta b.
$$

固定前缀允许复用静态分数和正头输出。按来源分块时，每一行的所有块合起来必须覆盖同一因果行。行 softmax 需要先合并完整行的分子、分母，才能得到与整行计算相同的结果。

```mermaid
flowchart TD
    P["固定输入前缀"] --> S["固定分数与标签项"]
    P --> V["随层更新的预测值"]
    S --> U["同步执行一层更新"]
    V --> U
    S -.-> B["分块与复用的实现问题"]
    V -.-> B
    B --> C["验证权重与边界及精度"]
```


### 分块方案与验证量

| 分块或复用对象 | 已有代数依据 | 尚待实现与验证的内容 |
| --- | --- | --- |
| 值向量的坐标块 | 同一标量权重与线性投影可交换；direct/lifted 逐层等价 | 分块后的槽更新与原读出是否逐层一致 |
| 查询或来源位置块 | 每一行仍须累加相同的因果来源；移位头含一个起始边界 | 块间掩码、标签移位与边界质量的保持 |
| row-softmax 的来源块 | §5.4 指定两个头必须使用相同的完整行分母 | 分块归约后完整分母及两头输出的一致性 |
| 跨深度复用静态量 | $\mathsf A_{\rm src}$ 与 $(\mathsf A_{\rm src}-I)\widehat Y$ 在固定前缀上不随层变化 | 内存安排、是否形成全部权重、同步层语义与浮点误差 |

具体内核的精度与性能取决于掩码、温度、移位边界和共同分母的实现。相关验证见 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。


### 计算结构的完整代数核对：静态项、动态项与值投影

由 §5.2 的逐位置公式，所有位置堆叠后有

$$
V^{(\ell+1)}=V^{(\ell)}-\eta \mathsf A_{\rm src}V^{(\ell)}+\eta(\mathsf A_{\rm src}-I)\widehat Y.
$$

核输入、来源自核和因果掩码在同一前缀内固定，故 $\mathsf A_{\rm src}$ 固定；已观察的标签也固定，故 $(\mathsf A_{\rm src}-I)\widehat Y$ 固定。相应地，两头的键和查询只读取静态槽；正头的值读取观察槽，负头的值读取 $V^{(\ell)}$。这些结论直接来自 token 定义与有限和的改写。

对于任意一组标量权重 $a_{ts}$ 与 lifted 值 $u_s$，线性投影满足

$$
\Pi_x\left(\sum_{s\le t}a_{ts}u_s\right)
=\sum_{s\le t}a_{ts}\Pi_xu_s.
$$

把它分别用于两个头，并使用相同权重、步长与匹配初值，就得到第 1 章的逐层等价。该式为值坐标分块提供正确性约束；对序列位置分块、softmax 分母归约和具体计算内核的判断，需要另外给出实现与验证。


## 5.4 softmax 的两个分母何时一致

分母由实际 token 集合决定。在负头，当前来源贡献 $e^{\widetilde h_{tt}}$；在正头，补足这一项的是起始边界，贡献 $e^0$。两头的严格过去部分相同，故

$$
Z_t^-=e^{\widetilde h_{tt}}+\sum_{j<t}e^{\widetilde h_{tj}},
\qquad Z_t^+=1+\sum_{j<t}e^{\widetilde h_{tj}}.
$$

精确的自核修正给出 $\widetilde h_{tt}=0$，因此两者相等。边界必须参与 softmax 且其值为零：掩去边界会去掉分母中的 $1$，用普通非零值又会改变分子。若加入实现内置的缩放或温度，须让最终进入指数的分数等于指定分数；温度 $\vartheta\ne1$ 保留零自分数，却通常产生权重 $(\mathsf A_{\rm src})_{ts}^{1/\vartheta}$（$s\le t$）。

两个分母记为共同的 $Z_t$ 时，一层实现的是 $\mathsf A_{\rm row}=D_Z^{-1}\mathsf A_{\rm src}$，$D_Z=\operatorname{diag}(Z_1,\ldots,Z_T)$。固定点方程两侧可以同时乘回 $D_Z$；在有限层，同一缩放会改变每一行的更新幅度。

```mermaid
flowchart TD
    P["两头相同的过去来源质量"] --> M["负头完整分母"]
    P --> S["正头完整分母"]
    D["自分数为零"] --> M
    B["边界分数为零"] --> S
    M --> E["分母相等"]
    S --> E
    E --> R["正行缩放与同一固定点"]
```


### IMP-03｜raw 与 source 分数的边界分母

**raw 分数的分母。** 若取消分数里的 $-\lambda_s$，则负头分母是 $\kappa_t+\sum_{s<t}K_G(z_t,z_s)$；固定零分数边界的正头分母却是 $1+\sum_{s<t}K_G(z_t,z_s)$。当 $\kappa_t\ne1$ 时不相等。因此这套零分数边界实现的是 source-corrected row-softmax。无分母 raw 指数求和也可按两头重索引实现，其矩阵与目标对应 §5.1 的 raw 规则。


### 完整证明：同固定点与不同有限层输出

令 $\mathsf A_{<}$ 为 $\mathsf A$ 的严格下三角部分。固定点满足 $\mathsf A V^*=\mathsf A_{<}\widehat Y$。若 $D$ 是正对角矩阵，则 $(D\mathsf A)_{<}=D\mathsf A_{<}$，于是

$$
D\mathsf A V^*=D\mathsf A_{<}\widehat Y\quad\Longleftrightarrow\quad \mathsf A V^*=\mathsf A_{<}\widehat Y.
$$

所以正行缩放不改变固定点，但迭代误差矩阵从 $I-\eta \mathsf A$ 变成 $I-\eta D\mathsf A$，有限深度输出一般不同。

取 $T=2$，$\mathsf A_{\rm src}=\begin{pmatrix}1&0\\c&1\end{pmatrix}$，$c>0$，首个已知目标为 $y_1$，$V^{(0)}=0$，$\eta=1$。固定点为 $(0,cy_1)^\top$。对 source-only，$(I-\mathsf A_{\rm src})^2=0$，两层误差为零。对 row-normalized，第二行对角是 $1/(1+c)$，初始误差第二项为 $-cy_1$，故

$$
[V^{(2)}_{\mathsf A_{\rm row}}-V^*]_2=-cy_1\left(\frac{c}{1+c}\right)^2=-\frac{c^3y_1}{(1+c)^2}.
$$

只要 $cy_1\ne0$，两层仍不精确。这个精确例子展示了同固定点的两种迭代在有限层输出上的差异；固定 $T$ 的继续加深由 §5.5 控制。


## 5.5 固定前缀的深度收敛与精确终止

设 $\mathsf A$ 下三角、对角元素均为正，则 $\mathsf A V^*=\mathsf A_{<}\widehat Y$ 有唯一解。矩阵 $I-\eta \mathsf A$ 把上一层的求解误差传到下一层。对固定 $T$ 和任意初值，所有误差都趋零的充要条件是

$$
\rho(I-\eta \mathsf A)=\max_{t\le T}|1-\eta \mathsf A_{tt}|<1.
$$

对 $\mathsf A_{\rm src}$ 可取 $0<\eta<2$；$\eta=1$ 时误差矩阵严格下三角，因而 $T$ 层足够。对本章的正指数权重，$Z_t\ge1$，行 softmax 后 $\mathsf A_{tt}=1/Z_t\in(0,1]$，$0<\eta<2$ 同样保证每个固定前缀上收敛。一般半正定核可能有负的非对角项，应用这一判断时要重新检查行和与对角元。

```mermaid
flowchart TD
    A["固定前缀的下三角因果权重矩阵"] --> E["求解误差传播矩阵"]
    E --> S["所有对角模小于一"]
    S --> C["随深度收敛"]
    E --> L["source 且步长为一"]
    L --> N["严格下三角"]
    N --> T["T 次幂为零"]
```


### IMP-04-P｜误差矩阵、谱条件与幂零终止的完整证明

将更新写成 $V^{(\ell+1)}=(I-\eta \mathsf A)V^{(\ell)}+\eta \mathsf A_{<}\widehat Y$。固定点满足 $\mathsf A V^*=\mathsf A_{<}\widehat Y$；两式相减，令 $e^{(\ell)}=V^{(\ell)}-V^*$，得到

$$
e^{(\ell+1)}=(I-\eta \mathsf A)e^{(\ell)},\qquad e^{(\ell)}=(I-\eta \mathsf A)^\ell e^{(0)}.
$$

矩阵 $M=I-\eta \mathsf A$ 下三角，其全部特征值为 $1-\eta \mathsf A_{tt}$。上述条件保证 $\rho(M)<1$。有限维 Jordan 分解中，零特征值对应的块在有限次幂后变为零；其余块的幂由有限次多项式因子乘指数衰减项组成。因所有 $\lvert\lambda\rvert<1$，每一块都趋零，故 $M^\ell\to0$，每个输出坐标的误差趋零。反过来，若某个特征值模至少为 1，取相应的实特征向量为一列初误差，其幂迭代不会趋零；此处三角矩阵的特征值均为实数。

对 $\mathsf A=\mathsf A_{\rm src}$，对角全为 1，谱条件化为 $\lvert1-\eta\rvert<1$。若 $\eta=1$，$M=I-\mathsf A_{\rm src}$ 严格下三角。$M^k$ 的非零项必须对应长度 $k$ 的严格递减指标链；长度 $T$ 的链在 $T$ 个指标中不存在，所以 $M^T=0$。于是任意初始预测槽在 $T$ 层后都精确达到 $V^*$。

上述幂零结论采用精确算术。非正规的下三角矩阵可出现暂态放大，收敛常数也可能依赖前缀长度；数值实现需结合浮点误差和分数扰动评估。

对 $\mathsf A_{\rm row}$，$M_{tt}=1-\eta/Z_t$。在上述 $0<\eta<2$ 下，固定 $T$ 时谱半径小于 $1$；其通常非零的对角决定了渐近收敛的深度行为。


## 5.6 用同一套层参数预测整族未知系统

固定维数 $d\ge1$ 和推论 2 的参数 $0<|\tau|<1$。在看见轨迹之前，选择 $G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}$、$R=G_\tau^{1/2}$ 和 §5.2 的 Q/K/V 参数。选定层参数后，让任意 $Q\in O(d)$ 决定 $A_2=Q,\ A_1=\tau(Q-I)$，任取非零初态 $z_1$。输入按 $s_\tau=(z_1^\top G_\tau z_1)^{1/2}$ 归一化，得到 $\bar x_t=x_t/s_\tau$、$\bar z_t=z_t/s_\tau$ 和 $\bar y_t=\bar x_{t+1}$。

对每个 $T$ 使用归一化轨迹的精确 prepared tokens，初始化所有预测槽为零，以无行分母的两个 source 指数头、步长 $1$ 重复同一层 $T$ 次。这个网络族满足

$$
v_T^{(T)}=\bar v_T^*,\qquad
\sum_{T\ge1}\|v_T^{(T)}-\bar y_T\|^2\le \frac{ed}{1-\tau^2},
\qquad
\lim_{T\to\infty}\|v_T^{(T)}-\bar y_T\|=0.
$$

每个 $T$ 都单独读该前缀的末位。归一化尺度取自初态，前缀扩展时共同位置的权重保持一致，因而这些固定点读出接成同一条预测序列。参数只依赖 $d,\tau$，轨迹和分析中的 $W_g$ 随 $Q$ 变化。上式的平方和上界对成员和初态一致，末位极限在每条固定轨迹上成立。完整陈述见 [Corollary 2](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)。

```mermaid
flowchart TD
    G["第4章共享几何"] --> K["自核为 e"]
    G --> W["目标 HS 范数统一"]
    K --> B["第3章残差预算"]
    W --> B
    B --> R["固定点残差趋零"]
    H["双头与深度 T"] --> E["精确到达固定点"]
    R --> C["下一状态预测极限"]
    E --> C
```


### IMP-05-P｜几何、可实现性、预算、实现、深度五步拼接

**第一步：共享几何。** 由共享几何定理，$C^\top G_\tau C=G_\tau$，其中 $C=\begin{pmatrix}\tau(Q-I)&Q\\I&0\end{pmatrix}$。归一化后 $\bar z_t^\top G_\tau\bar z_t=1$，因此指数核自核恒为 $e$，自核对数恒为 1。准备分数的矩阵 $R$ 只由 $G_\tau$ 决定。

**第二步：有限范数目标表示。** 指数核的一个特征表示为

$$
\phi_G(z)=\bigoplus_{m\ge0}\frac{(Rz)^{\otimes m}}{\sqrt{m!}}.
$$

其一次块是 $Rz$。令 $B=[\tau(Q-I)\ \ Q]$，令 $W_g$ 只在一次块上按 $BR^{-1}$ 作用，则 $W_g\phi_G(\bar z_t)=B\bar z_t=\bar x_{t+1}$。利用

$$
G_\tau^{-1}=\frac1{1-\tau^2}\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix},\qquad
BG_\tau^{-1}B^\top=\frac{I_d}{1-\tau^2},
$$

可得 $\lVert W_g\rVert_{\mathrm{HS}}^2=d/(1-\tau^2)$。第二个恒等式中，$A_1A_1^\top=\tau^2(2I-Q-Q^\top)$ 与交叉项 $\tau(A_1Q^\top+QA_1^\top)$ 相消，余项为 $QQ^\top=I$。

**第三步：source 残差预算。** 令 $\bar\phi_t=\phi_G(\bar z_t)$、$\bar\kappa_t=\|\bar\phi_t\|^2=e$。归一化运行从 $\bar W_0=0$ 出发，满足

$$
\bar r_t=\bar y_t-\bar W_{t-1}\bar\phi_t,
\qquad
\bar W_t=\bar W_{t-1}+\frac{\bar r_t\bar\phi_t^*}{\bar\kappa_t}.
$$

由 source 固定点与在线递推的等价，$\bar r_t=\bar y_t-\bar v_t^*$。令 $\bar E_t=W_g-\bar W_t$、$\bar\nu_t=\bar\phi_t/\sqrt{\bar\kappa_t}$，则 $\bar\nu_t$ 为单位向量，$\bar E_t=\bar E_{t-1}(I-\bar\nu_t\bar\nu_t^*)$。HS 空间中的正交分解给出

$$
\|\bar E_{t-1}\|_{\mathrm{HS}}^2-\|\bar E_t\|_{\mathrm{HS}}^2
=\|\bar E_{t-1}\bar\nu_t\|^2
=\frac{\|\bar r_t\|^2}{\bar\kappa_t}.
$$

望远镜求和便有

$$
\sum_{t=1}^{N}\frac{\|\bar r_t\|^2}{e}
=\|W_g\|_{\mathrm{HS}}^2-\|\bar E_N\|_{\mathrm{HS}}^2
\le\frac{d}{1-\tau^2}.
$$

因此 $\sum_t\|\bar r_t\|^2\le ed/(1-\tau^2)$；非负级数的部分和单调有界，通项趋零，故 $\bar r_T\to0$。

**第四步：显式实现。** §5.2 的两头以 source 分数逐层精确实现该 $\mathsf A_{\rm src}$。查询、键、值的线性选择、边界规则、$R$、步长均在知道 $Q$ 之前即可固定。

**第五步：取对角极限。** §5.5 给出每个有限 $T$ 都有 $V^{(T)}=\bar V^*$。因此 $\lVert v_T^{(T)}-\bar x_{T+1}\rVert=\lVert\bar r_T\rVert\to0$。逐个 $T$ 的精确等式将深度结论与预测极限连接起来。


非零初态使归一化有定义；$|\tau|<1$ 保证 $G_\tau$ 正定。推论 2 取 $0<|\tau|<1$。在退化端点 $\tau=0$，同一构造也成立，此时 $A_1=0$。

## 5.7 一个能算出每层误差的常值轨迹

在共享族内取 $d=1,Q=I_1=1$、$|\tau|<1$。于是 $A_1=0,A_2=1$，取 $x_0=x_1=\alpha=[2(1+\tau)]^{-1/2}$ 就得到合法的单位能量轨迹 $x_t=\alpha$。所有状态对都相同，所以所有未屏蔽的 source 权重均为 1。保持同一零初始化、$\eta=1$ 和末位读出。

三角方程给出 $v_1^*=0$，$v_t^*=\alpha=y_t$（$t\ge2$）。若记 $e_t^{(\ell)}=v_t^{(\ell)}-v_t^*$，则 $e_1^{(\ell)}=0$，且对 $2\le t\le T$ 有

$$
e_t^{(\ell)}=(-1)^{\ell+1}\alpha\binom{t-2}{\ell},\qquad \ell\ge0.
$$

取 $\binom nk=0$ 当 $k>n$。因此 $\ell=0$ 时 $e_t^{(0)}=-\alpha$；$\ell=1$ 时 $e_t^{(1)}=\alpha(t-2)$。对每个长度 $T\ge2$，全前缀在 $T-1$ 层首次达到固定点。对任意固定 $\ell$，取 $T=\ell+2$ 可看见末位误差的绝对值仍有 $\alpha$。

**固定深度的末位预测。** 在这条常值轨迹上，$T\ge2$ 时固定点末位已恰好预测真值，因而实际末位误差 $|v_T^{(\ell)}-y_T|=\alpha\binom{T-2}{\ell}$。固定 $\ell=0$ 时它恒为 $\alpha$，任意固定 $\ell\ge1$ 时它随 $T\to\infty$ 按 $\alpha T^\ell/\ell!$ 的首项增长。于是把 §5.6 中的深度路径改为固定层数，会使这套指定迭代在一个合法成员上失去预测一致性。该推论使用原公式和第 1 章的读出约定；任意其他参数、训练方法或预测器的深度能力另需论证。

```mermaid
flowchart TD
    A["合法常值轨迹"] --> L["下三角允许位置的权重全为一"]
    L --> N["严格下三角矩阵"]
    N --> P["矩阵幂的索引路径计数"]
    P --> B["二项式误差公式"]
    B --> F["固定深度对应非零末位误差"]
    B --> T["长度决定精确终止深度"]
```


### IMP-06｜固定点、矩阵幂计数与终止深度

固定点满足 $\mathsf A_{\rm src}V^*=(\mathsf A_{\rm src}-I)\widehat Y$。第 $t$ 行是 $\sum_{s\le t}v_s^*=\sum_{s<t}\widehat y_s$；相邻两行相减，得到 $v_1^*=0$、$v_t^*=\widehat y_{t-1}=\alpha$（$t\ge2$）。因此 $V^*=\alpha(0,1,\ldots,1)^\top$。

写 $\mathsf A_{\rm src}=I+\mathsf N_T$，其中 $(\mathsf N_T)_{ij}=\mathbf1_{i>j}$。长度 $\ell$ 的矩阵乘积路径要从 $j$ 严格递增到 $i$，中间选 $\ell-1$ 个索引，所以

$$
(\mathsf N_T^\ell)_{ij}=\binom{i-j-1}{\ell-1}\quad(i-j\ge\ell),
$$

其余为零。也可用归纳：$\ell=1$ 显然成立；从 $\ell$ 到 $\ell+1$ 时，对中间指标求和，使用 $\sum_{r=k}^{M}\binom rk=\binom{M+1}{k+1}$ 得到同式。

误差递推给出 $V^{(\ell)}-V^*=(-\mathsf N_T)^\ell(-V^*)$。第一项 $v_1^*=0$，其余为 $\alpha$，于是对 $t\ge2,\ell\ge1$，

$$
[V^{(\ell)}-V^*]_t
=(-1)^{\ell+1}\alpha\sum_{j=2}^{t-\ell}\binom{t-j-1}{\ell-1}
=(-1)^{\ell+1}\alpha\binom{t-2}{\ell}.
$$

当 $\ell=0$ 时由 $V^{(0)}=0$ 与已求出的 $V^*$ 直接得到同一公式。约定当 $k>n$ 或 $k<0$ 时 $\binom nk=0$。因此，对每个固定 $\ell\ge1$，选择 $T=\ell+2$ 就有末位误差绝对值 $\alpha$。不存在与 $T$ 无关的单一 $\ell$，使这套迭代在所有前缀上都精确达到固定点。

这个例子在 $\ell=T-2$ 时末位误差绝对值为 $\alpha$，在 $\ell=T-1$ 时全前缀误差为零。**首行初误差为零时的深度界。** 对任意单位下三角 $\mathsf A_{\rm src}$、$\eta=1$、初始误差第一项为零时，$(I-\mathsf A_{\rm src})^{T-1}$ 只可能剩下第 $(T,1)$ 项（$T\ge2$），所以 $T-1$ 层对这种初始化总是充分。一般的 $T$ 层界允许任意初误差。公式对应本节的全 $1$ 下三角 $\mathsf A_{\rm src}$、零初值、步长 $1$ 和常值标签；共享几何给出了满足这些条件的合法轨迹。


**同一标签下的行 softmax 对照。** 对 常值轨迹（A5）的匹配分母、零初值与 $\eta=1$，第 1 层末位为 $\alpha(T-1)/T$，真实误差仅为 $\alpha/T$。误差矩阵的谱半径却为 $1-1/T$。谱半径控制最坏方向的收敛描述，给定标签的末位误差还取决于初始误差和读出。

**浮点实现中的 A5。** M3 以单位幅值 $\alpha=1$ 检验同一数值递推。在 $T=64$ 时，第 31 层末位的精确求解误差绝对值为 $\binom{62}{31}=465428353255261088$。这一层各坐标相对精确整数值的最大算术误差，FP64 为 161，FP32 为 70,731,275,823。两种 token 精度的第 63 层末位都读出正确值 1。全网格 380 个配置中有 19 个至少一次超过 FP64 等价检查容差，均为 $T=64$、source、$\eta=1$。同一计算要分别记录算术误差、距固定点的求解误差、距真实下一状态的预测误差。[M3 逐层数值结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m3_formal/RESULTS.md)

## 5.8 如何解读理论输出与实际模型

在相同读出位置与单位下，有限层预测误差满足

$$
\|v_T^{(\ell)}-y_T\|
\le \|v_T^{(\ell)}-v_T^*\|+\|v_T^*-y_T\|.
$$

第一项是一个给定前缀的求解误差；第二项是固定点与真正下一状态的差，归一化共享族的上界来自 [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) 和第 4 章。至于 $\|W_g-W_t\|_{\rm HS}$ 是否趋零，须确定特征空间哪些方向能被轨迹观测到。[06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd)

| 极限或比较量 | 可以直接推出的结论 |
| --- | --- |
| 固定 $T$，增加层数 $\ell$ | 谱条件保证相应三角系统收敛。该结论对每个前缀分别成立。 |
| 增加 $T$，读取固定点 $v_T^*$ | 若存在同一个有限 HS 范数表示实现全部无噪标签、在线增益为一且自核有统一上界，固定点下一状态误差趋零。 |
| 预先指定深度路径 $L(T)$ 并增加 $T$ | source、$\eta=1$、$L(T)=T$ 时求解误差严格为零；其他路径要控制沿该路径的末位求解误差。 |
| 使用 matched row-softmax | 同一固定点、固定前缀收敛。常值轨迹有 $Z_t=t$，$\eta=1$ 时谱半径 $1-1/T$ 趋于 1。给定深度路径上的收敛应另给估计。 |

**训练网络的可检验对象。** 显式构造给出了头分数、移位值、边界分母和逐层残差的参照。已有通道干预进一步发展为冻结查询与逐层比较：pair 和已训 tied 完成第二滞后只读探针，规定权重双头完成逐层 CKD 校验，训练后的 tied 已显示对指定更新的偏离。普通 raw/pair 的后续四格实验则比较完整原生输入上的历史、当前态与交互响应。各项证据的对象和结论分别列于 §5.10 与 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。

```mermaid
flowchart TD
    L["有限层输出"] --> D["I03 与固定点比较"]
    F["固定点输出"] --> P["与下一状态比较"]
    D --> E["有限层预测误差上界"]
    P --> E
    W["在线分析算子"] --> O["指定空间中的恢复误差"]
    R["读出位置与目标索引"] --> E
    L --> A["I04 与精确算术的同层输出比较"]
    M["训练网络的层输出"] --> C["I07 与构造的更新比较"]
```


### IMP-07｜两种固定点读出与六位置实例

D1 比较全前缀输出与固定点，D2 比较前 $T-1$ 个位置与固定点。两者的参照物都是 $V^*$。取 A5 中 $T=6,\ell=4$，$V^{(4)}-V^*=(0,0,0,0,0,-\alpha)^\top$，前五位吻合而最后一位有偏差。取 $T=6,\ell=1$，偏差为 $(0,0,\alpha,2\alpha,3\alpha,4\alpha)^\top$，此时前五位也有偏差。按本章约定，位置 $T$ 预测的是 $y_T=x_{T+1}$，因此 §5.7 可以直接算这一个末位的真实预测误差。

若把 D2 的“已观察前缀”解释为另一种标签对齐或更一般轨迹上的预测命题，须另外指定哪些槽对齐哪些标签，并证明两种读法能区分。A5 所有标签相等，对这种索引差异没有鉴别力。这种解释仍属条件性命题，详见 [R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) 的 `ERRATA.md` C-03。


### 证明与文献

IMP-01–03 对应来源分数、移位双头与行分母，IMP-04 对应深度，IMP-05 对应共享族，IMP-06 对应常值轨迹。IMP-07 采用本章的末位读出；更换标签对齐后，预测含义仍有条件。原始构造与证明见 [Proposition 1 与附录 A.1](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)、[Sander 与 Peyré](https://arxiv.org/abs/2410.03011)、[论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb)、[参考资料与原始材料](https://app.notion.com/p/425b41f6f152814694ecf89e812658e7)。证明状态见 [结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)。


## 5.9 有限计算的误差账与实际深度证书

对同一前缀和同一末位读出，记 $v^L$ 为理想实数计算，$\bar v^L$ 为已存输入/权重上的精确计算，$\widehat v^L$ 为实际浮点输出。于是

$$
\widehat v_T^L-y_T=
(\widehat v_T^L-\bar v_T^L)
+(\bar v_T^L-v_T^L)
+(v_T^L-v_T^*)+(v_T^*-y_T).
$$

四项分别是层内算术、输入与权重准备、有限层求解、固定点预测偏差。现有 CPU 主实验已完成 101 个配置；小前缀 T=1、2、16 有逐项外向舍入证书，T=32、64 的主张量对照使用 130 位参照作数值核对。CUDA 专项尚未执行。

单位对角 source、η=1、所有位置读取同一旧层时，可以严格过去覆写 $V^{\ell+1}=\mathsf A_<(Y-V^\ell)$。零初值至迟 T−1 层达到精确固定点；确定且有限的同算术浮点覆写也在 T−1 层后等于相同行公式的前代结果。有限终止仍允许中间层巨大暂态，并不使所有精度和归约路径等效。

**有限层必须检查真实标签方向。** 对指定单位壳交替轨迹、β=η=1 的 matched row(source)，已有完整区间 63≤T≤256 的四层证书：所有奇数长度，以及 T≤86 的偶数长度达到 1% 相对误差；88…256 的偶数长度没有达到。T=64 时第 4 层达到、第 5 层失去、第 8 层再次达到 1%。这来自相位、边界和历史项的有限步传播。四周期例还给出每个固定 L 的逐相误差极限 $-[2/(1+e)]^L(0,-1,0,1)$。这些是指定 CKD 的深度结果。

[误差分账与 CPU 路径](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/02_numerics.md) · [有限深度递推与严格证书](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/03_finite_depth.md)

## 5.10 从规定权重到训练后网络：已有证据的位置

| 比较对象 | 已完成的检查 | 能支持的判断 |
| --- | --- | --- |
| 规定权重、零训练步的双头 | 2,048 条逐层同旧槽比较全部通过，最大偏差 $1.64\times10^{-7}$ | 该构造按给定边界、分母和标签时移实现指定 CKD |
| 训练后的 tied | 10,240 条同旧槽比较全部超过 $3\times10^{-5}$ 容差，最大偏差约 0.541 | 训练已改变原指定更新；相近输出不足以推出逐层同算法 |
| 训练后的 pair/tied | 同历史只读查询通过缓存、因果性和原生复放验收；T=32 的配对响应方向余弦均值分别为 0.958、0.918 | 在该面板上，两者对第二滞后有明确功能响应 |
| 训练后的普通 raw/pair | 原生四格输入比较及独立系统上的归一化确认已完成 | CKD 可用于分析历史主响应、当前输入响应与交互，结果和范围统一放在第 7 章 |

raw 的当前 token 只有当前状态；改变上一状态会改变历史 token，所以它不具备与 pair 相同的独立滞后只读字段。后续普通网络实验因此直接比较完整输入的四格响应。历史替换也包含最近的上一状态，四格主效应不是隔离出的长程记忆或系统辨识效应。

当前研究的实证落点是：在既有普通 Transformer 上使用一个受约束的 CKD 参照，定量说明哪些响应可以对应、哪些响应仍有偏差。已有补充实验线已经收尾；进一步识别网络内部头和层的实际算法，可作为以后独立研究。

[第二滞后接口与逐层比较](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/05_second_lag.md) · [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)

## 5.11 固定前缀、增长前缀与数值精度的统一表述

| 要回答的问题 | 固定与变化的量 | 当前结论 |
| --- | --- | --- |
| 能否把这段历史对应的方程算完 | 固定 $T$，令 $L\to\infty$ | 正对角三角矩阵给出精确步长充要条件 |
| 历史变长后需要多少层 | 固定系统与目标，联动 $T,L$ | 已有周期例；非周期 Haar–Bessel 路线有具体粗界证明链，待逐项验收 |
| 浮点计算是否足够准 | 固定实现，再联动 $T,L,p$ | 四项误差账已建立；统一先验幂界或 Kreiss 界仍需证明 |
| 更多数据能否恢复规律 | 增加 $N$，分析 $W_N$ | 属于第 6 章 L2–L4，不由前缀求解定理自动给出 |


### 固定前缀求解：已有结果的合并定理

令 $\mathsf A$ 为 $T\times T$ 下三角矩阵，$\mathsf A_{tt}>0$，$\eta$ 为实常数。则因果方程 $\mathsf A V^*=\mathsf A_<Y$ 有唯一解；对任意初值，迭代收敛到它当且仅当

$$
0<\eta<\frac{2}{\max_t\mathsf A_{tt}}.
$$

证明：误差每层乘 $I-\eta\mathsf A$，收敛对所有初值成立等价于其谱半径小于 1；三角矩阵的特征值是对角元。这是固定 $T$ 的结论。

source、$\eta=1$ 时单位对角使 $I-\mathsf A$ 严格下三角，任意初值至迟 $T$ 层终止；零初值因 $V_1^*=0$ 至迟 $T-1$ 层终止。$T=1$ 时零初值已经是固定点。正行缩放同步作用于方程两侧，固定点不变。带符号核若要使用行归一化，另需行和为正；零自核须按既定跳过规则处理，不纳入上述正对角假设。

幂零不排除中间矩阵幂很大。A5 的二项式瞬态例保留，说明“最后会结束”与“中间算得稳定”是独立事项。


### 非周期 Haar–Bessel 路线：保留已有结构，逐项核对常数

以下限于固定逆温度 $\beta>0$、步长 $\eta=1$、零初值 $V^{(0)}=0$ 的 matched row(source) 指数核迭代。本段以不含温度的基准度量 $G_0$ 白化，$w^{(0)}=G_0^{1/2}z$ 的各模式振幅记为 $s_j$；实际核度量为 $G=\beta G_0$，目标范数采用该实际 $G$。在守恒轨道的真实闭包上作 Haar 平均。若有效频率形成非共振 $r$ 维环面，基准白化内积为 $\sum_{j=1}^r s_j^2\cos(\vartheta_j-\varphi_j)$，则归一化核卷积的物理基频特征值为

$$
\lambda_j=\frac{I_1(\beta s_j^2)}{I_0(\beta s_j^2)},\qquad
q_j=1-\lambda_j\in(0,1).
$$

这里 $I_k$ 是第一类修正 Bessel 函数，$s_j>0$。若存在共振或 $\pm1$ 模态，先约化到实际轨道闭包，不能直接使用独立全环面乘积公式。

本节用 $r_T^{(L)}=y_T-v_T^{(L)}$ 表示有限层物理预测残差；它与前文求解误差 $e^{(L)}=V^{(L)}-V^*$ 是不同对象。待验收命题的形式为

$$
r_T^{(L)}=\sum_j q_j^L y_T^{(j)}+R_{T,L},\qquad
\|R_{T,L}\|\le C\frac{C_{\rm eff}^{L}-1}{\sqrt T}.
$$

这里 $C<\infty$、$C_{\rm eff}>1$ 仅依赖固定系统、核参数和目标，不依赖 $T,L$；这种常数独立性属于待验收内容。

Gemini 已给出可检查的三步路线：丢番图条件下解析上同调方程产生 $O(1/t)$ 的强迫项；严格过去删去当前自项，也只加入相同量级；在 $\sup_{t\le T}\sqrt t\,|R_t|$ 加权范数中传播，得到显式几何和。后一份审查所说“联合界没有桥梁”过重。当前需要把强迫常数、分母下界、起始位置和 $L$ 依赖逐行核定。

如果上述界完成验收，令 $M_y=\sum_j\sup_{t\ge1}\|y_t^{(j)}\|<\infty$、$q_{\max}=\max_jq_j<1$。先选 $L$ 使 $q_{\max}^L M_y\le\varepsilon/2$，再要求

$$
T\ge\left[\frac{2C(C_{\rm eff}^{L}-1)}{\varepsilon}\right]^2.
$$

这才是固定系统参数下的“对数层数配合足够长前缀”。不承诺任意短前缀都达到该精度。$y_T^{(j)}$ 随位置旋转，固定 $L$ 的渐近式也不表示误差向量收敛到一个常向量。

### 精度任务单独验收（第二阶段，当前延期）

令 $\mathsf M_T=I-\eta\mathsf A_T$，$\delta^{(\ell)}$ 是指定实现的局部缺陷。在两种计算采用相同精确初值时，舍入传播需检查

$$
\|\widehat V^{(L)}-V^{(L)}\|
\le\sum_{\ell=0}^{L-1}\|\mathsf M_T^{L-1-\ell}\|\,\|\delta^{(\ell)}\|.
$$

局部缺陷还可能随中间量增长，不能先当作长度无关常数。Kreiss 一致界是改进稳定性估计的候选工具；有限几个矩阵的实测常数只用于诊断。直接层迭代、严格过去覆写与三角前代分别建模，不把某条路径的最坏瞬态写成所有 source 实现的精度下界。

## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| 有限深度 | §5.5–5.9、§5.11 | 固定前缀充要条件、source 终止、周期证书；Haar–Bessel 候选链 | WP5：明确算法和轨道闭包，完成联合 $T,L$ 粗界 |
| 有限精度 | §5.3、§5.7、§5.9、§5.11 | 四项误差账、指定 CPU 路径、小前缀严格证书 | 第二阶段 WP8：实现特定局部缺陷和足够精度；统一 Kreiss 界单列 |
| 训练后模型 | §5.8、§5.10 | 双头实现、Tied 有限步偏离、普通模型四格分析 | 应用实验已结束；保留功能结论与失配边界 |

具体产出与完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

# 06｜预测与算子恢复

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd?pvs=204)。原编号保留。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · 上一章：[05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) · 后续：[07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a) · 完整实例：[专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)

从前缀读出正确的下一状态，只检验了一个查询。把同一前缀对应的在线算子冻结，再改变查询方向，才能区分轨迹预测、可见空间恢复和完整参数恢复。本章沿二阶 CKD 的 source 固定点建立这三者与恢复率的关系。


## 6.1 从一次预测写出整个算子的误差

给定二阶轨迹，$z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$。用特征 $\phi_t=\phi(z_t)\in\mathcal H$ 表示输入，设 $\kappa_t=\|\phi_t\|^2>0$。设 $N$ 表示已经观察标签并完成的更新次数。全章采用无噪 source 固定点的在线表示，在线增益 $\omega_t=1$，从 $W_0=0$ 开始，并选定一个精确实现所有标签的 Hilbert–Schmidt 算子 $W_g:\mathcal H\to\mathbb R^d$，即 $y_t=W_g\phi_t$。在**看到标签前**作预测 $v_t^*=W_{t-1}\phi_t$，看到标签后把这次残差加回算子：

$$
r_t=y_t-v_t^*=E_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{r_t}{\kappa_t}\phi_t^*,\qquad E_t=W_g-W_t .
$$

设 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$。代入上一式有 $E_t=E_{t-1}P_t$。这个投影把 $E_t\phi_t$ 精确清零，其他方向的误差随方向夹角而改变。对每个输出坐标用一次勾股定理，再对时间求和，就得到

$$
\sum_{t=1}^{N}\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2 .
$$

**预测结论。** 若 $\sup_t\kappa_t<\infty$，则左边控制一个收敛的非负平方和，因而 $r_t\to0$。**恢复结论要另证。** 右边只使 $\|E_N\|_{\rm HS}^2$ 单调趋于某个 $\Delta\ge0$；指定算子恢复恰好要求 $\Delta=0$。用更新后的 $W_t\phi_t=y_t$ 作预测成绩会把每步投影自带的零误差误记成预测能力。固定点及预算的完整推导分别见 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3)、[03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d)。

令 $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$\Pi_S$ 为其正交投影。下表的 L1–L4 是对同一个已指定特征与目标提出的四个问题。Transformer 的计算深度 $L$ 另由第 5 章控制。

| 层级 | 冻结或比较的量 | 目前可以得到什么 | 条件与边界 |
| --- | --- | --- | --- |
| L1 轨迹预测 | 更新前的 $r_t=y_t-W_{t-1}\phi_t$ | 已建立 source 预算；M1、M2、R1 及训练评测已有轨迹预测结果 | 这里的无噪全时域表示与自核上界给出 $r_t\to0$ |
| L2 可见空间恢复 | $\lVert(W_N-W_g)\Pi_S\rVert_{\rm HS}$ | 周期收缩、目标相关判据、守恒指数可见极限已核验；共同尺度线性族有首窗驱动的逐系统几何率 | 训练网络有限探针测量的是功能响应，尚未给出同一特征算子的完整恢复 |
| L3 指定完整 $W_g$ 恢复 | $\lVert W_N-W_g\rVert_{\rm HS}$ | §6.3–6.5 把静态不可见误差与有序更新留下的误差分开；R1 有动态失败实例 | 在 L2 成立时还须 $W_g\Pi_{S^\perp}=0$；物理参数唯一性要按特征及结构单独判定 |
| L4 完整算子的定量恢复率 | 随新标签数 $N$ 变化的完整 HS 误差上界（本节单遍 $M=N$） | 完整有限维目标覆盖时有窗口几何率；共同尺度线性族的首窗量给出可计算的逐系统常数 | 族统一率还需统一最弱方向覆盖；一般非周期指数目标的定量率仍开放 |

对无结构线性 AR(2)，取 $\phi_t=z_t$，$W_g=B=[A_1\ A_2]$。无噪数据张满 $\mathbb R^{2d}$ 便唯一确定 $B$，而指定的单遍更新能否到达它取决于投影次序。在 RKHS 内，无结构先验的轨迹标签只唯一确定 $W_g$ 在 $S$ 上的限制。形式化构造的 $W_N$ 也不能直接从训练所得的网络参数 $\theta$ 读出。

```mermaid
flowchart TD
A["在当前特征上预测"] --> B["新标签到来前的残差"]
    B --> C["预算控制逐步残差的平方和"]
    C -->|"自核有界"| D["未来一步误差趋零"]
    B --> E["沿当前方向更新算子"]
    E --> F["I02 冻结算子并测试其他方向"]
    F --> G["仍有误差：Fig12"]
    F --> H["覆盖足够：可在指定空间恢复"]
```

## 6.2 Fig12 的反例怎样同时做到预测准确、参数恢复失败

用**无噪标量 AR(2)、线性特征 ****$\phi_t=z_t$**** 和零初始化的单遍 source 更新**。取 $(x_0,x_1)=(3/10,1)$，令 $x_{t+1}=(6/5)x_t-(1/5)x_{t-1}$，线性特征下指定表示等于物理参数行 $W_g=B=(6/5,-1/5)$。这个选择有两个作用。其一，前两个输入已经线性无关，所以两个无噪方程可唯一解出参数。其二，轨迹有闭式 $x_t=47/40-(7/8)5^{-t}$，以后进入的 $z_t$ 越来越接近 $(1,1)$ 方向。继续采样会不断检验两个系数的和，对两者之差的检验却越来越弱。

具体地，令 $v=(1,1)^\top/\sqrt2$、$w=(1,-1)^\top/\sqrt2$，以 $\vartheta_t$ 记 $z_t$ 相对 $v$ 的角度。每更新一次，二维误差行沿 $z_t$ 的法向；再更新一次，误差长度乘以 $\cos(\vartheta_{t+1}-\vartheta_t)$。闭式轨迹使转角平方可和，每一项余弦都严格为正，故首步残留非零，后续余弦乘积也严格为正。若首步已恢复目标，或前缀内出现正交的相邻方向，这一正下界便不成立。对本例有

$$
r_t\longrightarrow0,\qquad
E_t=W_g-W_t\longrightarrow\lambda w^\top,\qquad \lambda>0.
$$

$\|z_t\|$ 有界，故第一式也直接来自第 6.1 节。两式合起来排除了一个常见推论：即使无噪、模型完全正确、前两输入已满秩，新位置的预测趋准也不足以保证这个单遍算法恢复系数。这个实例针对具体算法、初值和轨迹；在同一批数据上联立求解可以恢复 $W_g$。这里的 Fig12 是项目的恢复诊断，原论文中研究 raw 归一化失败的 Fig.1 是另一条轨迹。

如果冻结大前缀上的 $W_N$ 重新预测早期输入，$E_Nz_1\to\lambda w^\top z_1=7\lambda/(10\sqrt2)>0$。继续在轨迹尾部测试和重测早期输入，使用同一组系数也会给出不同结果。闭式计算和数值检验见下方推导及 [07｜实验结果与证据](https://app.notion.com/p/425b41f6f15281639809e00c4b25268a)。


### REC-01｜闭式、边界与满秩

令 $c=47/40,b=7/8,\rho=1/5$。$x_t=c-b\rho^t$ 满足

$$
x_0=c-b=3/10,\qquad x_1=c-b/5=1.
$$

并且

$$
(1+\rho)(c-b\rho^t)-\rho(c-b\rho^{t-1})
=c-b\rho^{t+1},
$$

所以它满足所给递推，初值唯一性给出闭式。由 $0<\rho<1$，$x_t$ 严格递增，且

$$
0<3/10\le x_t<c,\qquad
x_t-x_{t-1}=\frac7{10}5^{-(t-1)}.
$$

于是 $\kappa_t=x_t^2+x_{t-1}^2$ 严格递增，首值 $1+9/100=109/100$，上界为 $2c^2=2209/800$。精确可实现性是递推本身：

$$
W_gz_t=(6/5)x_t-(1/5)x_{t-1}=x_{t+1}=y_t.
$$

最后，

$$
z_1=(1,3/10)^\top,\qquad z_2=(57/50,1)^\top,
$$

$$
\det[z_1\ z_2]
=1-\frac3{10}\frac{57}{50}=\frac{329}{500}\ne0.
$$

若两个参数行在这两点上给相同标签，其差乘这个可逆矩阵为零，因此参数行相同。这给出无噪线性模型中的批处理可辨识性。


### REC-02｜转角、投影乘积与正极限

记 $n_t=\|z_t\|$、$\nu_t=z_t/n_t=k_tv+s_tw$、$k_t=\cos\vartheta_t$、$s_t=\sin\vartheta_t$，并设 $\alpha_t=z_t^\top v$、$\beta_t=z_t^\top w$、$\delta_t=\vartheta_{t+1}-\vartheta_t$。由轨迹闭式，

$$
\alpha_t=\frac{x_t+x_{t-1}}{\sqrt2},\qquad
\beta_t=\frac{x_t-x_{t-1}}{\sqrt2}
=\frac7{10\sqrt2}5^{-(t-1)}.
$$

$\alpha_t$ 严格增大而 $\beta_t$ 严格减小，所以 $\vartheta_t=\arctan(\beta_t/\alpha_t)$ 严格递减到0。又

$$
0<\vartheta_t\le\tan\vartheta_t
=\frac{\beta_t}{\alpha_t}
\le\frac7{13}5^{-(t-1)}.
$$

因此

$$
\lvert\delta_t\rvert<\vartheta_t,\qquad
\sum_{t\ge1}\delta_t^2
\le\frac{49}{169}\sum_{t\ge1}25^{-(t-1)}
=\frac{1225}{4056}<\infty.
$$

每次更新后 $E_t\nu_t=0$。在二维，令 $\xi_t$ 为 $\nu_t$ 的一个单位法向，则 $P_t=\xi_t\xi_t^\top$；$E_t$ 是沿 $\xi_t^\top$ 的行向量。把它再右投影到 $\nu_{t+1}^\perp$，长度恰乘

$$
\lvert \xi_t^\top\xi_{t+1}\rvert
=\lvert \nu_t^\top \nu_{t+1}\rvert
=\cos\delta_t.
$$

最后一式为正，因为 $\lvert\delta_t\rvert<\pi/4$。归纳得到有限乘积式。首步的精确值在 REC-03 计算，为 $\lVert E_1\rVert_2=28\sqrt{109}/545$。

为证明无穷乘积严格正，令 $a_t=1-\cos\delta_t$。有

$$
0\le a_t\le\delta_t^2/2,\qquad
a_t<1-\frac{\sqrt2}{2}<\frac12.
$$

故 $\sum_ta_t<\infty$。在 $0\le a\le1/2$ 上，$-\log(1-a)\le2a$，所以 $\sum_t-\log(\cos\delta_t)<\infty$。部分乘积单调不增且被正数

$$
\exp\!\left(-2\sum_ta_t\right)
$$

从下方控制，故极限存在且严格正。证明完毕。

乘积中的余弦可直接由数据计算：

$$
\cos\delta_t
=\frac{z_{t+1}^\top z_t}{\sqrt{\kappa_{t+1}\kappa_t}}
=\frac{x_{t+1}x_t+x_tx_{t-1}}
{\sqrt{\kappa_{t+1}\kappa_t}}.
$$

这给出可直接由轨迹计算的精确乘积表示。


### REC-03｜首步、正下界、单调性与夹逼

令 $a_t=E_tv$、$b_t=E_tw$，故 $E_t=a_tv^\top+b_tw^\top$。使用上一展开项中的 $k_t,s_t,n_t$。由 $E_t=E_{t-1}P_t$，

$$
\begin{aligned}
a_t&=s_t^2a_{t-1}-k_ts_tb_{t-1},\\
b_t&=k_t^2b_{t-1}-k_ts_ta_{t-1}.
\end{aligned}
$$

初值为 $a_0=1/\sqrt2$、$b_0=7/(5\sqrt2)$；首方向满足

$$
k_1^2=169/218,\quad k_1s_1=91/218,\quad s_1^2=49/218.
$$

逐项代入得到

$$
a_1=-\frac{196}{545\sqrt2},\qquad
b_1=\frac{364}{545\sqrt2},\qquad
\lVert E_1\rVert_2=\frac{28\sqrt{109}}{545}.
$$

下面证明该下界对后续 $b_t$ 持续成立。记 $\rho=1/5$。由 $\beta_t=\rho\beta_{t-1}$、$n_t$ 严格递增，

$$
\frac{s_t}{s_{t-1}}=\rho\frac{n_{t-1}}{n_t}<\rho,
\qquad k_t\ge k_1.
$$

下面归纳证明

$$
a_t<0,\qquad b_t\ge b_1,\qquad
\lvert a_t\rvert\ge k_ts_tb_1.
$$

首步前两条已由精确值得到，第三条等价于

$$
k_1s_1(b_0-b_1)\ge s_1^2a_0.
$$

代入 $b_0-b_1=399/(545\sqrt2)$，只需 $91\cdot399/545\ge49$，成立。假设三个结论对 $t-1$ 成立，则递推式使 $a_t$ 的两项都为负，并给出 $\lvert a_t\rvert\ge k_ts_tb_1$。同时

$$
\begin{aligned}
b_t-b_1
&\ge k_t^2b_1+k_ts_tk_{t-1}s_{t-1}b_1-b_1\\
&=s_tb_1(k_tk_{t-1}s_{t-1}-s_t)\\
&\ge s_ts_{t-1}b_1(k_1^2-\rho)>0,
\end{aligned}
$$

因为 $k_1^2=169/218>1/5$。归纳完成，从而得到全程严格正的下界。

为得到 $b_t$ 严格递增，使用

$$
b_{t+1}-b_t
=-s_{t+1}^2b_t+k_{t+1}s_{t+1}\lvert a_t\rvert
\ge s_{t+1}s_t(k_1^2b_1-\rho b_t).
$$

投影能量非增给出 $b_t\le\lVert E_t\rVert_2\le\lVert E_0\rVert_2=\sqrt{37}/5$。而精确常数满足

$$
(k_1^2b_1)^2=\frac{473027282}{3528954025}
>\frac{37}{625}
=(\rho\lVert E_0\rVert_2)^2.
$$

故上式严格为正。$b_t$ 递增且有界，因此有极限。

再由坐标递推和 Cauchy–Schwarz，

$$
\lvert a_t\rvert
\le s_t\lVert E_{t-1}\rVert_2
\le\frac{7\sqrt{37}}{65}\,5^{-(t-1)}.
$$

所以 $a_t\to0$。结合 $\lVert E_t\rVert_2^2=a_t^2+b_t^2$，得 $b_t\to\lambda$，且行向量极限是 $\lambda w^\top$。

最后，

$$
\lVert E_t\rVert_2-b_t
=\frac{a_t^2}{\lVert E_t\rVert_2+b_t}
\le\frac{a_t^2}{2b_1}
\le11.4\,25^{-t}.
$$

其中最后一个常数来自

$$
\frac{25}{2b_1}\left(\frac{7\sqrt{37}}{65}\right)^2<11.4.
$$

因为 $b_t\uparrow\lambda$、$\lVert E_t\rVert_2\downarrow\lambda$，上述两数是可计算的上下夹逼。以精确有理坐标计算到 $t=60$，区间宽度至多 $11.4\,25^{-60}$。

高精度证书给出 $\lambda=0.487148824464937867947365430250639933\ldots$。其无穷乘积与上下夹逼确定正极限，有限位小数为计算结果。


$364/(545\sqrt2)$ 是 $b_t=|E_tw|$ 的可达到下界，在首步取等；作为 $\lVert E_t\rVert_2$ 的界，它是非锐的。误差范数的下确界为 $\lambda$，每个有限 $t$ 都大于 $\lambda$。极限 $\lambda w^\top$ 保持 $1\times2$ 行向量的维度。

轨迹的闭式确定了转角，余弦乘积确定正极限，误差坐标给出夹逼。下面的实测量化了换一个查询或改变更新次序带来的差别。[R01 B｜算子恢复反例](https://app.notion.com/p/425b41f6f15281559938c0c70b8d4574) · [R04 T1C｜算子误差与固定深度](https://app.notion.com/p/425b41f6f1528139a163e2e894713cce) · [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567)

**R1 的预测、冻结系数和重放。** 20 个标量参数点均有根 $1$ 与 $\rho$。揭晓 399 个标签后，最大的自然下一步绝对误差为 $4.78\times10^{-11}$，冻结系数的谱误差为 0.121461–2.010443，同历史 OLS 的最大系数误差为 $5.99\times10^{-13}$。对上述锚点，保持同一快照再更新 32 次：早期两方向交替后误差为 0.022693，早期两方向分块后为 0.390121，末期两方向交替后仍约为 0.487149。早期两种次序用到相同样本多重集、相同更新数及相同最后方向；早期与末期的对照还改变了方向本身。这里随时间消失的是次模态，状态趋于非零常数。[R1 恢复与重放结果](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/runs/route_a/m1r1_full/RESULTS.md)

## 6.3 重复访问一组输入，单遍算法会恢复哪个算子

令 $\mathcal P_N=P_1\cdots P_N$ 表示按时间右乘的投影积，故 $E_N=W_g\mathcal P_N$。若从第一步起，每 $P$ 步重复同一组特征，轨道空间为有限维 $S=\operatorname{span}\{\phi_1,\ldots,\phi_P\}$。一个周期的乘积 $\mathcal P_{\rm cyc}=P_1\cdots P_P$ 在 $S^\perp$ 上为恒等。在 $S$ 上，能穿过每次投影而完全不损失长度的向量必须同时垂直所有 $\phi_j$，只能是零。有限维紧性给出 $\rho=\|\mathcal P_{\rm cyc}|_S\|_{\rm op}<1$。时间走过 $k$ 个整周期，可见空间中的误差至多保留比例 $\rho^k$。因此

$$
\|\mathcal P_N-\Pi_{S^\perp}\|_{\rm op}\le\rho^{\lfloor N/P\rfloor},\qquad
W_N\longrightarrow W_g\Pi_S,\qquad
\Delta=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2.
$$

$W_g\Pi_S$ 是与全部标签相容的最小 HS 范数延拓。理由是任何其他相容算子与它在 $S$ 上相同，额外的 $S^\perp$ 部分只会增加平方范数。**恢复指定的完整 ****$W_g$** 当且仅当 $W_g\Pi_{S^\perp}=0$，等价于 $\operatorname{ran}(W_g^*)\subseteq S$。这取决于目标用到哪些特征方向。即使输入的物理坐标已满秩，换成指数核特征后也要重新确定 $S$。若在前 $n$ 步后才进入周期，用尾部张成空间 $S_{\rm tail}$ 和相应起始误差，得 $E_N\to E_n\Pi_{S_{\rm tail}^\perp}$。


### REC-04｜周期收缩与投影顺序

每个 $P_t$ 在 $S^\perp$ 上为恒等，并保持 $S$ 不变。因此 $\mathcal P_{\rm cyc}$ 在 $S^\perp$ 上为恒等，在 $S$ 上为压缩。

为证明 $S$ 上严格压缩，先看反向乘积

$$
D=P_PP_{P-1}\cdots P_1=\mathcal P_{\rm cyc}^*.
$$

若某个单位 $v\in S$ 满足 $\lVert Dv\rVert=1$，令 $h_0=v$、$h_j=P_jh_{j-1}$。因为每一步都是正交投影，

$$
1=\lVert h_P\rVert\le\lVert h_{P-1}\rVert\le\cdots\le\lVert h_0\rVert=1,
$$

所以每一步都取等。投影的等号条件是

$$
\lVert P_jh\rVert=\lVert h\rVert
\quad\Longleftrightarrow\quad
h\perp\nu_j.
$$

故先有 $h_1=h_0$、$v\perp\nu_1$；再逐步得到 $h_j=v$ 且 $v\perp\nu_j$ 对每个 $j$ 成立。于是 $v\in S\cap S^\perp=\{0\}$，与单位长度矛盾。

由于 $S$ 有限维，单位球紧，算子范数可以取到，因此 $\lVert D|_S\rVert<1$。$\mathcal P_{\rm cyc}$ 与 $D$ 在 $S$ 上互为伴随，故范数相同，得到 $\rho<1$。这也将列向量的逐步左乘与 $\mathcal P_N$ 的时间乘序对应起来。

写 $N=kP+r$，$0\le r<P$。由从头周期性，

$$
\mathcal P_N=\mathcal P_{\rm cyc}^{k}P_1\cdots P_r.
$$

在 $S^\perp$ 上它就是恒等；在 $S$ 上的范数不超过 $\rho^k$。相对于正交分解 $\mathcal H=S\oplus S^\perp$，这正是所述算子范数界。

最后，

$$
\lVert W_g\mathcal P_N-W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}
\le\lVert W_g\rVert_{\mathrm{HS}}
\lVert \mathcal P_N-\Pi_{S^\perp}\rVert_{\mathrm{op}}
\longrightarrow0.
$$

因为 $W_N=W_g-W_g\mathcal P_N$，得到 $W_N\to W_g\Pi_S$。证明完毕。


### REC-05｜恢复判据、目标值域与缺口下界

缺口公式来自 REC-04 的 HS 收敛与范数连续性。该范数为零，当且仅当 $W_g\Pi_{S^\perp}=0$，亦即 $S^\perp\subseteq\ker W_g$。又

$$
(\ker W_g)^\perp=\overline{\operatorname{ran}(W_g^*)}.
$$

这里的输出有限维，$W_g^*$ 的值域有限维且闭。对上述包含关系取正交补，即得到 $\operatorname{ran}(W_g^*)\subseteq S$。

对于 [04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) 的表示 $W_g=BR_\tau^{-1}\pi_1$，令 $\iota_1$ 为一次块的嵌入，并定义

$$
M=R_\tau^{-1}B^\top BR_\tau^{-1},
\qquad
C_S=\pi_1\Pi_S\iota_1.
$$

二者均为 $2d\times2d$ 矩阵，$M\succeq0$，$0\preceq C_S\preceq I_{2d}$。由有限秩循环迹，

$$
\begin{aligned}
\Delta
&=\operatorname{tr}(\Pi_{S^\perp}W_g^*W_g\Pi_{S^\perp})\\
&=\operatorname{tr}(M\,\pi_1\Pi_{S^\perp}\iota_1)\\
&=\operatorname{tr}\big(M(I_{2d}-C_S)\big).
\end{aligned}
$$

设 $c_S=\lVert \Pi_S|_{H_1}\rVert_{\mathrm{op}}$，则 $c_S^2=\lambda_{\max}(C_S)$，从而

$$
\Delta\ge(1-c_S^2)\operatorname{tr}M
=(1-c_S^2)\lVert W_g\rVert_{\mathrm{HS}}^2.
$$

由于 $H_1$ 有限维，$c_S$ 在其单位球上取到。因此 $c_S=1$ 当且仅当存在单位 $w\in H_1$ 使 $\lVert \Pi_S w\rVert=1$，而正交投影取等当且仅当 $w\in S$。故

$$
c_S<1\quad\Longleftrightarrow\quad S\cap H_1=\{0\}.
$$

这给出本节极限条件下的空间分离与定量缺口。


### 完整说明：恢复所需的值域与一次块的区别

$B:\mathbb R^{2d}\to\mathbb R^d$ 行满秩 $d$，核有 $d$ 维；因此 $M$ 是秩 $d$ 的 $2d\times2d$ 半正定矩阵。

恢复判据考察 $d$ 维的 $\operatorname{ran}(W_g^*)$ 与 $S$ 的包含关系。在抽象有限维例子 $\mathcal H=H_1=\mathbb R^2$、$W_g=(1,0)$、$S=\operatorname{span}\{e_1\}$ 中，

$$
W_g(I-\Pi_S)=0,\qquad
\operatorname{ran}(W_g^*)\subseteq S,\qquad
H_1\not\subseteq S.
$$

这个例子说明目标所用的值域已经被观察到，即使整个一次块尚未包含在 $S$ 中，仍可恢复该目标。


## 6.4 指数核为何保留轨迹以外的表示误差

共享度量 $G=R^2\succ0$，$R=G^{1/2}$，令 $K(z,q)=\exp(z^\top Gq)$。在对称 Fock 空间，特征各块按次数正交，$\phi(z)=\bigoplus_{m\ge0}(Rz)^{\otimes m}/\sqrt{m!}$。线性动力学只需要一次块 $H_1$，物理系数 $b$ 对应一次块向量 $R^{-1}b$。对第四章的族，$W_g=BR^{-1}\pi_1$ 把一次块投影 $\pi_1$ 转回物理坐标，再应用 $B=[\tau(Q-I_d)\ \ Q]$。同一轨迹的观测却是包含所有次数的完整向量 $\phi(z_t)$。

REC-06 在对称 Fock 表示中给出两种分离机制。对**有限个点**，其特征线性组合对应有限指数和，在整个输入空间上无法等于非零一次函数。对**同一非零能量壳上的点**，取 $q(z)=z^\top Gz-s^2$，其中 $s^2=z_1^\top Gz_1>0$。给定非零一次函数 $\ell_b(z)=b^\top z$，多项式 $q\ell_b$ 在所有轨迹点取零，它的表示向量属于 $S^\perp$；它与 $\ell_b$ 的内积却等于 $q(0)b^\top G^{-1}b\ne0$。所以两种情形均有 $S\cap H_1=\{0\}$。第二种证明同样适用于沿轨迹消失且 $q(0)\ne0$、次数至多为二的多项式；零能量轨迹单独给出 $S=\operatorname{span}\{\phi(0)\}$。

这里指定的非零线性目标表示满足 $\operatorname{ran}(W_g^*)\subseteq H_1$。令 $c_S=\|\Pi_S|_{H_1}\|_{\rm op}$，则 $H_1$ 有限维与分离条件给出 $c_S<1$。至少有 $(1-c_S^2)\|W_g\|_{\rm HS}^2$ 的误差能量落在 $S^\perp$，任何从零开始、仅沿这条轨迹更新的 source 迭代都无法消去它。严格正定指数核下，有限周期的 $P$ 个相异点给出 $\dim S=P$。周期轨迹还可算出实际总缺口；一般非周期轨迹可能在 $S$ 内另有剩余量。本节各内积均采用对称 Fock 空间中的欧氏 $R$ 坐标。[R04 理论与勘误](https://github.com/AlexenderSokolov/CKD_paper/tree/02698c446bd0357e2626da279e547ed02c96d21f/research_materials/archive/round-04/T1B)


### 完整核心论证：有限指数和不能表示非零线性函数

设 $v\in S\cap H_1$，写 $v=\sum_{i=1}^{P}c_i\phi(z_i)$。作为函数，

$$
\langle v,\phi(q)\rangle
=\sum_{i=1}^{P}c_i e^{z_i^\top Gq}
=b^\top q
$$

对所有 $q$ 成立，其中 $b$ 对应一次块中的线性函数。

选择方向 $h$，使所有非零 $Gz_i$ 在 $h$ 上的投影非零且两两不同；排除有限个超平面即可做到。沿 $q=sh$，得到有限指数和等于一次多项式。对 $s$ 求两次导数：

$$
\sum_i c_i\lambda_i^2e^{\lambda_is}=0,
\qquad \lambda_i=z_i^\top Gh.
$$

不同指数的函数线性无关：在 $s=0$ 连续求导，可得到 Vandermonde 线性系统。因此所有 $\lambda_i\ne0$ 的 $c_i$ 为零。若点集中包含原点，剩下的至多是一个常数项。回到原来的多维函数恒等式，常数函数等于 $b^\top q$ 对所有 $q$ 成立，只能 $b=0$ 且该常数为零。故 $v=0$。

重复点先合并；原点对应常数项。证明使用点积指数核的函数结构，在线性核中全部特征本身位于一次块。


### REC-06｜在欧氏 R 坐标中构造正交多项式

任取非零 $b\in\mathbb R^{2d}$，考察一次函数 $\ell_b(z)=b^\top z$。构造

$$
f(z)=q(z)\ell_b(z).
$$

它是次数不超过3的多项式，因而在此指数 RKHS 中有有限个非零齐次特征块。又因 $q(z_t)=0$，

$$
f(z_t)=0\quad\text{对每个 }t,
$$

所以 f 的表示向量与全部 $\phi(z_t)$ 正交，属于 $S^\perp$。

展开 q 在原点的齐次部分。f 的一次项恰为

$$
q(0)b^\top z.
$$

在欧氏 $R$ 坐标中，$\ell_b$ 的一次块为 $R^{-1}b$，f 的一次块为 $q(0)R^{-1}b$。不同齐次块正交，因此

$$
\langle\ell_b,f\rangle_{\mathcal H}
=q(0)\lVert R^{-1}b\rVert^2
=q(0)b^\top G^{-1}b\ne0.
$$

若 $\ell_b$ 的表示向量属于 $S$，它与 $f\in S^\perp$ 的内积必须为零，矛盾。因此没有任何非零一次块属于 $S$，即 $S\cap H_1=\{0\}$。


## 6.5 非周期访问时，怎样把不可见和未学完的部分拆开

每个 $P_t$ 都保持 $S$ 不变，在 $S^\perp$ 上恒等。因为 $E_N=W_g\mathcal P_N$ 且 $\mathcal P_N\Pi_{S^\perp}=\Pi_{S^\perp}$，对定义域的正交分解直接得到每个有限前缀都成立的等式：

$$
\|E_N\|_{\rm HS}^2=\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\text{轨迹无法辨识的延拓}}
+\underbrace{\|W_g\mathcal P_N\Pi_S\|_{\rm HS}^2}_{\text{轨迹空间内仍未消去的误差}} .
$$

**第一个量固定，第二个量由访问顺序决定。** 满秩 Fig12 例子的第一项为零，第二项趋于 $\lambda^2>0$。因此仅凭特征闭张成就可以确定静态下界，求总缺口还要研究在 $S$ 内的有序投影积。

```mermaid
flowchart TD
A["指定算子的平方误差"] --> B["在观测空间的正交补上"]
    A --> C["在观测空间 S 内"]
    B --> D["保持初始误差，定义静态下界"]
    C --> E["完整周期反复访问"]
    C --> F["一般非周期访问"]
    E --> G["可见部分耗尽"]
    F -->|"检验目标值域上的伴随乘积"| G
    F -->|"慢转等反例"| H["可见部分还能留下误差"]
    D --> I["与可见部分相加得到总缺口"]
    G --> I
    H --> I
```


### REC-07｜静态下界取等的充要条件

假设 $\mathcal H$ 为实 Hilbert 空间，输出为 $\mathbb R^d$，$\kappa_t>0$，无噪且 $W_g$ 精确实现标签，$W_0=0$，并使用 source 固定点的单位正交投影更新。$S$ 是全部访问特征的闭张成。令 $(e_j)_{j=1}^d$ 为输出正交基。由于 $\mathcal P_N$ 和 $\mathcal P_N^*$ 在 $S^\perp$ 上恒等并保持 $S$，对 $h=W_g^*e_j$ 有

$$
\mathcal P_N^*h=\Pi_{S^\perp}h+\mathcal P_N^*\Pi_S h,\qquad
\Pi_{S^\perp}h\perp \mathcal P_N^*\Pi_S h .
$$

取平方范数，再对 $j$ 求和。由 $\|W_g\mathcal P_N\|_{\rm HS}^2=\sum_j\|\mathcal P_N^*W_g^*e_j\|^2$ 得

$$
\|E_N\|_{\rm HS}^2-\|W_g\Pi_{S^\perp}\|_{\rm HS}^2
=\sum_{j=1}^{d}\|(\mathcal P_N^*-\Pi_{S^\perp})W_g^*e_j\|^2.
$$

左边有极限。等于零的极限恰好意味着右边每个非负项趋于零，有限线性组合遂给出 $\mathcal P_N^*h\to \Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 成立。反之，若对该值域有此强收敛，有限和趋于零。故**静态下界取等，当且仅当伴随投影积在指定目标的伴随值域上如此收敛**。这里利用了固定的正交分量，可直接推出向量范数收敛。给一条具体非周期轨迹，仍需检验这个条件才能算总缺口。


**守恒轨道上的可见极限。** 固定 $Q$、$|\tau|<1$、无阻尼 $a=1$ 与非零初态，取 $G_\tau$ 的点积指数核、有限维输出、$W_0=0$、精确标签与完整 source 投影。白化后 $R C R^{-1}$ 正交；其在各阶对称张量块上的作用诱导酉算子。归一化特征沿同一酉轨道演化，序列平稳，谱测度为纯点测度。Kwapień–Mycielski 的平稳序列有效性定理在该序列的闭张成 $S$ 上给出 $\mathcal P_N^*h\to0$；在 $S^\perp$ 上每步恒等。逐输出行求和，得到 $W_N\to W_g\Pi_S$（HS 范数）。这给出该守恒轨道的 L2 极限；L3 仍要求 $W_g\Pi_{S^\perp}=0$。这条推导沿用正交轨道的一阶证明机制，未给出一般有限历史速率。[Kwapień–Mycielski](https://doi.org/10.4064/sm148-1-7) · [Sander–Peyré，定理 3 与附录 A.6](https://arxiv.org/html/2410.03011v2)

**一般非周期方向。** CE-04 是抽象二维单位方向，张满全平面而每次转角不断减半，有严格正的余弦乘积，故额外缺口有解析证明。CE-03 用一般点列 $z_t=(1,2^{-t})$ 和指数核，目标是一次块的首坐标泛函。这里静态平方缺口 $1-e^{-1}$ 可解析求出；有限截断计算给出的约 $0.7071718$ 是有限阶 Fock 截断加有限步数的尾值。两条点列均未假设来自二阶轨迹的相邻状态拼接。


### 完整反例：可见空间已满时的正误差极限

取 $\mathcal H=\mathbb R^2$、$\kappa_t=1$、

$$
\nu_t=(\cos\vartheta_t,\sin\vartheta_t)^\top,\qquad
\vartheta_1=0,\qquad
\vartheta_{t+1}-\vartheta_t=2^{-(t+1)},
$$

并取 $W_g=e_2^\top,W_0=0,y_t=W_g\nu_t$。$\nu_1,\nu_2$ 线性无关，故 $S=\mathbb R^2$，投影缺口 $\lVert W_g\Pi_{S^\perp}\rVert^2=0$。

首步误差仍为 $e_2^\top$。二维投影乘积给出

$$
\lVert E_N\rVert^2
=\prod_{t=1}^{N-1}\cos^2(2^{-(t+1)})
\longrightarrow
\prod_{j\ge2}\cos^2(2^{-j})>0.
$$

角增量平方可和，按 REC-02 的对数乘积论证，极限严格正。因此，即使 $S$ 已满且静态投影缺口为零，单遍投影仍可留下正误差。这是一般非周期公式需要额外条件的解析反例。


### 完整计算：CE-03 的解析投影与数值协议

考虑一般点列

$$
z_t=(1,2^{-t}),\qquad G=I_2,\qquad K(z,q)=e^{z^\top q},
$$

目标为第一坐标函数 $y_t=1$。这是一般输入点列，目标算子表示第一坐标函数。它采用独立于 AR(2) 相邻状态与共享几何族的输入设定。

令 $g$ 是表示第一坐标函数的一次块单位向量，$z_\infty=(1,0)$。核特征连续，所以 $\phi(z_\infty)\in S$。又

$$
\langle g,\phi(z_t)\rangle=1,\qquad
\left\langle\frac{\phi(z_\infty)}e,\phi(z_t)\right\rangle=1.
$$

故 $g-\phi(z_\infty)/e\in S^\perp$，而 $\phi(z_\infty)/e\in S$。这给出解析投影：

$$
\Pi_S g=\frac{\phi(z_\infty)}e,\qquad
\lVert \Pi_S g\rVert^2=\frac1e,\qquad
\lVert W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}^2=1-\frac1e.
$$

在总阶数 $J_{\rm cut}=10,12,14,16$ 的截断 Fock 特征上各计算 $N=400$ 次单遍更新，报告尾部误差能量约为 $0.7071718$，而 $1-1/e\approx0.6321206$。总缺口尾值是有限截断、有限时间的数值证据；$1-1/e$ 是上述解析投影量。脚本截断特征后仍用完整自核 $\kappa_t=e^{1+4^{-t}}$ 作分母；完整自核与截断特征的平方范数有差异，因此预算两侧采用浮点容差核对；无限维总缺口的确定还需要截断尾项和有限时间误差证书。具体协议见 [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567) 的 CASE-GAP-CE03。

对不可观察方向可以直接核对：对任何 $w\in S^\perp$，每个 $P_t$ 都满足 $P_tw=w$，故

$$
\mathcal P_Nw=\mathcal P_N^*w=w.
$$

同时从零初始化得到的 $W_N$ 在 $S^\perp$ 上恒为零。因此 $S^\perp$ 上的作用保持不变，超过静态投影缺口的部分来自 $S$ 内尚未被算法消除的误差。


## 6.6 持续激励何时给出可量化的恢复速度

现在研究有限维空间 $\mathbb R^r$ 内的单位特征方向 $\nu_t=\phi_t/\|\phi_t\|$。若要应用于某个子空间，应在该空间内构造实际的投影递推，例如它包含全部使用的方向。仅有原始特征在所选坐标上的投影张满，仍需检查其余坐标是否与递推耦合。令 $P_t=I-\nu_t\nu_t^\top$，从 $t$ 起取 $m\ge1$ 次更新（$m$ 为整数），定义窗口 Gram 矩阵（采用和而非平均）及作用在列向量上的有序乘积：

$$
\Gamma_{t,m}=\sum_{s=t}^{t+m-1}\nu_s\nu_s^\top,\qquad
\mathcal R_{t,m}=P_{t+m-1}\cdots P_t,\qquad
E_{t+m-1}=E_{t-1}\mathcal R_{t,m}^\top .
$$

**窗口持续激励（PE-3）** 指存在同一组 $m,\mu>0$，使每个起点都有 $\Gamma_{t,m}\succeq\mu I_r$。它保证任何单位方向在该窗口上都累积到至少 $\mu$ 的平方内积。与之等价的**窗口投影积收缩（PE-5）** 指存在同一组 $m,\gamma$，$0<\gamma\le1$，使每个窗口都满足 $\|\mathcal R_{t,m}\|_2\le1-\gamma$。于是精确投影误差在每个不重叠窗口都至少缩小一次；若 PE-3 成立，则

$$
\|E_N\|_{\rm HS}\le q^{\lfloor N/m\rfloor}\|E_0\|_{\rm HS},\qquad
q=\sqrt{1-\mu/c_m^{\rm aux}}<1,\qquad
c_m^{\rm aux}=\sum_{j=0}^{m-1}(1+\sqrt j)^2\le2m^2.
$$

前向估计比较两种能量：原始向量在窗口全部方向上的平方内积之和，由逐步投影真正损失的能量控制。反向可从窗口投影损失推回 Gram 下界，同一个 $m$ 下可取 $\mu=(2\gamma-\gamma^2)/4$，证明在第 6.8 节。两边都是对所有起点的统一保证，窗口长度 $m$ 相同。$m<r$ 时有限窗口有公共法向，条件必不成立；完整无限维 RKHS 上任何有限窗口也一样。


### REC-08｜由窗口 Gram 下界推出收缩与几何恢复

固定任一窗口，简记 $\Gamma=\Gamma_{t,m}$、$\mathcal R=\mathcal R_{t,m}$，把其方向记作 $\nu_1,\ldots,\nu_m$。对任意单位向量 $v$，令

$$
h_0=v,\quad h_j=P_jh_{j-1},\quad d_j=\nu_j^\top h_{j-1}.
$$

逐步投影给出

$$
h_j=h_{j-1}-d_j\nu_j,\qquad
\lVert h_{j-1}\rVert^2-\lVert h_j\rVert^2=d_j^2.
$$

记

$$
\delta=1-\lVert\mathcal R v\rVert^2=\sum_{j=1}^{m}d_j^2.
$$

于是 $\lvert d_j\rvert\le\sqrt\delta$，且

$$
\lVert v-h_{j-1}\rVert
\le\sum_{i<j}\lvert d_i\rvert
\le\sqrt{j-1}\sqrt\delta.
$$

由 $v^\top \nu_j=d_j+(v-h_{j-1})^\top \nu_j$，

$$
\lvert v^\top \nu_j\rvert
\le(1+\sqrt{j-1})\sqrt\delta.
$$

平方后求和，

$$
v^\top \Gamma v=\sum_{j=1}^{m}(v^\top \nu_j)^2
\le c_m^{\mathrm{aux}}\,\delta.
$$

PE-3 又给 $v^\top \Gamma v\ge\mu$，故 $\delta\ge\mu/c_m^{\mathrm{aux}}$，即

$$
\lVert\mathcal R v\rVert^2\le1-\mu/c_m^{\mathrm{aux}}.
$$

对全部单位向量 $v$ 取上确界，得到 $q$。常数可用初等界核对：

$$
(1+\sqrt j)^2\le2(1+j),
\qquad
c_m^{\mathrm{aux}}\le m(m+1)\le2m^2.
$$

最后把时间分成长度 $m$ 的连续块。对每块，右乘矩阵是相应 $\mathcal R^\top$，范数至多 $q$；余下不足 $m$ 步的投影范数至多1。归纳即得

$$
\lVert E_t\rVert_2\le q^{\lfloor t/m\rfloor}\lVert E_0\rVert_2.
$$

同一范数估计逐输出行适用于有限输出矩阵。结合精确投影误差递推，便得到所述恢复界。证明完毕。


### 完整证明：PE-5 推出窗口 Gram 下界

固定窗口与任意单位向量 $v$，仍用上述 $h_j,d_j$，并记

$$
\epsilon=v^\top \Gamma v=\sum_{j=1}^{m}(v^\top \nu_j)^2.
$$

每个 $\lvert v^\top \nu_j\rvert\le\sqrt\epsilon$。由

$$
h_{j-1}=v-\sum_{i<j}d_i\nu_i,
$$

有

$$
d_j=v^\top \nu_j-\sum_{i<j}d_i\,\nu_i^\top \nu_j,
\qquad
\lvert d_j\rvert\le\sqrt\epsilon+\sum_{i<j}\lvert d_i\rvert.
$$

令 $D_j=\sum_{i=1}^{j}\lvert d_i\rvert$。则 $D_1\le\sqrt\epsilon$，且

$$
D_j\le2D_{j-1}+\sqrt\epsilon.
$$

归纳得到 $D_m\le(2^m-1)\sqrt\epsilon$。另一方面，

$$
v-\mathcal R v=\sum_{j=1}^{m}d_j\nu_j,
$$

因此

$$
\gamma
\le1-\lVert\mathcal R v\rVert
\le\lVert v-\mathcal R v\rVert
\le D_m
\le(2^m-1)\sqrt\epsilon.
$$

首个不等式用了 PE-5。于是

$$
v^\top \Gamma v=\epsilon\ge\frac{\gamma^2}{(2^m-1)^2}.
$$

任意单位向量 $v$ 均满足该式，故得到矩阵下界，且 $m$ 与原假设相同，常数不依赖窗口起点。证明完毕。


### 完整说明：窗口维度、平均 Gram 与 AR 应用条件

若 $m<r$，$m$ 个方向有非零公共正交补，投影积在该方向上是恒等，Gram 也在该方向上为零。因此全空间的 PE-3/PE-5 需要 $m\ge r$。无限维完整 RKHS 的有限窗口 Gram 也具有非零正交补；本节应用于有限维对象或指定的有限维子空间。

记 $\Gamma_T=\sum_{s=1}^T\nu_s\nu_s^\top$。PE-3 推出 PE-2，把前 $T$ 个位置分成 $\lfloor T/m\rfloor$ 个完整窗口和一个余段，余段 Gram 半正定，故

$$
\Gamma_T\succeq\lfloor T/m\rfloor\mu I_r,
\qquad
\liminf_T\lambda_{\min}(\Gamma_T/T)\ge\mu/m>0.
$$

用于 AR 参数恢复时，条件为：无噪精确可实现、与特征范数匹配的 source 归一化、完整在线增益 $\omega_t=1$ 的正交投影、目标参数对应所选有限维特征，以及实际轨道满足 PE。轨道条件还取决于初值，例如特殊初值可能只激励一条方向。


**同模阻尼共享族的线性特例。** 取固定 $Q\in O(d)$、$|\tau|<1$、已知 $a>0$ 和非零初态，令 $A_1=a\tau(Q-I)$、$A_2=a^2Q$。伴随矩阵有 $C_a=aD C_1D^{-1}$，其中 $D=\operatorname{diag}(aI,I)$，$G_\tau^{1/2}C_1G_\tau^{-1/2}$ 正交。对线性特征 $\phi_t=z_t$ 逐点单位化后，共同的 $a^{t-1}$ 在方向中消去。在正交坐标内取张满访问空间的一个初始有限窗口；其后同长度的每个窗口都是该窗口的整体旋转。固定可逆坐标变换与逐点归一化保持窗口在可见空间上的严格正下界，故 §6.6 给出该轨道的几何恢复率。结论使用无噪、精确算术、完整 source 投影；常数依赖系统和初态。只有覆盖整个物理参数空间，或目标的不可见分量为零，才得到指定完整算子的恢复。该线性特例和 §6.5 的指数特征结论使用不同的特征空间。[共享族的生成定义](https://github.com/AlexenderSokolov/CKD_paper/blob/68dfcbe609d47c9437132970b9fb252772a807f4/experiments/route_a_local/train_data.py)

## 6.7 平均满秩为什么不能代替反复访问

记 $\Gamma_T=\sum_{s=1}^{T}\nu_s\nu_s^\top$。另一种条件 PE-2 检查长期平均 Gram，要求 $\liminf_{T\to\infty}\lambda_{\min}(T^{-1}\sum_{s\le T}\nu_s\nu_s^\top)>0$。一致窗口下界推出这个条件，把前缀分成长度 $m$ 的窗口即可。反方向和“恢复必需 PE”都可用二维方向序列检验。

| 如何安排方向 | 覆盖条件 | 单遍投影的实际结果 |
| --- | --- | --- |
| 第 $k$ 块用 $8^k$ 个等间距方向转完整一圈。后期每步转得极慢 | 历史平均 Gram 有正下界；任意固定长度的晚期窗口几乎共线 | 取 $W_g=e_2^\top,W_0=0$。角增量平方可和，误差留有正下界。平均覆盖不足以保证恢复 |
| 第 $k$ 块先在 $e_1$ 驻留 $k$ 步，再在 $\nu_k=((k-1)/k,\sqrt{2k-1}/k)^\top$ 驻留 $k$ 步 | 反复出现整窗共线，长期平均 Gram 的最小特征值也可趋零 | 第 $k$ 块之后误差范数至多为块前的 $(k-1)/k$ 倍，累乘趋零。全部初始误差均恢复；统一 PE 是充分条件 |

```mermaid
flowchart TD
A["PE-3：每一窗口 Gram 下界"] <-->|"同一窗口长度"| B["PE-5：每一窗口收缩"]
    A --> C["PE-2：长期平均覆盖"]
    B --> D["I02 统一几何速度恢复"]
    E["慢转整圈"] --> C
    E --> F["仍留正误差"]
    G["长驻留，累计切换"] --> H["三种 PE 均失效"]
    G --> I["依然渐近恢复"]
```

这两个例子处理抽象特征序列。要声称某个二阶动力学或其 Transformer 输入满足同样性质，还须验证序列能写成相邻状态对，归一化与投影匹配，而且实际初值确实访问了需要的方向。[PE 推导与原始检查](https://github.com/AlexenderSokolov/CKD_paper/tree/02698c446bd0357e2626da279e547ed02c96d21f/research_materials/archive/round-04/T1A)


### REC-09｜平均下界、窗口退化与不恢复

对每个 $N>2$，整圈方向满足

$$
\sum_{j=0}^{N-1}\nu_j\nu_j^\top=\frac N2I_2.
$$

证明可用 $\cos^2\vartheta=(1+\cos2\vartheta)/2$、$\sin^2\vartheta=(1-\cos2\vartheta)/2$、$\sin\vartheta\cos\vartheta=\sin2\vartheta/2$，以及 $N$ 次单位根的几何级数和为零。

若 $T$ 落在第 $k$ 块，先前完整块已经贡献

$$
\Gamma_T\succeq\frac12\sum_{j<k}N_j\,I_2.
$$

而 $T\le\sum_{j\le k}N_j$，故

$$
\liminf_T\lambda_{\min}(\Gamma_T/T)
\ge\lim_{k\to\infty}
\frac{\sum_{j<k}8^j}{2\sum_{j\le k}8^j}
=\frac1{16}>0.
$$

因此 PE-2 成立。

固定任意窗口长度 $m$。取足够大的 $k$，并在第 $k$ 块内选一个完整窗口。其 $m$ 个方向只跨越宽度 $2\pi(m-1)/N_k$ 的小弧。取弧中点的法向 $v$，

$$
\lambda_{\min}(\Gamma_{t,m})
\le v^\top \Gamma_{t,m}v
\le m\sin^2\!\left(\frac{\pi(m-1)}{N_k}\right)
\longrightarrow0.
$$

故不存在统一 $\mu>0$，PE-3 失败，PE-5 也失败。

最后，取初始误差**明确为** $E_0=e_2^\top$，首方向为 $\nu_1=e_1$。将方向角连续展开，在每个完整块内及其通向下一块的边界，每个角增量为 $2\pi/N_k$。二维右乘投影公式给出

$$
\lVert E_t\rVert_2
=\prod_{s<t}\cos\delta_s,
\qquad
\sum_s\delta_s^2
=4\pi^2\sum_{k\ge1}8^{-k}
=\frac{4\pi^2}{7}.
$$

每个增量至多 $\pi/4$，且 $-\log\cos x\le x^2$ 在该区间成立，所以

$$
\lVert E_t\rVert_2\ge e^{-4\pi^2/7}>0.
$$

因此存在精确可实现投影问题，PE-2 成立却不恢复。若需要具体标签，可取 $W_g=e_2^\top,W_0=0,y_t=W_g\nu_t$，即可实现这个误差初值。

初始误差选择 $E_0=e_2^\top$ 给出这个存在反例；沿第一观测方向的初始误差则会被首个投影消去。


### 完整核对：长驻留破坏 PE，累计投影仍归零

任意固定 $m$ 都可放进某个长度至少 $m$ 的全 $e_1$ 驻留段。在该窗口，

$$
\Gamma_{t,m}=me_1e_1^\top,\qquad
\lambda_{\min}(\Gamma_{t,m})=0,\qquad
\lVert\mathcal R_{t,m}\rVert_2=1.
$$

所以 PE-3、PE-5 失败。

由于同一方向的正交投影幂等，第 $k$ 块的右乘矩阵为 $M_k=P_{e_1}P_{\nu_k}$。二维公式给出

$$
\lVert M_k\rVert_2=\lvert e_1^\top \nu_k\rvert=\frac{k-1}{k}.
$$

因此在第 $K$ 块结束时，对任意初始误差，

$$
\lVert E\rVert_2
\le\lVert E_0\rVert_2\prod_{k=2}^{K}\frac{k-1}{k}
=\frac{\lVert E_0\rVert_2}{K}\longrightarrow0.
$$

块内每一步也不增大误差，故整个序列恢复，而不仅是块端点子列。

PE-2 也失败。在第 $K$ 块结束时，$e_2$ 方向的累计 Gram 贡献为

$$
\sum_{k=2}^{K}k\,\frac{2k-1}{k^2}
=\sum_{k=2}^{K}(2-1/k)\le2K,
$$

总步数为 $\sum_{k=2}^{K}2k=K(K+1)-2$。故沿这些前缀，

$$
\lambda_{\min}(\Gamma_T/T)
\le\frac{e_2^\top \Gamma_T e_2}{T}
\le\frac{2K}{K(K+1)-2}\longrightarrow0.
$$

从而 PE-2 的正 liminf 也不成立。恢复成立而三种条件均失败，证明它们不是恢复的必要条件。


## 6.8 窗口收缩给出的反向界

§6.6 的直接递推给出较松的下界 $\gamma^2/(2^m-1)^2$。利用实单位向量的三角 Gram 结构，可把同一未归一化窗口 Gram 和的下界提高到 $(2\gamma-\gamma^2)/4$。

三角 Gram 逆范数不超过 2 的界可由 Haller–Szwarc 的结果推出。下面把它与当前窗口投影的能量恒等式相接。[Haller–Szwarc，§2 Proposition 1](https://www.math.uni.wroc.pl/~szwarc/ps/rainis.pdf) · [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)


### REC-10｜由窗口收缩推出统一 Gram 下界

固定任意长度 $m$ 的窗口。写 $U=[\nu_1\cdots \nu_m]$，各列均为实单位向量。令 $T_{\rm aux}$ 为单位上三角矩阵，其严格上三角元为 $(T_{\rm aux})_{ij}=\nu_i^\top \nu_j$。对角元和非对角元逐项比较便有

$$
T_{\rm aux}+T_{\rm aux}^\top=I_m+U^\top U\succeq I_m.
$$

故对所有实向量 $x$，$2\|T_{\rm aux}x\|\|x\|\ge2x^\top T_{\rm aux}x\ge\|x\|^2$。这给出 $\sigma_{\min}(T_{\rm aux})\ge1/2$ 与 $\|T_{\rm aux}^{-1}\|_2\le2$，常数独立于窗口长度和起点。

沿用同一窗口的方向，定义

$$
a_j=P_1\cdots P_{j-1}\nu_j,\qquad
A_{\rm aux}=[a_1\cdots a_m],
$$

其中 $a_1=\nu_1$。

由投影积的望远镜展开，

$$
I-P_1\cdots P_{j-1}
=\sum_{i<j}(P_1\cdots P_{i-1}\nu_i)\nu_i^\top
=\sum_{i<j}a_i\nu_i^\top.
$$

作用于 $\nu_j$，得到 $\nu_j=a_j+\sum_{i<j}(\nu_i^\top \nu_j)a_i$，故

$$
U=A_{\rm aux}T_{\rm aux},\qquad
\Gamma=UU^\top=A_{\rm aux}T_{\rm aux}T_{\rm aux}^\top A_{\rm aux}^\top.
$$

对任意初向量 $v$，本章前面的投影能量恒等式给出

$$
v^\top(I-\mathcal R^\top\mathcal R)v
=\sum_j(v^\top a_j)^2,
$$

所以 $I-\mathcal R^\top\mathcal R=A_{\rm aux}A_{\rm aux}^\top$。于是

$$
\Gamma\succeq\lambda_{\min}(T_{\rm aux}T_{\rm aux}^\top)
(I-\mathcal R^\top\mathcal R).
$$

以上结构式与 $\sigma_{\min}(T_{\rm aux})\ge1/2$ 给出 $\Gamma\succeq(I-\mathcal R^\top\mathcal R)/4$。若 $\|\mathcal R\|_2\le1-\gamma$，则 $\mathcal R^\top\mathcal R\preceq(1-\gamma)^2 I_r$，从而

$$
\Gamma\succeq\frac{1-(1-\gamma)^2}{4}I_r=\frac{2\gamma-\gamma^2}{4}I_r .
$$

在每个窗口重复这一推导即得 PE-3。若改用窗口平均 Gram 矩阵，下界相应除以 $m$。该结果给的是统一下界，最优常数另需分析。


**从解析算子到训练模型。** 显式 CKD 可以直接冻结 $W_N$，在早期和独立方向上计算误差。一般训练网络 $f_\theta$ 的读出由上下文和查询共同决定。冻结同一段上下文，独立查询每个方向，才能把有限查询的预测误差与指定线性算子的谱误差作有条件的比较。该测量需要说明查询张成的空间、最小奇异值及读出是否确为线性。

**证明与结论状态。** REC-06 的同坐标 Fock 分离及定量静态下界、REC-07 的静态下界取等条件、REC-10 的窗口反向界，以及共同尺度线性率与守恒指数可见极限，均已补齐相应推导和独立核验。四周期进一步给出新初态的物理查询差及全 N≥4 的有限证书。一般点列 CE-03 的静态项已有解析证明，其无限维动态总缺口仍待认证；一般非周期指数目标的定量率也保持开放。论文采用与命题编排由作者决定。[结论与证明索引](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa)


### 证明与实验来源

- 物理参数、表示与更新目标见 [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05)、[R02 C｜预算与尺度](https://app.notion.com/p/425b41f6f15281e5a9caf027b9afb499)。
- 周期与非周期缺口见 [R04 T1B｜周期缺口与 RKHS](https://app.notion.com/p/425b41f6f15281e3a5fecbdf94ca9b21)；持续激励见 [R02 D｜PE 初始推导](https://app.notion.com/p/425b41f6f15281e093eadfe2b0db8125)、[R04 T1A｜PE 与投影积](https://app.notion.com/p/425b41f6f15281128b1adc549f067941)、[R03 A｜证明修正与边界](https://app.notion.com/p/425b41f6f152811ca3abe2bd3570a58e)。
- [论文主结果](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex) · [伴随矩阵几何](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex) · [完整研究材料](https://chatgpt.com/library?file_id=libfile_da74926f8fb88191826d8c5cd7544404&account_id=personal) · [证明附录](https://chatgpt.com/library?file_id=libfile_89d207b566c081918e4806189372e754&account_id=personal)


## 6.9 共同尺度线性族：首个窗口给出后续恢复率

对 $A_1=a\tau(Q-I)$、$A_2=a^2Q$、$a>0$、$Q\in O(d)$、$|\tau|<1$ 和非零初态，采用线性特征 $\phi_t=z_t$、无噪精确 source。伴随矩阵可写成 $C_a=aMOM^{-1}$，其中 O 正交、M 为固定可逆矩阵。于是 $z_t=a^{t-1}MO^{t-1}u$；幅度 $a^{t-1}$ 在方向归一化中消去。

令 $r=\dim S$，首个白化 Krylov 窗口为 $\mathcal C=[u,Ou,\ldots,O^{r-1}u]$，最小非零奇异值为 σ。每个后续长度 r 的窗口都是这个窗口的正交旋转。因而所有归一化方向窗口的 Gram 和在 S 上至少为 $\mu I_S$，可取

$$
\mu=\frac{\sigma^2}{\kappa_2(M)^2\|u\|^2}>0,\qquad
q=\sqrt{1-\frac{\mu}{r(r+1)/2}}<1.
$$

由窗口投影积得

$$
\|(W_N-B)\Pi_S\|_{\rm HS}
\le q^{\lfloor N/r\rfloor}\|B\Pi_S\|_{\rm HS},\qquad
W_N\longrightarrow B\Pi_S.
$$

这是逐系统、逐初态的 L2 几何率。对本共同尺度族的实际物理矩阵 B，完整恢复还要求状态对覆盖整个 $\mathbb R^{2d}$；有此条件时同式给 L4。若允许初态逼近低秩方向，σ 可以趋零，不能据此得到整个参数族的一致速度。已知 a、τ 并在正交矩阵 Q 中做结构辨识，是另一种信息条件。

守恒指数特征的结果则保持第 6.5 节的 $W_N\to W_g\Pi_S$ 可见极限。非零能量壳上，指定一次块目标的静态平方缺口至少占目标平方范数的 $s^4/[s^4+2(2d+2)]$。相同物理任务采用不同特征与更新时，可以选出不同的完整延拓。

[首窗常数、完整物理覆盖与指数静态缺口的证明](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/theory_work/2026-11-30/05_operator_recovery.md)

## 6.10 冻结同一历史后，新初态会得到什么预测

取合法二阶系统 $x_{t+1}=-x_{t-1}$。历史状态对依次为 $(1,0),(0,1),(-1,0),(0,-1)$，周期重复。完成 N 次标签更新后冻结估计，查询同一系统的新初态 $z^\pm=(0,\pm u)$，查询只求值、没有追加标签。

真实两臂预测的半差是 −u。线性 source 和同历史无噪 OLS 看过前两个独立标签后即给出这个值。指数核 $e^{z^\top q}$ 的 source 极限半差为

$$
D_\infty(u)=-\frac{\sinh u}{\sinh1}.
$$

| 查询半径 u | 物理半差 | 指数 CKD 极限半差 | 所检验的方向 |
| --- | --- | --- | --- |
| 0.5 | −0.5 | 约 −0.443409 | 能量壳内的新初态 |
| 1 | −1 | −1 | 已观察的两个支撑点 |
| 1.5 | −1.5 | 约 −1.811842 | 能量壳外的新初态 |

已有严格证书对每个整数 N≥4 保证 $D_N(0.5)+0.5>0.039$、$D_N(1.5)+1.5<-0.066$。这是两臂半差的界。它把静态表示缺口变成了同一真实系统上的可观察预测差：重复原历史的四个状态，指数更新持续选择不同于物理线性规律的跨初态延拓。

R1 同时给出另一种现象：最初两行的物理信息已经足够，单遍更新却没有用全。ρ=0.2、N=32 时，矩阵误差约 0.487149；重放最早两行 32 次后降到约 0.022693，而自然尾部误差从约 $4.14\times10^{-23}$ 增至约 0.002462。恢复矩阵与改善某个当前方向的预测，需要各自的评分。

[冻结查询证明、全前缀证书与重放原始表](https://github.com/AlexenderSokolov/CKD_paper/blob/main/research_materials/next_work/2026-11-30/01_recovery_queries.md)

## 6.11 两个缺口决定四层目标的位置

以下新增结果采用第 1 章统一的固定目标、无噪 source、单位在线增益、零初值和精确算术。将原有分解写成

$$
\|E_N\|_{\rm HS}^2
=\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\Delta_{\rm stat}}
+\underbrace{\|E_N\Pi_S\|_{\rm HS}^2}_{\Delta_{\rm dyn}(N)}.
$$

L2 问第二项能否消失；L3 还要求第一项为零；L4 要对同一个完整误差给出明确的 $N$ 依赖。单壳守恒轨道即使得到很快的 L2 率，正静态缺口也仍然存在。守恒单轨率与独立重启 L4 在计划中分别验收。

```mermaid
flowchart TD
  O["固定核、目标与观测协议"] --> S["观测是否覆盖目标方向"]
  O --> D["访问顺序能否消去可见误差"]
  S --> SG["静态缺口 Δstat"]
  D --> DG["动态误差 Δdyn(N)"]
  DG --> L2["L2：可见恢复及其速率"]
  SG --> F["L3：两项都趋零"]
  DG --> F
  F --> R["L4：同一完整误差的定量率"]
  L2 -->|控制自核尺度| P["L1：沿自然查询读出预测"]
```

自然预测残差满足 $\|r_t\|\le\|E_{t-1}\Pi_S\|_{\rm HS}\sqrt{\kappa_t}$。因此从 L2 读出绝对 L1 还须控制自核尺度；自核统一有界是一个充分条件。

## 6.12 C1：有限平方路径变化导致动态误差停留

令 $w_t=Rz_t$。归一化指数特征满足

$$
\langle\nu_t,\nu_{t-1}\rangle
=\exp\left(-\frac12\|w_t-w_{t-1}\|^2\right).
$$

对所有 $N\ge1$ 有

$$
\|E_N\Pi_S\|_{\rm HS}
\ge\|E_1\Pi_S\|_{\rm HS}
\exp\left(-\frac12\sum_{t=2}^N\|w_t-w_{t-1}\|^2\right).
$$

因此，平方路径变化总和有限且 $E_1\Pi_S\ne0$ 时，单遍 L2 失败。$r_2\ne0$ 是便于检查的充分条件。Gemini 的正式公式已经写出这一条件；本轮保留其引理，把摘要中的过宽概括改为条件化陈述。


### C1 推导、稳定系统推论与原始反例

逐输出行令 $h_t=\Pi_SE_t^*e_j$。因 $h_{t-1}\perp\nu_{t-1}$，写 $\nu_t=c_t\nu_{t-1}+q_t$、$q_t\perp\nu_{t-1}$，得到

$$
\|h_t\|^2=\|h_{t-1}\|^2-|\langle h_{t-1},q_t\rangle|^2
\ge c_t^2\|h_{t-1}\|^2.
$$

对输出行求和并逐步相乘即得下界。该相邻投影机制可与 [Kwapień–Mycielski（2001），§1](https://doi.org/10.4064/sm148-1-7) 对照。

对纯线性物理目标 $\widetilde Bw$，若 $w_t\to0$ 且至少一个实际标签非零，首步可见误差必非零。否则首次拟合已在全部轨道上精确成立：

$$
\widetilde Bw_t=\widetilde Bw_1 e^{w_1\cdot w_t-\|w_1\|^2}.
$$

令 $t\to\infty$ 得 $\widetilde Bw_1=0$，继而全部标签为零，矛盾。固定有限维 Schur 稳定系统有指数衰减的矩阵幂，因而平方路径变化有限。所以其存在非零输出的轨道在此指数核与单遍更新下均有 L2 障碍。此推论不保证静态缺口为零，也不判断相对 L1。

原 C1 取 $x_{t+1}=-a^2x_{t-1}$、$0<a<1$、$x_0=0,x_1=s>0$，核为 $e^{z\cdot q}$。状态对交替落在两条坐标轴，趋向原点。由 $\phi(0)\in S$ 及两轴差商

$$
\frac{\phi(ru)-\phi(0)}r\longrightarrow\iota_1u
$$

可得 $H_1\subset S$，故该特例的静态缺口确实为零。另一方面，$W_1=0$、$\|E_1\|=a^2$，且

$$
\sum_{t\ge2}\|z_t-z_{t-1}\|^2
=\frac{s^2(3+a^4)}{1-a^4},\qquad
\|E_N\|_{\rm HS}\ge
a^2\exp\left[-\frac{s^2(3+a^4)}{2(1-a^4)}\right]>0.
$$

有界自核和预测预算仍给出绝对 L1；同历史的线性特征 source 两步恢复 $B=(0,-a^2)$。这一组结果把信息几何、算法访问顺序和特征选择清楚分开。原候选完整材料见 [C1–C3 证明原件](https://chatgpt.com/library?file_id=libfile_cab8c7185f7c8191a5c00f8dfbc29dc0&account_id=personal)。


## 6.13 C3：有限壳的精确缺口与无限壳边界

取 $n=2d$、固定非零一次目标 $h_b(w)=b\cdot w$。对相异正半径 $r_1,\ldots,r_m$，令 $S_{\rm full}$ 为这些完整球面的特征闭张成。定义

$$
\mathsf G_{ij}=\sum_{k=0}^{\infty}
\frac{(r_ir_j)^{2k}}{4^k k!(n/2+1)_k}
=\Gamma(n/2+1)\left(\frac{r_ir_j}{2}\right)^{-n/2}I_{n/2}(r_ir_j).
$$

这里 $\mathsf G$ 是径向 Gram，区别于状态度量 $G$；$(c)_k$ 为升阶乘。有限壳精确缺口为

$$
\delta_m=1-\mathbf1^\top\mathsf G^{-1}\mathbf1>0,\qquad
\|W_g\Pi_{S_{\rm full}^\perp}\|_{\rm HS}^2
=\delta_m\|W_g\|_{\rm HS}^2.
$$

观测只覆盖这些壳的一部分时，右侧是下界。每个壳上物理方向满秩，不等于完整球面的无限维特征空间。Gemini 的有限壳原式已正确区分了此处的等式与不等式；其重启和无限壳章节仍需遵守同一条件。


### 有限壳公式：规范、Gram 与严格正性

记 $p_k(w)=(b\cdot w)(w\cdot w)^k$。Fock 多项式内积下，乘 $w\cdot w$ 的伴随为 Laplacian，且 $\Delta p_k=4k(k+n/2)p_{k-1}$，所以

$$
\|p_k\|^2=\|b\|^2d_k,\qquad d_k=4^k k!(n/2+1)_k.
$$

不同次数正交。用单位球面归一化面积测度 $\sigma$ 定义

$$
\psi_{i,b}=\frac n{r_i}\int(b\cdot u)\phi(r_i u)\,d\sigma(u).
$$

球面矩展开给出 $\psi_{i,b}(w)=(b\cdot w)\sum_k r_i^{2k}(w\cdot w)^k/d_k$，于是 $\langle\psi_{i,b},h_b\rangle=\|b\|^2$、$\langle\psi_{i,b},\psi_{j,b}\rangle=\|b\|^2\mathsf G_{ij}$。半径相异时，前 $m$ 个幂次形成 Vandermonde，故 $\mathsf G$ 严格正定。Bessel 识别采用 [NIST DLMF §10.25.2](https://dlmf.nist.gov/10.25.E2) 的级数规范。

为说明有限 Gram 矩阵确实给出完整球面的投影，令 $\mathcal T_b=\overline{\operatorname{span}}\{p_k:k\ge0\}$。由再生性质和各 $p_k$ 的正交性，对任意单位方向 $u$，

$$
\Pi_{\mathcal T_b}\phi(r_i u)
=\sum_{k\ge0}\frac{p_k(r_i u)}{\|b\|^2d_k}p_k
=\frac{r_i(b\cdot u)}{\|b\|^2}\psi_{i,b}.
$$

球面特征连续，前述积分是其有限和的范数极限，因此 $\psi_{i,b}\in S_{\rm full}$。令 $U_b=\operatorname{span}\{\psi_{i,b}:1\le i\le m\}$，则 $U_b\subset S_{\rm full}\cap\mathcal T_b$。因为 $h_b\in\mathcal T_b$，向量 $h_b-\Pi_{U_b}h_b$ 属于 $\mathcal T_b$ 且与 $U_b$ 正交；上式使它与每个球面特征都正交，故属于 $S_{\rm full}^\perp$。于是 $\Pi_{S_{\rm full}}h_b=\Pi_{U_b}h_b$，有限 Gram 投影公式给出 $\delta_m$。

严格正性也能直接看出：取 $q(s)=\prod_{j=1}^m(s-r_j^2)$，则 $(b\cdot w)q(w\cdot w)$ 在全部观测球面消失，但其一次系数为 $q(0)b\ne0$。所以一次目标仍有不可见分量。额外加入原点不改变这个结论。


无限壳需要另查半径集合，不能由“壳数无穷”直接推出可恢复。

| 壳的设计 | 本轮可采用的静态结论 | 条件 |
| --- | --- | --- |
| Bessel 正零点半径 $r_j=j_{n/2,j}/\sqrt a$，$a>0$ | 存在有限范数零化函数，非零一次目标缺口为正 | 完整球面或其任意子集均成立 |
| 等差平方半径 $r_j^2=j/\rho$，$0<\rho<1/(2\pi)$ | sinc 构造给正缺口 | 原核固定为 $e^{w\cdot v}$ |
| 精确临界序列 $r_j^2=2\pi j$，$j\ge1$ | 本轮补充构造给正缺口 | 有限负零点消去，完整证明如下 |
| 等差平方半径且 $\rho>1/(2\pi)$ | 一次目标静态缺口为零 | 必须有完整球面闭张成；使用严格小于 $\pi$ 的 Carlson 指数型条件 |
| 一般不规则半径或稀疏方向 | 完整分类仍开放 | 各壳方向覆盖及径向零集分别分析 |


### 无限壳的构造、超临界唯一性与本轮临界补证

径向范数的统一式为

$$
\|(b\cdot w)F(w\cdot w)\|^2
=\|b\|^2\sum_{k\ge0}|a_k|^2d_k,
\qquad F(s)=\sum_{k\ge0}a_ks^k.
$$

Bessel 例取 $F_a(s)=\sum_{k\ge0}(-as/4)^k/[k!(n/2+1)_k]$。它在所列正零点半径上消失，$F_a(0)=1$，径向范数平方为 $\Gamma(n/2+1)(a/2)^{-n/2}I_{n/2}(a)<\infty$，其倒数就是归一化缺口的一个正下界。[J 的级数与零点](https://dlmf.nist.gov/10.2.E2) · [正实零点条件](https://dlmf.nist.gov/10.21.i)

在等差平方半径的严格次临界一侧，$F(s)=\sin(\pi\rho s)/(\pi\rho s)$ 的系数代入上式可和。严格超临界一侧，任何有限径向范数函数满足 $|F(s)|\le\|F\|_{\rm rad}e^{|s|/2}$。若在全部 $j/\rho$ 上为零，则 $F((z+1)/\rho)$ 在非负整数处为零，指数型至多 $1/(2\rho)<\pi$。[Carlson 定理的作者说明](https://people.maths.ox.ac.uk/pila/carlson.pdf) 给出恒零。对完整球面的一次角分量逐坐标使用此结论，得到 $H_1\subset S_{\rm full}$，所以一次目标静态缺口为零。这一结论本身不提供在线访问的 L2 收敛。

**临界序列的补充推导。** 这是本轮重推并独立核对的结果，范围仅为 $r_j^2=2\pi j$、$j\ge1$；不归到任一报告的已证成果中。取整数 $J>n/4$，定义

$$
F_J(s)=\frac{\sin(s/2)}{s/2}
\prod_{j=1}^{J}\left(1+\frac{s}{2\pi j}\right)^{-1}.
$$

分母消去的是 sinc 的有限个负零点，所有奇点可去；$F_J$ 仍为整函数，$F_J(0)=1$，且 $F_J(2\pi j)=0$ 对全部正整数成立。对大圆 $|s|=R\ge4\pi J$，

$$
\max_{|s|=R}|F_J(s)|\le C_JR^{-J-1}e^{R/2}.
$$

写 $F_J(s)=\sum a_ks^k$。对充分大的 $k$，Cauchy 估计取 $R=2k$，再用 Stirling 上下界，得到

$$
|a_k|\le C'_J\frac{2^{-k}}{k!}k^{-J-1/2},\qquad
|a_k|^2d_k=O(k^{n/2-2J-1}).
$$

有限多个小 $k$ 不影响可和性。因 $J>n/4$，级数可和。故 $Q_b(w)=(b\cdot w)F_J(w\cdot w)$ 属于 Fock 空间，在全部临界球面及原点消失，而 $\langle Q_b,h_b\rangle=\|b\|^2$。投影 Cauchy–Schwarz 给出

$$
\frac{\|\Pi_{S^\perp}h_b\|^2}{\|b\|^2}
\ge\left(\sum_{k\ge0}|a_k|^2d_k\right)^{-1}>0.
$$

因此，这个特定等差正壳序列的临界等号可以归入正缺口一侧。第二报告关于“Carlson 本身不处理等号”的提醒仍正确；此处用的是另一个直接构造。一般不规则半径的临界问题继续保留。


## 6.14 同一系统独立重启：一项真正的完整恢复推论

固定同一未知物理矩阵 $B$ 和同一个非退化指数核 $K(z,q)=e^{z^\top Gq}$，其中 $G\succ0$；$W_g$ 为第 1 章指定的一次特征块延拓。每次独立同分布抽取初始状态对 $Z_i=(x_1^{(i)},x_0^{(i)})$，只取该次真实下一状态 $Y_i=BZ_i$，得到一条合法无噪样本；按样本顺序执行原 source 更新。共同重启分布的支撑包含 $\mathbb R^{2d}$ 的一个非空开集。

则

$$
\|W_N-W_g\|_{\rm HS}\longrightarrow0
\quad\text{几乎必然}.
$$


### 完整 L3 的证明与协议边界

归一化特征 $\nu(Z_i)$ 独立同分布且为单位向量。若 Fock 向量与其分布支撑全部正交，则对应解析函数在状态分布支撑上为零，进而在一个实开集上为零。实解析唯一性及整延拓迫使它恒零，因此归一化特征支撑线性稠密于整个 Fock 空间。

[Kwapień–Mycielski（2001），定理 1](https://doi.org/10.4064/sm148-1-7) 对可分 Hilbert 空间中的这类独立同分布单位向量直接给出几乎必然有效性。作用于每个指定目标的伴随输出行，误差都强收敛到零；输出维数有限，故行平方范数之和即 HS 平方误差趋零。

每次重启增加一个新标签 $N$，同时需要新的初态准备成本。不同重启来自同一 $B$；跨段不造转移。每次只取一条转移使独立性准确成立。多步相关轨迹块、仅遍历而非独立的重启协议，需要另行定理。


这条推论给出指数 CKD 的正面 L3 条件。真正 L4 仍须在同一分布、同一 $W_g$ 下证明定量率。无限维协方差严格正不意味着存在统一正谱隙；也不能把有限维 Lin–Zhou 速率直接移过来。

## 6.15 后续恢复率与最小修改的准确任务

| 路线 | 已有支点 | 下一步必须交付 |
| --- | --- | --- |
| 守恒单轨的逐目标 L2 率 | 平稳纯点谱、可见收敛；Clark 表示与截断恒等式 | 单频、固定物理目标的可计算非渐近界；谱质量、频距和截断常数完整 |
| 独立重启的完整 L4 | §6.14 的完整 L3 推论 | 对明确重启分布证明 $\mathbb E\|E_N\|_{\rm HS}^2\le R_{\rm full}(N)$，并验证本目标的源条件 |
| 有限窗重放 | 有限维循环投影 | 只直接恢复 $W_g\Pi_{S_n}$；要接近无限轨道目标，另控制窗口增长的逼近项 |
| 发散轨道 | Riesz 尾与目标相关尾能量下界路线 | 对指定物理目标、含有限前缀的正下界，不能由“不是对所有目标有效”推出该目标失败 |

重放增加计算，独立重启增加观测信息，改变增益或限制到一次特征块则改变算法或先验。三种操作分别计数、分别评价，原始恢复目标保持显式。

## 本章问题定位

| 问题 | 所在位置 | 已有结果 | 当前边界与安排 |
| --- | --- | --- | --- |
| 单遍 L2 | §6.1–6.5、§6.10–6.12 | 分解、守恒可见极限、C1 动态下界与 Schur 稳定推论 | WP2：指定目标的发散族见证和条件分类 |
| 静态 L3 | §6.11、§6.13 | 有限壳精确式、无限壳反例、等差平方半径及临界补证 | WP3：规范化已证壳族；一般不规则壳保持开放 |
| 完整 L3 协议 | §6.14 | 开集支撑 i.i.d. 单行重启的完整 HS 收敛证明 | WP4：封存最小协议；相关块另证 |
| 定量 L2 与完整 L4 | §6.6–6.9、§6.15 | 已有线性率；Clark 可见率路线；完整重启 L4 尚待闭合 | WP6 与 WP7 分别验收，不能互相替代 |
| 应用功能证据 | 第 5、7 章 | 普通 Transformer 的部分响应对应 | 作为应用保留，不代替四层理论 |

具体产出与完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。


---

# 结论与证明索引

来源：[Notion 原章节](https://app.notion.com/p/425b41f6f15281148d0fdb12ddcad5fa?pvs=204)。原编号保留。

本页集中回答两件事：一项结论的完整证明在哪里，以及它目前采用什么条件。符号以 [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) 为准；待开展的问题见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。

## 1. 证明入口

| 编号 | 数学内容 | 完整陈述与证明 |
| --- | --- | --- |
| REP-01–03 | 状态拼接、direct/lifted 逐层等价、固定点与前缀一致性 | [01｜问题设定与 CKD 方法](https://app.notion.com/p/425b41f6f152819b959dd8b3402691b3) |
| TAR-01–06 | 有效目标、更新前读出、来源校正与行缩放、固定点的优化刻画 | [02｜固定点的目标机制](https://app.notion.com/p/425b41f6f15281c28dd2fc56ee49fa05) |
| PRED-01–06 | 精确预测预算、初值、失配与预测一致性 | [03｜预测预算与一致性](https://app.notion.com/p/425b41f6f15281578d76ca3bdcd6669d) |
| GEO-01–08 | 共享度量、系统族刻画、表示范数和尺度预算 | [04｜二阶共享几何与统一预算](https://app.notion.com/p/425b41f6f1528128b881f7c985a04b43) |
| IMP-01–07 | 双头实现、分母与边界、深度收敛、整体保证 | [05｜Attention 实现、深度与整体保证](https://app.notion.com/p/425b41f6f152814aa376da208d0317b6) |
| REC-01–10 | 预测与恢复、周期极限、静态/动态缺口、持续激励 | [06｜预测与算子恢复](https://app.notion.com/p/425b41f6f152817880d4dd42c0be65dd) |
| CMP-01–08 | 周期评价空间、相容性、稳态残差与正反例 | [专题 A｜周期相容性与稳态残差](https://app.notion.com/p/425b41f6f15281578557dfebb5cbe8f2) |
| 实例与计算 | 三周期、六周期、共享几何、A5、R1、覆盖反例及指数特征 | [专题 B｜实例与反例详算](https://app.notion.com/p/425b41f6f1528190b5a1e97c3db0f567) |

原稿的九项编号与这些稳定编号的对应关系见 [论文成果与论证关系](https://app.notion.com/p/425b41f6f15281fea01ee2fa6c61c0cb)。

## 2. 关键结论的准确条件

| 结论 | 采用的条件与对象 | 目前状态 |
| --- | --- | --- |
| source 的预测预算 | 同一个 $W_g$ 对全部研究时刻实现 $y_t=W_g\phi_t$，$W_0=0$，$\kappa_t>0$；由加权预算推出原单位残差趋零时使用自核上界 | 已建立 |
| raw 的目标机制 | 更新约束为 $W\phi_t=\kappa_ty_t$；预测通过除以 $\kappa_t$ 读出。周期相容性检查缩放标签的评价空间 | 已建立 |
| 共享二阶几何 | $\lvert\tau\rvert<1$，$A_2=Q\in O(d)$、$A_1=\tau(Q-I_d)$；公共度量、表示范数和预算在该族中成立 | 已建立 |
| 指定深度网络保证 | 固定 $d,0<\lvert\tau\rvert<1$，在守恒 $Q$ 族中归一化非零初态至单位能量；精确特征、正确因果边界、无行分母的 source 指数头、精确算术下取 $\eta=1,L=T$；对该族每个固定成员与初态得到端点一致性 | 已建立 |
| A5 固定深度边界 | 非零常值轨迹、source、零深度初值和 $\eta=1$；真实末位误差有二项式闭式 | 已建立；M3 已有精度实验 |
| REC-07 静态下界取等 | 无噪精确 source、零在线初值、有限维输出；伴随投影积在指定目标伴随值域上的收敛给出充要条件 | 数学推导与独立核对已完成；成稿表述由作者审定 |
| REC-10 窗口反向界 | 实有限维单位特征；给定每窗投影积的 2-范数收缩，推出同窗 Gram 下界 | 数学推导与独立核对已完成；成稿表述由作者审定 |
| REC-06 指数特征的单壳缺口 | 对称 Fock 空间、统一白化坐标、非零指定一次块目标；二次多项式满足 $q(z_t)=0$ 且 $q(0)\ne0$，非零能量壳属于这一情形 | 修正后的完整推导与独立核对已完成；成稿表述由作者审定 |

守恒指数特征的可见空间极限，以及同模阻尼族在线性特征下的逐窗恢复，已补齐推导并完成独立核对。系统、初态和激励常数的条件列在第 6 章；作者审定其主文定位。一般指数特征的定量率仍按后表列为待闭合任务。

### 静态与动态误差

令 $S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$，$P_t=I-\phi_t\phi_t^*/\kappa_t$，$\mathcal P_N=P_1\cdots P_N$。在上表 REC-07 的条件下，

$$
\lVert W_g-W_N\rVert_{\mathrm{HS}}^2
=\lVert W_g\Pi_{S^\perp}\rVert_{\mathrm{HS}}^2
+\lVert W_g\mathcal P_N\Pi_S\rVert_{\mathrm{HS}}^2.
$$

第一项取决于历史在特征空间里看见了什么；第二项取决于更新是否把看得见的部分学好。第二项趋零，当且仅当 $\mathcal P_N^*h\to\Pi_{S^\perp}h$ 对每个 $h\in\operatorname{ran}W_g^*$ 成立。具体动力学仍需要检验这一条件。

### 窗口收缩与持续激励

在 $r$ 维空间内取长度 $m$ 的单位特征窗口，令

$$
\Gamma_{t,m}=\sum_{j=t}^{t+m-1}\nu_j\nu_j^\top,
\qquad
\mathcal R_{t,m}=P_{t+m-1}\cdots P_t.
$$

若每个窗口满足 $\lVert\mathcal R_{t,m}\rVert_2\le1-\gamma$，$0<\gamma\le1$，则

$$
\Gamma_{t,m}\succeq\frac{2\gamma-\gamma^2}{4}I_r.
$$

这里使用 Gram **和**；若改用窗口平均矩阵，右侧应再除以 $m$。第 6 章保留结构引理与正反方向的完整证明。

## 2.1 本轮补充证明与待闭合命题

| 稳定定位 | 数学内容与准确范围 | 当前状态 |
| --- | --- | --- |
| 02 §2.6｜C2 核对版 | 固定指数核的 raw 目标；有限点／壳可表示，全域与满足回归方向条件的非零目标不可表示 | 推导已入正文；回归方向齐次归纳为本轮补证 |
| 05 §5.11｜固定前缀 | 正对角三角矩阵；常数步长对任意初值收敛的充要条件；source 有限终止 | 合并已有结论，完整短证明 |
| 06 §6.12｜C1 核对版 | 有限平方路径变化乘首步可见残差；非平凡 Schur 稳定纯线性轨的失败推论 | 完整推导已写入；不声称一般静态缺口为零 |
| 06 §6.13｜有限壳 | 完整白化球面给精确 Bessel–Gram 缺口；采样子集只给下界 | 完整公式及证明 |
| 06 §6.13｜无限壳 | Bessel 零点壳；等差平方半径严格两侧；精确临界正缺口 | 临界构造为本轮补证；一般临界零集未分类 |
| 06 §6.14｜单行重启 | 固定 $B,G,W_g$；i.i.d. 初态支撑含实开集；每次一条合法无噪样本 | KM 定理推论及稠密性证明已写入 |
| 06 §6.15／专题 C｜可见率 | 守恒指定物理目标，Clark 截断与 MV 窗口 | 局部桥梁已核对；完整常数与最终率待闭合，属于 L2 |
| 05 §5.11｜联合深度 | matched row(source)、正核温度、零初值、步长 1；实际轨道闭包 | 粗递推有实质路线；强迫常数与量词待验收 |
| 08 WP7｜完整 L4 | 明确重启分布、实际一次块目标、原无结构 source 更新 | 核心开放任务，不能由 L3 无率收敛替代 |
| 08 WP8–9｜精度与噪声 | 第二阶段：指定实现与指定噪声模型 | 当前延期；无噪核心验收后再推进先验误差界与有限风险 |

审查的原始意见、修正与采用理由见 [专题 C｜理论审查与命题路线](https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036)。本表不改变原 REC、TAR、PRED、IMP 的编号。

## 3. 全文的表述约定

| 事项 | 全文采用的写法 |
| --- | --- |
| 二阶输入 | 统一为 $z_t=(x_t,x_{t-1})$；$B$ 是物理矩阵，$W_g$ 是指定特征表示，$W_t$ 是历史得到的估计，$f_\theta$ 是训练网络的函数 |
| 预测时序 | 预测 $y_t$ 使用此前标签形成的 $W_{t-1}$；$W_t\phi_t=h_t$ 描述看见标签之后的约束拟合 |
| 收敛 | 分别写明固定上下文上的深度收敛、沿轨迹的预测一致性，以及指定算子的恢复与恢复率 |
| 归一化 | source 改变来源标度与有效目标；正行缩放同时作用于方程两侧。状态单位化还需定义幅值保存与读出 |
| 四层目标 | L1 沿轨迹预测；L2 可见特征空间恢复；L3 指定完整 $W_g$ 恢复；L4 指定完整 $W_g$ 的定量恢复率 |
| 度量与阻尼 | 守恒族取 $a=1$。训练中的 $a<1$ 族单列其缩放几何；R1 的根 $1,\rho$ 单列为恢复反例 |
| 持续激励 | 窗口一致下界、历史平均下界和一次满秩分别定义；恢复速度使用与实际递推匹配的条件 |
| 数值证据 | 数学固定点、有限层输出和浮点实现分别计误差；中间幅值与最终预测分别报告 |
| 模型名称 | `transformer_raw` 指原始状态输入；CKD 的 raw 指核权重规则。`tied_exact` 指 CKD 初始化后继续训练的模型 |
| 外推指标 | 同时报原单位误差、逐轨迹归一化误差和能量加权误差；真实历史预测与闭环滚动分开 |

## 4. 作者需要复核和选择的事项

| 事项 | 需要确认的内容 | 对应研究问题 |
| --- | --- | --- |
| 恢复命题 | REC-06 的对称特征坐标；REC-07 的伴随乘序与目标值域；REC-10 的窗口定义、常数及文献归属 | I02 |
| 正面主结果 | 以哪条二阶族保证为主；同一目标下 L1—L4 各系统族的结论与缺口；训练实验保持应用定位 | I02、I07 |
| 深度与可靠计算 | 采用哪种同目标的求解实现，怎样统一精度与深度的比较对象 | I03、I04 |
| 噪声与外推 | 首先研究哪种噪声、哪种预测目标；长度研究先检验哪个机制 | I05、I06 |

每项后续工作的具体选择、依赖和完成标准见 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)。较早的修订记录集中保存在参考资料下的历史文本中。


---

# 专题 C｜理论审查与命题路线

来源：[Notion 原章节](https://app.notion.com/p/42eb41f6f15281a28facdb6cd9460036?pvs=204)。原编号保留。

[CKD 研究总纲](https://app.notion.com/p/425b41f6f15281afa383d702658bc28f) · [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0)

## 结论先读

两份报告提供了一张有用的问题地图：目标可实现性、单遍动态恢复、静态可辨识、逐目标速率、有限计算，以及计算／信息／先验三种修改。但其判断不能互相代替证明。Gemini 对若干完整主命题的定级过早；后续审查又低估了若干已经写出的局部引理。本页逐条对照，正文采用核对后的条件与推导。

研究主线保持为二阶 CKD 的 L1—L4 与收敛。普通 Transformer 的既有实验继续保留为应用证据，下一阶段由理论问题决定必要的数值核验。

**阶段安排（2026-12-06）：**阶段顺序已确定：第一阶段只推进无噪声、精确算术下的二阶 CKD 收敛与 L1–L4，并保留精确有限深度的联合 $T,L$ 问题。第一阶段核心问题经独立复核、达到完成标准后，再启动第二阶段的含噪研究与有限精度理论。现有噪声、精度材料保留；高精度数值核验仍可用于保证本阶段证据可信。 本页对两份报告的逐项评价继续保留；“有用的后续建议”不等于本阶段立即执行。

| 来源 | 本页简称 | 用途 |
| --- | --- | --- |
| [二阶CKD理论与收敛研究.docx](https://github.com/AlexenderSokolov/CKD_paper/blob/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06/01_Gemini_CKD_Theory_Convergence.docx) | 报告 A | Gemini 的 Q01–Q12、C1–C3、三项主命题及研究路线 |
| [逐项数学审查与下一阶段方案](https://github.com/AlexenderSokolov/CKD_paper/blob/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06/02_CKD_Mathematical_Review_Full.md) | 报告 B | 后续审查的条件修正、文献核对与六类工作包 |
| [原始候选证明](https://chatgpt.com/library?file_id=libfile_cab8c7185f7c8191a5c00f8dfbc29dc0&account_id=personal) | 原 C1–C3 | 对照哪些是原证明、报告强化、本轮补证 |
| [现有恢复证明](https://github.com/AlexenderSokolov/CKD_paper/blob/761c1880536f94b68d014fdf7ab9cdd5c0030eb8/research_materials/theory_work/2026-11-30/05_operator_recovery.md) | 既有基线 | REC-07、线性率、守恒指数可见极限与反例 |

两份完整报告已保存在[仓库报告目录](https://github.com/AlexenderSokolov/CKD_paper/tree/750cd0f4eb2560881828513a13d74d93779d0516/research_materials/external_reviews/2026-12-06)。报告 A 是原始 Word 文件，全部公式和图表原样保留；报告 B 是全文 Markdown，旧会话引用已转成可点击来源。定位使用原报告章节和命题名；报告中未附代码的图仍按观察登记。

原报告保留形成时的判断。当前采用的条件、补证与开放状态见本页及第 1–8 章。原件讨论“MV 窗口下界推出窗口收缩”时的 REC-10，按当前编号应读作 **REC-08（正向）**；当前 REC-10 是由窗口收缩反推 Gram 下界。

## 1. Q01–Q12：问题、采用版本与落点

| 编号 | 报告 A 的意见 | 报告 B 的判断 | 本轮采用的版本 | 正文／计划 |
| --- | --- | --- | --- | --- |
| Q01 | 固定四类对象、范数和五个计数器 | 立即采用 | 采用；另明确 $S_N$ 与固定 $S$、预测前后时序、误差符号，保留原命题编号 | 01 统一规范；WP0 |
| Q02 | raw 四域完整分类 | 全域和有限壳可靠，回归方向不足 | 全域、有限点、有限壳采用；回归方向条件配非零输出可用齐次归纳补成；一般聚点仍不足 | 02 §2.6；WP1 |
| Q03 | 绝对 L1 与相对 L1 平台分开 | 平台未证 | 采用区分；预算只直接给平均率，末步率、相对平台与零标签相位单独处理 | 03 §3.9；WP2 |
| Q04 | 阻尼／守恒／发散三分律 | 普遍分类过强 | 按假设列动态下界、守恒可见收敛与发散目标见证；非平凡趋零线性轨可给更强阻尼推论 | 06 §6.12、6.15；WP2 |
| Q05 | 有限壳精确式、无限壳密度 | 有限壳可用，临界等号开放 | 有限壳及严格两侧采用；精确等差临界列本轮另有正缺口补证；一般不规则壳仍开放 | 06 §6.13；WP3 |
| Q06 | 线性率的紧集一致性与锐性 | 整理既有基线 | 保留逐系统率；族一致率必须有统一正覆盖常数；新标签与重放计算分开 | 06 §6.9；WP1、WP2 |
| Q07 | Clark–Hardy、MV、截断平衡得近 $1/N$ 率 | 认为有多个核心桥梁缺口 | 局部截断式和窗口桥梁保留；单频先逐常数验收，再审多频；这是 L2 的定量强化 | 06 §6.15；WP6 |
| Q08 | 合并固定前缀基础定理 | 可以先完成 | 唯一性、步长充要条件、source 有限终止和同步行缩放合并写入 | 05 §5.11；WP1 |
| Q09 | Haar–Bessel 对数深度 | 先固定 $L$，后联合极限 | 原报告已有粗联合递推；依次核对模式、强迫项、加权传播、$T(\varepsilon)$，保留这套设计 | 05 §5.11；本阶段 WP5，WP8 延期 |
| Q10 | Kreiss 接先验比特复杂度 | 只能先写条件性结论 | Kreiss 一致界单列；保守有限层传播界亦可作为首个稳定性结果，按具体实现给条件 | 05 §5.9、5.11；第二阶段 WP8 |
| Q11 | 固定增益误差底、谱截断 BCLS | 指数核无小自核奇点，BCLS 降权 | 采用；误差底须持续归一化噪声注入；有限风险与强一致性分开，矩条件按所需结论设置 | 03 §3.8–3.9；第二阶段 WP9 |
| Q12 | 重放、重启、增益／先验三类修改 | 组织方式有用 | 采用三类资源账；有限窗重放只直接恢复该窗可见目标，增长窗口需另控逼近项 | 06 §6.15；08 资源表 |

## 2. C1–C3：两份报告都需要准确校正

| 条目与原位置 | 报告 A 的具体内容 | 报告 B 的处理 | 独立核对结果 |
| --- | --- | --- | --- |
| C1 原交替坐标例（§2.1） | 静态零缺口、动态残差正、绝对 L1、线性两步恢复 | 核心可靠 | 四段推导均保留；它是非常好的“信息已有、单遍未学完”例子 |
| C1 有限平方路径变化（引理式） | 下界明确含 $E_1\Pi_S$，并写 $r_2\ne0$ | 认为缺非零残差条件 | B 对正式引理的批评不准确；A 的条件已经存在。修订摘要的无条件措辞即可 |
| Schur 稳定推广（摘要、主命题 2） | 广泛声称动态失败且静态充分 | 要求收窄 | 本轮补证：趋零纯线性轨只要出现非零标签，首步可见残差必非零；结合 Schur 稳定轨的有限平方路径变化得到动态失败。静态零缺口另证 |
| C1 相对 L1 与绝热相变 | 给平台数值、声称精确机制 | 未证 | 保留为具体候选，须证明相关方向的极限与不抵消；“相变”一词等待极限命题 |
| C2 全域增长 | raw 目标超出指数 RKHS | 采用 | 采用非零输出方向的一变量增长证明 |
| C2 有限点／有限壳 | 严格正定插值与 Lagrange 插值 | 采用 | 采用；目标可表示本身不证明任何访问顺序都有效 |
| C2 一般多变量聚点 | 表述与回归方向段落部分拼接 | 聚点不够 | 一般警告正确；保持开放输入域分类 |
| C2 回归方向（§2.2） | 每个实际方向属于尾积累集 | 仍认为不足 | B 的否定过重；齐次逐阶归纳可以闭合，需明确至少一个方向输出非零 |
| C3 有限壳 Gram（§2.3） | 完整球面等式、子集下界 | 提醒补完整球面条件 | 提醒有用；A 的原公式本已区分等号／不等号，公式及规范可采用 |
| C3 无限 Bessel 零点壳 | 构造无限壳正缺口 | 未否定 | 系数范数可直接计算，保留为无限壳不够的严格例子 |
| C3 等差平方半径严格两侧 | sinc 正缺口、Carlson 零缺口 | 只采用严格两侧 | 条件下可闭合；超临界零缺口必须覆盖完整球面的一次径向分量 |
| C3 精确临界序列 | 称精确阈值，但没有等号证明 | 等号保持开放 | 本轮另证 $r_j^2=2\pi j$ 仍有正缺口：消去 sinc 的有限负零点，保留正壳零点及有限 Fock 范数 |
| 一般不规则无限壳 | Jensen 与一般零集路线 | 提醒临界复杂性 | 保留路线；不把一般复平面格点定理直接搬到实球面径向问题 |

本轮补充证明放在 02 §2.6 与 06 §6.12–6.14，可逐步审阅。特别是临界补证只处理明确写出的正等差平方半径序列，未宣称一般临界分类或最优缺口常数。

## 3. 三项主命题：逐个桥梁登记

| 主命题／步骤 | 已核对的实质内容 | 尚需验收的步骤 | 当前状态 |
| --- | --- | --- | --- |
| 主命题 1：谱表示 | 守恒纯点谱；奇异测度 Kaczmarz 与归一化 Cauchy 变换有一手定理 | CKD 的指定物理谱像、归一化、首个编号和有限输出 HS 汇总 | 有工具和具体识别任务 |
| 主命题 1：截断 | $F-F_K=-F_KV_\mu\mathbf1_{\rm tail}$，目标支撑留在截断内时为精确代数式 | $H^\infty$ 上界及常数依赖 | 局部桥梁可用；B 要求额外双 model-space 稳定性并非必要 |
| 主命题 1：窗口 | MV 指数和下界接已有 REC-08 正向窗口收缩；原公式保留最小质量、窗长的损失 | 模 1 间距单位、窗口取整、复数版本、所有常数 | 待逐常数核对 |
| 主命题 1：单频最终率 | Bessel 尾与最大截断阶平衡有实质路线 | 先验收未优化总界，再确认最终对数幂 | 高优先级待闭合，名称为逐目标可见率 |
| 主命题 1：多频 | 原报告使用权质量超水平集，不是简单方盒 | 超水平集尾计数、频率碰撞、重复频率与 $\pm1$ 模态 | 单频验收后的独立扩展 |
| 主命题 2：发散 Riesz 尾 | 非正交 Riesz 基不能对所有目标有效 | 指定 $W_g$、有限前缀残差及严格尾相关和的正见证 | 保留背景及条件性路线，不采用普遍物理目标失败 |
| 主命题 2：完整重启恢复 | 独立单行重启＋开集支撑可直接接 KM 定理 1 | 多步相关块、仅遍历流另证；定量率另立任务 | 最小协议的 L3 推论已写入 |
| 主命题 2：完整 L4 | 目标谱正则性值得研究 | 明确分布下验证实际 $W_g$ 的源条件及随机投影率；角分块不等于一次齐次块独立 | 仍是核心开放任务 |
| 主命题 3：连续模式 | 归一化卷积基频特征值 $I_1/I_0$ | 实际轨道闭包、振幅尺度、共振边界 | 公式可用 |
| 主命题 3：粗联合界 | 原文已有 $O(1/t)$ 强迫与加权几何传播 | 上同调常数、正分母、最早槽、误差符号及 $L$ 依赖完整化 | 不必等 Kreiss 统一界；粗界优先验收 |
| 主命题 3：数值精度 | 精确扰动传播与先前四项误差账 | 实现特定的局部缺陷、幂界或 Kreiss 的维度因子 | 条件性精度结论与更强猜想分开；第二阶段再推进 |
| 三分律／超越既有猜想 | 有很好的对比图景 | 对象、量词和适用系统族尚不一致 | 用已证条件与反例替代完整分类、原创性和超越性口号 |


### 可见率中应保留的截断恒等式

令 $\mu$ 为奇异概率测度，$A_K$ 为保留原子集合，$0<\mu(A_K)\le1$，并设 $\mu_{\rm in}=\mu|_{A_K}$、$\mu_{\rm tail}=\mu|_{A_K^c}$。假设 $f\in L^2(\mu)$ 且 $f=0$ 在 $\mu_{\rm tail}$ 几乎处处成立；$C_\nu$ 表示相应测度的 Cauchy 积分。取

$$
F=\frac{C_\mu f}{C_\mu1},\qquad
F_K=\frac{C_{\mu_{\rm in}}f}{C_{\mu_{\rm in}}1}.
$$

分子相同，直接相减即得

$$
F-F_K=-F_K\frac{C_{\mu_{\rm tail}}1}{C_\mu1}
=-F_KV_\mu\mathbf1_{\rm tail}.
$$

在奇异概率测度的 Clark 等距设定下，若 $F_K\in H^\infty$，则

$$
\|F-F_K\|_{H^2}^2\le\|F_K\|_\infty^2\mu({\rm tail}).
$$

关键是核对其应用于本项目的 $f$ 以及 $\|F_K\|_\infty$ 的定量上界。不是重新发明归一化 Cauchy 变换理论。[Herr–Weber，Theorem 1 与 Proposition 1](https://www.mdpi.com/2075-1680/6/2/7)


## 4. 文献、数值与修改方案的采用边界

| 条目 | 采用内容 | 必须保持的范围 |
| --- | --- | --- |
| Kwapień–Mycielski | 相邻投影障碍、平稳奇异谱有效性、i.i.d. 稠密支撑有效性 | 三条分别接 C1、守恒 L2、单行重启 L3 |
| Haller–Szwarc | 一般有效序列的三角算子刻画 | 抽象判据还需转换成可检验的动力学条件 |
| Czaja–Tanis | effective Riesz 基必须正交 | 存在失败目标，不指定就是本项目的物理目标 |
| Clark／Herr–Weber／MV | 谱残差表示、截断与有限频率窗口工具 | 保留常数和投影顺序；Diophantine 是所用路线的充分条件 |
| Bessel／Carlson／Fock | 球面平均、径向范数、零化函数与唯一性 | 白化核尺度固定；完整球面与实际稀疏采样分开 |
| Lin–Zhou | 有限维独立随机测量与增益、速率 | 不直接给无限维 Fock 的完整 L4 |
| Kreiss／数值线性代数 | 预解式与瞬态、具体实现的误差分析 | 实测常数不证明统一界；一般定理的维度因子保留 |
| 报告的高精度图 | 作为寻找反例、检查常数的线索 | 原件引用 `unknown_url`，未接到现有可复算脚本；不写为本项目已完成实验 |
| 成熟度百分比、ICML 与原创性评价 | 不进入数学状态表 | 用命题和验收标准表达进度；发表价值由完整结果及文献比较判断 |
| 重放计算 | 旧前缀重复投影，可改善动态项 | $M$ 增加，$N$ 不增；固定窗口只能直接得到 $W_g\Pi_{S_n}$ |
| 同系统独立重启 | 新初态增加目标覆盖 | $B$ 不变；每次一条合法样本，明记初态准备和读取成本 |
| 改增益／结构先验 | 可研究带噪稳定性或物理矩阵估计 | 改变算法或假设空间；不替原无结构指数 CKD 宣称完成 L4 |
| 谱截断 BCLS | 近奇异求逆保护值得作为对照 | 有限 MSE、均方率、强一致性各有条件；次高斯是可选充分条件，不是唯一允许模型 |

## 5. 对下一阶段最有用的取舍

保留五项好设计：四层目标；静态／动态正交分解；C1 与 C3 的成对例子；Haar–Bessel 与 Clark 的分步引理；重放／重启／先验的资源分账。现有图、详证和实验入口保留，修正旧总纲将“应用实验收尾”写成“全研究收尾”的措辞。

接下来按 [08｜理论研究计划与完成标准](https://app.notion.com/p/426b41f6f15281e68403f10131caccf0) 推进：先封存短证明；优先完成粗联合深度界；并行验收单频可见率和真正重启 L4。每项均接受严格反例作为结果；尚未闭合的任务明确保留开放，不换目标来制造成功。
