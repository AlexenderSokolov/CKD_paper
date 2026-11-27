# T1-B — 完整证明

> **T1REV 勘误已并入**：L-4 等式情形（$\nu_1^\perp$）、命题 6.1 的"当且仅当"降为 `conditional`。见 `ERRATA.md`。

> 对应 `statement.md` 的 T1B-1 … T1B-9。全部从 (S1)–(S8) 出发独立推导。
> 记号同 `statement.md` §1。凡引用经典结果处均显式标注"经典"，
> 其余每一步给出依据。数值只作一致性检查，**不**充当证明。

---

## 0. 预备引理

### L-0（$\mathcal H$ 的元素是整函数）

对 $v=\bigoplus_m v_m\in\mathcal H$ 定义 $f_v(p)=\langle v,\phi(p)\rangle=\sum_{m\ge0}\frac{\langle v_m,(Rp)^{\otimes m}\rangle}{\sqrt{m!}}$。则
$$
|f_v(p)|\ \le\ \|v\|\,e^{\|Rp\|^2/2}\qquad(\forall p\in\mathbb R^{2d}),
$$
故 $f_v$ 是 $\mathbb R^{2d}$（甚至 $\mathbb C^{2d}$）上的整函数，且 $v\mapsto f_v$ 为单射。

*证明.* 由 Cauchy–Schwarz，
$\sum_m|\langle v_m,(Rp)^{\otimes m}\rangle|/\sqrt{m!}\le\bigl(\sum_m\|v_m\|^2\bigr)^{1/2}\bigl(\sum_m\|Rp\|^{2m}/m!\bigr)^{1/2}=\|v\|e^{\|Rp\|^2/2}$。
右端在紧集上有界，故级数在紧集上一致收敛；每一项是 $m$ 次齐次多项式，故和是整函数。
若 $f_v=0$，则各齐次分量（作为多项式）为零，故 $v_m=0$。$\square$

**推论.** $\langle\phi(p),\phi(q)\rangle=\sum_m(p^\top Gq)^m/m!=e^{p^\top Gq}$；特别地 $\kappa_t=e^{p_t^\top Gp_t}$。

### L-1（误差递推与算子恒等式）

在 (S5) 下，$E_t=E_{t-1}P_t$ 且 $W_t=W_g(I-Q_t)$ 对一切 $t\ge0$ 成立。

*证明.* 归纳。$t=0$：$E_0=W_g=W_gQ_0$（$Q_0=I$），$W_0=0=W_g(I-Q_0)$。
设成立。由 $r_t=E_{t-1}\phi_t$ 与 $\phi_t\phi_t^*/\kappa_t=\nu_t\nu_t^*$，
$$
E_t=E_{t-1}-\frac{r_t}{\kappa_t}\phi_t^*
=E_{t-1}-\frac{E_{t-1}\phi_t}{\kappa_t}\phi_t^*
=E_{t-1}\Bigl(I-\frac{\phi_t\phi_t^*}{\kappa_t}\Bigr)=E_{t-1}P_t .
$$
又 $W_t=W_g-E_t=W_g(I-Q_t)$。$\square$

### L-2（预算恒等式）

$$
\|E_t\|_{\HS}^2-\|E_{t-1}\|_{\HS}^2=-\frac{\|r_t\|^2}{\kappa_t}.
$$

*证明.* 由 L-1，$E_t=E_{t-1}-E_{t-1}\nu_t\nu_t^*$，故
$$
\|E_t\|^2=\|E_{t-1}\|^2-2\|E_{t-1}\nu_t\|^2+\|E_{t-1}\nu_t\nu_t^*\|^2=\|E_{t-1}\|^2-\|E_{t-1}\nu_t\|^2,
$$
末步用 $E_{t-1}\nu_t\nu_t^*$ 是秩一算子、范数 $=\|E_{t-1}\nu_t\|$。又
$\|E_{t-1}\nu_t\|^2=\|E_{t-1}\phi_t\|^2/\kappa_t=\|r_t\|^2/\kappa_t$。$\square$

---

## 1. T1B-2：预算恒等式（无条件）

**命题 1.1.** 对一切 $N$，
$$
\|W_g-W_N\|_{\HS}^2=\|W_g\|_{\HS}^2-\sum_{t=1}^N\frac{\|r_t\|^2}{\kappa_t},
\qquad
\Delta=\|W_g\|_{\HS}^2-\sum_{t\ge1}\frac{\|r_t\|^2}{\kappa_t}\in[0,\|W_g\|^2],
$$
且 $\Delta=0\iff W_N\to W_g$（$\HS$）。

*证明.* 由 L-1，$W_g-W_N=E_N$，故 $\|W_g-W_N\|^2=\|E_N\|^2$；对 L-2 求和并用 $E_0=W_g$ 得第一式。
右端单调不增且 $\ge0$，故 $\Delta$ 存在且等于 $\lim_N\|E_N\|^2$。$\Delta=0\iff\|E_N\|\to0\iff W_N\to W_g$。$\square$

**推论 1.2.** $\|r_t\|^2/\kappa_t\to0$。若 $\kappa_{\max}:=\sup_t\kappa_t<\infty$，则 $r_t\to0$ 且
$\sum_t\|r_t\|^2\le\kappa_{\max}\|W_g\|^2$。

