# A3.5 参数边界、标签规则与读出量词

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。作者稿，待独立双审。原问题 SHA-256 `54b42cf99a10604893e181abff7074f22177c57e7594248e50fded8c03d01cb6`。

本稿讨论固定 $G=g_*I_2$（$g_*=2\log2/5$）的真实标量族 $A_1=1+\lambda$、$A_2=-\lambda$、$Z_1=(\lambda,1)$。原父域为 $\lambda>0$，自然延拓 $\lambda=0$ 另列。衰减段和常值点有显式成功集合。扩张段有精确尾判据。在 $\lambda\ge(1+\sqrt5)/2$ 仅有一个双成功点，已隔离在 $(1743/1000,1744/1000)$。$1<\lambda<8/5$ 的例外个数仍待确定。周期和 Schur 稳定对照使用真实物理读出，各自的结论只覆盖所列条件。

## 同一物理协议和误差

实际轨道 $x_t=\lambda^t$（$x_0=1$），相邻拼接 $Z_t=(x_t,x_{t-1})$，标签 $y_t=B Z_t=x_{t+1}$，$B=[1+\lambda\ \ -\lambda]$。用真实 Fock 特征 $\phi_t$、$W_g=BG^{-1/2}\pi_1$、$\kappa_t=\|\phi_t\|^2$。从 $W_0=0$ 出发，时刻 $t$ 的预测用 $W_{t-1}$，随后揭晓标签并更新
$$
r_t=y_t-W_{t-1}\phi_t,\qquad W_t=W_{t-1}+r_t\phi_t^*/\kappa_t .
$$
$|r_t|$ 是预测时的原单位绝对误差，更新后同一输入的拟合误差为零。在 $I_y=\{t:y_t\ne0\}$ 无界时，相对一致性是从 $I_y$ 的**全部**指标取 $t\to\infty$ 时 $|r_t|/|y_t|\to0$。零标签仍记录绝对误差。域 $\lambda>0$ 的全部标签为正。

## 衰减、常值、扩张和零标签

| 参数 | 绝对 L1 | 相对 L1 |
| --- | --- | --- |
| $0<\lambda<1$ | 对每个 $\lambda$ 成功 | 对每个 $\lambda$ 失败，误差有严格正极限 |
| $\lambda=1$ | 成功，$t\ge2$ 时为零 | 成功，$t\ge2$ 时为零 |
| $\lambda>1$ | 扩张稿的衔接方程全为零，且并列点的交替常数也为零 | 扩张稿的衔接方程全为零 |
| $\lambda=0$（自然延拓） | 每步残差为零 | $I_y$ 为空，渐近相对指标不适用 |

对 $0<\lambda<1$，[衰减稿](A3_decay_and_boundary.md) 给出 $a_\lambda=g_*(1+\lambda^2)$、$J_\lambda=\lambda^2\sqrt{(1+a_\lambda)e^{a_\lambda}}$ 和
$$
|r_t|\le J_\lambda(1-\lambda)\lambda^{t-2}\quad(t\ge2),\qquad
L_{\rm rel}(\lambda):=\lim_{t\to\infty}\frac{|r_t|}{\lambda^{t+1}}
=\frac{1-\lambda}{\lambda}\frac{C_\lambda}{\lambda^2},
\quad
\lambda^2(1-a_\lambda)\le C_\lambda\le J_\lambda .
$$
因此 $\lambda\uparrow1$ 时 $L_{\rm rel}(\lambda)\to0$。对所有 $t\ge2$，前一个界除以 $y_t=\lambda^{t+1}$ 得
$$
|r_t|/y_t\le\sqrt{(1+a_\lambda)e^{a_\lambda}}\,(1-\lambda)/\lambda .
$$
这给出左侧逐参数失败之余，在 $\lambda\uparrow1$ 的参数极限下，对 $t\ge2$ 的绝对和相对误差均一致趋零。

在 $\lambda=1$，$Z_t=(1,1)$、$y_t=1$。第一步预测误差为 $1$，第一步更新拟合唯一的访问特征，之后的预测误差为零。从两侧趋于 $1$ 时，固定任意 $t$ 的原单位递推只含有限和、幂与指数，因而 $r_t(\lambda)\to r_t(1)$。分母 $y_t(\lambda)\to1$，故固定 $t$ 的相对误差也连续。

右侧还可给出固定步的一阶式。记 $a_1=4\log2/5$。对原单位递推在 $\lambda=1$ 求导时，只有 $r_1(1)=1$ 乘指数的导数会保留下来，该项是 $a_1(t-1)$。故 $r_1'(1)=2$，且对 $t\ge2$，
$
r_t'(1)=(t+1)-\sum_{s<t}r_s'(1)-a_1(t-1).
$
归纳得到 $r_t'(1)=1-a_1>0$ 对每个固定 $t\ge2$ 成立。因此 $r_t(\lambda)=(1-a_1)(\lambda-1)+o(|\lambda-1|)$。$r_t/y_t$ 在同一固定时刻有同样的一阶式。右侧若让时间也增长，扩张尾判据的滞后阶数 $k(\lambda)$ 随 $\lambda\downarrow1$ 发散，最大链尾的控制序列没有共同可和上界。[扩张根隔离](A3_expanding_root_isolation.md) 给出首个受压低的跳两步权重的精确时刻尺度。当前尚无覆盖任意 $\lambda\downarrow1$ 的联合原单位或相对残差极限。

