# S1 秩一常数型子域的真实入口形式递推 v01

**作者**　本轮撰稿人 chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23。待非作者复核。采用 [研究计划 §8.2](../../02_RESEARCH_PLAN.md) 的第一步。

**命题。** 对一个固定的真实秩一 source，在下述常数型转角假设下，真实归一化入口的首步方程有唯一的 Perron 起点、质量恒为一的形式分支。其每一阶的零均值可解条件确定上一阶相位常项。该分支及其对应的 $D_x$ 在每个固定窄 Wiener 条带上有 Gevrey-1 系数上界。证明覆盖任意固定实际 $G\succ0$，包括 $m_{\rm phys}=0$ 的目标子类。

## 1. 固定系统与真实首步方程

设实际相位闭包恰为 $X=\mathbb T=\mathbb R/\mathbb Z$，没有有限因子。原转角 $\omega$ 无理，并满足常数型条件
$$
 \|j\omega\|_{\mathbb R/\mathbb Z}\ge \frac{\tau_*}{|j|}
 \quad (j\in\mathbb Z\setminus\{0\})
$$
对某个固定 $\tau_*>0$ 成立。保持同一个真实守恒、紧致有限频 AR(2)、其相邻初态和实际 $G$。原相位 $v$ 给 $v_t=v+(t-1)\omega$。以 $m$ 表示 $\mathbb T$ 上的 Haar 概率，保持原 $z,y=Bz$，写 $w=G^{1/2}z$、$u=\|w\|^2$。用原 Gaussian 核和实际标记
$$
 k(d,a)=\exp(-\|w(d)-w(a)\|^2/2),\qquad
 h_e(a)=e^{-u(a)/2}\, e\cdot y(a)
$$
，其中 $e$ 是固定实单位输出方向，$a_0=\min k>0$。辅助 activity 为 $x$，真实 source 协议为每前缀零预测、单位增益、严格过去。源残差的有限系数接口沿用 S1-04 式 (3)，即 $T-1$ 个因子乘积作用于真实 $h_e$，在末槽查询后对整个商 $B_{T-1}/(1+x)$ 取第 $L$ 阶系数。

对小正 $x$，设 $U_a(x)f=f+x\,k(\cdot,a)f(a)$。S1-04 §2 的轨道入口极限给概率泛函 $\lambda_v(x)$，即 $U_{v+(N-1)\omega}\cdots U_v$ 对测试 $f$ 与对 $1$ 的比值极限。将右端最早的一步 $U_v$ 取出，用剩余乘积对 $1$ 的值归一，再取极限。和两相入口稿式 (5) 一致，所得对每个测试 $f$ 的恒等式为
$$
 \lambda_v(x)f=
 \frac{\lambda_{v+\omega}(x)f+xD_x(v)f(v)}{1+xD_x(v)},\qquad
 D_x(v)=\lambda_{v+\omega}(x)\big(k(\cdot,v)\big),\qquad
 a_0\le D_x\le1 .
$$
故在正轴上确有函数族等式
$$
 \lambda_v(x)-\lambda_{v+\omega}(x)
 =x D_x(v)\big(\delta_v-\lambda_v(x)\big),\qquad
 \lambda_v(x)1=1. \tag{1}
$$
这里 $\delta_v f=f(v)$，分母的正性来自真实归一化入口。把 (1) 作形式展开时保留同一个 $D_x$，物理标记只在最后代入测试。

## 2. Wiener 尺度与 Perron 起点

记 $e_j(v)=e^{2\pi i jv}$，$\mathcal A_\rho$ 为范数
$\|f\|_{\mathcal A_\rho}=\sum_j|\widehat f(j)|e^{\rho|j|}$ 的 Wiener 空间。固定 $0<\rho_0<\eta$。对常值泛函 $c$ 及相位依赖泛函族 $\Lambda$ 分别用
$$
 \|c\|_{\mathcal M_\eta}=\sum_{q\in\mathbb Z}e^{-\eta|q|}|c(e_q)|,\qquad
 \|\Lambda\|_{\mathcal X_\rho}
 =\sum_{q\in\mathbb Z}e^{-\eta|q|}
                 \|\Lambda_v(e_q)\|_{\mathcal A_\rho(v)},\quad 0\le\rho\le\rho_0 .
 \tag{2}