*证明.* 收敛级数的通项趋于 $0$；其余直接。$\square$

**注 1.3.** 命题 1.1 不需要周期、不需要 $V$ 有限维、不需要 $W_g$ 的特殊结构；只需 $y_t=W_g\phi_t$（目标由 $W_g$ 精确实现）与 $W_0=0$。

---

## 2. T1B-1：维数、秩与非单射

**命题 2.1.** 设 $Q\in O(d)$，$A_1=\tau(Q-I_d)$，$A_2=Q$，$B_Q=[A_1\ A_2]$，$R=G_\tau^{1/2}\succ0$。则

1. $\operatorname{rank}B_Q=d$，$\ker B_Q$ 的维数为 $2d-d=d$；
2. $W_g=B_QR^{-1}\pi_1:\mathcal H\to\mathbb R^d$ 是秩 $d$ 的 Hilbert–Schmidt 算子，$\ker W_g$ 为 $\infty$ 维；
3. $W_g|_{H_1}=B_QR^{-1}:\mathbb R^{2d}\to\mathbb R^d$ **不是单射**，$\ker(W_g|_{H_1})=R\ker B_Q$，维数 $d$；
4. $W_g^*z=\iota_1R^{-1}B_Q^\top z$，$\operatorname{ran}(W_g^*)=R^{-1}B_Q^\top\mathbb R^d\subseteq H_1$，维数 $d$；
5. $\|W_g\|_{\HS}^2=\|B_QR^{-1}\|_F^2=\operatorname{tr}(R^{-1}B_Q^\top B_QR^{-1})=\operatorname{tr}M$。

*证明.* (1) $B_Q$ 的后 $d$ 列为 $Q$，$Q$ 可逆，故行满秩，$\operatorname{rank}=d$，秩–零化度给出 $\dim\ker=d$。
(2) $\mathcal H$ 到 $H_1$ 的投影 $\pi_1$ 秩 $2d$，$R^{-1}$ 为同构，故 $\operatorname{rank}W_g=\operatorname{rank}B_Q=d$；有限秩算子自动 HS；
$\ker W_g\supseteq\ker\pi_1=\bigoplus_{m\ne1}(\mathbb R^{2d})^{\otimes m}$ 为 $\infty$ 维。
(3) 若 $B_QR^{-1}$ 单射，则 $2d=\dim\mathbb R^{2d}\le\dim\mathbb R^d=d$，即 $d=0$，与 $d\ge1$ 矛盾。
具体地 $W_g(Rx)=B_Qx$，故 $\ker(W_g|_{H_1})=R\ker B_Q$，维数 $d$。
(4) 对 $x\in\mathcal H,z\in\mathbb R^d$：$\langle W_gx,z\rangle=\langle B_QR^{-1}x_1,z\rangle=\langle x_1,R^{-1}B_Q^\top z\rangle=\langle x,\iota_1R^{-1}B_Q^\top z\rangle$，由伴随唯一性得 $W_g^*z=\iota_1R^{-1}B_Q^\top z$。
(5) $\|W_g\|_{\HS}^2=\|B_QR^{-1}\pi_1\|_{\HS}^2=\|B_QR^{-1}\|_F^2$（$\pi_1$ 在 $H_1$ 上为恒等、在 $H_1^\perp$ 上为零）。$\square$

**推论 2.2（禁止的论证）.** 由 $\operatorname{rank}W_g=d$ 推"$W_g$ 单射"等价于断言 $\mathbb R^{2d}\to\mathbb R^d$ 的单射性，仅在 $d=0$ 成立。
R02 `proof.md:502` 的"$B_Q$ 满秩 $\Rightarrow \tilde B^\top\tilde B\succ0$"是同一错误的矩阵形式：
$\tilde B^\top\tilde B$ 是 $2d\times2d$ 半正定矩阵，秩 $d$，**永远奇异**（CE-01 用精确有理数核验）。
由 (3)，"$I-P_V$ 在 degree-one 块上为零"与"$\Delta=0$"之间**没有**等号；
正确的桥是 $\operatorname{ran}(W_g^*)\subseteq V$（§4）。

---

## 3. T1B-3：周期投影极限与缺口公式

本节固定假设 (P)：$p_{t+P}=p_t$（$\forall t\ge1$），$P$ 最小。

### L-3（$V$ 有限维且 $\dim V=P$）

$P$ 个特征 $\phi_1,\dots,\phi_P$ 两两相异且线性无关，故 $V=\operatorname{span}\{\phi_1,\dots,\phi_P\}$，$\dim V=P$。

