# S1 秩一常数型入口与有限因子的推广 v01

**作者**　本轮撰稿人 chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23。本文为新推广，待非作者复核。采用切向圆盘稿的结论及证明接口，保留该输入的待审状态。

**命题。** 固定一个真实守恒有限频 AR(2) 系统，实际相位闭包为 $X=\mathbb T\times\mathbb Z/p$，$p$ 为固定正整数。真实步进 $\Omega=(\omega,s)$ 中 $s$ 生成有限因子，$\omega$ 满足 $\|k\omega\|_{\mathbb T}\ge\tau_*/|k|$ 对每个非零整数 $k$ 成立。沿整个 $X$ 保持实际 $G\succ0$、核、相邻状态和物理读出。则真实归一化入口具有质量一的唯一 Perron 形式分支，在固定窄 Wiener 条带上有 Gevrey-1 系数界，且在正轴有同分支的统一 Gevrey-1 余项。在切向圆盘稿的证明接口下，有限因子的共轭、归一化行收缩及正轴识别均成立。由此得到每个指定原相位、每个非恒零物理投影的有限阶非零形式系数。该最后一步与所采用的切向圆盘接口一并待审。

## 1. 实际闭包、真步进及混合除数

写 $a=(\theta,l)$，$m_X$ 为 $\mathbb T$ Haar 概率与有限均匀概率的乘积。$z(a)$ 是实际相邻状态，在每个有限分量上是有限三角多项式。用原 $w=G^{1/2}z$、$y=Bz$，
$$
 k(d,a)=e^{-\|w(d)-w(a)\|^2/2},\quad
 b=\min_{X^2}k>0,\quad
 h_e(a)=e^{-\|w(a)\|^2/2}\, e\cdot y(a)
$$
，对固定实物理方向 $e$。真实轨道为 $a_i=v+i\Omega$，预测采用零初始化、单位增益和严格过去标签。令 $U_a(x)F=F+x k(\cdot,a)F(a)$。S1-04 §2 在这整个闭包上给小正 $x$ 的真实概率入口 $\lambda_a(x)$。取出有序乘积最右端的真一步 $U_a$，用其后乘积对 $1$ 的值归一，得到
$$
 \lambda_a-\lambda_{a+\Omega}
   =xD_x(a)(\delta_a-\lambda_a),\qquad
 D_x(a)=\lambda_{a+\Omega}(k(\cdot,a)),\quad
 \lambda_a(1)=1,\quad b\le D_x\le1 . \tag{1}
$$
同一源的末槽仍由 S1-04 式 (3) 的 $T-1$ 个真步因子给出。全文的移位和余项均沿 (1) 的这一步。

混合字符为 $\chi_{k,j}(\theta,l)=\exp(2\pi i(k\theta+jl/p))$，$j\in\mathbb Z/p$。真移位乘子为 $e^{2\pi i(k\omega+js/p)}$。由于 $\|p t\|_{\mathbb T}\le p\|t\|_{\mathbb T}$，
$$
 \|k\omega+js/p\|_{\mathbb T}
 \ \ge\ \frac1p\|pk\omega+js\|_{\mathbb T}
 \ =\ \frac1p\|pk\omega\|_{\mathbb T}
 \ \ge\ \frac{\tau_*}{p^2|k|}\quad(k\ne0). \tag{2}
$$
对 $k=0,\ j\ne0$，$js\not\equiv0\pmod p$，故距离至少 $1/p$。若 $p=1$，没有这一类非零模。结合 $|1-e^{2\pi it}|\ge4\|t\|_{\mathbb T}$，对非平凡字符的倒数至多 $C_{p,\tau_*}(1+|k|)$。因此真一步的唯一不变 Fourier 模为 $(0,0)$。其稠密轨道沿所有有限分量，Perron 平均对整个 $m_X$ 进行。

## 2. 有限和 Wiener 尺度、平均逆与形式界

用归一化有限 Fourier 变换。对固定 $\eta>\rho_0>0$，定义
$$
 \|F\|_{\mathcal A_\rho(X)}=\sum_{k,j}e^{\rho|k|}|\widehat F(k,j)|,\qquad
 \|\Lambda\|_{\mathcal X_\rho}
 =\sum_{q,i}e^{-\eta|q|}
       \|\Lambda_a(\chi_{q,i})\|_{\mathcal A_\rho(X)},\qquad 0\le\rho\le\rho_0.
 \tag{3}
