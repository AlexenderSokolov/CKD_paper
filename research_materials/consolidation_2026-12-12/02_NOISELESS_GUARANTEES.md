# 无噪二阶 CKD：L1–L4、收敛与稳定性保障

## 无噪整合已完成 · 当前完整入口

[完整统一稿](unified_noiseless/CKD_Noiseless_Unified_2026-12-12.md) 已将原论文九项、一般L1–L4、共享几何、固定前缀和最新计算精度写入同一符号体系，保留完整证明、反例、参数条件与旧编号映射。[噪声准备稿](unified_noiseless/CKD_Noise_Preparation_2026-12-12.md) 给出下一阶段的固定模型、能量恒等式、二阶矩入口和任务清单。分章版见 [Notion](https://app.notion.com/p/434b41f6f152816b97eedfe0b810c83a)。


更新：2026-12-12。本文汇总已经取得的通用条件性结果。原证明和后续修正均有对应入口。

## 1. 直接回答目前解决到哪里

**L1–L4 都有保障性定理。** 当前已有一条可以用于论文的理论主干：正确目标与能量预算、可见恢复、覆盖条件下的完整恢复、指定分布族上的完整误差率。有限历史上的精确求解也已有一般定理。

**数值稳定性与计算精度已补齐一般条件性保障。** 新专题给出因果 Gram 条件界、任意层缺陷的全深度传播、状态与舍入闭合、source 强终点误差，以及满足目标容差的层数、有效位数和数值范围。完整定理见 [本轮成果](../theory_work/noiseless_precision_2026-12-12/00_README.md)。

| 问题 | 已有保障 | 下一步处理 |
| --- | --- | --- |
| L1 预测 | 一般加权能量恒等式；有界自核下绝对一致性与平均平方误差界 | 合并目标、尺度、相对误差的条件说明 |
| L2 可见恢复 | 一般投影判据；守恒有限维轨道的定性恢复；条件定量包络 | 将一般恢复和定量条件编成统一章节 |
| L3 完整恢复 | 一般 i.i.d. 单行重启的覆盖充要条件，几乎必然与均方收敛 | 将目标覆盖与协议放在定理开头 |
| L4 完整恢复率 | 一般谱条件接口；椭球混合分布族上的全 N 均方界及充分样本数 | 将参数依赖和样本数公式整理成可直接引用的定理 |
| 固定前缀求解 | 一般步长条件；source 精确终止；matched row 固定前缀收敛 | 统一时序和层数计数 |
| 长度与深度同增 | 一类紧致有限频系统、任意实际 G 上的充分深度界 | 将充分计算预算接入 Attention 保证 |
| 在线误差稳定 | 相容无噪目标的 HS 误差不增；同一数据上的初始化扰动不放大 | 接入带扰动递推 |
| 有限精度 | 一般传播、明确算术的闭合前向误差、显式 p 与范围、source 结构终点定理 | 将新定理与完整证明并入论文 |

这里“精确固定点”指给定历史的三角方程已经求解；“精确算术”指计算无舍入。已有深度定理研究精确算术下的有限层计算。浮点稳定性则研究这条计算路径受到误差后怎样变化。

## 2. 固定对象、目标和观察方式

### 2.1 系统与核

固定真实二阶系统及实际核度量：

$$
x_{t+1}=A_1x_t+A_2x_{t-1},\qquad z_t=(x_t,x_{t-1}),\qquad y_t=Bz_t,\qquad B=[A_1\ A_2],\qquad G\succ0.
$$

工作空间固定为实对称 Fock 空间

$$
\mathcal H=\bigoplus_{m\ge0}\operatorname{Sym}^m(\mathbb R^{2d}),
$$

各阶使用标准 Hilbert 张量范数。闭张成、正交投影、HS 范数和协方差谱演算均在这一空间中进行。指数核为 K_G(z,z′)=exp(zᵀGz′)。写 w=G^{1/2}z，其特征与物理目标为

$$
\phi_G(z)=\bigoplus_{m\ge0}\frac{w^{\otimes m}}{\sqrt{m!}},\qquad
W_g=BG^{-1/2}\pi_1,\qquad W_g\phi_G(z)=Bz.
$$

π₁ 提取一次特征。这个定义将完整目标固定为在所有合法输入上实现真实二阶规律的算子。其能量为

$$
a_0=\|W_g\|_{\rm HS}^2=\operatorname{tr}(BG^{-1}B^\top)<\infty.
$$

一般 L1 定理还适用于其他 Hilbert 特征，只需同一有限 HS 算子实现全部研究标签。[表示定理](../theory_work/noiseless_swarm/A_foundations/REP-HS.md)

### 2.2 在线算法

从 W₀=0 开始，在标签揭晓前预测，揭晓后更新一次：

$$
r_t=y_t-W_{t-1}\phi_t,\qquad
W_t=W_{t-1}+\frac{r_t\phi_t^*}{\kappa_t},\qquad \kappa_t=\|\phi_t\|^2.
$$

令 E_t=W_g−W_t、ν_t=φ_t/√κ_t、P_t=I−ν_tν_t*，则

$$
E_t=E_{t-1}P_t,\qquad E_N=W_gP_1\cdots P_N.
$$

有序乘积保留真实访问顺序。

### 2.3 两种观察协议

| 协议 | 数据从哪里来 | 主要理论 |
| --- | --- | --- |
| 自然单轨 | 同一系统从一个初态持续产生下一状态 | L1、自然轨道 L2、有限历史求解 |
| 独立单行重启 | 同一系统独立准备一个合法状态对，读取一个真实下一状态，保留此前学到的 W | 一般 L3 和下文 L4 |

N 表示已揭晓的新标签数。单遍协议中，更新次数等于 N。计算层数 L 记录固定历史上的求解工作。

## 3. L1：预测保障已经建立

### 定理 A：一般能量恒等式

假设标签由同一个有限 HS 算子精确实现，κ_t>0，使用上述 source 更新。则每个 N 都有

$$
\boxed{
\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t}
=\|W_g\|_{\rm HS}^2-\|E_N\|_{\rm HS}^2
\le a_0.}
$$