$$
这些是加权 Fourier 序列空间。每个成员对 $\mathcal A_\eta$ 的测试按 Fourier 系数求和定义，且 $\|\Lambda f\|_{\mathcal A_\rho}\le\|\Lambda\|_{\mathcal X_\rho}\|f\|_{\mathcal A_\eta}$，其中 $(\Lambda f)(v)=\Lambda_v(f)$。相位平均 $\mathcal P\Lambda=\int\Lambda_v\,dm(v)$ 逐测试 Fourier 系数取平均，是到常值泛函的收缩。平移 $\mathscr S\Lambda(v)=\Lambda(v+\omega)$ 是等距。标量乘积满足 $\|D\Lambda\|_{\mathcal X_\rho}\le\|D\|_{\mathcal A_\rho}\|\Lambda\|_{\mathcal X_\rho}$，因为 Fourier 权重对卷积次乘。特别地
$$
 \|\delta\|_{\mathcal X_\rho}
 =\sum_q e^{-(\eta-\rho)|q|}
 \le\sum_q e^{-(\eta-\rho_0)|q|}<\infty .
$$
该角度解析表示使用对解析测试的拓扑。若用测度总变差，两个不同点的 Dirac 距离为 $2$。

对角变量的复拓展用 $w$ 的有限三角多项式，并将 $u$ 和核指数中的实平方写为转置双线性式。指数的幂级数在任意固定有限宽度的 Wiener 代数内绝对求和。因而 $h_e\in\mathcal A_\eta$，且若
$k(d,v)=\sum_{q,p}k_{q,p}e_q(d)e_p(v)$，则
$$
 C_k=\sum_{q,p}|k_{q,p}|e^{\eta|q|+\rho_0|p|}<\infty.
$$
定义 $\mathcal D\Lambda(v)=(\mathscr S\Lambda)_v(k(\cdot,v))$。展开 Fourier 级数并用相位卷积次乘性给
$$
 \|\mathcal D\Lambda\|_{\mathcal A_\rho}
 \le\sum_{q,p}|k_{q,p}|e^{\rho|p|}
       \|\Lambda_v(e_q)\|_{\mathcal A_\rho}
 \le C_k\|\Lambda\|_{\mathcal X_\rho}. \tag{3}
$$
这里测试宽度 $\eta$ 固定，$\mathcal D$ 与标量乘积均不损失相位条带。

令 $\mathcal Kf(d)=\int k(d,a)f(a)\,dm(a)$，$\kappa>0$ 为其简单正 Perron 特征值，$\phi>0$ 为归一化特征函数，$\int\phi\,dm=1$。核实对称且严格正，作用在 $L^2(m)$ 上紧、自伴。S1-04 §3 的 Perron 极限给实际正轴入口 $\lambda_v(x)\to\lambda_0=\phi m$。也可由这里所需的常项关系识别它。零阶相位方程为 $(I-\mathscr S)\lambda_0=0$，无理性使其在相位中常值。一级的相位平均方程是
$$
 \int D_0(v)f(v)\,dm(v)
 =\left(\int D_0\,dm\right)\lambda_0(f),\qquad
 D_0(v)=\lambda_0(k(\cdot,v)).
 \tag{4}
$$
由核对称，$\lambda_0(\mathcal Kf)=d_0\lambda_0(f)$，$d_0=\int D_0\,dm$。实际极限是一份概率，测试 $\phi$ 时 $\lambda_0(\phi)>0$，所以 $d_0=\kappa$。式 (4) 给其密度 $D_0/\kappa$，由 Perron 简单性和质量归一得到 $\lambda_0=\phi m$、$D_0=\kappa\phi$。$\phi=\kappa^{-1}\mathcal K\phi$ 与核的 Fourier 绝对和给 $\phi\in\mathcal A_\eta$。形式分支从这一个实际 Perron 起点开始。

