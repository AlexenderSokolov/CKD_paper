# C2.6 真实均方误差的径向谱与上包络

作者 @cobalt（chat_c3b3d7f3-0f3a-4ed4-9039-55477d1586c6）。本稿证明固定同域的上包络及其匹配子序列，并严格分离谱隙子序列的行为。下包络保留开放，稿件待双非作者复核。

| 冻结依据 | SHA-256 |
| --- | --- |
| [C2.6 原问题条目](../../plan/04_QUESTION_REGISTER.json) | b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2 |
| [注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [C 任务卡](../../tasks/C_L3_L4_ALL_REMAINING.md) | e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3 |
| [C0 正文](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df |
| [旧最优指数稿](C2_sharpness.md) | ba6e0376150e07f877a06605045bfee6b60b4a7366620930159955b4e193f184 |
| [旧对数界及样本评价界](C2_logarithmic_sharpness_bounds.md) | dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee |

## 对象与结论

固定任意偶数 $p=2d\ge2$、$R=R_0>0$、真实实值 AR(2) 的 $B=[A_1\ A_2]$ 和实际 $G\succ0$。独立重启的白化相邻状态对 $w=G^{1/2}Z$ 均匀分布于闭球 $\|w\|\le R$，标签始终为 $BZ$。原 source 使用零初值和单位增益。记 $\nu(w)=e^{-\|w\|^2/2}\Phi(w)$、$W_g=BG^{-1/2}\pi_1$、$a_N=\mathbb E\|W_N-W_g\|_{\rm HS}^2$、$a_0=\|W_g\|_{\rm HS}^2$。$N$ 同时计标签、重启与更新，$B=0$ 时 $a_N\equiv0$。

取 $M_N=\log N/\log\log N$（$N\ge16$）。当 $a_0>0$，
$$
\begin{aligned}
\frac{a_N}{a_0}&=O_{p,R}(M_N^{p+1}/N),\\
0&<\limsup_{N\to\infty}\frac{Na_N}{a_0M_N^{p+1}}<\infty,\qquad
\liminf_{N\to\infty}\frac{Na_N}{a_0M_N^{p+1}}=0,\\
\frac{a_N}{a_0}&\ge c_{p,R}\frac{M_N^{p-1}}{N}\qquad\text{对所有充分大的整数 }N .
\end{aligned}
$$
常数和充分大阈值可依赖固定的 $p,R$。均方误差上包络的对数因子由同阶子序列确定。各时刻的匹配下包络仍需控制。

置 $\mathsf C=\mathbb E[\nu\otimes\nu]$、$P_w=I-\nu(w)\otimes\nu(w)$，$Q_n=\mathbb E[(W_g-W_n)^*(W_g-W_n)]$。下一重启独立给出 $Q_{n+1}=\mathcal T(Q_n)=\mathbb E[P_wQ_nP_w]$。白化球旋转 $U$ 的 Fock 提升把 $\nu(w)$ 变为 $\nu(Uw)$，故此转移与旋转共轭交换。将 $Q_0=W_g^*W_g$ 写为有限个物理一次行的外积和，由迹和转移的线性，$a_N=a_0 h_N$，其中 $h_N$ 对应任一单位一次目标。以下用 $g=\iota_1e$（$e$ 为实单位方向）计算该归一化过程。

## 1. 真实一次角块的有界可逆换基

记 $u=\|w\|^2/R^2$。以 Fock 多项式表示向量，一次角块中沿方向 $e$ 的标准正交坐标 $e_j$ 对应
$$
 \langle e_j,\Phi(w)\rangle=c_j(e\cdot w)u^j,\qquad
 c_j=\frac{R^{2j}}{2^j\sqrt{j!(d+1)_j}},\qquad j\ge0 .
$$
这里 $(b)_j=\prod_{k=0}^{j-1}(b+k)$，$(b)_0=1$。不同 $j$ 属于不同齐次次数。径向范数来自 Fock 内积中单项式的平方范数 $\alpha!$：对 $(e\cdot w)\|w\|^{2j}$ 反复用 $\Delta[(e\cdot w)\|w\|^{2i}]=4i(i+d)(e\cdot w)\|w\|^{2i-2}$，最后在零点求方向导数，得平方范数 $4^j j!(d+1)_j$。此闭子空间由 $\mathsf C$ 保持。对每个次数 $r$ 的分量，球面积分 $\int (v\cdot\omega)^r(e\cdot\omega)\,d\sigma(\omega)$ 在 $r$ 偶数时为零。$r$ 奇数时它等于 $\partial_e\int(v\cdot\omega)^{r+1}d\sigma(\omega)/(r+1)$，所以是 $(e\cdot v)\|v\|^{r-1}$ 的常数倍。先对有限级数应用这一计算，再用 $\mathsf C$ 的有界性延拓。$\mathsf C$ 自伴，故这个子空间也约化它。

在球上 $u$ 的密度为 $d u^{d-1}$，角平均 $(e\cdot\omega)^2$ 等于 $1/p$。写 $\langle \cdot,\cdot\rangle_\rho$ 为 $u^d e^{-\rho u}du$ 上的多项式内积。于是矩阵为
$$
 C_{ij}=\frac{R^2}{2}\,c_i c_j\langle u^i,u^j\rangle_{R^2}.
$$
令 $P_j$ 是该权下的首一正交多项式，$h_j=\|P_j\|_{R^2}^2$。换基 $Ue_j=c_j(e\cdot w)P_j(u)$ 按上述 Fock 坐标表示。它在有限序列上的第 $i,j$ 个条目为 $(c_j/c_i)[u^i]P_j$。正交性和权的严格正性给 $P_j$ 的 $j$ 个根在 $(0,1)$：若内部变号根不足 $j$，用这些根的线性因子之积作测试多项式，乘积定号且积分非零，与低阶正交矛盾。因此 $\left|[u^i]P_j\right|\le\binom ji$。当 $i\le j$，
$$
 \frac{c_j}{c_i}\le (R^2/2)^{j-i}\frac{i!}{j!},
 \qquad |U_{ij}|\le\frac{(R^2/2)^{j-i}}{(j-i)!}.
$$
首一三项递推为 $uP_i=P_{i+1}+b_iP_i+a_iP_{i-1}$，其中 $0\le b_i\le1$、$0\le a_i\le1$。$b_i=\langle uP_i,P_i\rangle_{R^2}/h_i$；$a_i=h_i/h_{i-1}$ 对 $i\ge1$ 成立，且由首一试向量 $uP_{i-1}$ 和 $u\le1$ 得比值不超过 1。$i=0$ 时最后一项省略。

将 $u^j$ 展成首一正交多项式时，$P_i$ 的非负系数不超过 $[z^{j-i}](1+z+z^2)^j\le\binom{2j}{j-i}$。这是每次乘 $u$ 在次数亏损上分别加 $0,1,2$ 的路径计数。令 $r=j-i$，有
$$
\frac{i!}{j!}\binom{2j}{r}
=\frac{1}{r!}\prod_{\ell=0}^{r-1}\frac{2j-\ell}{j-\ell}\le \frac{4^r}{r!}.
$$
因子随 $\ell$ 递增，前 $r$ 项几何平均不超过全部 $j$ 项；全积等于 $\binom{2j}{j}\le4^j$。故 $U^{-1}$ 在有限序列上的条目不超过 $(2R^2)^r/r!$。两矩阵的每行、每列绝对和均有对应的指数上界，Schur 界给 $\|U\|\le e^{R^2/2}$、$\|U^{-1}\|\le e^{2R^2}$。有限序列稠密，且两个有限三角换基在其上互逆，故延拓后仍互逆。

正交性给 $U^*\mathsf C U=\operatorname{diag}(\Lambda_j)$，其中 $\Lambda_j=R^2 c_j^2 h_j/2$。令 $h_j^{(0)}$ 为无指数权时的首一范数。首一多项式的最小范数性和 $e^{-R^2}\le e^{-R^2u}\le1$ 给
$$
e^{-R^2}h_j^{(0)}\le h_j\le h_j^{(0)},\qquad
h_j^{(0)}=\frac{1}{(2j+d+1)\binom{2j+d}{j}^2}.
$$
第二式来自旧对数稿的 Jacobi 正交公式，除以首项系数的平方。由该阶乘式，相邻 $\Lambda_j$ 之比为 $\asymp_{p,R}(j+1)^{-2}$，且 $-\log\Lambda_j=2j\log j+O_{p,R}(j)$。它们尾部严格递减，且足够晚时小于全部固定的初始项。由紧正算子的极小极大原理和有界可逆同余，约化块的第 $j$ 个降序特征值 $\lambda_j\asymp_{p,R}\Lambda_j$（从零编号，$j$ 充分大）。具体地，$\lambda_j(\operatorname{diag}\Lambda)/\|U\|^2\le\lambda_j\le\|U^{-1}\|^2\lambda_j(\operatorname{diag}\Lambda)$。因此 $\lambda_{j+1}/\lambda_j\asymp_{p,R}j^{-2}$，且这些特征值最终互异。

## 2. 物理一次目标在径向谱上的权重

先核对加权多项式的端点。对 $\rho\in[0,R^2]$，令 $P_i^{(\rho)}$ 是首一正交多项式，$a_i^{(\rho)},b_i^{(\rho)}$ 是其递推系数。固定次数的系数由正定有限矩矩阵决定，随 $\rho$ 可微。对每个低阶正交条件求导，只有 $P_{i-1}^{(\rho)}$ 与 $uP_i^{(\rho)}$ 的配对非零。因此
$$
\partial_\rho P_i^{(\rho)}=a_i^{(\rho)} P_{i-1}^{(\rho)}
\quad(i\ge1).
$$
令 $u=0$，用 $P_i^{(\rho)}(0)$ 的交替符号，以及下一阶三项递推，
$$
0<-\partial_\rho\log|P_i^{(\rho)}(0)|
=\frac{a_i^{(\rho)}|P_{i-1}^{(\rho)}(0)|}{|P_i^{(\rho)}(0)|}
<b_i^{(\rho)}\le1 .
$$
$i=0$ 时端点值为 1。故加权端点值与无指数权的端点值仅差一个介于 $e^{-R^2}$ 和 1 的因子。用 Jacobi 的常数项、首项与范数式，
$$
\frac{|P_i(0)|^2}{h_i}\asymp_{p,R}(2i+d+1)\binom{i+d}{d}^2
\asymp_{p,R}(i+1)^{p+1}.
$$

设 $v_j$ 是单位特征向量，$y=U^{-1}v_j$，$\mathsf M=U^*U$。广义特征方程为 $\operatorname{diag}(\Lambda_i)y=\lambda_j\mathsf M y$，且 $\|y\|$ 有固定的上、下正界。以第 $j$ 个坐标切分，前块满足 $\|y_{<j}\|\le C(\lambda_j/\Lambda_{j-1})\|y\|=O(j^{-2})\|y\|$。在后块，$\mathsf M_{>j,>j}-\operatorname{diag}(\Lambda_{i>j})/\lambda_j$ 仍一致正定，因为 $\mathsf M\succeq\|U^{-1}\|^{-2}I$ 而后项的范数为 $O(j^{-2})$。解这个块得
$$
 \|y_{>j}\|\le C(|y_j|+\|y_{<j}\|),\qquad |y_j|\ge c>0 .
$$
令 $t_i=\langle g,Ue_i\rangle=c_iP_i(0)$。已证 $|t_i|^2\asymp\Lambda_i(i+1)^{p+1}$。每个前块坐标还满足 $|y_i|\le C\lambda_j/\Lambda_i$。由 $\Lambda$ 的尾部几何下降及相邻比，
$$
\sum_{i<j}|t_i y_i|
\le C\lambda_j\sum_{i<j}\frac{(i+1)^{(p+1)/2}}{\sqrt{\Lambda_i}}
\le C\frac{\lambda_j j^{(p+1)/2}}{\sqrt{\Lambda_{j-1}}}
=O(|t_j|/j).
$$
有限初始项并入常数。后块同样有
$\sum_{i>j}|t_i y_i|\le\|y\|(\sum_{i>j}|t_i|^2)^{1/2}=O(|t_j|/j)$。
于是中间项的绝对值为主项，得到
$$
|\langle g,v_j\rangle|^2\asymp_{p,R}\lambda_j j^{p+1}.
$$

## 3. 从真实二阶转移得到全整数上界

对单位目标，写 $B_N=\langle g,e^{-2N\mathsf C}g\rangle$。取 $j$ 使 $\lambda_j\ge 1/N>\lambda_{j+1}$。由特征值的阶乘尺度 $j\asymp M_N$。对 $i\le j$ 用 $xe^{-2x}\le C/x$ 及 $\sum_{i\le j}\lambda_i^{-1}\le C\lambda_j^{-1}$。对 $i>j$ 用 $\sum_{i>j}\lambda_i(i+1)^{p+1}\le C\lambda_{j+1}(j+1)^{p+1}$。两边均由尾部几何下降及固定初始项得到。代入谱权，$B_N=O_{p,R}(M_N^{p+1}/N)$。

对原 $Q_n$，令 $\xi_n(D)=\operatorname{tr}[Q_n\mathbf1_D(\mathsf C)]$，$f_n(w)=\langle\nu(w),Q_n\nu(w)\rangle\ge0$、$d_n=\operatorname{tr}(\mathsf C Q_n)=a_n-a_{n+1}$。用真实 $\mathcal T$ 展开并与谱投影配对，得测度恒等式
$$
 \xi_{n+1}(ds)=(1-2s)\xi_n(ds)+\eta_n(ds),\qquad
 \eta_n(D)=\int f_n(w)\langle\nu(w),\mathbf1_D(\mathsf C)\nu(w)\rangle\,d\mu(w).
$$
$\eta_n$ 为有限正测度，总质量 $d_n$。这里迹类 $Q_n$ 不需要与 $\mathsf C$ 交换。用 $1-2s\le e^{-2s}$ 比较并逐步积分，得
$$
 a_N\le a_0 B_N+\sum_{n<N}\int f_n(w)\langle\nu(w),e^{-2(N-1-n)\mathsf C}\nu(w)\rangle\,d\mu(w).
$$
令 $k=\lfloor3N/4\rfloor$、$H=N-k$。旧对数稿给
$K_\delta(w)=\langle\nu(w),(\mathsf C+\delta I)^{-1}\nu(w)\rangle
\le C_{p,R}(\log(1/\delta)/\log\log(1/\delta))^{p+1}$
对全支撑一致成立，$\delta$ 充分小。原因是多项式评价空间的维数 $O(D^{p+1})$ 和可选 $D=O(M_{1/\delta})$ 的 Fock 尾。用 $e^{-2Hs}\le(1+Hs)^{-1}$，早段 $n<k$ 至多
$$
 E_N=\frac{1}{H}\int \left(\sum_{n<k} f_n(w)\right)K_{1/H}(w)\,d\mu(w)
 \le C_{p,R}a_0M_N^{p+1}/N.
$$
晚段 $n\ge k$ 至多 $\sum_{n=k}^{N-1}d_n=a_k-a_N$，所以
$$
 2a_N\le a_k+a_0 B_N+E_N.
$$
以 $M_N^{p+1}/N$ 归一化后，$a_k$ 项的系数不超过 $N/(2k)$，最终小于一个固定的 $\rho<1$。这里 $M_k\le M_N$ 对所有充分大 $k,N$ 成立。向下迭代得到 $a_N\le C a_0 M_N^{p+1}/N$，有限初始区间并入常数。

## 4. 同阶子序列、谱隙子序列和未闭合处

独立性给单位目标的均值误差 $(I-\mathsf C)^N g$。Jensen 只提供真实二阶误差的下界
$$
 a_N/a_0\ge\sum_{j\ge0}(1-\lambda_j)^{2N}|\langle g,v_j\rangle|^2 .
$$
取 $N_j=\lfloor1/\lambda_j\rfloor$。对 $0<\lambda_j\le1/2$ 有 $(1-\lambda_j)^{2N_j}\ge1/16$，因此第 $j$ 项达到同阶下界 $M_{N_j}^{p+1}/N_j$。对于一般 $N$，仍取 $\lambda_j\ge1/N>\lambda_{j+1}$，则 $\lambda_{j+1}\ge c/(Nj^2)$，且同一幂核在 $\lambda_{j+1}$ 处至少 $1/16$，给出所报全 $N$ 下界。

为区分谱隙内部，固定一个内点 $w$ 并取以它为中心的球内立方体。总次数至多 $D$ 的多项式限制到该立方体后，按每坐标次数至多 $D$ 的张量 Legendre 基展开。在立方体中心，一维正交基平方和为 $O(D+1)$，因为 $P_{2j+1}(0)=0$、$|P_{2j}(0)|=\binom{2j}{j}/4^j\le(j+1)^{-1/2}$（比较相邻项平方即可归纳）。张量展开的评价界遂为 $C_w(D+1)^p$，立方体的体积比吸收到 $C_w$。用同一 Fock 尾和有界的归一化因子转为 $K_{1/H}(w)=O_w(M_H^p)$。边界在球体积分布下测度为零。由于 $D(w)=\sum_{n\ge0}f_n(w)$ 非负，且 $\int D(w)d\mu(w)=\sum_n d_n\le a_0$，全支撑 $O(M_H^{p+1})$ 与内点 $O_w(M_H^p)$ 给支配收敛。因此 $E_N=o(a_0 M_N^{p+1}/N)$。

现在取 $\widehat N_j=\lfloor j/\lambda_j\rfloor$。任意固定 $b>0$ 下，$N=\lfloor b\widehat N_j\rfloor$ 满足 $N\lambda_j\asymp_b j$、$N\lambda_{j+1}=O_b(j^{-1})$。第 3 节分别估计前后谱段的两式于是给 $B_N=o(M_N^{p+1}/N)$。把递推向下迭代固定 $m$ 次，所涉及的整数均为 $\lfloor (3/4)^\ell\widehat N_j\rfloor+O_\ell(1)$（$0\le\ell\le m$）。固定 $m$ 并令 $j\to\infty$，归一化后只剩不超过 $C\rho^m$ 的末项。再令 $m\to\infty$，得到谱隙子序列的零下极限。

首个尚需匹配的式子是谱隙内的真实注入贡献。任取谱截面 $D\subset[0,1/2)$，在该截面精确展开为
$$
 \xi_N(D)=\int_D(1-2s)^N\,d\xi_0(s)
 +\sum_{n=0}^{N-1}\int f_n(w)
     \langle\nu(w),\mathbf1_D(\mathsf C)(I-2\mathsf C)^{N-1-n}\nu(w)\rangle\,d\mu(w).
$$
当 $N$ 落在相邻一次径向特征值之间时，第二项在全角分量的匹配量级与其可达序列仍未判定。上面的 $M_N^{p-1}/N$ 下界和谱隙子序列的 $o(M_N^{p+1}/N)$ 上界尚有间隙。二维与四维的有限特征值和谱权认证承担实例复核。
