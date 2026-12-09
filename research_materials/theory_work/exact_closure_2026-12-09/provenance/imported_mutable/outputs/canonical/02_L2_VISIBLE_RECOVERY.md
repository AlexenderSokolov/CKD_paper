# L2 可见恢复、算术条件与下界

I0.1 规范工作稿。采用[共同合同](00_OBJECTS_AND_PROTOCOLS.md)，自然单轨 source 中 $N$ 同时计真实标签和更新。$D_N$ 是可见 HS 误差，$V=D_0=\|W_g\Pi_S\|_{\rm HS}$。文中所有平方率均以 $D_N^2$ 为量。完整误差还含静态平方缺口。

## 目标相关的静态取等与纯点基线

由正交定义域分解，
$$
\|E_N\|_{\rm HS}^2=\|W_g\Pi_{S^\perp}\|_{\rm HS}^2+D_N^2,\qquad
D_N^2=\sum_j\|(P_N\cdots P_1-\Pi_{S^\perp})W_g^*e_j\|^2
$$
（$(e_j)$ 为有限输出空间的正交基）。因此完整误差趋于静态缺口恰当于伴随端按上述乘序在 $\operatorname{ran}W_g^*$ 上强收敛到 $\Pi_{S^\perp}$。有限步取等要求这些目标方向逐项精确消去。窗口反向接口 REC-10 中 $\mathcal R=P_m\cdots P_1$，$U$ 的列为 $\nu_j$，$\Gamma=UU^*$ 满足 $\Gamma\succeq(I-\mathcal R^*\mathcal R)/4$。若在所声明窗口子空间 $\|\mathcal R\|\le1-\gamma$，Gram 和的下界为 $(2\gamma-\gamma^2)/4$。Gram 平均再除以 $m$。无限维全空间的有限秩窗口无正统一下界。见 [A0 E05、E10](../../inputs/round2/results/A_L1_L2/A0_errata.md)和 [R0.3](../baseline/L1_CANONICAL_ERRATUM.md)。

若实际 $G$ 下动力学在轨道张成上等距，单位特征 Gram 由固定有限频率的纯点概率测度 $\mu$ 给出。等距把第 $n+1$ 个方向送到 $\zeta^n$。实际读出的可见像为 $f$，其配对给真实归一化标签。令 $C_\mu f(z)=\int f(\zeta)/(1-z\bar\zeta)\,d\mu$，则
$$
D_N=\|\mathcal T_N(C_\mu f/C_\mu1)\|_{H^2},
$$
其中 $\mathcal T_N$ 保留次数 $\ge N$ 的系数。纯点概率测度的奇异性使此尾等式可用，$D_N$ 非增并趋零。证明、单频固定无理角的充分整数与旧平方率见[单频基线](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md)。两个非零旋转分量在实际守恒 $G$ 和共同向量丢番图条件下，A1 给全前缀显式包络、充分整数及 $D_N^2=O_\eta(N^{-1/2+\eta})$，可有正交直流。见[历史 A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)。

## 单频：全前缀充分界和两种下界量词

- **A2.1。** 固定真实守恒白化单圆（可带静态偏移），$s=r^2/2>0$ 且 $\|j\alpha\|_{\mathbb R/\mathbb Z}\ge\varkappa j^{-\sigma}$，$\sigma\ge1$。由 Bessel 首项 $e^{-2s}s^j/j!$、小除数分离窗口和完整双边阶乘尾得到
  $$
  D_N^2\le C(\log N/\log\log N)^{4\sigma}\frac{\log N}{N}\quad(N\ge N_0),
  $$
  较小整数用 $V^2$。常数、生效点和正容差的取整使用同一核、实际读出、有理参数界和原稿的整数搜索。相对旧平方上界改进因子为 $(\log\log N)^{-4\sigma}$。黄金比示例用 R0.2 中 $\varkappa=1/3$，旧 $1/\sqrt5$ 在 $j=1$ 失败。见 [A2.1](../theory/A2_single_frequency_upper.md)、[阶乘反演](../checks/A2_factorial_inversion.md)与 [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md)。
