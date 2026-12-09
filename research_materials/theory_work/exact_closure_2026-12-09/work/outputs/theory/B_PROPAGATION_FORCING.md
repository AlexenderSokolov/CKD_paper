# BP.2｜真实强迫的带符号路径与增长层界

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。本稿给出全 $T,L$ 的可计算上界、保持相消的有限认证和一段严格改善的增长层区间。远超对数的中间深度属于后续 BP.3、B3 路径接桥。

## 1. 版本与对象

| 固定来源 | SHA-256 |
| --- | --- |
| BP.2 问题 | 222df52f488cfc78d13573773f54067fa42a01a7887342b1318b242fbf27f734 |
| [注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [B 卡 §6.2–6.3](../../tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |
| [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [B2.1 物理接口作者稿](B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [B2.3 非卷积作者稿](B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [B1 单频传播](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md) | a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a |

固定真实实值守恒 AR(2)、初态、实际 $G\succ0$、同一指数 Fock 核和 $W_g$。 取相邻拼接 $z_t=(x_t,x_{t-1})$，$y_t=Bz_t=W_g\Phi(G^{1/2}z_t)$。只用同一条轨道，末槽 $T$ 读 $T-1$ 条历史标签，零初始化，单位层增益。$q_{ts}=q_G(\theta_t,\theta_s)$，$Z_t=\sum_{s\le t}q_{ts}$，$A_{ts}=\mathbf1_{s\le t}q_{ts}/Z_t$，$D_A=\operatorname{diag}(A)$。$U=I-A$ 是 matched row 的层传播。原 source 的传播 $I-Q$ 及其固定前缀终止另循 B2.1。以下向量范数与实际标签同单位。

以 B2.3 的 $\mathcal A$、相位采样 $P_T$、$f_\ell=(I-\mathcal A)^\ell y$ 为理想层接口。B2.1、B2.3 目前是待双审的固定版本，§2–§3 的三角恒等式及其条件性估计可直接复核。§4–§5 使用 B2.3 的显式前缀及条带界。

## 2. 同一轨道的真实强迫

实际残差递推为 $r^{(\ell+1)}=U r^{(\ell)}+D_Ay$，$r^{(0)}=y$。因此 $\rho^{(L)}=r^{(L)}-P_T f_L$ 满足
$$
\rho^{(L)}=\sum_{\ell=0}^{L-1}U^{L-1-\ell}H^{(\ell)},\qquad
H_t^{(\ell)}=\frac{y_t+\sum_{s\le t}q_{ts}
       ((\mathcal A f_\ell)(\theta_t)-f_\ell(\theta_s))}{Z_t}.
\tag{1}
$$
这由两条递推相减得出。对角项中的 $y_t$ 来自把严格过去的标签头改写为残差递推。实际预测递推用 $(A-D_A)y$，对角是零。首槽 $A_{11}=1$，故 $U$ 第一行全零，$H_1^{(\ell)}=y_1-f_{\ell+1}(\theta_1)$，并且每层 $r_1^{(L)}=y_1$。对零目标，所有强迫与残差恒零。

写 $\beta_t=1-A_{tt}\in[0,1)$。令 $h_n(b_0,\ldots,b_k)=\sum_{n_0+\cdots+n_k=n}\prod_{a=0}^k b_a^{n_a}$，$n_a$ 为非负整数，$0^0=1$。对 $j\ge0$，
$$
(U^j)_{Ts}
=\sum_{k=0}^{\min(j,T-s)}(-1)^k
  \sum_{T=i_0>i_1>\cdots>i_k=s}
   \left(\prod_{a=0}^{k-1}A_{i_a i_{a+1}}\right)
     h_{j-k}(\beta_{i_0},\ldots,\beta_{i_k}).
\tag{2}
$$
$k=0$ 项只在 $s=T$ 有效。每个矩阵乘积路径由 $k$ 次严格向过去跳转和 $j-k$ 次原槽停留组成。跳转的顺序由索引固定，停留数逐槽计入 $h_{j-k}$，故每条长度为 $j$ 的路径出现一次。跳转带负号，停留带非负对角项。代入 (1) 后，所有层共享实际 $A$，所有 $H^{(\ell)}$ 来自同一个 $y$ 和 Haar 轨道。区间认证应在带符号和形成后取范数。四周期实例运行 5d471aef-68c0-44be-b7f4-4b631e1cc3cc 的 24 项独立复核说明，17 与 65 槽的末层可能有大幅跨层抵消，5 槽同层则无严格抵消证据。它只检验该系统的物理旋转坐标。

## 3. 有序三角上界

取任一对全部 $\ell$ 成立的槽位强迫上界 $F_t\ge\|H_t^{(\ell)}\|_2$。例如 B2.3 §6 给
$$
F_t=\frac{Y}{q_{\min}t}+\frac{2Q_\rho F_\rho}{q_{\min}}\varepsilon_t .
$$
这里沿用 B2.3 常数和小除数和，$q_{\min}\le q_{ts}\le q_{\max}$，$c=q_{\max}/q_{\min}$。按固定前缀计算非负递推
$$
R^{(0)}=0,\qquad R^{(\ell+1)}=F+(D_\beta+A_{<})R^{(\ell)},\qquad
D_\beta=\operatorname{diag}(\beta_t),\quad A_{<}=A-D_A .
$$
三角不等式给 $\|\rho_T^{(L)}\|_2\le R^{(L)}_T$。这是任意 $G$ 和任意频率的有限上界，$F_t$ 中的无限和可以用 B2.3 的显式尾封闭。再加 $I_L(P)$ 得物理末槽上界，对 $T,L$ 全整数有效。固定的小除数条件只在下面的增长率简化用到。

设 $F_t\le F/t$。令 $J_{ts}=\mathbf1_{s<t}/t$，$v_t=1/t$。因 $A_{ts}\le c/t$，逐项有 $D_\beta+A_{<}\le I+cJ$。令 $\mathcal H_T=\sum_{s<T}1/s$，$T=1$ 时空和为零。由严格有序性，
$$
(J^k v)_T=\frac1T
\sum_{T>s_1>\cdots>s_k\ge1}\frac{1}{s_1\cdots s_k}
\le\frac{\mathcal H_T^k}{Tk!}.
$$
对 $k=0$ 约定等于 $1/T$。阶乘来自展开 $\mathcal H_T^k$ 后每个互异索引集合的 $k!$ 个次序。展开 $(I+cJ)^j$ 后对 $j$ 求和，利用 $\sum_{j=k}^{L-1}\binom jk=\binom L{k+1}$，得到
$$
\boxed{\quad
\|\rho_T^{(L)}\|_2\le
\frac{F}{T}\sum_{k=0}^{L-1}\binom L{k+1}\frac{(c\mathcal H_T)^k}{k!}
\le\frac{FL}{T}e^{2\sqrt{cL\mathcal H_T}}.
\quad}
\tag{3}
$$
$L=0$ 两边均为零。最后一步用 $\binom L{k+1}\le L^{k+1}/k!$，并以 $e^{2\sqrt x}=(\sum_{k\ge0}x^{k/2}/k!)^2$ 的非负对角项控制 $\sum_{k\ge0}x^k/(k!)^2$。有限多项式上界也可把 $k$ 截到 $\min(L-1,T-1)$，因为 $J^k=0$ 当 $k\ge T$。对照一步范数幂式，(3) 的阶乘利用了真实因果顺序。

## 4. 同参数增长层比较

在周期 $p\ge2$ 情况，$c_h\le1/\sin(\pi/p)$，故 $\varepsilon_t\le s_b^m/(t\sin(\pi/p))$。周期一时 $\varepsilon_t=0$。更一般地，若固定系统的 $\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa\|h\|_\infty^{-\sigma}$ 对所有 $h\notin\Lambda$，其中 $\kappa,\sigma>0$，则
$$
\varepsilon_t\le \frac{s_{b/2}^m}{2\kappa t}
\left(\frac{2\sigma}{eb}\right)^\sigma .
$$
此处 $s_b=(1+e^{-b})/(1-e^{-b})$，用 $\sin(\pi u)\ge2u$ 对 $0\le u\le1/2$，再以 $\max_{x\ge0} x^\sigma e^{-bx/2}=(2\sigma/(eb))^\sigma$ 控制小除数系数。这两类系统都给显式的 $F$，无需在任意固定频率上假定统一阶。

在 B1 的同一个纯单频圆、同一 $T,L$、同一物理读出上，$f_\ell=(1-\lambda)^\ell y$，所以可直接用 B1 的 $F$，理想偏差项也保持 $q^L\|U_{\rm label}\|$。设 $F>0$，任取 $0<a<1/(16c)$。在 $1\le L\le a\log T$ 上，(3) 的第二上界为 $O(F(1+\log T)T^{-1+2\sqrt{ca}})$，一致为 $o(F/\sqrt T)$。证明用 $\mathcal H_T\le1+\log T$ 与 $\sqrt{\log T(1+\log T)}\le\log T+1/2$。B1 的传播项 $F S_L(K_{\rm orb})/\sqrt T$ 在此区间至少为 $F/\sqrt T$，故 (3) 在该增长域中最终严格改进传播项。任何固定 $L\ge1$ 的比较同样被这个域覆盖。取 $L=\lfloor a\log T\rfloor$ 给同一固定系统的明确联合充分路径。无小除数率时，§3 仍可调用一般前缀和，B2.3 的慢深度路径仍适用。

给定有限 $T,L$ 和同一正容差 $\epsilon$，先比较 (3) 的有限多项式项与 B1 传播项，并可取两者较小值。两传播项在 $L=0$ 或 $F=0$ 时相等。若多项式项不小于旧传播项，包络沿用 B1。若新全界 $\le\epsilon<$ 旧全界，旧证书拒绝该整数点，新证书通过。若 $\epsilon$ 同时在两上界之上或之下，两证书在该整数点的判定相同。对任意指定搜索顺序，只有精确包围前一个允许整数及各必要先前候选，才能另报该证书的首达；这两个充分界不提供真实最小深度的必要性。

## 5. 带符号计算的有限认证

对固定 $T,L$，可以在计算中保留 (1)–(2) 的相消。给定 B2.1 关系格的 Smith 坐标，将 $H$ 表为有限循环分量与自由环面的乘积，用有限分量的全体点及自由坐标上的均匀等分网格。对任意 ambient Fourier 盒 $|h|_\infty\le P$，取自由网格边长大于该盒下 Smith 变换后所有自由频率绝对值。于是真正非平凡的低频角色在网格平均及 Haar 中都为零，平凡角色都为一。二者对来源变量解析函数的平均差至多两倍系数常数乘 $\tau_m(P)$（B2.3 §5），由绝对尾逐项估计。有限群分量没有额外误差。

令 $\mathcal A_P$ 是以上网格的同核行归一算子，输入在网格读取，查询可在全 $H$。两分母皆至少 $q_{\min}$。对真 $f_\ell$，用 B2.3 的 $Q_\rho F_\rho$ 与 $Q_\rho$ 控制分子和分母 Fourier 尾，得
$$
\|(\mathcal A_P-\mathcal A) f_\ell\|_{\infty,H}
\le \frac{4Q_\rho F_\rho}{q_{\min}}\tau_m(P).
$$
有限层从 $y$ 开始，用 $\|I-\mathcal A_P\|_{\infty\to\infty}\le2$ 迭代，给理想层的网格误差至多 $(2^\ell-1)4Q_\rho F_\rho\tau_m(P)/q_{\min}$。因此任一固定 $L$ 下可按指定误差选择有限 $P$，在每个真实 $\theta_t$ 上得到 $f_\ell$ 的外包围。用真实有限 $A$、精确形式 (1)–(2) 与外向标量运算传播，能认证带符号和及其一致物理换算。这个过程不在不同层替换实际标签或因果矩阵。其网格认证代价依赖固定系统与容差，只为给有限 $(T,L)$ 一个可复算证书。

## 6. 接桥仍需的估计

(3) 在短增长深度给严格充分改进。它把有序路径内部取绝对值，不能推出真实跨层相消在整个增长域的统一程度。待 BP.3 接桥的精确问题是对同一物理初值 $y-r^*$ 控制 $[(I-A_T)^L(y-r^*)]_T$，并给一般实际 $G$ 的有效 source 末槽阈值。短深度和足够长的固定点求解区间之间，应与 [既有 B3 联合稿](B3_matchedrow_joint.md) 的周期全联合结果、加权尾部入口及非周期预像缺口对齐。