$$
常值泛函子空间的范数为 $\|c\|_{\mathcal M_\eta}=\sum_{q,i}e^{-\eta|q|}|c(\chi_{q,i})|$。期望 $\mathcal P$ 取关于 $a$ 的 $(0,0)$ 模，平移 $\mathscr S\Lambda(a)=\Lambda(a+\Omega)$ 等距。混合卷积的离散指标按模 $p$ 相加，权重只付连续频率，故 $\|F\Lambda\|_{\mathcal X_\rho}\le\|F\|_{\mathcal A_\rho}\|\Lambda\|_{\mathcal X_\rho}$。Dirac 族满足
$$
 \|\delta\|_{\mathcal X_\rho}
 =p\sum_{q\in\mathbb Z}e^{-(\eta-\rho)|q|}<\infty .
$$
在每个 $a$，测试对偶范数为 $\|\Lambda_a\|_{\mathcal A_\eta(X)^*}=\sup_{q,i}e^{-\eta|q|}|\Lambda_a(\chi_{q,i})|$，因此弱范数 $\|\Lambda\|_{\mathrm w}=\sup_a\|\Lambda_a\|_{\mathcal A_\eta(X)^*}$ 由强范数控制。实相位上的测试范数 $\|F\|_\infty\le\|F\|_{\mathcal A_\eta(X)}$，因此真实概率入口在该弱范数至多一。实部、虚部在同一个 $\mathcal A_\eta$ 中，因为复共轭只反转两个指标。

把实平方写成转置双线性式。固定两条带，在每对有限分量上，核由有限三角多项式在 Wiener 代数中取指数得到。有限 Fourier 变换保留有界绝对和。于是若 $\widehat k_{\gamma,\xi}$ 是两个 $X$ 变量的混合 Fourier 系数，
$$
 K_{\eta,\rho_0}=\sum_{\gamma,\xi}|\widehat k_{\gamma,\xi}|
 e^{\eta|\gamma_{\mathbb Z}|+\rho_0|\xi_{\mathbb Z}|}<\infty .
$$
$\gamma_{\mathbb Z}$ 表示连续频率。对 $\mathcal D\Lambda(a)=\Lambda_{a+\Omega}(k(\cdot,a))$，展开后用卷积界给 $\|\mathcal D\Lambda\|_{\mathcal A_\rho}\le K_{\eta,\rho_0}\|\Lambda\|_{\mathcal X_\rho}$。同一和也给 $K_\eta=\sup_a\|k(\cdot,a)\|_{\mathcal A_\eta(X)}<\infty$。这分别是强预算和后续弱测试预算。

令 $\mathcal K$ 是以 $k$ 对 $m_X$ 积分的真实自伴核算子。严格正核在整个 $X$ 上给简单 Perron 特征值 $\kappa>0$ 和归一化正密度 $\phi$，$m_X(\phi)=1$。由 S1-04 §3，$\Lambda_0=\phi m_X$ 是实际正轴的零阶起点，且 $D_0=\kappa\phi$。平均方程直接给 $\Lambda_0\mathcal K=\kappa\Lambda_0$，没有逐分量归一的自由度。

在 $\mathcal M_\eta^0=\{c:c(1)=0\}$，平均线性化为
$$
 \mathcal T c=Q(\mathcal K^\star-\kappa I)c,\qquad Qc=c-c(1)\Lambda_0 .
 \tag{4}
$$
$\mathcal K^\star c$ 有密度 $a\mapsto c(k(\cdot,a))$，用核的双 Wiener 和可界其 $L^2(m_X)$ 范数。$L^2$ 密度嵌入 $\mathcal M_\eta$ 也有界，常数至多 $p\sum_q e^{-\eta|q|}$。这核对了无有限因子形式稿 §3 的逆构造所需的两端映射。具体地，给 $g(1)=0$，先置 $\widetilde g=g-g(\phi)\Lambda_0/\Lambda_0(\phi)$。令 $g_s$ 为 $\mathcal K^\star\widetilde g$ 的密度。由 $\widetilde g(\phi)=0$，$g_s\perp \phi$。用整个 $X$ 上的谱隙解 $(\mathcal K-\kappa I)u=\kappa^{-1}g_s$ 于 $\phi^\perp$。取 $c=Q(-\kappa^{-1}\widetilde g+u\,m_X)$，得 $\mathcal T c=g$。核测试 $\phi$ 排除任何非零齐次解，故这是零质量上的有界逆。$p$ 固定，$\mathcal T^{-1}$ 在卷积尺度中不消费相位宽度。

