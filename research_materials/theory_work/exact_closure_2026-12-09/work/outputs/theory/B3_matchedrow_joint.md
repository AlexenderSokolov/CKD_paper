# B3.3-universal 的 matched row 联合尾

作者 ID `chat_ae00aa1a-5a06-3fc1-59c8-b0582c3272f5`。冻结问题 `B3.3-universal`。本文的作者证明覆盖所有固定有限周期物理轨道及任意固定实际 $G\succ0$。它还给出整个冻结紧致有限频域上的加权层传播界与理想层的一致点值收敛。非周期子域的真实末槽联合尾仍待证明。

## 1. 物理残差与常值联合界

固定真实系统、初态、实际 $G$ 和物理标签 $y_t=Bz_t$。每个前缀从零预测初始化，层步长为 1。令 $Q_{ts}=\mathbf1_{s\le t}K_G(z_t,z_s)/K_G(z_s,z_s)$，$Z_t=\sum_{s\le t}Q_{ts}$，$A_{ts}=Q_{ts}/Z_t$，$M=I-A$。matched row 的两头共享 $Z_t$。标签头只读 $s<t$，预测头读 $s\le t$。因此 $r^{(\ell+1)}=Mr^{(\ell)}+\operatorname{diag}(A)y$，$r^{(0)}=y$。由于 $Q_{tt}=1$，固定点残差 $r^*$ 解 $Qr^*=y$，故

$$
r^{(L)}=r^*+M^L(y-r^*).
\tag{1}
$$

式中的真值向量只用于误差分析，第 $t$ 槽预测始终只读严格过去标签。所有矩阵因果，同一槽的值不随更长前缀的补入而改变。首槽预测恒为零。

对 B3.4 的常值系统 $y_t=b\ne0$，写 $e_1$ 为首槽坐标向量。$T\ge2,L\ge1$ 时，受审交错和给出 $r_T^{(L)}=-b(M^L e_1)_T$，其中
$$
(M^L e_1)_T
=\sum_{j=1}^T(-1)^{j-1}\binom{T-1}{j-1}(1-1/j)^L.
$$
令 $\mathscr L_L(u)=\sum_{k=0}^L(-1)^k\binom Lk u^k/k!$。逐项积分给
$$
j\int_0^\infty e^{-ju}\mathscr L_L(u)\,du=(1-1/j)^L.
$$
因此令 $x=e^{-u}$ 并对 $e^{-u}(1-e^{-u})^{T-1}$ 求负导数，可将交错和写为
$$
(M^L e_1)_T = \int_0^\infty e^{-u}\mathscr L_L(u)\,g_T(e^{-u})\,du,
\qquad g_T(x)=(1-x)^{T-2}(1-Tx).
\tag{2}
$$
Laguerre 多项式满足 $\int_0^\infty e^{-u}\mathscr L_L(u)^2du=1$。可用 Rodrigues 公式 $e^{-u}\mathscr L_L(u)=\frac1{L!}\frac{d^L}{du^L}(e^{-u}u^L)$ 验证。分部积分 $L$ 次时各边界项在零处因 $u^L$ 消失，在无穷处因指数衰减消失。由于 $\mathscr L_L^{(L)}=(-1)^L$，积分等于 $\int_0^\infty e^{-u}u^Ldu/L!=1$。对 (2) 用 Cauchy–Schwarz，有
$$
\boxed{
\sup_{L\ge1}|r_T^{(L)}|
\le |b|\left(\int_0^1 g_T(x)^2\,dx\right)^{1/2}
=|b|\sqrt{\frac{T-1}{(2T-3)(2T-1)}}\qquad(T\ge2).
}
\tag{3}
$$
最后一个等号由展开 $(1-Tx)^2$ 后积分得到。$T=1$ 时所有层的残差为 $b$，$L=0$ 时任意 $T$ 的残差为 $b$。式 (3) 对常值系统的所有 $G\succ0$ 成立，因为同一状态的核与自核完全相消。每条 $T,L\to\infty$ 路径都物理收敛，实际上只需该路径最终 $L\ge1$。

