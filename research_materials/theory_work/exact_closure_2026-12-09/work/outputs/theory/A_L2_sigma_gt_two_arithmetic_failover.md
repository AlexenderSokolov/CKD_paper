# A-L2.3｜固定共同频距的两频峰值见证

接续作者：`chat_d1ff6751-d257-4137-912a-547c93f14977`。原问题 SHA-256：`545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5`。以下新结论为作者证明，待非作者复核。

## 1. 命题、状态与依赖

**原冻结组的峰值上包络达到 $M_N^6/N$。** 对 [A 卡 §10](../../tasks/A_L1_L2_ALL_REMAINING.md) 的归一化族上确界 $\mathcal R_{\mathcal P}(N)$，取原比较组
$$
\mathcal P_*=(d,g_-,g_+,r_-,r_+,c_+,L,\kappa,\sigma)
          =(2,1/8,2,1/2,2,1,10,7^{-3},3).
$$
其中存在一个固定真实轨道、固定 $V>0$ 及无界整数序列 $N_j$，使
$$
 D_{N_j}^2/V^2\ \ge c M_{N_j}^6/N_j,\qquad
 0<\limsup_{N\to\infty}\frac{N\mathcal R_{\mathcal P_*}(N)}{M_N^6}<\infty,
 \qquad M_N=\frac{\log N}{\log\log N}.
\tag{1}
$$
同一个轨道见证也满足共同频距 $2\kappa$ 下界。以下证明对有明确截线体积余量的其他固定 $\sigma>2$ 类适用；对任意含合法 $V>0$ 成员的冻结类，§5 用实际频距刻画峰值，§6 用保留物理目标权重的有限算术和匹配各整数的误差。式 (1) 是峰值结论，不判定 A1 原根式轨道的显式点态对数阶，也不判定原组的全整数低包络锐性。

