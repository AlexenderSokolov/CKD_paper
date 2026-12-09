# B3.3｜非守恒旋转块的高层频率积分

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。对固定单频非守恒椭圆及更一般的实际度量分块旋转轨道，在有效小除数条件下证明高层频率强迫平方可积，因此任意 $T,L\to\infty$ 的 matched row 真实末槽恢复。单频结论允许任意实际 $G$，包括 prism 的固定非圆系统。另外闭合一个真正跨频耦合的双频物理系统。任意实际 $G$ 的跨块耦合仍开放。

| 入口 | 实际版本 |
| --- | --- |
| 工作树 HEAD | `da55a1387b638aecd6501b41c5520513ee90014c` |
| [包清单](../../PACKAGE_MANIFEST.json) SHA-256 | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [注册表](../../plan/04_QUESTION_REGISTER.json) SHA-256 | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| B3.3-universal 原题，[冻结模板](../../templates/CLOSURE_LEDGER.json) | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` |
| B3.3-paths 原题，同一模板 | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |
| [B3 主入口](B3.md) SHA-256 | `a41a264bea87cf6954be8ecaa331d607b9d7aeb365e8cd23eb1091a2635702ac` |
| [一般度量强迫稿](B3_matchedrow_general_metric_forcing.md) SHA-256 | `9c500ed74c3003530221df244bd90d98528c7541b91af312d45d18e686750f3f` |
| [固定点残差稳定稿](B3_matchedrow_residual_stability.md) SHA-256 | `004f45ef46a3caa992dd04673ce3b791a1877f1d82e09f8223b2a34a0b5e9b96` |
| [第一层非圆实例](../checks/B_BP3_first_forcing_preimage.md) SHA-256 | `af71cdcbee00e1dfc7d452329b642eb49d29ba294f0d30d9f77e8c537ecd938a` |

## 1. 原核夹逼与目标的阶乘 Fourier 界

沿用[任务卡 §2、§7.3](../../tasks/B_DEPTH_ALL_REMAINING.md)的同一固定真实 AR(2)、初态、实际 $G\succ0$、指数 Fock 核和标签 $y(\theta)=Bz(\theta)$。令 $G_0$ 为守恒参数化度量。对固定轨道的任意相位点集，若 $cG_0\preceq G\preceq CG_0$，其内积 Gram 有同一顺序。若 $K$、$H$ 是正半定 Gram，则 $(K+H)^{\circ n}-K^{\circ n}\succeq0$，将二项式逐项用 Schur 乘积定理即可。求指数幂级数得核次序 $K_{cG_0}\preceq K_G\preceq K_{CG_0}$，也给 Haar 积分算子的同序。守恒参考核在轨道闭包的商角色谱上对角，质量为若干 Bessel 系列乘积的同类和。按同一外部密度共轭后仍有平方根值域比较。该论证只涉及平方根，本文的额外谱尾来自下文对实际矩阵的估计。

写实际白化状态 $w(\theta)=w_0+v(\theta)$，其中 $v$ 是固定的有限实频展开。定义 $m(\theta)=\exp(\tfrac12\|w_0\|^2+\langle w_0,v(\theta)\rangle)$。去除静态交叉因子后，核为 $K_G(\theta,\varphi)=m(\theta)K_*(\theta,\varphi)m(\varphi)$，其中 $K_*=\exp(\langle v(\theta),v(\varphi)\rangle)$。物理行平均分母 $d_G(\theta)=\int K_G(\theta,\varphi)\xi_\varphi^2\,dm_H(\varphi)$，$\xi_\varphi^2=K_G(\varphi,\varphi)^{-1}$，故
$$
f_0(\theta)=d_G(\theta)y(\theta)/m(\theta)
            =y(\theta)[K_*(m\xi^2)](\theta).
\tag{1}
$$
这里 $K_*$ 未作行归一。固定来源 $\varphi$ 后，$K_*(\cdot,\varphi)$ 在每个来源于正负坐标角色的查询角上是 $e^{A_j(\varphi)\cos\theta_j+B_j(\varphi)\sin\theta_j}$ 的乘积。$A_j,B_j$ 对实际紧致来源相位一致有界，交叉度量只改变这些来源系数。每因子展开成 $e^{a_j e^{i\theta_j}}e^{\bar a_j e^{-i\theta_j}}$，绝对级数给第 $n$ 个系数的界 $C C_0^{|n|}/|n|!$。若有负一成分，其两个有限相位系数有界。物理 $y$ 是初始状态实白化坐标的固定线性读出，只造成有限的正负角色移位。把这些移位的阶乘多项式损失吸收到 $C_0$ 后，环境角坐标上的 $f_0$ 系数满足
$$
|\widehat f_0(h)|\le C\prod_j\frac{C_0^{|h_j|}}{|h_j|!}.
\tag{2}
$$
在真实闭包上，系数是环境角色同类之和。式 (2) 也适用于不按旋转平面分块的实际 $G$，但以下非对角算子估计另有分块假设。

## 2. 单椭圆的实际矩阵

一个活动非零旋转频率的白化交流部分沿两个轴。平移相位使两个轴在实际白化后正交，记轴平方范数为 $a+b$ 和 $a-b$，$a>0$、$|b|<a$。实际单块核为
$$
K_*(\theta,\varphi)=\exp[a\cos(\theta-\varphi)+b\cos(\theta+\varphi)].
$$
令 $d_j=I_{|j|}(a)$，$D=\operatorname{diag}(d_j)$。在整圆 Fourier 基，$K_{jk}=0$ 当 $j,k$ 不同奇偶，否则
$$
K_{jk}=I_{|(j+k)/2|}(a)I_{(j-k)/2}(b),\qquad
T_{jk}=\frac{K_{jk}}{\sqrt{d_jd_k}} .
\tag{3}
$$
这里 $I_{-n}=I_n$，负 $b$ 对奇数阶改变符号。两条指数的绝对 Fourier 展开给 (3)。

**指数非对角界。** 对固定 $x>0$ 有 $(x/2)^n/n!\le I_n(x)\le e^{x^2/4}(x/2)^n/n!$。记 $r=|(j-k)/2|$、$m=|(j+k)/2|$。当 $j,k$ 同号，$m\ge r$，阶乘比为
$$
R(m,r)=\frac{\sqrt{(m+r)!(m-r)!}}{m!}\le2^r.
$$
平方比随中心 $m$ 增加而非增，最大值在 $m=r$，使用中心二项式系数即得。代入 (3) 得 $|T_{jk}|\le C |b|^r/r!$。当 $j,k$ 异号，$r\ge m$，改用 $R(r,m)\le2^m$，得
$$
|T_{jk}|\le C (|b|/a)^r a^m/m!\le C e^a(|b|/a)^r .
$$
$b=0$ 时矩阵本身对角。因此对某 $\eta>0$，行列和 $\sum_k e^{\eta|j-k|}|T_{jk}|$、$\sum_j e^{\eta|j-k|}|T_{jk}|$ 都统一有界。

**严格可逆。** 对同一固定对角偏移 $j-k=2l$，$|j|\to\infty$ 时 $I_{|(j+k)/2|}(a)/\sqrt{d_jd_k}\to1$。这是阶乘比趋 1 及 $I_n(a)n!/(a/2)^n\to1$ 的直接结果，后者可从幂级数和支配收敛得到。故 $T$ 与双边奇偶分块 Toeplitz 矩阵 $V_{jk}=\mathbf1_{j\equiv k\bmod 2} I_{(j-k)/2}(b)$ 相差紧算子。截到有限带时每条差对角趋零，盒外用上述 Schur 行列界取算子范数极限。$V$ 的两个卷积块由符号 $e^{b\cos\vartheta}$ 给正下界 $e^{-|b|}$，故 $T$ 是指数为零的 Fredholm 算子。

还须排除有限维核。令 $\Phi_j$ 为实际 Fock 特征 $\Phi(v(\theta))$ 的第 $j$ 个 Fourier 向量，取符号使其 Gram 为 $K_{jk}$。有限支撑的合成 $R u=\sum_j d_j^{-1/2}u_j\Phi_j$ 满足 $\|Ru\|^2=\langle u,Tu\rangle$，由 $T$ 有界延拓。任一固定角色 $e^{ij\theta}$ 可用两个实际白化坐标的复多项式表达，故有有限阶 Fock 读出 $W_j$，使 $\langle\Phi_k,W_j\rangle=\mathbf1_{j=k}$。对 $Ru=0$ 逐个配对，得 $u_j/\sqrt{d_j}=0$。所以 $T=R^*R$ 无核，Fredholm 性给正的有界逆。

**指数加权逆。** 对 $0<\gamma<\eta$ 令 $(T_\gamma)_{jk}=e^{\gamma(|j|-|k|)}T_{jk}$。由 $||j|-|k||\le|j-k|$ 及行列指数界，$\|T_\gamma-T\|=O(\gamma)$。固定充分小的 $\gamma$，$T_\gamma$ 仍可逆。若 $e^{\gamma|j|}g_j\in\ell^2$，先解 $T_\gamma v=e^{\gamma|j|}g$，再对 $v_j$ 乘 $e^{-\gamma|j|}$。所得向量满足 $T u=g$，故 $T^{-1}$ 保留该指数加权空间。这一步使用实际 Gram 的矩阵结构。

## 3. 分块多频、共振和商角色

若实际度量使各活动旋转平面彼此正交，并与活动负一分量正交，则 $K_*$ 是单椭圆核的张量积，负一分量另给有限二点块。每个平面内仍允许任意椭圆。静态分量的所有交叉项已由 $m$ 处理。环境群为 $\Gamma_0=\mathbb Z^m$（有负一分量则乘一个二元群）。取 $D_h$ 为各 $d_j$ 的乘积（含二点块的正质量），实际环境核为 $D^{1/2}TD^{1/2}$，$T$ 的有界正逆和指数行列界由有限张量积得到。

令 $\Gamma=\Gamma_0/\Lambda$ 为真实闭包的商角色群，$|\gamma|$ 取同类最短整系数长度。记 $D_H(\gamma)=\sum_{h\in\gamma}D_h$。定义等距 $E$ 从 $\ell^2(\Gamma)$ 到 $\ell^2(\Gamma_0)$，列 $\gamma$ 在该同类的分量为 $\sqrt{D_h}/\sqrt{D_H(\gamma)}$。实际限制核 $K_{*,H}$ 的 Fourier 矩阵满足
$$
K_{*,H}=D_H^{1/2}T_H D_H^{1/2},\qquad T_H=E^*TE .
\tag{4}
$$
对任一固定矩阵元，核绝对 Fourier 展开和同类求和给 (4)。压缩保留性给 $T_H$ 正的有界逆。用 $e^{\gamma|\gamma'|}$ 作商群权重时，可先在环境矩阵的 $h$ 槽用权 $e^{\gamma|[h]|}$，再以相同 $E$ 压缩。因为 $||[h]|-|[k]||\le|h-k|$，加权扰动也为 $O(\gamma)$。于是 $T_H^{-1}$ 保留某个指数加权空间。对每个 $|\gamma'|\le K$ 取一个最短代表，Bessel 首项给 $\max_{|\gamma'|\le K} D_H(\gamma')^{-1/2}\le C e^{C K\log(K+2)}$。

由 (2) 和同类 Cauchy–Schwarz，
$$
\sum_{\gamma'\in\Gamma} e^{2\gamma|\gamma'|}
 \frac{|\widehat f_0(\gamma')|^2}{D_H(\gamma')}
 \le\sum_{h\in\Gamma_0}e^{2\gamma|h|}\frac{|\widehat f_0(h)|^2}{D_h}<\infty.
\tag{5}
$$
因此 $u=T_H^{-1}D_H^{-1/2}f_0$ 具有指数衰减。这个证明包含共振别名，且保留原实际 $G$ 和真实标签。

## 4. 物理目标的对数谱尾与高频积分

以一般度量稿的物理 Haar 算子 $\mathcal A=d_G^{-1}K_G\xi^2$ 为准。将函数 $h$ 改写为 $d_G h/m$，在 $L^2(\omega\,dm_H)$ 中表示，其中 $\omega=m^2\xi^2/d_G$。该变换与详细平衡 Hilbert 范数相合（只差全局常数），此时理想算子为 $\mathscr A=K_{*,H}\omega$，目标为 (1) 的 $f_0$。令 $V$ 把 $\ell^2(\Gamma)$ 的 $z$ 映为 Fourier 系数 $D_H^{1/2}z$ 的函数，则 $\mathscr A=VT_HV^*$，这里伴随取加权 Hilbert 内积。设 $\Pi_K$ 保留 $|\gamma'|\le K$，$x_K=\omega^{-1} D_H^{-1/2}\Pi_K u$（右侧 Fourier 序列先转相位函数）。有
$$
f_0-\mathscr A x_K=VT_H(I-\Pi_K)u,\qquad
\|\mathscr A^{-1/2}(f_0-\mathscr A x_K)\|_{\omega}\le C e^{-\gamma K},\qquad
\|x_K\|_\omega\le C e^{C K\log(K+2)} .
$$
中间不等式由 $\mathscr A=(VT_H^{1/2})(VT_H^{1/2})^*$ 的极分解，$\mathscr A^{-1/2}VT_H^{1/2}$ 为部分等距，和 (5) 的指数尾得到。令 $w_0^\star=\mathscr A^{-1/2} f_0$，并记谱投影为 $E_{\mathscr A}$。对任何 $0<\epsilon<1/2$，
$$
\|E_{\mathscr A}([0,\epsilon])w_0^\star\|_\omega
\le C\left[e^{-\gamma K}+\sqrt{\epsilon}\,e^{C K\log(K+2)}\right]
\le C \exp\!\left(-c\frac{\log(1/\epsilon)}{\log\log(1/\epsilon)}\right)
\tag{6}
$$
对足够小 $\epsilon$ 取 $K$ 为 $\log(1/\epsilon)/\log\log(1/\epsilon)$ 的足够小固定倍数。这里得到对数尺度的谱尾，未对 $\mathscr A^{-1/2-\nu}f_0$ 声称有限。

在层 resolvent 的边界 $p=-1/2+i v$ 上，把谱分成 $\lambda\le |v|^{-1/2}$ 与 $\lambda>|v|^{-1/2}$。低谱上 $\sqrt{\lambda}/|1+p\lambda|\le C |v|^{-1/2}$，并乘 (6) 的低谱范数。高谱上 $\sqrt{\lambda}/|1+p\lambda|\le |v|^{-3/4}$。换回实际物理相位函数 $F_p=(I+p\mathcal A)^{-1}y$，得到
$$
\|F_p\|_{L^2(m_H)}
\le C |v|^{-1/2}\exp\!\left(-c_2\frac{\log|v|}{\log\log|v|}\right)
\qquad(|v|\text{ 充分大}).
\tag{7}
$$

若非平凡角色满足 $|1-\lambda_h|^{-1}\le C(1+|h|)^\sigma$，一般度量稿 (3) 的共轭势满足
$$
B(v)=\|b_{-1/2+iv}\|_\infty\le C\|F_p\|_{H^s(H)}
\qquad(s>\sigma+\dim(H)/2,\ s\text{ 整数}).
$$
对来源角色的求和用 Cauchy–Schwarz。核在来源变量的固定 Sobolev 乘子范数和 $\mathcal A F_p$ 的查询一致界均有界。另由固定条带的 Fock 读出表示，$F_p$ 对所有实 $v$ 有统一解析界，因为 $|(1+p\lambda)^{-1}|\le2$。取 Fourier 截断 $K_v\asymp\log(2+|v|)$，低频至多给 $\|F_p\|_{L^2}$ 乘 $(1+K_v)^s$，高频取足够大倍数使其 $H^s$ 尾为 $O(|v|^{-2})$。对数因子由 (7) 的伸缩指数吸收。于是
$$
B(v)\le C |v|^{-1/2}\exp\!\left(-c_3\frac{\log|v|}{\log\log|v|}\right)
\quad\text{于充分大的 }|v|.
\tag{8}
$$
平方积分有限，变量换为 $\log |v|$ 即见。由一般度量稿的高频 resolvent 界及其低频估计，真实合成 Duhamel 和对所有 $L$ 一致趋零。再接真实固定点残差传播与理想层点值尾，得到本稿子域的 B3.3-universal 联合极限。若小除数比多项式大，但截至角色长度 $K$ 的最大逆小除数满足 $\log D(K)=o(K/\log K)$，可直接分低高频应用同一截断。低角色乘 $D(K_v)$ 后仍由 (7) 吸收，高角色使用统一解析尾与次指数逆小除数。该条件可覆盖小除数仅超多项式的部分固定无理旋转，不覆盖一般 Liouville。

## 5. 真实系统、路径判定与剩余引理

prism 的真实非圆系统 $x_{t+1}=(6/5)x_t-x_{t-1}$、$z_1=(1,0)$、实际 $G=\operatorname{diag}(2,1)$ 属于 §2。轨道为单频椭圆，实际度量不守恒。旋转数 $(3+4i)/5$ 由线性对数形式给有效多项式小除数（见一般度量稿 §2）。因此它在所有 $T,L\to\infty$ 路径上恢复真实 $y_T$。同一证明适用于任意固定单频实际 $G$ 和上述算术域，以及 §3 分块多频（含共振和混合闭包）系统。B3.3-paths 的任意 $c>0$ 对数路径及 $0<\beta\le1$ 幂路径均成立，含 $\beta=1$ 边界。固定 $L$ 的实际闭包相位极限、固定 $T$ 的固定点及固定点门槛之后的大深度全尾仍由主入口列出的既有接口覆盖。


**一个固定 Liouville 的正例。** 取无理 $\alpha$ 的连分数首项为 $[0;8,\ldots]$，此后用连分数分母 $q_j$ 递归选择 $a_{j+1}=\lceil\exp[(\log q_j)^2]\rceil$。则 $q_{j+1}\asymp q_j e^{(\log q_j)^2}$。收敛分数的逼近误差使 $\alpha$ 为 Liouville。最佳二类逼近性质给，$q_j\le K<q_{j+1}$ 时 $\min_{1\le n\le K}\|n\alpha\|\ge\|q_j\alpha\|\ge 1/(q_{j+1}+q_j)$，故 $\log D(K)=O((\log K)^2)$，落在 (8) 的软算术扩展内。取真实 $x_t=\cos((t-1)2\pi\alpha)$，将 $(\cos\theta,\sin\theta)$ 到物理相邻状态的线性变换记为 $C_z$，实际 $G=C_z^{-\top}\operatorname{diag}(1,2)C_z^{-1}$。这样白化是固定非圆椭圆，物理标签仍为 $x_{t+1}$，该固定 Liouville 系统对任意联合路径恢复。此前所构造的 $D(q_j)$ 指数远超此软条件的固定 Liouville 系统仍待判断。

任意实际 $G$ 耦合多个活动旋转块时，式 (2) 仍成立，但需要新的实际核引理替代 (4) 的加权逆。具体目标是在商角色上找到对角质量 $\mathscr D$，使 $\mathscr D^{-1/2}K_{*,H}\mathscr D^{-1/2}$ 有可认证下界且其逆保存足够的角色尾，使 (6) 仍能推出 (8)。跨块耦合时，独立 Bessel 质量与角角色的实际非对角结构尚不能由 §2 的 Toeplitz 极限处理。更强 Liouville 的合成末槽仍开放，一般度量稿上的共轭势障碍并非物理失败证据。也可以继续控制层 resolvent 的带符号高频积分，绕过平方可积的充分条件。

### 固定交叉度量对两种直接对角缩放的阻碍

取 $d=2$ 的真实独立分量 $x_{j,t}=\cos((t-1)\omega_j)$，$A_1=\operatorname{diag}(2\cos\omega_1,2\cos\omega_2)$、$A_2=-I$，例如 $\omega_1/(2\pi)=\sqrt2-1$、$\omega_2/(2\pi)=\sqrt3-1$。将物理相邻状态线性换到 $(\cos\theta_1,\sin\theta_1,\cos\theta_2,\sin\theta_2)$。在此坐标固定实际度量 $\begin{psmallmatrix}aI_2&cI_2\\cI_2&aI_2\end{psmallmatrix}$，$0<c<a$，并拉回真实 $z$ 坐标。该正定度量跨耦合两个实际活动频率，白化核指数为
$$
a\cos(\theta_1-\varphi_1)+a\cos(\theta_2-\varphi_2)
+c\cos(\theta_1-\varphi_2)+c\cos(\theta_2-\varphi_1).
$$
记 $C_n(j,k)$ 为查询角色 $(n+j,n-j)$、来源角色 $(n+k,n-k)$ 的 Fourier Gram 元素。逐个指数展开后
$$
C_n(j,k)=\sum_{r\in\mathbb Z}
 I_{n+j-r}(a)\,I_{n-k-r}(a)\,I_r(c)\,I_{r+k-j}(c).
\tag{9}
$$
以独立参考质量 $I_n(a)^2$ 缩放 $(n,n)$ 对角。仅 $r=1$ 项给 $C_n(0,0)/I_n(a)^2\ge I_1(c)^2[I_{n-1}(a)/I_n(a)]^2=\Omega(n^2)$。因此 §3 的独立对角参考在该固定实际 $G$ 下连一致上界也没有。

改用实际 Gram 对角也不够。令 $\rho=c/(a+c)$。$C_n(0,0)$ 的非负求和权 $I_{n-r}(a)^2 I_r(c)^2$ 在 $0\le r\le n$ 与
$$
\frac{((a+c)/2)^{2n}}{(n!)^2}
\left[\binom nr \rho^r(1-\rho)^{n-r}\right]^2
$$
有统一常数上下比较。二项分布的大偏差给 $r/n$ 在任何固定的 $\rho$ 邻域之外质量指数小，二项质量的平方和至少为 $1/(n+1)$。$r<0$ 与 $r>n$ 的项由端点权乘可和阶乘尾支配。例如 $r=-k$，其相对 $r=0$ 的权比至多 $C(a c/4)^{2k}(n!/(n+k)!)^2/(k!)^2$。这些结论乘有限阶 $(1+n+|r|)$ 多项式后仍成立。相邻阶 Bessel 比的统一上界和大阶渐近均由幂级数的首项界得到。

在 $r/n\to\rho$ 的主质量区，式 (9) 中 $C_n(0,1)$ 的项相对于 $C_n(0,0)$ 的同 $r$ 项之比趋于 $[2(n-r)/a][c/(2(r+1))]\to1$，$C_n(1,1)$ 的同类比趋于 $(n-r)/(n-r+1)\to1$。外区用上述带多项式尾界。故
$$
\frac{C_n(0,1)}{\sqrt{C_n(0,0)C_n(1,1)}}\longrightarrow1 .
$$
实际对角缩放后的这两个角色形成趋于秩一的二阶主块，故无一致正下界。该退化来自固定真实度量下的角色簇。它限制了逐角色对角缩放的路线，未给出物理末槽的违例。下一步应先对这些近共线角色作块正交化，并核对 $d_G y$ 在退化簇方向上的真实投影。

### 同一交叉系统在真实总次数块上可闭合

式 (9) 的退化块位于总次数 $2n$。这条真实系统的核在两个相位同时平移下不变，$\xi^2$、$d_G$ 也不变，而物理标签仅有总次数 $q=\pm1$。因此实际 $\mathscr A$ 不会从物理初值进入式 (9) 的退化块。对该模型（取 $0<c<a\le2$），固定任一总次数 $q\in\mathbb Z$ 可以给出正的归一化谱下界。

把角色写成 $(j,q-j)$。查询 $j$ 与来源 $k$ 的核系数及对角参考为
$
K^{(q)}_{jk}=\sum_{r\in\mathbb Z} I_{j-r}(a) I_{q-k-r}(a) I_r(c) I_{k-j+r}(c),
\qquad D^{(q)}_j=I_{|j|}(a)I_{|q-j|}(a).
\tag{10}
$
先取 $q=0$。令 $u=r$、$v=k-j+r$、$x=j-r$，归一化后的第 $r$ 项为
$
\frac{I_x(a) I_{x+u+v}(a)}{I_{x+u}(a)I_{x+v}(a)}\, I_u(c) I_v(c).
\tag{11}
$
它由 $C e^{-\eta(|u|+|v|)}$ 支配，以下给出各符号分支。把各 $I_s(t)$ 换成 $(t/2)^{|s|}/|s|!$，只改变固定乘数。对 $u,v$ 同号，$a\le2$ 时这个双边领先项序列是对数凹的，相对的 $a$ 因子商至多 1。$c$ 的两因子给阶乘尾。

对异号，利用交换及反号可设 $u=p\ge m=-v\ge0$，并可将 $x$ 换成 $m-p-x$ 而保持商不变。当 $x\ge m$，$a$ 的幂相消，阶乘比至多 $\binom{p+m}{m}$（最大值在 $x=m$），仍由 $I_p(c)I_m(c)$ 的阶乘尾吸收。当 $0\le x<m$，令 $d=m-x$、$P=p-d$、$M=m-d$。包含两个 $c$ 因子后，(11) 的领先项为
$
(c/a)^{2d}(c/2)^{P+M}
  \frac{(d+P+M)!d!}{P!M!(d+P)!(d+M)!}
\le (c/a)^{2d}\frac{c^{P+M}}{P!M!}.
$
不等式用 $\frac{(d+P+M)!d!}{(d+P)!(d+M)!}\le\binom{P+M}{P}$。若 $x<0$ 而 $m-p-x\ge0$，由替换回到前两种情况。若两者均负，令 $P=-x$、$M=x+p-m$，则领先项为
$
(c/a)^{2m}(c/2)^{P+M}
 \frac{(m+P)!(m+M)!}{P!M!(m+P+M)!m!}
\le (c/a)^{2m}\frac{(c/2)^{P+M}}{P!M!}.
$
每个分支均给所述指数界。

对固定 $q\ne0$，(11) 只需再乘
$
\frac{I_{q-k-r}(a)}{I_{k+r}(a)}
\left(\frac{I_j(a)I_k(a)}{I_{q-j}(a)I_{q-k}(a)}\right)^{1/2}.
$
若 $|j|>2(|u|+|v|+|q|+1)$，$j,k,k+r$ 同号且绝对值可比。由固定阶移位的阶乘比，三个因子的幂次抵消，得到统一常数。其余情形这三处的绝对阶数均为 $O(1+|u|+|v|+|q|)$，移位比至多乘固定多项式。缩小 $\eta$ 后仍有指数界。对 $r$ 求和，因 $v-u=k-j$，归一化矩阵行列指数可和。

对固定 $k-j=l$，在 $j\to\pm\infty$ 时每个固定 $r$ 项的归一化 $a$ 因子比趋于 1（总阶相消），故由支配收敛，归一化第 $l$ 对角趋于 $\sum_r I_r(c)I_{l+r}(c)=I_l(2c)$。余下按 §2 的同一实谱论证，得到符号 $e^{2c\cos\vartheta}$ 的双边 Toeplitz 加紧算子。每个角色 $(j,q-j)$ 仍有有限多项式 Fock 读出，故该归一化算子无核、正可逆，加权逆保留小的指数权重。

在物理的 $q=\pm1$ 块上，$\omega=\xi^2/d_G$ 和前文切换权均不混合总次数。真实 $f_0=d_G y$ 的 Fourier 尾仍满足 (2)，不同的是这里只保留实际进入的两个块。对角质量 $D_j^{(q)}$ 的逆平方根增长至多 $e^{C K\log(K+2)}$（$|j|\le K$）。因此 §4 的 (6)–(8) 分别在两块内成立，合并后给同一交叉系统的任意联合路径恢复。这个物理子域允许真正的跨频耦合。它依赖共同相位旋转对核的对称性，任意实际 $G$ 的跨块耦合一般会连总次数也混合。

## 6. 核验

在共享包根运行 `python -B scripts/verify_package.py`，核验 268 项通过。下列命令比较独立 FFT 与单椭圆公式、共振角色压缩，以及交叉双频模型的相邻簇重叠与真实总次数块极限。重叠在 $n=20,80,320$ 时分别约为 $0.968708,0.992167,0.998041$。这些是诊断核对，渐近及联合尾由解析证明给出。本稿待独立复核。

```powershell
@'
import numpy as np
from scipy.special import gammaln, logsumexp