## 2. 全冻结域的层传播和末槽平滑

记 $\kappa_t=K_G(z_t,z_t)$、$\xi_t=\kappa_t^{-1/2}$、$f_t=\phi(z_t)/\sqrt{\kappa_t}$、$P_t=f_t f_t^*$。先取标量标签。向量标签按各输出坐标应用平方范数估计。以 $\widetilde u_t=\xi_t u_t$ 换坐标，则归一化后的因果矩阵为
$$
\widetilde Q_{ts}=\mathbf1_{s\le t}\langle f_t,f_s\rangle,\qquad
\widetilde A_{ts}=\widetilde Q_{ts}/Z_t,\qquad
\widetilde M=I-\widetilde A .
$$
分母 $Z_t$ 始终取实际的 $Q$ 行和。紧致性使 $\xi_t$ 及其倒数有界，并给 $0<c_0 t\le Z_t\le c_1t$，因为紧致状态对上的原核比值有正下界和有限上界。

**平均投影界。** 在固定初态的真实轨道闭包上用 Haar 概率测度 $m$，将闭包的相位记为 $\theta$，轨道相位为 $\theta_t$。定义
$$
k(\theta,\varphi)=\langle f_\theta,f_\varphi\rangle,\qquad
d(\theta)=\frac1{\xi_\theta}\int k(\theta,\varphi)\xi_\varphi\,dm(\varphi),\qquad
S=\int\frac{P_\theta}{d(\theta)}\,dm(\theta).
$$
这里 $d(\theta)$ 正且一致有界。以下两个平均收敛都在固定系统内成立
$$
Z_t/t-d(\theta_t)\longrightarrow0,\qquad
\sup_{a\ge1}\left\|\frac1n\sum_{t=a}^{a+n-1}\frac{P_t}{d(\theta_t)}-S\right\|\longrightarrow0.
\tag{4}
$$
证明使用闭包上的旋转。每个非平凡角色沿旋转的 $n$ 项平均是有界几何和除以 $n$，与起点无关。该角色在旋转步上的值若为 1，便在生成的稠密子群上恒为 1，因此在闭包上也是平凡角色。连续的 Banach 空间值函数可先用有限开覆盖与连续分割统一近似为有限个固定向量乘标量连续函数，后者可用角色的有限线性组合统一近似。应用于连续的 $P_\theta/d(\theta)$ 得第二式。第一式对 $q_G(\theta,\cdot)$ 应用同一平均。用紧致的 $\theta$ 参数作有限网，由一致连续性将平均误差推广至所有查询 $\theta$。

事实上 $0\preceq S\preceq I$。令 $Ru(\theta)=\langle f_\theta,u\rangle/\sqrt{d(\theta)}$，则 $S=R^*R$。$RR^*$ 是对称非负核 $k(\theta,\varphi)/\sqrt{d(\theta)d(\varphi)}$ 的积分算子。它保持严格正函数 $a(\theta)=\xi_\theta\sqrt{d(\theta)}$，代入 $d$ 的定义即得。对其二次型使用
$$
2|g(\theta)g(\varphi)|\le
|g(\theta)|^2\frac{a(\varphi)}{a(\theta)}
+|g(\varphi)|^2\frac{a(\theta)}{a(\varphi)}
$$
并对称积分，得到 $\|RR^*\|\le1$。于是 $\|R^*R\|\le1$。

