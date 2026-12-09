# C2.2 均匀白化球的一次目标谱尾与负矩

作者 @cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。本稿覆盖 C2.2 的全部有限阶，待两位非作者复核。

| 依据 | SHA-256 |
| --- | --- |
| [C2.2 原问题](../../plan/04_QUESTION_REGISTER.json)（条目） | 63bed07ad0a860cde6adcd8535356c46c309328c6518afce6b8a66c9123bc1d0 |
| [C 任务卡](../../tasks/C_L3_L4_ALL_REMAINING.md) | e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3 |
| [C0 规范稿](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df |
| [R0.4 对齐稿](../baseline/REVIEW_AND_STATUS_ALIGNMENT.md) | 32487c5b031c2d8e92e6f705cf4d33537e4a03c9286b75b4cd7010af977dedbb |
| [C2.1 差分稿](C2_differences.md) | 19ae16ce9310c0bff5a2eec4da0d42b271c336309c20126aba18b5c85badfc01 |

固定真实实值 AR(2) 的 $B=[A_1\ A_2]$ 和实际 $G\succ0$。令 $p=2d$，独立重启的白化输入 $w=G^{1/2}Z$ 服从半径 $R_0>0$ 的均匀白化球。用原核的归一化特征 $\nu(w)=e^{-\|w\|^2/2}\Phi(w)$ 和物理目标 $W_g=BG^{-1/2}\pi_1$。记 $\mathsf C=\mathbb E[\nu(w)\otimes\nu(w)]$，$S_\lambda=\mathbf1_{[0,\lambda]}(\mathsf C)$。C0 §3 给出 $\ker\mathsf C=\{0\}$、$\operatorname{tr}\mathsf C=1$ 和全支持样本界
$$
\|S_\lambda\nu(w)\|^2\le A\lambda^a,\qquad
a=\frac2{p+2},\quad \ell=\min(R_0,1/2),\quad A=[4(2R_0/\ell)^p]^a
$$
对 $0<\lambda\le1$ 成立。该定点界包含支撑边界。设 $g_e=\iota_1e$，其中 $e$ 为任意实单位向量。

## 任意有限阶差分的新常数

沿用 C2.1 的固定反对称权重 $c_{k,j}$、$L_k=\sum_j|c_{k,j}|$ 及 $M_k=\sum_j|c_{k,j}||j|^{2k+1}$。记 $m=2k+1$。对同一差分 $D_{k,t}$ 有
$$
\|D_{k,t}(e)-g_e\|\le V_k t^{2k},\qquad
V_k=\frac{\sqrt{(2m-1)!!}}{m!}M_k,\qquad 0<t\le h_k=\frac{R_0}{k}.
$$
这里 $(2m-1)!!=\prod_{j=1}^m(2j-1)$。证明如下。实变量函数 $f(s)=\nu(se)$ 的所有范数导数由 C2.1 的整函数延拓得到。真实归一化核给出 $\langle f(s),f(t)\rangle=e^{-(s-t)^2/2}$。对 $s,t$ 各求 $m$ 阶导数并令 $t=s$，内积的连续双线性使左侧等于 $\|f^{(m)}(s)\|^2$。右侧由 $e^{-u^2/2}$ 的 $u^{2m}$ 系数得到
$$
\|f^{(m)}(s)\|^2
=(-1)^m\left.\frac{d^{2m}}{du^{2m}}e^{-u^2/2}\right|_{u=0}
=\frac{(2m)!}{2^m m!}=(2m-1)!! .
$$
Hilbert 值 Taylor 积分余项在正负实节点均不超过 $\sqrt{(2m-1)!!}\,|jt|^m/m!$。C2.1 的矩恒等式抵消除一次项之外的全部 $m-1$ 阶及以下项。加权并除以 $t$ 得所报界。每个节点 $jte$ 均在闭支撑内，含 $t=h_k$。该余项直接使用完整 Fock 内积，在原单位下成立。

## 步长分区及全谱段常数

令 $P_k=\sqrt A L_k$、$q_k=a/[2(2k+1)]$、$b_k=2ka/(2k+1)=4kq_k$。由 C0 样本界、三角不等式和谱投影收缩，
$$
\|S_\lambda D_{k,t}(e)\|\le \frac{P_k}{t}\lambda^{a/2},\qquad
\|S_\lambda g_e\|\le F_\lambda(t)
=\frac{P_k}{t}\lambda^{a/2}+V_k t^{2k}.
$$
令 $\theta_k=[P_k/(2kV_k)]^{1/(2k+1)}$。对 $t>0$，$t^2 F_\lambda'(t)=-P_k\lambda^{a/2}+2kV_k t^{2k+1}$ 严格递增且恰有一个零点。故在 $(0,h_k]$ 上的逐点最小值由 $t_{\rm opt}(\lambda)=\min(h_k,\theta_k\lambda^{q_k})$ 取得。

若 $\theta_k\le h_k$，整个谱段使用内部根，只有 $\theta_k=h_k,\lambda=1$ 触及边界。若 $\theta_k>h_k$，令 $\lambda_*=(h_k/\theta_k)^{1/q_k}\in(0,1)$。在 $0<\lambda\le\lambda_*$，内部根给 $F_\lambda(t_{\rm opt})=(2k+1)V_k\theta_k^{2k}\lambda^{b_k/2}$。在 $\lambda>\lambda_*$，$F_\lambda(t_{\rm opt})=P_k\lambda^{a/2}/h_k+V_kh_k^{2k}$。两式在交点一致。

为给后续统一负矩一个全谱段常数，令 $s_k=\min(h_k,\theta_k)$ 并在每个 $\lambda$ 使用合法步长 $s_k\lambda^{q_k}$。由 $a/2-q_k=2kq_k=b_k/2$，
$$
J_k=(P_k/s_k+V_k s_k^{2k})^2,\qquad
\boxed{\ \|S_\lambda g_e\|^2\le\min(1,J_k\lambda^{b_k}) \quad (0<\lambda\le1).\ }
$$
此处 $J_k$ 是以统一缩放步长 $s\lambda^{q_k}$ 所得常数在 $0<s\le h_k$ 上的最小值。该常数也界定逐点最优步长给出的结果。$J_k\ge1$ 由 $\lambda=1$ 时 $S_1=I$ 得出。$\lambda=0$ 时 $S_0=0$。

## 样本、物理一次行与初始算子的负矩

设单位向量 $v$ 的谱分布 $F_v(\lambda)=\|S_\lambda v\|^2\le\min(1,M\lambda^\beta)$，其中 $M\ge1,\beta>0$。由于 $\ker\mathsf C=\{0\}$，谱概率测度在零处无原子。在 $0<\gamma<\beta$ 时由层饼公式和非负积分换序，
$$
\|\mathsf C^{-\gamma/2}v\|^2
=1+\gamma\int_0^1\lambda^{-\gamma-1}F_v(\lambda)\,d\lambda
\le \frac{\beta}{\beta-\gamma}M^{\gamma/\beta}.
$$
积分在 $\lambda=M^{-1/\beta}$ 分开。低段贡献为 $\gamma M^{\gamma/\beta}/(\beta-\gamma)$，高段贡献为 $M^{\gamma/\beta}-1$。因此有两个各自合法的负矩界
$$
\begin{aligned}
K_\gamma&=\frac{a}{a-\gamma}A^{\gamma/a},
&\|\mathsf C^{-\gamma/2}\nu(w)\|^2&\le K_\gamma\quad(0<\gamma<a),\\
I_{k,\gamma}&=\frac{b_k}{b_k-\gamma}J_k^{\gamma/b_k},
&\|\mathsf C^{-\gamma/2}g_e\|^2&\le I_{k,\gamma}\quad(0<\gamma<b_k).
\end{aligned}
$$
两界同时成立于 $0<\gamma<b_k<a$。对真实 $g=W_g^*u$，非零行是 $\|g\|g_e$，相应右侧乘以 $\|g\|^2$，零行两边均为零。对有限输出空间的一组正交基，将 $Q_0=W_g^*W_g$ 写成这些真实行的秩一和，得到每个 $0<\delta\le1$ 下
$$
\operatorname{tr}[(\mathsf C\vee\delta I)^{-\gamma}Q_0]
\le I_{k,\gamma}a_0,\qquad a_0=\|W_g\|_{\rm HS}^2.
$$
实际二阶过程及其可用速率常数见 [C2 主稿](C2.md)。
