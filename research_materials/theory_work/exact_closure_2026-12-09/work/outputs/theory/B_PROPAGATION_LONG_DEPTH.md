# BP.3｜任意实际度量的长深度求解误差

作者 @prism（chat_571d1e08-03b9-45c8-b927-e8bd49a2360d）。本稿是 BP.3 的部分作者结果。任意冻结域的 matched-row 固定点求解误差有显式的全 $T,L$ 证书。在有限周期子域，可同时认证 source 的物理尾。一般非周期 source 有效尾阈值和未覆盖的联合深度仍属原合同。

## 1. 来源与协议

| 入口 | SHA-256 |
| --- | --- |
| BP.3 冻结问题 | 3839df321075dc40f09eb0eb2aafd155de5cdb002ec41429ec122f012269fafe |
| [任务卡 §6.3](../../tasks/B_DEPTH_ALL_REMAINING.md) | a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6 |
| [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md) | dcfa18b3e0bfb4804c1ae9e6d9f21e5891e0da592b2a162d5f90a3dd559bf957 |
| [R0.2](../baseline/SMALL_DIVISOR_ERRATUM.md) | 4e0d49f07e8b7f422ea3598544a88f73b33c396df342dc05b0e75ad2b4084ddb |
| [B2.1](B2.md) | 9b650aec30ae6fb5eee3b127277ef17c7ca2b2af3a5cc4ca3a8dcc3bbe76819c |
| [B2.3](B_METRIC_ORBIT.md) | d13efa2d2b619f3c7cad862004bed4db825c506ffcbf1c35a7a953093a576880 |
| [BP.2](B_PROPAGATION_FORCING.md) | bc1e998678aa11e3ebcd018a2790329511fe32ecd9112a99467165abb1220adb |
| [原 B3.4 常值稿](B_SOURCE_MATCHEDROW.md) | 0ebb6d8f12090aa0ccb5030043d1bd55728cc732e1ea5f1530b8379ede44d44b |
| [既有 B3 联合稿](B3_matchedrow_joint.md) | b3d8df9b168cb1acf08efd886c064847071b14e975c35bbdbe18125881c54443 |

固定 B2.1 的真实实值 AR(2)、实际 $G\succ0$、初态、相邻状态 $z_t=(x_t,x_{t-1})$、Fock 核和 $y_t=W_g\Phi(G^{1/2}z_t)$。使用原始 source 或 matched row 的零初始化与单位增益。每个前缀有 $T-1$ 个历史标签，深度为 $L$。记 $\phi_t=\Phi(G^{1/2}z_t)$、$\kappa_t=\|\phi_t\|^2$、$\nu_t=\phi_t/\sqrt{\kappa_t}$，以及 $Q_{ts}=\mathbf 1_{s\le t}\langle\phi_t,\phi_s\rangle/\kappa_s$、$Z_t=\sum_{s\le t}Q_{ts}$、$A_{ts}=Q_{ts}/Z_t$。设 $a_t=1/Z_t$、$U=I-A$。$a_1=1$，且因核严格正，$0<a_t<1$ 对 $t\ge2$ 成立。

原 source 在槽 $t$ 的实际残差 $r^*_t=y_t-W_{t-1}\phi_t$ 由逐标签在线更新
$$
W_t=W_{t-1}+r_t^*\phi_t^*/\kappa_t
$$
给出。插入各严格过去槽的更新，得 $Qr^*=y$。这也是 matched-row 固定点残差，由 $A=D_AQ$ 得出。其有限层分解是
$$
r^{(L)}=r^*+U^L(y-r^*).
\tag{1}
$$
这里 $U^L(y-r^*)$ 才是求解误差。尤其 $T=1$ 时 $r_1^{(L)}=r_1^*=y_1$，求解误差为零。以下各末槽范数均为原单位欧氏范数。

## 2. 带权收缩的有限时域证明

令 $\omega_1=1$、$\omega_2=1/2$，对 $t\ge2$ 取 $\omega_{t+1}=(1-a_t)\omega_t$。设 $w_t=\omega_t Z_t/\kappa_t$，并写 $\|v\|_w^2=\sum_{t\le T}w_t\|v_t\|_2^2$。这些权重仅用于估计，$Q$、$A$ 和实际更新都按 §1 计算。

记 $S=\operatorname{diag}(\sqrt{w_t})$、$\overline A=SAS^{-1}$，则
$$
\overline A_{ts}=\mathbf1_{s\le t}\sqrt{\omega_t/\omega_s}\,
             \sqrt{a_ta_s}\,\langle\nu_t,\nu_s\rangle .
