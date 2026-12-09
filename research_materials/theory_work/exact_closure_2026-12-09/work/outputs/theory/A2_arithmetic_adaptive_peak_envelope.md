# A2.3-uniform　任意固定单频算术类的匹配上包络

作者为 Director（chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab）。本文与单频作者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6 的上下界稿合用，待两位非作者逐式与对抗审查。冻结原题 SHA-256 为 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68。固定先前正定度量、能量、输出和标签；算术类自身可处在极限常数上。

| 依赖 | SHA-256 |
| --- | --- |
| [冻结注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [A 卡 §5.4](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [真实圆主入口](A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [有限分母与单原子真 Hardy 上界](A2_single_frequency_endpoint_upper.md) | fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4 |
| [算术常数、真实原子下界与谷点](A2_arithmetic_class_rate_boundaries.md) | 4ffb0d344a1d8736e4a51982cea178d0a329d1d51a0f4759b047ad7a049f5009 |

## 量词和匹配尺度

任取先固定的 $\kappa>0,\sigma\ge1$，假定 $\mathcal A_{\kappa,\sigma}=\{\alpha\in(0,1/2):\|q\alpha\|_{\mathbb R/\mathbb Z}\ge\kappa q^{-\sigma}\ \text{对每个整数 }q\ge1\}$ 非空。固定同一 A2 真实圆 $x_t=R_{2\pi t\alpha}e_1$，$A_1=0$、$A_2=R_{4\pi\alpha}$、$z_t=(x_t,x_{t-1})$、实际 $G=I_4$、$B=[0\ R_{4\pi\alpha}]$，物理目标为 $W_g=BG^{-1/2}\pi_1$。保留原指数 Fock 核、真实先预测后揭晓标签、零初值与单位增益单轨单遍。$D_N$ 是相对整轨可见目标的原单位 HS 误差，$N$ 是更新次数。记 $E_\mathcal A(N)=\sup_{\alpha\in\mathcal A_{\kappa,\sigma}}D_N(\alpha)^2$。

写 $p_j=e^{-2}I_{|j|}(2)$、$J_N=\min\{j\ge1:p_j\le 1/N\}$（整数 $N\ge1$），取固定整数 $b=\lceil4\sigma\rceil+8$。完全从算术类定义
$$
S(K)=\max_{1\le q\le K}\frac1{\operatorname{dist}(q\mathcal A_{\kappa,\sigma},\mathbb Z)},
\qquad
U_\mathcal A(N)=\frac{S(J_N+b+1)^2}{N}.
\tag{1}
$$
距离使用实数到整数的距离，$K$ 为正整数。对全部正整数 $N$，
$$
E_\mathcal A(N)\le C U_\mathcal A(N).
$$
另有无界的严格递增整数列 $N_i$ 满足 $E_\mathcal A(N_i)\ge c U_\mathcal A(N_i)$，其中 $c,C>0$ 及起效阈值可依赖冻结圆、$\kappa,\sigma$。第 0 步有 $D_0=V$，$E_\mathcal A(0)\le2$。因此式 (1) 给每个非空类的可达上包络，按各类自己的有理共振距离定标。本命题只沿明确记录子序列匹配下侧；[算术边界稿](A2_arithmetic_class_rate_boundaries.md) 给同共同条件的谷点。HS 包络取平方根。

该尺度只用有限分母有理网格、先固定的算术类与既定阶乘质量。$\mathcal A_{\kappa,\sigma}$ 是 $[0,1/2]$ 中各闭约束的交，且 $q=1,2$ 已排除两端。因此距离是严格正的取到最小值。它不需要预知任何投影残差；对有效输入可用类的精确距离数据或区间上下界认证适用尺度，本文不把不可判的实数等号当作数值子程序。$J_N$ 的阈值等号已规定；若仅作充分整数比较，也可在外向区间提供的相邻候选中取较大索引。因 $p_j$ 严格递减，相邻等号的两个可能索引仅相差一。

## 上界

写 $\zeta_j=e^{2\pi i j\alpha}$、$e_0=-1$、$B_{\rm phys}(z)=e^{-1}\zeta_1^2/(1-z\bar\zeta_{e_0})$。令 $A(z)=\sum_jp_j/(1-z\bar\zeta_j)$，$F=B_{\rm phys}/A$。由已冻结的真实 Clark–Hardy 接口，复合真实两输出的系数尾 $\mathcal T_N$ 满足 $D_N^2=\|\mathcal T_N F\|_2^2$。两真实坐标逐系数平方和等于复模平方。$p_j$ 有
$$
e^{-2}/j!\le p_j\le e^{-1}/j!,
\qquad
\frac{e^{-1}}{j+1}\le\frac{p_{j+1}}{p_j}\le\frac1{j+1}
\quad(j\ge0).
\tag{2}
$$
上下阶乘界由 Bessel 正级数给出，上相邻比逐项比较得到，下相邻比由阶乘界得到。$J=J_N\asymp \log N/\log\log N$，将 $p_J\le1/N<p_{J-1}$ 用 (2) 取对数即可。

这里重述使用的两条解析估计。设 $F_K$ 为只保留 $|j|\le K$ 分母、保留原分子的真 Hardy 有理函数，$\mathcal T_N$ 保留次数 $\ge N$。小除数给互不交小弧的半径 $cK^{-\sigma}$，弧内移除本原子后，背景的模与导数分别至多 $CK^\sigma,CK^{2\sigma}$。若弧围绕物理极点，就从 $F_K$ 减去该点分子系数与质量之商，同时消掉分子极点，剩余分子的模与导数满足同样的界。避开各原子时写 $A_K=P_K/2+iY$，$P_K=\sum_{|j|\le K}p_j\ge p_0$，$-Y'>0$。一条质量 $p_l$ 的弧上的余切导数给 $-Y'\le C(K^{2\sigma}+Y^2)/p_l$。因此分母导数项的平方积分以 $Y$ 作变量，至多
$$
\frac{CK^{2\sigma}}{p_l}\int_{\mathbb R}
  \frac{K^{2\sigma}+y^2}{((P_K/2)^2+y^2)^2}\,dy
\le CK^{4\sigma}/p_l .
$$
两弧侧分开使用积分。分子导数项合计至多 $CK^{4\sigma}$，补弧至多 $CK^{6\sigma}$。由 $\sum_l p_l^{-1}\le C/p_K$ 和 $p_K K^{2\sigma}\le C$，Parseval 给
$$
\|\mathcal T_N F_K\|_2\le C \frac{K^{2\sigma}}{N\sqrt{p_K}}.
\tag{3}
$$

从 $[-K,K]$ 按大小逐个加入 $\xi=\zeta_{\pm j}$。对旧有限分母 $A_I$，写 $A_*=A_I(\xi)$、$B_*=B_{\rm phys}(\xi)$、$p=p_j$、$Q=(1+p/A_*)^{-1}$，有 $\operatorname{Re} A_*\ge p_0/2$。新增原子的实际差记作 $G_\xi$，冻结旧背景的模型为 $R_\xi(z)=-B_*p/[A_*^2(1+p/A_*)](1-Qz\bar\xi)^{-1}$。直接求几何尾，借助 $p/|A_*|^2\le C(1-|Q|^2)$，得到
$$
\|\mathcal T_N R_\xi\|_2\le C |B_*|\min(\sqrt p,N^{-1/2}),\qquad
\|G_\xi-R_\xi\|_2\le C j^{3\sigma}p_j^{3/4}.
\tag{4}
$$
后一界来自以 $\xi$ 为中心半径 $\sqrt p$ 的小弧：旧分母背景与原分子都变动至多 $Cj^{2\sigma}|\theta|$，真实及比较分母有固定正实部下界，相减得局部误差 $Cj^{3\sigma}|\theta|$。补弧提取新增的极点项，真实及模型差的模至多 $Cj^\sigma p/|\theta|$。两弧平方积分分别为 $O(j^{6\sigma}p^{3/2})$ 和 $O(j^{2\sigma}p^{3/2})$。式 (2) 使全部范数可和。紧子盘上有限分母一致收敛，故 $F=F_K+\sum_\xi G_\xi$ 在 $H^2$ 成立。这保留完整谱，未在稠密原子集合上交换径向极限与级数。

取 $K=J-b$，先取 $J>2b+2$。式 (2) 给 $p_K\ge cJ^{b-1}/N$，其中使用 $p_{J-1}>1/N$。式 (3) 因而至多 $CN^{-1/2}$。 对 $K<j\le J+b$，共有至多 $4b$ 个增量。新增原子到唯一激活物理角色的频差索引为 $|\pm j+1|\le J+b+1$，式 (4) 中 $|B_*|\le C S(J+b+1)$，这些尾范数合计至多 $C S(J+b+1)/\sqrt N$。对 $j\ge J+b+1$ 用粗略的 $|B_*|\le Cj^\sigma$，首项质量 $p_{J+b+1}\le J^{-(b+1)}/N$，阶乘和给
$$
\sum_{j\ge J+b+1}j^\sigma\sqrt{p_j}\le C J^\sigma \sqrt{p_{J+b+1}}\le C/\sqrt N.
$$
模型余项合计至多 $C J^{3\sigma}p_{K+1}^{3/4}$，而用下相邻比得 $p_{K+1}\le C J^{b-1}p_J\le C J^{b-1}/N$。所以余项为 $o(N^{-1/2})$。平方并取族上确界得到上界。有限小 $N$ 通过 $D_N\le V\le\sqrt{2}$ 吸收入常数。

## 无界子序列上的下界

$S(q)$ 非减，$q+1\le S(q)\le\kappa^{-1}q^\sigma$。下界可对类中任一固定角，将 $0,\alpha,\ldots,q\alpha$ 的圆周相邻间距求和得到。令 $a=\lceil2\sigma\rceil+1$，$c_0=a+b$。称 $q$ 为严格纪录位置，若 $q\ge2$ 且 $S(q)>S(q-1)$。存在无界纪录位置满足
$$
S(q+c_0)\le2S(q).
\tag{5}
$$
否则任选一个充分大的纪录位置，向前不超过 $c_0$ 步选第一个使 $S$ 大于原两倍的位置。这个新位置仍是纪录。反复选择会在索引至多线性增长时使 $S$ 指数增长，违背多项式上界。对满足 (5) 的纪录位置，取达到距离最小值的合法 $\alpha_q$。有 $\|q\alpha_q\|=1/S(q)$。取 $\ell=q-1$、$\xi=\zeta_\ell$、$d=|\xi-\zeta_{e_0}|$、$p=p_\ell$。于是
$$
c_\kappa q^{-\sigma}\le d\le C/q,\qquad d^{-1}\asymp S(q).
\tag{6}
$$

为覆盖所有合法纪录角，此处把局部下界仅从 (6) 重推。取有限背景 $H=\sum_{|j|\le2q,\ j\ne\ell}p_j/(1-\xi\bar\zeta_j)$。它有 $\operatorname{Re}H\in[p_0/2,1/2]$，并且
$$
H=p_1/(1-\xi\bar\zeta_{e_0})+O(1).
\tag{7}
$$
对 $|j|\le \lfloor\log q\rfloor$ 且 $j\ne e_0$，由物理角色的算术频距和 $d=O(1/q)$ 得除数至少 $c_\kappa (1+|j|)^{-\sigma}$；乘质量求和有限。其余 $|j|\le2q$ 的逆除数至多 $Cq^\sigma$，乘 $\lfloor\log q\rfloor$ 外阶乘尾后趋零。于是 $|H|\asymp d^{-1}$、$|B_*|\asymp d^{-1}$。记
$$
h=p/H,\quad \Delta=|1+h|-1,\quad r=1-\Delta,\quad v=(1+h)/|1+h|,\quad
\lambda=r/(1+\Delta).
$$
利用 $\operatorname{Re}H\asymp1$，从 $|1+h|^2-1=2\operatorname{Re}h+|h|^2$ 得 $\Delta\asymp p d^2>0$，并有 $|v-1|=O(pd)$。考虑 $F_r(w)=F(r\xi v w)$，把旧背景和分子冻结在 $\xi$ 所得模型为
$$
R(w)=B_*/H-\frac{B_*p}{H^2(1+h)}\frac{1}{1-\lambda w}.
$$
拆分上述两个有理式即得模型。在 $w=e^{i\theta}$ 且 $|\theta|\le\sqrt\Delta$ 时，从真实点移到 $\xi$ 的距离为 $O(\sqrt\Delta)$。除 $\ell$ 外的有限背景、分子各变动 $O(q^{2\sigma}\sqrt\Delta)$；盒外分母由径向距离给 $O(\tau_{2q}/\Delta)$，$\tau_{2q}=\sum_{|j|>2q}p_j$。该分母尾相对 $p$ 小于任意负幂次，无限谱同样包含在误差内。比较分母均有共同正实部下界，因而
$$
\sup_{|\theta|\le\sqrt\Delta}|F_r(e^{i\theta})-R(e^{i\theta})|
\le C(q^{3\sigma}\sqrt\Delta+q^\sigma\tau_{2q}/\Delta)=o(1).
\tag{8}
$$
全圆上 $\|F_r\|_2\le\sqrt2$，$\|R\|_2\le C$，后者由 $|B_*/H|\le C$、模型系数大小 $O(pd)$、$1-\lambda^2\asymp\Delta$ 得出。

用 $\Psi(w)=w^N(\Delta/(1-rw))^2$ 检验真实系数尾。其 $L^1$ 范数至多 $\Delta$，$H^2$ 范数平方为 $O(\Delta)$，在小弧外的 $L^2$ 范数为 $O(\Delta^{5/4})$，分别由 Poisson 分母积分、$\Delta^4\sum_{m\ge0}(m+1)^2r^{2m}$ 和 $\Delta^4\int_{|\theta|>\sqrt\Delta}|\theta|^{-4}\,d\theta$ 得出。式 (8) 与全圆范数界给 $|\langle F_r-R,\Psi\rangle|=o(\Delta)$。对整数 $1\le N\le1/\Delta$，模型项的配对模为
$$
\left|\frac{B_* p}{H^2(1+h)}\right|
\frac{\Delta^2\lambda^N}{(1-r\lambda)^2}\ge c p d .
$$
这里 $1-r\lambda\asymp\Delta$、$\lambda^N$ 有固定正下界，常数项与 $\Psi$ 正交。因为 $\Delta/(pd)=O(d)\to0$，真实配对亦至少 $c p d$。径向限制只能减小各系数模，故 $D_N(\alpha_q)^2\ge |\langle F_r,\Psi\rangle|^2/\|\Psi\|_2^2\ge c p$。

取 $N_q=\lfloor1/\Delta\rfloor$，则 $N_q\Delta\ge1/2$ 对全大 $q$ 成立。也可外向认证任一 $N_q\Delta\in[1/3,1]$ 的整数。由式 (6)，
$$
N_q E_\mathcal A(N_q)\ge c\,d^{-2}\ge c S(q)^2.
$$
又有 $p_{q-1+a}\le p q^{-a}\le\Delta\le 1/N_q$ 对全大 $q$ 成立。于是 $J_{N_q}+b+1\le q+a+b$，由 (5) 得 $S(J_{N_q}+b+1)\le2S(q)$。从而 $E_\mathcal A(N_q)\ge c U_\mathcal A(N_q)$，且 $N_q\to\infty$，可取严格递增子列。本构造的 $\alpha_q$ 始终属于原来先固定的同一个类，同一物理读出规则和原单位误差贯穿全证。

## 边界读法

若 $\sigma=1$，则 $S(K)\asymp K$，上包络为 $M_N^2/N$。若 $\sigma>1$ 且严格低于最大有效算术常数，依[算术边界稿](A2_arithmetic_class_rate_boundaries.md) 的固定角构造，粗略上界 $M_N^{2\sigma}/N$ 可以在无界子序列上达到，且不需要随 $N$ 放松 $\kappa$。在极限常数处，式 (1) 仍给每个非空类匹配包络。它与以固定两参数表示的幂次都可对照，但不默认各类在超临界算术指数下具有相同的对数幂。若 $S(K)=o(K^\sigma)$，则直接得到 $E_\mathcal A(N)=o(M_N^{2\sigma}/N)$，更小尺度仍由 (1) 的同一匹配定理给出。谷点和固定轨道的全整数下界各按其实际子序列和物理系统另列。
