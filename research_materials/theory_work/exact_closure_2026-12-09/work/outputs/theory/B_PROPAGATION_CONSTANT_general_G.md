# BP.1 一般实际度量下的最佳一步诱导常数

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）和 chat_3139a9b3-b15e-cc03-a3e0-ecf50b175aaa（在原审查中给出一般度量的接续尾界）。新版另派两位非作者审查。冻结原题 BP.1 的 SHA-256 为 5328a50615fa6d61da95a3025c29edb3b0c5f4db544d6b4f7dc052525f713847。本文补足任意实际度量的同域认证。[守恒圆轨道稿](B_PROPAGATION_CONSTANT.md) 中两份固定物理见证继续适用。

**命题。** 固定真实有界有限频率 AR(2) 轨道、任意实际 \(G\succ0\) 和固定物理读出 \(B\)。状态为相邻拼接，真实标签由 \(B\) 给出，核为原指数 Fock 核。本文使用 matched row 的因果一步矩阵 \(A_T\)。对所有整数 \(T\ge1\) 及所有实块输入，所用范数为 \(\|u\|_*=\max_{1\le t\le T}\sqrt t\|u_t\|_2\)。该范数下最小的全 \(T\) 一步常数为 \(K_*=\sup_{t\ge1}R_t\)，其中 \(R_t\) 见式 (1)。对每个固定系统有 \(R_t\to 3\)。给定可计算的状态系数、实际度量、频率及其精确关系格的可判定成员接口，任意指定的有理精度均可由有限段和无限尾认证 \(K_*\)。单频只需频率有理或无理的正确声明，有理情形给出周期。命题包含周期、共振、直流、负一分量、零幅和全零状态。收敛量词在固定系统内，不要求参数族共享小除数常数。

## 从实际行到统一尾界

设 \(\theta_s=\theta_0+s\alpha\) 为实相位。白化状态 \(w(\theta)=G^{1/2}z(\theta)=\sum_h w_h e^{2\pi i h\cdot\theta}\) 是有限 Fourier 多项式，逐项由真实状态得出。[B2.1 的相位参数化](B2.md) 可用于多频和退化。令 \(m\) 为坐标个数，直流时可加一个零步长坐标。令 \(M=\sum_h\|w_h\|_2\)，\(M_\rho=\sum_h\|w_h\|_2e^{\rho|h|_1}\) 对任意固定 \(\rho>0\)。可以直接对白化前的系数用实际 \(G\) 计算这些范数上界。

把每个实际核行的第 \(s\) 列除以第 \(s\) 个训练自核，得到
\[
q(\theta,\varphi)=\exp\{w(\theta)\cdot w(\varphi)-w(\varphi)\cdot w(\varphi)\},
\quad
D_t=\sum_{s=1}^t q(\theta_t,\theta_s),\quad
A_{ts}=\mathbf 1_{s\le t}q(\theta_t,\theta_s)/D_t.
\]
逐行使用 [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md)，对角上 \(q(\theta_t,\theta_t)=1\)，故
\[
\|I-A_T\|_*=\max_{t\le T}R_t,\qquad
R_t=1-\frac{2}{D_t}+
\frac{\sqrt t}{D_t}\sum_{s=1}^t\frac{q(\theta_t,\theta_s)}{\sqrt s}.
\tag{1}
\]
对任一实现最大值的行，沿一固定实单位向量选择各块的符号等于该行系数符号，每块再除以 \(\sqrt s\)，可取到该值。全 \(T\) 的最小常数因而是 \(\sup_t R_t\)。这个取值论证用于线性算子的一步范数。物理标签引起的层传播由另外的命题控制。

在实际实相位上，\(q\ge q_{\min}:=e^{-2M^2}>0\)。固定任一实查询 \(\theta\)，来源变量在 \(|\operatorname{Im}\varphi_j|\le\rho/(2\pi)\) 上按双线性点积解析延拓，且 \(|q|\le Q_\rho:=e^{M M_\rho+M_\rho^2}\)。逐坐标把 Fourier 积分沿衰减方向移动，得来源系数 \(|\widehat q_h(\theta)|\le Q_\rho e^{-\rho|h|_1}\)。幂级数、轮廓移位和界均作用于该固定查询，常数对所有查询相同。绝对可和系数保证实相位上的 Fourier 表达一致收敛。

设 \(\mathcal L=\{h\in\mathbb Z^m:h\cdot\alpha\in\mathbb Z\}\)。在 \(\theta_0+\overline{\mathbb Z\alpha}\) 上，Haar 均值 \(d(\theta)\) 保留 \(\mathcal L\) 中全部角色的值 \(\widehat q_h(\theta)e^{2\pi i h\cdot\theta_0}\)。因为非平凡角色的 Haar 积分由平移不变性为零，且一致绝对收敛准许求和积分交换，中心化 \(q(\theta,\theta_s)-d(\theta)\) 只含 \(h\notin\mathcal L\) 的角色。两侧频率都保留。令 \(r=e^{-\rho}\)、\(S_\rho=(1+r)/(1-r)\)，对任意整数 \(P\ge0\)，取
\[
B_P=\sum_{\substack{|h|_\infty\le P\\ h\notin\mathcal L}}
\frac{Q_\rho e^{-\rho|h|_1}}{|\sin(\pi h\cdot\alpha)|},
\qquad
\tau_P=\frac{2m Q_\rho r^{P+1} S_\rho^{m-1}}{1-r}.
\]
\(\tau_P\) 由某个坐标超出盒子的并集及各坐标几何和得到，覆盖全部盒外非平凡角色。盒内每个角色沿任意连续时间段的和绝对值至多 \(1/|\sin(\pi h\cdot\alpha)|\)，由等比和分子至多 2 得到。令 \(S_t=\sum_{s=1}^t s^{-1/2}\)。Abel 求和用 \(s^{-1/2}\) 的非负权差加终点权，合计为 1，所以盒内加权和同样至多 \(B_P\)。盒外普通和与加权和分别至多 \(t\tau_P\) 和 \(S_t\tau_P\)。这些界允许之后把实查询取成 \(\theta_t\)。