如果 κ_t≤κ_max，则

$$
\sum_{t\ge1}\|r_t\|^2\le\kappa_{\max}a_0,\qquad
r_t\longrightarrow0,\qquad
\frac1N\sum_{t=1}^N\|r_t\|^2\le\frac{\kappa_{\max}a_0}{N}.
$$

**证明结构。** 一次投影将当前方向上的误差精确移除，勾股分解给

$$
\|E_{t-1}\|_{\rm HS}^2-\|E_t\|_{\rm HS}^2
=\|E_{t-1}\nu_t\|^2=\frac{\|r_t\|^2}{\kappa_t}.
$$

逐步相加即得预算；有界自核将加权平方和转成原单位平方和。

**这项保证的普遍性。** 它允许一般确定标签序列、一般 Hilbert 特征和一般可实现目标。对固定正定 G 下的有界二阶轨迹，指数自核有界，因而满足绝对预测一致性的条件。有限阶线性递推使用仿射特征也有对应的显式预算。

**结论力度。** 此处 O(1/N) 控制平均平方误差。若另有可见恢复的定量界，可通过 \(\|r_t\|\le\sqrt{\kappa_t}D_{t-1}\) 结合特征尺度得到逐末步预测界。相对误差在所有足够大的非零标签位置上考察：这些位置上的标签范数最终有正下界时，绝对一致性推出相对一致性；更一般情形需要比较两者的衰减速度。零标签位置使用绝对误差。

来源：[原 Theorem 2 与 Corollary 1](../../paper/sections/03_main_results.tex)、[L1 原证明](../theory_work/noiseless_swarm/A_foundations/L1-SOURCE.md)、[L1 规范修正](../theory_work/exact_closure_2026-12-09/work/outputs/baseline/L1_CANONICAL_ERRATUM.md)。

## 4. L2：可见恢复已有一般正面理论

### 4.1 先分解完整误差

令 S 为整条研究轨迹特征的闭线性张成，定义

$$
D_N=\|W_N-W_g\Pi_S\|_{\rm HS}.
$$

零初始化更新始终使用已见特征，所以

