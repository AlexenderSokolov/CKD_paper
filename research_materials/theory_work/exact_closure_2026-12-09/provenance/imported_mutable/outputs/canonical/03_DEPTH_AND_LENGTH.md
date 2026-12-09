# 物理末槽的前缀长度与计算深度

I0.1 规范工作稿。固定真实有限频 AR(2) 轨道及实际 $G\succ0$，以[共同合同](00_OBJECTS_AND_PROTOCOLS.md)的 $T,N=T-1,L$ 计数。每个前缀从零预测开始，用单位层步长。以下所有上下界均注明控制的是物理末槽误差 $\|r_T^{(L)}\|_2$ 还是距共同固定点的求解误差。

## B0、B1 的已审历史结论

设 $Q$ 为 source 矩阵、$A$ 为 matched row(source) 矩阵，$D_A=\operatorname{diag}(A)$。固定点的残差 $r^*=y-v^*$ 满足 $Qr^*=y$，与正行缩放后的 $Ar^*=D_Ay$ 等价。对任一 $H=Q,A$，有
$$
r^{(L)}=r^*+(I-H)^L(y-r^*).
$$
固定 $T$ 和固定非零步长 $\eta$，对任意初值趋于固定点的条件为 $\max_t|1-\eta H_{tt}|<1$，即 $0<\eta<2/\max_tH_{tt}$。一般几何界的底数用谱半径加严格正余量，常数依赖余量与该矩阵。单位步长下 $I-Q$ 严格下三角，任意初值至迟第 $T$ 层精确到固定点，零预测初值至迟第 $T-1$ 层精确。对实际白化半径有上界的轨道，源固定点物理误差受 L1 预算控制。若已有可见 HS 的有效阈值，可用实际因子 $e^{\|w_T\|^2/2}$ 给足够的历史标签数。见 [B0 E08](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md)和[L2 接口](02_L2_VISIBLE_RECOVERY.md)。

在固定纯单频实际守恒圆中，白化旋转平方半径为 $x>0$，令 $\lambda=I_1(x)/I_0(x)$、$q=1-\lambda$、$y_t=\Re(Ue^{i\theta_t})$。matched row 的偏差 $\rho^{(\ell)}=r^{(\ell)}-q^\ell y$ 满足
$$
\rho^{(\ell+1)}=(I-A)\rho^{(\ell)}+H^{(\ell)},\qquad
H_t^{(\ell)}=A_{tt}(1-q^{\ell+1})y_t-q^\ell\sum_{s<t}A_{ts}(y_s-\lambda y_t).
$$
$t=1,\ell=0$ 的真实强迫为 $\lambda y_1$，否定旧稿 B-ROW-OLD-3478fa4 在该槽断言的逐行等式。给定有效小除数，B0 的双边 Fourier 和给 $\|H_t^{(\ell)}\|\le F/t$，B1 给
$$
\|r_T^{(L)}\|_2\le q^L\|U\|+\frac{F}{\sqrt T}S_L(K_{\rm orb}),\quad
S_L(K)=\sum_{j=0}^{L-1}K^j,\quad 3<K_{\rm orb}<2+e^x .
$$
$S_0=0$。严格改善传播项要求 $F>0,L\ge2$。直流在理想层从 $L\ge1$ 消去，实际 $D_Ay$ 仍在。纯直流在一层有 $r_T^{(1)}=A_{TT}b_0$。见 [B0 E01–E04](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md)、[B1](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md)和[首槽旧记录](../../inputs/round2/results/01_claims.csv)。

## B2 的有限频、一般实际度量和整数调度