**依赖。** 在工作树 HEAD `da55a1387b638aecd6501b41c5520513ee90014c` 复算 `python -B scripts/verify_package.py`，268 项通过，冻结清单 SHA-256 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`。物理对象及 $V$ 取自 [A1 §§1–2、5](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)，SHA-256 `f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a`。使用[全谱稿](A_L2_two_frequency_target_tail_remainders.md)式 (1)–(4)、(7)–(10)，实际 SHA-256 `ffa9cc65a1b60aead0f7c668b1510354ae3b6a0dddf7bbc11bd14f6952051301`。这部分已获 [twelfth 公式复核](../reviews/twelfth_equation_audit_A_L2_3_full_spectrum.md)（`a3eb75e62d2409df12dea2d8b05a755d7ad485f6403a2f0c2838403d7f7f974f`）和 [twelfth 对抗审查](../reviews/twelfth_adversarial_audit_A_L2_3_full_spectrum.md)（`7cfdab73d7b4b4950d83a4a1203d38305393e19e15ffdf1006e953c4123caea4`）局部通过。§2–4 构造全格点算术见证、实现 A1 轨道，再将近共振转为真实 Hardy 尾峰值；§5–6 从同一全谱接口导出一般类的算术尺度。

以下写 $\|u\|=\|u\|_{\mathbb R/\mathbb Z}$ 表示实数到最近整数的距离，整数向量高度写 $\|h\|_\infty$。$D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$，$V=\|W_g\Pi_S\|_{\rm HS}$，$\Pi_S$ 对应整轨。

## 2. 同一个频率的算术见证

**引理。** 固定 $\sigma>2$ 与 $\kappa_0>0$。设
$$
 \kappa_0\le\tfrac14,\qquad
 8\kappa_0\sum_{H=1}^{\infty}H^{1-\sigma}<\tfrac7{60}.
\tag{2}
$$
则存在固定 $\alpha\in[1/4,5/12]^2$，使所有 $h\in\mathbb Z^2\setminus\{0\}$ 满足 $\|h\cdot\alpha\|\ge\kappa_0\|h\|_\infty^{-\sigma}$，并有严格递增的正整数 $q_j$ 满足
$$
 \tfrac12q_j^{-\sigma}<\|(q_j,q_j)\cdot\alpha\|<q_j^{-\sigma}.
\tag{3}
$$

**对角整数方向。** 定义 $\xi=[0;3,a_2,a_3,\ldots]$。令 $p_j/q_j$ 为其第 $j$ 个收敛分数，$p_0=0,\ q_0=1,\ p_1=1,\ q_1=3$。对 $j\ge1$ 递归取 $a_{j+1}=\lceil q_j^{\sigma-1}\rceil$，再取 $q_{j+1}=a_{j+1}q_j+q_{j-1}$。于是 $q_j\to\infty$，$q_{j+1}\ge q_j^\sigma$，而 $q_{j+1}+q_j\le q_j^\sigma+3q_j\le2q_j^\sigma$，末式用 $q_j\ge3$ 及 $\sigma>2$。

写 $t=[a_{j+1};a_{j+2},\ldots]\in(a_{j+1},a_{j+1}+1)$。由 $\xi=(p_jt+p_{j-1})/(q_jt+q_{j-1})$ 和相邻行列式绝对值为 1，
$$
 \frac1{q_{j+1}+q_j}<|q_j\xi-p_j|<\frac1{q_{j+1}}.
\tag{4}
$$
误差绝对值小于 $1/2$，其符号交替。对 $q_j\le m<q_{j+1}$，取 $p$ 为 $m\xi$ 的最近整数。相邻收敛分数的整数列 $(q_j,p_j),(q_{j+1},p_{j+1})$ 构成 $\mathbb Z^2$ 的基。写 $(m,p)$ 的基系数为 $a,b$。若 $b=0$，则 $a\ge1$，故 $|m\xi-p|\ge|q_j\xi-p_j|$。若 $b\ne0$，则 $0<m<q_{j+1}$ 排除 $a=0$ 及同号的 $a,b$。两基误差符号相反，乘上异号系数后同号，故仍有 $|m\xi-p|\ge|q_j\xi-p_j|$。因此 $\|m\xi\|>\frac12 m^{-\sigma}$ 对 $m\ge3$ 成立。又因 $a_2\ge3$，有 $\xi\in(3/10,1/3)$，故 $\|\xi\|>1/4,\ \|2\xi\|=1-2\xi>1/3$。负 $m$ 取绝对值。

**所有其余整数方向。** 置 $\beta=1-\xi\in(2/3,7/10)$，取 $\alpha(x)=(x,\beta-x)$，$x\in J=[3/10,5/12]$。两个分量均落在 $[1/4,5/12]$。对 $h=(m,m)$，有 $\|h\cdot\alpha(x)\|=\|m\xi\|$，故该方向的所有倍频均已控制，且 (4) 给出 (3)。对 $h=(h_1,h_2)$ 且 $h_1\ne h_2$，记 $H=\|h\|_\infty$，剔除
$$
 U_h=\left\{x\in[0,1]:\|(h_1-h_2)x+h_2\beta\|<\kappa_0 H^{-\sigma}\right\}.
$$
非零整数斜率在整个 $[0,1]$ 上覆盖整数个周期，所以 $|U_h|=2\kappa_0H^{-\sigma}$。$U_h=U_{-h}$，而每个高度壳的点数为 $(2H+1)^2-(2H-1)^2=8H$，按正负号配对后至多取 $4H$ 个代表。各禁带长度之和给出其并集的长度上界，因此全部非对角禁带在 $J$ 内共占至多 $8\kappa_0\sum_H H^{1-\sigma}$。式 (2) 给出 $J$ 内正测度的闭余集，任取其中的 $x$ 即得完整的全整数频距。严格禁带的边界合法。

**原参数的严格余量与选点规则。** 用 $\sigma=3$ 和 $\kappa_0=2/343$，由 $\sum_{H\ge1}H^{-2}<2$ 得禁带总长 $<32/343<7/60$。因此保留了原 $\kappa=1/343$，同时有统一的算术余量。若需唯一可计算的见证，可从 $J$ 二分：在每一级选一个具有正余集测度的子区间，并以如下有限判据作证。对候选子区间 $I$，取到高度 $R$ 的禁带并集的有理外包，若扣除其在 $I$ 内的上界和尾界 $8\kappa_0/R$ 后仍有正长度，就保留该 $I$。有限禁带是可计算端点区间，其长度上界可从外部逼近；$\xi$ 的收敛分数和 (4) 给出所需包围。对两个子区间及递增的 $R$、精度交错搜索，任选固定顺序打破同时命中的平局。父区间的正测度保证至少一子区间有正测度，因此每一级终止。闭余集与各层选定闭区间的交非空；区间长度折半，故极限唯一且仍属闭余集。这个选法不需要决定某个端点是否恰在一条禁带边界上。

## 3. 原冻结参数内的真实物理实现

固定 §2 的一个 $\alpha$，令 $\theta_i=2\pi\alpha_i,\ c_i=\cos\theta_i$。取
$$
 A_1=\operatorname{diag}(2c_1,2c_2),\quad A_2=-I_2,\quad
 x_0=0,\quad x_1=(1,1)^\top,\quad Z_1=(x_1,x_0).
$$
按两期每坐标重排，取实际 $G=\operatorname{diag}(G_1,G_2)$，其中 $G_i=\begin{psmallmatrix}1&-c_i\\-c_i&1\end{psmallmatrix}$。块伴随矩阵 $C_i=\begin{psmallmatrix}2c_i&-1\\1&0\end{psmallmatrix}$ 满足 $C_i^\top G_iC_i=G_i$，且特征值为 $e^{\pm i\theta_i}$。因 $\theta_i\in[\pi/2,5\pi/6]$，$G_i$ 的特征值 $1\pm c_i$ 位于 $[1-\sqrt3/2,1+\sqrt3/2]\subset[1/8,2]$。白化的两块分别是旋转；每块真实初态 $(1,0)$ 的 $G_i$-范数为 1，所以 $r_1=r_2=1$，常值分量为零。对 $B=[A_1\ A_2]$，有 $\|BG^{-1/2}\|_{\rm HS}^2\le8\|B\|_{\rm HS}^2\le80<10^2$。这些是原 $\mathcal P_*$ 的参数。$G$、幅度、初态和 $\alpha$ 在整个见证序列中固定。

按正弦递推，$x_{n+1,i}=\sin((n+1)\theta_i)/\sin\theta_i$，实际相邻拼接 $Z_{n+1}=(x_{n+1},x_n)$ 给 $y_{n+1,i}=(BZ_{n+1})_i=x_{n+2,i}$。保持原核 $K_G(Z,Q)=e^{Z^\top GQ}$、$W_g=BG^{-1/2}\pi_1$、零初值、单位 source 增益、先预测再揭晓和单轨单遍。A1 的归一化标签为 $e^{-1}y_{n+1}$，故物理系数满足
$$
 v_0=0,\qquad
 \|v_{\pm e_i}\|=\frac{e^{-1}}{2\sin\theta_i},\qquad
 p_*=p_{\pm e_1}=p_{\pm e_2}>0 .
$$
这里等质量来自两块固定半径均为 1，$e_i$ 为频率格坐标向量。由 $\sin\theta_i\in[1/2,1]$ 及 $V^2=\sum_{a\in E}\|v_a\|^2/p_a$，得到 $V>0$ 及 $\|v_{e_1}\|/V\ge\sqrt{p_*}/4$。故固定低频 $a=e_1$ 有真实物理耦合。

## 4. 从统一小除数到真实峰值

下述转换也适用于任一固定物理参数组 $\mathcal P$ 内的 $V>0$ 轨道。设 $a\in E=\{0,\pm e_1,\pm e_2\}$ 满足 $\|v_a\|\ge c_{\mathcal P}V$，近共振为 $t=\|h\cdot\alpha\|$，取 $k=a+h,\ K=\|k\|_\infty$。总可选到这样的 $a$：$V^2$ 是五项和且支撑质量有统一正下界。§3 已验证本见证可始终取同一 $a=e_1$。

全谱稿式 (3)–(4) 给出完整外盘零点 $|z_k-\zeta_k|\le C p_k$ 及 $cp_kK^{-2\sigma}\le\delta_k=|z_k|^2-1\le Cp_k$。因为 $t\ge\kappa\|h\|_\infty^{-\sigma}$，位移 $O(p_k)=o(t)$ 在组内一致；因此 $|z_k-\zeta_a|\le C t$。各不同物理支撑角之间因 $\|a-b\|_\infty\le2$ 有共同正分离。当 $K$ 充分大且 $t$ 充分小时，其余物理项在 $z_k$ 的模总和 $\le C V$，而 $a$ 项的模 $\ge c V/t$。缩小 $t$ 的共同阈值后，从真实分子得到
$$
 \|B_{\rm phys}(z_k)\|\ge c V/t.
$$
令 $N_h=\lceil1/\delta_k\rceil$。当 $\delta_k\le1$ 时，$1\le N_h\delta_k\le2$，$(1+\delta_k)^{-N_h}\ge e^{-2}$。由全谱稿式 (7) 的单项下界，
$$
 N_h D_{N_h}^2/V^2\ge c t^{-2},
 \qquad M_{N_h}\asymp_{\mathcal P} \|h\|_\infty.
\tag{5}
$$
后式由 $\log N_h\asymp_{\mathcal P}K\log(K+1)$ 及 $K=\|h\|_\infty+O(1)$。在原组代入 (3) 的 $h=(q_j,q_j)$，取必要的递增子序列即得 (1) 的下界；上界是同一组的已审全谱稿式 (2)。任意固定 $\sigma>2$ 若以其共同 $\kappa$ 满足 (2)，且冻结物理组容纳 §3 的频率截线与固定幅度，也得到 $M_N^{2\sigma}/N$ 的同域峰值匹配。

## 5. 任意非空冻结物理类：实际频距决定峰值

只对具有 $V>0$ 的合法成员取频率像 $\mathcal A_{\mathcal P}$。定义真实共同盒距
$$
 \Psi_{\mathcal P}(R)=\inf_{\alpha\in\mathcal A_{\mathcal P}}
             \min_{0<\|h\|_\infty\le R}\|h\cdot\alpha\|,\qquad R\ge1 .
$$
它满足 $\kappa R^{-\sigma}\le\Psi_{\mathcal P}(R)\le(\lfloor R\rfloor+1)^{-2}$；上界来自把 $(\lfloor R\rfloor+1)^2$ 个相位在圆上排序，取最近的两相位之差。这里保留物理可行性对算术集合的所有限制。

**各整数上界。** 对所有充分大的整数 $N$，
$$
 N\mathcal R_{\mathcal P}(N)\le C_{\mathcal P}\Psi_{\mathcal P}(20M_N)^{-2}.
\tag{6}
$$
全谱稿式 (8) 外的权重和为 $o_{\mathcal P}(V^2/N^2)$。在该稿式 (8) 的主谱内，不同索引之差及其与物理支撑的差的高度均不超过 $20M_N$，且均非零（主谱高度 $\ge M_N/8$）。相应原子角距至少 $2\pi\Psi_{\mathcal P}(20M_N)$。零点角位移为 $O(p_k)=O(N^{-4/5})=o_{\mathcal P}(\Psi_{\mathcal P}(20M_N))$，仍有共同分离。按每个支撑角两侧的短弧距离排序，第 $j$ 个至少有 $c j\Psi_{\mathcal P}(20M_N)$ 的角距。外盘点到支撑的距离至少为其角投影的弦距；因此对真实分子的五个物理项逐项取平方倒数和，再用 Cauchy–Schwarz，得到 $\sum_k\|B_{\rm phys}(z_k)\|^2\le C V^2\Psi_{\mathcal P}(20M_N)^{-2}$，此处和限于主谱。每项径向权重 $\delta_k(1+\delta_k)^{-N}\le C/N$。加回谱外项，再由全谱相对等价取同一物理类的上确界，得 (6)。

**可达峰值与匹配判据。** 对每个充分大的 $R$，选合法成员及 $0<\|h\|_\infty\le R$，满足 $t=\|h\cdot\alpha\|\le2\Psi_{\mathcal P}(R)$。此选法不要求下确界取得。Dirichlet 上界使 $t\to0$，共同 $\kappa$ 使 $\|h\|_\infty\to\infty$。式 (5) 给 $M_{N_h}\le C_{\mathcal P}R$ 及 $N_h\mathcal R_{\mathcal P}(N_h)\ge c_{\mathcal P}\Psi_{\mathcal P}(R)^{-2}$。于是存在组内固定 $N_0,C_1,C_2,c,C$，对所有充分大 $R$ 有
$$
 c\,\Psi_{\mathcal P}(R/C_1)^{-2}
 \ \le\!
 \sup_{\substack{N\ge N_0\ \text{整数}\\ M_N\le R}}
       N\mathcal R_{\mathcal P}(N)
 \ \le C\,\Psi_{\mathcal P}(C_2 R)^{-2}.
\tag{7}
$$
上侧用 (6) 及 $\Psi_{\mathcal P}$ 非增；下侧在算术尺度 $R/C_1$ 使用刚才的见证。放缩是对截断尺度的常数放缩，式 (7) 不假设 $\Psi_{\mathcal P}$ 具有倍增性质。特别地，
$$
 \limsup_{N\to\infty}\frac{N\mathcal R_{\mathcal P}(N)}{M_N^{2\sigma}}>0
 \quad\Longleftrightarrow\quad
 \liminf_{R\to\infty}R^\sigma\Psi_{\mathcal P}(R)<\infty .
\tag{8}
$$
必要性来自 (6)；充分性沿右侧有界子序列使用 $M_{N_h}\le C_{\mathcal P}R$ 与 (5)。若右侧下极限为 $+\infty$，则 (6) 给 $N\mathcal R_{\mathcal P}(N)=o(M_N^{2\sigma})$。同一推理可用于只含一个固定 $V>0$ 轨道的频率像。式 (7)–(8) 是累积峰值及声明幂次的算术判据；其族下侧允许见证成员随尺度变动。对原 $\mathcal P_*$，§§2–4 已给出更强的固定单轨见证。

## 6. 任意冻结类的逐整数匹配：有限算术和

对每个固定 $\mathcal P$ 和合法 $V>0$ 成员，令 $\mathcal J_N$ 为全谱稿式 (8) 的主谱，即 $p_k<N^{-4/5}$ 且 $\|k\|_\infty\le 8M_N$ 的索引。对 $k\in\mathcal J_N$ 记 $K=\|k\|_\infty$。对充分大 $N$，这些 $k$ 都在五点物理支撑之外。直接用真实频率、Bessel 质量与物理系数定义
$$
\begin{aligned}
 b_k&=\frac12\sum_{\ell\in[-6K,6K]^2\cap\mathbb Z^2,\ \ell\ne k}
              p_\ell\bigl(1+i\cot(\pi(k-\ell)\cdot\alpha)\bigr),&
 \rho_k&=\frac{p_k}{|b_k|^2},\\
 U_k&=\sum_{a\in E}\frac{v_a}{1-e^{2\pi i(k-a)\cdot\alpha}},&
 \Phi(N)&=\sum_{k\in\mathcal J_N}\rho_k e^{-N\rho_k}\frac{\|U_k\|^2}{V^2}.
\end{aligned}
\tag{9}
$$
其中 $b_k$ 是全谱稿采用的有限背景值，$\Re b_k\ge c_{\mathcal P}>0$。$U_k$ 是向量和，保留真实目标的幅度与消去。对所有充分大整数 $N$，
$$
 \frac{D_N^2}{V^2}=(1+o_{\mathcal P}(1))\Phi(N),\qquad
 \mathcal R_{\mathcal P}(N)
 =(1+o_{\mathcal P}(1))\!
   \sup_{\mathfrak F_2(\mathcal P),\,V>0}\Phi(N).
\tag{10}
$$
式 (9) 不需要计算或搜索完整外盘的复零点。即便类的共同 $\kappa$ 位于可行边界，式 (10) 仍成立；它把该类的低包络也归约为有限算术和的族上确界，但未把此上确界化成通用闭式幂。

**径向权重与大径向余量。** 全谱稿式 (4) 给出
$$
 \frac{\delta_k}{\rho_k}
  = (1-\tau_{6K}-p_k)\bigl(1+O_{\mathcal P}(p_k K^{4\sigma})\bigr)
  =1+O_{\mathcal P}(e^{-cK\log(K+1)}).
$$
在 $\mathcal J_N$ 内有 $K\ge M_N/8$，故这个相对误差乘 $\log N$ 后仍趋于零。先取 $N\delta_k\le16\log N$，此时
$$
 N|\log(1+\delta_k)-\rho_k|
 \le C(N\delta_k)\bigl(\delta_k+e^{-cK\log(K+1)}\bigr)=o_{\mathcal P}(1),
$$
其中 $\delta_k\le C p_k\le C N^{-4/5}$。于是真实权重 $\delta_k(1+\delta_k)^{-N}$ 与式 (9) 的 $\rho_k e^{-N\rho_k}$ 之比为 $1+o_{\mathcal P}(1)$。在 $\mathcal J_N$ 的另一部分，$N\delta_k>16\log N$ 蕴含 $N\rho_k>8\log N$。对式 (9) 的权重，用 $x e^{-x}\le C e^{-x/2}$ 得单项至多 $C N^{-5}$。这里 $\|U_k\|/V\le C M_N^\sigma$，而 $|\mathcal J_N|\le C M_N^2$；故这部分算术和为 $o_{\mathcal P}(N^{-2})$。相应真实谱项由全谱稿式 (10) 得到同样可略的量级；$\mathcal J_N$ 外的真实谱项也为 $o_{\mathcal P}(V^2/N^2)$。

**物理分子的替换。** 全谱稿式 (4) 后的估计给出 $\|U_k-B_{\rm phys}(z_k)\|\le C V p_k K^{2\sigma}$。在 $\mathcal J_N$ 的低径向部分，以不超过 $C/N$ 的权重取向量差的加权 $\ell^2$ 范数，所得上界为
$$
 C V M_N^{2\sigma+1}N^{-4/5-1/2}.
$$
全谱稿式 (2) 给出 $\sqrt{S(N)}\ge c V N^{-1/2}M_N^{-\sigma-5/2}$，所以范数差相对 $\sqrt{S(N)}$ 趋零，各已略平方余量也相对 $S(N)$ 趋零。对低径向部分先用权重比较，再以加权 $\ell^2$ 三角不等式比较两个分子，得到 $V^2\Phi(N)=(1+o_{\mathcal P}(1))S(N)$。最后用同一稿的真实 Hardy 尾等价，并利用所有相对误差统一于 $\mathcal P$，得到 (10)。

## 7. 尚未覆盖的域与下一步

- 对其他有可行截线的参数组，可把 §2 中的全带预算换成局部证书：固定满足相同一维条件的 $\beta$、一个物理合法的截线区间 $I$ 和有限高度 $R$。扣除前 $R$ 层禁带并集后，若 $I$ 的剩余长度严格大于 $8\kappa\sum_{H>R}H^{1-\sigma}$，即可沿相同对角方向得到固定轨道见证。一般非空或单点有严格算术余量并未在这里推出这一截线不等式。该路线在这些类的首个待证环节正是找到一条满足正剩余长度的可行截线；(7)–(8) 不依赖这个环节。
- 原组的峰值已匹配。要判定原组在**每个**充分大整数上的最坏误差低包络，仍需同时控制近共振的物理分子与径向时间窗。可直接检验全谱稿式 (1) 的主谱：在指定 $N$ 上寻找同一合法族中的 $k$ 使 $N\delta_k$ 落入共同正窗口，同时给 $\|B_{\rm phys}(z_k)\|^2/V^2$ 匹配下界；若阻塞，需沿一列明确的整数证明同域主谱和的匹配上界。将 $N$ 选成 $\lceil1/\delta_k\rceil$ 的办法只保证式 (1) 所报的峰值量词。