$$
\boxed{
\|W_g-W_N\|_{\rm HS}^2
=\underbrace{\|W_g\Pi_{S^\perp}\|_{\rm HS}^2}_{\text{静态缺口}}
+\underbrace{D_N^2}_{\text{动态可见误差}}.}
$$

静态缺口由数据覆盖决定；动态误差由更新在已见方向上学到了多少决定。L2 的目标就是 D_N→0。

D_N→0 的目标相关充要判据是：对每个 h∈ran(W_g*)，有

$$
P_N\cdots P_1h\longrightarrow\Pi_{S^\perp}h.
$$

在有限维有效空间上，适用于全部所用窗口起点的覆盖条件给出投影积的定量收缩。对下述守恒谱模型，有限谱比较恒等式再用谱尾控制有限模型与原模型之间的差，得到无限谱模型的可见误差 D_N。完整目标平方误差同时保留上面的静态缺口。[一般恢复与窗口关系](../theory_work/2026-11-30/05_operator_recovery.md)

### 定理 B：守恒轨道的可见恢复

固定有限维真实二阶系统、初态和实际 G。假设状态转移在实际轨道张成上对 G 等距。使用指数核、source 单遍更新，则

$$
\boxed{W_N\longrightarrow W_g\Pi_S\quad\text{于 HS 范数}.}
$$

这覆盖任意固定有限活动频数，包括共振、常值分量及实符号分量。证明将归一化特征写成平稳纯点谱序列，再把真实投影误差表示成一个平方可和系数序列的尾。尾趋零给出可见恢复。

**基本定性结论对频率不附加丢番图条件。** 频率分离条件用于额外的显式速度估计。

### 条件定量结果

将同频谱原子按精确关系合并，记互异原子的完整质量为 \(\bar p_\gamma\)，归一化物理标签的合并系数为 \(\bar v_\gamma\)。令

$$
V^2=\sum_\gamma\frac{\|\bar v_\gamma\|^2}{\bar p_\gamma}
=\|W_g\Pi_S\|_{\rm HS}^2,
\qquad H_f=\sum_\gamma\frac{\|\bar v_\gamma\|}{\bar p_\gamma}.
$$

选一个非空有限原子集 Λ，包含全部物理目标支撑，并使用各原子的完整合并质量。设 P 为保留质量、p_* 为最小保留原子质量、τ_tail=1−P；δ 为保留原子之间的最小模 1 距离，单原子时取 δ=1/2。给定

$$
0<d_0\le\delta,\qquad 0<p_-\le p_*,\qquad
0<P_-\le P,\qquad\tau_+\ge\tau_{\rm tail},
$$

取 \(M=2\lceil2/d_0\rceil-1\)。全部 N≥0 满足

$$
\boxed{
D_N\le\min\left\{
V,\ \frac V{\sqrt{P_-}}
\exp\left[-\frac{p_-}{16M}\left\lfloor\frac NM\right\rfloor\right]
+H_f(1+d_0^{-1})\sqrt{\tau_+}\right\}.}
$$

两项分别控制保留谱模型的窗口收缩，以及有限谱模型与原模型之间的比较误差。

对固定活动频数 m≥1，令关系格 \(\mathcal L=\{h\in\mathbb Z^m:h\cdot\alpha\in\mathbb Z\}\)。若给定共同常数 \(\varkappa>0,\sigma\)，使全部 \(h\notin\mathcal L\) 满足

$$
\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}
\ge\varkappa\|h\|_\infty^{-\sigma},
$$

则 V>0 时已有

$$
\frac{D_N^2}{V^2}
=O\!\left[
\left(\frac{\log N}{\log\log N}\right)^{4\sigma+m-1}
\frac{\log N}{N}\right].
$$

V=0 时直接有 D_N=0。这首先给固定系统的充分率。若要常数对系统族一致，再要求共同的活动频数、振幅上界、上述频距常数和潜在目标原子质量正下界；原单位误差另用共同的 V 上界。

