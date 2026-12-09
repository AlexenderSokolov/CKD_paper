# T3｜真实标签的有限深度与长度

给定可见前缀 $x_0,\ldots,x_T$，位置 $t$ 用 $z_t=(x_t,x_{t-1})$ 和严格过去的真实标签 $y_s=x_{s+1}$（$s<t$）。末位输出 $v_T^{(L)}$ 预测 $y_T=x_{T+1}$。这里采用标量状态、零预测初值和求解步长 $\eta=1$。令 $K_T$ 为包含单位对角的 source 因果矩阵，$D_Z=\operatorname{diag}(Z_t)$，$Z_t=\sum_{s\le t}(K_T)_{ts}$。source 取 $A=K_T$，matched row 取 $A=D_Z^{-1}K_T$。matched row 的正头首个值为零，权重取等于负头的当前自权重 $1$，其余正头权重依次放在移位后的标签上，因而两头的分母都为 $Z_t$。

写 $A_{<}$ 为严格下三角部分，更新和固定点分别为

$$
V^{(\ell+1)}=(I-A)V^{(\ell)}+A_{<}Y,
\qquad AV^*=A_{<}Y,\qquad V^{(0)}=0.
$$

末行 $y_T$ 可在计算时任意填充，评估时用实际真值。对 matched row，方程两侧都左乘 $D_Z^{-1}$，所以两种更新的固定点相同。设 $M=I-A$，同一末位的三个有符号误差及其关系为

$$
\underbrace{\widehat v_T^{(L)}-y_T}_{\text{实现的真实预测误差}}
=\underbrace{\widehat v_T^{(L)}-v_T^{(L)}}_{\text{同层实现误差}}
+\underbrace{e_T^\top M^L(-V^*)}_{\text{末位求解误差}}
+\underbrace{v_T^*-y_T}_{\text{固定点偏差}}.
$$

帽号表示指定实现中的有限精度输出，$e_T$ 为末坐标基向量。$\|M^L\|_2$ 对所有初始误差方向取上确界。实际项 $e_T^\top M^L(-V^*)$ 使用给定轨迹和初值，以下直接求它或它与固定点偏差的和。固定 $T$ 增加 $L$、固定 $L$ 增加 $T$ 及用 $L(T)$ 一起增长，均分别给出量词。数据时间上的在线恢复见 T4。

<a id="claim-dep-01"></a>

## DEP-01

**Source 常值 A5｜逐层复核。** 在共享族中取 $d=1,Q=1,a=1,|\tau|<1$，系统为 $x_{t+1}=x_{t-1}$。取常值 $x_t=\alpha=[2(1+\tau)]^{-1/2}$，则 $z_t^\top G_\tau z_t=1$。温度 $\beta=1$ 时，每个可见来源权重均为 $1$。固定点方程的第 $t$ 行是 $\sum_{s\le t}v_s^*=\sum_{s<t}\alpha$，相邻行相减给出 $v^*_1=0$、$v_t^*=\alpha$（$t\ge2$）。

令 $N=K_T-I$。$N$ 的每个严格下三角元素为 $1$。对 $t\ge2$，$[N^L(0,1,\ldots,1)^\top]_t$ 计数从 $t$ 出发的 $L$ 个严格递减索引，均取自 $\{2,\ldots,t-1\}$，故为 $\binom{t-2}{L}$，取 $L>t-2$ 时为零。由 $M=-N$ 得到

$$
v_T^{(L)}-y_T=(-1)^{L+1}\alpha\binom{T-2}{L}
\qquad(T\ge2,\ L\ge0).
$$

$T=1$ 时输出恒为零，偏差恒为 $-\alpha$。固定 $T\ge2$ 的零初值在 $L=T-1$ 首次到达全前缀固定点。任意初值有 $N^T=0$，因此 $T$ 层足够到固定点。固定 $L\ge1$ 延长前缀时，实际预测误差幅值的首项为 $\alpha T^L/L!$。例如 $T=64,L=31,\alpha=1$ 的误差幅值为 $465428353255261088$。

此处复核 S05 §5.7、S09 B.6、R04 §2 的已知闭式。精确矩阵更新的核对见 `T3-A5-source`，原双头与覆写的中间精度及终点见 T2-FP-03。

<a id="claim-dep-02"></a>