**B2.1、B2.4。** 守恒参数化度量 $G_0$ 描述活动旋转平面、直流及可能的负一分量。实际核仍用 $w=G^{1/2}z$。在真实相位闭包 $H=\overline{\mathbb Z\alpha}$（初相位可吸收到系数）上，$y(\theta)=Bz(\theta)$。先按关系格 $\Lambda=\{h:h\cdot\alpha\in\mathbb Z\}$ 合并完整核谱质量与真实物理 Fourier 系数，再求模式与误差。周期窗口的余数可精确计算，连通和扭结混合闭包保留全部商角色。接近共振时，同一物理族的有限前缀核平均未必有统一收敛率。见 [B2.1](../theory/B2.md)、[B2.4](../theory/B_RESONANT_HAAR_MERGE.md)与 [A 到 B2 的接口](../checks/A_to_B2_interface.md)。

**B2.2。** 在实际守恒非共振的 $m$ 个正交非零旋转平面上，$x_i=r_i^2$，$X=\sum_i x_i$，裸差核系数 $c_h=\prod_i I_{|h_i|}(x_i)$。物理支持只含非零的 $u_j$（$j=0,\pm e_i$），$\lambda_0=1$，$\lambda_{\pm e_i}=I_1(x_i)/I_0(x_i)$。用 $f_L(\theta)=\sum_j u_j(1-\lambda_j)^Le^{2\pi i j\cdot\theta}$ 表示理想物理层，$0^0=1$。强迫每模态保留双边 $c_{h-j}-\lambda_jc_h$、几何和 $\min(t,|\sin(\pi h\cdot\alpha)|^{-1})$ 及可认证阶乘尾。共同小除数给 $F/t$ 槽界。全 $T,L$ 余量可取 $F S_L(K_m)/\sqrt T$ 与下式的较小值
$$
\frac FT \sum_{k=0}^{\min(L-1,T-1)}\binom L{k+1}
      \frac{(e^{2X}\mathcal H_T)^k}{k!},\qquad \mathcal H_T=\sum_{s<T}s^{-1}.
$$
这是先取绝对值再数真实同矩阵的严格有序跳转所得的充分界。$m=1$ 的核、$F$ 与 B0/B1 对齐。见 [B2.2](../theory/B_CONSERVING_MULTIFREQUENCY.md)和[逐式审查](../reviews/seventh_equation_audit_B2_multi_2_2.md)。

**B2.3。** 真实来源核 $q_G(\theta,\varphi)=\exp(z(\theta)^\top Gz(\varphi)-z(\varphi)^\top Gz(\varphi))$ 是差核的充要条件为实际动力学在实际轨道张成上保持 $G$。一般 $G$ 使用 $d(\theta)=\int_H q_G(\theta,\varphi)\,dm_H(\varphi)$ 与 Haar 行算子 $\mathcal A_G f=\int_H q_G f\,dm_H/d$。在密度正比于 $e^{-\|w\|^2}d$ 的详细平衡测度上，$\mathcal A_G=JJ^*$ 是正紧收缩。物理一次标签有 $y\in\operatorname{ran}J$，由实际 Fock 方向导数积分得到。故 $f_L=(I-\mathcal A_G)^Ly$ 有 $L^2$ 界 $\mathcal B/\sqrt{2L+1}$，结合统一 Fourier 尾给点值界 $I_L(P)$。以 $P_T$ 表示真前缀采样，有限强迫是 $D_Ay+(P_T\mathcal A_G-A_TP_T)f_\ell$。若 $\|w\|\le M_w$，可取 $q_{\min}=e^{-2M_w^2}$、$q_{\max}=e^{M_w^2/4}$、$K=1+2q_{\max}/q_{\min}$。原稿的全 $T,L$ 物理界为
$$
 \|r_T^{(L)}\|_2\le I_L(P)+S_L(K)\left[\frac{Y}{q_{\min}\sqrt T}
 +\frac{2Q_\rho F_\rho}{q_{\min}}\widetilde\varepsilon_T\right].
$$
$Y$ 界住真实标签，$Q_\rho,F_\rho$ 分别控制解析条带的核与理想层，$\widetilde\varepsilon_T$ 为按真实非关系角色求和的前缀误差。对固定系统逐角色趋零，解析尾支配整和。见 [B2.3](../theory/B_METRIC_ORBIT.md)与[第四批逐式审查](../reviews/fourth_equation_audit.md)。