**加权幂界。** 取 $\alpha=3/2$，定义 $\|u\|_w^2=\sum_{t\ge1} w_t |u_t|^2$，其中 $w_t=Z_t t^{-\alpha}\asymp t^{-1/2}$。先只保留 $t\ge m_0$ 的尾部块，输入取有限支撑，并令
$$
h_t=\sum_{s=m_0}^t f_s u_s,\qquad h_{m_0-1}=0,\qquad
D=\sum_{t\ge m_0}t^{-\alpha}\|h_t-h_{t-1}\|^2,\qquad
E=\sum_{t\ge m_0}t^{-\alpha-1}\|h_t\|^2.
$$
本段的 $\widetilde A$ 指该尾块。$2\operatorname{Re}\langle h_t,h_t-h_{t-1}\rangle=\|h_t\|^2-\|h_{t-1}\|^2+\|h_t-h_{t-1}\|^2$ 给
$$
2\operatorname{Re}\langle u,\widetilde A u\rangle_w
=D+\sum_{t\ge m_0}\big(t^{-\alpha}-(t+1)^{-\alpha}\big)\|h_t\|^2
\ge D+\alpha(1+1/m_0)^{-\alpha-1}E.
\tag{5}
$$
因有限支撑后 $h_t$ 恒定，分部求和在无穷远的边界项为零。另一方面
$$
\|\widetilde A u\|_w^2
=\sum_{t\ge m_0}\frac{t^{-\alpha}}{Z_t}\langle P_t h_t,h_t\rangle.
\tag{6}
$$

令 $H_t=P_t/d(\theta_t)$。按 (4) 和 $S\preceq I$，固定一个窗口 $n\ge2$，使 $H_t^{[n]}=\frac1n\sum_{j=0}^{n-1}H_{t+j}\preceq (1+\eta)I$ 对所有 $t$ 成立，取 $\eta=1/8$。有 $H_t-H_t^{[n]}=J_t-J_{t+1}$，其中 $J_t=\sum_{j=0}^{n-2}\frac{n-1-j}{n}H_{t+j}$ 且 $J_*=\sup_t\|J_t\|<\infty$。用 $a_t=t^{-\alpha-1}$ 对 $\sum a_t\langle (J_t-J_{t+1})h_t,h_t\rangle$ 分部求和。首项幅值至多 $J_*D/m_0$。对相邻项，权重差至多 $(\alpha+1)t^{-\alpha-2}$，而
$$
|\langle J_{t+1}h_{t+1},h_{t+1}\rangle-\langle J_{t+1}h_t,h_t\rangle|
\le J_*\left(2\|h_t\|\|h_{t+1}-h_t\|+\|h_{t+1}-h_t\|^2\right).
$$
乘以 $a_{t+1}$ 后求和，交叉项至多 $2J_*\sqrt{ED}/\sqrt{m_0}$，平方差项至多 $J_*D/m_0$。因此波动项的幅值至多
$$
J_*\left(\frac{\alpha+1}{m_0}E+\frac{2}{\sqrt{m_0}}\sqrt{ED}+\frac2{m_0}D\right).
$$
按 (4) 用 $1/Z_t\le (1+o(1))/(td(\theta_t))$ 代入 (6)，得到 $\|\widetilde A u\|_w^2\le (1+\eta+o(1))E+o(1)D$，其中两个 $o(1)$ 在固定 $n$ 后随 $m_0\to\infty$ 趋于零且与 $u$ 无关。固定充分大的 $m_0$ 后，该上界不超过 (5)，故尾部 $\|I-\widetilde A\|_w\le1$。先由 (6) 将尾部算子延拓至加权空间，再由有限支撑的稠密性延拓收缩。

整个算子 $\widetilde M$ 按前 $m_0-1$ 个坐标和尾部写成下三角块。从头部到尾部的块有界，因为各列 $O(1/t)$，且 $\sum_{t\ge m_0}w_t/t^2<\infty$。头部有限矩阵的特征值为 $1-1/Z_t\in[0,1)$，因此其幂的范数可求和。全矩阵幂的非对角块为尾部幂、头尾块和头部幂的卷积，尾部幂范数至多 1。得到一个仅依赖固定系统的 $C_M$，使 $\sup_{L\ge0}\|\widetilde M^L\|_w\le C_M$。因果性给每个有限前缀相同的上界。

