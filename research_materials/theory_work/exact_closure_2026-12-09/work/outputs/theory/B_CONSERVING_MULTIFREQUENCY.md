# B2.2　固定任意有限频的实际 Haar 乘子与联合深度界

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。冻结 B2.2 问题 SHA-256 为 fc8a615eadcea7d7bdb8761cd7b7401299c3c69fdedb6a62ab98f00b8f058509。依赖两项已双审接口 [B2.1](B2.md) 与 [R0.1](../baseline/PROPAGATION_NORM_ERRATUM.md)。按同一实际系统逐式退回 [B0](../../inputs/round2/results/B_exact_depth/B0_canonical_corrections.md) 与 [B1](../../inputs/round2/results/B_exact_depth/B1_orbit_propagation.md)。本文为作者稿。

固定一个真实实值 AR(2)、初态、同一物理 \(B\)、实际 \(G\succ0\) 以及指数 Fock 核。令 \(w_t=G^{1/2}z_t\)，\(z_t=(x_t,x_{t-1})\)。本题的卷积子域中实际动力学在实际轨道线性张成上对 \(G\) 等距，白化轨道有固定有限 \(m\ge1\) 个正交非零旋转平面及可选正交静态分量。取 \(\theta_t\in\mathbb T^m\) 且 \(\theta_s-\theta_t=(s-t)\alpha\)，设 \(h\cdot\alpha\notin\mathbb Z\) 对每个 \(0\ne h\in\mathbb Z^m\) 成立。对应于 [B2.3](B_METRIC_ORBIT.md) 的一般实际 \(G\) 非卷积情形须使用二变量核。下面的每个 \(T,L\) 上界均用同一个实际 matched row(source)，末槽读取 \(T-1\) 条历史真标签，\(L\ge0\) 为深度整数，不动单位增益和零初值。误差为物理末槽原单位 Euclidean 范数。

## 1. 实际模式和理想层

写 \(w(\theta)=c+\sum_{i=1}^m r_i(a_i\cos(2\pi\theta_i)+b_i\sin(2\pi\theta_i))\)，令 \(x_i=r_i^2>0\)、\(X=\sum_i x_i\)，\(D=BG^{-1/2}\)。真标签 \(y(\theta)=D w(\theta)\) 的非零系数在 \(S\subseteq\{0,\pm e_1,\ldots,\pm e_m\}\)，
\[
u_0=Dc,\qquad u_{e_i}=\tfrac12 r_iD(a_i-i b_i),\qquad u_{-e_i}=\overline{u_{e_i}}.
\]
模式为零可从 \(S\) 删除。用复空间处理 \(u_j\) 时，阵列 \(A\) 和余差矩阵仍为实阵，负频与正频相加得到同一个真实物理输出。这里使用未除以 Fock 自核平方根的 \(y\)，所以无需再乘回归一化因子。

每个原自核和每个未归一化核值都有相同的 \(c\) 因子。对正的整行常数相除，实际 matched row 为
\[
k(\delta)=\exp\bigl(\textstyle\sum_i x_i\cos(2\pi\delta_i)\bigr),\quad
A_{ts}=\mathbf1_{s\le t}\,k(\theta_s-\theta_t)/Z_t,\quad Z_t=\sum_{s\le t}k(\theta_s-\theta_t).
\]
\(e^{-X}\le k\le e^X,\ k(0)=e^X,\ Z_t\ge t e^{-X}\)。逐平面将 \(e^{(x_i/2)e^{2\pi i\delta_i}}\) 和 \(e^{(x_i/2)e^{-2\pi i\delta_i}}\) 相乘，得到双边正系数 \(c_h=\prod_i I_{|h_i|}(x_i)\)。级数绝对可和，和为 \(e^X\)。可在实相位积分中逐项交换求和。Haar 分母为 \(c_0=\prod_i I_0(x_i)\)。第 \(j\) 个乘子 \(\lambda_j=c_j/c_0\)，来自积分中的 \(c_{-j}=c_j\)，因而
\[
\lambda_0=1,\quad \lambda_{\pm e_i}=I_1(x_i)/I_0(x_i),\quad
0<\lambda_{\pm e_i}<1 .
\]
最后一个严格界来自 Bessel 正级数和 \(I_0-I_1=\int_0^1 e^{x_i\cos(2\pi v)}(1-\cos(2\pi v))\,dv>0\)。
令 \(q_j=1-\lambda_j\) 并规定 \(0^0=1\)。理想物理层为 \(f_\ell(\theta)=\sum_{j\in S}u_j q_j^\ell e^{2\pi i j\cdot\theta}\)。直流在理想部分从第一层起消失，实际有限前缀仍有严格过去标签所产生的强迫。

## 2. 双边真实有限前缀差

