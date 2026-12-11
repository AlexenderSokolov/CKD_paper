# P1 综合传播误差 v01 非作者逐式审阅

**判定。** 接受冻结稿第 9–16 行的完整强迫差恒等式、式 (1)、式 (3) 的有限围道上界，以及式 (4) 在各项合法取界时的完整差上界。式 (2) 接受为有限条件界。其衰减结论要求同一预算下存在整数 $K$ 使 $\mathfrak m_{T,L,K}\to0$。接受第 115 行在 B1 自身固定非零单频圆上的比较，含 $c\log K_{\rm orb}=1/2$。第 56 行需补写尺度与算术的配对条件。尺度勘误 v02 的线性常数、截止量词和全尾接口需按 §4 修订。BP.2 的任意慢算术、其余增长比较和同对象物理下界仍开放。

审阅身份为本 P1 稿的非作者，独立重建以下公式。作者 @quartz。审阅对象是交接目录中的冻结稿，实测 SHA-256 为 §7 首行所列，与作者清单及 @pulsar 旧回执一致。旧回执绑定作者提交 `e2931a4722d87f4a66cd5f9cecbf888fab0e6b63`、基线 `6004e0199e28be877ad0c91f58640f66c2473783`，范围为有限包络和指定 B1 比较。原题 BP.2 摘要的 SHA-256 为 `222df52f488cfc78d13573773f54067fa42a01a7887342b1318b242fbf27f734`。以下“原稿行号”均指 §7 同一原稿哈希。逐式判断沿任务卡 §6.2、§7.3，交接计划 §4、导读 §3 和建议审查 MP04、MP15 的范围。

## 1. 完整强迫差与真实预解

**原稿第 7–16 行。接受。** 固定同一紧致有限频实值 AR(2)、实际 $G\succ0$、相邻初态与 $y_t=Bz_t$。核 $q_{ts}=K_{ts}/K_{ss}$，$K_{ts}=\exp(z_t^\top Gz_s)$。$Q_{ts}=\mathbf1_{s\le t}q_{ts}$，$Z_t=\sum_{s\le t}q_{ts}$，$A=D_Z^{-1}Q$，$M=I-A$。因 $q_{tt}=1$，标签头为 $A-D_Z^{-1}$，预测头为 $A$。单位增益和每前缀零预测给 $r^{(0)}=y$、$r^{(j+1)}=Mr^{(j)}+D_Z^{-1}y$。末槽只读 $T-1$ 个过去标签，分母仍含对角。用 $P_T$ 表示实际轨道的采样映射，$F_{j+1}=F_j-\mathcal A F_j$，其中 $\mathcal A$ 用同一核在实际相位闭包上作 Haar 行归一。相减得
$$
\rho^{(j+1)}=M\rho^{(j)}+H^{(j)},\qquad
H^{(j)}_t=\frac{y_t+\sum_{s\le t}q_{ts}\big[(\mathcal A F_j)(\theta_t)-F_j(\theta_s)\big]}{Z_t}.
$$
初差为零，按时间和层次保留有符号乘积即得原稿第一式。$Q$ 是单位下三角，$A r^*=D_Z^{-1}y$ 给 $r^*=Q^{-1}y$。移去此固定点得 $r^{(L)}=M^Ly+r^*-M^Lr^*$，减同一个 $F_L(\theta_T)$ 得原稿第二式。两种表示都含实际对角驱动。$L=0$ 时 $\rho=0$，$T=1$ 时 $M_{11}=0$ 且 $r_1^{(L)}=y_1$，零物理目标给零差。依据为有序强迫 §2 与三角预解 §1。

