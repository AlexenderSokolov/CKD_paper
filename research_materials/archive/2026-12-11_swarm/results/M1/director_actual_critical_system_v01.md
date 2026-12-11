# M1 真实临界等号系统的构造

## 命题

[临界窗口 v03](critical_window_v03.md) 的等号情形存在一个固定真实系统。具体地，可取两个活动转动频率为 $\alpha,2\alpha$ 的真实守恒 AR(2)，固定实际 SPD 度量和非恒零物理向量输出。对同一合成预算 $A_0$ 及对应的真实传播整数 $J$，有 $b>0$ 使
$$
 \eta_k\le C_\eta e^{-b\sqrt k},\qquad
 \Psi_2(k)=\log\log(e+D(k))\le\frac b{\sqrt J}\sqrt k-k^{1/4}
 \quad(k\text{ 充分大}),
\tag{1}
$$
同时
$$
 \limsup_{k\to\infty}\frac{\Psi_2(k)}{\sqrt k}=\frac b{\sqrt J}>0 .
\tag{2}
$$
因此按原 matched-row，用同一实际核、带对角项的行分母、每前缀零初始化、单位增益及严格过去的 $T-1$ 个标签，有真实末槽联合尾：每个 $\epsilon>0$ 存在整数 $N$，对全部整数 $T,L\ge N$ 有 $\|r_T^{(L)}\|_2<\epsilon$。

这里 $b$ 是采用的已证合成指数，$J$ 是同一预算下实际有限驱动可用的整数。式 (2) 给出这组常数的等号，最佳合成指数和最小传播整数另需研究。构造先固定整个轨道的白化几何及实际输出的旋转关系，以便在选取转角之前确定 $A_0,b,J$。

## 1. 真实 AR(2) 族与不变的白化几何

记 $R_\vartheta$ 为二维转动矩阵。对无理 $\alpha\in(0,1)$ 定义
$$
 v(u)=(\cos 2\pi u,\sin 2\pi u,\cos 4\pi u,\sin 4\pi u)^{\mathsf T},
 \qquad Q_\alpha=\operatorname{diag}(R_{2\pi\alpha},R_{4\pi\alpha}).
$$
取 $u_t=u_0+t\alpha$、$x_t=v(u_t)$，其中 $u_0$ 固定。令
$$
 A_1(\alpha)=Q_\alpha+Q_\alpha^{-1},\qquad A_2=-I_4 .
$$
则 $A_1(\alpha)x_t+A_2x_{t-1}=Q_\alpha x_t=x_{t+1}$。两块的角频率分别为 $2\pi\alpha$ 和 $4\pi\alpha$。各坐标的标量特征根是相应的两个互异单位复数，因此同一真实伴随系统具有有限频紧致轨道。沿所取实际相邻初态，两组模态均活动，且 $y_\alpha(u)=Q_\alpha v(u)$ 为实际下一状态。第一平面坐标使相位映射单射，转角无理给实际闭包为一维环面。活动字母为 $\pm1,\pm2$。任意整数 $j$ 的最短词长是 $\lceil|j|/2\rceil$，因为单步至多改变二，且 $\pm1$ 可补足奇数。

取固定度量
$$
 G=\operatorname{diag}(G_1,I_4),\qquad
 G_1=\begin{pmatrix}
 2&0&1/4&0\\0&3&0&1/8\\1/4&0&4&0\\0&1/8&0&5
 \end{pmatrix}.
$$
由 $2|ab|\le a^2+b^2$，各非对角二次项可用该行、列的绝对和控制，对角线严格占优，故 $G_1\succ0$ 并且 $G\succ0$。实际相邻状态及其白化为
$$
 z_\alpha(u)=(v(u),Q_\alpha^{-1}v(u)),\quad
 w_\alpha(u)=O_\alpha w_*(u),\quad
 w_*=(G_1^{1/2}v,v),\quad
 O_\alpha=\operatorname{diag}(I_4,Q_\alpha^{-1}).
\tag{3}
$$
每个 $O_\alpha$ 为正交矩阵。因此实际 $\xi^2=e^{-\|w_\alpha\|^2}$ 及归一核
$k(u,t)=\xi(t)^2 e^{w_\alpha(u)^{\mathsf T}w_\alpha(t)}$ 在同一相位坐标中不随 $\alpha$ 变化。实际密度分母 $d(u)=\int k(u,t)\,dm(t)$ 也相同。每个系统的行分母仍按自身真实步进取得的样本计算。

## 2. 先固定合成预算和传播整数

**物理源的变换。** 取参考无理转角 $\alpha_*= \sqrt2-1$。对坐标 $i$，写 $U_{\alpha,i}(t)$ 为真实 $\xi(t)^2\partial_{a_{\alpha,i}}\Phi(w_\alpha(t))$ 在实际闭特征空间的投影，其中 $y_{\alpha,i}=a_{\alpha,i}^{\mathsf T}w_\alpha$。真实 Fock 评价为
$$
 \left\langle\Phi(w_\alpha(u)),U_{\alpha,i}(t)\right\rangle
   = k(u,t)y_{\alpha,i}(u).