**目标相关的平滑入口。** $|\langle f_t,f_s\rangle|\le1$ 和 Cauchy–Schwarz 给
$$
|(\widetilde A u)_T|
\le \frac{(\sum_{s\le T}w_s^{-1})^{1/2}}{Z_T}\|u_{1:T}\|_w
\le C_A T^{-1/4}\|u_{1:T}\|_w .
$$
结合 $\widetilde A$ 与 $\widetilde M$ 交换，对任意实际输入序列 $u$ 有
$$
\sup_{L\ge0}|(\widetilde M^L\widetilde A u)_T|
\le C_A C_M T^{-1/4}\|u_{1:T}\|_w .
\tag{7}
$$
这里允许先取有限前缀，因此 $u$ 可不属于整个加权空间。若右端趋零，则这些传播的末槽对深度一致趋零。

## 3. 固定周期物理轨道的联合收敛

令 $p$ 为状态轨道的最小周期。其 $p$ 个状态互不相同。对指数 Fock 核，$f_1,\ldots,f_p$ 线性独立。选一个实向量，使它与 $G^{1/2}z_i$ 的内积两两不同，在 Fock 展开的 0 至 $p-1$ 阶分别沿该向量取张量内积。若特征有线性关系，这些内积给出 Vandermonde 方程，故各系数为零。令 $F=\operatorname{span}\{f_1,\ldots,f_p\}$。

**因果源方程的预像。** 给定输入 $b_t$，$\widetilde Q u=b$ 的逐行求解为 $u_t=b_t-\langle f_t,h_{t-1}\rangle$，其中 $h_0=0$ 且
$$
h_t=(I-P_t)h_{t-1}+f_t b_t .
\tag{8}
$$
一个完整周期的投影乘积在 $F$ 上严格收缩。若单位向量在乘积中保范数，每一步都保范数，于是每步投影都保持该始向量不变。该向量便与所有 $f_i$ 正交，和属于 $F$ 矛盾。有限维单位球面的紧致性给严格小于 1 的最大范数，对有限个起相取最大值仍严格小于 1。由 (8) 得两个推论。

1. 若 $b$ 是按状态相位赋值的周期向量，则存在 $W\in F$ 满足 $b_t=\langle f_t,W\rangle$。这是因为有限 Gram 矩阵可逆。此时 $W-h_t=(I-P_t)(W-h_{t-1})$，故 $u_t$ 指数衰减，且 $\|u\|_w\le C\max_{i\le p}|b_i|$。
2. 若 $b_t$ 随 $t$ 指数衰减，则从 (8) 展开的传播核随 $t-s$ 指数衰减。其与 $b_s$ 的卷积也指数衰减，可略放宽几何底数吸收相等底数时的线性因子。故 $u_t$ 也指数衰减。

对物理标签使用第 1 项，得 $\widetilde r^*=\widetilde Q^{-1}\widetilde y$ 指数衰减。由于 $Z_t=O(t)$，第 2 项又给 $u_*=\widetilde Q^{-1}(Z_t\widetilde r_t^*)_{t\ge1}\in\ell^2(w)$，因而 $\widetilde r^*=\widetilde A u_*$。式 (7) 可用于初值分解 (1) 中的固定点误差项。

**真实层初值的周期主项。** 令 $i(t)=1+((t-1)\bmod p)$，$J$ 将长度 $p$ 的相位向量扩成周期序列。定义周期平均矩阵 $\bar A_{ij}=\langle f_i,f_j\rangle/(p d_i)$，其中 $d_i=d(\theta_i)$，并令 $\bar M=I-\bar A$。$\bar A$ 对角相似于正定矩阵 $(\langle f_i,f_j\rangle/(p\sqrt{d_i d_j}))$，其谱上界由第 2 节的 $S\preceq I$ 得到。因此所有特征值都在 $(0,1]$。令 $h^{(\ell)}=\bar M^\ell\widetilde y_{1:p}$，则 $\max_i|h^{(\ell)}_i|\le C q^\ell$，其中 $q\in(0,1)$ 取不小于 $1-\lambda_{\min}(\bar A)$。