*证明.* $\phi(p)=\phi(q)\Rightarrow K(p,\cdot)=K(q,\cdot)\Rightarrow e^{p^\top G\cdot}=e^{q^\top G\cdot}\Rightarrow Gp=Gq\Rightarrow p=q$，故相异。
线性无关性：设 $\sum_ic_i\phi(p^{(i)})=0$。则对一切 $q$，$0=\sum_ic_ie^{p^{(i)\top}Gq}=\sum_ic_ie^{\langle Gp^{(i)},q\rangle}$。
取 $u\in\mathbb R^{2d}$ 使 $\lambda_i:=\langle Gp^{(i)},u\rangle$ 两两相异（$Gp^{(i)}$ 互异，故 $\{u:\langle G(p^{(i)}-p^{(j)}),u\rangle=0\}$ 是有限个真超平面，其并的补集非空）。
令 $s\in\mathbb R$、$q=su$，得 $\sum_ic_ie^{\lambda_is}\equiv0$。互异指数的指数函数线性无关（Vandermonde，见 L-5），故 $c_i=0$。$\square$

### L-4（一个周期是严格压缩）

每个 $P_t=I-\nu_t\nu_t^*$ 保持 $V$ 与 $V^\perp$（因 $\nu_t\in V$）。令 $R_0=P_1P_2\cdots P_P$。则
$$
R_0= (R_0|_V)\oplus I_{V^\perp},\qquad \rho:=\|R_0|_V\|<1 .
$$

*证明.* 因 $V$ 有限维，$\|R_0|_V\|$ 在单位球上取到。令 $S:=R_0^*=P_P\cdots P_1$；由于 $V$ 在每个 $P_t$（从而在 $R_0,S$）下不变，有 $(R_0|_V)^*=S|_V$，故 $\|S|_V\|=\|R_0|_V\|$。
反设 $\|Sv\|=\|v\|=1$（$v\in V$）。令 $z_0=v$，$z_k=P_kz_{k-1}$（$1\le k\le P$）。每个 $P_k$ 是压缩，故 $1=\|z_P\|\le\cdots\le\|z_0\|=1$，全部取等。
由 $\|z_1\|=\|P_1z_0\|=\|z_0\|$ 得 $z_0\in\ker(I-P_1)=\nu_1^{\perp}$，即 $z_0\perp\nu_1$。
（**T1REV C-01**：原文误写 $\ker(I-P_1)=\operatorname{span}\{\nu_1\}$；后者实为 $\ker P_1$。
等号 $\|P_1z_0\|=\|z_0\|$ 的正确含义是 $z_0\perp\nu_1$。）
于是 $z_1=P_1z_0=z_0$。归纳得 $z_k=z_0$ 且 $z_0\perp\nu_k$ 对一切 $k=1,\dots,P$；
又 $z_0=v\in V=\operatorname{span}\{\nu_k\}$，故 $z_0\in V\cap V^\perp=\{0\}$，与 $\|z_0\|=1$ 矛盾。$\square$

*这与 Haller–Szwarc 2005 p.124 的经典论证逐字同构：$P_0x=x$ 推出 $x\perp e_0$，逐个下去 $x\perp V$，故 $x=0$。*

### 定理 3.1（范数收敛与速率）

对 $N=kP+r$（$0\le r<P$），
$$
Q_N=R_0^{\,k}Q_r,\qquad
\bigl\|Q_N-P_{V^\perp}\bigr\|\ \le\ \rho^{\,k}=\rho^{\lfloor N/P\rfloor}.
$$

*证明.* 由周期性 $\phi_{jP+s}=\phi_s$ 得 $P_{jP+s}=P_s$，故
$Q_{kP+r}=(P_1\cdots P_P)^k(P_1\cdots P_r)=R_0^kQ_r$。
在 $V^\perp$ 上每个 $P_t=I$，故 $Q_r=I$、$P_{V^\perp}Q_r=P_{V^\perp}$，于是
$$
Q_N-P_{V^\perp}=\bigl(R_0^k-P_{V^\perp}\bigr)Q_r .
$$
由 L-4，$R_0^k-P_{V^\perp}=(R_0|_V)^k\oplus0$，范数 $\le\rho^k$；$Q_r$ 是压缩，故不等式成立。$\square$

### 定理 3.2（极限算子与缺口）

$$
\|W_N-W_gP_V\|_{\HS}\le\|W_g\|_{\HS}\,\rho^{\lfloor N/P\rfloor}\ \longrightarrow 0,
\qquad
\Delta=\|W_g(I-P_V)\|_{\HS}^2 .
$$

*证明.* $W_N=W_g(I-Q_N)$（L-1），$W_gP_V=W_g(I-P_{V^\perp})$，故
$W_N-W_gP_V=W_g(P_{V^\perp}-Q_N)$，HS 范数 $\le\|W_g\|_{\HS}\|P_{V^\perp}-Q_N\|$，用定理 3.1。
于是 $\Delta=\lim\|W_g-W_N\|^2=\|W_g-W_gP_V\|^2=\|W_gP_{V^\perp}\|^2=\|W_g(I-P_V)\|^2$。$\square$

**注 3.3（正交分解）.** $\langle W_gP_V,W_gP_{V^\perp}\rangle_{\HS}=\operatorname{tr}(W_g^*W_gP_{V^\perp}P_V)=0$，故
$\Delta=\|W_g\|^2-\|W_gP_V\|^2\ge0$，这给出定理 3.2 的第二个等式。