- **A2.2。** 固定 $G=I_4$、首相位及半径规则的真实圆族，$A_1=0,\ A_2=R_{2\theta},\ x_t=R_{t\theta}e_1$。对每个 $N\ge1$ 取无理角比例 $\theta_N/(2\pi)=\sqrt2/(128N^2)$，则 $D_N(\theta_N)\ge e^{-1}/\sqrt2$。证明用归一化真实递推和可见目标在无理角处的两种手征原子。无理角族无共同趋零包络，每个成员仍适用其自己的收敛结论。见 [A2.2](../theory/A2.md)。
- **A4.1–A4.3。** 保持 L1 卷的真实标量族、实际 $G$ 及物理读出。对 $\lambda\in[199/100,201/100]$，$E_2\nu_1$ 的原稿首缺陷严格大于 $1/5$，后续 squared Gram 尾至多 $1/131071$，尾对该方向的影响小于 $1/50$。因 $\nu_1\in S$，全部 $N\ge2$ 有 $D_N\ge|E_N\nu_1|>9/50$。证明用整个无穷尾和区间端点严格比较，适用指标为可见 HS。见 [A4 定理](../theory/A4.md)与[一致尾及证书](../checks/A4_uniform_tail.md)。

## 有限、多频、共振与认证整数

A-L2.1 切换到保留全部物理支撑的任意非空有限谱集，分别控制窗口收缩和被删除的总质量 $\tau$。使用保留原子间最小模 1 距离的认证下界 $d$、最小质量下界 $p_-$、保留质量下界 $P_-$。在 A-L2.4 经审窗口选择 $M=2\lceil2/d\rceil-1$ 下，有
$$
D_N\le \min\left\{V,\frac V{\sqrt{P_-}}e^{-p_-\lfloor N/M\rfloor/(16M)}
+H_f(1+d^{-1})\sqrt{\tau_+}\right\},\quad N\ge0 ,
$$
$H_f$ 由实际加权物理分子给出，$\tau_+\ge\tau$。选定尺度条件保证尾项趋零的先验路径。固定有效轨道还可交错收紧有限前缀的 $D_N^2=V^2-\sum_{t\le N}\|d_t\|^2$ 区间，达到任意严格正容差并由单调性传到后续前缀。输入须有可认证实数与适用的关系接口。先验全局算术模数与后验停止各自使用。见 [A-L2.1](../theory/A_L2_ARITHMETIC.md)、[搜索合同](../checks/A_L2_effective_search_contract.md)与 [A-L2.4 §任意有限集及整数](../theory/A_L2_MULTIFREQUENCY.md)。

A-L2.2 与 A-L2.4 先令 $\mathcal L=\{h\in\mathbb Z^m:h\cdot\alpha\in\mathbb Z\}$、$\Gamma=\mathbb Z^m/\mathcal L$。Smith 正规形保留有限扭结。对每个真实原子合并完整 Bessel 质量 $\bar p_{[k]}=\sum_{[h]=[k]}p_h$ 和物理系数 $\bar v_{[k]}=\sum_{[h]=[k]}v_h$，再归一为 $f=\bar v/\bar p$。质量为正，物理系数可以相消。有限周期、自由单频和带扭结的混合闭包遂在同一真实谱像中处理。周期 $q$ 的整窗使 $D_N\le V e^{-p_-\lfloor N/q\rfloor/(4q)}$，周期一第一次更新精确。活动 $-1$ 算作符号坐标。零幅删除，零角并入直流。同实际 $G$ 下的真实标签和共振角色交接 B2。见 [A-L2.2](../theory/A_L2_RESONANCE.md)、[A-L2.4](../theory/A_L2_MULTIFREQUENCY.md)与 [A→B2 接口](../checks/A_to_B2_interface.md)。