形式写 $\widehat\lambda=\sum_{j\ge0}x^j\Lambda_j$、$D_j=\mathcal D\Lambda_j$，对 $j>0$ 固定 $\Lambda_j(1)=0$。令 $\Delta=I-\mathscr S$，递推为
$$
 \Delta\Lambda_{j+1}=F_j,\qquad
 F_j=D_j\delta-\sum_{a+b=j}D_a\Lambda_b,\qquad \mathcal P F_j=0.
 \tag{5}
$$
$F_j(1)=0$。$F_0$ 的相位平均为零来自 Perron 方程。对 $j\ge1$，先解零相位均值部分 $Z_j=\Delta^{-1}F_{j-1}$。用 $\mathscr L H=(\mathcal DH)(\delta-\Lambda_0)-D_0H$，下一阶条件确定相位常项
$$
 \Lambda_j=Z_j+
 \mathcal T^{-1}\!\left[-\mathcal P\mathscr L Z_j+
        \mathcal P\sum_{\substack{a+b=j\\ a,b\ge1}}D_a\Lambda_b\right].
$$
平均的常值线性项恰为 (4)，故归一解唯一。

由 (2) 与 $\sup_k(1+|k|)e^{-(\rho'-\rho)|k|}\le C_{\rho_0}/(\rho'-\rho)$，$\Delta^{-1}$ 只损失一次条带宽度。使用 $\sup_{\rho<\rho_0}(\rho_0-\rho)^j\|\Lambda_j\|_{\mathcal X_\rho}$ 累计宽度，取 $\rho'-\rho=(\rho_0-\rho)/(j+1)$（$j=0$ 取一半），一步逆至多付 $C(j+1)$。乘积按指标 $a+b$ 合预算，常项的有界逆保持同一指标。若 $M_j$ 表示该带余量范数，所得递推为 $M_1\le A$ 及
$$
 M_j\le A j\left(M_{j-1}+\sum_{\substack{a+b=j-1\\a,b\ge1}}M_aM_b\right)
       +A\sum_{\substack{a+b=j\\a,b\ge1}}M_aM_b .
$$
除以 $j!$ 后采用形式稿 §5 的同一个解析上界 $Y=Az+AzY+A(1+z)Y^2$ 的零起点分支。由此在每个固定 $\rho<\rho_0$ 得到
$$
 \|\Lambda_j\|_{\mathcal X_\rho}+\|D_j\|_{\mathcal A_\rho}\le C_\rho A_\rho^j j!.
 \tag{6}
$$

## 3. 真实正轴余项与物理回接的先决条件

正轴稿 §§1–2 的稳定性使用实际核的正性和 $\mathcal A_\eta$ 的核测试界。其算子在整个 $X$ 上仍为同样的核增量。具体地，以 $Q_i=U_{a_{i-1}}\cdots U_{a_0}$、$B_i=Q_i1$、$W_i=1+x\sum_{j<i}B_j(a_j)$，有 $bW_i\le B_i(d)\le W_i$，$W_{i+1}\ge(1+bx)W_i$，及 $\|B_i\|_{\mathcal A_\eta}\le(1+K_\eta)W_i$。正轴取 $0<x\le1$。归一化查询更新在每步共同取得对 $a_i$ 的权重至少 $b^2x/2$，所以跨全部实相位的振幅以 $e^{-b^2xi/2}$ 衰减。对居中 $F^\circ=F-\lambda_v(x)F$，真实入口有 $\lambda_{a_i}(x)(Q_iF^\circ)=0$。概率性使实查询比值的值域包含零。将比值的实轴界代回核增量，得到
$$
 \|Q_i F^\circ\|_{\mathcal A_\eta}\le C W_i e^{-cxi}\|F\|_{\mathcal A_\eta}
 \quad(c>0).
$$
该结论对实部和虚部分别使用。每次增量是同一个真步；所有估计来自全闭包的 $b,K_\eta$。

对近似 $\ell_a(1)=1$，若弱范数有固定界并且 $\ell_a(k(\cdot,d))\ge b/2$ 对全部 $a,d$，设 $d_i=1+x\ell_{a_{i+1}}(k(\cdot,a_i))$、$\epsilon_i=\ell_{a_i}-\ell_{a_{i+1}}U_{a_i}/d_i$，$\sup_i\|\epsilon_i\|\le\varepsilon$。令 $s_i=\prod_{j<i}d_j$。应用误差方程于 $B_i$，因 $\ell_{a_i}(B_i)\ge bW_i/2$，得到 $W_i/s_i\le C e^{C\varepsilon i}$。应用于 $Q_iF^\circ$ 的望远镜和由上式控制，若 $\varepsilon$ 至多为固定小常数乘 $x$，则 $N\to\infty$ 后首项消失，误差和至多为 $C\varepsilon\sum_i e^{-cxi/2}\|F\|_{\mathcal A_\eta}$。所以同样得到 $\|\ell-\lambda\|_{\mathrm w}\le C\varepsilon/x$。

取 $\ell_a^m=\sum_{j=0}^m x^j\Lambda_j(a)$，$t=A|x|$，并取 $mt\le q_0$（固定充分小的 $q_0$）。由 (6) 和相邻项比，$\ell^m=\Lambda_0+O(|x|)$ 在弱范数中一致。对于 $d_a=1+x\ell^m_{a+\Omega}(k(\cdot,a))$，式 (5) 的消去及 $\sum_{i=0}^u i!(u-i)!\le3u!$ 给
$$
 \|d_a\ell^m_a-\ell^m_{a+\Omega}U_a\|_{\mathcal A_\eta^*}
       \le C|x|t^m m!. \tag{7}
$$
确切地，乘积剩余阶从 $u=m$ 到 $2m$，相邻 $t^u u!$ 的比至多 $2q_0$。此绝对和也适用于复 $x$。在小正轴，$\Lambda_0$ 的概率性和 $\ell^m-\Lambda_0=O(x)$ 给所有核测试上的 $b/2$ 下界。取小 $q_0$ 后可用稳定性，移去第 $m$ 项即得截至 $m-1$ 的真实余项。$A x m>q_0$ 时，真实入口概率界和截断范数和 $1+C m\max(1,(Ax)^{m-1}(m-1)!)$，由同一正轴稿 §3 的阶乘比较吸收到 $C(B A x)^m m!$。这里 $B$ 为固定足够大的常数，$x_*$ 与 $m$ 无关。因此对整个 $X$ 有
$$
 \sup_a\left\|\lambda_a(x)-\sum_{j=0}^{M-1}x^j\Lambda_j(a)\right\|_{\mathcal A_\eta^*}
 \le C(A_*x)^M M!,\qquad 0<x\le x_*,\ M\ge1 . \tag{8}
$$
同一结论可对 $D_x$ 测试核得到。

对预先指定的 $v$，一旦有某固定真实非零投影的有限阶首非零系数，(8) 便给出该阶的真实正轴幂下界。单用一级系数时，零 Perron 均值下有 $\Delta(\Lambda_1 h_e)=\kappa\phi h_e$。因此 $\Lambda_1 h_e$ 在整个 $X$ 上非恒零。它在每个不恒零的圆周分量上只有有限个零点；这条推导没有排除某个分量上的一级系数恒零。下面的逐相位论证直接处理所有系数，覆盖这些分量。

## 4. 实际 Hilbert 共轭与切向圆盘识别

以下采用切向圆盘稿的待审证明接口，并在完整 $X$ 上核对其输入。令 $f(a)=e^{-\|w(a)\|^2/2}\Phi(w(a))$ 为实际单位 Fock 特征，$\mathcal H$ 为整个 $X$ 上的实际特征实闭张成的复化，$[\cdot,\cdot]$ 为复双线性延拓。取
$$
 (Jq)(a)=[f(a),q],\qquad P_aq=f(a)(Jq)(a),\qquad
 S=\int_X P_a\,dm_X(a).
$$
在每个有限分量上，$f$ 的 Hilbert 值级数在任意固定有限条带一致收敛。必要时向 $\mathcal H$ 投影，实相位的值保持。对分量用 Fourier 轮廓估计，再作有限 Fourier 和，给 $J:\mathcal H\to\mathcal A_\eta(X)$ 有界，以及 $P$ 的算子值 Wiener 绝对和。$P_a$ 在实相位为正秩一投影，$J(I+xP_a)=U_aJ$，$S=J^*J$、$JJ^*=\mathcal K$。$S$ 由有限秩和逼近而紧。Perron 简单性和谱隙作用在从全相位得到的 $\mathcal H$。记 $\alpha=\|J^*\phi\|>0$，取 $e_0=J^*\phi/\alpha$，$g=Je_0=\kappa\phi/\alpha>0$，且 $\Lambda_0 J=\alpha[e_0,\cdot]$。真实物理标记 $h=Jq_h$，其中 $q_h$ 是物理一次向量在 $\mathcal H$ 上的投影。

直接在真实步进上取
$$
 \Gamma(a)=\sum_{(k,j)\ne(0,0)}
 \frac{\widehat P(k,j)}{e^{2\pi i(k\omega+js/p)}-1}\chi_{k,j}(a).
$$
由 (2) 及算子值 Fourier 绝对和，它在较窄条带有界，解 $\Gamma(a+\Omega)-\Gamma(a)=P_a-S$。设 $B_a(x)=I+x\Gamma(a)$。在统一小 $|x|$ 上由 Neumann 级数可逆，逐步代入得实际共轭
$$
 B_{a+\Omega}^{-1}(I+xP_a)B_a
 =I+xS+x^2B_{a+\Omega}^{-1}\big(P_a\Gamma(a)-\Gamma(a+\Omega)S\big).
 \tag{9}
$$
这在原有序乘积中逐个因子消去中间的 $B_a$。

取 $\mathscr D_L=\{x:\Re(1/x)>L\}$、$u=\Re x>L|x|^2$。式 (9) 除以 $1+\kappa x$，相对于 $e_0\oplus e_0^\perp$ 成为 $\operatorname{diag}(1,A_x)+E_a(x)$，其中 $\|E_a(x)\|\le C|x|^2$，$\|A_x\|\le1-cu$。后一个式子由 $S$ 的谱隙逐谱点比较 $|1+x\lambda|/|1+x\kappa|$ 得到，$c>0$ 可固定。增大 $L$ 使 $\varepsilon=\sup_a\|E_a\|\le cu/16$。把矩阵四块记作 $t,r,s',D$。行 $(1,z)$ 的真一步反向归一化为 $(r+zD)/(t+zs')$。在 $\|z\|\le1/2$ 的闭球，分母模至少 $1-3\varepsilon/2$，分子范数至多 $1/2-cu/2+3\varepsilon/2$。相减给 Lipschitz 常数不超过 $(1-cu+3\varepsilon/2)/(1-3\varepsilon/2)\le1-cu/2$。因此沿同一真轨道有唯一归一化行族，并在圆盘紧子集上局部一致收敛、全纯。还原 $B_a$ 后以 $e_0$ 归一，分母为 $1+O(|x|)$，得到有界行 $l_a(x)$。这里的闭球不变性、收缩和两个归一化分母只用整个 $X$ 上的统一算子界。