**原稿第 22 行、第 64–71 行。接受，建议消除重名。** 令 $\xi_t=K_{tt}^{-1/2}$，$w_t=G^{1/2}z_t$，$f_t=\xi_t\Phi(w_t)$。则 $\|f_t\|=1$，$\widetilde A_{ts}=\mathbf1_{s\le t}f_t^*f_s/Z_t$。对一个实际输出 $y_t=a^\top w_t$，取 $U^{[s]}=\xi_s^2\partial_a\Phi(w_s)$，或其向实际特征闭包的正交投影。核的一阶方向导数给 $\sum_{s\le t} f_t^*U^{[s]}=Z_t b_t$，$b_t=\xi_ty_t$。真实下三角预解 $g=(I+p\widetilde A)^{-1}b$ 因而满足
$$
 (Z_t+p)g_t=f_t^*\left(\sum_{s\le t}U^{[s]}-p\sum_{s<t}g_sf_s\right).
$$
括号中的状态即 $H_t$，于是 $H_1=U^{[1]}$、$H_{t+1}=B_tH_t+U^{[t+1]}$、$u_T=g_T$，其中 $B_t=I-pf_tf_t^*/(Z_t+p)$。这也固定了复数内积的方向。原稿在第 64 行将 $P_t$ 用作投影，$t=T$ 时易与第 13 行的采样映射混淆。最小修法是将第 64–82 行的投影记为 $\Pi_t=f_tf_t^*$。公式与对象均可保留。依据为三角预解式 (2)–(3)、联合有限驱动式 (3)、(6) 前的实际储存递推。

对有限 $T$，层传播谱由下三角对角 $1-1/Z_t\in[0,1)$ 给出。令 $\omega=p/(1+p)$，由 $(I-\omega(I-\widetilde A))^{-1}=(1+p)(I+p\widetilde A)^{-1}$ 和 $d\omega/\omega=dp/[p(1+p)]$ 得 $L$ 阶系数为
$$
 \frac1{2\pi i}\int_\Gamma (1+1/p)^L u_T(p)\frac{dp}{p}.
$$
$\omega=e^{i\vartheta}$ 对应 $p=-1/2+(i/2)\cot(\vartheta/2)$，故原线向下。每个坐标回原单位时乘 $\xi_T^{-1}$，最后取欧氏范数。

## 2. 原线中心、肩部及中段

**原稿第 24–37 行，式 (1)。接受。** 条件为 $L\le T\log T$、$1\le R\le U=\sqrt L\le V=\min(L,T^{1-c_0})$，中段使用固定系统及同一合成预算下的常数与 $K\ge2$。在非深区，充分大 $T$ 时 $T^{1-c_0}/\sqrt{T\log T}\to\infty$，而 $L\ge\sqrt L$。小整数若切点不合序，使用 §5 的有限递推。

- 原线中心 $|v|\le R$ 保留有向积分。在 $p=-1/2+iv$ 上 $|1+1/p|=1$，写 $\omega=e^{i\theta(v)}$ 则 $\theta'(v)=1/[p(1+p)]$。对 $e^{-iL\theta(v)}$ 分部积分，边界振幅正比于 $(1+p)u_T(p)$，大小 $\le C(1+R)$，导数大小 $\le C(1+|v|)$。中心源式 (1) 的 $|u_T|+|\partial_vu_T|\le C$ 用的是同一实际驱动、连续乘积界和 $Z_t\asymp t$。中心源式 (2) 遂给 $C(1+R^2)/L$。
- 将原线正负两段 $R\le |v|\le V$ 移至虚轴。矩形避开 $0$ 和全部可能极点 $-Z_t$。若以从左至右为连接线正向，原线积分等于移轴积分加四条有向连接线，其在 $+R,-R,+V,-V$ 的符号依次为 $-,+,+,-$。在 $U$ 分段只为估计，若分别变形则相邻段在 $+U$、$-U$ 各自相消。允许 $R=U$、$U=V$ 和全部重合，零长段的竖线贡献取零。
- 对 $v>0$，虚轴系数模为 $(1+v^{-2})^{L/2}$，故在 $[R,U]$ 用 $e^{L/(2R^2)}$，在 $[U,V]$ 用 $e^{1/2}$。联合有限驱动式 (6) 在虚轴的每一侧以 $dv/v$ 积分，三项依次为 $(\eta_K+e^{-s_K})\log(b/a)$、$e^{Cs_K}(a^{-1}-b^{-1})$、$e^{Cs_K}D(JK)(b-a)\log(2T)/T$，正好构成 $B_{T,K}(a,b)$。这里保留正指数。建议审查 MP04 对负指数替代及所谓 $O(R^2/L)$ 的否定与本式一致。
- 对端线 $p=x+iv$，$-1/2\le x\le0$，
  $|1+1/p|^L\le\exp((x+1/2)L/v^2)$。右条带给 $|u_T|\le CT/(T+|p|)$，再用 $|p|\ge|v|$。将指数对 $x$ 积分后，每条端线界为 $CE_{T,L}(|v|)$，其中
  $E_{T,L}(v)=\frac{T}{T+v}\frac{v}{L}(e^{L/(2v^2)}-1)$。
  四条端线两两以 $E(R),E(V)$ 计入，同一固定常数吸收系数 $1/(2\pi)$ 及正负两段。

