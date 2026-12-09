# B2.3｜任意实际度量的 Haar 算子与有限前缀

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。作者证明待逐式与对抗审查。原问题 SHA-256 为 5c717cad57c3deeda703465de156841a9abd4ede8c14f3c45ccc609e591f9822。冻结输入与 R0.1/.2、A1、B0、B1 哈希见 [B2 主稿 §1](B2.md)。本稿调用的 B2 主稿 SHA-256 为 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c。

## 1. 假设与结论

固定 [B2.1](B2.md) 的真实守恒 AR(2)、初态、任意实际 $G\succ0$、同一个 Fock 核和 $W_g$。记相位闭包为 $H$，Haar 概率测度为 $m_H$。所有状态、前缀和层数均来自这一固定系统。$A_T$ 表示 B2.1 §5 的真实 matched row(source) 矩阵；source 的因果矩阵 $Q$ 同节给出。

设 $V=\operatorname{span}_{\mathbb R}z(H)$。source 核 $q_G$ 经允许的正查询行因子可成为相位差核，当且仅当 $C|_V$ 对实际 $G$ 等距。任意实际 $G$ 下，matched row 的 Haar 算子可在一个显式正密度下表示为自伴正收缩。固定物理标签属于算子平方根的值域，理想层函数有一致的解析延拓界。§6 给任意整数 $T\ge1,L\ge0$ 的真实 matched-row 物理末槽误差上界，包括共振、周期、混合闭包、直流、负一、零振幅和任意小除数。误差使用原单位欧氏范数，末槽历史标签数是 $T-1$，深度单独为 $L$。

## 2. 相位差核的充要条件

写 $E(\theta)=\|w(\theta)\|^2$，$K(\theta,\varphi)=\exp(w(\theta)^\top w(\varphi))$，$q(\theta,\varphi)=K(\theta,\varphi)e^{-E(\varphi)}$。若 $c(\theta)q(\theta,\varphi)=k(\varphi-\theta)$，由 $q(\theta,\theta)=1$ 得 $c(\theta)=k(0)$。因此只需判定 $q$ 的平移不变性。

若 $q$ 为相位差核，令 $\varphi=\theta+\tau$。由
$$
\log q(\theta,\varphi)-\log q(\varphi,\theta)=E(\theta)-E(\varphi)
$$
知右侧只依赖 $\tau$。对 $\theta$ 作 Haar 平均得零，故 $E$ 常值，且 $K$ 为相位差核。以 $\alpha$ 同时平移两个变量、取对数，得到
$$
z(\theta)^\top(C^\top GC-G)z(\varphi)=0\qquad(\theta,\varphi\in H).
$$
双线性延拓至 $V\times V$ 即实际 $G$ 等距条件。反过来，$V$ 在 $C$ 下不变，等距性使 $K$ 与 $E$ 在同加任意 $n\alpha$ 时保持。由 $n\alpha$ 在 $H$ 中稠密及连续性，$K$ 和 $E$ 对所有同时平移不变，故 $q(\theta,\varphi)=q(0,\varphi-\theta)$。这个判断也适用于 Haar 行归一后核，其查询行因子为 $1/d(\theta)$。四相位非圆例及其实际标签见 B2.1 §6。

## 3. 分母、详细平衡及谱