def log_bessel(order, value):
    n = np.abs(np.asarray(order))
    return (n*np.log(value/2)-gammaln(n+1)
            +logsumexp(np.stack([
                k*np.log(value*value/4)-gammaln(k+1)
                +gammaln(n+1)-gammaln(n+k+1)
                for k in range(28)]),axis=0))

def B(n,x):
    return np.exp(log_bessel(n,x))

# Single-ellipse Fourier matrix, independently computed by a 2D FFT.
n = 128
a, b = 1.2, 0.35
theta = 2*np.pi*np.arange(n)/n
v = np.exp(a*np.cos(theta[:,None]-theta[None,:])+b*np.cos(theta[:,None]+theta[None,:]))
fft = np.fft.fft2(v)/(n*n)
j = np.arange(-7,8)
m = (j[:,None]+j[None,:])//2
r = (j[:,None]-j[None,:])//2
parity = ((j[:,None]+j[None,:])%2)==0
formula = np.where(parity,B(m,a)*B(r,b),0)
assert np.max(np.abs(fft[j[:,None]%n,(-j[None,:])%n]-formula)) < 2e-13

# Resonant restriction theta_2=2 theta_1: explicit alias compression.
a2,b2 = .9,.23
j0 = np.arange(-12,13)
u,v0 = np.meshgrid(j0,j0,indexing="ij")
freq = (u+2*v0).ravel()
def kernel_matrix(inds, a, b):
    ou = inds[:,None]+inds[None,:]
    ev = inds[:,None]-inds[None,:]
    return np.where((ou%2)==0,B(ou//2,a)*B(ev//2,b),0)
ambient = np.kron(kernel_matrix(j0,a,b),kernel_matrix(j0,a2,b2))
k_res = np.exp(a*np.cos(theta[:,None]-theta[None,:])+b*np.cos(theta[:,None]+theta[None,:])
               +a2*np.cos(2*(theta[:,None]-theta[None,:]))+b2*np.cos(2*(theta[:,None]+theta[None,:])))
rfft = np.fft.fft2(k_res)/(n*n)
for i0 in range(-5,6):
    for j1 in range(-5,6):
        alias = ambient[np.ix_(freq==i0,freq==j1)].sum()
        assert abs(alias-rfft[i0%n,(-j1)%n]) < 1e-11

# Cross-coupled admissible nonconserving two-plane metric.
def cross_coeff(n,j,k,a,c):
    r = np.arange(-24,n+25)
    return logsumexp(log_bessel(n+j-r,a)+log_bessel(n-k-r,a)
                     +log_bessel(r,c)+log_bessel(r+k-j,c))
for n in (20,80,320):
    h0 = cross_coeff(n,0,0,1.,.35)
    h1 = cross_coeff(n,1,1,1.,.35)
    off = cross_coeff(n,0,1,1.,.35)
    print(n, "normalized two-role overlap", format(np.exp(off-.5*(h0+h1)), ".9f"))
assert np.exp(off-.5*(h0+h1)) > .99
print("PASS: ellipse coefficients, resonant compression, and cross-coupled overlap")

# Fixed total charge q=1, the physical sector of this system.
def charge_ratio(j,k,q,a,c):
    r = np.arange(-32,33)
    K = logsumexp(log_bessel(j-r,a)+log_bessel(q-k-r,a)
                  +log_bessel(r,c)+log_bessel(k-j+r,c))
    D = .5*(log_bessel(j,a)+log_bessel(q-j,a)
            +log_bessel(k,a)+log_bessel(q-k,a))
    return np.exp(K-D)
for sign in (-1,1):
    assert abs(charge_ratio(sign*320,sign*320+1,1,1.,.35)-B(1,.7)) < .002
print("PASS: physical-sector Toeplitz limit")
'@ | python -B -
```