在小正轴，(8) 的 $M=1$ 给 $\rho_a=\lambda_a J=\alpha[e_0,\cdot]+O(x)$ 于 $\mathcal H^*$，对全相位一致。由 (1) 和交织，$\rho_a B_a/\rho_a(B_a e_0)$ 满足同一行更新，并落在上述闭球。收缩唯一性识别 $l_a=\rho_a/\rho_a(e_0)$。故 $F_v(x)=l_v(x)q_h$ 在 $\mathscr D_L$ 上有界全纯，正轴上确为 $R_h(v,x)/R_g(v,x)$。这里延拓的是用于判定物理入口的比值。

为核对指定相位的唯一性步骤，将 (7) 乘 $JB_a$，用 (9) 转成同一行变换的误差。低阶近似行的 $e_0$ 分量是 $\alpha+O(|x|)$，故归一化后的单步误差仍为 $O(|x|t^m m!)$。用闭球收缩除以 $cu/2$，再还原坐标，得到
$$
 \left|F_v(x)-\frac{\ell_v^m(x)h}{\ell_v^m(x)g}\right|
 \le C |x|^{-1}t^m m!,\qquad x\in\mathscr D_L,\ mt\le q_0 .
 \tag{10}
$$
这个比较的额外 $|x|^{-1}$ 来自 $u>L|x|^2$，已在下步支付。若指定 $v$ 的所有 $\Lambda_j(v)(h)$ 为零，取 $m=M+1$，(10) 给 $|F_v(x)|\le C(A'|x|)^M M!$。在 $(M+1)t>q_0$ 的部分，$Mt>q_0/2$，增大 $A'$ 后由圆盘内有界性得到同一结论，对所有 $M\ge1$ 和整个圆盘同时成立。

按切向圆盘稿的解析唯一性步骤，$H(z)=F_v(1/z)$ 在右半平面全纯，优化 $M$ 给 $|H(z)|\le C e^{-d|z|}$。竖线 Fourier–Laplace 积分在一条 $t$ 条带内解析，实 $t$ 时与竖线位置无关。将竖线右移可见其在 $t<0$ 为零，继而恒等定理及 Fourier 唯一性给 $H=0$。冻结 S1-03 §2 的指定相位非恒零性适用于此处：真步稠密给原轨道上首个非零标记，严格正核的插入界沿同一全闭包工作，真实正轴比值有非零值且可作正轴解析延拓。$g>0$ 在全部分量成立。故对每一预先指定的 $v$ 和每个非恒零真实物理标记，存在有限的首个非零系数。

此系数由 (8) 给原相位的正轴有限幂下界。再用冻结 S1-02 的 last-crossing 平坦性蕴含及有限路径绝对上界，对每个固定 $c>0$、$0<\beta<1$ 的真实取整深度 $L_T=\max(1,\lfloor cT^\beta\rfloor)$，物理范数的归一化上极限为 $1$，特别包含半幂端点。初相、系统、物理方向先固定，整个回接仍只用 $T-1$ 个过去标签。

## 5. 适用范围与实测绑定

有限因子的额外要求正是 $s$ 生成 $\mathbb Z/p$，转角满足 (2) 所用的常数型假设，且 $p$ 随实际系统固定。没有发现上述各环节需要另加对实际 $G$、物理读出或 Perron 均值的假设。正轴 Gevrey 余项和 Hilbert 空间共轭用的是整个实际闭包，常数可以依赖 $p$。单靠正轴一级系数的有限例外陈述须逐分量限定；其首个所缺断言是“一级系数在每个分量上均非恒零”。本稿的全相位回接走的是 (10) 后排除全阶为零的路线，不使用该断言。待审的切向圆盘输入及这份推广各需自身的同版验收。

表内背景哈希取来源纠正记录中的实测值，并与当前文件重新核对。路径相对本稿所在目录。

| 输入 | 实测 SHA-256 | 作用 |
| --- | --- | --- |
| [无有限因子的形式推导](rank_one_formal_entrance_v01.md) | `f0d2041b32a6566fd8c3126ff9a990acd51b6b4910f8113d243ad7503f771dee` | 形式尺度与平均 Perron 逆 |
| [形式稿同版复核](rank_one_formal_entrance_independent_review_v01.md) | `11896fcdb419ebd32c58484b76459eca5ad9cdcfaedcd325e2ec297475bb092c` | 原数学接受范围 |
| [正轴真实余项稿](director_positive_axis_remainder_v01.md) | `c9d468997b45c46d84ec08eb75e3b25b8984065848a51f80720f5306cd821339` | 正轴稳定性与实际误差 |
| [正轴逐式回执](positive_axis_remainder_equation_review_v01.md) | `ac393e3a3236484006f325be5ab378a4cb4abcf58c802ecd51be8db4ea4c3869` | 已接受正轴版本 |
| [正轴对抗回执](positive_axis_remainder_adversarial_review_v01.md) | `7b3ea4fc1e55f8692c07995c5f89480c920d129d14955e34152733228c01824f` | 正轴界与来源更正 |
| [切向圆盘稿](director_tangent_disk_specified_phase_v01.md) | `68c02677bd400d020fe6326f28fedba31b5d97b261525824ae899889d106d516` | 待审接口，式 (3)–(7) |
| [背景 SHA-256 纠正](background_input_digest_correction_v01.json) | `e2f7d04692f49f00ea1927442d5d9ba7ac30a2bb1d12320e26f0e38244d67be3` | 纠正冻结背景录入值 |
| [S1 冻结背景](../../sources/background/04_S1_HALF_POWER.txt) | `48b2abd1f4cceeaa145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f` | S1-02 last-crossing、S1-03 非恒零性、S1-04 真实入口 |