对任意固定活动频数 $m$，若非关系差向量满足共同 $\|h\cdot\alpha\|\ge\kappa\|h\|_\infty^{-\sigma}$，并有原稿要求的质量与能量常数，则 A-L2.4 得
$$
D_N^2/V^2=O\left((\log N/\log\log N)^{4\sigma+m-1}\log N/N\right)\quad(V>0).
$$
$V=0$ 时全程零。$V\le\varepsilon$ 可取 $N=0$。否则先认证尾小于 $\varepsilon/2$，再取整窗数使衰减项不超过 $\varepsilon/2$。平方 HS 阈值 $h$ 的范数容差为 $\sqrt h$。共同参数界控制族一致性，维数固定。完整常数、式 (2)–(3) 和退化规则见 [A-L2.4](../theory/A_L2_MULTIFREQUENCY.md)。

## A2.4 边界和整数首达

令 $h\ge0$ 为平方 HS 阈值。实际首达为 $N_{\rm act}(h)=\min\{N\ge0:D_N^2\le h\}$，空集取 $+\infty$。$D_N^2$ 非增，故 $N\ge1$ 的精确证书为 $D_N^2\le h<D_{N-1}^2$。$N=0$ 直接比较 $V^2$。常特征第一次更新即得 $W_g\Pi_S$，$V=0$ 时全程零。周期 $q$ 的受审充分包络在 $0<\varepsilon<V$ 的首充分整数为 $q\lceil(4q/p_-)\log(V/\varepsilon)\rceil$。等号达标，零容差须证精确零。可见 HS 与平方 HS 以 $h=\varepsilon^2$ 换算。若完整 HS 容差小于静态缺口，则无有限解。等于缺口时须证 $D_N=0$，大于缺口时从平方阈值扣除静态平方缺口。

固定任一合法平方包络 $U$，定义 $\widehat U(N)=\min_{k\le N}U(k)$。由实际误差非增，$\widehat U$ 是合法非增包络，且与 $U$ 有同一首充分整数。故用 $\widehat U(N)\le h<\widehat U(N-1)$ 认证首达。已证 $U$ 非增时可直接相邻比较。旧稿对任意非单调 $U$ 直接相邻比较已由真实周期二的包络反例否定。该周期二实际有 $D_N=D_1(e^{-4a^2})^{N-1}$（$N\ge1$），在 $D_1<\varepsilon<V$ 时实际首达为 1，而完整周期包络的首达至少为 2。固定与族常数分别见[已审边界](../theory/A2_edge_and_integer_contracts.md)、[逐式复审](../reviews/eleventh_equation_audit_A2_4_running_min.md)和[对抗复审](../reviews/eleventh_adversarial_audit_A2_4_running_min.md)。

## A2.3-pointwise 固定角的匹配上包络

固定真实圆 $G=I_4$、$x_t=R_{2\pi t\alpha_0}e_1$、$\alpha_0=\sqrt2-1$，相邻拼接和实际读出沿用 A2.2 的各成员合同。令 $M_N=\log N/\log\log N$。当前完整双审给出
$
0<\limsup_{N\to\infty}\frac{N D_N(\alpha_0)^2}{M_N^2}<\infty .
$
有限 Hardy 分母的导数和逐原子的全尾比较给全部充分大整数的上界。固定同一轨道，Pell 频率逼近产生物理原子邻域的一列高通下界，沿无界整数达到同阶。此题接受匹配子序列。旧纯 $O(1/N)$ 在该固定实例失败，A2.1 保留其较普遍参数域的充分界。见[端点上界稿](../theory/A2_single_frequency_endpoint_upper.md)、[当前逐式](../reviews/eleventh_equation_audit_A2_3_endpoint.md)与[当前对抗](../reviews/eleventh_adversarial_audit_A2_3_endpoint_pointwise.md)。

## A2.3-uniform 先固定算术类的可达上包络