**充分标签数的可计算接口。** 当实际参数可提供任意精度外向包围，并给出精确关系格基或可判定成员接口时，可用能量恒等式计算 D_N² 的认证区间，交错增加前缀与精度；定性恢复保证每个正容差最终得到一个充分整数。若改用有限谱包络搜索，则使用具有可认证尾条件 \((1+\delta_{\Lambda_j}^{-1})^2\tau_{\Lambda_j}\to0\) 的耗尽列，或上述算术条件。两条接口按各自输入和假设使用。[计算接口](../theory_work/exact_closure_2026-12-09/work/outputs/checks/A_L2_effective_search_contract.md)

来源：[T4 守恒恢复](../theory_work/2026-11-30/05_operator_recovery.md)、[一般有限多频正文](../theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_MULTIFREQUENCY.md)、[频率关系合并](../theory_work/exact_closure_2026-12-09/work/outputs/theory/A_L2_RESONANCE.md)。

## 5. 共享二阶几何把一整族任务接到 L1、L2

固定 |τ|<1，本节实际核取 G=G_τ，其中

$$
G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix},\qquad
C=\begin{pmatrix}A_1&A_2\\I&0\end{pmatrix}.
$$

原 Theorem 3 给出

$$
C^\top G_\tau C=G_\tau
\iff A_2=Q\in O(d),\quad A_1=\tau(Q-I).
$$

同一个 G_τ 可用于整个未知 Q 族，且

$$
\|W_g\|_{\rm HS}^2=\frac d{1-\tau^2}.
$$

这给出三项直接收益：轨迹在共同度量下有界；指数自核保持不变；物理表示能量与未知 Q 无关。非零初态令 \(s_\tau^2=z_1^\top G_\tau z_1>0\)，将输入和标签共同除以 s_τ。在归一化数据上运行 source CKD，则

$$
\sum_t\|\bar r_t\|^2\le\frac{ed}{1-\tau^2}.
$$

这个预算属于归一化算法；原尺度算法的预算为 \(e^{s_\tau^2}d/(1-\tau^2)\)。将归一化预测换回物理输出时，预算乘以 s_τ²。各系统满足定理 B 的可见恢复条件。零初态直接产生零轨迹与零标签。

对非零一次物理目标，单一非零能量壳的指数特征存在正的静态缺口。这是一项一般解析的覆盖结果，说明自然单轨可见恢复之后，完整指定目标还需要新的信息覆盖。L3 正是对此给出正面方案。[几何](../theory/05_geometry.md) · [静态缺口](../theory_work/2026-11-30/05_operator_recovery.md)

## 6. L3：完整恢复已有一般充要条件

### 定理 C：独立重启的目标覆盖定理

固定同一个 B、G 和任意 Borel 重启分布 μ。每次独立抽取一个合法状态对，先预测，再读取真实标签 Bz，并保留累计的 W。令

$$
S=\overline{\operatorname{span}}\{\nu(z):z\in\operatorname{supp}\mu\}.
$$

则

$$
W_N\longrightarrow W_g\Pi_S
\quad\text{几乎必然且均方},
$$

$$
\boxed{W_N\longrightarrow W_g\iff \operatorname{ran}W_g^*\subseteq S.}
$$

同时，完整均方误差的极限就是静态缺口：

$$
\mathbb E\|W_N-W_g\|_{\rm HS}^2
\longrightarrow\|W_g\Pi_{S^\perp}\|_{\rm HS}^2.
$$

对指数特征，重启分布支撑含一个非空实开集，就足以覆盖整个特征空间，因而恢复指定的 W_g。更一般的目标适配条件由上面的充要式给出。

**普遍性。** 这里允许一般有限实矩阵 A₁、A₂；重启状态对始终是同一系统的合法初态。定理依赖独立单行访问和目标覆盖，不需要周期或特定频率。

**证明结构。** 归一化特征为单位向量，随机正交投影在其支撑闭张成上有效。对每个目标输出坐标使用投影收敛，再利用有限输出维数和收缩控制，得到 HS 的几乎必然与均方结论。原独立复核给出了自足的随机投影证明。

来源：[C0 原定理](../theory_work/exact_closure_2026-12-09/work/inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)、[自足证明与复核](../theory_work/exact_closure_2026-12-09/work/inputs/audit_round2/C_review.md)。

## 7. L4：完整恢复率已有可用的一般条件定理

### 7.1 真实随机更新的二阶递推

设