令 $U_0=\|u_1\|_2$、$M=\|G^{1/2}G_0^{-1/2}\|_{\rm op}U_0$，
$$
q_{\min}=e^{-2M^2},\qquad q_{\max}=e^{M^2/4}.
$$
对所有实相位，守恒坐标的正交分解给 $\|u(\theta)\|\le U_0$，所以 $\|w(\theta)\|\le M$。用 Cauchy–Schwarz 下界指数，并用
$w(\theta)^\top w(\varphi)-E(\varphi)=E(\theta)/4-\|w(\varphi)-w(\theta)/2\|^2$ 上界指数，得 $q_{\min}\le q\le q_{\max}$。特别地
$$
d(\theta)=\int_H q(\theta,\varphi)\,dm_H(\varphi)\in[q_{\min},q_{\max}],\qquad
Z_t\in[tq_{\min},tq_{\max}].
$$
令 $\mathcal A f(\theta)=d(\theta)^{-1}\int_H q(\theta,\varphi)f(\varphi)\,dm_H(\varphi)$，并置
$$
Z_\pi=\int_H e^{-E(\theta)}d(\theta)\,dm_H(\theta),\qquad
\frac{d\pi}{dm_H}(\theta)=\frac{e^{-E(\theta)}d(\theta)}{Z_\pi}.
$$
有 $e^{-M^2}q_{\min}\le Z_\pi\le q_{\max}$，且 $d\pi/dm_H\in[e^{-M^2}q_{\min}/Z_\pi,q_{\max}/Z_\pi]$。这给出两种 $L^2$ 范数的双向有界换算。以 $\pi(d\theta)$ 乘上原转移核，其对 $m_H\otimes m_H$ 的密度为
$$
\frac{1}{Z_\pi}e^{-E(\theta)}K(\theta,\varphi)e^{-E(\varphi)}.
$$
这是严格正且对称的函数。边际为 $\pi$，因此 $\mathcal A$ 自伴且保持 $\pi$。逐行 Jensen 不等式和保持性给 $L^2(\pi)$ 收缩。

设实际白化 Fock 空间为 $\mathcal F$，定义
$$
\psi(\theta)=\frac{\sqrt{Z_\pi}}{d(\theta)}\Phi(w(\theta)),\qquad
J:\mathcal F\longrightarrow L^2(\pi),\quad Jh(\theta)=\langle h,\psi(\theta)\rangle.
$$
实空间定义可按需复化。$\psi$ 一致有界，$J^*f=\int_H f(\theta)\psi(\theta)\,d\pi(\theta)$。由 $\langle\Phi(w),\Phi(v)\rangle=K$，相对 $\pi(d\varphi)$ 的核为 $Z_\pi K(\theta,\varphi)/(d(\theta)d(\varphi))$，故 $\mathcal A=JJ^*$。于是 $0\le\mathcal A\le I$，且 $0\le S=J^*J\le I$。$J$ 是 Hilbert–Schmidt，平方范数为 $\int_H\|\psi\|^2\,d\pi<\infty$，所以 $\mathcal A$ 紧。若 $J^*f=0$，各齐次张量分量给 $\int_H f(\theta)p(w(\theta))\,d\pi(\theta)/d(\theta)=0$，其中 $p$ 取所有多项式（复化时可取共轭）。$w$ 在 $H$ 上单射，故多项式限制分离点，Stone–Weierstrass 给 $C(H)$ 中一致稠密。又 $1/d$ 正且有界，得 $f=0$。因此零无特征向量，无限维时可为谱积聚点。对 $1$ 特征空间，由
$$
\langle f,(I-\mathcal A)f\rangle_\pi
=\frac{1}{2Z_\pi}\int_{H^2}|f(\theta)-f(\varphi)|^2e^{-E(\theta)-E(\varphi)}K(\theta,\varphi)\,dm_H(\theta)dm_H(\varphi)
$$
得仅常数。其余非零特征值在 $(0,1)$。

## 4. 物理目标与一致解析正则性