**注 3.4（"最终周期"）.** 若只设 $p_{t+P}=p_t$（$t\ge t_0$），则把上文的 $V$ 换成尾部张成
$W=\operatorname{span}\{\phi_t:t\ge t_0\}$，得 $Q_N\to P_{W^\perp}$，$\Delta=\|W_g(I-P_W)\|^2$；
一般 $W\ne V$，故不能用 $P_V$。伴随族中 $C$ 可逆（$C^\top GC=G$、$\det G\ne0$），
$p_t=C^{t-1}p_1$ 使 $p_{t_0-1}=C^{-1}p_{t_0}=C^{-1}p_{t_0+P}=p_{t_0+P-1}$，
逐次回溯得从头周期，故两种表述在族内等价。

---

## 4. T1B-4 / T1B-5：判据、压缩形式与定量缺口

本节沿用定理 3.2 的结论（更一般地，只需 $Q_N\to P_{V^\perp}$ 使 $W_N\to W_gP_V$）。

### 定理 4.1（恢复判据）

$$
\Delta=0\iff W_gP_{V^\perp}=0\iff V^\perp\subseteq\ker W_g\iff \operatorname{ran}(W_g^*)\subseteq V .
$$

*证明.* $\Delta=\|W_gP_{V^\perp}\|^2$。$W_gP_{V^\perp}=0\iff$ 对一切 $x$，$W_g(P_{V^\perp}x)=0\iff\operatorname{ran}P_{V^\perp}=V^\perp\subseteq\ker W_g$。
又 $(\ker W_g)^\perp=\overline{\operatorname{ran}W_g^*}=\operatorname{ran}W_g^*$（有限秩，闭），
取正交补得 $V^\perp\subseteq\ker W_g\iff\operatorname{ran}W_g^*\subseteq V$。$\square$

**注 4.2（充分而非必要）.** $H_1\subseteq V\Rightarrow V^\perp\subseteq H_1^\perp\subseteq\ker W_g\Rightarrow\Delta=0$，方向成立；
但 $\dim H_1=2d$ 而 $\dim\operatorname{ran}W_g^*=d$，正确条件是 $d$ 维的 $\operatorname{ran}(W_g^*)\subseteq V$。
在伴随族中 $V\cap H_1=\{0\}$（§5），故 $H_1\subseteq V$ **恒假**，该充分条件在族内是空前提。

### 命题 4.3（有限维压缩形式）

令 $C_V:=\pi_1P_V\iota_1\in\mathbb R^{2d\times2d}$，$M:=R^{-1}B_Q^\top B_QR^{-1}$。则
$$
\Delta=\operatorname{tr}\!\bigl(M(I_{2d}-C_V)\bigr),\qquad
\Delta=0\iff (I_{2d}-C_V)M=0 .
$$

*证明.* $W_g^*W_g=\pi_1R^{-1}B_Q^\top B_QR^{-1}\pi_1=\pi_1M\pi_1$（视为 $\mathcal H\to\mathcal H$）。
$\Delta=\|W_gP_{V^\perp}\|^2=\operatorname{tr}(P_{V^\perp}W_g^*W_g)=\operatorname{tr}(P_{V^\perp}\iota_1M\pi_1)
=\operatorname{tr}(\pi_1P_{V^\perp}\iota_1M)$（循环迹，各项有限秩）。
而 $\pi_1P_{V^\perp}\iota_1=\pi_1(I-P_V)\iota_1=I_{2d}-C_V$。
$\Delta=0\iff\operatorname{tr}((I-C_V)M)=0$；由 $M\succeq0$、$I-C_V\succeq0$，
$\operatorname{tr}((I-C_V)M)=\operatorname{tr}\bigl((I-C_V)^{1/2}M(I-C_V)^{1/2}\bigr)=0\iff(I-C_V)^{1/2}M^{1/2}=0\iff(I-C_V)M=0$。$\square$

### 命题 4.4（定量缺口）

记 $c:=\|P_V|_{H_1}\|$。则 $c^2=\lambda_{\max}(C_V)$，$I_{2d}-C_V\succeq(1-c^2)I_{2d}$，且
$$
\Delta=\operatorname{tr}\bigl(M(I_{2d}-C_V)\bigr)\ \ge\ (1-c^2)\operatorname{tr}M=(1-c^2)\,\|W_g\|_{\HS}^2 .
$$

*证明.* 对单位 $w\in H_1$，$\langle w,C_Vw\rangle=\langle w,P_Vw\rangle_{\mathcal H}=\|P_Vw\|^2\in[0,1]$，故 $0\preceq C_V\preceq I$；
$H_1$ 有限维使 $\max_{\|w\|=1}\|P_Vw\|$ 取到，故 $c^2=\lambda_{\max}(C_V)$。
于是 $I-C_V\succeq(1-c^2)I$。$M\succeq0$ 给出 $\operatorname{tr}(M(I-C_V))\ge(1-c^2)\operatorname{tr}M$。$\square$

### 引理 4.5（$c<1$ 的等价刻画）

对闭子空间 $V$ 与有限维 $H_1$：$c<1\iff V\cap H_1=\{0\}$。

*证明.* $c=1\iff\exists$ 单位 $w\in H_1$，$\|P_Vw\|=1\iff w\in V\iff V\cap H_1\ne\{0\}$。$\square$

