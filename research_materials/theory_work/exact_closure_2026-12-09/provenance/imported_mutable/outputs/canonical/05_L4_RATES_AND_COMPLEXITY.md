# L4 真实均方率、谱尾与样本复杂度

I0.1 规范工作稿。固定[共同合同](00_OBJECTS_AND_PROTOCOLS.md)的实际核、物理目标和独立单行重启，每步只用一个真实标签。以下均方阈值记 $h$，RMS 容差 $\varepsilon$ 用 $h=\varepsilon^2$。$N$ 同时计新标签、重启和更新。

## 同一真实投影的二阶矩与校准包络

令 $\mathsf C=\mathbb E[\nu\nu^*]$、$Q_0=W_g^*W_g$、$\mathcal T(Q)=\mathbb E[P_w QP_w]$。独立性给 $Q_{n+1}=\mathcal T(Q_n)$、$a_n=\operatorname{tr}Q_n$，损失为 $d_n=a_n-a_{n+1}=\operatorname{tr}(\mathsf C Q_n)\ge0$。均值误差平方 $\|(I-\mathsf C)^N W_g^*\|_{\rm HS}^2$ 是 Jensen 下界。真实的 $Q_n$ 含随机方差并可与 $\mathsf C$ 不交换。

若样本和单位物理一次方向的负矩分别由 $K_\gamma$ 与 $J_\gamma$ 控制，在 $\ker\mathsf C=\{0\}$ 的本卷率定理中使用
$$
H_\delta=(\mathsf C\vee\delta I)^{-\gamma},\qquad
\mathbb E[P_wH_\delta P_w]\preceq H_\delta+(K_\gamma-2)_+\mathsf C .
$$
与 $Q_n$ 迹配对并累加，再对正谱测度取 $\delta\downarrow0$，得全程负矩界 $b_\gamma=a_0[J_\gamma+(K_\gamma-2)_+]$。谱 Hölder 给 $a_n\le d_n^{\gamma/(1+\gamma)}b_\gamma^{1/(1+\gamma)}$，于是
$$
a_N\le R^{\rm raw}_\gamma(N)=b_\gamma(1+N/\gamma)^{-\gamma}.
$$
若已认证实际过程的 $a_m\le U_m>0$，同一负矩常数下可从 $m$ 校准为
$$
R_{\gamma,m}(N)=b_\gamma[(b_\gamma/U_m)^{1/\gamma}+(N-m)/\gamma]^{-\gamma},\quad N\ge m .
$$
$U_m=0$ 时以后恒零。$a_0=0$ 时整个过程恒零，$h\ge a_0$ 可用 $N=0$。在 $0<h<U_m$，校准支的充分整数为
$$
\left\lceil m+\gamma[(b_\gamma/h)^{1/\gamma}-(b_\gamma/U_m)^{1/\gamma}]\right\rceil .
$$
$h\ge U_m$ 可选 $m$。按 R0.4 订正，两支倒幂括号以共同斜率增长。$R_{\gamma,m}$ 严格改善已校准的零起点支当且仅当 $U_m<R_{\gamma,0}(m;a_0)$。与裸支的比较则用 $R^{\rm raw}_\gamma(m)$。在零起点，以裸支所需实数长度减去校准支所需实数长度，差为 $\gamma[(b_\gamma/a_0)^{1/\gamma}-1]$。实数比较与各自整数取整均需保留。见[历史 C0](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md)、[历史 C1](../../inputs/round2/results/C_L3_L4/C1_FINITE_N.md)及 [R0.4](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md)。

## C2 的全阶差分、低谱尾与三个端点

在固定 $p=2d\ge2$、$R_0>0$ 的均匀白化球上，记 $a=2/(p+2)$、$S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C)$。C0 的旧纯幂合法域为 $0<\gamma<2a/3$，样本低谱平方尾有 $A\lambda^a$ 界，物理一次方向用单阶差分。C2.1 对每个有限整数 $k\ge2$ 使用
$$
c_{k,j}=\frac{(-1)^{j-1}(k!)^2}{j(k-j)!(k+j)!}\quad(1\le j\le k),\qquad
c_{k,-j}=-c_{k,j},\quad c_{k,0}=0 .
$$
$\sum_j c_{k,j}j^\ell=\mathbf1_{\{\ell=1\}}$（$0\le\ell\le2k$），所以用实际单位特征作中心差分 $t^{-1}\sum_j c_{k,j}\nu(jte)$，对 $0<t\le\min(R_0,1/2)/k$，一次近似余项由 C2.1 的全 Fock Taylor 尾界为 $O(t^{2k})$，常数显式依 $k$。差分只用于证明，所有随机更新仍用原采样和真实标签。见 [C2.1](../theory/C2_differences.md)。