先证明 $y\in\operatorname{ran}J$，向量输出逐分量使用同一个 $J$。取物理输出单位坐标向量 $e_j$，令 $a_j=G^{-1/2}B^\top e_j$，则 $y_j(\theta)=a_j^\top w(\theta)$。对实向量 $a,v$，方向导数特征 $\partial_a\Phi(v)$ 满足
$$
\langle\Phi(w),\partial_a\Phi(v)\rangle=(a^\top w)e^{w^\top v},\qquad
\|\partial_a\Phi(v)\|^2=e^{\|v\|^2}\big(\|a\|^2+(a^\top v)^2\big).
$$
两式由指数核分别取一次以及两个变量各取一次方向导数。逐项求导合法，因为在有界球上导数张量级数的平方范数受 $\|a\|^2\sum_{k\ge1}k^2R^{2k-2}/k!$ 控制。方向导数在紧球上连续，故可作 Fock 值积分
$$
h_j=\frac1{\sqrt{Z_\pi}}\int_H e^{-E(\varphi)}\,\partial_{a_j}\Phi(w(\varphi))\,dm_H(\varphi).
$$
直接代入得 $Jh_j=y_j$，而
$$
\left(\sum_j\|h_j\|^2\right)^{1/2}\le
\mathcal B=\frac{\|W_g\|_{\rm HS}\sqrt{1+M^2}}{\sqrt{Z_\pi}} .
$$
这里 $\|W_g\|_{\rm HS}^2=\sum_j\|a_j\|^2$。守恒度量用于参数化轨道，$a_j$ 和 $\Phi$ 始终取实际 $G$。极分解给 $\operatorname{ran}J=\operatorname{ran}(\mathcal A^{1/2})$。下文直接使用 $J$。

定义理想层 $f_\ell=(I-\mathcal A)^\ell y$。由 $(I-\mathcal A)J=J(I-S)$，有 $f_{\ell,j}=J(I-S)^\ell h_j$。$\|(I-S)^\ell\|_{\rm op}\le1$。谱定理及 $\sup_{0\le\lambda\le1}\lambda(1-\lambda)^{2\ell}\le(2\ell+1)^{-1}$ 给
$$
\|f_\ell\|_{L^2(\pi;\mathbb R^d)}\le \frac{\mathcal B}{\sqrt{2\ell+1}}.
$$

使用 B2.1 的整张实相位环面参数化，写其有限 Fourier 多项式为 $w(\theta)=\sum_h w_h\chi_h(\theta)$。这里的 $h$ 只有 $0,\pm e_j$，包括负一余弦的两个项。令 $V_w=\sum_h\|w_h\|_2$，取
$$
\rho=\begin{cases}
\min\!\left(1,\dfrac{\log(1+\log(3/2)/(MV_w))}{2\pi}\right),&MV_w>0,\\
1,&MV_w=0,
\end{cases}
\quad b=2\pi\rho,\qquad M_\rho=V_we^b.
$$
若 $m=0$，条带条件为空。对 $\zeta=\theta+i\eta$、$\|\eta\|_\infty\le\rho$，有 $\|w(\zeta)\|\le M_\rho$ 及 $\|w(\zeta)-w(\theta)\|\le V_w(e^b-1)$。复变量中的点积取双线性延拓。$d(\zeta)$ 解析，因为指数核全纯、紧支撑上一致有界。以 $\theta$ 处的正被积函数作权重，$\big|d(\zeta)-d(\theta)\big|\le d(\theta)(e^{MV_w(e^b-1)}-1)\le d(\theta)/2$，所以 $|d(\zeta)|\ge q_{\min}/2$。所有实 $\theta$ 都能用同一界。

由 $\|\Phi(w(\zeta))\|^2=e^{\|w(\zeta)\|^2}$ 及上面的 $J$ 表示，$f_\ell$ 解析延拓到该条带，并统一满足
$$
\|f_\ell(\zeta)\|_2\le F_\rho=\frac{2\sqrt{Z_\pi}}{q_{\min}}e^{M_\rho^2/2}\mathcal B .
$$
Fock 评价对实系数按双线性延拓，紧复球内的张量级数给一致收敛。$F_\rho$ 对全部 $\ell$ 使用同一常数。

## 5. 双边 Fourier、模式耦合与点值

在两个变量的条带上，$a(\zeta,\xi)=q(\zeta,\xi)/d(\zeta)$ 解析且绝对值至多 $2e^{2M_\rho^2}/q_{\min}$。对每个坐标将 Fourier 积分沿其虚轴向衰减方向移 $\rho$，周期性使两侧积分抵消。取极限至闭条带边界，得
$$
|\widehat a_{h,k}|\le \frac{2e^{2M_\rho^2}}{q_{\min}} e^{-b(|h|_1+|k|_1)},\qquad
\|\widehat f_{\ell,h}\|_2\le F_\rho e^{-b|h|_1}.
$$
指数尾绝对可和，逐项积分与限制到 $H$ 合法。写 $[h]$ 为模 $\Lambda$ 的类。作用在角色 $[v]$ 后，输出角色 $[u]$ 的系数为
$$
\left[\mathcal A\chi_v\right]_{[u]}
=\sum_{[h]=[u]}\sum_{[k]=[-v]}\widehat a_{h,k}.
$$
该式保留正负频率和共振别名。核平移不变时可由平移对易得到卷积对角，一般公式按两个变量计算。