## DEP-02

**Matched row 常值 A5｜实际标签和最坏方向。** DEP-01 的同一合法轨迹在 matched row 下有 $A=C$，其中 $C_{ts}=\mathbf1_{s\le t}/t$。固定点相同，而零初值第 1 层为 $v_T^{(1)}=\alpha(T-1)/T$，真实误差为 $-\alpha/T$（对所有 $T\ge1$）。对 $T\ge2$，任意 $L\ge1$ 的真实误差为 $\alpha[(I-C)^Le_1]_T$，因为 $V^*=\alpha(\mathbf1-e_1)$ 且 $(I-C)\mathbf1=0$。

$M=I-C$ 的对角元为 $1-1/t$。当 $t>s$，第 $t$、$s$ 行的内积为 $(s-1)/(ts)-(1-1/s)/t=0$，第 $t$ 行平方范数为 $(1-1/t)^2+(t-1)/t^2=1-1/t$。于是

$$
\rho(M)=1-1/T,\qquad \|M\|_2=\sqrt{1-1/T},\qquad
\|M^L\|_2\ge (1-1/T)^L.
$$

最后一个下界用 $Me_T=(1-1/T)e_T$。把 $L=1$ 代入，最坏方向下界随 $T$ 增大趋于 $1$，同时 A5 的实际末位误差趋于零。这里复核 S05 §5.7、R04 §3，精确有理核对见 `T3-A5-row`。

<a id="claim-dep-03"></a>

## DEP-03

**合法交替轨迹｜复核 R04 的固定深度结论。** 仍取 $d=1,Q=1,a=1,|\tau|<1$，取 $x_t=(-1)^t b_\tau$、$b_\tau=[2(1-\tau)]^{-1/2}$，因而 $x_{t+1}=x_{t-1}$ 且 $z_t^\top G_\tau z_t=1$。由 $z_t=(-1)^{t-s}z_s$，温度 $\beta=1$ 下的 source 核在同相为 $1$，异相为 $c=e^{-2}$。$Z_t=\lceil t/2\rceil+c\lfloor t/2\rfloor$。matched row 的负头包含当前预测，正头的当前同相自权重完全由零边界占据。$y_t=(-1)^{t+1}b_\tau$，其中计算时只使用严格过去的 $y_s$。

令 $S=\operatorname{diag}((-1)^{t+1})$、$\widetilde A=SAS$、$\widetilde M=I-\widetilde A$、$u_t^{(\ell)}=v_t^{(\ell)}/y_t$。令

$$
\lambda=\frac{1-c}{1+c}=\tanh(1),\qquad q=1-\lambda=\frac{2c}{1+c}.
$$

实际行增益 $\gamma_t=(\widetilde A\mathbf1)_t$ 等于

$$
\frac{\lceil t/2\rceil-c\lfloor t/2\rfloor}{Z_t}
=\lambda+\frac{q\,\mathbf1_{t\ \text{奇}}}{Z_t}.
$$

按 R04 的归纳思路，若 $u_t^{(L)}\to b_L$，则 $(\widetilde A(U^{(L)}-b_L\mathbf1))_t\to0$。确实，前 $J$ 项的系数绝对值均不超过 $1/Z_t$，固定 $J$ 后这些项趋零。取 $J$ 使余下各项 $|u_s^{(L)}-b_L|$ 小于给定 $\epsilon$，系数绝对值行和为 $1$，故尾和幅值不超过 $\epsilon$。

于是 $U^{(L+1)}=\widetilde M U^{(L)}+\widetilde A\mathbf1-(1/Z_t)_{t=1}^T$ 给出 $b_{L+1}=q b_L+\lambda$，$b_0=0$。每个固定的 $L\ge0$ 都有

$$
\lim_{T\to\infty} \frac{v_T^{(L)}}{y_T}=1-q^L,
\qquad
\lim_{T\to\infty}\frac{|v_T^{(L)}-y_T|}{b_\tau}=q^L>0.
$$

每个有限计算的第 $t$ 行只用不超过 $t$ 的位置，因此证明中的 $u_t^{(L)}$ 独立于截断长度 $T\ge t$。$\lambda,q$ 与 $\tau$ 无关，绝对误差需乘 $b_\tau$。这是 R04 §3、F00.2 的既有固定 $L$ 候选的复核，单层的交替例与 DEP-02 的常值例给出不同极限。固定 $L$ 的长度核对见 `T3-alt-fixed-L`。