C2.2 对物理单位一次向量 $g_e$ 以 $t^{-1}\lambda^{a/2}$ 项和 $t^{2k}$ 项平衡，得到
$$
\|S_\lambda g_e\|^2\le\min(1,J_k\lambda^{b_k}),\qquad b_k=\frac{2ka}{2k+1},\qquad0<\lambda\le1 .
$$
全谱段常数 $J_k$ 处理步长截断。对 $\|S_\lambda v\|^2\le\min(1,M\lambda^\beta)$，在 $0<\gamma<\beta$ 的负矩常数可取 $\frac{\beta}{\beta-\gamma}M^{\gamma/\beta}$。应用于样本与实际目标的两条尾得合法内点 $0<\gamma<b_k$，再接真实 $\mathcal T$。见 [C2.2](../theory/C2_spectral_tail.md)。

| 注册端点 | 有限常数与实际均方结果 |
| --- | --- |
| C2.3-old，$\gamma=2a/3$ | 二阶差分 $b_2=4a/5$ 严格覆盖，得到 $a_N\le B_{\rm old}(1+N/(2a/3))^{-2a/3}$。 |
| C2.3-finite，$\gamma=b_k$ | 对任意固定有限 $k\ge2$，用 $b_{k+1}>b_k$ 的谱尾，显式 $B_{{\rm fin},k}$ 给全 $N$ 的纯幂。 |
| C2.3-limit，$\gamma=a$ | 用 C3.2 多项式谱尾的固定指数负矩，在 $a<1$ 处直接取有限常数。同一公式还给 $\gamma=(1+a)/2>a$，因而 $a_N=o((1+N)^{-a})$。 |

这些均为同一实际过程的上界，端点无需附加对数因子。常数代入和阈值取整见 [C2.3](../theory/C2_endpoints.md)。

## C3 的族一致定量结论

对 [L3 卷](04_L3_FULL_RECOVERY.md) 的椭球污染族，C3.2 用全支持的局部体积及允许节点得到两类低谱界，再以 Fock 截断和椭球上多项式的值、导数不等式加强。全支持样本和单位物理一次方向的平方尾分别由 $A\lambda m(\lambda)^{3p}$ 与 $J\lambda m(\lambda)^{3p+6}$ 界住，$m(\lambda)$ 可按实际统一半径认证且为 $O(1+\log(1/\lambda))$。因此每个固定 $0<\gamma<1$ 下，$K_\gamma,J_\gamma$ 只依赖 $p,\eta_0,s_\pm,\gamma$。结合 $a_0\le A_0$，对族内每个分布、实际系统和所有 $N\ge0$，C3.3 给
$$
 a_N\le A_0H_\gamma(1+N/\gamma)^{-\gamma},\qquad H_\gamma=J_\gamma+(K_\gamma-2)_+ .
$$
$0<h<A_0$ 时可取 $N=\lceil \gamma[(A_0H_\gamma/h)^{1/\gamma}-1]\rceil$，对任一固定分布还能按真实初值 $a_0$ 校准。$\eta_0,s_-,A_0$ 的限制对应 C3.4 的实际反例。缩放 $G$ 会同时影响物理能量和表示。见 [C3.2](../theory/C3_spectral_conditions.md)、[C3.3](../theory/C3.md)与 [C3.4](../theory/C3_boundaries.md)。

## C1.X 与 C2.4 的单位盘有限样本认证

固定 $A_1=0,A_2=-1,G=I_2$，白化盘半径 1，$a_0=1$。旧 C1 的固定菜单和认证起点有 56 条有理整数回执。C1.X.1–.2 冻结旧公式及 $U_0=1,U_1=0.86787945,U_2=0.71356243$，在全部 $0<\gamma<1/3$ 上优化。$m=2$ 支在共同定义域支配其余旧校准支。对两个阈值，倒指数参数 $1/\gamma$ 的证明按合法开端、正部折点和内部严格凸区分段，给唯一内部最小点。用全域界排除前一整数，用合法指数认证达标整数。更换 $U_2$ 有单独的版本。见[连续证明](../theory/C1_continuous_envelope.md)与[旧菜单独立复算](../../inputs/round2/results/checks/c1_independent_certificate_check.json)。

