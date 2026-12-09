# C2.2 与 C2.3 三个端点的独立公式审查

审查者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，角色 equation_audit。受审四题作者为 @cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。审查者未参与这些结论的推导。实际工作树 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。冻结注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。

| 冻结 ID | 结论 | 逐题合同 SHA-256 |
| --- | --- | --- |
| C2.2 | PASS。全有限阶、全谱段和两个负矩常数可闭合到真实二阶过程。 | 63bed07ad0a860cde6adcd8535356c46c309328c6518afce6b8a66c9123bc1d0 |
| C2.3-old | PASS。旧端点是二阶差分定理的严格内点，有显式纯幂常数。 | 9aa7f3df87ec27881dfe37e1ee0beb189ae519177c3090de2e3d318d9a149c76 |
| C2.3-finite | PASS。对每个固定有限 $k$，用 $k+1$ 阶差分取得 $b_k$ 的纯幂界。 | e08a071c860d48fdb05e97ae8db4ffc4c1b329e4215cc7337427dd840be4bc40 |
| C2.3-limit | PASS。极限 $a$ 有全 $N$ 纯幂界，同域严格更快的纯幂界排除 $a$ 作为算法指数瓶颈。 | 883f977da7af808fdfbd08a8def27bb30350808d92e7b77571fd5650fcc58212 |

## C2.2 的全有限阶重推

固定任意真实实值 AR(2)、其实际 $B,G$（$G\succ0$）和 $R_0>0$。用相邻初状态对 $Z=G^{-1/2}w$，$w$ 独立均匀于闭白化球，每次只用一条真实标签 $BZ$。归一化核保持 $\langle\nu(w),\nu(v)\rangle=e^{-\|w-v\|^2/2}$。目标为 $W_g=BG^{-1/2}\pi_1$，算法为零初值、单位增益。

对 $k\ge2$、$1\le j\le k$，在平方节点 $1^2,\ldots,k^2$ 的第 $j$ 个 Lagrange 基项于零的值为
$$
\ell_j(0)=
\frac{(-1)^{k-1}(k!)^2/j^2}{(-1)^{k-j}(k-j)!(k+j)!/(2j^2)}
=2j c_{k,j}.
$$
插值 $y^r$（$0\le r<k$）给奇矩 $\sum_{j=-k}^k c_{k,j}j^{2r+1}=\mathbf1_{r=0}$。反对称性给其余偶矩，包括常数矩，为零。阶乘比逐项不大于一，故 $L_k\le 2\sum_{j=1}^k j^{-1}$、$M_k\le k^{2k+1}L_k$。这覆盖全部有限阶和所有方向。

令 $f(s)=\nu(se)$，$e$ 是任意单位实方向。复延拓 $e^{-z^2/2}\bigoplus_r z^re^{\otimes r}/\sqrt{r!}$ 在复紧集范数收敛，故可对实内积分别求导。对 $m=2k+1$，由真实高斯内积直接得到
$$
\|f^{(m)}(s)\|^2
=\partial_s^m\partial_t^m e^{-(s-t)^2/2}|_{t=s}
=\frac{(2m)!}{2^m m!}.
$$
这个常数覆盖完整 Fock 向量和全部实 $s$。在每个 $jt$ 处展开到 $m-1$ 阶，Hilbert 值积分余项的范数不超过 $\sqrt{(2m-1)!!}|jt|^m/m!$，正负节点相同。用权重消去后只剩 $f'(0)=g_e$，以及除以 $t$ 后的余项 $V_k t^{2k}$。该导数界允许将节点用到整个 $0<t\le h_k=R_0/k$，包括支撑边界。

核 Lipschitz 界给 $\|\nu(w)-\nu(v)\|\le\|w-v\|$。若 $u=|\langle f,\nu(w)\rangle|>0$ 且 $f$ 为单位低谱向量，取 $h=\ell u$、$\ell=\min(R_0,1/2)$。半径 $h/2$、中心 $(1-h/(2R_0))w$ 的小球在支持与 $B(w,h)$ 的交内，其均匀质量为 $(h/(2R_0))^p$。其上 $|\langle f,\nu(v)\rangle|\ge u/2$。因此 $\lambda\ge(u^2/4)(h/(2R_0))^p$，取上确界复得 $A=[4(2R_0/\ell)^p]^a$、$a=2/(p+2)$。支撑内包含开球，解析特征函数在其上为零会迫使各阶 Taylor 齐次分量为零，因此 $\ker\mathsf C=\{0\}$。归一化特征使 $\operatorname{tr}\mathsf C=1$。