置 $s_b=(1+e^{-b})/(1-e^{-b})$，并对整数 $P\ge0$ 记
$$
\tau_m(P)=
\begin{cases}
\dfrac{2m\,e^{-b(P+1)}}{1-e^{-b}}s_b^{m-1},&m\ge1,\\
0,&m=0 .
\end{cases}
$$
以某一坐标超出 $[-P,P]$ 作并集上界，得 $\sum_{|h|_\infty>P}e^{-b|h|_1}\le\tau_m(P)$。因此核双变量盒之外的和至多 $2s_b^m\tau_m(P)$ 乘上述系数常数。对 $f_\ell|_H$ 按角色作正交投影，保留来自 $|h|_\infty\le P$ 的全部不同角色。保留数至多 $(2P+1)^m$，余下角色类只来自盒外项。由 Cauchy–Schwarz、$\pi$ 与 $m_H$ 的范数换算及尾界，
$$
\|f_\ell\|_{\infty,H}
\le I_\ell(P):=
\min\left\{F_\rho,\,
(2P+1)^{m/2}\sqrt{\frac{Z_\pi e^{M^2}}{q_{\min}}}\frac{\mathcal B}{\sqrt{2\ell+1}}+F_\rho\tau_m(P)\right\}.
$$
取 $P=\left\lceil\log(2\ell+1)/(2b)\right\rceil$ 得全深度的明确点值界和 $O((1+\log(2\ell+1))^{m/2}/\sqrt{2\ell+1})$ 衰减。周期或低维闭包允许把角色个数的上界替换为实际的类计数。

## 6. 前缀商、真实强迫与全整数上界

对任意 $h\notin\Lambda$，定义 $c_h=1/|\sin(\pi h\cdot\alpha)|$。几何和给前缀与 Haar 的角色平均差不超过 $\min(1,c_h/t)$。设
$$
\varepsilon_t=\sum_{h\notin\Lambda} e^{-b|h|_1}\min(1,c_h/t),
\qquad
\widetilde\varepsilon_T=\sum_{h\notin\Lambda} e^{-b|h|_1}\min(1,\sqrt{c_h/T}).
$$
两和均可截断至 $|h|_\infty\le P$，加确定尾上界 $\tau_m(P)$。无非平凡角色时和为空。对固定 $\alpha$ 由逐项极限与可和支配，二者都趋零。有限上界评估可使用向外舍入的 $|\sin|$ 下界。未能分辨某个小除数时可对该项使用 1。精确关系 $\Lambda$ 用于收敛结论中的恒定角色消去。

令 $Q_\rho=\exp(M M_\rho+M_\rho^2)$。对实查询点，$q(\theta,\varphi)$ 在来源变量条带内不超过 $Q_\rho$，$q(\theta,\varphi)f_\ell(\varphi)$ 不超过 $Q_\rho F_\rho$。对这两个函数按来源变量移 Fourier 积分并用上面的几何和，得到前缀分母均值与积分分母相差至多 $Q_\rho\varepsilon_t$，分子相差至多 $Q_\rho F_\rho\varepsilon_t$。记 $P_T f=(f(\theta_t))_{1\le t\le T}$。分母均值至少 $q_{\min}$，$\mathcal A$ 为正行随机权，故 $\|\mathcal A f_\ell\|_\infty\le F_\rho$。先减分子，再按积分商乘分母差，得到
$$
\|(A_TP_T-P_T\mathcal A)f_\ell\|_t
\le \frac{2Q_\rho F_\rho}{q_{\min}}\varepsilon_t
$$
（$\|\cdot\|_t$ 表示前缀向量第 $t$ 槽的欧氏范数）。