<a id="claim-dep-04"></a>

## DEP-04

**交替轨迹｜有限式、固定点与受控余项。** 沿用 DEP-03。对实际有符号相对真误差 $r_t^{(L)}=u_t^{(L)}-1$，有 $r^{(0)}=-\mathbf1$ 和

$$
r^{(\ell+1)}=\widetilde M r^{(\ell)}-(1/Z_t)_{t=1}^T.
$$

记 $r^{(L)}=-q^L\mathbf1+R^{(L)}$。因为 $(\widetilde M\mathbf1)_t=q-q\,\mathbf1_{t\,\text{奇}}/Z_t$，由上式直接得到对所有 $T\ge1,L\ge0$ 的有限恒等式

$$
\begin{aligned}
h_t^{(j)} &= \frac{q^{j+1}\mathbf1_{t\,\text{奇}}-1}{Z_t},\\
R^{(L)} &= \sum_{j=0}^{L-1}\widetilde M^{L-1-j}h^{(j)},\\
r_T^{(L)} &= -q^L+R_T^{(L)}.
\end{aligned}
$$

$L=0$ 的和定义为空。边界 $T=1$ 上，$\widetilde M=0$，恒有 $r^{(L)}_1=-1$。有限式保留奇偶效应，且各项只需要显式的两相权重。

固定点的有符号相对偏差可以单独求出。令 $d_t=1-v_t^*/y_t$，则 $SK_TSd=\mathbf1$，因为在 source 方程中已知标签侧正好去掉单位对角项。首行给 $d_1=1$，第二行给 $d_2=1+c$。对任何 $t\ge3$ 用第 $t$ 行减第 $t-2$ 行，同相的重叠系数抵消，得到 $d_t-cd_{t-1}=0$。所以

$$
d_T=\begin{cases}1,&T=1,\\ (1+c)c^{T-2},&T\ge2.\end{cases}
\qquad
\frac{v_T^*-y_T}{y_T}=-d_T,qquad
\frac{v_T^{(L)}-v_T^*}{y_T}=-q^L+R_T^{(L)}+d_T.
$$

例如 $T=2$ 的固定点与真值符号相反，偏差幅值为 $(1+c)b_\tau$。此处第 $T$ 行使用 $y_T$ 只是为表示已经确定的 $v_T^*$ 和实际真值的差。对每个固定 $T$，$M$ 的对角元为 $1-1/Z_t\in[0,1)$，因此 $M^L\to0$，而真实预测误差随 $L\to\infty$ 趋于带偏差的固定点误差。对 $T\to\infty$，该固定点偏差指数衰减。

对有限和的控制使用加权范数 $\|w\|_{\alpha,T}=\max_{1\le t\le T}t^\alpha|w_t|$，矩阵范数取对应的诱导范数。有 $Z_t\ge t/2$、$|h_t^{(j)}|\le1/Z_t\le2/t$，且 $\widetilde M$ 的对角元绝对值至多 $1$，其严格下三角元素绝对值至多 $2/t$。用 $H_n=\sum_{s=1}^n1/s$（$H_0=0$），得到

$$
\|\widetilde M\|_{1,T}\le 1+2H_{T-1},\qquad
|R_T^{(L)}|\le \frac{2}{T}\sum_{j=0}^{L-1}(1+2H_{T-1})^j.
$$

对每个固定 $L\ge1$，右侧为 $O_L((1+\log T)^{L-1}/T)$，常数只依赖 $L$。允许 $L$ 增长时，采用 $\alpha=1/2$。由于 $\sum_{s<t}s^{-1/2}\le 2\sqrt t$，得到

$$
\|\widetilde M\|_{1/2,T}\le 5,\qquad
\|h^{(j)}\|_{1/2,T}\le 2,\qquad
|R_T^{(L)}|\le \frac{5^L-1}{2\sqrt T}.
$$

两个余项界对各自式中所有 $T,L$ 都成立。以其中任一右侧为 $B_{T,L}$，实际末位满足

$$
\max(0,q^L-B_{T,L})\le \frac{|v_T^{(L)}-y_T|}{b_\tau}
\le q^L+B_{T,L}.
$$