$$
\mathsf C_\mu=\mathbb E[\nu\otimes\nu],\qquad
Q_N=\mathbb E[E_N^*E_N],\qquad a_N=\operatorname{tr}Q_N.
$$

独立单行重启给出

$$
Q_{N+1}=\mathbb E[P Q_NP],\qquad
a_N-a_{N+1}=\operatorname{tr}(\mathsf C_\mu Q_N).
$$

因此速度分析跟踪实际随机算法的完整均方误差。

### 定理 D：一般谱条件率接口

沿用定理 C 的独立单行重启协议，固定同一 B、G、零初值和单位增益。令 S 为样本方向支撑的闭张成，假设目标覆盖 \(\operatorname{ran}W_g^*\subseteq S\)。记 \(\mathsf C_{\mu,S}=\mathsf C_\mu|_S\)，它在 S 上无零空间；负幂以其谱演算定义，作用的向量属于相应定义域。

固定 0<γ<1。若存在有限 K_γ、J_γ≥1，使

$$
\sup_{z\in\operatorname{supp}\mu}
\|\mathsf C_{\mu,S}^{-\gamma/2}\nu(z)\|^2\le K_\gamma,
\qquad
\|\mathsf C_{\mu,S}^{-\gamma/2}W_g^*\|_{\rm HS}^2\le a_0J_\gamma,
$$

令 H_γ=J_γ+(K_γ−2)_+，则对全部整数 N≥0 有以下上界；a₀=0 时误差恒为零：

$$
\boxed{
a_N\le a_0\left(1+\frac{N}{\gamma H_\gamma^{1/\gamma}}\right)^{-\gamma}.}
$$

这两种条件分别控制新样本持续进入递推的低谱能量，以及初始目标中难学的成分。它们给出了适用于不同分布的统一分析接口。

**证明结构。** 对协方差负幂作有界截断，以正迹配对控制整个随机过程的负矩；用 Hölder 将当前误差与一步耗散联系，再解离散递推。证明保留 Q_N 与协方差之间的真实非交换关系。[率证明](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md)

### 定理 E：可检查的椭球混合分布族

固定 p=2d、0<η₀≤1、0<s_-≤s_+<∞、0≤A₀<∞。对满足 a₀=tr(BG^{-1}Bᵀ)≤A₀ 的二阶系统和实际核，在白化坐标 w=G^{1/2}z 中独立采样。设以原点为中心的满维椭球 Ω=ℒB_p(0,1)，ℒ 的奇异值位于 [s_-,s_+]，分布为

$$
\mu=\eta\operatorname{Unif}(\Omega)+(1-\eta)\nu_\Omega,
\qquad \eta_0\le\eta\le1,
$$

其中 ν_Ω 是任意支撑在同一闭椭球中的分布，允许原子。每个样本通过 z=G^{-1/2}w 转回同一系统的合法状态对，读取一条真实标签 Bz。ℒ 是抽样几何，G 是实际核度量。

下面给出原证明中的一组显式常数：

$$
M=\max\{1,\lceil6s_+^2\rceil\},\qquad
D=2\,8^{p/2}(\eta_0^{-1/2}e^{s_+^2/2}+1),
$$

$$
A=(D+1)^2,\qquad J=(2D/s_-)^2,
$$

$$
F_q(\gamma)=\sum_{j=0}^q\binom qj
(M+1)^{q-j}2^j j!(1-\gamma)^{-j-1},
$$

$$
K_\gamma=1+\gamma A F_{3p}(\gamma),\qquad
J_\gamma=1+\gamma J F_{3p+6}(\gamma),\qquad
H_\gamma=J_\gamma+(K_\gamma-2)_+.
$$

这里 M、D、A、J 是本节局部常数。它们只依赖共同的 p、η₀、s_-、s_+ 和 γ。对每个固定 0<γ<1、全部 N≥0，有

$$
\boxed{
\sup_{\text{声明族}}\mathbb E\|W_N-W_g\|_{\rm HS}^2
\le A_0\left(1+\frac{N}{\gamma H_\gamma^{1/\gamma}}\right)^{-\gamma}.}
$$

这是非均匀分布族上的完整目标恢复率。正质量、支持厚度和目标规模给出整个族共享的定量常数。

