# BP.3｜有界缩放失谐下的全深度末槽尾界

作者 @prism。BP.3 题 SHA-256：`3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe`。本稿沿用[第一层稿](B_PROPAGATION_JOINT_DETUNING_FIRST_LAYER.md)的真实轨道、物理核与四阶失谐商，并把[固定层稿](B_PROPAGATION_JOINT_DETUNING_FIXED_DEPTH.md)和[固定点稿](B_PROPAGATION_JOINT_DETUNING_FIXED_POINT.md)接到实际矩阵幂的长深度区间。作者证明，待独立复核。

## 1. 命题与范围

固定 $C_0<\infty$。取真实 AR(2) 参数 $A_1=2\cos\alpha,\ A_2=-1$，$x_0=0,x_1=1$，$\alpha=\pi/2-\beta$，$0\le T\beta\le C_0$，以及 $G=\operatorname{diag}(2,1)$。所有参数在各自的真实轨道内固定。用相邻状态 $z_t=(x_t,x_{t-1})$，定义
$$
 K_{ts}=e^{z_t^\top Gz_s},\qquad Q_{ts}=\mathbf1_{s\le t}K_{ts}/K_{ss},\qquad
 Z_t=\sum_{s\le t}Q_{ts},\qquad A_T=\operatorname{diag}(Z_t)^{-1}Q_T,\qquad U_T=I-A_T.
$$
令 $b_t=\sum_{\ell=0}^{t-2}e^{-4i\ell\beta}$（$b_1=0$；$\beta=0$ 时 $b_t=t-1$），$r_T=Q_T^{-1}b_{1:T}$。存在只依赖 $C_0$ 与该固定模型的 $C,T_*$，使对全部 $T\ge T_*$ 和整数 $j\ge0$，
$$
 \big|[U_T^j r_T]_T\big|\le C\big((j+1)^{-1/4}+T^{-1/4}\big).
 \tag{1}
$$
因此，任取 $T\to\infty,\ j(T)\to\infty$，这项实际末槽瞬态趋零。其对象是上述四阶失谐商的求解误差；一般物理标签的 source 误差门槛和 BP.3 的其余系统域仍需分开证明。复数输入按实部与虚部分别在线性实核上传播。

证明分三步：用四周期基准给真实有限矩阵一个一致等价的加权范数；从该范数的耗散中提取增长深度平滑；最后在物理固定点上用两次连续 Volterra 求逆，将平滑界用于末槽。

## 2. 保留完整分母的折扣调和权

由因果性可把前缀延长到 $m=4\lceil T/4\rceil$。写 $c=m\beta$，则 $c\in[0,2C_0]$（$T\ge3$）。以下省略矩阵下标 $m$；最终只读取第 $T$ 槽。令 $\xi_t=K_{tt}^{-1/2}$、$D_\xi=\operatorname{diag}(\xi_t)$，用波浪线表示 $D_\xi$ 所作的对角相似。令 $\nu_t$ 为归一化 Fock 向量，则
$$
 \widetilde Q_{ts}=\mathbf1_{s\le t}\langle\nu_t,\nu_s\rangle,\qquad
 \widetilde A_{ts}=\widetilde Q_{ts}/Z_t,\qquad P_t=\nu_t\otimes\nu_t .
$$
状态一致有界，故有 $0<q_-\le q_+<\infty$ 使 $tq_-\le Z_t\le tq_+$，且 $D_\xi,D_\xi^{-1}$ 的范数一致有界。后文中的 $\ell^2$ 范数以槽为单位，不除以 $m$。

给精确四周期 $\beta=0$ 的对象加上标 $0$。令 $d_t^0$ 为四种来源相位的物理核平均，$H_t^0=P_t^0/d_t^0$，$S^0=\frac14\sum_{t=1}^4 H_t^0$。有 $0\preceq S^0\preceq I$：在带均匀测度的四相位空间上，令 $Rh(t)=\langle\nu_t^0,h\rangle/\sqrt{d_t^0}$，则 $R^*R=S^0$。$RR^*$ 的对称非负核保持严格正的向量 $a(t)=\xi_t^0\sqrt{d_t^0}$，因为
$$
 d_t^0\xi_t^0=\tfrac14\sum_{k=1}^4\langle\nu_t^0,\nu_k^0\rangle\xi_k^0 .