令 \(M=I-A\)、\(D_A=\operatorname{diag}(A)\)，\(P_T\) 为在同一个前缀上读取相位函数。原 matched row 只把 \((A-D_A)y\) 用作标签头，故真实残差满足 \(r^{(\ell+1)}=M r^{(\ell)}+D_Ay\)。减去理想递推后有
\[
\rho^{(\ell+1)}=M\rho^{(\ell)}+D_Ay+MP_Tf_\ell-P_Tf_{\ell+1},\qquad \rho^{(0)}=0 .
\]
对一个实际模式 \(j\)，强迫的第 \(t\) 个块，除去 \(u_j e^{2\pi i j\cdot\theta_t}\)，等于
\[
\frac{e^X+q_j^\ell\sum_{s\le t}
          k(\theta_s-\theta_t)(\lambda_j-e^{2\pi i j\cdot(\theta_s-\theta_t)})}{Z_t}.
\tag{1}
\]
求和核的 \(h\) 系数为 \(\lambda_j c_h-c_{h-j}\)，其零角色恰消去。负频及组合频率保留在原和内。式 (1) 对所有 \(t,\ell\) 成立，包括 \(t=1\)。首槽无标签，直接回得 \(r_1^{(L)}=y_1\) 对所有 \(L\)。\(L=0\) 时 \(r_T=y_T\)。

设 \(\beta_h(t)=\min(t,|\sin(\pi h\cdot\alpha)|^{-1})\) 对 \(h\ne0\)。几何和、\(q_j^\ell\le1\) 和 \(Z_t\ge te^{-X}\) 给每模式、每层的槽强迫范数上界
\[
F_{j,t}=\frac{\|u_j\|}{t}
\left(e^{2X}+e^X\sum_{h\ne0}|c_{h-j}-\lambda_j c_h|\,\beta_h(t)\right).
\tag{2}
\]
这给任一固定非共振频率的逐系统证书。若实际有效 \(\kappa>0,\sigma\ge1\) 满足
\(\|h\cdot\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa\|h\|_\infty^{-\sigma}\)，可把 \(\beta_h(t)\) 替换为 \(\|h\|_\infty^\sigma/(2\kappa)\)，得到 \(F_{j,t}\le F_j/t\)，令 \(F=\sum_{j\in S}F_j\)。

这些和有可计算的统一尾。令 \(s_i=x_i/2\)。Bessel 级数给 \(I_n(x_i)\le e^{s_i^2}s_i^n/n!\)，所以
\[
\sum_h c_h e^{\rho|h|_1}\le
E_\rho:=e^{\sum_i s_i^2}\prod_{i=1}^m(2e^{s_i e^\rho}-1).
\]
对任意整数 \(P\ge0\)，在 \(|h|_\infty>P\) 有
\(\|h\|_\infty^\sigma\le(\sigma/e)^\sigma e^{|h|_1}\) 及 \(e^{|h|_1}\le e^{-P-1}e^{2|h|_1}\)，因此
\[
\sum_{|h|_\infty>P}|c_{h-j}-\lambda_j c_h|\|h\|_\infty^\sigma
\le(\sigma/e)^\sigma e^{-P-1}(e^{2|j|_1}+\lambda_j) E_2 .
\tag{3}
\]
无小除数常数时，先以 \(\beta_h(t)\le t\) 乘未加权尾，(3) 可用约定 \(\sigma=0\) 和系数 1。有限格点的 Bessel 级数用后继比 \(s_i^2/[(k+1)(k+n+1)]\) 小于定好的有理数后几何包围，无需截断算法本身。式 (2) 与 (3) 使振幅、频数、频距、物理标签四类参数都可直接计算。

## 3. 加权诱导估计和有序联合改进

在小除数条件下，记 \(C_\alpha=(2\kappa)^{-1}\sum_{h\ne0}c_h\|h\|_\infty^\sigma\)。中心化 \(k(\theta_s-\theta_t)-c_0\) 的所有前缀和绝对值至多 \(C_\alpha\)，用同一个几何和与 \(c_h\) 的正性。对 \(s^{-1/2}\) Abel 求和给相同带权界。设 \(g=e^X-1>0\)，
\[
t_*=\max\bigl(1,\lceil2C_\alpha/c_0\rceil,\lceil(12C_\alpha/(c_0g))^2\rceil\bigr),
\qquad K_m=2+e^X-\min(g/2,2/t_*).
\]
当 \(t\ge t_*\) 时，\(Z_t\ge tc_0-C_\alpha\)，用 \(\sum_{s\le t}s^{-1/2}\le2\sqrt t\) 给 \(W_t=\sum_{s\le t}A_{ts}\sqrt{t/s}\le2+6C_\alpha/(c_0\sqrt t)\le2+g/2\)。对任意 \(t\)，还有 \(W_t\le1+e^X\)。为证后一式，把行权放缩到 \([1,e^{2X}]\)，取 \(r=1+e^X\)。对 \(u_s=\sqrt{t/s}\)，行分子的 \(\sum a_s(u_s-r)\) 至多 \(\sum[(u_s-r)+(e^{2X}-1)(u_s-r)_+]\)。除以 \(t\) 后，由两项随 \(s/t\) 下降而不超过相应积分 \(2-r+(e^{2X}-1)/r=0\)。因此对 \(t<t_*\) 用 \(A_{tt}=e^X/Z_t\ge1/t\) 即得 \(1+W_t-2A_{tt}\le2+e^X-2/t_*\)。结合 R0.1，\(M\) 在 \(\|u\|_*=\max_{t\le T}\sqrt t\|u_t\|\) 下统一至多 \(K_m\)，且 \(3<K_m<2+e^X\)。