真实误差差值 $\rho^{(\ell)}=r^{(\ell)}-P_T f_\ell$ 满足
$$
\rho^{(0)}=0,\qquad
\rho^{(\ell+1)}=(I-A_T)\rho^{(\ell)}+
 D_Ay+(P_T\mathcal A-A_TP_T) f_\ell .
$$
这条恒等式来自两条递推逐项相减，保留首槽和末槽的真实对角强迫。令 $Y=\sup_{\theta\in H}\|y(\theta)\|_2$，可用 $\|BG_0^{-1/2}\|_{\rm op}U_0$ 作其上界。第 $t$ 槽的强迫范数至多 $Y/(tq_{\min})+2Q_\rho F_\rho\varepsilon_t/q_{\min}$。

在 $\|u\|_*=\max_{1\le t\le T}\sqrt t\|u_t\|_2$ 下，行符号绝对值和给
$$
\|I-A_T\|_{*\to *}
=\max_{1\le t\le T}\left(1-A_{tt}+\sum_{s<t}A_{ts}\sqrt{t/s}\right)
\le K_*=1+2q_{\max}/q_{\min}.
$$
等号通过对达到最大值的一行令各块沿同一单位向量并取其标量符号得到。上界使用 $A_{ts}\le q_{\max}/(tq_{\min})$ 与 $\sum_{s<t}s^{-1/2}\le2\sqrt{t-1}$。记 $S_L(K)=\sum_{\ell=0}^{L-1}K^\ell$，$S_0=0$。迭代差值并取末槽，再用
$$
\max_{t\le T}\frac{\sqrt{t/T}}{t}\le T^{-1/2},\qquad
\sqrt{t/T}\min(1,c/t)\le\min(1,\sqrt{c/T})\quad(c>0)
$$
得到对每个 $T\ge1,L\ge0$ 及任意整数 $P\ge0$，
$$
\boxed{\quad
\|r_T^{(L)}\|_2\le I_L(P)+S_L(K_*)\left(
  \frac{Y}{q_{\min}\sqrt T}
  +\frac{2Q_\rho F_\rho}{q_{\min}}\widetilde\varepsilon_T
\right).\quad}
$$
每个常数由固定系统、实际度量、目标或相位关系给出。对度量大小的依赖经 $M,V_w$ 与 $\|W_g\|_{\rm HS}\le\|B\|_{\rm F}/\sqrt{\lambda_{\min}(G)}$ 进入，且 $M^2\le\lambda_{\max}(G)\|G_0^{-1}\|_{\rm op}U_0^2$。给定容差时，用替换成有限尾上界的右侧作充分证书。$T=1$ 的精确误差为 $\|y_1\|$，$L=0$ 的精确误差为 $\|y_T\|$，$y\equiv0$ 时恒零。一般轨道的相对误差若要从此式换算，只在 $y_T\ne0$ 时除以 $\|y_T\|$。

设 $\delta_T=T^{-1/2}+\widetilde\varepsilon_T$，取 $\delta_T<1$ 时 $L(T)=\lfloor\log(1/\delta_T)/(2\log K_*)\rfloor$，其余取零。固定系统上 $\delta_T\to0$，于是 $L(T)\to\infty$ 且 $S_{L(T)}(K_*)\delta_T\to0$，给出一条联合充分路径。

## 7. 续做位置

B2.3 的正性、卷积判据、非卷积模式耦合、目标正则性、前缀余量与全 $T,L$ 物理充分界集中于 §§2–6。传播步骤使用强迫的槽位范数上界。BP.2 的下一处独立任务是利用实际带符号强迫的有序矩阵幂，给出比 $S_L(K_*)$ 更紧且能在物理末槽比较的量。BP.3/B3 的长深度接桥、非正规瞬态及必要性仍需对应证明。原 source 有 B2.1 给出的固定前缀终止式，其深度增长问题沿自身递推处理。