### 7.2 直接可用的标签数保障

给定 RMS 容差 ε>0，即要求 a_N≤ε²。当 0<ε²<A₀ 时，充分标签数可取

$$
\boxed{
N_{\rm suff}(\varepsilon)=
\left\lceil
\gamma H_\gamma^{1/\gamma}
\left[\left(\frac{A_0}{\varepsilon^2}\right)^{1/\gamma}-1\right]
\right\rceil .}
$$

任意 N≥N_suff 都使声明族的 RMS 误差至多 ε。ε²≥A₀ 或 A₀=0 时取 N_suff=0。对固定实际目标可使用 a₀ 替换共同上界 A₀。这里 N 同时计新标签、独立重启和 source 更新。

固定族参数和 γ 后，RMS 的充分复杂度是 O(ε^{-2/γ})；常数保留对 γ 的依赖。已有参数退化分析说明：探索质量、支持轴长或目标能量失去相应统一控制时，扩大家族的共同误差保障需要重新处理。此处采用已建立的充分条件和显式常数。

来源：[分布族](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_distribution_family.md)、[谱条件与显式常数](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_spectral_conditions.md)、[完整均方证明](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3.md)、[参数退化分析](../theory_work/exact_closure_2026-12-09/work/outputs/theory/C3_boundaries.md)。

## 8. 固定历史的求解收敛和联合深度

### 定理 F：固定前缀收敛

给定长度 T，因果权重 A 下三角且 A_tt>0。迭代写成

$$
V^{\ell+1}=V^\ell-\eta(AV^\ell-A_<Y),\qquad
AV^*=A_<Y.
$$

设 M_T=I−ηA。对所有初值收敛到 V* 的条件为

$$
\max_{t\le T}|1-\eta A_{tt}|<1
\iff 0<\eta<\frac2{\max_{t\le T}A_{tt}}.
$$

因为 e^ℓ=M_T^ℓe⁰，下三角矩阵的对角元素确定谱半径，固定有限维的谱半径小于 1 保证幂趋零。

source 的对角为 1，η=1 时 M_T 严格下三角，M_T^T=0。规定的零初值、严格过去标签边界还给 T−1 层加强。本稿正值指数核的 matched row(source) 对角位于 (0,1]，因此 0<η<2 是共同充分条件。

来源：[固定前缀定理](../theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md)、[边界和终止修正](../theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md)。

### 定理 G：较广系统类的充分联合深度

固定紧致有限频真实二阶轨道、任意实际 G≻0，使用 matched row(source)、零预测、单位增益和共同分母。令 r_T* 为同一历史的精确 source 固定点残差。

有 K≥max(4,8q_max) 和固定系统常数 C，使全部 T≥2、L≥0 满足

$$
\boxed{
\|r_T^{(L)}-r_T^*\|
\le C(1+\log(2+T))
\left(1+\frac1{KT}\right)^{-L}.}
$$

q_max 是该轨道 source 核权重的上界。选择满足

$$
L\log\left(1+\frac1{KT}\right)
-\log(1+\log(2+T))\longrightarrow+\infty
$$

的层数路径，即有求解误差趋零。例如任意固定 a>0，足够大的 T 上整个深度尾

$$
L\ge(K+a)T\log\log(T+3)
$$

满足此条件。轨道紧致又给有界自核，因此 L1 使 r_T*→0，两项相加得到真实有限层预测趋零。

该定理对固定系统成立，使用一般实际 G，且不要求全频的丢番图增长控制。需要可计算的具体整数阈值时，使用原证明给出的实际关系和有限精度平均认证接口。

来源：[深尾定理全文](../theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md)、[对应接受记录](../theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/integration/BUNIFORM_ACCEPTANCE.json)。

## 9. 稳定性：在线保障与已完成的计算精度理论

### 9.1 稳定性的四个层面

