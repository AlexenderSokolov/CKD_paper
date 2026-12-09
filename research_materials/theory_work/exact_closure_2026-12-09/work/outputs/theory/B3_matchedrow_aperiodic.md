# B3.3｜非周期 matched row 的真实初值与联合深度

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。本稿给出守恒实际 $G$ 下、具有已证源可见恢复幂率的单频和双频非周期系统的全路径结果。对任意无理守恒单频，有限前缀 Duhamel 项也已经一致控制。B3.3-universal 的任意非周期实际 $G$ 父域和 B3.3-paths 的全域中间区仍开放。

## 1. 合同、真实更新和输入版本

两个冻结问题直接依赖 R0.1（加权最大诱导范数）和 R0.2（全整数小除数），使用[任务卡 §2、§7.3](../../tasks/B_DEPTH_ALL_REMAINING.md)和[注册表](../../plan/04_QUESTION_REGISTER.json)。实际 `HEAD` 为 `da55a1387b638aecd6501b41c5520513ee90014c`。原题摘要取[冻结账本模板](../../templates/CLOSURE_LEDGER.json)。

| 原题或证据 | SHA-256 |
| --- | --- |
| B3.3-universal 原合同 | `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1` |
| B3.3-paths 原合同 | `a6e0f0e70abc700a9cb5c6276e83400b8165a8b22d586c3911ff1de69d60d7d4` |
| 冻结注册表文件 | `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740` |
| 冻结 B 任务卡 | `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6` |
| [包清单](../../PACKAGE_MANIFEST.json) | `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d` |
| [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md) / [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md) | `dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957` / `4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb` |
| [前一 B3 联合稿](B3_matchedrow_joint.md) | `b3d8df9b168cb1acf08efd886c064847071b14e975c35bbdbe18125881c54443` |
| [常值 source](../checks/B3_source_necessity.md) | `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e` |
| [单频 C-L2-RATE](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | `475f4f5126cf0bcc735f214014c093dc0ccba4f7d4fd5cf7870cac0b53a15c2` |
| [双频 A1](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a` |
| [BP.2](B_PROPAGATION_FORCING.md) / [BP.3](B_PROPAGATION_LONG_DEPTH.md) | `bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb` / `6c6a70ba8d1a63c56878e34fa697fc27e945de853d686723250fdffecb6b115a` |

保持固定系统、初态、实际 $G$、标签 $y_t=Bz_t$ 与指数 Fock 核。记 $\kappa_t=K_G(z_t,z_t)$、$f_t=\phi(z_t)/\sqrt{\kappa_t}$。$Q_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/\kappa_s$，$Z_t=\sum_{s\le t}Q_{ts}$，$A=D_Z^{-1}Q$，$M=I-A$。两头共享 $Z_t$，标签头只读 $s<t$，单位步长、零预测初值。以 $\widetilde u_t=u_t/\sqrt{\kappa_t}$ 归一化，$\widetilde Q$ 变为单位特征的因果 Gram，$\widetilde A=D_Z^{-1}\widetilde Q$，$\widetilde M=I-\widetilde A$。实际递推给
$$
\widetilde r^{(L)}=\widetilde r^*+\widetilde M^L(\widetilde y-\widetilde r^*),\qquad
\widetilde Q\widetilde r^*=\widetilde y .
\tag{1}
$$
首槽始终输出零。$\kappa_t$ 和其倒数在紧致域有界，因此归一化末槽的收敛等价于真实末槽收敛。向量输出逐标量坐标再取 Euclidean 范数。

## 2. 吸收余量、深度平滑及其算子极限

固定 $0<\delta<1$，令 $\alpha=1+\delta$、$w_t=Z_t t^{-\alpha}\asymp t^{-\delta}$。沿前一联合稿 (5)(6) 的证明，在尾部 $t\ge m_0$ 用反复分部求和估计。对尾块输入 $u$，定义 $D=\sum_{t\ge m_0} t^{-\alpha}|u_t|^2$，$E=\sum_{t\ge m_0}t^{-\alpha-1}\|\sum_{s=m_0}^t f_s u_s\|^2$。先取有限支撑。由该稿的平均投影上界 $S\preceq I$ 和一致滑窗平均，先固定长度 $n$ 使投影平均误差不超过 $\delta/8$，再增加 $m_0$ 吸收分部求和的 $O(m_0^{-1/2})(D+E)$ 和查询分母的相对误差。尾块 $A_+$ 满足
$$
2\operatorname{Re}\langle u,A_+u\rangle_w\ge D+(1+3\delta/4)E,\qquad
\|A_+u\|_w^2\le(\delta/8)D+(1+\delta/4)E .
$$
第一式的系数由 $\alpha(1+1/m_0)^{-\alpha-1}$ 得到。于是对 $M_+=I-A_+$ 存在 $a_\delta>0$，使
$$
\|M_+u\|_w^2+a_\delta\big(D+\|A_+u\|_w^2\big)\le\|u\|_w^2 .
\tag{2}
$$
稠密延拓与因果限制给无限尾块及任意有限尾块同一不等式。有限尾块用零延拓，保留完整输入的 $D$，丢掉终点后的非负输出即可。此处估计只用整条固定轨道上的一致滑窗平均，允许任意小除数。

令 $u_j=M_+^j u$。由 (2) 得 $\sum_{j=0}^L\|A_+u_j\|_w^2\le a_\delta^{-1}\|u\|_w^2$。$\|A_+u_j\|_w$ 因交换关系和收缩而非增，故 $\|M_+^L A_+\|_{w\to w}\le a_\delta^{-1/2}(1+L)^{-1/2}$。全算子可写作 $\widetilde M=\begin{pmatrix}H&0\\X&M_+\end{pmatrix}$，$H$ 为固定有限头块，$\|H^j\|=O(\rho^j)$ 对某 $\rho<1$，$X$ 有界。若 $P_L=\sum_{j=0}^{L-1}M_+^{L-1-j}X H^j$，则 $\widetilde M^L\widetilde A$ 的下左块是
$$
P_L-P_{L+1}=\sum_{j=0}^{L-1}M_+^{L-1-j}A_+XH^j-XH^L .
$$
按 $j\le L/2$ 与 $j>L/2$ 分开，几何尾与 $(L-j)^{-1/2}$ 的卷积为 $O((1+L)^{-1/2})$。结合其余块，得到对所有有限前缀统一的
$$
\|\widetilde M^L\|_{w\to w}\le C_\delta,\qquad
\|\widetilde M^L\widetilde A\|_{w\to w}\le C_\delta(1+L)^{-1/2}.
\tag{3}
$$
行 Cauchy–Schwarz 给 $|(\widetilde A u)_T|\le C T^{-(1-\delta)/2}\|u_{1:T}\|_w$。由 (3) 和交换关系进一步得
$$
\begin{aligned}
|(\widetilde M^L\widetilde A u)_T|&\le C T^{-(1-\delta)/2}\|u_{1:T}\|_w,\\
|(\widetilde M^L\widetilde A^2 u)_T|&\le C T^{-(1-\delta)/2}(1+L)^{-1/2}\|u_{1:T}\|_w .
\end{aligned}
\tag{4}
$$
有限尾块上 $D\ge \|u\|_w^2/(c_1T)$，其中 $Z_t\le c_1t$。因此 (2) 给 $e^{-cL/T}$ 型尾块幂界。与 $H^j$ 几何尾卷积，可取更小的固定 $c>0$ 使全有限前缀有 $\|\widetilde M^L\|_{w\to w}\le C e^{-cL/T}$。换回物理末槽，且 $\widetilde y-\widetilde r^*$ 有界，得到 $|r_T^{(L)}-r_T^*|\le C\sqrt T\,e^{-cL/T}$。这是由严格吸收余量得到的联合长尾，BP.3 的直接有限前缀证书另见其本文 §3。

**$1/L$ 型解析幂界对这一权重不成立。** 常值轨道有 $\widetilde A_{ts}=\mathbf1_{s\le t}/t$。取 $a=(1-\delta)/2$，固定实 $\tau$，在从 $m_0$ 到 $N$ 的尾块上取 $u_t=t^{-a+i\tau}$。对 $m_0\le t\le N$，积分与和之差有界，因为 $s^{-a+i\tau}$ 的导数在 $[m_0,\infty)$ 可积。故
$$
(\widetilde A-\lambda_\tau I)u_t=O_\tau(t^{-1}),\qquad
\lambda_\tau=(1-a+i\tau)^{-1}.
$$
误差加权范数有界，$\|u\|_w^2$ 随 $N$ 如 $\log N$ 增长。对固定 $L$ 先令 $N\to\infty$，多项式传递给 $\sup_N\|\widetilde M^L\widetilde A\|_{w\to w}\ge |1-\lambda_\tau|^L|\lambda_\tau|$。其中 $|1-\lambda_\tau|^2=1-\delta/((1-a)^2+\tau^2)$。再取 $\tau=\sqrt L$ 得 $\Omega(L^{-1/2})$。该构造是算子锐性证据，常值物理标签的联合残差仍由前稿趋零。

## 3. 固定点项的源能量早晚分割

在任意冻结轨道，定义归一化源释能尾 $\mathcal E(n)=(\sum_{s>n}\|\widetilde r_s^*\|_2^2)^{1/2}$。由真实在线投影，$\mathcal E(n)$ 至多源的可见 HS 误差 $D_n$。有限前缀满足 $\widetilde Q+\widetilde Q^*=\operatorname{Gram}(f_1,\ldots,f_T)+I$，故 $\|\widetilde Q^{-1}\|_{2\to2}\le2$。因果性和前缀求和分解将同一估计搬到单调权 $t^{-\delta}$，再由 $w_t\asymp t^{-\delta}$ 得固定常数。

对 $1\le n<T$，将 $\widetilde r^*=b_{\le n}+b_{>n}$ 按真实标签槽截开。前半写成 $b_{\le n}=\widetilde A\,\widetilde Q^{-1}D_Z b_{\le n}$。其预像的截断范数不超过 $C n^{1-\delta/2}\mathcal E(0)$。对后半直接用 $\widetilde M^L$ 加权幂界和坐标权 $w_T^{-1/2}$。故
$$
\sup_{L\ge0}\|(\widetilde M^L\widetilde r^*)_T\|_2
\le C\left(T^{-(1-\delta)/2} n^{1-\delta/2}\mathcal E(0)
       +(T/n)^{\delta/2}\mathcal E(n)\right).
\tag{5}
$$
若 $\mathcal E(n)=O(n^{-s})$ 对某 $s>0$，取 $n=\lfloor T^{1/3}\rfloor$、$0<\delta<\min(s,1/2)$，两项都趋零且界与 $L$ 无关。所需条件是源尾能量有幂上界。该分割可以直接调用单频 C-L2 与双频 A1 的可计算 $D_n$。

## 4. 守恒轨道的 Duhamel 项无需除以小除数

假定实际 $G$ 守恒，活动轨道为一个或两个正交旋转平面，可带静态分量。频率向量 $\omega$ 的不同整数组合在模 1 下互异。记 $p_h>0$ 为单位特征 Gram 的 Fourier 质量。它是有限个归一化 Bessel 系列的乘积，$\sum_h p_h=1$。令 $\lambda_h=e^{2\pi i h\cdot\omega}$，$c_j=\sum_h p_h\lambda_h^j$。此时 $\kappa_t$ 恒定，$\widetilde Q_{ts}=c_{t-s}$ 对 $s\le t$。物理标签是有限个 $y_m(t)=\lambda_m^{t-1}$ 的线性组合，$m$ 为零角色或活动坐标的正负单位角色。复化只用来做线性分解，最后取原物理组合。

对一个角色令 $\mu_m=p_m/p_0$、$q_m=1-\mu_m\in[0,1)$、$g_m=(\widetilde M-q_m I)y_m$。分母乘回后恰得
$$
Z_tg_m(t)=\sum_{h\ne0} b_{m,h}
   \sum_{s=1}^t \lambda_{m+h}^{t-s}\lambda_m^{s-1},
\qquad b_{m,h}=\mu_m p_h-p_{m+h}.
\tag{6}
$$
这是展开 $Z_t=\sum_{j=0}^{t-1}c_j$ 与 $\widetilde Qy_m$，再取消零角色所得。$\widetilde Q^{-1}$ 为因果 Toeplitz 逆，与因果卷积交换。令 $r_{m,s}^*=(\widetilde Q^{-1}y_m)_s$，则预像 $\zeta_m=\widetilde Q^{-1}D_Zg_m$ 满足
$$
\zeta_m(t)=\sum_{h\ne0} b_{m,h}\lambda_{m+h}^{t-1}\,W_{m,t}(m+h),
\qquad
W_{m,t}(j)=\sum_{s=1}^t r_{m,s}^*\,\overline{\lambda_j}^{\,s-1}.
\tag{7}
$$
该 $W_{m,t}$ 就是谱空间 $L^2(p)$ 中对一致目标 $W_m(j)=\mathbf1_{j=m}/p_m$ 的真实在线 source 读出。其第 $t$ 个单位特征为 $(\overline{\lambda_j}^{\,t-1})_j$。 Gram 等式和逐行回代可逐项核对 (7)。由于 $h\ne0$，$W_m(m+h)=0$。用 Cauchy–Schwarz 得
$$
|\zeta_m(t)|\le
\left(\sum_{h\ne0}|b_{m,h}|^2/p_{m+h}\right)^{1/2}
\|W_{m,t}-W_m\|_{L^2(p)}.
\tag{8}
$$
该系数和有限。对每个固定移位 $m$，Bessel 的阶乘领先项及其统一倍数上下界给 $p_h/p_{m+h}\le C_m(1+\|h\|_\infty)^{\|m\|_1}$。据此 $p_h^2/p_{m+h}$ 由一个多项式乘阶乘尾支配，$p_{m+h}$ 自身可和。以上各式避免将有序前缀和除以小除数。

若源可见强恢复成立，则 $\zeta_m(t)\to0$，故
$$
T^{-(1-\delta)/2}\|(\zeta_m)_{1:T}\|_w\to0.
$$
证明是先丢开固定有限头部，其余用 $\zeta_m$ 酌取小的上界并用 $\sum_{s\le T}w_s=O(T^{1-\delta})$。若可见源误差有 $O(t^{-s})$ 幂率且 $2s+\delta<1$，此比值为 $O(T^{-s})$。由 $g_m=\widetilde A\zeta_m$ 和
$$
\widetilde M^L y_m -q_m^L y_m
=\sum_{j=0}^{L-1}q_m^j\widetilde M^{L-1-j}\widetilde A\zeta_m,
\tag{9}
$$
用 (4) 后按几何级数求和。这样有限前缀 Duhamel 对全部 $L$ 一致趋零。C-L2 的任意无理单频强恢复适用于 (8)，包括固定 Liouville；其当前缺口仅剩 (5) 路线下的 $r^*$ 传播。双频丢番图域可用 A1 的同角色源界。C-L2/A1 的公式适用于任意固定有限支撑目标，故逐角色用同一系统的源幂率即可。

**任意无理守恒单频的增长路径。** 对一般轨道，用 (4) 的第一式求和并利用 $\widetilde r^*\in\ell^2(w)$，给
$
\left|[(I-\widetilde M^L)\widetilde r^*]_T\right|
\le C L T^{-(1-\delta)/2}\|\widetilde r^*\|_w .
\tag{9a}
$
结合 (9) 的全层一致性，任意固定无理守恒单频在 $L(T)\to\infty$ 且 $L(T)=O(T^\beta)$、$0<\beta<1/2$ 时收敛，取 $0<\delta<1-2\beta$ 即可。所有固定 $c>0$ 的对数路径也在此内。这一结论覆盖下面的固定 Liouville 系统。

## 5. 非周期联合定理、路径表与剩余问题

**非周期作者定理。** 对实际 $G$ 守恒、单频或双频、活动频率满足相应已证的全整数丢番图条件的固定系统，允许静态分量。真实 matched row 的所有 $T,L$ 满足
$$
\|r_T^{(L)}\|_2\le C\big(q^L+T^{-1/48}\big),
\qquad q\in(0,1).
\tag{10}
$$
例如取 $s=1/8$、$\delta=1/16$ 接 C-L2 或 A1 的源界。式 (5) 的头、尾指数分别为 $-7/48$ 与 $-1/48$。式 (8)–(9) 为 $O(T^{-1/8})$，$r_T^*$ 也由源误差控制。取 $q$ 不小于真实标签有限个 $q_m$，把各项代回 (1) 即得。$q^L$ 描述实际物理模式，尤其静态角色在第一层的理想项消失。固定系统的 $C$ 依赖真实读出、源率和尾块吸收阈值。若要具体误差门槛，应保留 C-L2/A1 的有限 $D_n$，按 (4)(5)(8) 评估误差包络。等分布部分可由有限角色平均和一致尾界认证滑窗阈值。

| 冻结路径 | matched row 已证范围 | source 已证范围 |
| --- | --- | --- |
| 固定 $T$，$L\to\infty$ | 同前缀 $r_T^*$。$T=1$ 的物理误差恒为 $y_1$，一般 $T$ 仍需检查固定点精度。 | $L\ge T-1$ 后等于 $r_T^*$。 |
| 固定 $L$，$T\to\infty$ | 全冻结域的 $\limsup$ 等于 $\max_\theta\sqrt{\kappa(\theta)}\|h_L(\theta)\|$，其中 $h_L$ 是前稿的实际理想层。周期用相位有限集，守恒纯单频用 $q_m^L\max |y|$。一般固定 $L$ 有非零物理见证。 | 非零常值见证对任意固定整数 $L\ge0$ 均不趋零。 |
| $L=\max(1,\lfloor c\log T\rfloor)$，$c>0$ | 固定周期与式 (10) 子域全部收敛。任意无理守恒单频也对全部 $c>0$ 收敛。一般域已有 BP.2 的短程充分条件，缺同域的全 $c$ 判定。 | 同一个常值系统对全部 $c>0$ 违例。 |
| $L=\max(1,\lfloor cT^\beta\rfloor)$，$c>0,0<\beta\le1$ | 周期与式 (10) 子域全部收敛，含 $\beta=1$ 和每个 $c>0$。任意无理守恒单频至少覆盖 $0<\beta<1/2$，其余深度（含 $\beta=1/2$）和一般实际 $G$ 中间区仍缺判定。 | $\beta=1,c\ge1$ 对所有固定系统充分。$0<\beta<1$ 或 $\beta=1,0<c<1$ 用同一个常值见证违例。 |
| 固定点物理门槛后的大 $L$ 全尾 | BP.3 的可计算 $L_0(T,\delta_{\rm tol})$；式 (2) 另给 $C\sqrt T e^{-cL/T}$ 的求解上界。现有短程与长程证书之间的一般非周期区间仍缺。 | $L\ge T-1$ 即可保留固定点物理门槛。 |
| 任意 $T,L\to\infty$ | 所有固定周期和式 (10) 子域成立，全父域仍开放。 | 同域非零常值系统 $L=T-2$ 的残差幅值恒 $|b|$，推翻全称。 |

固定层行的全域结论如下。按前稿 Haar 前缀平均，每个固定 $h_\ell$ 的 $(\widetilde M J-J(I-\mathcal A))h_\ell$ 在槽 $t\to\infty$ 时趋零。$\widetilde A$ 的严格和含对角权均为 $O(1/t)$，因此 $\widetilde M(c_0)\subset c_0$。式 (1) 加有限层 Duhamel 后，理想层与实际残差之差趋零，因为 $r_t^*\to0$。闭包旋转对每个非空相位邻域都有无界访问，故 $\limsup$ 为连续物理标签函数的相位最大值。固定精度下，对周期和式 (10) 域，分别把 $C q^L$ 与 $C T^{-1/48}$ 分配一半容差（周期用其 $T^{-1/4}$），即可得到充分整数对。一般大深度接桥还需可认证的 $r_T^*$ 门槛。

### 固定 Liouville 的源能量障碍

取 $a_1=3$，$q_j=10^{a_j}$，$a_{j+1}=q_j^2$，并固定
$
\omega=\frac18+\sum_{j\ge1}10^{-a_j}.
$
十进制展开有无界零间隔和无限非零位，故 $\omega$ 无理。其截断有分母 $q_j$，误差在 $10^{-a_{j+1}}$ 与 $2\cdot 10^{-a_{j+1}}$ 之间，故 $\omega$ 是固定 Liouville 数。令 $\theta=2\pi\omega$，取真实系统 $x_{t+1}=2\cos\theta\,x_t-x_{t-1}$、$x_0=0,x_1=1$、实际 $G=\begin{psmallmatrix}1&-\cos\theta\\-\cos\theta&1\end{psmallmatrix}$。状态白化能量恒为 1，$x_t=\sin(t\theta)/\sin\theta$，物理读出是 $y_t=x_{t+1}$。归一化谱目标 $W_\star$ 只支撑在 $m=\pm1$，且 $|W_\star(1)|>0$。设 $k_j=1+q_j$，$N_j=10^{\lfloor a_{j+1}/3\rfloor}$。则 $|\lambda_{k_j}-\lambda_1|\le 4\pi q_j10^{-a_{j+1}}$。物理源谱读出 $W_N$ 由 (7) 的实际残差线性组合给出。能量界和 $|u^s-v^s|\le s|u-v|$（$|u|=|v|=1$）给
$
|W_{N_j}(k_j)-W_{N_j}(1)|\le
C|\lambda_{k_j}-\lambda_1| N_j^{3/2}\longrightarrow0.
$
因 $W_\star(k_j)=0$，两坐标至少一个保留固定幅值的误差。其谱质量较小者为 $p_{k_j}$（充分大 $j$），故 $D_{N_j}\ge c\sqrt{p_{k_j}}$。C-L2 对该固定无理轨道给强恢复，源能量恒等式现给 $\mathcal E(N_j)=D_{N_j}$。Bessel 首项给 $p_{k_j}\ge e^{-1}2^{-k_j}/k_j!$。由 $\log N_j\asymp q_j^2$，对每个固定 $s>0$ 有 $N_j^s\mathcal E(N_j)\to\infty$。

这也是对式 (5) 方法的固定系统反例。若选 $n=n(T)$ 使其第一项有界，则 $n=O(T^{(1-\delta)/(2-\delta)})$。在 $T=N_j$ 时，第二项至少为常数乘 $T^{\delta/(2(2-\delta))}\mathcal E(T)$，趋于无穷。故对任意固定 $\delta>0$，这一包络无法判定该系统的物理联合尾。它只测到源在近重合原子上难以分辨目标，未产生真实末槽的非零违例。

**首个未证式。** 固定任意无理守恒单频（含 Liouville），式 (9) 已将真实 Duhamel 全层误差压至 $o(1)$，且 $r_T^*\to0$，因此只需判定
$$
\lim_{\substack{T\to\infty\\L\to\infty}}(\widetilde M^L\widetilde r^*)_T=0 .
\tag{11}
$$
若要在该子域给出反例，式 (11) 的固定系统无界违例即为物理违例。采用有理逼近、令频率随 $T$ 变化，或只观察前缀等分布慢，均不足以产生该违例。一个可换路线是在 Toeplitz 谱模型中用真实 $r^*$ 的 Clark 原子读出约束 $\widetilde M^L$ 的末槽冲激响应，再尝试分开近重合原子和其余质量。式 (5) 在没有源尾率时会留下 $(T/n)^{\delta/2}\mathcal E(n)$，不能仅靠 $\mathcal E(n)\to0$ 消除。非守恒实际 $G$ 还需一个替代 (7) 的真实 Duhamel 表示，因为归一化的因果 Gram 不是 Toeplitz。当前没有同域 Liouville 物理违例。

## 6. 复算

共享包根运行 `python -B scripts/verify_package.py`，核验 268 项通过。原联合稿和常值稿的 SHA-256 已复核与本稿 §1 一致。新增数学结果为作者证明，待独立复核。下列命令用真实守恒交替轨道的二点谱质量 $p_0=5/8,p_1=3/8$（异相因果核 $1/4$）精确核对 (6)–(7) 和实际残差中的两个传播项，实跑 128 个断言。它检验共享的代数式，非周期和全层结论由解析证明给出。

```powershell
@'
from fractions import Fraction as F

T = 24
p = [F(5, 8), F(3, 8)]
c = [F(1), F(1, 4)]
Z = [sum(c[j % 2] for j in range(t + 1)) for t in range(T)]
def apply_Q(u):
    return [sum(c[(t-s) % 2]*u[s] for s in range(t+1)) for t in range(T)]
def apply_A(u):
    return [v/z for v,z in zip(apply_Q(u), Z)]
def solve_Q(y):
    r = []
    for t in range(T):
        r.append(y[t] - sum(c[(t-s) % 2]*r[s] for s in range(t)))
    return r
def apply_M(u):
    return [v-w for v,w in zip(u, apply_A(u))]

count = 0
for m in (0, 1):
    y = [F((-1)**(m*t)) for t in range(T)]
    q = 1-p[m]/p[0]
    b = (1-q)*p[1]-p[(m+1) % 2]
    r = solve_Q(y)
    g = [v-q*w for v,w in zip(apply_M(y), y)]
    zeta = solve_Q([v*z for v,z in zip(g,Z)])
    for t in range(T):
        y_shift = (-1)**((m+1)*t)
        W = sum(r[s]*(-1)**((m+1)*s) for s in range(t+1))
        assert Z[t]*g[t] == b*sum((-1)**((m+1)*(t-s)+m*s) for s in range(t+1))
        assert zeta[t] == b*y_shift*W
        count += 2
    assert apply_A(zeta) == g
    count += 1
    residual = y[:]
    correction = [F(0)]*T
    propagated_source = r[:]
    for L in range(15):
        assert residual == [a-b0+q**L*d+e for a,b0,d,e
                            in zip(r,propagated_source,y,correction)]
        residual = [v+y_t/z for v,y_t,z in zip(apply_M(residual), y, Z)]
        correction = [v+q**L*w for v,w in zip(apply_M(correction),g)]
        propagated_source = apply_M(propagated_source)
        count += 1
print(f"PASS: {count} exact assertions")
'@ | python -B -
```