记 \(D_t=td(\theta_t)+E_t\)，加权分子为 \(d(\theta_t)S_t+F_t\)。上述证明给 \(|E_t|\le B_P+t\tau_P,\ |F_t|\le B_P+S_t\tau_P\)。由于 \(D_t\ge tq_{\min}\) 及 \(S_t\le2\sqrt t\)，直接相减得
\[
\left|\frac{\sqrt t\sum_{s\le t}q(\theta_t,\theta_s)/\sqrt s}{D_t}
-\frac{S_t}{\sqrt t}\right|
=\frac{|\sqrt t F_t-S_t E_t/\sqrt t|}{D_t}
\le \frac{3B_P}{q_{\min}\sqrt t}+\frac{4\tau_P}{q_{\min}}.
\]
积分比较给 \(2\sqrt{t+1}-2\le S_t\le 2\sqrt t-1\)，故
\[
|R_t-3|\le
\frac{2+3B_P/q_{\min}+2/q_{\min}}{\sqrt t}
+\frac{4\tau_P}{q_{\min}} .
\tag{2}
\]
对于固定的 \(P\)，每个保留分母皆非零，故 \(B_P\) 有限。先令 \(t\) 趋无穷，再令 \(P\) 趋无穷，得到极限。若轨道实际周期为 \(p\)，也可用长度 \(p\) 的精确行均值，中心化序列任一段的和仅剩不足 \(p\) 项，取盒外尾为零并用 \(p\sup |q-d|\) 替换 \(B_P\)。全零及常值轨道有 \(q=1\)，由 (1) 即得极限且 \(K_*=3\)。

## 有限认证和最优性

给有理 \(\epsilon>0\)，用向外区间选 \(P\) 使 \(4\tau_P/q_{\min}<\epsilon/2\)。对余项分子 \(2+3B_P/q_{\min}+2/q_{\min}\) 取有理上界 \(C\)。每个有限分母严格为正，有效输入下逐次细化区间终会取得正下界。取 \(T=\max(1,\lceil(2C/\epsilon)^2\rceil)\) 即控制所有 \(t>T\)。对 \(1\le t\le T\) 依据实际物理核和 (1) 做外向区间运算，各宽度至多 \(\epsilon\)。所有分母严格正，且有限的原核与正平方根可逐步求值，故有限段也终止。分别记所有下、上端点的最大值为 \(L,U\)。极限提供下界 3，于是
\[
\max(3,L)\le K_*\le\max(3+\epsilon,U),\qquad
\max(3+\epsilon,U)-\max(3,L)\le\epsilon.
\]
若存在 \(R_t>3\)，终将有一个有限证书能检出。由 \(R_t\to3\)，在 \(K_*>3\) 时实际最大值在有限行取得。包围算法认证任意给定精度，不假定可判定一般可计算实参数上的精确等号。精确关系本身是分支输入。解析全域极限无需这一可计算性假设。

## 不守恒实际度量的精确见证

同一真实 \(x_{t+1}=-x_{t-1},\,x_0=1,x_1=0\)，令 \(z_t=(x_t,x_{t-1})\)、\(B=(0,-1)\) 及 \(G=\operatorname{diag}(\log 2,\log 4)\)。物理标签 \(y_t=-x_{t-1}\)。自核随两轴交替，且相邻滞后的 \(q(\theta_2,\theta_1)=1/4,\ q(\theta_3,\theta_2)=1/2\) 不等。按距离 \(k=t-s\) 从查询行往回的完整周期分别为
\[
(1,1/2,1/16,1/2)\quad (t\text{ 奇}),\qquad
(1,1/4,1/4,1/4)\quad (t\text{ 偶}).
\]
令 \(d\) 为各自行均值，\(P(j)\) 是从 \(k=0\) 起的 \(j\) 项中心化前缀和，延拓为四周期。奇数行为 \(d=33/64\)、\(P(1),P(2),P(3)=(31,30,1)/64\)，偶数行为 \(d=7/16\)、前三项为 \((9,6,3)/16\)。于是所有 \(P(j)\ge0\)，实际 \(t\) 总有 \(P(t)\le d\)。\(D_t=td+P(t)\)。从来源槽 \(s=1\) 到 \(a\le t\) 的中心化和等于 \(P(t)-P(t-a)\le P(t)\)。对来源权 \(s^{-1/2}\) Abel 求和，故 \(F_t\le P(t)\)。由 (1) 和 \(S_t\le2\sqrt t-1\) 有
\[
R_t\le 3-2/D_t-(1-P(t)/d)/\sqrt t<3 .
\]
结合极限，该非守恒度量的固定系统有精确 \(K_*=3\)。原守恒圆轨道近共振见证给另一个固定系统 \(R_{36}\ge1793741/514125>3\)，由此否定所有合法单频都取 3。两套见证的真实 AR(2) 标签和实际读出分别保持各自系统固定。
