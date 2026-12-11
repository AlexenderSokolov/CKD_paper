# Q1｜衰减源的有限节点判据

作者 @cobalt，v01，待非作者逐式复核。固定[实际混合核、权重和物理读出](cobalt_fock_budget_v01/method_v01.md)，采用[已审完整球逆界](director_shell_inverse_review_v01.md)及[二倍奇阶预算论证的审阅](dyadic_transfer_independent_review_v01.md)。

## 命题

在各个奇反射扇区定义正奇数阶响应
$$
h_{n,j}=T_n^{-1}YC_{j-1}B,\qquad
H_n(z)=\sum_{\substack{1\le j\le n\\j\ {\rm odd}}}z^{(j-1)/2}h_{n,j},\qquad B=e^{-r}.
$$
$Y$ 分别为余弦、正弦读出乘法，$T_n$ 始终取实际核的匹配 Gram。$\smash{H_n(1)}$ 是实际匹配密度。令 $n=2^{k+1}-1$、$m=(n-1)/2$、$q=(m-1)/2=(n-3)/4$。对固定 $\delta\ge0$ 取
$$
r_n=\tfrac12 n^{-\delta},\qquad x_{\ell,n}=\ell r_n/q \quad(0\le\ell\le q).
$$
只考虑 $k\ge2$，所以 $q\ge1$。设两扇区在所有充分大的这些 $n$ 上均满足
$$
\max_{0\le\ell\le q}\|H_n(x_{\ell,n})\|_2\le e^{Cn}(n!)^\beta,\qquad
\beta\ge0,\qquad \beta+\delta/4<1/2 . \tag{1}
$$
令 $a=\max(1/4,\beta+\delta/4)$。那么对两个扇区有
$$
\sum_{1\le j\le n,\ j\ {\rm odd}}\|h_{n,j}\|_2\le e^{C'n}(n!)^a. \tag{2}
$$
因此，对每个 $0<\gamma<(1/2-a)/(2a)$，原物理最小源满足 $d_{\bar U_1}(R)\le C_\gamma R^{-\gamma}$，对全部充分大的实预算 $R$ 成立。各常数可依赖固定系统、$C,\beta,\delta,\gamma$。例如，如果式 (1) 在 $r_n=1/(2n)$ 上以 $\beta=0$ 成立，则每个 $0<\gamma<1/2$ 都可用。每阶需估计 $(n+1)/4$ 个节点。

## 证明

对当前扇区写 $U'=\int B\,\partial_u\Phi(w)\,dm_{\mathbb T}$，其中实际方向 $u^\mathsf T w=Y$、$\|u\|\le1$。积分采用双环面 Haar 概率 $m_{\mathbb T}$。记 $S_n=T_n^{-1}E_{\le n}^*$。逐次 Fock 配对给 $h_{n,j}=S_n U'_j$。完整逆界和 Fock 尾分别给
$$
\|S_n\|^2=\|T_n^{-1}\|\le 14 n!\mu^n,\qquad
\|U'_{>m}\|\le\exp(-\tfrac12 m\log m+O(m)).
$$
其中 $\mu=32/55+32/63$，后一式使用 $\|U'_j\|\le5j(11/2)^{(j-1)/2}/\sqrt{j!}$。由 $m=(n-1)/2$，可取 $L_n=e^{C_0 n}(n!)^{1/4}$ 使 $\|S_n\|\|U'_{>m}\|\le L_n$。

把响应多项式写成 $H_n=G_n+W_n$，其中 $G_n$ 由 $j\le m$ 的层组成，次数至多 $q$。$W_n$ 的最低允许幂次为 $q+1$。各 $U'_j$ 在 Fock 空间正交，所以在 $[0,r_n]$ 有
$$
\|W_n(x)\|
=\left\|S_n\sum_{\substack{m<j\le n\\j\ {\rm odd}}}x^{(j-1)/2}U'_j\right\|
\le r_n^{q+1}L_n . \tag{3}
$$
此外，Cauchy–Schwarz 给
$$
\sum_{\substack{m<j\le n\\j\ {\rm odd}}}\|h_{n,j}\|
\le \sqrt n\,\|S_n\|\Big(\sum_{j>m}\|U'_j\|^2\Big)^{1/2}\le \sqrt n\,L_n . \tag{4}
$$

将有限实 Fourier 空间复化。对 $|z|=1$，以 $x_{\ell,n}$ 处的值作 Lagrange 插值。第 $\ell$ 项分母的绝对值是 $(r_n/q)^q\ell!(q-\ell)!$，分子绝对值至多 $(1+r_n)^q$。求和与 $q!\ge(q/e)^q$ 给
$$
\sup_{|z|=1}\|G_n(z)\|
\le \left(\frac{2e(1+r_n)}{r_n}\right)^q
\max_{0\le\ell\le q}\|G_n(x_{\ell,n})\| . \tag{5}
$$
代入式 (1)、(3)。式 (1) 的项乘以式 (5) 的因子后至多为 $e^{C_1 n}(n!)^{\beta+\delta/4}$，因 $r_n^{-q}=2^q n^{\delta q}$、$q=(n-3)/4$。式 (3) 的项乘以同一因子后至多为 $[2e(1+r_n)]^q r_n L_n$，仍有阶乘指数 $1/4$。由积分取 Fourier 系数，$\|h_{n,j}\|\le\sup_{|z|=1}\|G_n(z)\|$ 对 $j\le m$ 成立。合并这 $q+1$ 层和式 (4) 即得式 (2)。

在两扇区分别以 $g=e^{-4}H_n(1)/b$ 构造物理逼近元。前 $n$ 阶的匹配误差投影后消失，式 (2) 与完整 Fock 尾分别给预算 $e^{a n\log n+O(n)}$ 和残差 $e^{-(1/2-a)n\log n+O(n)}$。按真实相位合并时，两扇区正交。对 $R_n\le R<R_{2n+1}$ 用较低阶逼近元，其中 $R_n=\exp(A n\log(n+2))$，固定 $A>a$ 取到 $2\gamma A<1/2-a$。因为 $\log R_{2n+1}=2A n\log n+O(n)$，所述全大预算幂率成立。$\square$

## 对照现有分层实验

对任何一组实响应向量，等概率独立变号的平方范数均值为 $\sum_j\|h_{n,j}\|^2$。因此最大变号范数 $M_n$ 满足
$$
\big(\sum_j\|h_{n,j}\|^2\big)^{1/2}\le M_n\le\sum_j\|h_{n,j}\|
\le\sqrt{(n+1)/2}\,M_n .
$$
这允许用逐层界或节点界控制最大变号范数的阶乘指数。分层运行在 $n=17$ 的余弦、正弦扇区分别给出 $M_n/\|H_n(1)\|\ge2.7181310608386$ 与 $\ge3.2730566815854$，记录的是实际权重下的有限抵消幅度。此次运行尚未检验式 (1) 的节点族。第一处未证估计正是式 (1) 对全部后续二倍阶及两个扇区的一致上界。