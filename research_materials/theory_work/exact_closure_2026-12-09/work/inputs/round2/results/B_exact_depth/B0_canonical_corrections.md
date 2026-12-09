# B0｜固定前缀与 matched row(source) 的规范稿

Director 补位整理；本文版本待非作者核对。基线 `6aca8d7c842e3ae0e5d8f7dc4c5d7e296e2ce87e`，输入清单 SHA-256 `cdc8116dd2ef7568cb5a4e8697265e24ff8db0134f6eb90a2b9a01ebce16f23a`。本文合入 E01–E04、E08。修正定理采用[独立勘误 A.1–A.5](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)；旧稿证据及其覆盖范围另列。

## E01–E02｜设定、分母和精确强迫

固定真实实值 AR(2) 系统 $x_{t+1}=A_1x_t+A_2x_{t-1}$、$z_t=(x_t,x_{t-1})$、$B=[A_1\ A_2]$、实际 $G\succ0$。物理标签 $y_t=Bz_t=W_g\phi(z_t)$，$W_g=BG^{-1/2}\pi_1$。本节取守恒纯单频圆：实际白化状态 $w_t=G^{1/2}z_t$ 位于一个正交旋转平面，半径 $\sqrt x$，$x>0$，相位 $\theta_t=\theta_0+2\pi\alpha t$；相应 $y_t=\Re(Ue^{i\theta_t})$，其中 $U$ 由实际读出给定，取复 Euclidean 范数。

记 $k_{ts}=\exp[x\cos(\theta_s-\theta_t)]$，$D_t=\sum_{s\le t}k_{ts}$。源归一化核条目为 $e^{-x}k_{ts}$，行分母为 $Z_t=e^{-x}D_t$。故 $D_t\ge te^{-x}$、$Z_t\ge te^{-2x}$。两种写法给同一个行权

$$
A_{ts}=\mathbf1_{s\le t}\,k_{ts}/D_t,\qquad A_{tt}=e^x/D_t=1/Z_t .
$$

两头共用含对角的行分母；预测头读 $s\le t$，标签头只读 $s<t$。记 $D_A=\operatorname{diag}(A)$。零初值、单位层步长给

$$
v^{(\ell+1)}=(I-A)v^{(\ell)}+(A-D_A)y,\qquad
r^{(\ell+1)}=(I-A)r^{(\ell)}+D_Ay,\quad r^{(0)}=y .
$$

这里递推残差可在证明中写入完整 $y$；预测更新的第 $T$ 行始终不读 $y_T$，只用 $N=T-1$ 条历史标签。记 $\lambda=I_1(x)/I_0(x)$、$q=1-\lambda\in(0,1)$。$I_1(x)>0$ 来自其正幂级数，$I_0-I_1>0$ 来自积分中 $e^{x\cos u}(1-\cos u)$ 的正积分。令 $\rho^{(\ell)}=r^{(\ell)}-q^\ell y$，则

$$
\begin{aligned}
\rho^{(\ell+1)}&=(I-A)\rho^{(\ell)}+H^{(\ell)},\qquad \rho^{(0)}=0,\\
H^{(\ell)}&=D_Ay+q^\ell(\lambda I-A)y,\\
H_t^{(\ell)}&=A_{tt}(1-q^{\ell+1})y_t
     -q^\ell\sum_{s<t}A_{ts}(y_s-\lambda y_t).
\end{aligned}
\tag{B0.1}
$$

最后一式由行和为一并分离对角项得到。首槽 $A_{11}=1$，所以 $H_1^{(0)}=\lambda y_1$，且每层 $r_1^{(\ell)}=y_1$。[旧稿 3478fa4 §2(ii)](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/B_exact_depth/B-FORCE-matched-row-forcing.md) 的显示式，在 $y_1\ne0,\ \ell=0$ 时右侧为零，已由这个合法首槽反例否定。核在 $A_{ts}=k_{ts}/D_t$ 中只出现一次。

