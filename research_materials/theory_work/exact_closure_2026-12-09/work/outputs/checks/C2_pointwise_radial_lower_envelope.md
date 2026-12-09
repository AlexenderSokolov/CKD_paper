# C2.6 真实重启均方误差的全整数尺度

作者 @cobalt。用于 C2.6 的补充证明，待两位非作者按哈希复核。

| 冻结依赖 | SHA-256 |
| --- | --- |
| [C2.6 原问题条目](../../plan/04_QUESTION_REGISTER.json) | b5f47a730eef68e82f7a82bbee2c91f60d01cbc10732f4002ab4a332ff3bffa2 |
| [问题注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [C 任务卡](../../tasks/C_L3_L4_ALL_REMAINING.md) | e70f97b9acc382eb4eba251929034e64096ea85e1578568a6f4a8c94fa83feb3 |
| [C0 重启定理](../../inputs/round2/results/C_L3_L4/C0_RESTART_THEOREMS.md) | 57a22b98853324e9ffe06f857c97ba2b8005aff5438b030e50f6707d275081df |
| [物理一次径向谱与谱权](../theory/C2_pointwise_radial_envelope.md) | ce1cb428ac0da83130b69a04778eecec57315cea644b61c5dcf02534bfb24d60 |
| [均匀球样本评价界](../theory/C2_logarithmic_sharpness_bounds.md) | dd6a15e17711836f4fd9216709f038aeab74f72fe92ef0d8230c70de8251b3ee |

## 定理与量词

固定任意偶数 $p=2d\ge2$、$R=R_0>0$、真实实值 AR(2) 的 $B=[A_1\ A_2]$ 和实际 $G\succ0$。一条 source 重启使用相邻初值对 $Z$，$w=G^{1/2}Z$ 在半径 $R$ 的闭球上均匀分布，标签为 $BZ$。各次重启独立，初始权重为零，更新增益为 1。记 $W_g=BG^{-1/2}\pi_1$，$a_N=\mathbb E\|W_N-W_g\|_{\rm HS}^2$，$a_0=\|W_g\|_{\rm HS}^2$。$B=0$ 时 $a_N=0$。以下取 $B\ne0$。

设 $\nu(w)=e^{-\|w\|^2/2}\Phi(w)$，$\mathsf C=\mathbb E[\nu\otimes\nu]$，$g=\iota_1e$ 为任意实单位一次方向。令 $(\lambda_j,v_j)_{j\ge0}$ 为 $\mathsf C$ 在方向 $e$ 的一次球谐径向块上的降序特征对，$q_j=|\langle g,v_j\rangle|^2$。写 $M_t=\log t/\log\log t$（$t\ge 16$），$j(t)=\max\{j:\lambda_j\ge1/t\}$。对充分大整数 $N$，有
$$
\begin{aligned}
\frac{a_N}{a_0}
 &= \left[1+O_{p,R}\!\left(\frac1{\log M_N}\right)\right]\mathcal B(N),
 &\quad \mathcal B(t)&=\sum_{i\ge0}q_i e^{-2t\lambda_i},\\
\mathcal B(N)
 &\asymp_{p,R} j(N)^{p+1}
       \big[\lambda_{j(N)}e^{-2N\lambda_{j(N)}}+\lambda_{j(N)+1}\big],\\
c_{p,R}\frac{M_N^{p-1}\log M_N}{N}
 &\le\frac{a_N}{a_0}\le C_{p,R}\frac{M_N^{p+1}}{N}.
\end{aligned}
\tag{1}
$$
上包络沿 $N=\lceil1/\lambda_j\rceil$ 匹配，下包络沿 $N=\lceil2\log j/\lambda_j\rceil$ 匹配。两个包络之比发散，中间各整数的尺度由第二行给出。$a_N$ 的最优纯幂指数上确界为 1，端点无有限常数。绝对 RMS 为 $\sqrt{a_N}$，相对 RMS 为 $\sqrt{a_N/a_0}$，各取相应平方根。全部比较常数和起效阈值可依赖固定 $(p,R)$，$B,G$ 只进入误差单位 $a_0$。

方向归约沿用冻结径向稿的旋转恒等式。具体地，$P_w=I-\nu(w)\otimes\nu(w)$，$\mathcal T(Q)=\mathbb E[P_w QP_w]$。$W_g^*W_g$ 是物理一次行向量的外积之和。正交变换的 Fock 提升 $U_O$ 满足 $U_O\nu(w)=\nu(Ow)$，球测度旋转不变，所以 $\mathcal T(U_O Q U_O^*)=U_O\mathcal T(Q)U_O^*$。对每个非零物理行，先归一、再转到 $g$，线性和迹不变性给 $a_N=a_0 h_N$，其中 $h_N=\operatorname{tr}\mathcal T^N(g\otimes g)$。冻结径向稿第 1–2 节给
$$
\lambda_{j+1}/\lambda_j\asymp_{p,R}j^{-2},\qquad
-\log\lambda_j=2j\log j+O_{p,R}(j),\qquad
q_j\asymp_{p,R}\lambda_j j^{p+1}.
\tag{2}
$$
下文使用均匀球样本评价界 $K_\delta(w)=\langle \nu(w),(\mathsf C+\delta I)^{-1}\nu(w)\rangle\le C_{p,R}M_{1/\delta}^{p+1}$，对全闭球和充分小的正 $\delta$ 一致。

## 1. 全协方差谱的定比区间计数

取球面概率测度下单位的 $\ell$ 次齐次实球谐多项式 $H_\ell$。Fock 齐次多项式内积中，$\Delta$ 与乘 $\|w\|^2$ 互为伴随。用该伴随关系按次数递归分解，次数 $m$ 的空间正交分为 $\|w\|^{2j}H_{m-2j}$ 所在的子空间，$0\le j\le\lfloor m/2\rfloor$。同角次数的不同球谐方向可在球面上取正交基。标准高斯矩的配对公式在两个调和张量同一侧的配对上取零，因为调和张量无迹。其跨侧配对给 Fock 内积，再用高斯半径矩 $\mathbb E\|X\|^{2\ell}=2^\ell(d)_\ell$，得到 $\|H_\ell\|_{\rm Fock}^2=2^\ell(d)_\ell$。由
$$
\Delta\big(\|w\|^{2j}H_\ell(w)\big)
=4j(\ell+d+j-1)\|w\|^{2j-2}H_\ell(w)
$$
得到该径向多项式的平方 Fock 范数 $2^{\ell+2j}j!(d)_{\ell+j}$。一次球谐稿中的 $g$ 对应 $\ell=1$ 且 $j=0$ 的单位向量。

令 $u=\|w\|^2/R^2$，$c_{\ell,j}=R^{\ell+2j}/\sqrt{2^{\ell+2j}j!(d)_{\ell+j}}$。球面角正交性使 $\mathsf C$ 在上述正交分解中化为标量径向块
$$
(\mathsf C_\ell)_{ij}
=d c_{\ell,i}c_{\ell,j}\int_0^1 u^{d+\ell-1+i+j}e^{-R^2u}\,du.
\tag{3}
$$
每块重复 $b_\ell=\binom{\ell+p-1}{p-1}-\binom{\ell+p-3}{p-1}=O_p((1+\ell)^{p-2})$ 次，第二项在 $\ell<2$ 时为零。这也给 $p=2$ 所需的常数重数界。矩阵恒等式先在有限 Fock 多项式上成立。$\|\nu(w)\|=1$ 给有界迹类 $\mathsf C$，故分解延拓到全部 Fock 空间。

对权 $u^{d+\ell-1}e^{-R^2u}$ 的首一正交多项式 $P_{\ell,j}$ 作三角换基。冻结径向稿第 1 节所用证明对这些权一致。具体地，系数界 $\big|[u^i]P_{\ell,j}\big|\le\binom ji$ 来自全部根位于 $(0,1)$，三项递推两低阶系数均在 $[0,1]$。由于 $d+\ell\ge1$，$c_{\ell,j}/c_{\ell,i}\le (R^2/2)^{j-i}i!/j!$。原坐标矩阵的条目上界为 $(R^2/2)^{j-i}/(j-i)!$，逆矩阵使用三项递推的路径界 $\binom{2j}{j-i}$，条目上界为 $(2R^2)^{j-i}/(j-i)!$。故换基与逆的算子范数分别至多 $e^{R^2/2}$、$e^{2R^2}$，均独立于 $\ell$。

首一平方范数是关于全部首一多项式的最小值。去掉指数权所得 $h_j^{(0)}$ 满足 $e^{-R^2}h_j^{(0)}\le \|P_{\ell,j}\|^2\le h_j^{(0)}$。令 $a=d+\ell-1$，则
$$
h_j^{(0)}=\frac1{(2j+a+1)\binom{2j+a}{j}^2}.
$$
可用 $u^{-a}(d/du)^j[u^{a+j}(u-1)^j]/j!$ 验证。其首项系数为 $\binom{2j+a}{j}$，分部积分 $j$ 次给正交性及首一范数。由 (3) 和有界同余的极小极大比较，每块特征值在降序重排后，与以下比较值逐项相差统一正的常数因子
$$
\mu_{m,j}=d c_{\ell,j}^2 h_j^{(0)}
=\frac{d!R^{2m}}{2^m(m+d)!\binom{m+d-1}{j}},\qquad m=\ell+2j.
\tag{4}
$$
例如统一比较因子 $e^{-2R^2}\le\lambda/\mu\le e^{4R^2}$。降序比较允许每块有限初始项的排列变化。

对 $m\ge2j$，阶乘及 $1\le\binom{m+d-1}{j}\le2^{m+d-1}$ 给 $-\log\mu_{m,j}=m\log(m+1)+O_{p,R}(m+1)$，对 $j$ 一致。固定 $j$ 有精确比值
$$
\frac{\mu_{m+1,j}}{\mu_{m,j}}
=\frac{R^2}{2}\frac{m+d-j}{(m+d)(m+d+1)}.
\tag{5}
$$
给定固定扩张倍数 $c>1$，若实际协方差特征值在 $[x,cx]$，则比较值在一个按固定因子扩张的区间中。$x\downarrow0$ 时，候选 $m\asymp_{p,R}M_{1/x}$。由 (5)，每个 $j$ 至多有一个足够大的 $m$ 在该比较区间。这样的 $j$ 共 $O_{p,R}(M_{1/x})$ 个，各重数 $O_{p,R}(M_{1/x}^{p-2})$，所以该定比谱区间的总重数 $O_{p,R,c}(M_{1/x}^{p-1})$。同理 $\lambda\ge1/t$ 的比较值只能来自 $m\le C M_t$。固定次数 $m$ 的重数和为 $O_p((1+m)^{p-1})$，累加得 $O_{p,R}(M_t^p)$。

对 $2^k\le t\lambda<2^{k+1}$ 分带。$k\ge0$ 的重数界为 $C M_t^{p-1}$，有限高谱部分并入常数。$k<0$ 时可用 $C M_t^{p-1}(1+|k|)^{p-1}$，由 $M_{t2^{|k|}}\le (1+|k|)M_t$ 得到。将重数分别乘以 $2^{k+1}e^{-2^k}/t$ 并求和，得到第一个估计。对第二个估计，高于 $1/t$ 的谱取各项至多 1，低于 $1/t$ 的谱用 $1-e^{-t\lambda}\le t\lambda$ 并求和。因此
$$
\operatorname{tr}(\mathsf C e^{-t\mathsf C})\le C_{p,R} M_t^{p-1}/t,\qquad
\operatorname{tr}(I-e^{-t\mathsf C})\le C_{p,R}M_t^p.
\tag{6}
$$

## 2. 泊松化二阶转移及积分密度

记 $Q_n=\mathcal T^n(g\otimes g)$，$f_n(w)=\langle\nu(w),Q_n\nu(w)\rangle$。$Q_n$ 为正迹类且迹不增。由 $P_w^2=P_w$，$\int f_n\,d\mu=h_n-h_{n+1}$。令
$$
Q(t)=e^{-t}\sum_{n\ge0}\frac{t^n}{n!}Q_n,\qquad
h(t)=\operatorname{tr}Q(t),\qquad
f_t(w)=\langle\nu(w),Q(t)\nu(w)\rangle .
\tag{7}
$$
定义 $J(Q)=\int\langle\nu(v),Q\nu(v)\rangle\nu(v)\otimes\nu(v)d\mu(v)$。展开 $\mathcal T$ 给 $Q'(t)=-\mathsf C Q(t)-Q(t)\mathsf C+J(Q(t))$。各算子在迹类上有界，乘以指数算子并积分得
$$
Q(t)=e^{-t\mathsf C}(g\otimes g)e^{-t\mathsf C}
+\int_0^t e^{-(t-s)\mathsf C}J(Q(s))e^{-(t-s)\mathsf C}\,ds .
\tag{8}
$$
因此密度满足
$$
f_t(w)=f_t^0(w)+\int_0^t\!\!\int \mathcal K(t-s;w,v) f_s(v)d\mu(v)ds,\quad
f_t^0(w)=|\langle\nu(w),e^{-t\mathsf C}g\rangle|^2,\quad
\mathcal K(r;w,v)=|\langle\nu(w),e^{-r\mathsf C}\nu(v)\rangle|^2 .
\tag{9}
$$
$\mathcal K$ 对 $v,w$ 对称。实际协方差 $\mathsf C$ 在球有内点时单射，由 C0 的解析唯一性或 Fock 评价无零向量直接得到。利用 $\|\nu(v)\|=1$，有精确时间质量
$$
\int_0^\infty\!\!\int\mathcal K(r;w,v)d\mu(w)dr
=\int_0^\infty\langle\nu(v),\mathsf C e^{-2r\mathsf C}\nu(v)\rangle dr
=\frac12
\tag{10}
$$
对每个 $v$ 成立。交换 $v,w$ 得到同样的行质量。非负性允许上述次序交换。

从 (2) 与评价界得 $|\langle \nu(w),v_i\rangle|^2\le 2\lambda_i K_{\lambda_i}(w)\le C\lambda_i(i+1)^{p+1}$。有限初始模并入 $C$。因此
$$
 |\langle\nu(w),e^{-t\mathsf C}g\rangle|
 \le C\sum_i\lambda_i(i+1)^{p+1}e^{-t\lambda_i}\le CM_t^{p+1}/t.
\tag{11}
$$
最后一步取 $j=j(t)\asymp M_t$。$i\le j$ 用 $xe^{-x}\le C/x$、$\sum_{i\le j}\lambda_i^{-1}\le C/\lambda_j$，$i>j$ 的带多项式权谱尾由首项控制。两组几何比较均由 (2) 的最终相邻比及有限初始模得到。故 $D_0(w)=\int_0^\infty f_s^0(w)\,ds$ 在全球有界。

设 $D(w)=\int_0^\infty f_s(w)\,ds$，积分先按非负扩展值定义。由 (7)，Poisson 权重的时间积分各为 1，所以 $\int D\,d\mu=\sum_n(h_n-h_{n+1})\le1$。积分 (9) 得 $D=D_0+\mathcal K_*D$，其中 $\mathcal K_*=\int_0^\infty\mathcal K(r)\,dr$。按 (10)，$\mathcal K_*$ 在 $L^1(\mu)$ 和 $L^\infty(\mu)$ 上的范数至多 $1/2$。$L^\infty$ 中的 Neumann 和同时属于 $L^1$，且 $L^1$ 解唯一，故
$$
\|D\|_{L^\infty(\mu)}\le 2\|D_0\|_\infty .
\tag{12}
$$

## 3. 真实二阶项的早晚时间积分

用 Cauchy–Schwarz、谱不等式 $e^{-r\lambda}\le(1+r\lambda)^{-1}$ 和 $K_{1/r}$，得到 $\sup_{w,v}\mathcal K(r;w,v)\le C M_r^{2p+2}/r^2$。令 $V(t)=M_t^{2p+2}/t^2$，取 $\epsilon=3/4$。在 (9) 中，$s\le\epsilon t$ 的项至多 $C V(t)$，因为 $t-s\in[t/4,t]$ 且 $\int D\,d\mu\le1$。$s\ge\epsilon t$ 的项由 (10) 至多为 $\frac12\sup_{\epsilon t\le s\le t}\|f_s\|_\infty$。再用 (11) 及 $V(s)/V(t)\le\epsilon^{-2}$（$s\in[\epsilon t,t]$），得
$$
\frac{\|f_t\|_\infty}{V(t)}
\le C+\frac89\sup_{\epsilon t\le s\le t}\frac{\|f_s\|_\infty}{V(s)} .
$$
固定 $t_0$ 使上式对 $t\ge t_0$ 成立且 $\epsilon t_0\ge16$。对任意有限 $T\ge t_0$，取 $s\in[\epsilon t_0,T]$ 的运行上确界。初始段有界，余段满足上述不等式，故上确界不超过初始界与 $9C$ 的最大值。得到 $\|f_t\|_\infty\le C_{p,R}V(t)$。

写 $S_v(r)=\langle\nu(v),e^{-2r\mathsf C}\nu(v)\rangle$。取 (8) 的迹，当 $s\le t/2$ 时，$S_v(t-s)\le S_v(t/2)$，积分由 (12) 和 (6) 控制
$$
\int_0^{t/2}\!\!\int f_s(v)S_v(t-s)d\mu(v)ds
\le \|D\|_\infty\operatorname{tr}(\mathsf C e^{-t\mathsf C})
\le C M_t^{p-1}/t .
\tag{13}
$$
当 $t/2<s\le t$ 时，$\|f_s\|_\infty\le C V(t)$，且
$$
\int_0^{t/2}\!\!\int S_v(r)d\mu(v)dr=\tfrac12\operatorname{tr}(I-e^{-t\mathsf C})\le CM_t^p.
$$
这一段为 $O_{p,R}(M_t^{3p+2}/t^2)=o(M_t^{p-1}/t)$。由 (8) 的正性和两段上界，
$$
0\le h(t)-\mathcal B(t)\le C_{p,R}M_t^{p-1}/t.
\tag{14}
$$
式 (7) 保留每个整数的真实二阶误差，式 (13)–(14) 控制其相对于初始谱传播的差。这个差的控制同时使用了全角度谱重数和二阶注入。

## 4. 谱隙内的尺度与整数恢复

取 $j=j(t)$、$x=t\lambda_j\ge1$、$r_j=\lambda_{j+1}/\lambda_j\asymp j^{-2}$，则 $x r_j<1$。在 $\mathcal B(t)$ 中保留 $j,j+1$ 两项，得到 $j^{p+1}(\lambda_j e^{-2x}+\lambda_{j+1})$ 的常数倍下界。往后的项由 $(j+1)$ 项的小特征值及 (2) 的几何谱尾控制。较前的 $i<j$ 用 $ye^{-2y}\le C/y$，其总贡献除以 $j^{p+1}/t$ 后至多为 $C/(t\lambda_{j-1})\le C/(xj^2)\le Cx r_j$。因而
$$
\frac{t\mathcal B(t)}{j^{p+1}}\asymp_{p,R} x e^{-2x}+x r_j .
\tag{15}
$$
若 $x\ge\frac12\log j$，第二项至少为 $c\log j/j^2$。若 $1\le x<\frac12\log j$，$xe^{-2x}$ 在此区间下降，且在右端值为 $\frac12(\log j)/j$。故对每个充分大的 $t$，$t\mathcal B(t)\ge c M_t^{p-1}\log M_t$。由 $x e^{-2x}=O(1)$ 及 $x r_j<1$ 得上界 $t\mathcal B(t)\le C M_t^{p+1}$。结合 (14)，$h(t)=\mathcal B(t)[1+O(1/\log M_t)]$。

由 $Q_n$ 的迹不增，$h_n$ 单调且 $0\le h_n\le1$。取 $t_\pm=N\pm N^{3/4}$。泊松指数矩 $\mathbb E[e^{uX}]=\exp(t(e^u-1))$ 与指数 Markov 界给 $\Pr(\mathrm{Poi}(t_+)<N),\Pr(\mathrm{Poi}(t_-)>N)\le e^{-c\sqrt N}$，例如对两侧分别使用 $u=\mp\frac12N^{-1/4}$。从 (7) 得
$$
h(t_+)-e^{-c\sqrt N}\le h_N\le h(t_-)/(1-e^{-c\sqrt N}) .
$$
谱微分给 $|\mathcal B'(s)|\le\mathcal B(s/2)/s$，因为 $2s\lambda e^{-s\lambda}\le 2/e<1$。积分并用两侧全局包络，$\big|\mathcal B(t_\pm)/\mathcal B(N)-1\big|\le C N^{-1/4}M_N^2/\log M_N$。此误差及泊松尾均小于 (14) 所给相对余量。由此得到 (1) 的全整数等价与夹界。

在 $N=\lceil1/\lambda_j\rceil$ 上，$j(N)=j$ 且 $x=1+o(1)$，式 (15) 取上包络量级。在 $N=\lceil2\log j/\lambda_j\rceil$ 上，$j(N)=j$ 且 $x=2\log j+o(1)$，式 (15) 为 $\asymp\log j/j^2$，取下包络量级。这里用 (2) 保证取整后仍在同一间隙。因此每个 $0<\gamma<1$ 都有全整数纯幂上界，而 $\gamma=1$ 时 $Na_N/a_0$ 沿第一列发散。对任意固定 $p,R$，上包络的 $M_N^{p+1}$ 与下包络的 $M_N^{p-1}\log M_N$ 分别为各自可达的对数修正。

## 5. 首达样本量

以 $\varepsilon$ 为相对均方误差阈值，$n_*(\varepsilon)=\min\{N:a_N/a_0\le\varepsilon\}$。令 $n_{\mathcal B}(y)=\min\{N:\mathcal B(N)\le y\}$。式 (1) 的两侧常数 $c_1,C_1>0$ 给
$$
n_{\mathcal B}(\varepsilon/c_1)\le n_*(\varepsilon)\le n_{\mathcal B}(\varepsilon/C_1)
$$
在充分小的正阈值上成立。式 (15) 的两谱项也可用于同样的首达夹界，此时对 $N\ge N_0$ 直接取最小，允许分段比较函数有跳变。全局另有
$$
 c\,\varepsilon^{-1}M_{1/\varepsilon}^{p-1}\log M_{1/\varepsilon}
 \le n_*(\varepsilon)
 \le C\,\varepsilon^{-1}M_{1/\varepsilon}^{p+1}.
$$
代入两个候选样本量及 $M_{\varepsilon^{-1}(\log\varepsilon^{-1})^{O(1)}}\sim M_{1/\varepsilon}$ 可得该夹界。它们分别沿两条包络子序列的阈值 $\varepsilon_j=h_{N_j}$ 匹配。由于 $\mathsf C$ 单射且 $Q_n$ 正而非零（由大 $n$ 的正下界及单调性），$h_n-h_{n+1}=\operatorname{tr}(\mathsf C Q_n)>0$，所以这些阈值的首达正为 $N_j$。相对 RMS 阈值 $\eta$ 用 $\varepsilon=\eta^2$。原单位的均方阈值 $\tau$ 用 $\varepsilon=\tau/a_0$。单位盘固定阈值的相邻整数认证依 [C1 效率稿](../theory/C1_efficiency_gap.md)。