**B2.5、B2.6。** 纯静态分支排除活动负一方向。零幅删除，零角归直流。孤立正交负一块能量 $x$ 的乘子为 $\tanh x$，与其他角色相关时使用完整类质量。读出抵消在按初相位合并后判定，非卷积情况下初始零模式还可能被耦合激发。一般实际 $G$ 的正容差整数先截理想层傅里叶尾，再选 $L$，最后对实际非关系角色的有限分母和剩余几何尾选 $T$。常数和输入边界查 [B2.5–.6](../theory/B_BOUNDARIES_AND_INTEGER_SCHEDULE.md)。在守恒模态分支中，取 $U=\sum_j\|u_j\|$，仅在活跃物理模式上取 $q_*=\max_j(1-\lambda_j)$。$U=0$ 或 $\varepsilon\ge U$ 可取 $(T,L)=(1,0)$。$q_*=0$ 可用 $L=1$。$0<q_*<1$ 用 $L=\lceil\log(2U/\varepsilon)/\log(1/q_*)\rceil$，再证真实传播项至多 $\varepsilon/2$。所选整数为充分资源。对 source，可有效枚举一个严格通过物理误差的 $T$ 并用 $L=T-1$。一般非周期下全晚前缀的有效门槛仍属 BP.3。

## 一步诱导常数与物理必要层数

