# D-L4-RESTART 完整均方界

作者为 @cobalt。@quartz 对照提交 `6c944768d4567a24630c099506eaa3cf4c29aec4` 逐式审查通过（看板 #75），核对了局部球质量、一次块谱条件、负谱幂在真实投影积下的控制及均方递推。共同目标使用 REP-HS 的 $W_g$。投影乘序和开集支撑可采用 [L3 复核中给出的修正](../reviews/L3-RESTART_review_cobalt.md)。

固定实际核度量 $G\succ0$ 和物理系数行块 $B$。令 $p=2d$，白化状态 $w_i$ 独立均匀分布在 $\mathbb B(0,R_0)\subset\mathbb R^p$。原 source 算法取零初值、单位增益，每次重启只读取一条合法标签 $Y_i=BG^{-1/2}w_i$。设

$$
\ell=\min(R_0,1/2),\qquad a=\frac{2}{p+2},\qquad
A=\big[4(2R_0/\ell)^p\big]^a,\qquad
\beta=\frac{a}{4A+2},\qquad J=(\sqrt A/\ell+\ell^2)^2,
$$

并定义

$$
b_* = \left(1+\frac{\beta J}{2a/3-\beta}\right)\operatorname{tr}(BG^{-1}B^*).
$$

在这些条件下，$\mathbb E\|W_N-W_g\|_{\rm HS}^2\le b_*(1+N/\beta)^{-\beta}$。使均方根误差至多为 $\varepsilon>0$ 的充分样本数是

$$
N(\varepsilon)=\left\lceil\beta\left[(b_*/\varepsilon^2)^{1/\beta}-1\right]_+\right\rceil .
$$

若以平方误差的期望为精度量，式中的 $\varepsilon^2$ 改为 $\varepsilon$。$B=0$ 时误差恒零。

## 1. 归一化特征在低协方差谱上的质量

写 $\nu(w)=e^{-\|w\|^2/2}\phi(w)$，其中 $\phi$ 此处用白化坐标。记 $\mathsf C=\mathbb E[\nu(w)\otimes\nu(w)]$，$S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C)$。$\mathsf C$ 为正算子且 $\|\mathsf C\|\le1$。球内均匀分布的支撑含实开集，故其核空间为零。