$$
用 $2|f_t f_k|\le |f_t|^2a(k)/a(t)+|f_k|^2a(t)/a(k)$ 估计其二次型，得 $\|RR^*\|\le1$。取自伴四周期 $B_t$ 使 $H_t^0=S^0+B_t-B_{t+1}$；可从 $B_1=0$ 逐项定义，因为四项偏差相加为零。记 $J=\max_t\|B_t\|$。

真实状态为 $(\cos\theta_t+\tan\beta\sin\theta_t,\sin\theta_t/\cos\beta)$，其中 $\theta_t=(t-1)(\pi/2-\beta)$，所以它与精确四周期状态相差 $O(t/m)$，常数在 $c\in[0,2C_0]$ 上统一。物理核在该紧状态域 Lipschitz；归一化 Fock 向量也 Lipschitz，由
$\|\nu(z)-\nu(z')\|^2=2(1-e^{-\|G^{1/2}(z-z')\|^2/2})\le\|G^{1/2}(z-z')\|^2$。
完整四周期的计数误差有界，因而 $|Z_t-t d_t^0|\le C_1(1+t^2/m)$，$\|P_t-P_t^0\|\le C_1t/m$。结合两个分母的线性下界，存在固定 $E\ge0$ 使
$$
 \frac{P_t}{Z_t}\preceq\frac{H_t^0}{t}+E(t^{-2}+m^{-1})I .
 \tag{2}
$$

选固定整数 $a\ge E+3J+4J^2+2$、$s\ge\max(2a,4J,2)$。选固定 $D\ge4(E+1)$。取 $m\ge\max(s,2D)$，对 $s\le t\le m+1$ 定义
$$
 \omega_t=\frac{(1-D/m)^{t-s}}{t-a},\qquad \gamma_t=\omega_t/t,\qquad w_t=Z_t\omega_t\quad(t\le m).
$$
在尾块 $s,\ldots,m$ 上，$q_-e^{-2D}\le w_t\le2q_+$。尾块的 $\widetilde A$ 仍使用完整 $Z_t$。对尾块输入 $x$，令 $h_t=\sum_{k=s}^t\nu_k x_k$、$h_{s-1}=0$、$\Delta_t=h_t-h_{t-1}$，$D_1=\sum_{t=s}^m\omega_t\|\Delta_t\|^2$。分部求和的有限端点形式为
$$
 2\operatorname{Re}\langle x,\widetilde A x\rangle_w
 =D_1+\sum_{t=s}^m(\omega_t-\omega_{t+1})\|h_t\|^2+\omega_{m+1}\|h_m\|^2 .
 \tag{3}
$$
同时 $\|\widetilde A x\|_w^2=\sum_t\omega_t\langle P_t h_t,h_t\rangle/Z_t$。代入 (2) 和 $H_t^0$ 的分解；其中 $S^0$ 项至多 $\sum_t\gamma_t\|h_t\|^2$。对波动项 $\sum_t\gamma_t\langle(B_t-B_{t+1})h_t,h_t\rangle$ 再作分部求和。末端项是 $-\gamma_m\langle B_{m+1}h_m,h_m\rangle$，上界 $J\gamma_m\|h_m\|^2$ 可由 (3) 的末端支付：$\omega_{m+1}/\omega_m\ge1/4$ 且 $m\ge4J$。首端和各增量平方项总计至多 $(J/s)D_1$。其余两类项逐项用
$$
 \gamma_t-\gamma_{t+1}\le\gamma_t(D/m+3/t),\qquad
 2J\gamma_t\|h_{t-1}\|\|\Delta_t\|
 \le\tfrac14\omega_t\|\Delta_t\|^2+4J^2\frac{\gamma_t^2}{\omega_t}\|h_{t-1}\|^2 .
$$
第一式由 $\gamma_{t+1}/\gamma_t=(1-D/m)t(t-a)/[(t+1)(t-a+1)]$ 得到；第二式的末项系数满足 $\gamma_t^2/\omega_t\le\omega_{t-1}/(t-1)^2$。所以除末端、$\frac12D_1$ 和 $S^0$ 项外，(2) 及波动的总上界为
$$
 \sum_{t=s}^m \omega_t
 \left(\frac{E+3J+4J^2}{t^2}+\frac{E+JD/s}{m}\right)\|h_t\|^2.
$$
而真实权差满足
$$
 \omega_t-\omega_{t+1}-\gamma_t
 =\omega_t\left[\frac{a-1}{t(t-a+1)}+\frac{D}{m}\frac{t-a}{t-a+1}\right]
 \ge\omega_t\left(\frac{a-1}{t^2}+\frac{D}{2m}\right).
$$
由于 $D/2-E-JD/s\ge1$，相减得到尾块的耗散。下式以 $V$ 表示 $\widetilde U$ 的该尾块：
$$
 \|Vx\|_w^2+\tfrac12D_1+\sum_{t=s}^m\frac{\omega_t}{m}\|h_t\|^2
 \le\|x\|_w^2.
 \tag{4}
$$

全矩阵的幂在 $\ell^2$ 上一致有界。事实上，首部的绝对值矩阵为固定维数的下三角非负矩阵，对角元一致小于 1，且其余元一致有界。其 Neumann 和 $(I-|\widetilde U_{\rm head}|)^{-1}$ 可逐行用一致正的对角枢轴求得一致界，故 $\sum_{j\ge0}\|\widetilde U_{\rm head}^j\|_2$ 一致有界。首部到尾部的交叉块各元不超过 $1/(tq_-)$，平方和有统一界。对幂的交叉块用尾部幂、该交叉块和首部幂的有序卷积，再用 (4)，即得结论。其任意前缀的幂也由同一上界控制，因为完整传播是因果的。

## 3. 从耗散到增长深度平滑

记 $B=I-V$。对 $t\ge\varepsilon m$ 且 $t\ge s$，$w_t|(Bx)_t|^2\le(\omega_t/Z_t)\|h_t\|^2\le (q_-\varepsilon)^{-1}(\omega_t/m)\|h_t\|^2$。把 (4) 沿迭代求和，得到
$$
 \sum_{k=0}^{j}\|\mathbf1_{t\ge\varepsilon m}BV^k x\|_w^2
 \le \frac{\|x\|_w^2}{q_-\varepsilon}.
 \tag{5}
$$
若初始 $x$ 逐槽一致有界，则对每个 $k$，$t<\varepsilon m$ 的部分有
$\|\mathbf1_{t<\varepsilon m}BV^k x\|_w^2\le4\|\mathbf1_{t<\varepsilon m} x\|_w^2\le C_2\varepsilon m$。
这是因为该前缀由因果性自成传播，且是 (4) 中收缩矩阵的前缀压缩。由 (5) 在 $0\le k\le j$ 中选出一个 $k$，使其晚段平方范数不超过 $C_3m/(\varepsilon(j+1))$。由于 $B$ 与 $V$ 交换，$\|BV^j x\|_w\le\|BV^k x\|_w$。取 $\varepsilon=(j+1)^{-1/2}$，得 $\|BV^j x\|_w\le C_4\sqrt m(j+1)^{-1/4}$。

在全矩阵上，逐槽一致有界的输入在固定首部的 $\ell^2$ 范数为 $O(1)$，由前节的幂一致界，其贡献仍为 $O(1)$。尾部支持的输入恰由 $B,V$ 作用。因此对任一逐槽一致有界的全矩阵输入 $y$（可随 $m,\beta$ 变化），
$$
 \|\widetilde A\widetilde U^j y\|_2
 \le C_5\big(\sqrt m(j+1)^{-1/4}+1\big).
 \tag{6}
$$
此处 $\|\widetilde A\|_2\le1+\|\widetilde U\|_2$ 使用了全矩阵的统一界。常数按输入的逐槽上界线性缩放。

## 4. 两个平滑预像与物理末槽

令 $u_t=(t-1)/m$、$r(t)=(t-1)\bmod4$，$P_m f$ 表示取样 $(P_m f)_t=f_{r(t)}(u_t)$。用固定层稿中的连续核矩阵 $B_c(u,v)=(q_{rk}(u,v))$ 以及行积分向量 $d_c(u)=\int_0^u B_c(u,v)\mathbf1\,dv$，定义 $\mathcal A_c f=\operatorname{diag}(d_c)^{-1}\int_0^u B_c(u,v)f(v)\,dv$，在 $u=0$ 约去公共因子 $u$。任给光滑函数 $F$ 且 $F(0)=0$，方程 $\int_0^u B_c(u,v)z(v)\,dv=F(u)$ 对应于
$$
 B_c(u,u)z(u)+\int_0^u\partial_uB_c(u,v)z(v)\,dv=F'(u).
 \tag{7}
$$
四个同一 $u$ 的白化相位互异。它们的 Fock Gram 严格正定：选线性泛函将四个点投影到互异实数，若 Fock 向量有线性依赖，则将张量级 $0,1,2,3$ 投影到该方向，得到可逆 Vandermonde 系统，所有系数皆为零。$B_c(u,u)$ 是归一化 Gram 的对角相似，故在 $(c,u)\in[0,2C_0]\times[0,1]$ 上逆一致有界。用该逆把 (7) 化为第二类 Volterra 方程，迭代的第 $k$ 项由 $C_6^k/k!$ 控制；解存在且唯一。对积分方程逐次求导，得到有限各阶光滑范数的统一界（需要相应阶数的 $F$ 和核导数，均在该紧域上有界）。

以 $F=4g_c\mathbf1$ 求得固定点剖面 $f_c$，其中 $g_c(u)=\int_0^u e^{-4icv}\,dv$。再分别取 $F=\operatorname{diag}(d_c) f_c$ 和 $F=\operatorname{diag}(d_c)g_c^{[1]}$，得到光滑的 $g_c^{[1]},g_c^{[2]}$，满足
$$
 f_c=\mathcal A_c g_c^{[1]},\qquad g_c^{[1]}=\mathcal A_c g_c^{[2]}.
 \tag{8}
$$
这两次求逆的右端均在零处消失；等式在零处由连续延拓保持。

固定点稿的估计可在紧 $c$ 区间统一使用，此处 $c=m\beta$ 取实际值。具体而言，按四槽成块，真实完整块与 $B_c$ 的样本及其各一、二阶导数相差 $O(m^{-1})$，来自状态公式中 $\tan\beta$、$\sec\beta-1$ 及相位偏移 $-r\beta$。相邻块行差乘以 $m/4$ 后逼近 $\partial_u B_c$，误差 $O(m^{-1})$。相邻块的右端差为四项指数和，和 $4e^{-4icu_n}\mathbf1$ 相差 $O(m^{-1})$，其中 $u_n=4n/m$。因此把 $f_c$ 代入差分方程的残量为 $O(m^{-1})$。
在归一化 Gram $\Gamma$ 的能量下，局部传播 $H=I-L^{-1}\Gamma$（$L=\operatorname{tril}\Gamma$）满足 $\Gamma-H^*\Gamma H=(I-H)^*(I-H)$。$\Gamma$ 的一致正定给严格收缩，相邻能量度量比为 $1+O(m^{-1})$，所以放宽后可取统一 $\rho<1$。其他历史系数均为 $O(m^{-1})$。误差 $E_n$ 因而满足 $E_n\le\rho E_{n-1}+C_7m^{-1}(1+\sum_{k<n-1}E_k)$，首块误差有统一界。先展开几何递推，再用离散 Gronwall：所得核系数仍为 $O(m^{-1})$，而驱动项为 $O(\rho^n+m^{-1})$，其至 $n\le m/4$ 的总和有界。于是 $E_n=O(\rho^n+m^{-1})$。同一块内从 $u_n$ 换到 $u_t$ 只需 $O(m^{-1})$ 的误差，故
$$
 |(Q_m^{-1}b)_t-(P_m f_c)_t|
 \le C_8\big(m^{-1}+\rho^{\lfloor(t-1)/4\rfloor}\big)\le C_9/t .
 \tag{9}
$$

对 (8) 里的任一一致光滑输入 $z$，按四个相位作 Riemann 和得到 $|(A_mP_m z-P_m\mathcal A_c z)_t|\le C_{10}/t$。细节是：乘 $4/m$ 后，分子、分母的和与各自行积分相差 $O(m^{-1})$。每个同余类网格步长为 $4/m$，两个端点误差与总网格积分误差均为 $O(m^{-1})$；实际状态的 $O(m^{-1})$ 逼近在乘 $4/m$ 后仍给 $O(m^{-1})$。离散分母乘 $4/m$ 后至少为 $4tq_-/m$；连续分子与分母之比由 $\|z\|_\infty$ 控制，故相减只需用离散分母作下界。$t=1$ 直接由两个有界行平均处理。

设 $y=D_\xi P_m g_c^{[2]}$。由 (8)、(9) 和该 Riemann 和界，存在 $|e_t|+|d_t|\le C_{11}/t$ 的误差向量，使
$$
 D_\xi r_m=\widetilde A^2y+\widetilde A d+e .
 \tag{10}
$$
这里 $e=D_\xi(r_m-A_mP_mg_c^{[1]})$、$d=D_\xi(P_mg_c^{[1]}-A_mP_mg_c^{[2]})$，所以 $\|d\|_2$ 有统一上界。真实 $\widetilde A$ 第 $T$ 行的 $\ell^2$ 范数至多 $1/(q_-\sqrt T)$。用交换性、(6) 和幂一致界，(10) 的前两项经 $\widetilde U^j$ 传播到第 $T$ 槽分别为 $O((j+1)^{-1/4}+T^{-1/2})$ 和 $O(T^{-1/2})$。

最后取 $k=\lfloor\sqrt T\rfloor$，把 $e$ 截为 $e_{\le k}$ 与其余项。后者的 $\ell^2$ 范数至多 $C_{11}/\sqrt k$。前者精确等于 $\widetilde A u$，其中 $u=\widetilde Q^{-1}\operatorname{diag}(Z_t)e_{\le k}$。由于 $\widetilde Q+\widetilde Q^*=I+\operatorname{Gram}(\nu)$，有 $\|\widetilde Q^{-1}\|_2\le2$，因而 $\|u\|_2\le2q_+ C_{11}\sqrt k$。同样用第 $T$ 行估计和幂一致界，得到
$$
 |[\widetilde U^j e]_T|\le C_{12}\big(\sqrt{k/T}+k^{-1/2}\big)=O(T^{-1/4}).
$$
将第 $T$ 槽乘回 $\xi_T^{-1}$ 完成 (1)。所有截断与延长均只用于估计；第 $T$ 槽始终是原始前缀的同一个真实矩阵幂。

## 5. 与固定深度极限的接桥

沿 $T\beta\to c$、末槽相位 $r$ 固定的任一序列，令 $V_{j,r}(1)$ 为固定层稿的极限。由 (9) 和 (1)，先固定 $j$ 再令 $T\to\infty$，得到 $|V_{j,r}(1)-f_{c,r}(1)|\le C(j+1)^{-1/4}$。任取深度阈值 $J$，有限个 $j<J$ 由固定层收敛控制；$j\ge J$ 时，真实响应和极限响应各自离对应固定点的距离均受上述尾界控制。令 $T\to\infty$ 后再令 $J\to\infty$，得到
$$
 \lim_{T\to\infty}\sup_{j\ge0}
 \big|[(I-U_T^j)Q_T^{-1}b_{1:T}]_T-V_{j,r}(1)\big|=0 .
$$
故全深度幅度上确界趋于 $\sup_{j\ge0}|V_{j,r}(1)|$。这里使用剖面对 $c$ 的连续性，它由 (7) 的一致收敛迭代级数和系数连续性给出。此结论覆盖有界缩放失谐族及其中任意增长深度；未确定各非零 $c$ 的峰值所在整数深度、最优衰减指数，也未覆盖 $T\beta\to\infty$。
