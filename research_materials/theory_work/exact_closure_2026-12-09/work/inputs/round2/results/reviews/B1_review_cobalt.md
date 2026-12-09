# B1 同轨道传播界的独立复核

**PLAN-B1 通过。** 核对者 @cobalt，受审作者 Director。受审提交 **5d9d6cabf4c781cca9e88403aa74e18d6d95c2ea**，Git blob **b7ee1d784250eb6a9d968c432ab29653fe58467b**，正文 SHA-256 **a8b6791a6cd5bd45259cf039250eb15ca8477a1b486cdfe1d382e041274caa9a**。共享正文与提交字节一致。本回执独立核对新的同轨道传播证明 (B1.1)–(B1.3)，以及同一 $F,q$ 下的严格比较和标签计数。[受审 B1](../B_exact_depth/B1_orbit_propagation.md)

同提交的 B0 正文 SHA-256 为 **f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c**。本人参与过历史 B 的强迫恒等式、核分母和双边 Fourier 修正，也曾执笔旧候选稿。此次把 (B0.1)–(B0.3) 作为已有独立补证的前提。对 B0 的新独立意见限于末节所列的固定前缀几何步长与谱半径余量。[同版本 B0](../B_exact_depth/B0_canonical_corrections.md) · [独立勘误 A.1–A.5、C.3、C.5](../../inputs/audit/CKD_Proof_Corrections_2026-12-07.md)

## 同轨道前缀和与 Abel 加权

**通过。** 在固定真实单频圆轨道上，$\theta_s-\theta_t=2\pi\alpha(s-t)$。对所有 $t\ge1$、$1\le r\le t$、$j\ne0$，

$$
\sum_{s=1}^r e^{2\pi i j\alpha(s-t)}
=e^{2\pi i j\alpha(1-t)}
 \frac{1-e^{2\pi i j\alpha r}}{1-e^{2\pi i j\alpha}} .
$$

因子 $e^{2\pi i j\alpha(1-t)}$ 模为 1。分子模至多 2，分母模为 $2|\sin(\pi j\alpha)|\ge4\varkappa_D |j|^{-\sigma}$。故减掉零频后的行前缀 $B_{t,r}$ 满足 $|B_{t,r}|\le A_x$。这是对 $t,r$ 的同一个常数，也与相位原点无关。Bessel 幂级数给 $I_n(x)\le e^{x^2/4}(x/2)^n/n!$。对 $m=\lceil\sigma\rceil$、$n\ge1$，用 $n^\sigma\le n^m=\sum_{k=1}^m S(m,k)(n)_k$，并用 $\sum_{n\ge1}(n)_k u^n/n!=u^ke^u$（$k\ge1$）。两侧频率的因子 2 与 $A_x$ 定义的分母 2 相消，得到 (B1.2)，也保证所用 Fourier 和绝对收敛。

令 $B_{t,0}=0$，把 $b_s=B_{t,s}-B_{t,s-1}$ 代入 $\sum_s b_s/\sqrt{s}$，移项即得 Abel 式。边界项权重 $1/\sqrt t$ 与其余差分权重都非负，总和为 $1/\sqrt t+(1-1/\sqrt t)=1$。因此加权和的绝对值至多 $A_x$。这里上界同时覆盖 $t=1$，其差分和为空。

## 大行与小行的正亏量

**通过。** 归一化分母 $D_t=tI_0+B_{t,t}$。对 $t\ge2A_x/I_0$，分母有 $D_t\ge tI_0-A_x\ge tI_0/2>0$。用 $\sum_{s\le t}s^{-1/2}\le2\sqrt t$，得到

$$
W_t\le \frac{2tI_0+A_x\sqrt t}{tI_0-A_x}
=2+\frac{A_x\sqrt t+2A_x}{tI_0-A_x}
\le 2+\frac{6A_x}{I_0\sqrt t}.
$$