在 $\lambda\downarrow0$ 时，可细化衰减稿的数量级。该稿系数满足
$$
\frac{C_\lambda}{\lambda^2}
=1-a_\lambda e^{-a_\lambda}
-\frac{a_\lambda}{\lambda^2}\sum_{s\ge2}r_s q_s e^{-a_\lambda q_s^2},
\qquad q_s=\lambda^{s-1}.
$$
对 $s\ge2$ 有 $q_s\le\lambda$，而 $\sum_{s\ge2}|r_s|\le J_\lambda$，故末项的绝对值至多 $a_\lambda\lambda J_\lambda/\lambda^2\to0$。因此 $\lambda L_{\rm rel}(\lambda)\to1-g_* e^{-g_*}>0$。在 $\lambda=0$ 的实际延拓取 $A_1=1,A_2=0$、$x_1=0,x_0=1$。$Z_1=(0,1)$，其后 $Z_t=(0,0)$。两个访问状态的一次块都给 $BZ_t=0$。由零初始化和零残差归纳得 $W_t=0$、$r_t=0$ 对每步成立。衰减域的绝对误差还满足 $\sup_{t\ge1}|r_t(\lambda)|\le\max(\lambda^2,J_\lambda)\to0$。延拓点只有绝对误差可报告。

## 扩张首个后续修正消失的参数

由 A3.1，$r_1=\lambda^2$，$r_2=\lambda^2(\lambda-e^{a_\lambda(\lambda-1)})$。因此 $r_2=0$ 恰当于
$$
a_\lambda=\int_0^1\frac{du}{1+(\lambda-1)u}
=\frac{\log\lambda}{\lambda-1}.
$$
左侧严格递增，右侧严格递减；在 $1$ 的右极限分别为 $4\log2/5<1$ 和 $1$，左侧最终超过右侧。所以有唯一根 $\lambda_0>1$。由 [扩张根隔离的有理证书](A3_expanding_root_isolation.md)，该唯一根在 $(709/500,71/50)$，此整个闭区间上 $u_\infty>69/1000$。扩张最大链判据因而给出 $|r_t(\lambda_0)|\to\infty$ 与 $|r_t(\lambda_0)|/y_t(\lambda_0)\to\infty$。

## 真实周期和 Schur 稳定对照

取另一个真实标量 AR(2)，$A_1=0,A_2=1$，$x_1=1,x_0=-1$，沿用实际度量 $g_*I_2$。相邻轨道在 $(1,-1)$ 与 $(-1,1)$ 间交替，标签为 $x_{t-1}$，所以 $|y_t|=1$，物理读出为 $[0\ 1]G^{-1/2}\pi_1$。两个单位 Fock 特征在二维 $S$ 中的内积为 $g=e^{-4g_*}\in(0,1)$。在 $S$ 上，相应的两个误差投影分别投到各自特征的垂线。两条垂线夹角余弦的绝对值为 $g$，故两步合成范数为 $g$。由误差乘积，$\|E_{2n}\Pi_S\|_{\rm HS}\le g^n\|W_g\Pi_S\|_{\rm HS}$，奇数步也收缩。由于 $\phi_t\in S$、$\|\phi_t\|=e^{g_*}$，原单位预测误差随之趋零；相对误差与绝对误差相等。

对一般固定实值 AR(2)，若其伴随矩阵 $C$ 为 Schur 稳定，则 $Z_t=C^{t-1}Z_1$ 有界，实际 $G\succ0$ 固定时 $\kappa_t=\exp(\|G^{1/2}Z_t\|^2)$ 有共同有限上界。物理目标可实现标签，故一步正交投影的能量式给 $\sum_t \|r_t\|^2/\kappa_t\le \|W_g\|_{\rm HS}^2$。于是绝对误差平方可和，蕴含 $r_t\to0$。相对误差还涉及衰减标签的分母。A3 的纯特征线在 $0<\lambda<1$ 时实际轨道衰减，但伴随矩阵有根 $1$，因此这两条充分路线的适用对象各有其条件。

## 固定特征的抽象读出量词

令 $\nu_t=\phi_t/\sqrt{\kappa_t}$、$P_t=I-\nu_t\nu_t^*$、$Q_{t-1}=P_1\cdots P_{t-1}$，其中 $Q_0=I$。记 $v_t=Q_{t-1}\phi_t$。在抽象比较中冻结同一特征序列，对每个指定 $W$ 令标签为 $W\phi_t$。误差递推给 $r_t^W=Wv_t$。对固定有限非零输出维数，逐个 $W\in{\rm HS}$ 都有 $\|Wv_t\|\to0$，当且仅当 $v_t\rightharpoonup0$。充分方向对有限个输出坐标逐一用弱收敛，必要方向取各个秩一测试 $W=e\langle h,\cdot\rangle$。另有
$$
\sup_{\|W\|_{\rm HS}\le1}\|Wv_t\|=\|v_t\|,
$$
上界来自算子范数不超过 HS 范数，非零时用沿 $v_t$ 方向的单位秩一读出取等。故单位 HS 球上的一致趋零等价于强收敛。物理族中决定读出的 $B$ 也是生成轨道的系数，实际结论只量化这些相配的 $(Z_t,W_g)$。

## 冻结版本

实际 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。冻结清单 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，注册表 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`，A 任务卡 §6.3–6.5 `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`。A3.1 审定稿 `5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588`，Director 衰减稿 `cbd48a053e76fbd2e558f7e3185f867793a93ab2f91c91b6f7c3b740702e0af1`，扩张稿 `fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0`。