**原稿第 39–56 行，式 (2)。条件接受。** $\mathfrak m$ 是联合有限驱动式 (9) 的括号，采用该式同一 $A_0,J,C$，$s_K=K\log(K+2)$。记 $m=\mathfrak m$，当 $0<m<e^{-1}$，设 $g^2=\log(1/m)$、$R=\sqrt L/g$。由 $m\ge L^{-1/2}$ 有 $1<g^2\le(\log L)/2<L$，故 $1\le R\le U$。两段 $B$ 合计为 $B(R,V)$。分别用 $\log(V/R)\le\log(2L)$、$R^{-1}=g/\sqrt L$、$V-R\le V$ 得 $B(R,V)\le gm$。乘最大放大因子 $e^{g^2/2}=m^{-1/2}$ 得 $g\sqrt m$。对 $v=R,V$，$e^z-1\le ze^z$ 给
$$
 E_{T,L}(v)\le \frac{e^{g^2/2}}{2v}\le \frac{g}{2\sqrt{Lm}}\le\frac{g\sqrt m}{2}.
$$
中心项为 $C(L^{-1}+g^{-2})$，与原式 (2) 一致。沿合法路径 $m\to0$ 时各项趋零。若 $m\ge e^{-1}$，式 (1) 仍可在合法切点使用。有限认证可用任意可外向核验的 $m$ 上界代替 $m$，以该上界重算 $g,R$ 并保持条件；$\eta_K$ 可由预算内具体合成的误差上界控制。

## 3. 两支外尾与半圆有限证书

**原稿第 60–62 行。接受。** 对 $V=T^{1-c_0}$，外壳 §1 的绝对积分界为 $CT^{-c_0}(1+\log T)$，只在该源的固定系统阈值后调用。原线上系数模为一，外壳界适用于各层深度。阈值前可用式 (3)。对任意 $V\ge1$，右半环以 $-1/2$ 为圆心，内半径 $V$，排除 $p=0$ 及 $-Z_t$。闭合边界为原线上向下的两条外段、远半圆由下向上、内半圆由上向下。固定 $T,L$ 先让远半径趋于无穷，因 $u_T=O_T(|p|^{-1})$ 且其余系数为 $O_L(|p|^{-1})$，远半圆积分趋零。故原外射线有向和等于内右半圆由下向上。此等式成立后才在弧上取绝对值，依据为带符号外尾 §3。

**原稿第 64–99 行，式 (3)。接受。** 记 $p(\varphi)=-1/2+Ve^{i\varphi}$。$|Z_t+p|^2=(Z_t-1/2)^2+V^2+2(Z_t-1/2)V\cos\varphi$ 给第 73 行的下界 $d_t^2$。$B_t$ 在 $f_t$ 方向及其正交补的乘子分别是 $Z_t/(Z_t+p)$ 和 $1$，且 $\partial_\varphi B_t=-Z_t p' f_tf_t^*/(Z_t+p)^2$，$|p'|=V$。这给第 76–79 行的 $a_t,b'_t$ 及 $h_t,j_t$，其中 $U_*$ 可由紧轨道上方向导数范数取界。因实际驱动独立于 $p$，以 $H_1'=0$ 归纳得 $\|H_T\|\le h_T$、$\|\partial_\varphi H_T\|\le j_T$。再对 $u_T=f_T^*H_T/(Z_T+p)$ 用商法则，得第 85–87 行的 $H_{\rm arc},D_{\rm arc}$。这些式子在 $T=1$ 的空更新情形也成立。