- **BP.1。** $R_t=1-A_{tt}+\sum_{s<t}A_{ts}\sqrt{t/s}$，最小全 $T$ 一步常数为 $K_*=\sup_t R_t$，证据为最大行的符号输入。每个固定有限频系统可证 $R_t\to3$。对有效系统输入和适用的精确关系接口，可用有限行及有认证尾的两侧区间任意逼近 $K_*$。一个真实非守恒例取到 $K_*=3$，另一个固定守恒圆有 $R_{36}\ge1793741/514125>3$。该常数优化的是任意块输入的一步诱导范数。见 [BP.1](../theory/B_PROPAGATION_CONSTANT_general_G.md)。
- **B3.1。** 对固定紧致有限频系统和每个固定 $L$，matched row 有 $\limsup_{T\to\infty}\|r_T^{(L)}\|=\max_{\theta\in H}\|(I-\mathcal A_G)^Ly(\theta)\|$。固定层余量趋零且尾相位稠密，产生真实无界坏前缀。纯谐波下 $0<\varepsilon<M_y$ 的最终统一精度要求 $L\ge\lceil\log(M_y/\varepsilon)/\log(1/q)\rceil$，严格余量给充分性。混合直流在 $L\ge1$ 只用实际谐波幅值。固定真实圆在 $\varepsilon=bq$ 的一级边界无界次超过阈值，二级由严格余量充分。比较的是同物理误差。见 [B3.1](../theory/B3.md#b31-固定层和真正的精度边界)。
- **B3.2。** 同一实际守恒单频纯谐波，若 $s,c>0$ 且 $\delta=1-e^{2x}/s-c[\log(1/q)+\log(1+s)]>0$，对 $L(T)\le c\log T$ 有 $\|r_T^{(L)}-q^Ly_T\|\le E q^LT^{-\delta}$，其中 $E=(F/s)e^{e^{2x}/s}$。常模标签 $b$ 因而给实际匹配阶 $bq^L$，相位变幅例在有正幅度的真实无界访问上用下界。固定 $x=1/100$、$\alpha=\sqrt2-1$ 的同一个圆在 $s=3,c=93/200$ 有 $\delta>1/200$，严格扩大 B1 的可比较对数区。临界 $\delta=0$ 仍需真余量控制。见 [B3.2](../theory/B3.md#b32-有序增长层下界及严格扩大区间)。
- **B3.5。** 同一共同小除数紧族、能量 $x\in[x_-,x_+]$ 和标签模 $b$ 固定时，在证明的短对数路径内，族上确界由同一个 $x=x_-$ 的真实成员达到同阶 $bq(x_-)^L$。度量变小但物理幅度固定时必要层数发散。实际 $G$ 固定且物理幅度也允许变小的子族在该路径的最坏绝对误差为 $(2eL)^{-1/2}$ 的渐近等价。另一个正能量、正物理幅度且无共同小除数的族，在 $L(T)=\max(1,\lfloor\log T/100\rfloor)$ 上对每个 $0<\rho<1$ 的真实最坏误差最终至少 $c_\rho\rho^{L(T)}$。由此排除该族统一的几何层率和任意前缀正幂率，留下精确非几何尺度。见[族与固定系统](../theory/B_PHYSICAL_FAMILY_WORST_CASE.md)和[近共振反例](../theory/B_NEAR_RESONANCE_NO_GEOMETRIC_RATE.md)。

## BP.3 四周期失谐导数的局部双审

固定真实 $A_1=0,A_2=-1,z_1=(1,0)$、实际 $G=\operatorname{diag}(2,1)$。令 $U_T=I-A_T$ 为同一前缀的真实 matched row 传播矩阵，$P_Tb$ 为试验输入的前缀。对固定 $(T,j)$，先取同一失谐核上四阶角色的差商极限 $\lambda\to i$，得到算子试验输入 $b_t=t-1$，其响应为 $K_{T,j}(b)=[(I-U_T^j)Q_T^{-1}P_Tb]_T$。精确四周期系统的真实标签为 $-x_{t-1}$，这项差商只用来测试传播算子。

在精确四周期核上，令 $M=\begin{pmatrix}1+e^{-4}&2e^{-1}\\2e^{-2}&1+e^{-2}\end{pmatrix}$，$r_\infty=M^{-1}(4,4)^\top$，$U_H$ 为 $I$ 减去 $M$ 的行归一化。逐式和对抗复核确认
$$
\lim_{T\to\infty}\sup_{j\ge0}
\left|K_{T,j}(b)-[(I-U_H^j)r_\infty]_{\operatorname{axis}(T)}\right|=0.
$$
两轴的深度绝对峰值极限分别约为 $2.280404824073$ 与 $3.125014014971$。十二个固定前缀的全深度包围为有限证书。固定精确四周期的导数结论与角度、前缀同时变化的联合极限各有不同前提。一般非周期的有效 source 全尾与短、长深度接桥仍属 BP.3 的开放范围。见[周期导数](../theory/B_PROPAGATION_PERIODIC_RAMP_LIMIT.md)、[局部逐式](../reviews/thirteenth_equation_audit_BP3_four_periodic_ramp.md)和[局部对抗](../reviews/thirteenth_adversarial_audit_BP3_four_periodic_ramp.md)。

**有界缩放失谐。** 当 $0\le T\beta\le C_0$，固定 $G=\operatorname{diag}(2,1)$ 的四阶失谐商有覆盖任意增长深度的末槽尾界，四个相位可拼接为全深度峰值极限。对同一真实轨道族的实际下一槽标签，若实际 $G$ 属于预先固定的正定紧集且读出统一有界，source 末槽误差为 $O(T^{-1})$，matched row 相对其固定点的求解误差为 $O((L+1)^{-1/4}+T^{-1/4})$。两份子定理已通过独立双审。固定非零失谐在 $T\to\infty$ 时离开这一子域。见[全深度尾界](../theory/B_PROPAGATION_JOINT_DETUNING_HARMONIC_TAIL.md)和[实际标签补证](../theory/B_PROPAGATION_JOINT_DETUNING_PHYSICAL.md)。

## 开放传播和路径

| 原题 | 已定位的首个缺式及范围 |
| --- | --- |
| BP.2 | 有序充分界可在 B2.2/B3.2 的已审范围使用。原题还缺同一真实强迫 $\sum_{\ell<L}(I-A_T)^{L-1-\ell}H^{(\ell)}$ 在一般非守恒非周期中间深度的带符号末槽控制，以及配对的同域必要界。 [传播稿](../theory/B_PROPAGATION_FORCING.md) |
| BP.3 | 作者稿的有限前缀收缩可通过 $L_0(T,\delta)$ 控制求解误差。一般非周期实际 $G$ 仍缺一个可认证 $T_0(\varepsilon,\delta)$ 使所有 $T\ge T_0$ 有 $\|r_T^*\|\le\varepsilon-\delta$，以及短、长深度之间的接桥。强迫层差稿 §3 的足够式为 $\sup_{T,j}\|b\mapsto[(I-U_T^j)Q_T^{-1}P_Tb]_T\|_\eta<\infty$。固定前缀晚层证书只认证列出的前缀与深度。 [长层稿](../theory/B_PROPAGATION_LONG_DEPTH.md) · [层差接桥](../theory/B_PROPAGATION_FORCING_VARIATION.md) |
| B3.3-paths | 固定 $L$、$\max(1,\lfloor c\log T\rfloor)$、$\max(1,\lfloor cT^\beta\rfloor)$（$c>0,0<\beta\le1$）、大 $L$ 全尾与 source $T-1$ 分界分别保留。一般实际 $G$ 的非周期中间区和临界仍缺真物理两侧判据。高频积分的有效算术子域作者稿已分列。 [路径表](../theory/B3_matchedrow_aperiodic.md#5-非周期联合定理路径表与剩余问题) · [高频作者稿](../theory/B3_general_metric_resolvent_high_frequency.md) |
| B3.3-universal | source 的固定常值实际见证取 $L=T-2$，每次末槽误差模为 $\lvert b\rvert$。matched row 仍须在任意跨块实际度量和强 Liouville 非周期系统上证明真实联合尾，或给一个固定物理违例。可攻的充分式为真实共轭强迫幅度 $B(v)$ 的 $\int_{\lvert v\rvert\ge K_0\sqrt T}B(v)^2\,dv=o(1)$，或直接估计带符号高频积分。 非保角新稿的前缀均方指标仍需接到逐末槽。 [新作者稿](../theory/B3_general_metric_nonconformal.md) · [常值证据](../theory/B_SOURCE_MATCHEDROW.md) · [高频式 (11)](../theory/B3_matchedrow_general_metric_forcing.md) · [跨块缺口](../theory/B3_general_metric_cross_block.md) |
| B3.4 | 常值 source 有 $r_T^{(L)}=(-1)^L\binom{T-2}{L}b$（$T\ge2, L\le T-2$），$L\ge T-1$ 时零。matched row 的常值作者稿有一层 $b/T$ 和固定 $T$ 的慢模态。原题还缺真实旋转、一般有限频、一般实际 $G$ 下，对真实标签加权的有序路径和及与 $r_T^*$ 相消的下界。 非恒定 source 的新临界稿按作者证据登记，matched row 物理必要界尚缺。 [新作者稿](../theory/B3_source_nonconstant_depth_threshold.md) · [常值见证](../checks/B3_source_necessity.md) · [两协议原稿](../theory/B_SOURCE_MATCHEDROW.md) |
| B3.6 | 对固定真实紧致有限频 AR(2)，记 $\gamma$ 为实际商角色逆频距的指数增长率，$b$ 为固定实际核与共轭所需的共同可用 Fourier 指数。双审确认在 $2\gamma<b$ 时，对实际 $G\succ0$ 和任意整数 $T,L\to\infty$，真实 matched-row 末槽趋零。覆盖多项式小除数、固定共振及有限闭包成分；常数逐系统。超出已审条带预算的系统、同域必要率及 source 有效起点仍开放。 [配对工作稿](../theory/B3_depth_matching_map.md) · [指数小除数续证](../theory/B3_mixed_metric_exponential_divisors.md) |

审稿的整题与局部范围、依赖 SHA 和采用状态见[定理索引](06_THEOREM_MAP.md)与[覆盖稿](../integration/I0_COVERAGE.md)。