用 $P_k=\sqrt A L_k$，三角不等式给 $\|S_\lambda g_e\|\le P_k\lambda^{a/2}/t+V_k t^{2k}$。其导数乘 $t^2$ 后严格递增，唯一根为 $\theta_k\lambda^{q_k}$，其中 $\theta_k=(P_k/(2kV_k))^{1/(2k+1)}$、$q_k=a/[2(2k+1)]$。可行最优步是该根与 $h_k$ 的较小值。若 $\theta_k\le h_k$，全部 $0<\lambda\le1$ 合法，等号只可能在右端。若 $\theta_k>h_k$，交界是 $(h_k/\theta_k)^{1/q_k}$。交界以下的值为 $(2k+1)V_k\theta_k^{2k}\lambda^{2kq_k}$，交界以上代入 $h_k$，交界两式一致。对全谱段改用 $s_k\lambda^{q_k}$，其中 $s_k=\min(h_k,\theta_k)$。因 $a/2-q_k=2kq_k$，平方得到 $J_k\lambda^{b_k}$，$b_k=4kq_k$、$J_k=(P_k/s_k+V_ks_k^{2k})^2$。在统一缩放步长中，$s_k$ 的最优性由同一导数在 $\lambda=1$ 得到。$S_1=I$ 保证 $J_k\ge1$，样本常数同样 $A\ge1$，$\lambda=0$ 时 $S_0=0$。

设单位向量的谱分布由 $\min(1,M\lambda^\alpha)$ 控制。对 $0<\gamma<\alpha$，先从谱恒等式按非负性换序，再在 $\lambda_0=M^{-1/\alpha}$ 分开，得到
$$
1+\gamma M\int_0^{\lambda_0}\lambda^{\alpha-\gamma-1}d\lambda
+\gamma\int_{\lambda_0}^1\lambda^{-\gamma-1}d\lambda
=\frac{\alpha}{\alpha-\gamma}M^{\gamma/\alpha}.
$$
取 $(\alpha,M)=(a,A)$ 得全支持样本的 $K_\gamma$，取 $(b_k,J_k)$ 得物理一次方向的 $I_{k,\gamma}$。条件分别为 $\gamma<a$ 和 $\gamma<b_k$，共同区域为 $0<\gamma<b_k$。 以输出空间一组正交基 $u_i$ 分解 $Q_0=\sum_i g_i\otimes g_i$，$g_i=W_g^*u_i=\iota_1G^{-1/2}B^\top u_i$。每个非零行是单位一次方向乘其范数，零行贡献为零，故对截断负幂的总迹上界为 $I_{k,\gamma}\sum_i\|g_i\|^2=I_{k,\gamma}a_0$。

## 真实二阶递推和阈值

真实更新给 $E_{n+1}^*=P_{w_{n+1}}E_n^*$，其中 $P=I-\nu\otimes\nu$ 是正交投影。路径收缩提供可积迹范数界，独立性给 $Q_{n+1}=\mathbb E[P_wQ_nP_w]$；由 $P_w^2=P_w$ 及迹循环，$d_n=\operatorname{tr}(\mathsf C Q_n)=a_n-a_{n+1}$。取 $H_\delta=(\mathsf C\vee\delta I)^{-\gamma}$。在有界算子与迹类配对中展开，严格保留两条交叉项
$$
\mathbb E[P_wH_\delta P_w]
=H_\delta-2\mathsf C H_\delta+
\mathbb E[\langle\nu,H_\delta\nu\rangle\,\nu\otimes\nu]
\preceq H_\delta+(K_\gamma-2)_+\mathsf C .
$$
这里 $H_\delta$ 与 $\mathsf C$ 由泛函演算交换，$\mathsf C H_\delta\succeq\mathsf C$，$Q_n$ 只参与正迹配对。配对后望远镜求和给 $\operatorname{tr}H_\delta Q_n\le I_{k,\gamma}a_0+(K_\gamma-2)_+(a_0-a_n)$。再对正谱测度 $\xi_n(D)=\operatorname{tr}[Q_n^{1/2}\mathbf1_D(\mathsf C)Q_n^{1/2}]$ 单调收敛，零谱质量为零，得到 $\int\lambda^{-\gamma}d\xi_n\le B_{k,\gamma}$。固定 $a_0>0$ 时 $B_{k,\gamma}>0$。Hölder 用两个因子 $\lambda^{\gamma/(1+\gamma)}$、$\lambda^{-\gamma/(1+\gamma)}$，其积分给
$$
d_n\ge B_{k,\gamma}^{-1/\gamma}a_n^{1+1/\gamma}.
$$
于是 $r_n=a_n/B_{k,\gamma}$ 在 $a_{n+1}>0$ 时有 $r_{n+1}\le r_n(1-r_n^{1/\gamma})$，迫使 $r_n^{1/\gamma}<1$。由倒幂的凸性累计得到 $a_N\le B_{k,\gamma}(1+N/\gamma)^{-\gamma}$。零步、零目标和中途到零由起值及逐步收缩覆盖。对 $0<t<a_0$，反解后向上取整 $\gamma[(B_{k,\gamma}/t)^{1/\gamma}-1]$ 给充分重启整数。$t\ge a_0$ 可取零步，RMS 阈值 $\varepsilon>0$ 输入 $t=\varepsilon^2$。这套递推对任意给定合法的成对负矩上界 $K,I$ 成立，故可供三个端点重用。

## C2.3-old 与 C2.3-finite