**注 4.6.** 命题 4.4 结合 §5 的 $V\cap H_1=\{0\}$ 给出伴随族的统一正缺口
$\Delta\ge(1-c^2)\|W_g\|^2>0$；$c$ 可由 $C_V$ 的谱直接数值计算（`checks.py` CK-07）。

---

## 5. T1B-6 / T1B-7：$V\cap H_1=\{0\}$

### L-5（有限指数和 ≠ 仿射函数）

设 $a_1,\dots,a_P\in\mathbb R^n$ 两两相异，$c_i\in\mathbb R$，$b\in\mathbb R^n$，$d\in\mathbb R$，且
$$
\sum_{i=1}^P c_i\,e^{\langle a_i,q\rangle}=\langle b,q\rangle+d\qquad(\forall q\in\mathbb R^n).
$$
则

1. $b=0$；
2. 对一切 $a_i\ne0$ 有 $c_i=0$；
3. $\displaystyle d=\sum_{i:\,a_i=0}c_i$。

*证明.* 取 $u\in\mathbb R^n$ 使 $\lambda_i:=\langle a_i,u\rangle$ 两两相异。可行：$\{u:\langle a_i-a_j,u\rangle=0\}_{i<j}$ 是有限个真超平面（$a_i\ne a_j$），其并的补集非空。
令 $g(s):=\sum_ic_ie^{\lambda_is}=s\langle b,u\rangle+d$ 为仿射函数。求二阶导：
$$
\sum_i c_i\lambda_i^2e^{\lambda_is}=0\qquad(\forall s).
$$
函数族 $\{s\mapsto e^{\lambda_is}\}$（$\lambda_i$ 两两相异）线性无关：若 $\sum_i\alpha_ie^{\lambda_is}\equiv0$，
则其 Wronskian 在 $s=0$ 处的矩阵为 $(\lambda_i^{\,j})_{i,j=0}^{P-1}$，是 $\lambda_i$ 互异的 Vandermonde 矩阵，行列式 $\prod_{i<j}(\lambda_j-\lambda_i)\ne0$；
故所有 $\alpha_i=0$。
故 $c_i\lambda_i^2=0$。于是 $c_i=0$（$\lambda_i\ne0$）；至多一个 $i_0$ 满足 $\lambda_{i_0}=0$（即 $a_{i_0}=0$），其 $c_{i_0}$ 未被确定。
此时 $g\equiv c_{i_0}$ 为常数，与 $g(s)=s\langle b,u\rangle+d$ 比较得 $\langle b,u\rangle=0$。
上述结论对补集（非空开集）中每个 $u$ 成立；$u\mapsto\langle b,u\rangle$ 在非空开集上恒为零，故 $b=0$；再比较常数项得 $d=c_{i_0}$。$\square$

**评注.** 结论 3 说明"零指数"系数**不会**被消掉——这正是必须单独处理零点 $p^{(i)}=0$ 的原因。
R03 定理 A3-3 的证明假设 $\lambda_i$ 全部非零，若轨道含零点则不适用；下面的定理 5.1 补上该分支。

### 定理 5.1（有限相异点 $\Rightarrow V\cap H_1=\{0\}$）

设核为 (S1)，$G\succ0$，轨道只取有限个相异点 $p^{(1)},\dots,p^{(P)}$。则 $V\cap H_1=\{0\}$。

*证明.* 设 $v=\sum_ic_i\phi(p^{(i)})\in V\cap H_1$。对任意 $q$，
$$
\langle v,\phi(q)\rangle=\sum_ic_i\,e^{p^{(i)\top}Gq}.
$$
另一方面 $v\in H_1$ 意味着 $v$ 只有 degree-1 分量 $v_1\in\mathbb R^{2d}$，故
$\langle v,\phi(q)\rangle=\langle v_1,Rq\rangle=\langle Rv_1,q\rangle$ 是 $q$ 的**线性**函数（常数项为 $0$）。
对 L-5 取 $a_i=Gp^{(i)}$（因 $G$ 可逆且 $p^{(i)}$ 相异，$a_i$ 相异）、$b=Rv_1$、$d=0$：
得 $b=0$、$a_i\ne0$ 时 $c_i=0$、且 $0=\sum_{a_i=0}c_i$。若某 $p^{(i)}=0$，其 $c_i$ 由最后一式确定为 $0$；
其余 $c_i=0$。故 $v=0$。$\square$

### 定理 5.2（二次曲面判据）

设核为 (S1)，轨道点集 $P=\{p_t\}$ 含于某多项式 $q$（$\deg q\le2$）的零集 $\{q=0\}$，且 $q(0)\ne0$。则 $V\cap H_1=\{0\}$。