下界使用合法交替二阶标签、零初值和指定末位。证明只需加权行绝对值求和，可直接用于本轨迹的有限层检查。核对见 `T3-alt-fixed-T` 与 `T3-alt-fixed-L`。这是本轮新推导。

<a id="claim-dep-05"></a>

## DEP-05

**一条联合增长的深度选择。** 对 DEP-03 的同一轨迹及更新，给定相对真误差容差 $0<\varepsilon<1$，可先取

$$
L=\left\lceil\frac{\log(2/\varepsilon)}{|\log q|}\right\rceil,
\qquad T\ge \left(\frac{5^L-1}{\varepsilon}\right)^2.
$$

则 $q^L\le\varepsilon/2$ 且 $|R_T^{(L)}|\le\varepsilon/2$，故实际末位误差至多 $b_\tau\varepsilon$。一个随 $T$ 的选择是

$$
L(T)=\left\lfloor\frac{\log T}{4\log5}\right\rfloor,
\qquad \theta=\frac{|\log q|}{4\log5}.
$$

对每个整数 $T\ge1$ 有

$$
\frac{|v_T^{(L(T))}-y_T|}{b_\tau}
\le q^{-1}T^{-\theta}+\frac12 T^{-1/4}.
$$

因为 $5^{L(T)}\le T^{1/4}$，余项上界为 $T^{-1/4}/2$。同时 $q^{L(T)}$ 介于 $T^{-\theta}$ 和 $q^{-1}T^{-\theta}$。$q=2/(1+e^2)>1/5$，所以 $\theta<1/4$，从而 $|R_T^{(L(T))}|/q^{L(T)}\to0$。这条路径上实际相对真误差为 $q^{L(T)}(1+o(1))$。给定 $q^k<\varepsilon<q^{k-1}$ 且 $k\ge1$，固定 $L$ 的极限还表明对所有充分大的 $T$，最小可达深度为 $k$。这是因为 $L=0,\dots,k$ 的有限个误差各自收敛，且各极限都与容差严格分离。

余项界给出明确的充分深度和长度，未求最优的联合增长常数。该结论用于指定 matched row CKD。普通 Transformer 的注意力与前馈层允许其他计算路径，其深度结论需由单独假设或实验给出。核对见 `T3-alt-joint`。

## 数值核对与独立复核范围

`verification/check_t3.py` 使用固定输入，$\tau=-1/2$ 的常值 A5 和 $\tau=1/2$ 的交替轨迹均有单位幅值。A5 用整数或有理数逐层核对。交替例以 $e^{-2}$ 的有理 Taylor 夹逼和外向舍入的定点区间算术计算精确实数层的末位包络，另以独立相位递推求固定点。扫固定 $T$、固定 $L$ 和一个联合路径上的小规模前缀。每个采样点记录同层实现误差、末位求解误差、固定点偏差和真预测误差。binary64 对照使用确定性的逐层相位前缀求和，另以同一 binary64 核权重的精确算术层作为参照，分出运算误差和核权重表示误差。T2-FP-01 与 T2-FP-03 提供原双头及严格过去覆写的独立数值接口，二者有各自的舍入次序。复核人及状态见 `proof_review.md`。

五组共 30 个采样点均通过。下表按所列精度显示有符号末位误差，待比较的极小值保留在完整区间记录中。交替例在 $T=12$ 从 $L=2$ 到 $L=4$，真误差幅值随层数增加而增大。

| 轨迹与更新 | $T,L$ | binary64 运算误差 | 精确层至固定点 | 固定点至真值 | 精确层至真值 |
|---|---:|---:|---:|---:|---:|
| A5 source | 64, 31 | $-33$ | $465428353255261088$ | $0$ | $465428353255261088$ |
| A5 source | 64, 63 | $0$ | $0$ | $0$ | $0$ |
| A5 matched row | 64, 1 | $0$ | $-1/64$ | $0$ | $-1/64$ |
| 交替 matched row | 12, 2 | $-5.13\cdot10^{-17}$ | $0.0689235$ | $2.34\cdot10^{-9}$ | $0.0689235$ |
| 交替 matched row | 12, 4 | $-2.08\cdot10^{-16}$ | $-0.0751106$ | $2.34\cdot10^{-9}$ | $-0.0751106$ |
