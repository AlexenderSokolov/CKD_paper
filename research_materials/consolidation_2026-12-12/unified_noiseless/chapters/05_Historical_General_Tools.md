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