每个角区间以实际前缀三角回代外包 $|u_T(p(\varphi_i))|$，得 $U_i$。对区间内任一点，$H_{\rm arc}$ 和 $U_i+D_{\rm arc}\Delta_i/2$ 都是上界，故可取其最小值。$|dp/p|\le V/(V-1/2)d\varphi$，$|1+1/p|^L\le\exp(L/(V-1/2))$，合得式 (3)。给定可外向计算的物理前缀，$d_t>0$ 保证回代与网格可取到所需精度；证书成本依系统和整数对变化。

**原稿第 101 行。接受 $V=L$ 的联合趋零。** 此时式 (3) 的前因子至多 $e^2/\pi$。若 $U_i-|u_T(p(\varphi_i))|\le\epsilon$，且 $D_{\rm arc}\max_i\Delta_i\le\epsilon$，区间上界与每点 $|u_T|$ 的差在 $[0,2\epsilon]$ 内。弧长参数区间长为 $\pi$，故所述求和误差为 $[0,2\pi\epsilon]$。对每个固定内角，可取 $0<k_\varphi<\cos\varphi$ 使充分大 $L$ 时 $\Re p\ge k_\varphi|p|$。带符号外尾式 (2) 给任意独立整数 $T,L\to\infty$ 时逐点衰减，右条带给闭区间上的常数支配，端点可排除于逐点判断。支配收敛再配合 $\epsilon\downarrow0$ 得原结论。此分支给逐对整数可取的上界和固定系统的联合趋零，跨系统速率仍无依据。

## 4. 尺度勘误及作用范围

**冻结稿首处需要补足的尺度说明是第 56 行，关联第 42–44 行的 $\mathfrak m$。** 保留式 (1)–(4) 的有限形式和第 115 行的专门比较。将第 56 行关于两类度量的句子补为以下同预算配对。$D(k)$ 在实际相位闭包上合并角色，用最短环境词长，排除平凡角色。设 $x=\log\log L$、$X=\log\log T$、$\Phi(k)=\log\log(e+D(k))$。先固定 $\eta_K$ 所用 $A_0$，再用联合有限驱动式 (6) 同一预算给出的整数 $J$。

| 度量与合成界 | 足以使 $\mathfrak m\to0$ 的配对 |
| --- | --- |
| 每个固定实际 SPD，$\eta_K\le Ce^{-b\sqrt K}$ | $\Phi(k)=o(\sqrt k)$，取 $K=\lceil Ax^2\rceil$ 且 $b\sqrt A>1$。若使用 M1 严格常数域 $\kappa=\limsup\Phi(k)/\sqrt k$，取 $\kappa'>\kappa$ 和 $A$ 同时满足 $b\sqrt A>1$、$\kappa'\sqrt{JA}<1$，可选条件为 $\kappa\sqrt J<b$。 |
| 联合有限驱动 §1 的分离椭圆、耦合圆两类，$\eta_K\le Ce^{-b_0K}$ | $\Phi(k)=o(k)$，取 $K=\lceil A_1x\rceil$ 且 $b_0A_1>1$，源稿留 $b_0A_1>3$。若使用固定的严格正余量及 $\kappa_1=\limsup\Phi(k)/k$，要求 $b_0A_1>1$、$\kappa'_1 JA_1<1$，其中 $\kappa'_1>\kappa_1$，可选条件为 $\kappa_1 J<b_0$。此处是对同一中段式的代数核对。 |