## E03｜双边 Fourier、传播和整数选参

假定 $\|j\alpha\|_{\mathbb R/\mathbb Z}\ge\varkappa_D|j|^{-\sigma}$ 对所有整数 $j\ne0$ 成立，$\varkappa_D>0$。写 $I_n=I_n(x)$、$a_j=I_{|j-1|}-\lambda I_{|j|}$。展开 $k(\theta)=\sum_{j\in\mathbb Z}I_{|j|}e^{ij\theta}$，则

$$
k_{ts}(y_s-\lambda y_t)
=\Re\left[Ue^{i\theta_t}\sum_{j\in\mathbb Z}a_je^{ij(\theta_s-\theta_t)}\right].
$$

$a_0=0$，有限几何和的绝对值至多 $|j|^\sigma/(2\varkappa_D)$。Bessel 幂级数给 $I_n(x)\le (x/2)^n e^{x^2/4}/n!$，故双边和 $\sum_{j\ne0}|a_j||j|^\sigma$ 绝对可和，可以先对有限样本求和再用该上界。由 $D_t\ge te^{-x}$ 与 $A_{tt}\le e^{2x}/t$，

$$
\|H_t^{(\ell)}\|\le F/t,\qquad
F=\|U\|\left(e^{2x}+\frac{e^x}{2\varkappa_D}\sum_{j\ne0}|a_j||j|^\sigma\right).
\tag{B0.2}
$$

取 $\|u\|_*=\max_{1\le t\le T}\sqrt t\,\|u_t\|$。设 $E=e^x$、$h_*=1+E$，并记 $b_j=E k_{tj}\in[1,E^2]$。令 $d(u)=u^{-1/2}-h_*$，则 $b_jd(j/t)\le g(j/t):=d(j/t)+(E^2-1)[d(j/t)]_+$。$g$ 递减且在零处可积，右端 Riemann 和不超过 $t\int_0^1g$。正部只在 $u<h_*^{-2}$ 上非零，故该积分为 $2-h_*+(E^2-1)/h_*=0$。整理得

$$
\sum_{j\le t}A_{tj}\sqrt{t/j}\le 1+e^x,\qquad
\|I-A\|_*\le\sup_t\left[1+\sum_{j\le t}A_{tj}\sqrt{t/j}-2A_{tt}\right]\le K:=2+e^x .
\tag{B0.3}
$$

也可只用 $A_{tj}\le e^{2x}/t$ 与 $\sum_{j=1}^t j^{-1/2}\le2\sqrt t$，得到较宽的 $1+2e^{2x}$。两种传播证明都不依赖丢番图条件；该条件用于 (B0.2) 的强迫界。放宽到可独立选权的行盒模型，$K$ 可逼近；此事实不提供真实单频轨道上的最优性。

对所有整数 $T\ge1,L\ge0$，由 (B0.1) 迭代得

$$
\|r_T^{(L)}-q^L y_T\|\le F S_L(K)/\sqrt T,\qquad
\|r_T^{(L)}\|\le q^L\|U\|+F S_L(K)/\sqrt T,\qquad
S_L(K)=\sum_{j=0}^{L-1}K^j=\frac{K^L-1}{K-1}.
$$

其中 $S_0=0$；物理误差与减去理想谐波后的误差分开。对 $\varepsilon>0$，若 $U=0$ 或 $\varepsilon\ge\|U\|$，$T=1,L=0$ 足够；否则取

$$
L=\left\lceil\frac{\log(2\|U\|/\varepsilon)}{\log(1/q)}\right\rceil,\qquad
T=\max\left\{1,\left\lceil\left(\frac{2F S_L(K)}{\varepsilon}\right)^2\right\rceil\right\}.
$$

两项各不超过 $\varepsilon/2$。该前缀只用 $N=T-1$ 条标签；$L$ 是单独的计算深度。

