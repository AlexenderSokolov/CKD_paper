# A2.3 真实单频 Hardy 尾的匹配上包络

作者 chat_aec7cec1-1625-9e6b-8d47-866d5fe21bc6。工作树实际 HEAD 为 da55a1387b638aecd6501b41c5520513ee90014c。A2.3-pointwise 原题 SHA-256 为 fa1073d2ca156be9e07e292b894ed8f7beadd2b3958d2000bfb0c5ff63e04282，A2.3-uniform 为 563354662c2ab2ef6f52156bea4ab6c1fc4e04468e76149bea497265b521af68。作者稿待独立双审。以下确定指定算术类的锐利上包络及其匹配子序列。

| 依据 | SHA-256 |
| --- | --- |
| [冻结注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [A 卡 §5.4](../../tasks/A_L1_L2_ALL_REMAINING.md) | a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72 |
| [真实 A2 圆](A2.md) | a52ab25d3ee433f29f558b6feff305ff60a0a3f56b8daf4b86ba5ea3816fcd20 |
| [冻结 Hardy 接口](../../inputs/round2/inputs/source_snapshot/versions/0cd97c2/C-L2-RATE.md) | 475f4f5126cf0bcc735f214014c093dc0ccbba4f7d4fd5cf7870cac0b53a15c2 |
| [已有单频上界](A2_single_frequency_upper.md) | c788d2d900bc4a61fca1e8691c0c01ce027707469fde88a17693bf3610ea6da6 |
| [同一物理目标的局部端点下界](A_LOCAL_HARDY_ENDPOINT.md) | 5f96ce40dfb92a4fd7ed091212b4665a0f7eb575830247c027c8866844cb5536 |

## 对象与新结论

保持真实圆轨道 $x_t=R_{2\pi t\alpha}e_1$、$A_1=0,A_2=R_{4\pi\alpha}$、$z_t=(x_t,x_{t-1})$、实际 $G=I_4$ 和物理目标 $W_g=B G^{-1/2}\pi_1$，$B=[0\ R_{4\pi\alpha}]$。真实标签为 $x_{t+1}$。原指数 Fock 核、零初值、先预测后揭晓、单位增益和单轨单遍均保持，$N$ 计实际标签更新。$S$ 为整条轨道的特征闭张成，$D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$、$V=\|W_g\Pi_S\|_{\rm HS}$。记 $M_N=\log N/\log\log N$（$N\ge16$）。对于 $\mathcal A_{1/4,1}$ 的每个成员，一条族一致上界为
$$
D_N^2\le C M_N^2/N \qquad (N\ge N_0).
\tag{1}
$$
$C,N_0$ 不随采用的 $\alpha$ 变化。固定 $\alpha_0=\sqrt2-1$ 的已审局部端点下界在无界整数子序列上达到同一尺度，因此该固定实例及其所在的 $\mathcal A_{1/4,1}$ 族均有有限正的归一化上极限：
$$
0<\limsup_N\frac{ND_N(\alpha_0)^2}{M_N^2}<\infty,\qquad
0<\limsup_N\frac{N}{M_N^2}\sup_{\alpha\in\mathcal A_{1/4,1}}D_N(\alpha)^2<\infty.
\tag{2}
$$
上界证明也给任意已先固定的 $\kappa>0,\sigma\ge1$ 的 $O_{\kappa,\sigma}(M_N^{2\sigma}/N)$ 统一界。式 (2) 的匹配结论使用共同 $(1/4,1)$。没有由此给出每个充分大整数的同阶下界。

## 完整物理 Hardy 函数

写 $\zeta_j=e^{2\pi i j\alpha}$、$p_j=e^{-2}I_{|j|}(2)$。归一化 Gram 为 $\sum_{j\in\mathbb Z}p_j\zeta_j^{n-\ell}$，$\sum_jp_j=1$。按 $n=t-1$，归一化真标签的复合输出为 $e^{-1}\zeta_1^{n+2}$。故其真实 Hardy 函数为
$$
F(z)=\frac{B_{\rm phys}(z)}{A(z)},\qquad
B_{\rm phys}(z)=\frac{e^{-1}\zeta_1^2}{1-z\zeta_1},\qquad
A(z)=\sum_{j\in\mathbb Z}\frac{p_j}{1-z\bar\zeta_j}.
\tag{3}
$$
在内积对第一变量线性的约定下，分子所在物理原子为 $\zeta_{-1}=\bar\zeta_1$。两个真实坐标的 Hardy 系数分别为实数，故第一加 $i$ 倍第二的复合保留其原平方和。冻结 Hardy 尾等式给 $D_N^2=\|\mathcal T_N F\|_{H^2}^2$，$\mathcal T_N$ 保留次数至少 $N$ 的系数。从此仅在证明中近似完整分母。

下面的估计允许固定有限物理角色的分子 $B_{\rm phys}=\sum_{|a|\le1}b_a/(1-z\bar\zeta_a)$，用 $b_a=0$ 表示不激活项。对真实 A2 圆，$b_{-1}$ 为上述实际系数，其他为零。常数可取依赖 $\kappa,\sigma,p_0,p_1,\sum_a|b_a|$；这些量在声明族内固定或有共同界。固定字母 $p_j$ 的相邻比来自 Bessel 正项：
$$
e^{-1}/j!\ \ge p_j \ \ge e^{-2}/j!,\qquad
p_{j+1}/p_j\le1/(j+1)\quad(j\ge0).
\tag{4}
$$
前两侧界由首项及 $\sum_\ell 1/\ell!=e$，比界由逐项比较 $(j+1+\ell)!$ 与 $(j+\ell)!$ 得到。

## 保留全部 \(\lvert j\rvert\le K\) 的有限分母

对含 $0,\pm1$ 的有限原索引集 $I$，设 $A_I(z)=\sum_{j\in I}p_j/(1-z\bar\zeta_j)$、$F_I=B_{\rm phys}/A_I$、$P_I=\sum_{j\in I}p_j\ge p_0$。盘内有 $\Re A_I\ge P_I/2$；圆周上避开原子时实部恰为 $P_I/2$。$F_I$ 在每个保留原子处可消去分母简单极点，其余圆周处有限，因而是闭盘邻域内解析的有理函数。也可把它识别成完整保留目标的有限 Clark 函数。

令 $I_K=[-K,K]\cap\mathbb Z$、$F_K=F_{I_K}$。对 $I\subset I_K$，圆周上不同原子的模 1 频距至少 $\kappa(2K)^{-\sigma}$。以下角变量 $t$ 用弧度，$\zeta_j=e^{i\theta_j}$，$t$ 的圆周距离取最短弧。故各保留原子互距至少 $c_\kappa K^{-\sigma}$，弦距亦有同阶下界。对盘内点求保留 Cauchy 和的目标份额，若离该目标原子不小于半最小弦距，用 $\Re A_I\ge p_0/2$ 直接估计。若更近，其余项的分母都至少是半间距，故目标份额为 1 减去一个模 $O(K^\sigma)$ 的其余份额。于是
$$
\|F_I\|_\infty\le C K^\sigma .
\tag{5}
$$

以下证明比 (5) 更适合高频的有限部分导数界
$$
\left\|\frac{d}{dt}F_K(e^{it})\right\|_{L^2(dt/2\pi)}^2
\le C K^{4\sigma}/p_K .
\tag{6}
$$
在圆上对每个原子 $l$ 取半径 $c K^{-\sigma}$ 的小弧，常数选到各弧互不交且其他原子始终离该弧至少同阶。去掉 $l$ 后，$A_{\rm bg}=A_{I_K}-p_l/(1-e^{it}\bar\zeta_l)$ 的模和导数分别至多 $C K^\sigma$、$C K^{2\sigma}$，由质量和至多 1 得到。为在物理极点处同时消去分子奇性，写
$$
F_K=\frac{b_l}{p_l}+\frac{\widetilde B_l}{A_{I_K}},\qquad
\widetilde B_l=B_{\rm phys}-(b_l/p_l)A_{I_K},\qquad
b_l=0\ \text{当 }l\notin\{-1,0,1\}.
$$
$\widetilde B_l$ 在小弧内无该原子的极点，其模和导数同样分别至多 $C K^\sigma$、$C K^{2\sigma}$。这里 $b_l/p_l$ 只有固定的物理支撑上才非零。

在小弧两侧分别写 $A_{I_K}(e^{it})=P_{I_K}/2+iY(t)$。用
$$
Y(t)=\sum_{j\in I_K}\frac{p_j}{2}\cot\frac{t-\theta_j}{2},\qquad
-Y'(t)=\sum_{j\in I_K}\frac{p_j}{4}\csc^2\frac{t-\theta_j}{2}>0 .
$$
以 $Y_{\rm bg}$ 表示去掉 $l$ 的部分，$|Y_{\rm bg}|\le CK^\sigma$。原子自身给 $p_l/4+(Y-Y_{\rm bg})^2/p_l$，故 $-Y'\le C(K^{2\sigma}+Y^2)/p_l$。对导数式中的分母项平方积分，用 $Y$ 单调更换变量得
$$
\int_{\text{弧 }l}\frac{|\widetilde B_l|^2|Y'|^2}{((P_{I_K}/2)^2+Y^2)^2}\,dt
\le \frac{C K^{2\sigma}}{p_l}
       \int_{\mathbb R}\frac{K^{2\sigma}+y^2}{((P_{I_K}/2)^2+y^2)^2}\,dy
\le C K^{4\sigma}/p_l .
$$
两侧各可用同一个全实轴积分，其因子 2 并入常数。分子导数项在所有小弧的平方积分之和至多 $CK^{4\sigma}$，因为弧互不重叠且 $P_{I_K}\ge p_0$。在补弧，分子与分母导数直接估计给平方积分 $O(K^{6\sigma})$。由 (4)，$\sum_{l\in I_K}1/p_l\le C/p_K$，且 $p_K K^{2\sigma}$ 有界。以上合成 (6)，从而由 Parseval 得
$$
\|\mathcal T_N F_K\|_2\le C K^{2\sigma}/(N\sqrt{p_K}).
\tag{7}
$$

## 新增单个原子的精确有理模型与无限尾

从 $I_K$ 起，按大小 $j=K+1,K+2,\ldots$ 依次添入 $+j$、$-j$，同一大小允许任取固定顺序。考虑添入 $\xi=\zeta_{\pm j}$，质量 $p=p_j$。旧集合 $I$ 含物理支撑且在 $[-j,j]$ 内，$\xi$ 与旧原子分离，弧距至少 $c j^{-\sigma}$。令 $A_*=A_I(\xi)$、$B_*=B_{\rm phys}(\xi)$、$h=p/A_*$、$q=(1+h)^{-1}$。$\Re A_*=P_I/2\ge p_0/2$，且 $|B_*|\le C j^\sigma$。新旧有理函数之差与冻结旧背景的模型分别为
$$
G_\xi(z)=\frac{B_{\rm phys}(z)}{A_I(z)+p/(1-z\bar\xi)}-\frac{B_{\rm phys}(z)}{A_I(z)},\qquad
R_\xi(z)=-\frac{B_*p}{A_*^2(1+h)}\frac1{1-qz\bar\xi}.
\tag{8}
$$
直接代数给 (8) 的第二式等于两个常背景比值之差。其模态寿命由正实部确定，因为
$$
1-|q|^2=\frac{p(2\Re A_*+p)}{|A_*|^2|1+h|^2}>0 .
$$
于是模型的系数尾有精确平方范数
$$
\|\mathcal T_N R_\xi\|_2^2
=\frac{|B_*|^2p}{|A_*|^2(2\Re A_*+p)}|q|^{2N}
\le C j^{2\sigma}\min\{p,(N+1)^{-1}\}.
\tag{9}
$$
第一个界用 $|A_*|\ge p_0/2$。第二个界用 $p/|A_*|^2\le C(1-|q|^2)$ 和 $u(1-u)^N\le1/(N+1)$（$0\le u\le1$）。这一计算同时保留物理分子取值和实际背景大小。

为了控制模型余项，在以 $\xi$ 为中心的角变量 $\theta$ 上取 $|\theta|\le \sqrt p$。充分大 $j$ 时由阶乘质量有 $\sqrt p=o(j^{-\sigma})$。旧分母与物理分子的变化各至多 $Cj^{2\sigma}|\theta|$，因为所有旧原子及物理极点都在至少 $c j^{-\sigma}$ 外。分别比较 (8) 中两个比值及其冻结值，分母的实部下界均至少 $p_0/2$，且 $|B_*|\le Cj^\sigma$。因而此弧上的差 $|G_\xi-R_\xi|\le C j^{3\sigma}|\theta|$，其 $L^2$ 范数至多 $C j^{3\sigma}p^{3/4}$。在补弧，直接把新增项从两个分式相减提出来。由 (5) 和实部下界有
$$
|G_\xi(e^{it})|+|R_\xi(e^{it})|\le C j^\sigma p/|\theta|
\quad(\sqrt p<|\theta|\le\pi).
$$
补弧平方积分至多 $C j^{2\sigma}p^2/\sqrt p$。合并得
$$
\|G_\xi-R_\xi\|_2\le C j^{3\sigma}p_j^{3/4}.
\tag{10}
$$
(8)–(10) 只在单次有限增量上比较边界值。由 (9) 在 $N=0$ 的界和 (10)，$\sum_\xi\|G_\xi\|_2<\infty$。有限序列因而在 $H^2$ 内收敛，同时 $A_{I_K}$ 按 $\sum p_j=1$ 在紧子盘一致收敛于完整 $A$，其盘内实部有正下界。两种极限相同，故 $F=F_K+\sum_{j>K,\ \xi=\zeta_{\pm j}}G_\xi$ 是真正的 $H^2$ 恒等式。这里无须给稠密完整谱的圆周边界逐项求值。

## 平衡与同域比较

对充分大的整数 $N$，取最大整数 $K\ge1$ 满足 $p_K\ge K^{2\sigma}/N$。由 (4) 有 $-\log p_j=j\log j+O(j)$，分别代入 $K$ 与不满足条件的 $K+1$，得到 $K\asymp M_N$。由 (7)，有限部分的尾范数至多 $C K^\sigma/\sqrt N$。

对未保留的增量，取固定整数 $b>2\sigma$。从 $p_{K+1}<(K+1)^{2\sigma}/N$ 再用 $b$ 次相邻比，得到 $p_{K+1+b}<1/N$ 对充分大 $N$ 成立。中间至多 $b$ 个大小索引用 (9) 的 $1/(N+1)$ 分支，每个大小有两个原子，故合计范数至多 $C K^\sigma/\sqrt N$。对其余原子，$\sum_{j\ge K+1+b}j^\sigma\sqrt{p_j}\le C K^\sigma/\sqrt N$，由足够大索引后的加权几何比得到。最后，完整模型误差尾满足
$$
\sum_{j>K} j^{3\sigma}p_j^{3/4}
\le C K^{3\sigma}p_{K+1}^{3/4}
\le C K^{9\sigma/2} N^{-3/4}
=o(K^\sigma/\sqrt N).
$$
这里的所有阈值可取由固定 $\kappa,\sigma$、阶乘质量和物理幅度界共同决定。加上有限部分并平方，得 $D_N^2=O_{\kappa,\sigma}(M_N^{2\sigma}/N)$。较小整数用实际投影界 $D_N\le V$，尤其 $D_0=V$。若取 $\sigma=1$，即 (1)。

冻结单频 $\alpha_0=\sqrt2-1$ 满足 $\|h\alpha_0\|\ge1/(4|h|)$，由最近整数的二次范数给出。因此它属于指定族，并满足 (1)。已审下界给同一实例的无界整数子序列 $N_k$，$D_{N_k}(\alpha_0)^2\gtrsim M_{N_k}^2/N_k$，且同一个实例给指定族上确界的下界。于是得到 (2)。原候选 $M_N^4\log N/N$ 在固定 $(1/4,1)$ 域内比 (1) 大一个趋于无穷的因子，不能作为该域的匹配下界。更强的全大整数双边等价，以及其他已固定算术类的匹配下界，分别保留其原量词。