在两种所选尺度上，首项的合成部分分别受 $\exp(x-b\sqrt K)$ 和 $\exp(x-b_0K)$ 控制。$s_K/x\to\infty$ 压住 $e^{-s_K}\log(2L)$，而 $s_K=o(\log L)$ 压住第二项。非深区有 $x\le X+o(1)$、$V/T\le T^{-c_0}$，且 $Cs_K=o(\log T)$。若 $\Phi(JK)\le(1-\delta)X$，则 $\log D(JK)\le(\log T)^{1-\delta}$，第三项随之趋零。合成界的常数依固定系统和预算，保留一般度量 $b$ 的非有效性。尺度判断给充分域，原稿式 (2) 只消费 $m$ 的上界。

原冻结对数路径 (ii) 有 $x=\log X+o(1)$、$V=L$；固定幂路径 (iii) 有 $x=X+\log\beta+o(1)$，且 $\beta=1-c_0$ 时取 $\min(L,T^{1-c_0})$，保留系数和取整。同理，在原源稿已声明的多对数路径上，可按 $x\le\log X+O(1)$ 使用相应三重对数充分条件，全程仍需核验同一 $D(JK)$。全尾 (iv) 的固定点门槛和深尾必须另用 §5 的统一于 $L$ 的上界。

对尺度勘误 v02 的引用，需保留以下修订。

| 勘误首处 | 核对与最小修法 | 对冻结综合稿的影响 |
| --- | --- | --- |
| v02 第 15–19 行及 §4 | 接受撤销旧审对一般度量原稿第 123 行的质疑。原稿 §1 明用 $o(\sqrt k)$，与 $K\asymp x^2$ 配对。v01 的 $k^{3/4}$ 模型违反该前提。 | 补足第 56 行的引用条件，综合界无需改式。 |
| v02 第 21 行，复见第 40、93 行 | 线性合成的采样尺度 $JK\sim JA_1x$，首个公式应将 $\kappa_1\sqrt J<b_0$ 改为 $\kappa_1 J<b_0$。平方根合成仍用 $\kappa\sqrt J<b$。这些条件判定严格余量的代数窗口，临界等号的次阶可行性另议。 | 仅影响由 $m$ 推出的算术充分域。特殊类原有 $o(k)$ 和 B1 多项式情形保留。 |
| v02 第 55–59 行 | 第 56 行上界只用于衰减充分条件。若要说明第 57 行高侧的显式第三项失去衰减，须另用 $V\ge1$ 给 $\log(\mathrm{T3})\ge\log D(JK)-\log T$，在 $\Phi(JK)\ge(1+\delta)X$ 的子序列才足够。第 59 行仅列 $K\ge K_{\min}$ 和算术界，遗漏 $Cs_K$ 的上端支出。例如固定周期轨道的 $D$ 有界，取 $K=L$ 可满足这两条，$e^{Cs_K}L^{-1/2}$ 却发散。最小修法为明确选定表中 $K$，或加 $Cs_K=o(\log L)$。 | 影响对第 42–44 行的趋零检验。显式中段包络失效时，实际有向积分与物理差仍待判。 |
| v02 第 68 行、91 行 | 第 68 行的模型应写 $\Phi(JK)\asymp x^{2\gamma}$。单凭 $o(k)$ 无法保证二次尺度的检验，取 $\gamma\in(1/2,1)$ 才给所述模型失效。第 91 行应直接调用固定点和深尾的全尾量词，(ii)、(iii) 的并不能覆盖 (iv)。 | 影响外推范围，不改变原稿第 113 行已单独调用深尾的合法包络。 |

## 5. 原单位完整包络与后备分支