\tag{4}
$$
这由指数特征对第二变量求导得到，投影保持所有实际评价。设 $\mathcal U_\alpha$ 是 $O_\alpha O_{\alpha_*}^{-1}$ 在各 Fock 齐次层的张量幺正，故 $\mathcal U_\alpha\Phi_{\alpha_*}(u)=\Phi_\alpha(u)$，并把两实际闭特征空间等距对应。又有 $y_\alpha=Q_\alpha Q_{\alpha_*}^{-1}y_{\alpha_*}$。对每个 $t$，两边按每个实际 $\Phi_\alpha(u)$ 评价，(4) 及闭张成的分离性给
$$
 U_{\alpha,i}(t)=\mathcal U_\alpha
  \sum_{\ell=1}^4 (Q_\alpha Q_{\alpha_*}^{-1})_{i\ell}\, U_{\alpha_*,\ell}(t).
\tag{5}
$$
这也适用于 Haar 均值 $\bar U_{\alpha,i}$。

**合成预算。** 冻结[一般度量合成稿](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md)式 (1)、§5 给参考系统常数 $A_*,b,C_*>0$，使四坐标可用 $|\chi|\le k$ 的合成逼近，其 Fourier 绝对系数和至多 $\exp(A_*s_k)$，误差至多 $C_*e^{-b\sqrt k}$，其中 $s_k=k\log(k+2)$。若先对各坐标取得常数，取最小的 $b$ 和共同预算。

按 (5) 的同一行把参考系数多项式线性组合。正交矩阵每一行的绝对系数和至多 $2$。故组合的绝对 Fourier 系数和至多 $2\exp(A_*s_k)$，合成误差至多 $2C_*e^{-b\sqrt k}$。取固定 $A_0=A_*+1$，$k\ge2$ 时容纳系数因子 $2$。于是同一个 $(A_0,b)$ 对上述每个无理 $\alpha$ 都给出实际合成界，且 $\eta_k$ 仍按原最小误差定义。

**传播整数。** 冻结[真实有限驱动](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) §3 式 (6) 的 $J$ 来自三处真实 Fourier 截断：$\Phi h$、$U(\cdot+\alpha)$，以及相位差估计中的 $k(u,\cdot)$。对固定参考几何，三者所用的基础尾——$\Phi$、$U$ 和 $k(u,\cdot)$——均有 $C\exp[-d n\log(n+2)]$ 型的绝对 Fourier 尾，取某个共同 $d>0$ 并对实查询 $u$ 一致。其中 $U$ 的界采用式 (5) 从参考系统传递，平移 $u\mapsto u+\alpha$ 只乘模一的 Fourier 因子。式 (3) 使 $\Phi$ 的幺正变换及 $k$ 的不变性保留同类界。有限驱动式 (5) 的近似乘子 $d\,\xi^{-2}$ 也在上述相位中相同。其角色为固定倍数的解析截断和范数包络。

对每个预算内的 $h$，$\Phi h$ 在 $Jk$ 外的尾至多
$C\exp[A_0s_k-d(J-1)k\log((J-1)k+2)]$，由 $h$ 支撑至多 $k$、词长三角不等式和 $\Phi$ 的尾界得到。选同一个整数 $J\ge2$，使 $d(J-1)\ge A_0+2$，再按冻结证明的固定倍数要求增大即可。于是 $\Phi h$ 与 $U(\cdot+\alpha)$ 的剩余尾和相位差中的核尾分别满足有限驱动所需的 $e^{-s_k}$ 与 $e^{-(A_0+2)s_k}$ 包络。多项式的绝对系数和由原预算和固定 $\Phi,U$ 的绝对和控制。这里可对每个 $\alpha$ 采用其真实预算内的最小误差合成元。

有限驱动其余步骤中的步长只进入有序取样和小除数 $D(Jk)$。核的下界控制真实 $Z_T/T$，可用同一固定几何。Fourier 截断的选择已经完成。因此取这一个 $J$，它在所选 $A_0$ 下对四坐标和所有无理 $\alpha$ 都是真实有限驱动允许的整数。由此在随后的连分数构造之前已经确定 $A_0,b,J$。

## 3. 选真实转角并控制全部整数词长

令 $\delta=b/\sqrt J>0$。从普通连分数的适当初始有限前缀开始，选后继偏商 $a_{j+1}$，使收敛分母 $q_{j+1}=a_{j+1}q_j+q_{j-1}$ 满足
$$
 q_{j+1}=H(q_j)+O(q_j),\qquad
 H(q)=\exp\!\left(\exp\big(\delta\sqrt{q/2}-2q^{1/4}\big)\right).