保留 A2 的真实单圆、实际 $G=I_4$、初态规则和物理读出。预先固定 $\kappa>0,\sigma\ge1$，且 $\mathcal A_{\kappa,\sigma}=\{\alpha\in(0,1/2):\|q\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa q^{-\sigma}\text{ 对每个整数 }q\ge1\}$ 非空。在同一类中定义
$$
E_{\mathcal A}(N)=\sup_{\alpha\in\mathcal A_{\kappa,\sigma}}D_N(\alpha)^2,\quad
p_j=e^{-2}I_{|j|}(2),\quad J_N=\min\{j\ge1:p_j\le1/N\},\quad
b=\lceil4\sigma\rceil+8,
$$
$$
S(K)=\max_{1\le q\le K}\operatorname{dist}(q\mathcal A_{\kappa,\sigma},\mathbb Z)^{-1},
\qquad U_{\mathcal A}(N)=\frac{S(J_N+b+1)^2}{N}.
$$
对每个正整数 $N$，$E_{\mathcal A}(N)\le C U_{\mathcal A}(N)$。存在无界严格递增整数列 $N_i$，使 $E_{\mathcal A}(N_i)\ge c U_{\mathcal A}(N_i)$。常数可以依赖先固定的类。$N=0$ 单列为 $D_0=V$。算术距离取自正的、达到最小值的类内距离。证明用阶乘质量在 $J_N$ 附近的有限增量给上界，再选取 $S(q)$ 的无界纪录位置和类内达到极小距离的合法角，给对应的 Hardy 高通下界。下界角可以随子序列变动，始终满足同一个 $\kappa,\sigma$。$\sigma=1$ 时 $S(K)\asymp K$，峰值上包络为 $M_N^2/N$。达到极限有效算术常数的类也使用上式；全大整数的同阶下界不由匹配峰值推出。将这类比较用于数值证书时，须有相应的精确类距离或认证区间。见[匹配上包络](../theory/A2_arithmetic_adaptive_peak_envelope.md)、[算术边界](../theory/A2_arithmetic_class_rate_boundaries.md)、[逐式](../reviews/twelfth_equation_audit_A2_3_adaptive_uniform.md)和[对抗](../reviews/twelfth_adversarial_audit_A2_3_adaptive_uniform.md)。

## A-L2.3 两频真尾的局部双审

在 A1 的固定真实守恒双频、两个非零旋转分量及共同频距条件下，$B_{\rm phys}(z)$ 为原 Hardy 比值的实际物理分子。取完整外盘 Cauchy 和在大索引上构造的相异简单零点 $z_k$，置 $\delta_k=\lvert z_k\rvert^2-1$。两个非作者均确认对所有充分大整数 $N$，
$$
D_N^2=(1+o_{\mathcal P}(1))\mathcal S(N),\qquad
\mathcal S(N)=\sum_{\|k\|_\infty\ge K_*}\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2 .
$$
相对余项对固定比较组 $\mathcal P$ 的 $V>0$ 成员一致。零点来自完整谱，固定个数或固定质量带的证书只覆盖各自的有限范围。令 $M_N=\log N/\log\log N$。共同 $\sigma=2$ 类的平方归一化峰值上包络为 $M_N^4/N$，同一固定轨道的无界子序列达到同阶。原 $\kappa=7^{-3},\sigma=3$ 冻结族的最坏可见平方 HS 误差在每个充分大的整数 $N$ 上均为 $M_N^6/N$ 阶；下界可随 $N$ 选取同一族内的合法成员。见[全谱证明](../theory/A_L2_two_frequency_target_tail_remainders.md)和[冻结族双边界](../theory/A_L2_frozen_sigma3_all_integer_envelope.md)。

对原 A1 固定根式轨道，记 $Y_N=ND_N^2/V^2$。双审确认 $\limsup \log Y_N/\log M_N=4$、$\liminf \log Y_N/\log M_N\in[1,2]$，以及 $Y_N/(M_N/\log M_N)\to\infty$。低谷可沿一条可计算整数子序列达到审定的上侧界。读出使用真实下一槽标签 $BZ_t=x_{t+1}$。精确低包络、临界 $O(M_N^4/N)$ 是否成立及其他适用冻结组的显式匹配仍开放。见[端点证明](../theory/A_L2_A1_algebraic_endpoint.md)和[低包络子定理](../theory/A_L2_A1_fixed_orbit_lower_envelope_failover.md)。

开放分支的局部结果和研究版本在[覆盖稿](../integration/I0_COVERAGE.md)保留，当前采用状态以[定理索引](06_THEOREM_MAP.md)为准。