旧端点 $\gamma_0=2a/3$ 取 $j=2$。$a-\gamma_0=a/3$、$b_2-\gamma_0=2a/15$，分别为严格正的样本与目标负矩余量。代入得 $K=3A^{2/3}$、$I=6J_2^{5/6}$，所以 $[I+(K-2)_+]a_0$ 是所报的全 $N$ 纯幂常数。

任取固定有限整数 $k\ge2$，在同一球、目标和更新中选 $j=k+1$，评估 $\gamma=b_k$。有 $a-b_k=a/(2k+1)$、$b_{k+1}-b_k=2a/[(2k+1)(2k+3)]$，二者均正。严格代入得到
$$
K=(2k+1)A^{2k/(2k+1)},\qquad
I=(k+1)(2k+1)J_{k+1}^{1-1/((k+1)(2k+1))}.
$$
常数允许依赖固定 $k,p,R_0$，$B,G$ 通过 $a_0$ 进入，结论对每个整数 $N\ge0$ 成立。无需在固定 $k$ 的较弱尾界上做临界积分，也无需附加对数因子。压力点 $k$ 增长时的余量趋零与该逐 $k$ 量词相容。

## C2.3-limit 的依赖与实际瓶颈

取 C3 分布参数 $\mathsf L=R_0I_p$、$\eta=\eta_0=1$、$s_-=s_+=R_0$，正能量时置 $A_0=a_0$。均匀球及真实 $G,B,W_g$、标签和更新完全匹配。为独立核对该特例，对每个单位低谱向量 $f$，取 $F(w)=\langle f,\Phi(w)\rangle$ 和次数至多 $m$ 的截取 $P$，其中 $M_*=\max(1,\lceil6R_0^2\rceil)$、$m=\max(M_*,\lceil\log_2(1/\lambda)\rceil)$。Cauchy–Schwarz 和阶乘下界给
$$
\|F-P\|_\infty^2\le\sum_{r>m}R_0^{2r}/r!\le\sum_{r>m}2^{-r}=2^{-m}\le\lambda .
$$
归一化还原给 $\|P\|_{L^2}\le(e^{R_0^2/2}+1)\sqrt\lambda$。一元多项式在 $[-1,1]$ 上的余弦系数至多 $2\|P\|_\infty$，且 $|\sin(jv)|\le j|\sin v|$，故沿任意线段缩到 $[0,1]$ 后的导数界为 $4m^3\|P\|_\infty$。从取最大值的点向全球以比例 $1/(8m^3)$ 缩进，缩后区域上 $|P|\ge\|P\|_\infty/2$，均匀体积比为 $(8m^3)^{-p}$。于是 $\|P\|_\infty\le D_*m^{3p/2}\sqrt\lambda$，$D_*=2\,8^{p/2}(e^{R_0^2/2}+1)$。在直径 $[-R_0,R_0]e$ 上的导数在零点给一次系数，界为 $2m^3\|P\|_\infty/R_0$。样本与单位一次方向的平方尾界分别为 $(D_*+1)^2\lambda m^{3p}$、$(2D_*/R_0)^2\lambda m^{3p+6}$。这些推导覆盖固定球边界、全部实方向和所有 $0<\lambda\le1$。

用 $m\le M_*+1+2\log(1/\lambda)$ 后，层饼积分以 $s=\log(1/\lambda)$ 化为 $\int_0^\infty e^{-(1-\gamma)s}(M_*+1+2s)^qds$。二项展开后各项积分为 $j!/(1-\gamma)^{j+1}$，正好得到受审 $F_q(\gamma)$。故任意固定 $0<\gamma<1$ 的成对负矩都有有限显式常数，与上节的真实递推可直接合用。

因为 $0<a\le1/2$，在 $\gamma=a$ 取 $K_*=1+a\widehat A F_{3p}(a)$、$I_*=1+a\widehat J F_{3p+6}(a)$，所报 $B_{\rm lim}=[I_*+(K_*-2)_+]a_0$ 和全 $N$ 纯幂上界成立。选同域固定 $\gamma_+=(1+a)/2$，则 $a<\gamma_+<1$，同式给显式 $B_+$ 并得到 $a_N\le B_+(1+N/\gamma_+)^{-\gamma_+}$。于是既有 $a_N=o((1+N)^{-a})$，也有严格高于 $a$ 的可保证纯幂指数。单独的小 $o$ 一般无法推出这样的指数提升，例如除以 $\log(2+N)$ 的 $N^{-a}$ 型衰减。这里排除 $a$ 为算法指数瓶颈的依据是同模型的 $\gamma_+$ 定理。冻结 C2.3-limit 要求判定 $a$ 处的实际均方上界、必要修正和有限常数。最优指数及两侧匹配尺度属于 C2.6，四条审查结论均限于对应注册范围。

## 版本与证据性质

采用实际字节的 C2.2 谱尾、C2 主稿、端点稿、C2.1 差分依赖、C3.1 分布接口、C3.2 谱尾和 C3.3 二阶接口，另核对冻结 C0 与 R0.4 对齐及双通过回执。逐题与全体正文、依赖的 SHA-256 见同名 JSON。数学结论由任意有限阶和同域全参数的上述推导支撑。