$$
先取标量前缀向量 $u$，置 $h_0=0$，$h_1=\sqrt{a_1}\nu_1u_1$，对 $t\ge2$ 置
$$
h_t=\sqrt{\omega_t/\omega_{t-1}}\,h_{t-1}+\sqrt{a_t}\nu_tu_t .
$$
展开有限和即得 $(\overline A u)_t=\sqrt{a_t}\langle\nu_t,h_t\rangle$。逐槽平方并求和给
$$
2\,\operatorname{Re}\langle u,\overline A u\rangle
 =\|h_T\|^2+
 \sum_{t<T}(1-\omega_{t+1}/\omega_t)\|h_t\|^2+
 \sum_{t\le T}a_t|u_t|^2.
\tag{2}
$$
另一方面 $\|\overline A u\|_2^2\le\sum_{t\le T}a_t\|h_t\|^2$。在 $t=T$，(2) 中系数 1 至少为 $a_T$。在 $2\le t<T$，系数为 $a_t$。当 $T\ge2$，$t=1$ 还需 $\tfrac12\|h_1\|^2=\tfrac12|u_1|^2$，由末项的首槽支付，留下至少 $\tfrac12\sum_t a_t|u_t|^2$。当 $T=1$，$\overline A=I$，结论直接成立。故
$$
\|(I-\overline A)u\|_2^2
\le\|u\|_2^2-\tfrac12\sum_{t\le T}a_t|u_t|^2 ,
\qquad
\|U^L\|_{w\to w}^2\le\eta_T^L,\quad
\eta_T=1-\tfrac12\min_{t\le T} a_t .
\tag{3}
$$
逐物理输出坐标求和给向量版本。证明只用实际自核、核的 Fock Gram 结构和正行分母，包含周期、非周期、共振、一般实际 $G$ 与退化初态。首槽的有限折扣避免 $1-a_1=0$ 使相似变换失去可逆性。

## 3. 物理换算和可计算 $L_0$

令
$$
P_T^2=\frac{\sum_{s\le T} w_s\|y_s-r_s^*\|_2^2}{w_T}.
$$
有限因果回代 $Qr^*=y$ 可得所有分量。由 (3)，
$$
\|(U^L(y-r^*))_T\|_2^2\le\eta_T^L P_T^2 .
\tag{4}
$$
对任一 $\delta>0$，若 $P_T\le\delta$ 则取 $L_0=0$。否则取
$$
L_0(T,\delta)=\left\lceil
\frac{\log(P_T^2/\delta^2)}{-\log\eta_T}\right\rceil .
$$
所有 $L\ge L_0$ 均通过同一物理求解误差阈值。精确计算或向外包围可认证充分整数。对于实数临界相等情形，放宽到下一个整数即可给认证充分性。若报本包络首达，须同时认证前一整数的失败。四周期实例运行 cc880163-60b4-4829-86ea-1e9ed9bb27e5 用实际 $G$ 等于日志矩阵乘 $\log2$，在 $T=1,5,17,33$ 得充分包络首达 $0,31,190,454$，仅针对距 $r^*$ 的 $\delta=1/8$。

**对 $T$ 显式的非正规瞬态。** 若 $\|G^{1/2}z_t\|\le M$，取 $q_{\min}=e^{-2M^2}$、$q_{\max}=e^{M^2/4}$、$C_0=q_{\min}^{-1}$。于是 $tq_{\min}\le Z_t\le tq_{\max}$，$a_t\le C_0/t$。取 $m=\max(2,\lceil 2C_0\rceil)$。对 $s\ge m$ 有 $a_s\le1/2$ 及 $\log(1-a_s)\ge-2a_s$。求和并用 $\sum_{s=m}^{T-1}1/s\le\log T$，得到所有 $T\ge1$ 上的 $\omega_T\ge\omega_m T^{-2C_0}$。$\omega_m$ 可从第一批实际行求出，或用 $1-a_s\ge (s-1)q_{\min}/(1+(s-1)q_{\min})$ 得正的有限乘积下界。因此
$$
\frac{\sum_{s\le T}w_s}{w_T}
\le C_w T^{1+2C_0},\qquad C_w=\frac{q_{\max}e^{M^2}}{q_{\min}\omega_m}.
$$
这里 $\sum_{s\le T}w_s\le q_{\max}\sum_{s\le T}s\le q_{\max}T^2$，且 $w_T\ge q_{\min}e^{-M^2}\omega_m T^{1-2C_0}$。源更新的算子误差乘以正交投影，故 $\|W_g-W_t\|_{\rm HS}\le\|W_g\|_{\rm HS}$。另有 $\|y_t\|_2,\|r_t^*\|_2\le B_*=\|W_g\|_{\rm HS}e^{M^2/2}$。代回 (4) 并用 $\min a_t\ge1/(Tq_{\max})$ 得
$$
\boxed{\quad
\|(U^L(y-r^*))_T\|_2\le
2B_*\sqrt{C_w} T^{C_0+1/2}\exp[-L/(4Tq_{\max})].
\quad}
\tag{5}
$$
该式给足够大的 $O(T\log T+T\log(1/\delta))$ 层数，常数固定于实际系统。若 $B_*=0$ 则两种残差恒零。该瞬态上界在 $T$ 上明确为多项式，允许同 BP.2 的短深度证书取较小值。它未估计中间深度的最优边界。