**原稿第 103–113 行，式 (4)。接受。** $I_L(P)$ 由 Haar 源 §5 的点值界控制 $\|F_L(\theta_T)\|_2$。可取该节 $P=\lceil\log(2L+1)/(2b_{\rm strip})\rceil$ 得趋零。有限固定点补项可对同一前缀算 $r^*=Q^{-1}y$，再对 $r_T^*-(M^Lr^*)_T$ 取原单位欧氏范数外包。若走稳定路径，固定点源式 (5) 本身包的是传播后的 $\widetilde M^L\widetilde r^*$。第 105 行的最小澄清是加上未传播的真实固定点项。例如逐分量可取
$$
 \mathcal F^{(j)}_{T,L}
 =\xi_T^{-1}\left(2|\widetilde r^*_{T,j}|
      +C_j[T^{-1/4}+\zeta_{T,j}(1+\log_+(1/\zeta_{T,j}))]\right),
 \qquad
 \zeta_{T,j}=\frac1T\left(\sum_{t<T}Z_t^2|\widetilde r^*_{t,j}|^2\right)^{1/2}.
$$
零 $\zeta$ 时该乘积取零。固定点源由真实物理读出的投影能量给 $\widetilde r^*_{\cdot,j}\in\ell^2$，故 $\widetilde r^*_{T,j}\to0$，且 $\zeta_{T,j}\to0$，上界对 $L$ 一致衰减。取各分量包络的欧氏范数后，分别对中心、外尾、Haar 与固定点项用三角不等式，得式 (4)。其中 $\mathcal C,\mathcal T$ 在归一化坐标，$\mathcal F_{T,L}$ 和 $I_L(P)$ 已在物理单位。

对一般有限 $T,L$，可取每层真实 $H^{(j)}$ 逐槽范数上界 $F_t$，前代 $R^{(0)}=0$、$R^{(j+1)}=F+|M|R^{(j)}$，给同一 $\rho_T^{(L)}$ 的有序非负后备界。也可在实际前缀直接计算式 (4) 所需的有限项；使用解析常数的分支，数值认证需要这些常数的外包。深尾式 (1) 包的是 $\|r_T^{(L)}-r_T^*\|_2$，因此须加 $\|r_T^*\|_2+I_L(P)$ 才能对同一 $\rho$ 取最小合法上界。沿 $L>T\log T$ 它给联合衰减。固定 $T$ 的全尾用 $\|r_T^*\|_2$ 作门槛，深尾式按容差给出以后所有 $L$ 的求解余量；若要求 $\rho$ 的全尾，还可在充分大层数后一并用 Haar 上界。$T=1$ 或 $L=0$ 用 §1 精确式。

## 6. 与 B1 的同对象比较与证据范围

**原稿第 115 行。接受指定的取整对数路径。** 固定 B1 自身的实际白化纯单频圆，能量为 $x_{\rm circ}>0$，非零物理振幅 $U_{\rm lab}$，并保留 B1 给定的多项式小除数条件。$q_{ts}=e^{-x_{\rm circ}}e^{x_{\rm circ}\cos(\theta_t-\theta_s)}$，行归一消去同一因子，得到 B1 的同一个 $A$。Haar 归一使实际物理谐波的特征值为 $I_1(x_{\rm circ})/I_0(x_{\rm circ})$，故 $F_L(\theta_T)=q^Ly_T$，其中 $q=1-I_1/I_0\in(0,1)$。于是原稿 $\rho_T^{(L)}$ 与 (B1.3) 左边所取范数的向量完全一致。用 B0 式 (B0.2) 的 $F\ge\|U_{\rm lab}\|e^{2x_{\rm circ}}>0$，且 B1 的 $K_{\rm orb}>3$。

取 $L=\max(1,\lfloor c\log T\rfloor)$、$c>0$，此时最终 $V=L$。原稿 $K=\lceil A'_0(\log\log L)^2\rceil$ 的 $b\sqrt{A'_0}>3$ 给合成首项充分余量。还需逐项用 $s_K/\log\log L\to\infty$、$s_K=o(\log L)$ 以及 $D(JK)\le C(JK)^\sigma$，故 $e^{-s_K}\log(2L)\to0$、$e^{Cs_K}L^{-1/2}\to0$ 和 $e^{Cs_K}D(JK)L\log(2T)/T\to0$。合并式 (2)、(3) 和 §5 的两个补项，式 (4) 上界趋零。B1 同一传播上界由 $S_L(K_{\rm orb})\ge K_{\rm orb}^{L-1}$ 给
$$
 \frac{F S_L(K_{\rm orb})}{\sqrt T}
 \ge \frac{F}{K_{\rm orb}^2}T^{c\log K_{\rm orb}-1/2}
