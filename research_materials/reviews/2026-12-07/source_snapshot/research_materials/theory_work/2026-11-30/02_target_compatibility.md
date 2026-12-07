# T1｜有效目标与六周期的局部有符号残差

对指定的单位幅度六周期和仿射核 $K(z,z')=1+z^\top z'/64$，按 $t=1,\ldots,6$ 访问，raw 的六相位稳态物理残差为
$$
r_i^\infty(\vartheta)=\frac{(-1)^i}{130}\cos(3\vartheta),\qquad i=1,\ldots,6.
$$
在相容相位 $\vartheta_0=\pi/6$ 两侧，令 $\delta=\vartheta-\vartheta_0$。各位置的一阶系数为 $(-1)^{i+1}3/130$，逐相余项至多为 $(9/260)|\delta|^3$。同轨迹、同核下的 source 对所有相位均有零稳态残差。

<a id="claim-cmp-02"></a>

## CMP-02、CMP-03、CMP-04｜周期评价空间、稳态公式与尺度

**对象与条件。** 周期 $P\ge1$，特征 $\phi_i$ 属于实 Hilbert 空间，标签 $y_i\in\mathbb R^d$。特征和标签从起点按同一固定访问顺序重复。周期证明中的正来源尺度 $c_i$ 也按该周期重复，$\kappa_i=\|\phi_i\|^2>0$。取 $S_P=\operatorname{span}\{\phi_1,\ldots,\phi_P\}$ 的正交坐标，$n=\dim S_P$。令 $\Phi\in\mathbb R^{P\times n}$ 的第 $i$ 行是 $\phi_i^\top$，$\Gamma=\Phi\Phi^\top$，$D=\operatorname{diag}(\kappa_i)$，$J=\operatorname{tril}(\Gamma,-1)$，$M=D+J$。令 $Z\in\mathbb R^{P\times(P-n)}$ 的列构成 $\mathcal N=\ker\Phi^\top$ 的正交基。每列 $\xi$ 是一条特征关系 $\sum_i\xi_i\phi_i=0$。$\mathbf h,\mathbf y,\mathbf r\in\mathbb R^{P\times d}$ 逐行堆叠各相位的列标签或残差的转置。

**时序与单位。** 在任意固定前缀 $T$，记 $H_{ts}=\mathbf1_{s\le t}\langle\phi_t,\phi_s\rangle$，即该前缀 Gram 阵的因果下三角部分。三角固定点满足 $H D_c(\mathbf y-\mathbf v^*)=D D_c\mathbf y$，其中此式的 $D,D_c$ 均按前缀取对角。正的查询行尺度同步乘在方程两侧时从固定点方程消去。第 $t$ 行右端的预测形式只用 $s<t$ 已揭晓的标签，故从 $W_0=0$ 的在线算子为
$$
h_t=\kappa_tc_ty_t,\quad
v_t^*=\frac{W_{t-1}\phi_t}{\kappa_tc_t},\quad
r_t=y_t-v_t^*,\quad
W_t=W_{t-1}+c_t r_t\phi_t^*.
$$
于是 raw 取 $c_t=1$，其 $h_t=\kappa_t y_t$，约束残差 $h_t-W_{t-1}\phi_t=\kappa_t r_t$。source 取 $c_t=1/\kappa_t$，其 $h_t=y_t$，约束残差等于物理残差。matched row 保留相应规则的固定点，适用于所用正行尺度。

**证明。** 写 $P_i=I-\phi_i\phi_i^*/\kappa_i$ 为正交投影。在线更新为
$$
W_i=W_{i-1}P_i+\frac{h_i\phi_i^*}{\kappa_i}.
$$
一周期的行算子线性部分按访问顺序在右侧乘 $P_1\cdots P_P$。在 $S_P$ 上，若列向量依次经过 $P_1,\ldots,P_P$ 后范数保持，则它在每步范数保持，故逐步不变且与全部 $\phi_i$ 正交。唯一满足条件的可见向量为零。$S_P$ 有限维，单位球面紧，所以 $\rho=\|P_P\cdots P_1|_{S_P}\|_2<1$。一周期的仿射映射因此有唯一可见固定点，所有初值的可见分量以 $O(\rho^k)$ 收敛。$S_P^\perp$ 上的分量在所有读出中消失。

在稳态周期开始处写算子 $W_\circ$。令 $\mathbf u=D_c\mathbf r^\infty$，其中本段 $D_c=\operatorname{diag}(c_i)\in\mathbb R^{P\times P}$。周期更新首尾相等给出 $\Phi^\top\mathbf u=0$。逐相位展开更新前读出得
$$
M\mathbf u=\mathbf h-\Phi W_\circ^\top.
$$
对于自由度 $P-n>0$，压缩矩阵 $M_{\mathcal N}=Z^\top MZ$ 满足
$$
M_{\mathcal N}+M_{\mathcal N}^\top
= Z^\top(D+\Gamma)Z=Z^\top DZ\succ0.
$$
所以 $M_{\mathcal N}$ 可逆。用 $\mathbf u=Z\Theta$ 代入并左乘 $Z^\top$ 得
$$
\mathbf u=Z(Z^\top MZ)^{-1} Z^\top\mathbf h.
$$
当 $P=n$ 时，$\mathcal N=\{0\}$ 直接给出 $\mathbf u=0$。对 raw，$\mathbf r^\infty=\mathbf u$，约束残差为 $D\mathbf r^\infty$。对 source，$\mathbf r^\infty=D\mathbf u$，约束残差同样为 $D\mathbf u$。对两种规则，稳态残差全为零等价于 $Z^\top\mathbf h=0$，也等价于 $\mathbf h$ 的每列属于 $\operatorname{col}\Phi$，即存在一个共同算子实现全部有效标签。结论适用于固定顺序的重复访问。

对 raw 且 $P>n$，令 $\varepsilon_{\rm mis}=\|Z^\top\mathbf h\|_F$。由于 $Z$ 的列正交，
$$
\frac{\varepsilon_{\rm mis}}{\sigma_{\max}(M_{\mathcal N})}
\le\|\mathbf r^\infty\|_F
\le\frac{\varepsilon_{\rm mis}}{\sigma_{\min}(M_{\mathcal N})},\qquad
\max_i\|r_i^\infty\|_2\ge
\frac{\varepsilon_{\rm mis}}{\sqrt P\,\sigma_{\max}(M_{\mathcal N})}.
$$
若 $\mathbf y=\Phi W_g^\top$，则 $Z^\top\mathbf h=Z^\top D\Phi W_g^\top$。对任意常数 $\bar\kappa$，可用
$$
\varepsilon_{\rm mis}
\le \|\kappa-\bar\kappa\mathbf 1\|_\infty\|\Phi\|_2\|W_g\|_F
$$
给出上界。若要从 $U_\kappa=Z^\top D\Phi$ 得到正下界，大小由 $W_g^\top$ 在 $\operatorname{row}(U_\kappa)$ 的投影决定，其乘上 $\sigma_{\min}^{+}(U_\kappa)$ 即给出下界。投影为零时目标仍相容。

**来源与状态。** 有效标签和同步行缩放见 S02（TAR-01、TAR-02、TAR-04）。周期公式、相容性和奇异值界为 S08（CMP-02、CMP-03、CMP-04）的既有结果，本轮复核。满行秩边界见 S09 的仿射三周期，独立复核记录见 [proof_review.md](proof_review.md)。

<a id="claim-t1-p6-01"></a>

## T1-P6-01｜固定幅度的全相位稳态公式

**对象。** 取 $\omega=\pi/3$，$x_t=\cos(t\omega+\vartheta)$ 和 $x_{t+1}=x_t-x_{t-1}$。初态为 $x_0=\cos\vartheta,x_1=\cos(\vartheta+\omega)$，故改动初相时幅度保持为 $1$。采用 $z_t=(x_t,x_{t-1})$、$y_t=x_{t+1}$、$\phi_t=(1,z_t/8)^\top$。设 $u=\cos\vartheta$，$v=\cos(\vartheta+\omega)$，$w=v-u$。按下表从上到下访问，然后从首相位开始重访。

| $i$ | $z_i$ | $y_i$ | $\phi_i^\top$ | $\kappa_i$ |
| --- | --- | --- | --- | --- |
| 1 | $(v,u)$ | $w$ | $(1,v/8,u/8)$ | $1+(v^2+u^2)/64$ |
| 2 | $(w,v)$ | $-u$ | $(1,w/8,v/8)$ | $1+(w^2+v^2)/64$ |
| 3 | $(-u,w)$ | $-v$ | $(1,-u/8,w/8)$ | $1+(u^2+w^2)/64$ |
| 4 | $(-v,-u)$ | $-w$ | $(1,-v/8,-u/8)$ | $1+(v^2+u^2)/64$ |
| 5 | $(-w,-v)$ | $u$ | $(1,-w/8,-v/8)$ | $1+(w^2+v^2)/64$ |
| 6 | $(u,-w)$ | $v$ | $(1,u/8,-w/8)$ | $1+(u^2+w^2)/64$ |

令 $a_i=i\omega+\vartheta$。恒等式 $2\cos\omega=1$ 给出指定递推。对任意 $\vartheta$，两坐标 $\cos a_i,\cos(a_i-\omega)$ 决定 $\cos a_i,\sin a_i$，因为 $\sin\omega\neq0$。因此这六个状态对互异，基本周期为 6。自核的统一界为
$$
1+1/128\le \kappa_i\le 1+3/128,
$$
因为 $\cos^2 a_i+\cos^2(a_i-\omega)=1+\tfrac12\cos(2a_i-\omega)$。

**相位变化下的评价空间。** 记 $C_i=\cos(i\omega)$、$S_i=\sin(i\omega)$，$\mathbf 1$ 为六维全一向量。两条输入坐标是 $C,S$ 的线性组合，系数矩阵的行列式为 $\sin\omega$，因此
$$
E=\operatorname{col}\Phi(\vartheta)=\operatorname{span}\{\mathbf 1,C,S\}.
$$
三个方向互相正交且非零，所以对所有 $\vartheta$，$\operatorname{rank}\Phi=3$，左零空间 $\mathcal N=E^\perp$ 及其正交投影固定。令 $q_i=(-1)^i$ 则 $q\in\mathcal N$，且 $y\in E$，其中 $W_g=(0,8,-8)$ 实现原标签。

**第一步，求有效标签在左零空间里的分量。** 对 raw 用 $h_i=\kappa_i y_i$ 并展开三角乘积，
$$
\begin{aligned}
h_i
&=\frac{65}{64}\cos(a_i+\omega)
  +\frac{1}{128}\cos(2a_i-\omega)\cos(a_i+\omega)\\
&=\frac{65}{64}\cos(a_i+\omega)
  +\frac{1}{256}\big[\cos(3a_i)+\cos(a_i-2\omega)\big]\\
&=\frac{259}{256} y_i+\frac{\cos(3\vartheta)}{256}\,q_i .
\end{aligned}
$$
最后一步用 $3\omega=\pi$，所以 $\cos(a_i-2\omega)=-\cos(a_i+\omega)$。于是
$$
\Pi_{\mathcal N}\mathbf h=\frac{\cos(3\vartheta)}{256}\,q,
\qquad
\varepsilon_{\rm mis}=\frac{\sqrt6}{256}|\cos(3\vartheta)|.
$$
在相容点 $\vartheta_0=\pi/6$ 可取 $W_h=(259/256)W_g$，source 在所有相位可用 $W_g$。

**第二步，保留访问顺序并求压缩矩阵在 $q$ 上的作用。** 写 $b_i=z_i/8$。由上表 $b_3=b_2-b_1$、$b_{i+3}=-b_i$、$q_{i+3}=-q_i$，以及 $\sum_{j=1}^3q_jb_j=0$。对 $i=1,\ldots,6$，
$$
(Mq)_i=\sum_{j\le i}q_j+b_i^\top\sum_{j\le i} q_jb_j=\frac{q_i-1}{2}+e_i .
$$
加权部分和 $\sum_{j\le i}q_jb_j$ 在第二个三相与第一个三相相同，故 $e_{i+3}=-e_i$。六维空间中满足这一反对称性的向量组成三维子空间，由 $C,S,q$ 张成。去掉 $E$ 后，$\Pi_{\mathcal N}Mq$ 因此平行于 $q$。又 $\Gamma q=0$ 且 $M+M^\top=D+\Gamma$，故
$$
\frac{q^\top Mq}{q^\top q}
=\frac{q^\top Dq}{2q^\top q}
=\frac{1}{12}\sum_{i=1}^6 \kappa_i
=\frac{65}{128}.
$$
这里 $\sum_i\cos(2a_i-\omega)=0$。因此对所有 $\vartheta$，$\Pi_{\mathcal N}Mq=(65/128)q$。由 CMP-03 的可逆性，解 $\Pi_{\mathcal N}M\mathbf r^\infty=\Pi_{\mathcal N}\mathbf h$、$\mathbf r^\infty\in\mathcal N$ 即得
$$
\boxed{r_i^\infty(\vartheta)=q_i\cos(3\vartheta)/130.}
$$
这是更新前物理残差。对应的 raw 约束残差为 $\kappa_i q_i\cos(3\vartheta)/130$。

**退化条件与幅度边界。** 对指定核和幅度，raw 相容当且仅当 $\vartheta=\pi/6+k\pi/3$（$k\in\mathbb Z$），这些零点均为一阶。上述同一证明也适用于 $x_t=\alpha\cos(t\omega+\vartheta)$、$\phi_i=(1,z_i/s)^\top$ 的任意 $\alpha>0,0<s<\infty$：有效标签的 $q$ 分量系数变为 $\alpha^3\cos(3\vartheta)/(4s^2)$，压缩特征值变为 $(1+\alpha^2/s^2)/2$，故
$$
r_i^\infty=q_i\frac{\alpha^3}{2(s^2+\alpha^2)}\cos(3\vartheta).
$$
任意正幅度和有限正尺度的零点均保持一阶。$\alpha=0$ 时轨迹退化成零固定轨迹，有效标签为零，从 $W_0=0$ 的残差处处为零。单独取 $\alpha=2,s=1,\vartheta=0$ 复得 S09 的 $\pm4/5$。冻结生成器中 $\alpha=2,s=4$ 的整数初态例为 $\pm1/5$。这两例的具体幅度来源与指定的单位幅度、$s=8$ 例各有明确的参数对应。

**来源与状态。** 目标对象与既有回归点见 F00.1、E02、E03，未缩放仿射核的整数例见 S09。全相位闭式及其余项为本轮候选结论，独立复核记录见 [proof_review.md](proof_review.md)。

<a id="claim-t1-p6-02"></a>

## T1-P6-02｜有符号系数、严格余项和配对

对任意实数 $\delta=\vartheta-\pi/6$，
$$
r_i^\infty(\pi/6+\delta)=\frac{(-1)^{i+1}}{130}\sin(3\delta)
=\frac{3(-1)^{i+1}}{130}\delta+R_i(\delta),
\qquad |R_i(\delta)|\le\frac{9}{260}|\delta|^3.
$$
Taylor 定理在零点的二阶展开给出 $|\sin u-u|\le |u|^3/6$，因为三阶导数绝对值至多为一，故上述界在整个实轴成立。$\delta\neq0$ 时相对于线性项的误差至多为 $(3/2)\delta^2$。在 $0<|\delta|<\pi/3$ 内，$\sin(3\delta)$ 与 $\delta$ 同号，所以奇数相位的首项同侧，偶数相位反侧。最近的非零相位根在 $|\delta|=\pi/3$。当 $|\delta|\le0.1$ 弧度，线性项的相对余项至多为 $1.5\%$。

这里特征和标签都随相位改变。$E$ 固定来自两条特征列的可逆旋转表示，$M$ 仍随相位变化。闭式对全部相位成立，因为 $\Pi_{\mathcal N}M(\vartheta)q=(65/128)q$ 对全部相位成立。另一种核对是在相容点微分方程，$M'\mathbf r^\infty$ 因 $\mathbf r^\infty=0$ 消失，$(259/256)\mathbf y'$ 位于固定的 $E$，$\Pi_{\mathcal N}\mathbf h'=-(3/256)q$ 给出同一系数。约束残差的对应一阶系数为 $\kappa_i(\pi/6)(-1)^{i+1}3/130$。按相位顺序，$\kappa(\pi/6)=(259/256,259/256,131/128,259/256,259/256,131/128)$。

**给 T6 的配对。** 取 $\delta\in\{0,\pm0.01,\pm0.04\}$ 弧度，每条轨迹的初态分别由 $x_0,x_1$ 的余弦式生成，共用系统、幅度、核与访问顺序。signed 量统一定义为真值减更新前预测，使用原始 $x$ 单位。$\delta>0$ 时首相位的 raw 稳态为正，依次交替。配对 $-\delta$ 时六相位同幅反号，单位幅度 source 对照全为零。独立复核记录见 [proof_review.md](proof_review.md)。

## 暂态、有限前缀计算与数值核对

| 对象 | 预测误差或差值 | 极限或对照 |
| --- | --- | --- |
| 周期暂态 | $r_{6k+i}-r_i^\infty$ | 固定相位与核，按周期数几何收敛 |
| 固定前缀深度误差 | $v_t^L-v_t^*$ | 固定 $T$，取 $L\to\infty$ 时由层迭代稳定性控制 |
| 稳态物理残差 | $r_i^\infty$ | 长期重复访问各相位，使用原标签单位 |

在固定前缀中 $V^L-V^*=(I-\eta\mathsf A)^L(V^0-V^*)$，实际残差为 $y_t-v_t^L=r_t-(v_t^L-v_t^*)$。例如指定 raw 核取 $\eta=1$，下三角误差矩阵的对角元模至多 $3/128$，对每个固定 $T$ 层求解收敛。在相容点，复算得到第 256 周期与稳态的最大差为 $0.00429655045$。第 256 周期的六相残差与 E03 的记录最大相差 $2.09\times10^{-14}$。E03 的 $\mathtt{limit\_signed}$ 与 $\mathtt{cycle256\_signed}$ 分别对应前述两种时间对象。联合长度和层数则见 T3。

[check_t1.py](verification/check_t1.py) 用周期仿射映射的三维固定点作独立参照，也复算左零空间公式。冻结相容点、零相位以及 $\delta=\pm0.01$ 作为回归点，$\delta=\pm0.04$ 和 $\pm0.003$ 检查未参与推导的两侧扰动。在 $|\delta|=0.04$ 时，算得首相位残差幅度约为 $0.000920863133$，线性余项为 $2.21379\times10^{-6}$，解析上界为 $2.21539\times10^{-6}$。脚本还核对 E03 的第 256 周期、source 的残差单位，以及 S09 的整数对照。余项和相容条件由上面的解析证明保证，精度提升核对用于查出访问次序和读出换算错误。