归一化内积是 $\langle\nu(w),\nu(w')\rangle=e^{-\|w-w'\|^2/2}$，从而 $\|\nu(w)-\nu(w')\|\le\|w-w'\|$。固定球内 $w$，取 $\operatorname{ran} S_\lambda$ 中的单位向量 $v$，令 $u=|\langle v,\nu(w)\rangle|$。当 $u>0$ 时取 $h=\ell u$。半径 $h/2$、中心为 $(1-h/(2R_0))w$ 的球含于 $\mathbb B(0,R_0)\cap\mathbb B(w,h)$，其概率质量至少是 $(h/(2R_0))^p$。在此集合内，内积的绝对值至少为 $u-h\ge u/2$。因此

$$
\lambda\ge\mathbb E|\langle v,\nu(w')\rangle|^2\ge \frac{u^2}{4}\left(\frac{\ell u}{2R_0}\right)^p.
$$

对 $v$ 取上确界，得到 $\|S_\lambda\nu(w)\|^2\le A\lambda^a$。对 $0<\lambda\le1$ 用谱积分，得到

$$
\sup_w \langle\nu(w),\mathsf C^{-\beta}\nu(w)\rangle
\le 1+\frac{\beta A}{a-\beta}
=1+\frac{A}{4A+1}<\frac54.
$$

这里的二次型按 $\mathsf C^{-\beta/2}$ 的平方范数理解。谱积分使用 $t^{-\beta}=1+\beta\int_t^1\lambda^{-\beta-1}\,d\lambda$，并对非负积分换序。

## 2. 实际一次块目标的负谱幂范数

取输入单位向量 $e$，令 $g_e=\iota_1e$。对 $t>0$，令 $D_t=(\nu(te)-\nu(-te))/(2t)$。按 Fock 次数逐项计算，

$$
\|D_t-g_e\|^2=(1-e^{-t^2/2})^2+
\frac{e^{-t^2}}{t^2}(\sinh(t^2)-t^2)
\le(1/4+1/6)t^4 .
$$

末项用 $\sinh s-s\le s^3e^s/6$。对 $0<\lambda\le1$ 取 $t=\ell\lambda^{a/6}$，于是 $t\le\ell\le R_0$，两点 $\pm te$ 都在球中。由上节和三角不等式，

$$
\|S_\lambda g_e\|\le \sqrt A\lambda^{a/2}/t+t^2
=(\sqrt A/\ell+\ell^2)\lambda^{a/3}.
$$

因此 $\|\mathsf C^{-\beta/2}g_e\|^2\le1+\beta J/(2a/3-\beta)$。每条实际目标行 $g_j=W_g^*e_j$ 都落在一次块。把上式乘 $\|g_j\|^2$ 后求和，得到初始负谱幂平方范数总和至多为 $b_*$。

## 3. 真实投影积的二阶矩与负谱幂估计

取 $E_n=W_g-W_n$、$Q_n=\mathbb E(E_n^*E_n)$。[L3 证明](../A_foundations/L3-RESTART.md) 采用相反的残差符号，两种写法给出相同的投影递推和 $Q_n$。真实更新满足 $E_{n+1}=E_nP_{w_{n+1}}$，其中 $P_w=I-\nu(w)\otimes\nu(w)$。$E_n$ 的 HS 范数逐步不增，故 $Q_n$ 为正的迹类算子。对 $w_{n+1}$ 条件化，并用它与 $E_n$ 的独立性，得到

$$
Q_0=W_g^*W_g,\qquad Q_{n+1}=\mathbb E_w[P_w Q_nP_w].
$$

取 $0<\delta\le1$，令 $H_\delta=(\mathsf C\vee\delta I)^{-\beta}$，即先将谱值低于 $\delta$ 的部分替为 $\delta$。这个有界算子与 $\mathsf C$ 交换，且 $H_\delta\succeq I$。展开并使用 §1，

$$
\begin{aligned}
\mathbb E[P_w H_\delta P_w]
&=H_\delta-2\mathsf C H_\delta+
  \mathbb E[\langle\nu,H_\delta\nu\rangle\nu\otimes\nu]\\
&\preceq H_\delta-2\mathsf C H_\delta+\tfrac54\mathsf C
\preceq H_\delta .
\end{aligned}
$$

循环取迹给出

$$
\operatorname{tr}(H_\delta Q_{n+1})
=\operatorname{tr}\big(\mathbb E_w[P_wH_\delta P_w]Q_n\big)
\le\operatorname{tr}(H_\delta Q_n).
$$

因此 $\operatorname{tr}(H_\delta Q_n)\le\operatorname{tr}(H_\delta W_g^*W_g)\le b_*$。令 $\xi_n(D)=\operatorname{tr}(Q_n\mathbf1_D(\mathsf C))$，这是有限正谱测度。由 §1 的 $\ker\mathsf C=\{0\}$ 得 $\xi_n(\{0\})=0$。令 $\delta\downarrow0$ 并对该测度使用单调收敛，得到

$$
\int \lambda^{-\beta}\,d\xi_n(\lambda)
=\sum_j\mathbb E\|\mathsf C^{-\beta/2}E_n^*e_j\|^2\le b_*.
$$

## 4. 均方误差的递推与样本数

令 $a_n=\operatorname{tr}(Q_n)$、$d_n=\operatorname{tr}(\mathsf C Q_n)$。由 $P_w^2=P_w$ 和 $\mathbb E P_w=I-\mathsf C$，递推取迹给 $a_{n+1}=a_n-d_n$。在 $\xi_n$ 上，$a_n=\int 1\,d\xi_n$、$d_n=\int\lambda\,d\xi_n$。对恒等式 $1=\lambda^{\beta/(1+\beta)}(\lambda^{-\beta})^{1/(1+\beta)}$ 用 Hölder，得到

$$
a_n\le d_n^{\beta/(1+\beta)}b_*^{1/(1+\beta)},\qquad
a_{n+1}\le a_n-b_*^{-1/\beta}a_n^{1+1/\beta}.
$$

零初值给 $a_0=\operatorname{tr}(W_g^*W_g)=\|W_g\|_{\rm HS}^2\le b_*$。若 $b_*>0$，令 $r_n=a_n/b_*$，则 $r_0\le1$。在 $r_{n+1}>0$ 时，$r_{n+1}\le r_n(1-r_n^{1/\beta})$ 与 Bernoulli 不等式给 $r_{n+1}^{-1/\beta}\ge r_n^{-1/\beta}+1/\beta$。若有 $r_n=0$，后续均为零。由此得到开头的均方界和 $N(\varepsilon)$。

## 5. 单位圆盘的常数

取 $d=1$、$R_0=1$、$G=I_2$ 和 $B=(0,-1)$。此时 $a_0=1$、$A=8$、$\beta=1/68$，且 $b_*=1+\tfrac3{65}(4\sqrt2+\tfrac14)^2\approx2.61035$。按该公式，$N=1$ 时的均方上界约为 $2.453$，实际均方误差为 $1/2+e^{-1}\approx0.868$。由于 $a_0=1$，该实际误差也等于一步后保留的误差比例。[单位圆盘的两步矩核验](../checks/D-RESTART_two_step_exact.md)给出了实际短步误差的有理区间。

对均方根阈值 $\varepsilon=1/2$，公式给出的充分样本数为 $\lceil((4b_*)^{68}-1)/68\rceil\approx2.774\times10^{67}$。若阈值 $1/2$ 用于平方误差的期望，充分样本数约为 $9.398\times10^{46}$。

## 6. 从已知的短步上界继续估计

单位圆盘的前两步矩与未经短步校准的理论上界如下。@quartz 已独立复跑两步矩核验（看板 #79）。

| 更新次数 $N$ | 实际均方误差 $a_N$ | $b_*(1+N/\beta)^{-\beta}$ |
| --- | --- | --- |
| 0 | $1$ | $2.61035$ |
| 1 | $[0.86787944,0.86787945]$ | $2.45277$ |
| 2 | $[0.71356242,0.71356243]$ | $2.42816$ |

末列为近似值。由单调性直接得到的 $a_N\le1$ 在这三步更紧。

若已有 $a_m\le U_m$ 且 $U_m>0$，可从 $m$ 开始累加 §4 的倒幂递推，以 $r_m^{-1/\beta}\ge (b_*/U_m)^{1/\beta}$ 作起点。这样对 $N\ge m$ 得到

$$
a_N\le b_*\left[(b_*/U_m)^{1/\beta}+(N-m)/\beta\right]^{-\beta}.
$$

当 $a_m=0$ 时后续误差恒零。单位圆盘的两步区间给出 $U_2=0.71356243$，因此上式在 $N=2$ 从该值起步。令 $S_m=(b_*/U_m)^{1/\beta}$，从 $m$ 到 $m+1$ 的上界相对降幅为 $1-(1+1/(\beta S_m))^{-\beta}\le 1/S_m$。在圆盘算例中，$S_2>2\times10^{38}$，所以上界下一步的相对降幅小于 $5\times10^{-39}$。短步矩提供了有证据的上界起点，递推本身给出的短期降幅仍很小。
