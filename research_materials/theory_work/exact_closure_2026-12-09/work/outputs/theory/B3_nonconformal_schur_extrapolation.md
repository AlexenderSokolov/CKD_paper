# B3.6｜实际 Schur 外推：切向消去与法向投影

对[固定立方数双频与混合交叉块](B3_fixed_nonconformal_ridge_decay.md)，实际 Schur 补的变分表征允许把真实创建源的切向部分全部消去，误差至多 $Ce^{-\frac12 K\log K+CK}$。剩下的是一个只测试真实标签所选方向的**有符号法向导数积分**。下文给出等价的投影判据，以及只需有限多项式理想和实际低角色特征的充分证书。尚无 $o(K^{-2})$ 的法向投影界；同一系统上的显式零迹多项式说明，仅凭环带测试向量的相位迹很小，不能直接推出法向估计。

## 1. 真实 Schur 补的变分式

沿用 $\rho=\sqrt[3]{2}$、$\alpha=2\pi(\rho-1,\rho^2-1)$。在 $u_j=(\cos\theta_j,\sin\theta_j)$ 的两平面坐标中，实际度量对角块为 $2I_2$，交叉块为 $\frac12 I_2+\frac14\operatorname{diag}(1,-1)$。设 $w(\theta)=T(u_1,u_2)$，$T$ 为从两平面坐标到实际白化状态的固定可逆线性映射。对任一实际标签分量写 $y=\ell\cdot w$。令 $\eta=\xi^2$、$\Phi_\theta=\Phi(w(\theta))$。实际 Fock 创建向量是 $a=\int\eta C_\ell\Phi_\theta\,dm$，且 $Pa=y$；所有内积沿用[岭增量稿](B3_fixed_nonconformal_ridge_decay.md)的第二变量线性约定。

记 $\Psi_h=\int\Phi_\theta e^{ih\cdot\theta}dm$、$V_s=\operatorname{span}\{\Psi_h:|h|_1\le s\}$，$Q_s$ 为其正交投影。取上一稿的 $K_-,K_+$，内盒 $L=\{|h|_1\le K_-\}$，环带 $B=\{K_-<|h|_1\le K_+\}$。沿用实际 Gram $M$、Schur 补 $D_B$ 和目标系数 $f_h=\langle\Psi_h,a\rangle$。置 $E=V_{K_+}\ominus V_{K_-}$。对环带系数 $c$，
$$
c^*D_B c=\min_b\left\|\sum_{h\in B}c_h\Psi_h-\sum_{h\in L}b_h\Psi_h\right\|^2,
\qquad b=M_{LL}^{-1}M_{LB}c .
$$
最小值由正交投影给出，所有这些残量向量恰张成 $E$。因此
$$
\sup_{v\in E,\ \|v\|\le1}|\langle v,a\rangle|
=\|D_B^{-1/2}(f_B-M_{BL}M_{LL}^{-1}f_L)\|_2 .
\tag{1}
$$
直接项 $\|D_B^{-1/2} f_B\|_2$ 已在岭增量稿 §3 界为 $Ce^{-\frac12 K\log K+CK}$。故 (1) 与实际外推范数之差的绝对值至多为同一误差。

## 2. 标签特定的切向消去

写 $b=T^{-1}\ell=(b_1,b_2)$，$t_j=\partial_{\theta_j}u_j$。令 $\iota_j$ 表示第 $j$ 个二维块的嵌入，并设
$$
c_j=b_j\cdot t_j,\qquad d_j=b_j\cdot u_j,\qquad
n(\theta)=\sum_{j=1}^2 d_j T\iota_j u_j .
$$
这里 $n$ 是沿两个圆半径的横向分量，经 $T$ 映射后无需与物理切平面正交。由 $\ell=n+\sum_j c_j T\iota_j t_j$ 及 $D_e\Phi(w)=C_e\Phi(w)$，创建源可写成 $a=a_{\rm tan}+a_{\rm rad}$，其中
$$
a_{\rm tan}=\int\eta\sum_j c_j\partial_{\theta_j}\Phi_\theta\,dm
=P^*x_{\rm tan},\qquad
x_{\rm tan}=-\eta^{-1}\sum_j\partial_{\theta_j}(\eta c_j),\qquad
a_{\rm rad}=\int\eta C_{n(\theta)}\Phi_\theta\,dm .
$$
分部积分在环面上无边界项，$\eta>0$ 光滑且有界离零，故 $x_{\rm tan}$ 是固定的实际 $\mathcal H$ 元素。对 $\|v\|\le1$、$v\in E$，有 $Q_{K_-}v=0$。岭增量稿 (1) 的第二行给出 $|\langle v,a_{\rm tan}\rangle|\le\|x_{\rm tan}\|_{\mathcal H}\|Pv\|_{\mathcal H}\le Ce^{-\frac12 K\log K+CK}$。

定义环境 Fock 函数 $F_v(w')=\langle\Phi(w'),v\rangle$，并在实白化坐标中取方向导数。由 (1) 及上一段，
$$
\left|
\|D_B^{-1/2}M_{BL}M_{LL}^{-1}f_L\|_2
-\sup_{\substack{v\in E\\\|v\|\le1}}
\left|\underbrace{\int\eta(\theta)\,
D_{n(\theta)}F_v(w(\theta))\,dm(\theta)}_{\mathcal N(v)}\right|
\right|
\le Ce^{-\frac12 K\log K+CK}.
\tag{2}
$$
所以所需的外推 $o(K^{-2})$ 等价于 $\|\operatorname{proj}_{E}a_{\rm rad}\|=o(K^{-2})$。这里保留了两圆径向导数在整个环面上的带符号积分，未要求逐点控制导数，也未要求两个分量分别小。这是对 Schur 外推的归约，不是对 Duhamel 积分的有符号估计。