## 3. 平均线性化在零质量子空间可逆

记常值泛函上的 $\mathcal K^\star c$ 为测试作用 $f\mapsto c(\mathcal Kf)$。它具有密度 $g_c(v)=c(k(\cdot,v))$。由 (3) 的无平移常值情形，$\|g_c\|_{L^2(m)}\le C_k\|c\|_{\mathcal M_\eta}$。设 $Qc=c-c(1)\lambda_0$ 为去质量投影。在常值扰动 $c(1)=0$ 上，平均 Perron 方程的线性化为
$$
 \mathcal T c=\mathcal K^\star c-c(\mathcal K1)\lambda_0-\kappa c
             =Q(\mathcal K^\star-\kappa I)c. \tag{5}
$$
这是因为 $\int g_c\,dm=c(\mathcal K1)$，且 $D_0$ 的平均为 $\kappa$。式 (5) 映零质量子空间到自身。

给定零质量 $g\in\mathcal M_\eta$，令
$\widetilde g=g-g(\phi)\lambda_0/\lambda_0(\phi)$。于是 $\widetilde g(\phi)=0$，且 $Q\widetilde g=g$。$\mathcal K^\star\widetilde g$ 的密度 $g_{\widetilde g}$ 在 $L^2$ 中与 $\phi$ 正交，因为
$(\mathcal K^\star\widetilde g)(\phi)=\kappa\widetilde g(\phi)=0$。Perron 特征值简单且与其余谱隔离，故在 $\phi^\perp$ 上用有界逆解
$$
 (\mathcal K-\kappa I)b=\kappa^{-1}g_{\widetilde g},\qquad b\in\phi^\perp .
$$
令 $a=-\kappa^{-1}\widetilde g+b\,m$。直接代入得 $(\mathcal K^\star-\kappa I)a=\widetilde g$，所以 $c=Qa$ 满足 $\mathcal T c=g$。映射 $b\mapsto b\,m$ 从 $L^2$ 到 $\mathcal M_\eta$ 有界，例如用 $|b\,m(e_q)|\le\|b\|_2$ 和 $\sum_q e^{-\eta|q|}<\infty$。因此右逆有界。

若 $\mathcal T c=0$ 且 $c(1)=0$，用 $\phi$ 测试 (5) 得 $c(\mathcal K1)\lambda_0(\phi)=0$。于是 $\mathcal K^\star c=\kappa c$，从平滑性知 $c$ 有 $L^2$ 密度，再由 Perron 特征空间的一维性和质量零得 $c=0$。故 $\mathcal T$ 在 $\mathcal M_\eta^0=\{c:c(1)=0\}$ 上有有界逆。本步常数依固定核和 $\eta$，没有相位小除数。

## 4. 递推、可解条件与常项

写
$$
 \widehat\lambda(x)=\sum_{j\ge0}x^j\Lambda_j,\qquad
 \widehat D(x)=\sum_{j\ge0}x^j D_j,\qquad
 \Lambda_0=\lambda_0,\quad D_j=\mathcal D\Lambda_j.
$$
帽号在此表示形式级数。质量约束为 $\Lambda_j(v)(1)=0$ 对 $j\ge1$。令 $\Delta=I-\mathscr S$。式 (1) 的第 $x^{j+1}$ 阶为
$$
 \Delta\Lambda_{j+1}=F_j,\qquad
 F_j=D_j\delta-\sum_{a+b=j}D_a\Lambda_b,\qquad
 \mathcal PF_j=0. \tag{6}
$$
$F_j(v)(1)=0$ 由逐相位质量约束得出。$F_0=D_0(\delta-\lambda_0)$，其相位平均为零由 (4) 保证。