*证明.* 设 $0\ne b\in\mathbb R^{2d}$，记 $\ell_b\in H_1$ 为函数 $q\mapsto\langle b,q\rangle$ 对应的元素（其 Riesz 向量为 $G^{-1}b$）。
令 $f(p):=q(p)\langle b,p\rangle$。$f$ 是次数 $\le3$ 的多项式，故 $f\in\mathcal H$，且 $f|_P=0$，即 $f\in V^\perp$。
$f$ 的 degree-1 Taylor 系数为 $\nabla f(0)=\langle b,0\rangle\nabla q(0)+q(0)b=q(0)b$。于是（degree-1 内积 $\langle y,z\rangle_{\mathcal H}=y^\top Gz$）
$$
\langle \ell_b,f\rangle_{\mathcal H}=(G^{-1}b)^\top G\,\nabla f(0)=b^\top\nabla f(0)=q(0)\|b\|^2\ne0 .
$$
若 $\ell_b\in V$，则 $\langle\ell_b,f\rangle=0$（因 $f\in V^\perp$），矛盾。故 $\ell_b\notin V$ 对一切 $b\ne0$，即 $V\cap H_1=\{0\}$。$\square$

### 推论 5.3（伴随族全部轨道）

设 $C^\top GC=G$（$C=\bigl[\begin{smallmatrix}A_1&A_2\\ I_d&0\end{smallmatrix}\bigr]$，$A_2=Q\in O(d)$，$A_1=\tau(Q-I_d)$），$p_t=C^{t-1}p_1$。则

1. $p_t^\top Gp_t\equiv p_1^\top Gp_1=:c$；
2. 若 $p_1\ne0$，取 $q(p)=p^\top Gp-c$（$q(0)=-c\ne0$），得 $V\cap H_1=\{0\}$；
3. 若 $p_1=0$，则 $p_t\equiv0$，$V=\operatorname{span}\{\phi(0)\}=\operatorname{span}\{1\}$，$V\cap H_1=\{0\}$；
4. 因此（不论周期或稠密）$\operatorname{ran}(W_g^*)\not\subseteq V$、$H_1\not\subseteq V$，且在 $Q_N\to P_{V^\perp}$ 成立时
$\Delta\ge(1-c^2)\|W_g\|^2>0$。

*证明.* (1) 由 $(C^k)^\top GC^k=G$ 归纳。(2)(3) 用定理 5.2 与直接计算。(4) 由定理 4.1、命题 4.4、引理 4.5。$\square$

**注 5.4（该结论是核相关的）.** 对线性核 $K(p,q)=p^\top q$，$\phi(p)=p\in H_1$，故 $V\subseteq H_1$，$V\cap H_1=V\ne\{0\}$；
对含一次项的多项式核同样如此。定理 5.1/5.2 用的是指数核"一次函数不能等于有限指数和"这一解析性质，
**不能**移植到一般核。

**注 5.5（$V$ 的三种形态）.** 就本核而言：
(i) 有限相异点（周期）$\Rightarrow\dim V=P$（L-3）；
(ii) 无限点集且存在非零多项式在轨道上为零（如伴随轨道、CE-03 的直线 $p_1=1$）$\Rightarrow V$ 是 $\infty$ 维**真**子空间；
(iii) 无限点集且无任何非零 $\mathcal H$ 函数在轨道上为零 $\Rightarrow V=\mathcal H$，此时 $V\cap H_1=H_1$。
(iii) 需要点集在代数意义下"足够稠密"；伴随轨道由 (ii) 排除。故**不能**由"无限轨道"直接断言 $V=\mathcal H$，
也不能由周期性证明外推 (ii)(iii) 中的任何结论。

---

## 6. T1B-8：边界与失效机制

### 命题 6.1（恒等式等价于乘积收敛）

设 $M=\sum_{k=1}^{d}\sigma_kw_kw_k^\top$ 为 $M$ 在 $H_1$ 上的谱分解（$\sigma_k>0$，$w_k$ 单位、正交）。则
$$
\Delta_N:=\|W_g-W_N\|_{\HS}^2=\sum_{k=1}^d\sigma_k\bigl\|Q_N^*w_k\bigr\|^2,
\qquad
\|W_g(I-P_V)\|_{\HS}^2=\sum_{k=1}^d\sigma_k\bigl\|P_{V^\perp}w_k\bigr\|^2 .
$$
故 $\Delta=\|W_g(I-P_V)\|^2$ **当** $Q_N^*w_k\to P_{V^\perp}w_k\ (k=1,\dots,d)$。
**反向（仅当）为 `conditional`**（T1REV S-06）：两式相等只给出范数收敛与极限范数相等；
要得到向量收敛，还需弱收敛 $Q_N^*w_k\rightharpoonup P_{V^\perp}w_k$。本包未证此步，亦无反例。

*证明.* $W_g-W_N=W_gQ_N$，故 $\|W_gQ_N\|^2=\operatorname{tr}(Q_N^*W_g^*W_gQ_N)=\operatorname{tr}(Q_N^*\iota_1M\pi_1Q_N)=\operatorname{tr}(M\,\pi_1Q_NQ_N^*\iota_1)=\sum_k\sigma_k\|Q_N^*w_k\|^2$（末步用 $\pi_1Q_NQ_N^*\iota_1$ 的二次型）。第二式同法（$Q_N$ 换成 $P_{V^\perp}$，且 $P_{V^\perp}^2=P_{V^\perp}$）。$\square$