式 (1) 与 (2) 使每模式的强迫 \(\|\cdot\|_*\) 至多 \(F_j\)。迭代并合成真实模式得
\[
\|r_T^{(L)}-f_L(\theta_T)\|
\le\frac{F}{\sqrt T}S_L(K_m),\qquad
S_L(K)=\sum_{a=0}^{L-1}K^a .
\tag{4}
\]
同一强迫还满足有序级数
\[
\|r_T^{(L)}-f_L(\theta_T)\|
\le \frac{F}{T}
\sum_{k=0}^{\min(L-1,T-1)}\binom L{k+1}
  \frac{(e^{2X}\mathcal H_T)^k}{k!},\quad
\mathcal H_T=\sum_{s<T}s^{-1}.
\tag{5}
\]
\(L=0\) 时和为空。这可由 [BP.2](B_PROPAGATION_FORCING.md) 的同核代入复核。具体地，逐项取绝对值后传播矩阵由 \(I+e^{2X}J\) 主宰，\(J_{ts}=\mathbf1_{s<t}/t\)。有序 \(k\) 次遍历的权和为 \((J^k(1/t))_T \le \mathcal H_T^k/(Tk!)\)，因为每个互异索引集合的 \(k!\) 个次序在普通幂中都出现。先展开矩阵幂，再用 \(\sum_{a<L}\binom ak=\binom L{k+1}\) 即得 (5)。两式可取较小值，再加实际 \(\|f_L(\theta_T)\|\) 或 \(\sum_j\|u_j\| q_j^L\)。

对固定非共振 \(\alpha\) 而无给定小除数常数，可用 \(F_t=\sum_j F_{j,t}\) 和非负阵 \(|M|\) 计算 \(\sum_{\ell<L}(|M|^\ell F_{\bullet})_T\)，原误差仍被逐项主宰。\(F_t\) 非增且趋零，因为每项 \(\beta_h(t)/t=\min(1,[t|\sin(\pi h\cdot\alpha)|]^{-1})\) 下降到零且受到可和系数支配。更保守但对整个尾统一的有限递推为 \(U^{(0)}_t=0,\ U^{(a+1)}_t=F_t+U^{(a)}_t+(e^{2X}/t)\sum_{s\le t}U^{(a)}_s\)。同一 \(F_t\) 初始，每个固定 \(a\) 的 \(U^{(a)}_t\) 非增且趋零，由普通 Cesàro 平均和逐步归纳得到。这覆盖小除数再小的固定非共振轨道。

## 4. 整数准则和物理回退

令 \(U=\sum_{j\in S}\|u_j\|\)，\(q_*=\max_{j\in S}q_j\)。若 \(U=0\) 或 \(\varepsilon\ge U\)，选 \(T=1,L=0\) 即可。当 \(0<\varepsilon<U\) 且 \(q_*>0\)，可取 \(L=\lceil\log(2U/\varepsilon)/\log(1/q_*)\rceil\)；若 \(q_*=0\)，取 \(L=1\)。有小除数证书时再取 \(T=\max(1,\lceil(2F S_L(K_m)/\varepsilon)^2\rceil)\)，(4) 给真实原单位充分误差。没有小除数证书时搜索整数 \(T\) 直到外向上界严格认证 \(U^{(L)}_T<\varepsilon/2\)，由所证趋零保证终止。两路都只计 \(T-1\) 条历史标签和 \(L\) 层。等号处可用更大的经认证整数。这里的整数是充分量。

当 \(m=1,\ c=0,\ y=\operatorname{Re}(\widetilde U e^{2\pi i\theta})\)，\(\sum_{j=\pm1}\|u_j\|=\|\widetilde U\|\)。正负模式的 Bessel 差绝对和相同，\(\lambda_{\pm1}=I_1/I_0\)，故 (2) 的 \(F\) 在小除数替换后正是 B0 的 \(F\)。\(C_\alpha=A_x\)、\(g=e^x-1\)，(4) 保留 B1 的 \(t_*,K_{\rm orb},S_L\) 与真物理单位。对冻结 [A1 两频例](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md)，两个固定实际守恒块的 \(x_i=1\)，由冻结证明的四共轭整数范数取 \((\kappa,\sigma)=(7^{-3},3)\)。该物理例两分量的相同乘子源自两幅度正好相同，一般不同 \(x_i\) 须逐模式评估。某个振幅变零时先删除该旋转平面并重算 \(m,S\)。全部振幅为零时实际核因子为常数，\(A_{ts}=\mathbf1_{s\le t}/t\)，有限层用原残差递推或 (2) 的单直流强迫 \(F_{0,t}=\|u_0\|/t\)。此时右侧的加权诱导常数可用 3，纯零读出各层恒零。共振时先在商角色上合并质量与物理系数，单独适用 B2.4，非共振式中的小除数不用于碰撞角色。