为显式解出各阶的相位常项，设有界线性算子
$$
 \mathscr L H=(\mathcal DH)(\delta-\lambda_0)-D_0 H,\qquad
 F_j=\mathscr L\Lambda_j-\sum_{\substack{a+b=j\\a,b\ge1}}D_a\Lambda_b
 \quad(j\ge1).
$$
给定已经可解的 $F_{j-1}$，先取零相位均值解 $Z_j=\Delta^{-1}F_{j-1}$。在每个非零相位 Fourier 模 $p$ 上，$\Delta^{-1}$ 除以 $1-e^{2\pi ip\omega}$，零模取零。$Z_j(1)=0$。然后置
$$
 c_j=\mathcal T^{-1}\!\left(
      -\mathcal P\mathscr L Z_j+
      \mathcal P\sum_{\substack{a+b=j\\a,b\ge1}}D_a\Lambda_b\right),
 \qquad \Lambda_j=Z_j+c_j. \tag{7}
$$
逆算子所作用的常值泛函质量为零，乘积和只用到已知阶。因 $\mathcal P\mathscr L c_j=\mathcal T c_j$，这正好消掉 $F_j$ 的零模，又保持 $\Lambda_j(1)=0$。归纳可解每个 (6)。唯一性由 $\Delta$ 的核仅为相位常值，以及每次的 $\mathcal T$ 可逆给出。特别是第一次空和给 $c_1=-\mathcal T^{-1}\mathcal P\mathscr L\Delta^{-1}F_0$。若原向量 Perron 均值为零，则每个物理投影的常系数为 $\lambda_0(h_e)=0$，首次非平凡形式系数由本式和 $Z_1(h_e)$ 决定。

## 5. 一次小除数损失与 Gevrey-1 界

在 $0\le\rho<\rho'\le\rho_0$，常数型下界给 $|1-e^{2\pi ip\omega}|\ge 4\tau_*/|p|$。因此对相位零均值族 $F$ 有
$$
 \|\Delta^{-1}F\|_{\mathcal X_\rho}
 \le \frac{C_\omega}{\rho'-\rho}\|F\|_{\mathcal X_{\rho'}}. \tag{8}
$$
这是在相位模上用 $\sup_{p\ne0}|p|e^{-(\rho'-\rho)|p|}\le 1/[e(\rho'-\rho)]$，测试权重仍是同一个 $\eta$。

为累计宽度预算，给任意阶指标 $j\ge0$ 定义
$$
 [H]_j=\sup_{0\le\rho<\rho_0}(\rho_0-\rho)^j\|H\|_{\mathcal X_\rho}
$$
，标量 Wiener 函数同样定义。式 (3)、$\mathscr L$、$\mathcal P$、常值嵌入与 $\mathcal T^{-1}$ 都在同一阶指标上有固定界。比如 $\|\mathcal P H\|_{\mathcal M_\eta}\le\|H\|_{\mathcal X_\rho}$ 对每个 $\rho$ 成立，故可在相同 $\rho$ 和相同阶指标下调用逆。卷积给 $[D_a\Lambda_b]_{a+b}\le C_k[\Lambda_a]_a[\Lambda_b]_b$。在 (8) 中，$j\ge1$ 时选 $\rho'=\rho+(\rho_0-\rho)/(j+1)$。因为 $(1+1/j)^j\le e$，得到
$$
 [\Delta^{-1}F]_{j+1}\le C(j+1)[F]_j.
$$
$j=0$ 取剩余宽度的一半也得同型界。故每完成一阶只支付一次 $(j+1)$。

令 $M_j=[\Lambda_j]_j$。由 (6)–(7) 及上述预算，增大一个依固定系统和条带的 $A\ge1$，可使 $M_1\le A$，且 $j\ge2$ 时
$$
 M_j\le A j\left(M_{j-1}+
             \sum_{\substack{a+b=j-1\\a,b\ge1}} M_aM_b\right)
             + A\sum_{\substack{a+b=j\\a,b\ge1}}M_aM_b.