| 均方阈值 $h$ | 旧菜单首充分数 | 旧连续首充分数 | C2 新锚点首充分数 | 真首达 $N_{\rm true}$ |
| --- | ---: | ---: | ---: | ---: |
| $1/2$ | 349,290,431 | 349,270,773 | 4 | 4 |
| $1/4$ | 5,629,989,288 | 5,611,171,495 | 8 | 8 |

C1.X.3 的真实转移以角频与实坐标两种形式外向计算，并控制积分、矩阵截断 和双通道传播尾。第一行 $a_3\in[0.585737166048,0.585737166049]$、$a_4\in[0.483846180484,0.483846180485]$。第二行 $a_7\in[0.287849897054,0.287849897055]$、$a_8\in[0.247272149034,0.247272149036]$。单调性和这四个区间给 C1.X.4 的精确充分及必要数。C2.4 把 $a_4,a_8$ 的上端作为同一真实过程的新锚点，与旧连续包络逐点取小。认证的实数充分长度也严格改善。旧连续充分数是真首达的约 $8.73\times10^7$ 倍和 $7.01\times10^8$ 倍。差距来自谱尾、统一负矩、Hölder 和标量包络的松弛。两个新锚点的等号结果属于这两个单位盘阈值。见[真实二阶界](../theory/C1_true_error_bounds.md)、[精确首达](../theory/C1_efficiency_gap.md)、[证书](../checks/C1_true_first_hit.json)与 [C2.4](../theory/C2_constants_finite_N.md)。

## C2.6 的真实全整数尺度与可达振荡

对每个固定偶数 $p\ge2$、$R_0>0$、同一实际均匀白化球和非零物理一次目标，先由球旋转等变性把各个实际读出行归到单位一次方向 $g$，真实 $a_N$ 等于 $a_0$ 乘同一标量过程。令 $(\lambda_j,v_j)$ 为 $\mathsf C$ 在该一次径向块的降序谱，$q_j=|\langle g,v_j\rangle|^2$，$M_N=\log N/\log\log N$。对足够大的全部整数 $N$，置 $j=j(N)$ 使 $\lambda_j\ge1/N>\lambda_{j+1}$。受审式为
$$
\begin{aligned}
a_N/a_0
  &=\big[1+O_{p,R_0}(1/\log M_N)\big]\mathcal B(N),
 &\quad\mathcal B(N)&=\sum_i q_i e^{-2N\lambda_i},\\
\mathcal B(N)&\asymp_{p,R_0} j^{p+1}\big(\lambda_j e^{-2N\lambda_j}+\lambda_{j+1}\big),\\
 c_{p,R_0} M_N^{p-1}\log M_N/N&\le a_N/a_0\le C_{p,R_0}M_N^{p+1}/N .
\end{aligned}
$$
上包络沿 $N=\lceil1/\lambda_j\rceil$ 可达，下包络沿 $N=\lceil2\log j/\lambda_j\rceil$ 可达。中间整数由中间一行的同谱尺度给出。$j\asymp M_N$。最后一行的下界给出真实样本数的必要条件，上界给出充分条件。在指定子序列上各自同阶。纯幂上确界为 1 且不取到。$B=0$ 时误差恒零，所有比例式均要求 $a_0>0$。

证明先用 Jacobi 径向谱得到 $\lambda_{j+1}/\lambda_j\asymp j^{-2}$、$q_j\asymp\lambda_j j^{p+1}$，再用全角谱定比带计数和真实二阶注入控制方差，最后把折扣／连续比较落到各整数。Jensen 一阶均值平方提供下界。达到下包络还需要审稿确认的实际二阶方差余量。相关累计结果为
$$
\sum_{n<N}a_n\sim \frac{a_0}{R_0^2(d+1)(d!)^2}\left(\frac{\log N}{2\log\log N}\right)^{p+2}.
$$
注册主稿保留了早期端点部分的字节，完整结论见[新增上下包络证明](../checks/C2_pointwise_radial_lower_envelope.md)、[逐式审查](../reviews/tenth_equation_audit_C2_6_true_envelopes.md)、[对抗复核](../reviews/tenth_adversarial_audit_C2_6_true_envelopes.md)和[累计首项](../theory/C2_cumulative_leading_term.md)。有限样本的同物理对照在上节。