## 3. 一个对实际法向源的有限证书

记 $\Pi_{\le N}$ 为 Fock 阶数截断，$\mathcal I_N$ 为次数不超过 $N$、在实际两圆上恒为零的多项式所对应的 Fock 向量空间。它可以直接由真实二次约束计算。具体地，设 $B_jw'=u'_j$ 为 $T^{-1}w'$ 的第 $j$ 块，在复多项式环中把每块写成 $z_j=u'_{j,1}+iu'_{j,2}$、$z_j'=u'_{j,1}-iu'_{j,2}$。模 $z_j z_j'-1$ 约去所有成对因子，余项在圆上成为 Laurent 多项式。它恒为零当且仅当每个 Laurent 系数为零。因此 $\mathcal I_N$ 由乘上次数不超过 $N-2$ 的多项式的两个实际约束 $\|B_jw'\|^2-1$ 张成，其中平方取多项式的双线性延拓。约去一对时不提高次数，故这也是截断次数下的结论。

令 $m_0=K_-$、$N=2m_0$，定义单目标残量
$$
\delta_{m_0}=
\operatorname{dist}\left(
\Pi_{\le N}a_{\rm rad},\
\mathcal I_N+\operatorname{span}\{\Pi_{\le N}\Psi_h:|h|_1\le m_0\}
\right).
$$
这是有限 Fock 范数下的距离，所用矩阵全由实际 $T$、$\eta$ 和 $\ell$ 定义。它给出充分界
$$
\sup_{v\in E,\ \|v\|\le1}|\mathcal N(v)|
\le \delta_{m_0}+C e^{-\frac12 m_0\log m_0+Cm_0}.
\tag{3}
$$
证明如下。$\mathcal I_N\subset\ker P$，它既与 $v\in E$ 正交，也与 $\Pi_{\le N}\Psi_h$ 正交。将 $\Pi_{\le N}a_{\rm rad}$ 投影到定义 $\delta_{m_0}$ 的正交和中，写成 $p+\sum_h c_h\Pi_{\le N}\Psi_h$。岭增量稿 (2) 的低角色对偶多项式次数至多 $m_0\le N$，故截断后仍可逐个配对；得到 $\|c\|_2\le C e^{\frac12 m_0\log m_0+Cm_0}\|a_{\rm rad}\|$。因 $v$ 与未截断的 $\Psi_h$ 正交，截断造成的配对误差至多
$$
\|c\|_2\sup_\theta\|(I-\Pi_{\le N})\Phi_\theta\|
\le C e^{\frac12 m_0\log m_0+Cm_0}e^{-\frac12 N\log N+CN}.
$$
第一步是对系数的三角多项式用 Parseval 和 Cauchy–Schwarz，第二步用实际相干向量的阶乘尾。$a_{\rm rad}$ 自身的截断尾同样至多 $Ce^{-\frac12 N\log N+CN}$：$n(\theta)$ 有界，创建算子从第 $q$ 阶到第 $q+1$ 阶至多损失 $\sqrt{q+1}\sup_\theta\|n(\theta)\|$。加上投影残量 $\delta_{m_0}$，取 $N=2m_0$ 即得 (3)。

在这个证书中，目标还可换成 $\Pi_{\le n_0}a_{\rm rad}$，其中 $n_0=\lceil A\log m_0/\log\log m_0\rceil$、$A$ 固定充分大，$\delta_{m_0}$ 的误差只是 $O(m_0^{-3})$。这是同一阶乘尾估计和距离函数的 1-Lipschitz 性。故只需控制一个低阶目标通过实际理想及低角色约束投影后的残量，无需整个归一化角色块的统一逆界。式 (3) 是充分证书，未证明该有限距离为 $o(m_0^{-2})$。

## 4. 只用相位迹的估计为何缺一步

同一实际系统上，取 $j$ 使 $b_j=B_j\ell\ne0$，置
$$
q(w')=(\|B_jw'\|^2-1)\,(b_j\cdot B_jw') .
$$
其有限 Fock 读出 $v_q$ 有 $F_{v_q}(w')=q(w')$（在实坐标上），故 $Pv_q=0$，且相位迹的所有切向导数均为零。但
$$
\mathcal N(v_q)=2\int\eta(\theta)(b_j\cdot u_j(\theta))^2\,dm(\theta)>0 .
$$
这里对约束的径向导数是 $2b_j\cdot u_j$，另一因子在实际圆上等于 $b_j\cdot u_j$。因此，即使同一固定几何和同一物理标签，任何把 $\mathcal N(v)$ 仅由相位迹范数控制、并对整个 Fock 空间有效的估计都失败。这个向量在 $\ker P$，不属于非零的 Schur 测试空间 $E$，所以它没有反驳所需的 $o(K^{-2})$。第一步尚缺的正是：利用实际测试向量在 $\overline{\operatorname{ran}P^*}$ 中这一限制，控制 (2) 的真实法向源投影，或验证 (3) 的单目标残量界。未经该步，不能从相位迹的阶乘尾推出所需的岭衰减。