对任意相位向量 $h$，定义 $g(h)=(\widetilde M J-J\bar M)h$。其逐槽公式为
$$
Z_t g(h)_t=Z_t(\bar A h)_{i(t)}-\sum_{s\le t}\langle f_t,f_s\rangle h_{i(s)} .
\tag{9}
$$
把 $t$ 个槽分成完整周期和余下不足一个周期的槽。每个完整周期给 $p d_{i(t)}(\bar A h)_{i(t)}$，与首项中该周期的贡献相消。右端只剩随 $i(t)$ 周期重复的有限余数，其幅值至多 $C\max_i|h_i|$。令 $u_\ell=\widetilde Q^{-1}(Z_t g(h^{(\ell)})_t)_{t\ge1}$。由 (8) 的第 1 项可得 $g(h^{(\ell)})=\widetilde A u_\ell$ 及 $\|u_\ell\|_w\le Cq^\ell$。

从 $\widetilde y=Jh^{(0)}$ 迭代可得
$$
\widetilde M^L\widetilde y
=Jh^{(L)}+\sum_{\ell=0}^{L-1}\widetilde M^{L-1-\ell}\widetilde A u_\ell .
$$
将 (7) 用于此式及 $\widetilde M^L\widetilde r^*$，再代入 (1)，可对所有 $T\ge1,L\ge0$ 得到
$$
\boxed{\ \|r_T^{(L)}\|_2\le C\big(q^L+T^{-1/4}\big).\ }
\tag{10}
$$
转换回物理坐标只乘有界的 $\sqrt{\kappa_T}$。所有常数依赖固定轨道、固定实际 $G$ 和实际读出，无需在参数族上取统一值。式 (10) 给每个固定周期系统的两变量统一尾。例如固定真实 $x_{t+1}=-x_{t-1}$、$x_0=1,x_1=0$，取 $G=\operatorname{diag}(\log2,\log4)$。动力学是非零角 $\pi/2$ 的四周期旋转，实际 $G$ 使两轴的能量不同，物理标签始终为 $y_t=-x_{t-1}$。该系统属于 (10) 的覆盖域。

## 4. 非周期轨道的首个待证接口

式 (7) 已覆盖冻结域，但作用在 $\widetilde A$ 的像上。非周期轨道上，式 (9) 的 Haar 版本在乘回 $Z_t$ 后只由 (4) 给出 $o(t)$ 类型的偏差，周期证明所用的有限余数和投影周期收缩无法直接取得。令 $\mathcal A$ 为闭包上的归一化积分算子，核为 $k(\theta,\varphi)/d(\theta)$，$J$ 为沿轨道采样。取实际归一化标签函数 $h_0(\theta)=\xi_\theta Bz(\theta)$，设 $h_\ell=(I-\mathcal A)^\ell h_0$。