**直流附录。** 若实际白化坐标有正交静态分量 $c$，旋转能量仍为 $x$，实际总能量为 $\|c\|^2+x$；核的 $e^{\|c\|^2}$ 因子在行归一化时相消。若从 $G=\beta G_0$ 和 $G_0$ 白化后半径 $s$ 定义参数，则 $x=\beta s^2$，实际总能量为 $\beta(\|c_0\|^2+s^2)$。纯直流 $y=\mathbf 1 b_0$ 满足 $(I-A)y=0$，所以 $r_T^{(1)}=A_{TT}b_0$；$L\ge1$ 时其误差为 $\sum_{j=0}^{L-1}(I-A)^j D_A\mathbf1 b_0$ 的第 $T$ 项。其带权强迫范数至多 $e^{2x}\|b_0\|$，故混合物理目标可在旋转项的 $F$ 上加 $e^{2x}\|b_0\|$，并继续单列直流与谐波。

## E08｜固定前缀的 source 结论

设 $A_{\rm src,ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)$。固定 $T$ 时，原 source 的同前缀不动点满足 $A_{\rm src}v^*=(A_{\rm src}-I)y$。这是逐步在线递推 $v_t^*=\sum_{s<t}A_{\rm src,ts}(y_s-v_s^*)$ 的矩阵式，所以 $v_T^*=W_{T-1}\phi(z_T)$。matched row(source) 把两个头的每行同除以 $Z_t$，保持该不动点，但有限层的传播矩阵不同。

对任给固定正对角下三角矩阵 $A$，层差在 $M_\eta=I-\eta A$ 下对所有初值趋于指定不动点，充要条件为 $\max_t|1-\eta A_{tt}|<1$，即 $0<\eta<2/\max_t A_{tt}$。对任何固定矩阵范数和 $0<\delta<1-\rho(M_\eta)$，几何估计写作

$$
\|M_\eta^L\|\le C(M_\eta,\|\cdot\|,\delta)(\rho(M_\eta)+\delta)^L.
$$

Jordan 块的幂包含多项式因子，该因子可被严格大于谱半径的底数吸收，不能在一般情形省略常数对余量 $\delta$ 的依赖。原 source 的单位步长另有有限终止：$A_{\rm src}$ 对角为一，故 $I-A_{\rm src}$ 严格下三角，任意初值至迟 $T$ 层精确；零初值时 $v_1^*=0$，误差初值首坐标为零，限制在后 $T-1$ 个坐标的严格下三角幂给至迟 $T-1$ 层精确。见 [DEP-FIXED §§3–5](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) 和[勘误 C.3](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)。

固定前缀求解误差是 $v_T^{(L)}-v_T^*$，物理预测误差是 $y_T-v_T^{(L)}$。已证单频 source 接桥在实际白化总能量 $R^2$ 下用 $\|\phi(z_T)\|=e^{R^2/2}$：取 $T=N_C(e^{-R^2/2}\varepsilon)+1,L=T-1$，其同前缀解达到所需物理误差。该推论不能直接替换 matched row(source) 的有限层界。

## E04｜旧稿和核验的证据范围

- 3478fa4 的旧逐行等式由 (B0.1) 替换；修正保留原联合上界，见[独立复核 §§7–8](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md)。
- [旧 B 候选复核说明](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/checks/B-JOINT_candidate_check_note.md)所用脚本只显式累加正频，缺无限余项，有限网格检查的是 $\sqrt t\|H_t\|$，不同于 (B0.2) 的 $t\|H_t\|$。因此只作辅助模拟。$x=0.1$ 时较宽常数 $1+2e^{2x}\approx3.4428055163$；被漏的 $a_{-1}$ 约为 $-0.001248960608$，详见复核 §8.2。
- [8 槽 × 4 层的有理区间日志](../checks/check_matched_row_forcing.log)只核定该实例的递推、首槽及对照偏差，不替代双边 Fourier、所有前缀或窗口传播的解析证明。