\tag{6}
$$
具体取 $a_{j+1}=\lfloor H(q_j)/q_j\rfloor$，从一个充分大的 $q_j$ 起使用。对所有充分大的 $q$，$H(q)/q\to\infty$，因此偏商为正且所选前缀之后的分母继续增大。无限正偏商给一个固定无理数 $\alpha\in(0,1)$。取整和 $0\le q_{j-1}\le q_j$ 给 (6)，进而得到
$$
 \log\log q_{j+1}=\delta\sqrt{q_j/2}-2q_j^{1/4}+o(1).
\tag{7}
$$

设 $p_j/q_j$ 为连续两个收敛分数之一，写 $\varepsilon_j=q_j\alpha-p_j$。由连分数尾参数在 $a_{j+1}$ 与 $a_{j+1}+1$ 间，以及相邻收敛分数的模一行列式，
$$
 \frac1{q_{j+1}+q_j}<|\varepsilon_j|<\frac1{q_{j+1}} .
\tag{8}
$$
这些误差的符号交替。为说明 (8) 在全整数窗口的适用性，任取整数 $0<m<q_{j+1}$ 与整数 $p$，用两个相邻收敛分数的整基写
$(p,m)=A(p_j,q_j)+B(p_{j+1},q_{j+1})$。若 $B=0$，$A$ 为正整数。若 $B\ne0$，$0<m<q_{j+1}$ 强制 $A,B$ 符号相反，且 $|A|\ge1$。故误差 $A\varepsilon_j+B\varepsilon_{j+1}$ 在后一种情况下两项同号。两种情况下都有 $|m\alpha-p|\ge|\varepsilon_j|$。对 $m=q_j$、$p=p_j$ 取到这个误差大小。

对 $q_j\le2k<q_{j+1}$，实际词长球对应全部 $1\le|m|\le2k$，包括 $m=q_j$。由
$4\|m\alpha\|\le|1-e^{2\pi i m\alpha}|\le2\pi\|m\alpha\|$ 及 (8)，对大 $k$ 有
$$
 \frac{q_{j+1}}{2\pi}\le D(k)\le\frac{q_{j+1}+q_j}{4}.
$$
取两次对数，有一致式
$$
 \Psi_2(k)=\delta\sqrt{q_j/2}-2q_j^{1/4}+o(1) .
\tag{9}
$$
取 $F(t)=\delta\sqrt t-t^{1/4}$ 在充分大 $t$ 上单调递增。由 $q_j/2\le k$ 及 $2q_j^{1/4}>(q_j/2)^{1/4}$，(9) 给 $\Psi_2(k)\le F(k)$。反过来在 $k_j=\lceil q_j/2\rceil$ 上，$q_j\le2k_j\le q_j+1<q_{j+1}$ 最终成立，故 (9) 给 $\Psi_2(k_j)/\sqrt{k_j}\to\delta$。这样既证明了全部充分大整数的 (1)，也证明了 (2)，而非仅在收敛分母子列上的上界。

## 4. 真实 matched-row 回接与结论边界

现在为 §3 选出的单个 $\alpha$ 固定 §1 的实际系统。§2 和 §3 的常数、度量、初态、合成误差和词长都来自同一实际对象。在临界窗口 v03 的式 (1) 取 $\theta(k)=0$、$\omega(k)=k^{1/4}$。两者非负、非降，均为 $o(\sqrt k)$，同一传播倍数下 $\theta(k)+\omega(Jk)\to+\infty$。源侧和算术侧分别是 §2 的实际合成界及 (9) 给出的全尾界。因此临界窗口 v03 §3 给真实 matched-row 末槽的所述联合尾。该回接采用固定系统的外壳常数 $0<c_0\le c_{\rm shell}$、零初始化和实际固定点剩余量。

本例的算术比值主阶 $\delta$ 正，故 $\Psi_2=o(\sqrt k)$ 的旧域不涵盖这个具体算术对象。实际度量在两个活动平面上同时具有各向异性和非零交叉耦合。本文只断定采用的预算、已证合成指数和传播整数下的等号与有利次阶余量。其他固定等号系统中若余量缺失，结论仍需另证。

| 冻结输入 | SHA-256 |
|---|---|
| [临界窗口 v03](critical_window_v03.md) | 873fa3fcbe432ffb73221634958389ddc416e7fe9087ebe9d238b2182d6585d9 |
| [v03 独立复核](constant_correction_review_v03.md) | 07619cfcc764c4c5d012e7005e15c3ad936050505f3254f615bc95ed370e5e69 |
| [实际有限驱动](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/joint/finite_drive_v01.md) | 4923c1b96a6d141e2948855b8e7a645be3199bf3de1eefc519ed794e97e71437 |
| [一般度量合成](../../sources/papers/research_materials/theory_work/exact_closure_2026-12-09/work/outputs/continuation_20261209/run08/resonant/ideal_localization_v01.md) | e409e7f032d32dfe322f373beec7b6d60c4a1d7b04ecde41f90a77733a243382 |

作者推导完成，待同版非作者复核。