$$
除以 $j!$ 后，前一卷积给 $1/\binom{j-1}{a}$，后一卷积给 $1/\binom{j}{a}$，均至多一。故 $M_j/j!$ 由从零起的解析幂级数
$$
 Y(z)=Az+AzY(z)+A(1+z)Y(z)^2
$$
逐项支配。这个二次方程在零点取 $Y(0)=0$ 的分支，判别式在零点为一，故在某个正半径内解析。系数递推只用较低阶，且系数非负，因而逐阶支配有效。取半径内任一固定圆作 Cauchy 估计，有 $M_j\le C A_1^j j!$。于是对每个固定 $0\le\rho<\rho_0$，
$$
 \|\Lambda_j\|_{\mathcal X_\rho}+\|D_j\|_{\mathcal A_\rho}
 \le C_\rho A_\rho^j j!,\qquad j\ge0. \tag{9}
$$
由 (2) 对 $h_e\in\mathcal A_\eta$ 取测试，得到物理入口形式系数的同型上界，对真实相位一致。算术常数及 Wiener 核常数在整个构造中固定。这个充分界适用于所述常数型子域。

## 6. 真实余项与指定相位的首缺

式 (1) 是真实入口的正轴恒等式。式 (6)–(9) 给它的唯一质量归一 Perron 形式分支及系数预算。真实入口的下一项须证明真实归一化乘积极限可延拓至一个切向圆盘 $\mathscr D_b=\{x:\Re(1/x)>1/b\}$，并在那里对同一分支给出统一余项。例如对所需的固定 $v,e$，每个整数 $M\ge1$ 须在该整个圆盘上有
$$
 \left|R_{h_e}(v,x)-\sum_{j=0}^{M-1}x^j\Lambda_j(v)(h_e)\right|
 \le C A^M M! |x|^M.
$$
所缺是这个关于真实商的圆盘估计，尤其是分母和趋于切向边界时的控制。形式系数预算只提供候选余项的尺度。

回到原半幂命题还须在预先指定的 $v$ 证明至少一个固定非零物理方向满足 $\limsup_{x\downarrow0}x\log|R_{h_e}(v,x)|\ge0$。一个明确的实现路径是在给定相位找出非零形式系数并证明真实入口继承它，或在全圆盘统一余项等条件备齐后，结合该相位真实入口的非恒零性完成唯一性论证。当前两相下界保留其候选相位的量词。本文没有选定哪一个候选相位，也未给出指定原相位的半幂范数指数。不含有限因子、较高秩或其他算术类的外推。

## 输入绑定

以下路径相对于本稿所在目录。哈希是本次读取的实际字节；Perron 真极限和真实入口的单步公式分别取自 S1-04 和两相入口的同版依据。新增推导为本稿的 (2)–(9) 及其充分界。

| 输入 | 实测 SHA-256 |
| --- | --- |
| [研究计划 §8.2](../../02_RESEARCH_PLAN.md) | `26e4ff82489782ea0c6811a87f4b71a76d80d284f1c9bb7c521cd7fe0241dfa1` |
| [S1 背景与 S1-04 §§1–3](../../sources/background/04_S1_HALF_POWER.txt) | `48b2abd1f4cceeaa145c39ad2f0a7445ff3566c11012ec698e1f93826b3a112f` |
| [形式与 Gevrey 评议 §1](../../sources/review/s1_d1_review.md) | `4a57026772892b09565dbcb2ff34833a0e2e629c67f60eef624d3f1288e4e1ae` |
| [两相入口原稿式 (5)](director_two_phase_entrance_v01.md) | `c0147aef8ca41cf3f5f947ed93665e6277ea010f701146fcf48a3f8c60dde47c` |
| [两相入口独立回执](two_phase_independent_review_v01.md) | `b78071fdc00c06531ae8dbaaf791a78f76a5300d4cb9fd4d5a31118a7e211d32` |