$$
于充分大 $T$ 成立，临界斜率也保留正下界。于是 $c\log K_{\rm orb}\ge1/2$ 的整段比较成立。对任一固定 $0<\varepsilon<F/K_{\rm orb}^2$，新传播证书最终达标，B1 传播上界在这些整数对上仍超出容差。若比较实际残差 $\|r_T^{(L)}\|_2$ 的充分证书，新界再加同一 $q^L\|U_{\rm lab}\|\to0$，结论仍成立。

有序强迫 §4 的旧短区结论继续按其条件使用，即 $1\le L\le a\log T$、$0<a<1/(16(q_{\max}/q_{\min}))$，同一 $F>0$ 下的阶乘界最终严格低于 B1。两段以外的增长比较、实际误差的匹配下界和最优整数深度未由上述推导解决。

**原稿第 119 行。** 已读的封存区间给常值真实系统 $(T,L,R,V)=(16,16,1,4),(196,196,7,14),(400,400,19,20)$。省去端线时，第二组的有向和变号，第一、三组的模被低估。第 119 行的“$L=16,400$”宜写为“$L=16$ 与 $L=400$”以免误读为一个深度。这些区间只支持有限端线护栏，式 (1)–(4) 的判定来自上面的解析核对。

## 7. 实读文件与 SHA-256

$H$ 为当前交接目录，$W$ 为其中源材料的冻结工作目录，$R$ 为该工作目录下此次续研输出目录。下表路径可直接打开，哈希按交接副本的实际字节计算。原稿 (1)–(4) 与未编号式一律绑定首行。对抗回执的角色、提交与原稿哈希仅用于版本同一性核验。