| 层面 | 比较对象 | 当前结果 |
| --- | --- | --- |
| 动力学状态 | 同一 G 等距状态转移下的两条拼接状态 z_t 轨迹 | 初态差的 G 范数保持，原状态有能量界 |
| 在线学习 | 同一数据上的算子误差、不同初始化的差 | 正交投影给 HS 非扩张和相容目标能量下降 |
| 固定前缀计算 | 同一三角系统的层迭代误差 | 步长条件给渐近稳定；source 给有限终止 |
| 实际数值实现 | 特征准备、权重误差和每步舍入造成的输出偏差 | 有全深度传播增益、统一前向精度条件、核准备误差、上下溢与中间幅值界 |

### 9.2 在线非扩张是一个真实稳定性保障

对同一标签、同一特征，两个初始化产生的差满足

$$
\Delta W_t=\Delta W_{t-1}P_t,
\qquad\|\Delta W_t\|_{\rm HS}\le\|\Delta W_{t-1}\|_{\rm HS}.
$$

这说明在线学习过程对初始化扰动的传播不会放大。无噪相容目标还给 \|E_t\|_HS≤\|E₀\|_HS。

### 9.3 有限层误差传播与本轮一般保障

对固定历史，若实际迭代相对精确递推在第 ℓ 步加入缺陷 δ_ℓ，记 d^ℓ=V̂^ℓ−V^ℓ，则

$$
d^{\ell+1}=M_Td^\ell+\delta_\ell,
$$

$$
\boxed{
d^L=M_T^Ld^0+\sum_{j=0}^{L-1}M_T^{L-1-j}\delta_j.}
$$

原有有限精度理论进一步为指定求和、覆写和存储路径描述 δ_j，给出可复算的后验界。这已经把数值误差转成可分析的数学量。

**本轮已完成统一保障。** 对归一化因果核矩阵 H，有 H+Hᵀ=I+R≽I，因此逆范数至多 2、预测映射 I−H⁻¹ 收缩、任意输出行的逆范数至多 √2。

对共同分母 row(source)，给出了显式 C_T、B_T 和 r=1+1/(4Z_*)，使全部 k≥0 满足

$$
\|e_T^\top\widetilde M_T^k\|_2\le C_Tr^{-k},\qquad
\|\widetilde M_T^k\|_2\le B_Tr^{-k}.
$$

若零初值且每层局部缺陷的归一化范数至多 δ，则末槽数值误差至多 √κ_T C_T(4Z_*+1)(1−r⁻ᴸ)δ。共同核尺度下，这些全深度增益随前缀长度至多按显式多项式增长。直接将准备与逐项舍入接入状态反馈闭合，得到满足目标误差的充分 p。

source 严格过去覆写在静态、确定性行算术及零初值下，全部 L≥T−1 等于同一浮点前代。合并核准备和算术后，若有效归一化系数扰动 h≤1/4，则

$$
\|\widehat v_T-v_T^*\|
\le\sqrt{\kappa_T}(2hA+\sqrt3\nu_Y+2\nu_{\rm abs}).
$$

A 是真实目标的 HS 范数；ν_Y 是已见标签表示误差；ν_abs 是绝对运算误差。固定维度、核与准备尺度后，充分有效位数为 2log₂T+log₂(1/ε_num)+O(1)。下溢和中间幅值另给明确指数条件。

本轮新增一般界覆盖任意满足尺度条件的输入前缀。此前针对紧致有限频实际轨道的更细深尾结果继续保留，按其各自条件引用。

来源：[新专题与误差解释](../theory_work/noiseless_precision_2026-12-12/00_README.md)、[全部传播证明](../theory_work/noiseless_precision_2026-12-12/01_GENERAL_PROPAGATION.md)、[实际舍入](../theory_work/noiseless_precision_2026-12-12/02_roundoff_and_range.md)、[source 终点](../theory_work/noiseless_precision_2026-12-12/03_SOURCE_STRUCTURAL_PRECISION.md)。

## 10. 当前应当怎样使用这批成果

论文可以直接围绕 A–G 七组一般条件性结果组织。已有原文中的旧待审页眉，由匹配版本的后续复核和当前成果表说明采用状态。历史证明保持原字节，新的主线文档统一符号、假设、协议、误差和结论。

下一阶段将已完成的精度定理与 A–G 主干整合进论文，再按明确噪声模型开展 L1–L4 扩展。具体步骤和每项应交付的命题见 [03｜研究计划](03_RESEARCH_PLAN.md)。
