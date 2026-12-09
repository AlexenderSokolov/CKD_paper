# A2.3-uniform 单频算术类的匹配尺度与边界

作者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6，作者稿待独立审查。冻结 A2.3-uniform 题 SHA-256 为 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68。实读工作树 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。冻结注册表 SHA-256 为 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740。A 卡 §5.4 允许在明确的无界整数子序列上匹配。

| 依据 | SHA-256 |
| --- | --- |
| [A 卡](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [A2 真实单频圆](A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [真实单频完整上包络](A2_single_frequency_endpoint_upper.md) | fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4 |
| [同一物理目标的局部下界](A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |

## 结论与量词

固定真实圆 $x_t=R_{2\pi t\alpha}e_1$、$A_1=0,A_2=R_{4\pi\alpha}$、$z_t=(x_t,x_{t-1})$、实际 $G=I_4$、$B=[0\ R_{4\pi\alpha}]$，保持物理 $W_g=BG^{-1/2}\pi_1$、原指数 Fock 核与零初值单位增益单轨单遍。$D_N$ 为相对整轨可见目标的 HS 误差，$N$ 计真实标签更新，$M_N=\log N/\log\log N$。固定 $\kappa>0,\sigma\ge1$，令
\[
\mathcal A=\mathcal A_{\kappa,\sigma}
=\{\alpha\in(0,1/2):\ \|q\alpha\|\ge\kappa q^{-\sigma}\quad(q\ge1)\},\qquad
E_{\mathcal A}(N)=\sup_{\alpha\in\mathcal A}D_N(\alpha)^2 .
\]
假定 $\mathcal A$ 非空。对 $\kappa>0$，非空性已蕴含 $\sigma\ge1$，因为无理角有无穷多个收敛分母满足 $\|q\alpha\|<1/q$。设 $K_\sigma(\alpha)=\inf_{q\ge1}q^\sigma\|q\alpha\|$，$\kappa_*(\sigma)=\max_{0\le\alpha\le1/2}K_\sigma(\alpha)$。最大值存在，因为 $K_\sigma$ 是连续函数族的下确界，因而上半连续。两端为零，$\sqrt2-1$ 给出正值。

- $\sigma=1$ 时，任意非空类都在无界子序列上匹配 $M_N^2/N$，任取类内一条固定轨道便可作下界见证。
- $\sigma>1$ 且 $0<\kappa<\kappa_*(\sigma)$ 时，存在一条固定合法频率及无界整数子序列达到 $M_N^{2\sigma}/N$。结合既有全整数族上界，给出同类的匹配上包络。
- 对任意非空类，包括 $\kappa=\kappa_*(\sigma)$，$M_N^{2\sigma}/N$ 在某无界子序列上匹配，当且仅当
\[
\liminf_{q\to\infty}\ \inf_{\alpha\in\mathcal A}q^\sigma\|q\alpha\|<\infty .
\tag{1}
\]
若 (1) 失败，则 $E_{\mathcal A}(N)=o(M_N^{2\sigma}/N)$。下文给出边界单点类，其匹配上包络确为 $M_N^2/N$。
- 所有这些类都另有同一组只依赖 $\sigma$ 的无界整数，使 $N E_{\mathcal A}(N)/M_N^{2\sigma}\to0$。因此在 $(1/4,1)$ 类，连分数选择可以命中匹配子序列，但全大整数的 $M_N^2/N$ 匹配下界不存在。

## 从近共振到真实 Hardy 尾

完整真实 Hardy 表示采用已送审稿的同一归一化与正负角色。令 $\zeta_j=e^{2\pi i j\alpha}$、$p_j=e^{-2}I_{|j|}(2)$，则
\[
A(z)=\sum_{j\in\mathbb Z}\frac{p_j}{1-z\bar\zeta_j},\qquad
B_{\rm phys}(z)=\frac{e^{-1}\zeta_1^2}{1-z\zeta_1},\qquad
F=B_{\rm phys}/A,\qquad D_N^2=\|\mathcal T_NF\|_2^2 .
\tag{2}
\]
$\mathcal T_N$ 保留次数至少 $N$，复合两实输出保留平方和。物理角色 $e=-1$ 的分子系数模恒为 $e^{-1}$。此处 $\|\cdot\|_2$ 是归一化 Hardy 范数，$\|F\|_2\le\|W_g\|_{\rm HS}=\sqrt2$。质量满足 $e^{-2}/j!\le p_j\le e^{-1}/j!$ 与 $p_{j+1}/p_j\le1/(j+1)$（$j\ge0$）。

取 $q$ 大，允许 $\alpha$ 随 $q$ 在同一类内变化，且假设 $\|q\alpha\|\le L q^{-\sigma}$，其中 $L$ 先固定。令 $\ell=q-1$、$\xi=\zeta_\ell$、$d=|1-\xi\bar\zeta_e|$、$p=p_\ell$。由共同算术界，
\[
d\asymp_{\kappa,\sigma,L}q^{-\sigma},\qquad
B_*=B_{\rm phys}(\xi),\quad |B_*|=e^{-1}/d .
\]
取 $H=\sum_{|j|\le2q,\ j\ne\ell}p_j/(1-\xi\bar\zeta_j)$。将 $e$ 的极点取出，得到 $H=p_e/(1-\xi\bar\zeta_e)+O(1)$，且 $p_0/2\le\Re H\le1/2$。为核对余项的一致性，取 $J=\lfloor\log q\rfloor$。对 $|j|\le J$ 且 $j\ne e$，由共同算术界及三角不等式，分母模至少 $c_\kappa(1+|j-e|)^{-\sigma}$，因为 $d\ll(J+1)^{-\sigma}$。乘质量后以 $\sum_jp_j(1+|j-e|)^\sigma$ 控制。对 $J<|j|\le2q$ 且 $j\ne\ell$，逆分母至多 $C_\kappa q^\sigma$。乘 $J$ 外阶乘尾后趋零。故 $|H|\asymp d^{-1}$，一致于这些角。完整盒外质量 $\tau_{2q}=\sum_{|j|>2q}p_j$ 满足 $(\tau_{2q}/p)q^b\to0$ 对每个固定 $b>0$。

写 $h=p/H$、$\Delta=|1+h|-1$、$v=(1+h)/|1+h|$、$r=1-\Delta$。直接计算给 $\Delta\asymp p d^2>0$、$|1-v|\lesssim pd$，对大 $q$ 有 $1/2\le r<1$。在变量 $w$ 上比较完整函数 $F_r(w)=F(r\xi v w)$ 与
\[
R(w)=\frac{B_*}{H}-\frac{B_*p}{H^2(1+h)}\frac1{1-\lambda w},
\qquad \lambda=\frac{r}{1+\Delta}.
\]
当 $w=e^{i\theta}$、$|\theta|\le\sqrt\Delta$ 时，$r\xi vw$ 与 $\xi$ 的距离至多 $C\sqrt\Delta$。除 $\ell$ 外的保留原子在 $\xi$ 的逆分母至多 $Cq^\sigma$，扰动远小于最小距离。因此保留背景变化为 $O(q^{2\sigma}\sqrt\Delta)$，分子变化也为 $O(q^{2\sigma}\sqrt\Delta)$。完整盒外部分由径向距离给 $O(\tau_{2q}/\Delta)$。真实分母与模型分母各有共同正实部下界，逐项相减给
\[
\sup_{|\theta|\le\sqrt\Delta}|F_r(e^{i\theta})-R(e^{i\theta})|
 \le C\left(q^{2\sigma}\sqrt\Delta+
        q^\sigma(q^{2\sigma}\sqrt\Delta+\tau_{2q}/\Delta)\right)=o(1).
\tag{3}
\]
全圆上 $\|F_r\|_2\le\sqrt2$、$\|R\|_2\le Cq^\sigma$。这些余项仅用固定的 $\kappa,\sigma,L$。

对 $1\le N\le1/\Delta$，用检验函数 $\Psi(w)=w^N(\Delta/(1-rw))^2$。其 $L^1$ 范数至多 $\Delta$、平方 $H^2$ 范数至多 $2\Delta$，在 $|\theta|>\sqrt\Delta$ 上的 $L^2$ 范数为 $O(\Delta^{5/4})$。第一条来自 $\Delta^2/(1-r^2)\le\Delta$。第二条来自 $\Delta^4\sum_{m\ge0}(m+1)^2r^{2m}\le2\Delta$，第三条由平方积分中的 $\Delta^4|\theta|^{-4}$ 界给出。式 (3) 因此使 $|\langle F_r-R,\Psi\rangle|=o(\Delta)$。模型上的内积为
\[
\langle R,\Psi\rangle=-\frac{B_*p}{H^2(1+h)}
             \frac{\Delta^2\lambda^N}{(1-r\lambda)^2}.
\]
这里内积对第一变量线性，$1-r\lambda\asymp\Delta$，$\lambda^N$ 有共同正下界。配对模至少 $c p d$，而 $\Delta/(pd)\asymp d\to0$。真实配对也有同阶下界。因 $\Psi$ 的低阶系数为零且径向限制只能减小系数模，
\[
D_N^2\ge\|\mathcal T_N F_r\|_2^2
 \ge \frac{|\langle F_r,\Psi\rangle|^2}{\|\Psi\|_2^2}
 \ge c\,p \qquad (1\le N\le1/\Delta).
\tag{4}
\]
取 $N_q=\lfloor1/\Delta\rfloor$，则 $N_q\Delta\ge1/2$，$N_qD_{N_q}^2\ge c d^{-2}\ge c' q^{2\sigma}$，且 $\log N_q=(q-1)\log(q-1)+O(q)$。这给出 $M_{N_q}\asymp q$ 和所需下界。由于 $N_q\to\infty$，可取严格递增的子列。若需可认证整数，可取 $N_q\Delta\in[1/3,1]$ 的整数，以外向比较选择，毋须判定地板等号。每一步调用 (2) 的完整真实圆和真实物理分子。

若 (1) 成立，取一组 $q$ 与同类角满足上面的固定 $L$ 即可。在 $\sigma=1$ 的任意非空类中，任取一条频率，连分数收敛分母自动给 $\|q\alpha\|<1/q$ 的无限序列，故可在同一固定频率上使用 (4)。

## 严格低于最大常数的构造

令 $\sigma>1$，取 $0<\kappa<\kappa'<\kappa_*(\sigma)$，选 $\beta\in(0,1/2)$ 使 $K_\sigma(\beta)>\kappa'$。对任意候选无理角，以 $p_i^{\rm cf}/q_i$ 表示其连分数收敛分数，从 $q_0=1$ 开始。以 $\delta_i=|q_i\alpha-p_i^{\rm cf}|=\|q_i\alpha\|$ 表示误差，完全商公式给
\[
(q_{i+1}+q_i)^{-1}<\delta_i<q_{i+1}^{-1}.
\tag{5}
\]
当 $q_i\le q<q_{i+1}$，有 $\|q\alpha\|\ge\delta_i$。具体地，相邻两个收敛分数的整数向量行列式模为一，误差异号。把任意 $(p,q)$ 按这两向量展开，若后一向量的系数非零且 $0<q<q_{i+1}$，两系数必须异号，故两项误差同号相加，模至少 $\delta_i$。若后一系数为零，结论由前一系数的非零整数倍得到。因此逐个收敛分母验证 $\delta_i\ge\kappa q_i^{-\sigma}$ 足以验证全体正整数。

先保留 $\beta$ 的一段长度 $m$ 的前缀。对保留的 $i<m$，$q_{i+1}$ 固定且 $q_{i+1}< q_i^\sigma/\kappa'$，由 $\beta$ 的算术界及 (5) 得到。对足够大的此类 $q_i$，有 $q_i^\sigma/\kappa'+q_i\le q_i^\sigma/\kappa$，故任何后续数字都留有合法余量。较小的 $q_i$ 只有有限多个，可把 $m$ 取大到足以保住这些严格不等式。具体地，长度 $m$ 的同前缀区间直径至多 $q_m^{-2}$，而每个固定 $|q_i\alpha-p_i^{\rm cf}|$ 是连续函数。前缀可一次选定。

从 $i=m$ 开始令 $a_{i+1}=\lfloor c_0 q_i^{\sigma-1}\rfloor$，其中 $c_0=1/(4\kappa)$。$m$ 足够大时这些都是正整数，且
\[
\tfrac12c_0 q_i^\sigma\le q_{i+1}=a_{i+1}q_i+q_{i-1},
\qquad q_{i+1}+q_i\le c_0 q_i^\sigma+2q_i\le q_i^\sigma/\kappa.
\]
于是整条固定无理 $\alpha$ 属于 $\mathcal A$，每个 $i\ge m$ 又有 $\kappa q_i^{-\sigma}\le\|q_i\alpha\|\le 2c_0^{-1}q_i^{-\sigma}$。用 (4) 得到同一固定轨道上的匹配子序列。构造只用先固定的共同常数；若要求算法给出数字，可用有效算术输入和外向包围检查严格余量，并在保证同一双边界的区间内选整数，避开精确取整等号。存在性证明无需假定任意真实 $\kappa,\sigma$ 可计算。


## 极限常数的必要且充分条件

记
\[
S_K=\max\!\left(1,\ \sup_{\alpha\in\mathcal A}\ 
                   \max_{1\le |h|\le 2K}|1-e^{2\pi i h\alpha}|^{-1}\right).
\]
共同算术界给 $S_K\le C_{\kappa,\sigma}K^\sigma$。若 (1) 失败，则对任意 $L>0$，充分大的 $|h|$ 都满足 $\inf_{\alpha\in\mathcal A}|h|^\sigma\|h\alpha\|>L$。这一段的最大逆分母至多 $C K^\sigma/L$，有限个较小的 $h$ 给固定上界。因此 $S_K=o(K^\sigma)$。

以下说明 $S_K$ 如何进入已送审上界证明。令 $F_K$ 为保留 $|j|\le K$ 的分母及完整物理分子的有理函数。其不同圆周原子的最小弦距至少 $S_K^{-1}$。在各原子周围取半径 $c/S_K$ 的不交小弧，去掉该原子后，剩余 Cauchy 和及其角导数分别至多 $CS_K$ 和 $CS_K^2$。若弧围住物理极点，先从 $F_K$ 减去该点的固定比例 $b_e/p_e$，同时消掉分子的极点。在弧内分母写为 $P_K/2+iY$，$P_K\ge p_0$，自身原子质量为 $p_l$ 时 $-Y'>0$ 且 $-Y'\le C(S_K^2+Y^2)/p_l$。以 $Y$ 积分给每弧的导数平方上界 $CS_K^4/p_l$，其中积分
\[
\int_{\mathbb R}\frac{S_K^2+y^2}{((P_K/2)^2+y^2)^2}\,dy\le C S_K^2
\]
由 $P_K\ge p_0$ 控制。补弧导数平方至多 $CS_K^6$。用 $\sum_{|l|\le K}1/p_l\le C/p_K$ 和 $p_K S_K^2\le C$，故
\[
\|\mathcal T_N F_K\|_2\le C S_K^2 /(N\sqrt{p_K}) .
\tag{6}
\]

从 $I=[-K,K]$ 逐个加入 $\xi=\zeta_{\pm j}$，$j>K$，记旧分母 $A_I$。使用已送审上界的单极点模型，$A_*=A_I(\xi)$、$B_*=B_{\rm phys}(\xi)$、$p=p_j$、$Q=(1+p/A_*)^{-1}$。真实增量记 $G_\xi$，模型记 $R_\xi$。模型几何尾的精确平方范数及模型误差满足
\[
\|\mathcal T_N R_\xi\|_2^2
 =\frac{|B_*|^2p}{|A_*|^2(2\Re A_*+p)}|Q|^{2N}
 \le C |B_*|^2\min(p,(N+1)^{-1}),
\qquad
\|G_\xi-R_\xi\|_2\le C j^{3\sigma}p_j^{3/4}.
\tag{7}
\]
这里 $\Re A_*\ge p_0/2$。后一界以旧原子间距及半径 $\sqrt{p_j}$ 的小弧为依据。两项范数可和，故完整 $F=F_K+\sum_{\xi}G_\xi$ 在 $H^2$ 成立。物理点和 $\xi$ 都在 $[-j,j]$ 的角色内，故 $|B_*|\le C S_j$。

取满足 $p_K\ge K^{2\sigma}/N$ 的最大 $K$，则 $K\asymp M_N$。若 $S_K=o(K^\sigma)$，式 (6) 给有限部分 $o(K^\sigma/\sqrt N)$。固定整数 $b>2\sigma$，从 $p_{K+1}<(K+1)^{2\sigma}/N$ 和相邻比得 $p_{K+1+b}<1/N$。前 $b$ 个大小索引的模型尾用 (7) 的 $(N+1)^{-1}$ 项和 $S_j=o(j^\sigma)$，合计 $o(K^\sigma/\sqrt N)$。其余的模型尾用 $p_j$ 项及
\[
\sum_{j\ge K+1+b}j^\sigma\sqrt{p_j}\le C K^\sigma/\sqrt N .
\]
乘上 $\sup_{j>K}S_j/j^\sigma\to0$，也给 $o(K^\sigma/\sqrt N)$。模型余项合计至多 $C K^{3\sigma}p_{K+1}^{3/4}\le C K^{9\sigma/2}N^{-3/4}=o(K^\sigma/\sqrt N)$。这些界对全类一致，故得 $E_{\mathcal A}(N)=o(M_N^{2\sigma}/N)$。结合 (4)，这证明 (1) 的必要性与充分性。

在极限常数处，非空性允许算术障碍实际发生。取 $\alpha_0=\sqrt2-1$ 和 $\sigma_*=\log(1+\sqrt2)/\log 2>5/4$。$q=1,2$ 两项在 $\alpha_0$ 同取 $\alpha_0$。对任意 $\alpha<\alpha_0$，第一项给 $K_{\sigma_*}(\alpha)<\alpha_0$；对 $\alpha>\alpha_0$，第二项 $2^{\sigma_*}(1-2\alpha)$ 给同样的严格不等式。对 $\alpha_0$，设 $m$ 为 $q\sqrt2$ 的最近整数，则 $|2q^2-m^2|\ge1$，给
\[
q^{\sigma_*}\|q\alpha_0\|
 \ge \frac{q^{\sigma_*-1}}{2\sqrt2+1/(2q)}>5/12>\alpha_0
 \qquad (q\ge3).
\]
严格界用 $(1+\sqrt2)^4>2^5$、$3^{1/4}>5/4$ 和 $2\sqrt2+1/6<3$。因此 $\kappa_*(\sigma_*)=\alpha_0$、$\mathcal A_{\alpha_0,\sigma_*}=\{\alpha_0\}$。最近整数界也给 $\alpha_0\in\mathcal A_{1/4,1}$。应用真实单频上包络与 Pell 子序列下界，该极限常数类的匹配尺度为 $M_N^2/N$，严格小于 $M_N^{2\sigma_*}/N$。对其余给定的极限常数类，(1) 精确隔离了判定 $M_N^{2\sigma}/N$ 是否匹配所需的算术信息。若 (1) 失败，上述小 $o$ 结论本身不给该类更小包络的匹配阶。

## 阶乘质量之间的全整数障碍

以下在任意固定 $\kappa,\sigma$ 上给出避开上包络匹配的无界整数序列，特别适用于 $(1/4,1)$。关键是按同一个物理方向估计式 (7) 中的 $|B_*/A_*|$。

仍考虑大小 $j$ 的新增原子，取 $J=\lfloor\log j\rfloor$，记 $d_e=|\xi-\zeta_e|$。若 $d_e\ge c_\kappa(J+1)^{-\sigma}$，则 $|B_*|\le C(J+1)^\sigma$、$|A_*|\ge p_0/2$，故 $|B_*/A_*|\le C(J+1)^\sigma$。若 $d_e<c_\kappa(J+1)^{-\sigma}$，把 $c_\kappa$ 选到使所有 $|k|\le J$、$k\ne e$ 的弦距满足 $|\xi-\zeta_k|\ge|\zeta_e-\zeta_k|/2$。于是低索引背景之和的模至多 $C\sum_kp_k(1+|k-e|)^\sigma$。其余旧原子 $J<|k|\le j$ 与 $\xi$ 的逆弦距至多 $Cj^\sigma$，故加权背景为 $o(1)$。在这一区域 $A_*=p_e/(1-\xi\bar\zeta_e)+O(1)$，且 $d_e\to0$，所以 $|B_*/A_*|\le C$。两种情况给
\[
|B_*/A_*|\le C(1+\log j)^\sigma,\qquad
\|\mathcal T_N R_\xi\|_2^2\le C(1+\log j)^{2\sigma} p_j .
\tag{8}
\]
式 (8) 用的是同一个有限增量的真实分母和真实分子。完整谱仍通过 (7) 的可和误差及 $H^2$ 极限进入结论。

对每个充分大整数 $K$，设
\[
n_K=\left\lfloor K^{2\sigma+1/2}/p_K\right\rfloor .
\]
这是趋于无穷的整数序列，可取严格递增段。质量界给 $M_{n_K}\asymp K$。式 (6) 以 $S_K\le C K^\sigma$ 给有限部分的尾平方至多 $C K^{4\sigma}/(n_K^2p_K)$。式 (8) 的尾范数从 $j=K+1$ 起求和，由相邻比得至多 $C(1+\log K)^\sigma\sqrt{p_{K+1}}$。式 (7) 的余项和至多 $CK^{3\sigma}p_{K+1}^{3/4}=o(\sqrt{p_{K+1}})$。平方并统一于 $\alpha$，得
\[
\frac{n_K E_{\mathcal A}(n_K)}{M_{n_K}^{2\sigma}}
\le C\left(\frac{K^{2\sigma}}{n_K p_K}
    +\frac{n_K p_{K+1}(1+\log K)^{2\sigma}}{K^{2\sigma}}\right)
\le C\,\frac{(1+\log K)^{2\sigma}}{\sqrt K}\longrightarrow0 .
\tag{9}
\]
因此，对 $(1/4,1)$ 的真实单频族，即使允许频率随 $N$ 变化，也无法取得全大整数的 $M_N^2/N$ 同阶下界。已审固定频率的 Pell 子序列下界和全整数族上界共同给出严格正的归一化上极限，式 (9) 给归一化下极限为零。冻结合同允许的匹配子序列与这两个量词同时成立。