**推论 6.2.** 若 $\|Q_N-P_{V^\perp}\|\to0$（周期，定理 3.1），恒等式成立。
若 $Q_N\to P_{V^\perp}$ 仅**强**收敛而 $Q_N^*$ 在 $\{w_k\}$ 上强收敛，恒等式亦成立（等分布旋转属此类）。
若 $Q_N^*w_k\not\to P_{V^\perp}w_k$，恒等式**失效**。

### 反例 CE-03（本文核、非周期轨道；恒等式失效）

取 $G=I_{2}$，$d=1$，$p_t=(1,2^{-t})$，$W_g$ 为 $p_1$ 坐标泛函（$B=(1,0)$，$R=I$）。则

1. $V$ 是 $\mathcal H$ 的 $\infty$ 维**真**子空间；
2. $\|W_g(I-P_V)\|_{\HS}^2=1-e^{-1}=0.6321205588\ldots$；
3. $r_t\to0$（命题 1.1），但实际 $\Delta=0.7071718\ldots$（截断基数值，$M=14,16$ 稳定到 $10^{-10}$）。

*证明.* (1) $f(p)=p_1-1\in\mathcal H$ 在一切 $p_t$ 上为零，故 $f\in V^\perp$ 且 $f\ne0$。
(2) 令 $p_\infty=(1,0)$，$\nu_\infty=\phi(p_\infty)/\sqrt e$。对一切 $t$，
$$
\langle e_1,\phi(p_t)\rangle=(p_t)_1=1,\qquad
\langle \nu_\infty,\phi(p_t)\rangle=\frac{e^{p_\infty^\top p_t}}{\sqrt e}=\frac{e}{\sqrt e}=\sqrt e .
$$
故 $w:=e_1-\frac1{\sqrt e}\nu_\infty$ 满足 $\langle w,\phi(p_t)\rangle=1-\frac1{\sqrt e}\sqrt e=0$，即 $w\in V^\perp$。
又在 $\mathcal H$ 中 $e_1=\frac1{\sqrt e}\nu_\infty+w$，而 $\nu_\infty=\lim_t\phi(p_t)/\sqrt e\in V$（$V$ 闭），故 $P_Ve_1=\frac1{\sqrt e}\nu_\infty$，
$\|P_Ve_1\|^2=1/e$。于是 $\|W_gP_{V^\perp}\|^2=\|W_g\|^2-\|W_gP_V\|^2=1-1/e$。
(3) $r_t\to0$ 由推论 1.2（$\kappa_t\to e$ 有界）；实际 $\Delta$ 见 `counterexamples.py` CE-03
（用正交基 $\sqrt{\binom mk/m!}\,p_1^kp_2^{m-k}$ 截断到 $m\le M$，$\Delta_N$ 对 $M=14,16$ 一致到 $10^{-10}$）。$\square$

**说明.** 失效的机制是 $Q_N^*$ 在 $w=e_1-\frac1{\sqrt e}\nu_\infty$ 上不收敛到 $P_{V^\perp}w=w$：
方向 $\nu_t\to\nu_\infty$ 太快（$\sum_t\|\nu_t-\nu_\infty\|^2<\infty$），Kaczmarz 的"有效性"条件
$\sum_t\langle x,\nu_t\rangle^2=\infty$ 被破坏。

### 反例 CE-04（有限维；判据的无条件版本失效）

$\mathcal H=\mathbb R^2$，$\kappa_t=1$，$\nu_t=(\cos\theta_t,\sin\theta_t)$，$\theta_1=0$，$\delta_t:=\theta_{t+1}-\theta_t=2^{-(t+1)}$，$W_g=e_2$。则
$V=\mathbb R^2$、$P_V=I$，故 $\|W_g(I-P_V)\|=0$，但
$$
\Delta=\prod_{t\ge2}\cos^2\!\bigl(2^{-t}\bigr)=0.9193953883\ldots>0 .
$$

*证明.* $\theta_\infty=\sum_{t\ge1}2^{-(t+1)}=1/2\ne0$，故 $\nu_1,\nu_2$ 线性无关，$V=\mathbb R^2$，$P_V=I$。
对乘积：$Q_N=Q_{N-1}P_N$。归纳可设 $Q_{N-1}=u\,v^\top$，$u\parallel\nu_1^\perp=e_2$，则
$$
Q_N=u\,(P_Nv)^\top,\qquad \|Q_N\|=\|P_Nv\| .
$$
由 $Q_1=P_1=\nu_1^\perp(\nu_1^\perp)^\top=e_2e_2^\top$ 出发，$v_1=e_2$；$v_N=P_Nv_{N-1}$，且 $v_{N-1}\parallel\nu_{N-1}^\perp$，
故 $\|v_N\|=\|v_{N-1}\|\cdot|\sin\angle(v_{N-1},\nu_N)|=\|v_{N-1}\|\cos\delta_{N-1}$，得 $\|Q_N\|=\prod_{t=1}^{N-1}\cos\delta_t$。
于是 $W_gQ_\infty=(e_2\cdot u)\,v_\infty^\top=v_\infty^\top$，$\Delta=\|v_\infty\|^2=\prod_{t\ge1}\cos^2\delta_t$。$\square$