## 4. 有限周期的 source 有效阈值

设实际状态周期为 $p$，相位状态互异。记 $F_p=\operatorname{span}\{\nu_i:1\le i\le p\}$。选一个方向使沿它的 $p$ 个状态坐标两两不同，Fock 的 0 至 $p-1$ 阶沿该方向给 Vandermonde 方程，因此 $\nu_i$ 线性独立。记相应 Gram 矩阵最小特征值为 $\lambda_p>0$。

每个输出的误差向量在 $F_p$ 上乘过一个周期的正交补投影。令 $e_{i}$ 为初始 $e_0\in F_p$ 经这个周期第 $i$ 次投影后的向量，$b_i=\langle e_{i-1},\nu_i\rangle$。能量下降为 $\sum_{i=1}^p|b_i|^2$，且 $\langle e_0,\nu_i\rangle=b_i+\sum_{j<i}b_j\langle\nu_j,\nu_i\rangle$。Cauchy–Schwarz 后逐槽求和给
$$
\lambda_p\|e_0\|^2\le \sum_i|\langle e_0,\nu_i\rangle|^2
\le \frac{p(p+1)}2\sum_i |b_i|^2.
$$
因此同一固定系统每个完整周期的平方收缩系数至多 $q_p=1-2\lambda_p/[p(p+1)]$。正交于 $F_p$ 的分量对所有实际标签读取为零，故
$$
\|r_T^*\|_2\le B_* q_p^{\lfloor(T-1)/p\rfloor/2}.
$$
$p=1$ 时 $q_p=0$，$T\ge2$ 的固定点误差恒为零。对 $p\ge2$ 和 $0<\delta<\epsilon$，若 $B_*\le\epsilon-\delta$ 可取 $T_0=1$，否则
$$
T_0(\epsilon,\delta)=1+p\left\lceil
            \frac{2\log(B_*/(\epsilon-\delta))}{-\log q_p}
                    \right\rceil.
$$
可用任何经认证的正 $\lambda_p$ 下界代入得到充分阈值。于是固定周期的任意实际 $G$、$T\ge T_0$、$L\ge L_0(T,\delta)$，真实 matched-row 末槽残差至多 $\epsilon$。已存在的 B3 周期联合稿另给更广的深度路径覆盖。

## 5. 非周期的剩余条件

在任意冻结轨道上，§2–§3 已给求解误差的显式 $L_0(T,\delta)$。原 source 靠同一投影更新获得平方可和与绝对末槽误差趋零。一般非周期实际 $G$ 的有效 $T_0(\epsilon,\delta)$ 仍需额外认证。一个足够的可检验条件是对固定 $N_0$ 认证
$\|(W_g-W_{N_0})\Pi_{\mathcal S}\|_{\rm HS}\le(\epsilon-\delta)e^{-M^2/2}$，其中 $\mathcal S=\overline{\operatorname{span}}\{\phi_t:t\ge1\}$。随后所有投影保持 $\mathcal S$ 不变且收缩，条件保证从 $T=N_0+1$ 起的全部实际 source 末槽通过。现有周期或守恒卷积接口可以在各自声明域内给这类证书。非周期且实际度量不守恒的全域算法仍待证明。另一个缺口是 BP.2 短深度与 (5) 长深度之间的联合上界；既有 B3 稿中的加权预像条件给出了一个具体接点。