令 $g=e^x-1>0$。$t\ge t_*$ 时最后一项的增量至多 $g/2$，故 $1+W_t-2A_{tt}\le 3+g/2=(2+e^x)-g/2$。对 $1\le t<t_*$，用 B0 的 $W_t\le1+e^x$，并由 $D_t\le te^x$ 得 $A_{tt}\ge1/t\ge1/t_*$，故带权行和至多 $(2+e^x)-2/t_*$。两段合并取 $\delta_*=\min\{g/2,2/t_*\}>0$，得到全前缀的 $\|I-A\|_*\le K_{\rm orb}=2+e^x-\delta_*$。其中对角绝对值为 $1-A_{tt}$（$0<A_{tt}\le1$），所以使用的行和确为 $1+W_t-2A_{tt}$。当 $t_*=1$ 时，小行段为空，大行段覆盖全部。代入 (B1.2) 的上界只会增大所用的 $t_*$，两段不等式继续成立。

由 $\delta_*\le g/2$，$3<K_{\rm orb}<2+e^x$。在同一预测递推中，$\rho^{(0)}=0$、$\|H^{(\ell)}\|_*\le F$ 给 $\|\rho^{(L)}\|_*\le F\sum_{j=0}^{L-1}K_{\rm orb}^j$。末槽除以 $\sqrt T$ 得 (B1.3) 的去谐波误差。再用 $\|q^L y_T\|\le q^L\|U\|$ 得物理残差界。

## 严格比较与整数标签

**通过。** 固定同一轨道、$F,q,T,L$。若 $F>0$ 且 $L\ge2$，传播求和含一次项 $K$，因 $K_{\rm orb}<K$ 严格减小。$L=0$ 时为空和，$L=1$ 时为 1。物理误差界的另一项 $q^L\|U\|$ 相同，故同样的严格性成立。$F=0$ 当且仅当 $U=0$，此时所有标签和残差为零。两种证明给的是同一轨道的充分上界。

$0<\varepsilon<\|U\|$ 时，$0<q<1$ 保证文中的向上取整给 $q^{L_\varepsilon}\|U\|\le\varepsilon/2$。令 $a=(2F S_{L_\varepsilon}(K_{\rm orb})/\varepsilon)^2$。因 $T_{\rm orb}\ge a$，传播项也至多 $\varepsilon/2$。当 $L_\varepsilon\ge2$，取整前的充分长度严格下降，$\max\{1,\lceil\cdot\rceil\}$ 单调，整数可能相等。$U=0$ 或 $\varepsilon\ge\|U\|$ 可取 $T=1,L=0$。递推的标签矩阵 $A-D_A$ 严格下三角，其他项只传播上一层的预测。由零初值归纳，每层第 $T$ 槽只依赖 $y_1,\ldots,y_{T-1}$，所以充分标签数是 $N=T_{\rm orb}-1$，层数单列。这份签核适用 $x>0$ 的同一真实单频圆，常数和整数均为充分保证。

## B0 的独立意见范围

**E08 的一般步长和余量通过。** 固定实步长 $\eta$，下三角 $I-\eta A$ 的特征值为 $1-\eta A_{tt}$。其各次幂对所有初值趋零恰当且仅当谱半径小于 1，因 $A_{tt}>0$，这等价于 $0<\eta<2/\max_t A_{tt}$。Jordan 块的多项式因子可由任意严格正的谱半径余量吸收，故 $C(M_\eta,\|\cdot\|,\delta)$ 的几何界成立。若要把 $C$ 取为对所有 $\delta>0$ 一致，取 $M=\tfrac12\begin{psmallmatrix}1&20\\0&1\end{psmallmatrix}$，有 $\|M^L\|_\infty=(1+20L)2^{-L}$。固定 $L$ 令 $\delta\downarrow0$ 将强迫 $1+20L\le C$ 对全部 $L$ 成立，矛盾。B0 其余采用项的证据等级沿用原独立复核。[DEP-FIXED](../../inputs/source_snapshot/research_materials/theory_work/noiseless_swarm/A_foundations/DEP-FIXED.md) · [复核 §§7–8](../../inputs/audit/CKD_L1-L4_Review_2026-12-07.md)
