# 07｜Attention 实现与深度

← [06｜预测与算子恢复](06_recovery.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [08｜实验与后续研究](../experiments/README.md) →

一次 source CKD 更新可以由两个显式指数注意力头实现：一个头累加当前预测，另一个头读取已观察标签。将这层更新重复，就把三角固定点方程变成网络的深度迭代。

本页依次给出输入与分数、完整双头构造、row-softmax 的分母匹配，以及固定前缀的深度收敛。最后用共享几何连接下一状态预测，并用 A5 常值轨迹说明精确终止所需的深度怎样随前缀变化。



<a name="imp-01"></a>

## IMP-01｜因果更新、指数分数与归一化

位置 $t$ 已观察 $x_0,\ldots,x_t$，输入为 $p_t=(x_t,x_{t-1})\in\mathbb R^{2d}$，待预测目标为 $y_t=x_{t+1}\in\mathbb R^d$。第 $\ell$ 层的预测槽是 $v_t^{(\ell)}$。固定长度 $T$ 时，把所有槽组成 $v^{(\ell)}\in\mathbb R^{T\times d}$。原稿 CKD 更新为

$$
v_t^{(\ell+1)}=v_t^{(\ell)}-\eta\sum_{s\le t}A_{ts}\bigl(v_s^{(\ell)}-\mathbf1_{s<t}y_s\bigr).
$$

标签只在 $s<t$ 时进入更新，保证下一状态预测的因果性。下三角系统的固定点记为 $v^*$；沿位置递推的核算子记为 $W_t$。IMP-07 将它们对应的深度误差、预测误差和算子误差放在同一关系中。

本页的实现核是 $K_G(p,q)=\exp(p^\top Gq)$，$G\succ0$，取任一固定 $R$ 满足 $R^\top R=G$。令 $\lambda_s=\log\kappa_s=p_s^\top Gp_s$，则 source 矩阵与分数为

$$
L_{ts}=\mathbf1_{s\le t}\exp(p_t^\top Gp_s-\lambda_s),\qquad
\widetilde h_{ts}=p_t^\top Gp_s-\lambda_s,\qquad L_{tt}=1.
$$

自核对数记为 $\lambda_s$，对应原稿的 $\ell_s$；层数仍记为 $\ell$。

| 名称 | 实际矩阵或规则 | 何处会影响结论 |
|---|---|---|
| raw kernel CKD | $A_{ts}=\mathbf1_{s\le t}K_G(p_t,p_s)$ | 固定点拟合缩放目标 $\kappa_ty_t$ |
| source-only CKD | $A=L$，只除以来源自核 | 固定点目标回到 $y_t$；对角为 1 |
| source 再做 row-normalization | $\overline L=D_Z^{-1}L$，$Z_t=\sum_{s\le t}L_{ts}$ | 同固定点，有限层轨迹改变 |
| unnormalized exponential head | 直接对 $e^{q^\top k}$ 加权求和，无 softmax 分母 | 可配置 raw 分数或 source-corrected 分数 |


<a name="imp-02"></a>

## IMP-02｜两个头精确实现一次 source 更新

给定当前 pair、前一 pair、自核对数、已观察值、边界槽和预测槽的 exact prepared tokens，两个共享查询的指数头可精确实现一次 source CKD 更新。负头累加当前预测，正头将已观察标签向前重索引；将两头输出加到预测槽，得到

$$
v_t^{(\ell)}-\eta\sum_{s\le t}L_{ts}v_s^{(\ell)}+\eta\sum_{s<t}L_{ts}y_s.
$$

Q/K/V 只需线性读出已经准备好的槽。下面给出完整 token、边界和参数构造，再逐项验证输出。


<a name="imp-02-proof-1"></a>

<details>
<summary>完整构造：prepared token、边界与 Q/K/V</summary>


### token 的静态槽与预测槽

位置 $s>1$ 的静态内容至少允许线性读出 $p_s,p_{s-1},x_s,\lambda_s,\lambda_{s-1},1$，另含可更新的预测槽 $v_s^{(\ell)}$。位置 $s=1$ 把 shifted-key 槽和 shifted-value 槽预置为零，作为起始边界。当前 pair 与前一 pair 都是已观察数据；$\lambda_s$ 是 token 级二次型预处理。

若原始输入只有 $p_s$，取得 $p_{s-1}$ 需要一次因果延迟/复制或额外准备层。这些因果预处理属于 token 准备步骤；二次型、复制和边界槽取精确值时，以下构造逐层成立。近似预处理对应额外的实现误差。

一种宽度充分的 token 写法如下。令 $b_s=\mathbf1_{s>1}$，对 $s=1$ 直接准备零的移位槽，而不先计算不存在的历史再乘零：

$$
e_s^{(\ell)}=
\bigl(p_s,\;b_sp_{s-1},\;b_sx_s,\;\lambda_s,\;b_s\lambda_{s-1},\;1,\;v_s^{(\ell)}\bigr)
\in\mathbb R^{6d+3}.
$$

这里 $b_sp_{s-1}$ 和 $b_s\lambda_{s-1}$ 只是对准备后槽值的记号。所有位置共享同一组线性 Q/K/V 选择矩阵：从第二块和第五块读正头的键，从第三块读正头的值，从第一、第四块读负头的键，最后一块是唯一动态槽。边界处理因此由输入槽实现，全部位置共享同一套参数。这里给出宽度 $6d+3$ 的充分构造；合并重复分量还可研究更窄的实现。

两个头共享查询，因果掩码均允许实际 token 位置 $s\le t$：

$$
q_t^- =q_t^+=(Rp_t,1),\qquad
k_s^-=(Rp_s,-\lambda_s),\qquad a_s^-=-\eta v_s^{(\ell)}.
$$

$$
k_s^+=(Rp_{s-1},-\lambda_{s-1}),\qquad a_s^+=\eta x_s\quad(s>1);
\qquad k_1^+=0,\quad a_1^+=0.
$$

这些就是 Q/K/V 映射：$Q$ 选择并线性变换当前 pair，加常数 1；$K^-$ 选择当前 pair 与负自核对数；$K^+$ 选择已经准备好的前一 pair 与前一负自核对数；$V^-$ 选择预测槽乘 $-\eta$，$V^+$ 选择观察槽乘 $\eta$。只有预测槽接收两头之和的残差更新，其他静态槽保持原值。标准实现若内置 $1/\sqrt{d_k}$，须将该因子吸收入固定 Q/K 缩放，使实际送入指数的分数仍恰为 $\widetilde h$。


</details>



<a name="imp-02-proof-2"></a>

<details>
<summary>完整证明：两头重索引与 direct/lifted 对应</summary>


负头的内积为

$$
(q_t^-)^\top k_s^-=(Rp_t)^\top Rp_s-\lambda_s=p_t^\top Gp_s-\lambda_s=\widetilde h_{ts}.
$$

因此无行归一化的负头输出是 $-\eta\sum_{s\le t}L_{ts}v_s^{(\ell)}$。正头在实际 token $s>1$ 的分数对应来源 $j=s-1$，而值 $x_s=y_j$。换指标得到

$$
\sum_{s=2}^{t}e^{(q_t^+)^\top k_s^+}a_s^+
=\eta\sum_{j=1}^{t-1}\exp(p_t^\top Gp_j-\lambda_j)y_j
=\eta\sum_{j<t}L_{tj}y_j.
$$

边界 token 的值为零，所以它不改变无分母加权和。把两头结果加到原预测槽，正好是

$$
v_t^{(\ell)}-\eta\sum_{s\le t}L_{ts}v_s^{(\ell)}+\eta\sum_{s<t}L_{ts}y_s.
$$

这就是 $A=L$ 的 CKD。特别地，$t=1$ 时正头只看到零边界；$t=2$ 时仅引入已知 $x_2=y_1$，满足当前目标 $y_2=x_3$ 的因果掩码要求。

lifted 版本把负值改为 $-\eta u_s^{(\ell)}\in\mathbb R^{2d}$，把正值改为 $\eta z_s$；因 $\Pi_xz_s=x_s$，对值映射施加 $\Pi_x$ 就得到上述 direct 构造。若 $v^0=\Pi_xu^0$，逐层归纳给出 $v^{(\ell)}=\Pi_xu^{(\ell)}$。逐层等价采用同一 scalar attention matrix、同一步长和匹配初值。


</details>



<a name="imp-03"></a>

## IMP-03｜匹配分母使 row-softmax 保留固定点

负头分母为 $Z_t^-=\sum_{s\le t}e^{\widetilde h_{ts}}$；正头移位后只含 $s<t$ 的真实来源，还包括边界质量 1，所以

$$
Z_t^+=1+\sum_{s<t}e^{\widetilde h_{ts}}=Z_t^-,
$$

等号依赖 $\widetilde h_{tt}=0$。两个分母相同后，双头之和实现 $A=\overline L=L/Z_t$。这一匹配由零分数边界质量与精确自核对数共同保证。

正行缩放保持三角系统的固定点，并改变有限层的误差矩阵。两位置例子可以精确看到这一差异。


<a name="imp-03-proof-1"></a>

<details>
<summary>完整计算：raw 分数与 source 分数的边界分母</summary>


**raw 分数的分母。** 若取消分数里的 $-\lambda_s$，则负头分母是 $\kappa_t+\sum_{s<t}K_G(p_t,p_s)$；固定零分数边界的正头分母却是 $1+\sum_{s<t}K_G(p_t,p_s)$。当 $\kappa_t\ne1$ 时不相等。因此这套零分数边界实现的是 source-corrected row-softmax。无分母 raw 指数求和也可按两头重索引实现，其矩阵与目标对应 IMP-01 的 raw 规则。


</details>



<a name="imp-03-proof-2"></a>

<details>
<summary>完整证明：同固定点与不同有限层输出</summary>


令 $A_{<}$ 为 $A$ 的严格下三角部分。固定点满足 $Av^*=A_{<}y$。若 $D$ 是正对角矩阵，则 $(DA)_{<}=DA_{<}$，于是

$$
DAv^*=DA_{<}y\quad\Longleftrightarrow\quad Av^*=A_{<}y.
$$

所以正行缩放不改变固定点，但迭代误差矩阵从 $I-\eta A$ 变成 $I-\eta DA$，有限深度输出一般不同。

取 $T=2$，$L=\begin{pmatrix}1&0\\c&1\end{pmatrix}$，$c>0$，首个已知目标为 $u$，$v^0=0$，$\eta=1$。固定点为 $(0,cu)^\top$。对 source-only，$(I-L)^2=0$，两层误差为零。对 row-normalized，第二行对角是 $1/(1+c)$，初始误差第二项为 $-cu$，故

$$
[v^{(2)}_{\overline L}-v^*]_2=-cu\left(\frac{c}{1+c}\right)^2=-\frac{c^3u}{(1+c)^2}.
$$

只要 $cu\ne0$，两层仍不精确。这个精确例子展示了同固定点的两种迭代在有限层输出上的差异；固定 $T$ 的继续加深由 IMP-04 控制。


</details>


引入温度后，若实际指数是 $e^{\widetilde h/\vartheta}$，则通常得到 $L^{(\vartheta)}\ne L$。它的对角仍为 $1$，非对角权重则由温度决定。实现原 $L$ 时，Q/K 缩放应使最终指数分数等于 $\widetilde h$。


<a name="imp-04"></a>

## IMP-04｜固定前缀的深度收敛与幂零终止

固定 $T$，$A\in\mathbb R^{T\times T}$ 下三角且 $A_{tt}>0$。因此 $A$ 可逆，三角固定点 $v^*=A^{-1}A_{<}y$ 唯一。若

$$
\max_{t\le T}\lvert1-\eta A_{tt}\rvert<1,
$$

则 $\ell\to\infty$ 时 $v^{(\ell)}\to v^*$。对 source-only 的 $A=L$，任意 $0<\eta<2$ 满足谱条件；当 $\eta=1$ 时，$\ell\ge T$ 精确到固定点。对本页正指数核的 $\overline L$，对角 $1/Z_t\in(0,1]$，固定 $T$ 时同样可用 $0<\eta<2$。


<a name="imp-04-proof-1"></a>

<details>
<summary>IMP-04-P｜误差矩阵、谱条件与幂零终止的完整证明</summary>


将更新写成 $v^{(\ell+1)}=(I-\eta A)v^{(\ell)}+\eta A_{<}y$。固定点满足 $Av^*=A_{<}y$；两式相减，令 $e^{(\ell)}=v^{(\ell)}-v^*$，得到

$$
e^{(\ell+1)}=(I-\eta A)e^{(\ell)},\qquad e^{(\ell)}=(I-\eta A)^\ell e^{(0)}.
$$

矩阵 $M=I-\eta A$ 下三角，其全部特征值为 $1-\eta A_{tt}$。上述条件保证 $\rho(M)<1$。有限维 Jordan 分解中，每个 Jordan 块的幂是有限次多项式因子乘 $\lambda^\ell$；因 $\lvert\lambda\rvert<1$，每项趋零，故 $M^\ell\to0$，从而每个输出坐标的误差趋零。

对 $A=L$，对角全为 1，谱条件化为 $\lvert1-\eta\rvert<1$。若 $\eta=1$，$M=I-L$ 严格下三角。$M^k$ 的非零项必须对应长度 $k$ 的严格递减指标链；长度 $T$ 的链在 $T$ 个指标中不存在，所以 $M^T=0$。于是任意初始预测槽在 $T$ 层后都精确达到 $v^*$。

上述幂零结论采用精确算术。非正规的下三角矩阵可出现暂态放大，收敛常数也可能依赖前缀长度；数值实现需结合浮点误差和分数扰动评估。

对 $\overline L$，$M_{tt}=1-\eta/Z_t$。固定 $T$ 时谱半径小于 $1$；其通常非零的对角决定了渐近收敛的深度行为。


</details>



<a name="imp-05"></a>

## IMP-05｜深度 T 的共享参数网络族实现预测一致性

先固定 $d\ge1$ 与原稿范围 $0<\lvert\tau\rvert<1$。定义 $G_\tau=\begin{pmatrix}I&\tau I\\\tau I&I\end{pmatrix}$。存在只依赖 $(d,\tau)$ 的一层双头参数 $\Theta_{d,\tau}$。对每个 $Q\in O(d)$、非零初态 $p_1$，令

$$
A_2=Q,\quad A_1=\tau(Q-I),\quad s_\tau=(p_1^\top G_\tau p_1)^{1/2},\quad\bar x_t=x_t/s_\tau.
$$

对每个前缀长度 $T$，把同一层规则重复 $T$ 次得到网络 $N_{d,\tau,T}$，输入是归一化轨迹的 exact prepared tokens；使用 source-only 指数头与 $\eta=1$，则

$$
v_T^{(T)}=v_T^*,\qquad
\lim_{T\to\infty}\lVert v_T^{(T)}-\bar x_{T+1}\rVert=0.
$$

同一套 Q/K/V 参数只依赖 $(d,\tau)$；$Q$ 决定轨迹与理论目标算子 $W_g$。对每条固定的合法轨迹，网络深度随前缀长度取 $T$，得到上述预测极限。


<a name="imp-05-proof-1"></a>

<details>
<summary>IMP-05-P｜几何、可实现性、预算、实现、深度五步拼接</summary>


**第一步：共享几何。** 由共享几何定理，$C^\top G_\tau C=G_\tau$，其中 $C=\begin{pmatrix}\tau(Q-I)&Q\\I&0\end{pmatrix}$。归一化后 $\bar p_t^\top G_\tau\bar p_t=1$，因此指数核自核恒为 $e$，自核对数恒为 1。准备分数的矩阵 $R$ 只由 $G_\tau$ 决定。

**第二步：有限范数目标表示。** 指数核的一个特征表示为

$$
\phi_G(p)=\bigoplus_{m\ge0}\frac{(Rp)^{\otimes m}}{\sqrt{m!}}.
$$

其一次块是 $Rp$。令 $B_Q=[\tau(Q-I)\ \ Q]$，令 $W_g$ 只在一次块上按 $B_QR^{-1}$ 作用，则 $W_g\phi_G(\bar p_t)=B_Q\bar p_t=\bar x_{t+1}$。利用

$$
G_\tau^{-1}=\frac1{1-\tau^2}\begin{pmatrix}I&-\tau I\\-\tau I&I\end{pmatrix},\qquad
B_QG_\tau^{-1}B_Q^\top=\frac{I_d}{1-\tau^2},
$$

可得 $\lVert W_g\rVert_{\mathrm{HS}}^2=d/(1-\tau^2)$。第二个恒等式中，$A_1A_1^\top=\tau^2(2I-Q-Q^\top)$ 与交叉项 $\tau(A_1Q^\top+QA_1^\top)$ 相消，余项为 $QQ^\top=I$。

**第三步：source 残差预算。** 从 $W_0=0$ 出发，$r_t=\bar y_t-W_{t-1}\phi_t$，$W_t=W_{t-1}+r_t\phi_t^*/\kappa_t$。令 $E_t=W_g-W_t$、$\nu_t=\phi_t/\sqrt{\kappa_t}$，有 $E_t=E_{t-1}(I-\nu_t\nu_t^*)$，所以

$$
\sum_{t=1}^{N}\frac{\lVert r_t\rVert^2}{\kappa_t}
=\lVert W_g\rVert_{\mathrm{HS}}^2-\lVert E_N\rVert_{\mathrm{HS}}^2
\le\frac{d}{1-\tau^2}.
$$

因为 $\kappa_t=e$，得到 $\sum_t\lVert r_t\rVert^2\le ed/(1-\tau^2)$，故 $r_T\to0$。

**第四步：显式实现。** IMP-02 的两头以 source 分数逐层精确实现该 $L$。查询、键、值的线性选择、边界规则、$R$、步长均在知道 $Q$ 之前即可固定。

**第五步：取对角极限。** IMP-04 给出每个有限 $T$ 都有 $v^{(T)}=v^*$。因此 $\lVert v_T^{(T)}-\bar x_{T+1}\rVert=\lVert r_T\rVert\to0$。逐个 $T$ 的精确等式将深度结论与预测极限连接起来。


</details>


R02 还观察到 $\tau=0$ 时构造仍成立，此时 $A_1=0$。原稿采用的范围是 $0<|\tau|<1$；非零初态使归一化有定义，$|\tau|<1$ 则保证 $G_\tau$ 正定。


<a name="imp-06"></a>

## IMP-06｜A5 常值轨迹的二项式误差

取 $d=1,Q=1,\lvert\tau\rvert<1$，$a=[2(1+\tau)]^{-1/2}$，令 $x_t\equiv a$。这是 $A_1=0,A_2=1$ 的合法共享几何轨迹；所有 $p_t=(a,a)$，能量为 1。source-corrected 指数分数全为零，故 $L_{ts}=1$ 当且仅当 $s\le t$。设 $v^0=0$、$\eta=1$，已用标签 $\widehat y_s=a$，末标签 $\widehat y_T$ 不参与三角右端。

对 $t\ge2,\ell\ge1$，误差有显式公式

$$
[v^{(\ell)}-v^*]_t=(-1)^{\ell+1}a\binom{t-2}{\ell}.
$$

所以每个固定 $\ell$ 都有前缀 $T=\ell+2$，其末位误差的绝对值仍为 $a$。这套迭代在 A5 全部前缀上精确终止所需的深度随长度增长。证明的关键是计数严格下三角矩阵幂中的索引路径。


<a name="imp-06-proof-1"></a>

<details>
<summary>完整证明：固定点、矩阵幂计数与终止深度</summary>


固定点满足 $Lv^*=(L-I)\widehat y$。第 $t$ 行是 $\sum_{s\le t}v_s^*=\sum_{s<t}\widehat y_s$；相邻两行相减，得到 $v_1^*=0$、$v_t^*=\widehat y_{t-1}=a$（$t\ge2$）。因此 $v^*=a(0,1,\ldots,1)^\top$。

写 $L=I+N$，其中 $N_{ij}=\mathbf1_{i>j}$。长度 $\ell$ 的矩阵乘积路径要从 $j$ 严格递增到 $i$，中间选 $\ell-1$ 个索引，所以

$$
(N^\ell)_{ij}=\binom{i-j-1}{\ell-1}\quad(i-j\ge\ell),
$$

其余为零。也可用归纳：$\ell=1$ 显然成立；从 $\ell$ 到 $\ell+1$ 时，对中间指标求和，使用 $\sum_{r=k}^{M}\binom rk=\binom{M+1}{k+1}$ 得到同式。

误差递推给出 $v^{(\ell)}-v^*=(-N)^\ell(-v^*)$。第一项 $v_1^*=0$，其余为 $a$，于是对 $t\ge2,\ell\ge1$，

$$
[v^{(\ell)}-v^*]_t
=(-1)^{\ell+1}a\sum_{j=2}^{t-\ell}\binom{t-j-1}{\ell-1}
=(-1)^{\ell+1}a\binom{t-2}{\ell}.
$$

约定当 $k>n$ 或 $k<0$ 时 $\binom nk=0$。因此，对每个固定 $\ell\ge1$，选择 $T=\ell+2$ 就有末位误差绝对值 $a$。不存在与 $T$ 无关的单一 $\ell$，使这套迭代在所有前缀上都精确达到固定点。

该族因初始误差首项为零，在 $\ell=T-1$ 已精确终止，比通用 $T$ 层上界少一层。公式对应本节的全 $1$ 下三角 $L$、零初值、步长 $1$ 和常值标签；共享几何给出了满足这些条件的合法轨迹。


</details>



<a name="imp-07"></a>

## IMP-07｜读出对齐与三类误差

| 对象 | 典型量 | 回答的问题 |
|---|---|---|
| 深度误差 | $\lVert v^{(\ell)}-v^*\rVert$ | 当前层是否到达该算法的固定点 |
| 预测误差 | $\lVert v_T^{(\ell)}-y_T\rVert$；固定点为 $\lVert r_T\rVert$ | 是否预测对真正的下一状态 |
| 算子误差 | $\lVert W_g-W_t\rVert_{\mathrm{HS}}$ 或明确的受限范数 | 是否在指定特征空间恢复目标算子 |

有限层预测误差由深度误差与固定点预测误差共同控制：

$$
\lVert v_T^{(\ell)}-y_T\rVert
\le\lVert v_T^{(\ell)}-v_T^*\rVert+\lVert v_T^*-y_T\rVert.
$$

**前缀长度与深度。** 固定 $T$ 后令 $\ell\to\infty$ 是解一个有限三角系统；随 $T\to\infty$、并选定 $\ell(T)$ 是比较一族不同大小的系统。source-only 的 $\ell(T)=T$ 有精确桥梁。row-softmax 对每个固定 $T$ 收敛，但谱半径可随 $T$ 靠近 $1$；沿增长前缀选择深度 $\ell(T)$ 的预测极限仍需单独估计。

**D1/D2 读出对齐：conditional。** A5 已有完整的固定点误差公式。R04 T1C-6 中前缀比较量与下一状态预测的对齐尚待固定，相关定义和具体六位置计算如下。


<a name="imp-07-proof-1"></a>

<details>
<summary>完整核对：D1/D2 定义与六位置读出</summary>


R04 T1C-6 把 D1 定义为全向量精确到 $v^*$，把 D2 定义为位置 $1,\ldots,T-1$ 与固定点一致。在 A5 中 $T=6,\ell=4$ 的偏差为 $(0,0,0,0,0,-a)$，所以按该 D2 定义前五位相等。但固定点代数又给 $v_t^*=\widehat y_{t-1}$；把位置 $t$ 对齐到 $\widehat y_t$ 或 $\widehat y_{t-1}$，会改变末位是不是已观察目标的误差。因此读出位置与目标索引需要共同固定。

A5 当前支持固定深度精确终止的边界；D2 按档案中的前缀比较量理解。将它连接到真正的下一状态预测，需要完成上述索引对齐。[06｜预测与算子恢复](06_recovery.md) 中 $r_t\to0$ 而算子误差不消失，则描述预测与参数恢复之间的分离。


</details>



<a name="page-detail-09"></a>

<details>
<summary>版本、实现条件与证明来源</summary>


本页对应原稿 Proposition 1、Proposition 3、Corollary 2。双头 source 构造、固定前缀深度收敛以及 A5 族内二项式公式已有完整代数；Corollary 2 按 exact prepared tokens、source-only 指数头、步长 $1$、深度 $T$ 的网络族陈述。人类最终审签及文献归属统一见 [11｜结论版本与开放问题](../reference/versions-and-open-questions.md)。

显式实现采用给定 Q/K/V 参数和已准备输入。token 预处理的网络实现、训练过程怎样找到这些参数，以及一般模型类的固定深度能力，属于进一步的研究问题。有限层数值输出和精确算术下的幂零结论分别验证；实验入口为 [EXP-05](../experiments/README.md)。若更改 readout、温度、边界 token 或 token schema，相应实例与协议也需同步记录。

R03 保存了 A5 的 117 项有限精确匹配；R04 T1C 补充族内解析证明、额外精确检查与勘误。二项式全称结论由 IMP-06 的计数证明支撑。D1/D2 对齐保持 IMP-07 的 conditional 状态，row-softmax 沿增长前缀的深度选择仍待估计。

- [固定 SHA 的原稿框架](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/02_framework.tex)、[Main Results](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/03_main_results.tex)、[附录 A.1](https://github.com/AlexenderSokolov/CKD_paper/blob/8d0414a544d90751ce9dbe70d647232ca51b187c/paper/sections/appendix_core.tex)。原始源码身份见 [10｜原论文与新增成果](../reference/original-paper.md)。
- [R02 B｜Attention 与深度](../provenance/modules/attention-realization-r02.md)：`R02/B_corollary2_bridge/{statement.md,proof.md,check_heads.py}`，包括 token、Q/K/V 与深度拼接。
- [R04 T1C｜算子误差与固定深度](../provenance/modules/operator-depth-r04.md)：`T1C/proof.md` §8、`statement.md` T1C-5、`ERRATA.md`，包括 A5 及读出审查；完整目录见 [12｜材料与完整来源](../provenance/README.md)。


</details>

---

← [06｜预测与算子恢复](06_recovery.md) · [研究总纲](../README.md) · [命题与证明索引](../reference/proofs.md) · [08｜实验与后续研究](../experiments/README.md) →