| 用途 | 路径 | 实测 SHA-256 |
| --- | --- | --- |
| 稿件 | [R/P1/proof_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/proof_v01.md) | 29f3a333907ea34d443e92f28f865c726a9c821834a0ef0d3a9e7a45e0ad051e |
| 清单 | [R/P1/manifest_v01.json](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/manifest_v01.json) | 8359455a75701007f06aca390ee6a6ace907c88aa30cd8e5c5e6ded11a539b61 |
| 对抗回执 | [R/reviews/P1-composite-v01/adversarial_audit-pulsar/receipt.json](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/reviews/P1-composite-v01/adversarial_audit-pulsar/receipt.json) | 1b395148d27081686055576eb59573875979b0a2e22f4c50df6af471dfc5b33a |
| 对抗笔记 | [R/reviews/P1-composite-v01/adversarial_audit-pulsar/review_note.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/reviews/P1-composite-v01/adversarial_audit-pulsar/review_note.md) | c4b4350ffa785693a88a4ca96020017ae862074ff58b596280b7ca6e1dcf41ab |
| 尺度勘误 | [R/P1/basalt-audit/block1_reconciliation_v02.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/basalt-audit/block1_reconciliation_v02.md) | 62f68448209a6802150a37c2284e573b70bf1587ab2c09b0b1a236fb2173dc11 |
| 尺度旧审 | [R/P1/basalt-audit/block1_reconciliation_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/basalt-audit/block1_reconciliation_v01.md) | a8d7a3c4e786e67f9c7a31bf4bc56b89f29aca675b073c7e4c95d0f7dcd69575 |
| 缺口 | [R/P1/gap_analysis.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/gap_analysis.md) | 53d20bb3b5d0a6012e1bc4437bf7019c88e858031d40a00509bc385bb4764073 |
| 肩部 | [R/P1/shoulder_bound_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/shoulder_bound_v01.md) | ad7cb672d2636ea8dc75177f65e4e939a28452c3ff2eaf1aec32311301f16d42 |
| 护栏 | [R/P1/checks/shoulder_connectors_result_v01.json](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/P1/checks/shoulder_connectors_result_v01.json) | 24ae094187e75af6103e3807357c07cb4324ee138884e60ea07ed08530fff6c4 |
| M1 | [R/M1/strict_type_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/swarm_continuation/swarm_218348f6-2cc9-4086-a85f-464f4af90266/M1/strict_type_v01.md) | 6dcf22003cbffb255c8668bba76195b7a8c6c9b64b86fbec2a954d7d085c810f |
| 计划 | [H/02_RESEARCH_PLAN.md](../../02_RESEARCH_PLAN.md) | 26e4ff82489782ea0c6811a87f4b71a76d80d284f1c9bb7c521cd7fe0241dfa1 |
| 导读 | [H/05_SOURCE_GUIDE.md](../../05_SOURCE_GUIDE.md) | e1daa52c76fdb0d3a24fb15f8673af23e1c495f22de278131c26354766d2e181 |
| 旧建议审查 | [H/sources/review/mp_review.md](../../sources/review/mp_review.md) | 0c15c0ef0b8030f22c76c48495caba7e00826e2bc563aafd7430f72023641aae |
| 背景 | [H/sources/background/03_M1_P1_CONVERGENCE_AND_PROPAGATION.txt](../../sources/background/03_M1_P1_CONVERGENCE_AND_PROPAGATION.txt) | 495578f45486eb931f3f4b9c4c86468ae933e81d04cb3869030e292b65ee2e8b |
| 合同 | [W/tasks/B_DEPTH_ALL_REMAINING.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |
| 有序强迫 | [W/outputs/theory/B_PROPAGATION_FORCING.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| 三角预解 | [W/outputs/theory/B3_metric_prefix_to_terminal.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B3_metric_prefix_to_terminal.md) | 6e0b0105dfed16a085addc8bc1ac4b26f6c6b5c211af03dcb74d30a550bf99b0 |
| Haar | [W/outputs/theory/B_METRIC_ORBIT.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| 固定点 | [W/outputs/theory/B3_matchedrow_residual_stability.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/theory/B3_matchedrow_residual_stability.md) | 004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96 |
| 旧 B1 | [W/inputs/round2/results/B_exact_depth/B1_orbit_propagation.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a |
| 旧 B0 | [W/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) | f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c |
| 联合有限驱动 | [W/outputs/continuation_20261209/run08/joint/finite_drive_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) | 4923c1b96a6d141e2948855b8e7a645be3199bf3de1eefc519ed794e97e71437 |
| 一般度量合成 | [W/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) | e409e7f032d32dfe322f373beec7b6d60c4a1d7b04ecde41f90a77733a243382 |
| 中心 | [W/outputs/continuation_20261209/Buniform/central_arc_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/central_arc_v01.md) | 60d21d63dd23ca54ef5d0fe359f53387378d25170b9c692fba0a65c9a1637db0 |
| 外壳 | [W/outputs/continuation_20261209/Buniform/outer_shell_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/outer_shell_v01.md) | 63149ff28c31834c1267dfa8938e5580833756d7c3b3e3764223cc3a922e324b |
| 深尾 | [W/outputs/continuation_20261209/Buniform/deep_loglog_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniform/deep_loglog_v01.md) | 7fa726068ab65ff8005902d41f78ddab693dd8ee113437a6180f85bf08f21716 |
| 带符号外尾 | [W/outputs/continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/Buniversal_finish/signed_linear_tail_v01.md) | 2a6eb6238601ff4f05ce4e1b2ae0dee2cf25aa8d067b8b5150e5282a4b0a2718 |
| 第八轮勘误 | [W/outputs/continuation_20261209/run08/integration/erratum.md](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/integration/erratum.md) | e1253d47b5458ff6bf12300970369322fa3e4c72791a79aaa78d0c2b17401832 |