**说明.** 此处 $\operatorname{ran}(W_g^*)=\mathbb R e_2\subseteq V=\mathbb R^2$，但 $\Delta>0$：
判据 $\Delta=0\iff\operatorname{ran}W_g^*\subseteq V$ 的**无条件**版本为假。
若把假设加强为"$Q_N\to P_{V^\perp}$"，则 CE-04 不满足（$Q_\infty$ 是秩一压缩，非 $I$），与命题 6.1 一致。

### 反例 CE-01（旧判据；精确有理数）

$\mathcal H=\mathbb R^2$，$W_g=(1,0)$，$V=\operatorname{span}\{e_1\}$。则 $P_V=\operatorname{diag}(1,0)$，
$W_g(I-P_V)=(1,0)\operatorname{diag}(0,1)=0$，$\Delta=0$，但 $H_1=\mathbb R^2\not\subseteq V$，且
$\operatorname{ran}(W_g^*)=\operatorname{span}\{e_1\}=V$。$M$ 版本：$\tilde B^\top\tilde B=\operatorname{diag}(1,0)$，秩 $1<2$，**非正定**。
$d=2$ 版本（$\mathbb R^4$、$V=\operatorname{span}\{e_1,e_2,e_3\}$、$W_g=[e_1;e_2]^\top$）同理，
用 `Fraction` 精确核验（`counterexamples.py` CE-01）。

**结论.** "$\Delta=0\Rightarrow$ degree-one $\subseteq V$"作为一般命题**假**；
旧推导中"秩 $d$ ⇒ 单射"与"$\tilde B^\top\tilde B\succ0$"两处均失效。

---

## 7. T1B-9：一步预测一致 vs 算子恢复

1. **单向约束.** 由 L-2，$\|r_t\|^2/\kappa_t=\|E_{t-1}\nu_t\|^2$。它只测量 $E_{t-1}$ 在**单个方向** $\nu_t$ 上的分量；
   对 $E_{t-1}$ 在 $\nu_t^\perp$（余维 $1$ 的闭子空间）上的行为没有任何约束。
2. **恢复是整体性质.** $\Delta=0$ 要求 $E_N\to0$（HS），即在 $\mathcal H$ 的一切方向（等价地，在 $\operatorname{ran}W_g^*$ 上）收敛。
3. **两者可分离.** CE-03 中 $y_t\equiv1$、$r_t\to0$（预测完全一致），但 $W_\infty\ne W_g$，
   $\|W_g-W_\infty\|=0.841\ldots$。数值上 $W_\infty$ 满足 $W_\infty\phi_t\to W_g\phi_t$（沿轨迹），
   却在轨迹张成之外的 $w\in V^\perp$ 上偏离。
4. **能量解释.** $\Delta=\sum_t$ 未被激励的能量 $=\|P_{V^\perp}W_g\|^2$（当极限成立）；
   $r_t\to0$ 只说明已激励部分被学完。
5. **经典对应（按名引用，本轮未核验）.** $W_N$ 是逐行 Kaczmarz（Kaczmarz 1937），方向 $\nu_t$；
   "$\|E_N\|\to\|P_{V^\perp}W_g\|$"即经典有效性定理（Kwapień–Mycielski 2001；Haller–Szwarc 2005）。
   因此 T1B-3/4 的恒等式层面属 `prior_work_overlap`；本轮增量是
   (a) 命题 4.3/4.4 的有限维压缩与定量常数，(b) 定理 5.1/5.2 与推论 5.3 的核相关 $V\cap H_1$ 分析，
   (c) 命题 6.1 与 CE-03/04 的失效边界。

---

## 8. 与 R03 §A3 的差异（逐条）

| R03 | 本文 | 差异 |
|---|---|---|
| 引理 A3-1(i)：$\Delta=\|W_g\|^2-\sum\|r_t\|^2/\kappa_t$ | 命题 1.1 | 独立重证；补 $W_N=W_g(I-Q_N)$ 的显式推导（L-1） |
| 引理 A3-1(ii)：$Q_N\to P_{V^\perp}$ | 定理 3.1 | **新增速率** $\rho^{\lfloor N/P\rfloor}$，$\rho=\|R_0|_V\|$ |
| 命题 A3-2：判据 | 定理 4.1 | 结论一致；**新增**命题 4.3 压缩形式、4.4 定量常数、4.5 |
| 定理 A3-3：$V\cap H_1=\{0\}$ | 定理 5.1 | 补零点分支（L-5 结论 3）与重复点说明 |
| 推论 A3-4：族内 $\Delta>0$ | 推论 5.3 | **推广**到非周期伴随轨道 |
| （无） | 定理 5.2 | 二次曲面判据（新） |
| （无） | 命题 6.1、CE-03、CE-04 | 恒等式的充要前提与失效反例（新） |
| — | 命题 2.1 注 | 指出 R02 `proof.md:502` $\tilde B^\top\tilde B\succ0$ 为同类错误（R03 未提） |

**注.** R03 的 A3 结论本身未发现反例；本文不推翻其任何一条，只补条件、常数与边界。
不同之处在于把"$\Delta=\|W_g(I-P_V)\|^2$"从"周期轨道上的公式"改述为
"$Q_N\to P_{V^\perp}$ 时的极限定理"，并给出该前提**不可去掉**的两个反例。