理想项 $h_L$ 在整个冻结域上可以一致控制。以 $w=G^{1/2}z$ 写标量物理标签为 $y=\langle a,w\rangle$。对 $v=G^{1/2}z_\varphi$，定义 Fock 向量 $\Psi_{a,v}$ 的第 0 阶为零，第 $n\ge1$ 阶为 $n\,\operatorname{Sym}(a\otimes v^{\otimes(n-1)})/\sqrt{n!}$，其中 $\operatorname{Sym}$ 是对称化投影。逐阶内积给
$
\langle\Psi_{a,v},\phi(z)\rangle=\langle a,w\rangle e^{\langle v,w\rangle},\qquad
\|\Psi_{a,v}\|^2\le \|a\|^2(1+\|v\|^2)e^{\|v\|^2}.
$
故 $W'=\int \Psi_{a,G^{1/2}z_\varphi}/\kappa_\varphi\,dm(\varphi)$ 是有界 Fock 向量，其读出恰为 $d(\theta)y(\theta)$。换到归一化特征后，$\sqrt d\,h_0=R W'$。乘以 $\sqrt d$ 将 $\mathcal A$ 共轭为 $RR^*$，所以
$
h_L(\theta)=\frac{\langle f_\theta,(I-S)^L W'\rangle}{d(\theta)}.
$
若 $u\in\ker S$，则 $\int|\langle f_\theta,u\rangle|^2/d(\theta)\,dm(\theta)=0$，由连续性和 Haar 测度的满支撑知其在每个相位均为零。由 $0\preceq S\preceq I$ 和谱定理，$(I-S)^L W'$ 强收敛到 $W'$ 在 $\ker S$ 上的投影。因此 $\sup_\theta|h_L(\theta)|\to0$。物理固定点偏差也趋零，因为一致读出 $W_g$ 下的源投影更新每步损失 $|\widetilde r_t^*|^2$，故 $\sum_t|\widetilde r_t^*|^2<\infty$。向量输出逐坐标成立。

在该路线中，首个待证的末槽控制是
$$
\lim_{\substack{T\to\infty\\L\to\infty}}
\left\|
\left[
-\widetilde M^L\widetilde r^*
+\sum_{\ell=0}^{L-1}\widetilde M^{L-1-\ell}
(\widetilde M J-J(I-\mathcal A))h_\ell
\right]_T
\right\|_2=0
\tag{11}
$$
或构造它与理想项合并后的固定系统违例。式 (11) 的一个可检验充分接口，是对 $\widetilde Q^{-1}(Z_t\widetilde r_t^*)$ 及归一化前缀差的同类预像建立 $o(T^{1/4})$ 的加权截断范数界，后者需对层和可求和。在周期情况下，第 3 节给了更强的有界及可求和结论。一般的归一化 $\widetilde Q$ 满足 $\widetilde Q+\widetilde Q^*=\operatorname{Gram}(f_1,\ldots,f_T)+I$，故每个前缀的 $\ell^2$ 逆范数至多 2。将单调权 $t^{-1/2}$ 展成前缀指示函数的正组合，因果性给同一加权逆范数至多 2。于是 $w_t\asymp t^{-1/2}$ 下，固定点项的一个充分条件是 $\sum_t t|\widetilde r_t^*|^2<\infty$。因为
$
T^{-1/2}\|\widetilde Q^{-1}(Z_t\widetilde r_t^*)_{t\le T}\|_w^2
\le C \sum_{t\le T}(t/T)^{1/2}\,t|\widetilde r_t^*|^2 ,
$
右端在该条件下由支配收敛趋零。仅有现成的 $\sum_t|\widetilde r_t^*|^2<\infty$ 时，尚不能得到这一步。B3.3-universal 的 matched row 父域保持开放，(10) 判定其所有周期系统。

## 5. 证据与复算

- 实读工作树 `HEAD` 为 `da55a1387b638aecd6501b41c5520513ee90014c`。
- [冻结账本模板](../../templates/CLOSURE_LEDGER.json)记原问题 SHA-256 为 `3d003ec22cbfb9d3a729f3c676b6c9029aac6f397fbe7f35bca73ed201190ae1`。[冻结注册表](../../plan/04_QUESTION_REGISTER.json)文件 SHA-256 为 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。[任务卡](../../tasks/B_DEPTH_ALL_REMAINING.md) §5.3、§7.3 SHA-256 为 `a18187baf8282c818b3960f4a6c9f0c1cbe233bf6ae47b28c0549cfab22ecef6`。
- [冻结清单](../../PACKAGE_MANIFEST.json) SHA-256 为 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`，在共享包根运行 `python -B scripts/verify_package.py`，实读 268 项通过。
- [B0](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) SHA-256 为 `f9f335b713df45ae2a9848c53423d12438f7a58354fc3983690cb29f74683a3c`。[常值受审稿](../checks/B3_source_necessity.md) SHA-256 为 `76a8e9328c9a3c7ea6c909bee40ac1bcd0f7537347a1a63d0376217f27abce0e`。从该稿使用精确交错和及因果首槽。[非作者子范围回执](../reviews/second_adversarial_audit_B3.json) SHA-256 为 `638dd6ad2721b598a98449c3a2c3e6441bc203d401c5fe7d0a9159cc4b2476c0`，其审定范围止于旧稿，新稿待独立复核。

下列有理数复算核对 (2) 的积分与交错和、(3) 的积分常数，以及四周期例的因果残差、固定点预像和式 (9) 的完整周期相消。实跑 885 项通过。全范围由前述解析估计给出。

```powershell
@'
from fractions import Fraction as F
from math import comb, factorial

count = 0
for T in range(2, 18):
    # g_T is (1-x)**(T-2) * (1-T*x), with coefficients in ascending degree.
    g = [(-1)**j * comb(T-2, j) for j in range(T-1)]
    g = [*g, 0]
    for j in range(T-1, 0, -1):
        g[j] -= T*g[j-1]
    assert sum(F(a*b, 1+i+j) for i,a in enumerate(g)
               for j,b in enumerate(g)) == F(T-1, (2*T-3)*(2*T-1))
    count += 1
    for L in range(25):
        integral = sum(F(g_i*(-1)**k*comb(L,k)*factorial(k),
                         factorial(k)*(i+1)**(k+1))
                       for i,g_i in enumerate(g) for k in range(L+1))
        spectral = sum((-1)**(j-1)*comb(T-1,j-1)*F(j-1,j)**L
                       for j in range(1,T+1))
        assert integral == spectral
        assert spectral**2 <= F(T-1, (2*T-3)*(2*T-1))
        count += 2

# The physical states z_1,...,z_4 and y_t=-x_{t-1} on the four-cycle.
z = [(0,1),(-1,0),(0,-1),(1,0)]
y = [F(-s[1]) for s in z]
def inner_exp(x, v):
    return x[0]*v[0] + 2*x[1]*v[1]
Q = [[F(2)**(inner_exp(x,v)-inner_exp(v,v)) for v in z] for x in z]
ideal_A = [[x/sum(row) for x in row] for row in Q]
N = 32
Z = [sum(Q[t%4][s%4] for s in range(t+1)) for t in range(N)]
def apply_A(u):
    return [sum(Q[t%4][s%4]*u[s] for s in range(t+1))/Z[t] for t in range(N)]
def apply_Q_inv(v):
    out = []
    for t in range(N):
        out.append(v[t] - sum(Q[t%4][s%4]*out[s] for s in range(t)))
    return out
def apply_M(u):
    return [v-w for v,w in zip(u, apply_A(u))]

labels = [y[t%4] for t in range(N)]
r_star = apply_Q_inv(labels)
u_star = apply_Q_inv([a*b for a,b in zip(Z, r_star)])
assert apply_A(u_star) == r_star
count += 1
m_y, m_star, ideal_y = labels[:], r_star[:], y[:]
p = [F(0)]*N
correction = [F(0)]*N
for L in range(17):
    assert [a-b for a,b in zip(labels,p)] == [
        r_star[t] + m_y[t] - m_star[t] for t in range(N)]
    assert m_y == [ideal_y[t%4]+correction[t] for t in range(N)]
    mean_update = [sum(a*v for a,v in zip(row,ideal_y)) for row in ideal_A]
    g = [Z[t]*mean_update[t%4] -
         sum(Q[t%4][s%4]*ideal_y[s%4] for s in range(t+1)) for t in range(N)]
    assert g[4:] == g[:-4]
    xi = apply_Q_inv(g)
    assert apply_A(xi) == [g_t/Z_t for g_t,Z_t in zip(g,Z)]
    count += 4
    p = [p[t] + (sum(Q[t%4][s%4]*labels[s] for s in range(t)) -
          sum(Q[t%4][s%4]*p[s] for s in range(t+1)))/Z[t] for t in range(N)]
    correction = [a+b for a,b in zip(apply_M(correction),apply_A(xi))]
    m_y, m_star = apply_M(m_y), apply_M(m_star)
    ideal_y = [a-b for a,b in zip(ideal_y, mean_update)]
print(f"PASS: {count} exact assertions")
'@ | python -B -
```
