# A-L2.3 两频真实物理 Hardy 尾的联合零点尺度

作者 @cobalt。补证待非作者复核。原问题 SHA-256 为 545349d87ac7d7d684c7562995c7007311256c317bdc3f04c5cce6ce44787fd5。

| 冻结依赖 | SHA-256 |
| --- | --- |
| [问题注册表](../../plan/04_QUESTION_REGISTER.json) | 54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740 |
| [A1 真实两频谱与 Hardy 接口](../../inputs/round2/results/A_L1_L2/A1_two_frequency_rate.md) | f5da3977bd6b8bf19ed3c46c5dc60a613b39b4aa26e8fb7624b0ed4b21b89b8a |
| [A-L2.3 原同域上界](A_L2_SHARPNESS.md) | b52b5e9b41c6aa575d182622773f0230475def8ead7050829c7b458f9ca301d5 |
| [A2 单频逐原子上界](A2_single_frequency_endpoint_upper.md) | fd07011f57b4efe9700dd32e0cffd1c39e636ce21ee480bd875f135163a544c4 |

## 对象与结论

采用 A1 的真实两频守恒实值 AR(2)、相邻拼接、实际 $G$、两个非零白化旋转分量与可选常值分量。保持物理 $W_g=BG^{-1/2}\pi_1$、原 Fock 核、零初值、单位 source 增益和单轨单遍。$N$ 是已经揭晓并使用的标签数。写 $D_N=\|W_N-W_g\Pi_S\|_{\rm HS}$、$V=\|W_g\Pi_S\|_{\rm HS}$。$V=0$ 时 $D_N=0$。令 $V>0$，频率满足原共同频距 $\|h\cdot\alpha\|\ge\kappa\|h\|_\infty^{-\sigma}$。沿用 A1 的
$$
 \zeta_k=e^{2\pi i k\cdot\alpha},\quad p_k=\prod_{i=1}^2e^{-2s_i}I_{|k_i|}(2s_i),\quad
 A(z)=\sum_k\frac{p_k}{1-z\bar\zeta_k},\quad
 B_{\rm phys}(z)=\sum_{a\in E}\frac{v_a}{1-z\bar\zeta_a},\quad E=\{0,\pm e_1,\pm e_2\}.
$$
这里 $V^2=\sum_{a\in E}\|v_a\|^2/p_a$，$F=B_{\rm phys}/A$ 在盘内，$D_N=\|\mathcal T_N F\|_{H^2}$，$\mathcal T_N$ 为第 $N$ 项起的系数尾。有限和仅用于证明。

对全部充分大的 $K=\|k\|_\infty$，第 1 节所构造的 $z_k$ 是完整外盘 Cauchy 和的相异简单零点。设 $\delta_k=|z_k|^2-1$，$M_N=\log N/\log\log N$，并定义
$$
 E_k(N)=\delta_k(1+\delta_k)^{-N}\|B_{\rm phys}(z_k)\|^2,\qquad
 S(N)=\sum_{\|k\|_\infty\ge K_*}E_k(N).
\tag{1}
$$
共同阈值 $K_*$ 只依赖冻结参数组。以下证明
$$
  D_N^2=(1+o_{\mathcal P}(1))S(N),\qquad
 \frac{c_{\mathcal P}V^2}{N M_N^{2\sigma+5}}\le S(N)\le
 \frac{C_{\mathcal P}V^2 M_N^{2\sigma}}{N}.
\tag{2}
$$
$o_{\mathcal P}(1)$ 对固定参数组中的全部 $V>0$ 成员一致。这样固定轨道可用 (1) 表示各整数的实际尺度；固定非空族也有相同等价
$\mathcal R_{\mathcal P}(N)=(1+o_{\mathcal P}(1))\sup_{\mathfrak F_2(\mathcal P),\,V>0}S(N)/V^2$。
族上确界化成某个显式对数幂仍需要原频距类的匹配构造。第 6 节判定纯 $N^{-1}$ 端点，并给频距指数为 2 的同域匹配上包络条件。

## 1. 每个大原子的完整外盘零点

在同一家族内，Bessel 首项和上界、阶乘估计共同给
$$
 e^{-2K\log(K+1)-C(K+1)}\le p_k\le e^{-K\log(K+1)+C(K+1)}.
\tag{3}
$$
同样的上界（改变 $C$）适用于 $\tau_K=\sum_{\|l\|_\infty>K}p_l$，由 A1 的两个边缘阶乘尾直接得到。后文的 $c,C$ 允许随固定参数组变化。有限物理支撑质量共同有正下界。

在 $\Lambda_{6K}=[-6K,6K]^2$ 内去掉 $k$，记
$$
 b_k=\sum_{l\in\Lambda_{6K}\setminus\{k\}}\frac{p_l}{1-\zeta_k\bar\zeta_l}.
$$
因为 $\Re(1-e^{it})^{-1}=1/2$（$t\notin2\pi\mathbb Z$），$\Re b_k=(1-\tau_{6K}-p_k)/2$ 有共同正下界。频距给 $|b_k|\le CK^\sigma$。令 $z=\zeta_k(1+x)$，并把同一有限背景写为 $b_k(x)$。在 $|x|\le C_0 p_k$ 内，保留原子与 $\zeta_k$ 的弦距至少 $cK^{-\sigma}$，故 $|b_k(x)-b_k|\le C K^{2\sigma}|x|$。以 $x_0=p_k/b_k$ 为中心，取半径 $C_1p_k^2K^{2\sigma}$。整个盘满足
$$
 |x|\le C_0p_k,\qquad |1+x|-1\ge cp_k K^{-2\sigma}.
$$
第二式用 $\Re x_0=p_k\Re b_k/|b_k|^2$ 和 $p_kK^{4\sigma}\to0$。外盘全谱和在该盘解析。对 $xA_{\rm ext}(\zeta_k(1+x))$，保留原子的差项 $x(b_k(x)-b_k)$ 至多 $Cp_k^2K^{2\sigma}$，盒外项至多 $C\tau_{6K}K^{2\sigma}$。由 (3)，$\tau_{6K}=o(p_k^2)$ 一致成立。取固定充分大的 $C_1$，边界上两项之和严格小于 $|xb_k-p_k|$，Rouché 给一个按重数计的零点。于是
$$
 z_k=\zeta_k\left(1+\frac{p_k}{b_k}+O(p_k^2K^{2\sigma})\right),\qquad
 \delta_k=\frac{p_k(1-\tau_{6K}-p_k)}{|b_k|^2}\left[1+O(p_k K^{4\sigma})\right],
 \qquad c p_kK^{-2\sigma}\le\delta_k\le Cp_k.
\tag{4}
$$
所有误差常数在冻结参数组内一致。$B_{\rm phys}$ 只有固定五个潜在极点；对这里的 $z_k$ 有 $\|B_{\rm phys}(z_k)\|+\|B_{\rm phys}(\zeta_k)\|\le CVK^\sigma$，且二者的向量差至多 $CV p_kK^{2\sigma}$。这是物理支撑弦距、$\|v_a\|\le V\sqrt{p_a}$ 及有限和导数界的直接结果。

## 2. 全谱 Gram 界和真实尾下界

以下估计同时适用于 (4) 的点，或任意满足相同角位移及径向界的外盘点 $\widetilde z_k$。设 $w_k=1/\bar z_k$，单位 Hardy 核 $K_{w_k}(z)=\sqrt{1-|w_k|^2}/(1-z\bar w_k)$。其 Gram 非对角模为
$$
 |G_{kl}|=\frac{\sqrt{\delta_k\delta_l}}{|z_k\bar z_l-1|}.
\tag{5}
$$
记 $K=\|k\|_\infty$、$J=\|l\|_\infty$。若 $K/8\le J\le8K$，两角频弦距至少 $cK^{-\sigma}$，而两次角位移均至多 $C(p_k+p_l)$，一致小于半个该下界。于是分母至少 $cK^{-\sigma}$。这一范围的当前行和至多 $C K^{2+\sigma}e^{-cK\log(K+1)}$，由 (3)–(4) 及 $O(K^2)$ 点数得到。若 $J>8K$，则 $|z_k\bar z_l-1|\ge |z_k||z_l|-1\ge c\delta_k$，由 (3)–(4) 有 $\delta_l/\delta_k\le C e^{-cJ\log(J+1)}$。逐壳以 $8J$ 个点求和。若 $J<K/8$，交换两者得到 $\delta_k/\delta_l\le C e^{-cK\log(K+1)}$，点数仍为 $O(K^2)$。这些严格分离也说明所有够大 $K$ 的零点相异。收集后对任意 $L\ge K_*$，
$$
 \sup_{\|k\|_\infty\ge L}\sum_{\substack{\|l\|_\infty\ge L\\ l\ne k}}|G_{kl}|
 \le \varepsilon_L,\qquad
 \varepsilon_L=C e^{-c L\log(L+1)} .
\tag{6}
$$
有限子集或任意稀疏选集有同样的界。Schur 界与取有限支撑极限给 Gram 在 $\ell^2$ 上介于 $(1-\varepsilon_L)I$ 和 $(1+\varepsilon_L)I$。这一步同时控制任意远的壳层干涉。

令 $\Theta=1-1/A$。因为 $\mu$ 是奇异概率测度，该 Clark 内函数在圆周上模为 1，且反射恒等式给 $\Theta(w_k)=0$。具体地，
$A_{\rm ext}(z)=1-\overline{A(1/\bar z)}$，由每一项的初等分式恒等式及 $\sum p_k=1$ 得到。
令 $G_F=\Theta\bar z\,\overline F$ 为边界共轭。圆周上 $\Re A=1/2$ 几乎处处（奇异测度 Poisson 值的边界等式），故
$$
 G_F(z)=(1-\Theta(z))\sum_{a\in E}
                  \frac{\overline v_a\bar\zeta_a}{1-z\bar\zeta_a}.
$$
右式解析且属于 $H^2$，因为它等于 $V_\mu f_*$，其中 $f_*(\zeta_a)=\overline{v_a}\bar\zeta_a/p_a$ 在 $E$ 上、其余为零。设 $P$ 为 $F$ 的前 $N$ 项多项式。$H_N=z^NG_F-\Theta z^{N-1}\overline P$ 解析，且 $||H_N||_{H^2}^2=D_N^2$，由圆周表达 $H_N=\Theta z^{N-1}\overline{(F-P)}$ 得到。$N=0$ 时多项式项为零。代入 $w_k$ 给 $H_N(w_k)=w_k^NG_F(w_k)$ 及 $\overline{B_{\rm phys}(z_k)}=-w_k G_F(w_k)$，所以
$(1-|w_k|^2)\|H_N(w_k)\|^2= E_k(N)$。由 (6) 的 Bessel 界，
$$
 D_N^2\ge \frac1{1+\varepsilon_L}\sum_{\|k\|_\infty\ge L} E_k(N)
 \quad\text{对每个 }L\ge K_* .
\tag{7}
$$
(7) 使用所有所选完整外盘零点的真实物理分子。

## 3. 主谱、两个频带与谱外余量

固定 $a=4/5$，令 $I_N=\{k:p_k\ge N^{-a}\}$。由 (3)，$I_N$ 含全部 $K\le M_N/8$ 且包含于 $K\le 8M_N$，对充分大 $N$ 成立。$I_N$ 外的大原子均有 $K\ge M_N/8$。$I_N$ 中且 $K\ge K_*$ 的零点有 $N\delta_k\ge cN^{1-a}M_N^{-2\sigma}$，所以其 (1) 的和为 $o(V^2N^{-2})$。$K>8M_N$ 时用 $\delta_k\le Cp_k$、$|B_{\rm phys}(z_k)|^2\le CV^2K^{2\sigma}$，以及 (3) 的逐壳和，得其和也为 $o(V^2N^{-2})$。故主谱可取
$$
 \mathcal J_N=\{k:p_k<N^{-a},\ \|k\|_\infty\le8M_N\}.
\tag{8}
$$
这里从 $K_*$ 开始的有限低壳已在第一类中包含。

在主谱上，零点角度之间及与每个物理支撑角之间的距离至少 $cM_N^{-\sigma}$。对一个物理角按距离排序，每一侧的第 $j$ 个弧距至少 $cj M_N^{-\sigma}$。弦距与短弧等价，外盘点与单位圆物理点的距离至少对应的弦距。用 $\sum_{j\ge1}j^{-2}<\infty$，再对五个物理项作 Cauchy–Schwarz，得到
$$
 \sum_{k\in\mathcal J_N}\|B_{\rm phys}(z_k)\|^2\le CV^2M_N^{2\sigma}.
\tag{9}
$$
因此 $S(N)\le CV^2 M_N^{2\sigma}/N$。给定 $0<u<v$，质量带 $Np_k\in[u,v]$ 与径向带 $N\delta_k\in[u,v]$ 可在 (8) 内各自取交、取差，其每部分的和仍直接受 (7) 控制。对遗漏区有
$$
\begin{aligned}
 \sum_{\mathcal J_N:\ Np_k<u}E_k+\sum_{\mathcal J_N:\ N\delta_k<u}E_k
 &\le CV^2 M_N^{2\sigma}u/N,\\
 \sum_{\mathcal J_N:\ N\delta_k>v} E_k &\le CV^2 M_N^{2\sigma}e^{-v/4}/N .
\end{aligned}
\tag{10}
$$
第二式用 $\log(1+\delta_k)\ge\delta_k/2$ 及 $x e^{-x/2}\le C e^{-x/4}$。高质量一侧只能直接用 $N\delta_k\ge c Np_k M_N^{-2\sigma}$。因此以 $Np_k>v$ 替代第二式时，指数变为 $c v M_N^{-2\sigma}$；固定宽度的纯质量带不能由此捕获径向主项。取 $u=M_N^{-(4\sigma+6)}$、$v=16\log N$ 后，径向带两端及 (8) 外的项均为 $o(V^2/(N M_N^{2\sigma+5}))$。

为给所有大整数一个共同正下界，取轴上首个 $p_{(j,0)}\le1/N$ 的大 $j$，则 $j\asymp M_N$。Bessel 首项和上界给相邻比下界 $c/j$，所以五个连续点 $k=(j+b,0)$（$0\le b\le4$）的质量皆在 $[c/(N M_N^5),1/N]$。其角点两两有共同正分离。记 $P_B(z)=B_{\rm phys}(z)\prod_{a\in E}(1-z\bar\zeta_a)$，次数至多 4。至少有一个 $\|v_a\|\ge c V$，而在 $\zeta_a$ 上只有物理第 $a$ 项存留，故 $\|P_B(\zeta_a)\|\ge c V$。用上述五角点做 Lagrange 插值，基函数在单位圆的模统一有界，故其中一个角点满足 $\|P_B(\zeta_k)\|\ge cV$。乘积因子在单位圆模至多 $2^5$，所以 $\|B_{\rm phys}(\zeta_k)\|\ge cV$，移至 $z_k$ 后利用 (4) 仍有这一量级。该项的 $N\delta_k\le C$ 且 $\delta_k\ge c/(N M_N^{2\sigma+5})$。这证明 (2) 中 $S(N)$ 的全整数下界，并验证上述径向截取的相对余量。

## 4. 单频证明的两频延拓

本节从 A2 单频稿移用小弧导数估计和单次添原子的冻结背景比较。两频情况下，同一壳的许多原子可能同时贡献；累加使用 (6) 的二次型界。

先保留 $I_N$，后按质量递减添加余下的单原子，任意固定同质量次序。记添加 $k$ 时的旧集合为 $I(k)$。对 $K=\|k\|_\infty$ 足够大，由 (3) 及质量顺序，
$$
 [-\lfloor K/8\rfloor,\lfloor K/8\rfloor]^2
 \subset I(k)\subset[-6K,6K]^2\setminus\{k\}.
\tag{11}
$$
小盒的所有点质量严格较大，大盒外的所有点质量严格较小。设 $P_k=\sum_{l\in I(k)}p_l$，$A_k(z)=\sum_{l\in I(k)}p_l/(1-z\bar\zeta_l)$，$b_k^*=A_k(\zeta_k)$，$B_k^*=B_{\rm phys}(\zeta_k)$。有 $\Re b_k^*=P_k/2\ge c$，$|b_k^*|\le CK^\sigma$。冻结极点为 $z_k^*=\zeta_k(1+p_k/b_k^*)$，$\delta_k^*=|z_k^*|^2-1=p_k(P_k+p_k)/|b_k^*|^2$。它们满足 (6) 的同样条件。

旧分母 $A_k$ 的每项及除去固定物理奇性的背景在 $|\theta|\le\sqrt{p_k}$ 上离其原子至少 $cK^{-\sigma}$。因此旧分母和真实分子相对各自冻结值的变化至多 $CK^{2\sigma}|\theta|$、$CV K^{2\sigma}|\theta|$。这段圆弧不含任何物理支撑，位于高壳新原子周围。旧分母、添原子后的分母以及冻结分母各自实部至少 $c$，可将分式相减。设 $\Delta_k=B_{\rm phys}/(A_k+p_k/(1-z\bar\zeta_k))-B_{\rm phys}/A_k$，冻结模型为
$$
 R_k(z)=-\frac{B_k^* p_k}{(b_k^*)^2(1+p_k/b_k^*)}\frac{1}{1-z/z_k^*}.
\tag{12}
$$
小弧上分式变化给 $|\Delta_k-R_k|\le CV K^{3\sigma}|\theta|$。在补弧，直接提出新增项并用有限商的 $\|B_{\rm phys}/A_k\|_\infty\le CV K^\sigma$，给 $|\Delta_k|+|R_k|\le CV K^\sigma p_k/|\theta|$。有限商界由 A1 的目标支撑逐项比较得到。积分两段得到
$$
 \|\Delta_k-R_k\|_{H^2}\le CV K^{3\sigma}p_k^{3/4}.
\tag{13}
$$
各有限商闭盘邻域解析，因为在保留原子处相应奇性可消，圆周其余点分母实部为 $P_k/2$。由 (3)、(12) 及 (13)，有限增量范数可求和。它们在 $H^2$ 求和得到完整 $F$，因为分母在紧子盘一致收敛且实部有共同正下界。

对初始有限商 $F_{I_N}$，按 A2 小弧证明在每个保留原子周围取互不相交、长 $cM_N^{-\sigma}$ 的弧。若弧中心是物理项，先写 $F_{I_N}=v_l/p_l+[B_{\rm phys}-(v_l/p_l)A_{I_N}]/A_{I_N}$。括号内消去该项，模和角导数分别至多 $CV M_N^\sigma$、$CV M_N^{2\sigma}$。写弧内 $A_{I_N}=P/2+iY$，则 $Y$ 单调，且去掉该原子后的背景模至多 $CM_N^\sigma$。单原子项的导数恒等式给 $|Y'|\le C(M_N^{2\sigma}+Y^2)/p_l$。换变量 $Y$ 后，该弧的分母导数平方积分至多 $CV^2 M_N^{4\sigma}/p_l$。分子导数的贡献由互不交弧的总长度给 $CV^2M_N^{4\sigma}$；补弧直接求导给 $CV^2M_N^{6\sigma}$。这里 $\sum_{l\in I_N}p_l^{-1}\le C M_N^2N^a$，故 Parseval 给
$$
 \|\mathcal T_N F_{I_N}\|_{H^2}\le CV M_N^{2\sigma+1} N^{-1+a/2}.
$$
对 (13) 求和，$I_N$ 外且 $K\le8M_N$ 的项至多 $CV M_N^{3\sigma+2} N^{-3a/4}$。更远的项由 (3) 逐壳求和，为 $o(VN^{-2})$。因此
$$
 \left\|\mathcal T_N F-\sum_{k\notin I_N}\mathcal T_N R_k\right\|_{H^2}
 \le CV M_N^{3\sigma+2}N^{-3/5}.
\tag{14}
$$

## 5. 真实尾与完整外盘权重的匹配

从 (12) 的几何系数直接求和，有
$$
 \|\mathcal T_N R_k\|_{H^2}^2=E_k^*(N):=
 \frac{\|B_k^*\|^2\delta_k^*}{(P_k+p_k)^2}(1+\delta_k^*)^{-N}.
\tag{15}
$$
每项尾向量仍沿 $z_k^*$ 的正规化 Hardy 核，只有几何系数的前因子变化。用 (6) 对应的 $I-\varepsilon I$ 与 $I+\varepsilon I$ 二次型夹界，对向量输出逐坐标求和，得到模型和的平方范数等于 $(1+o_{\mathcal P}(1))\sum_{k\notin I_N}E_k^*(N)$。任意两相异尺度都在同一个 Gram 比较中。

由 (11) 及旧背景和 $b_k$ 的差项均在 $K/8$ 之外，可得
$$
 |b_k^*-b_k|\le CK^\sigma\tau_{\lfloor K/8\rfloor},\qquad
 (P_k+p_k)^{-2}=1+O(\tau_{\lfloor K/8\rfloor}),\qquad
 \delta_k^*/\delta_k=1+O(e^{-cK\log(K+1)}).
\tag{16}
$$
最后一式结合 $\Re b_k\ge c$、(4) 和阶乘尾。对 (8) 外且 $k\notin I_N$ 的模型项，由 (3)、(15) 恢复相同的远壳小余量。主谱上 $K\ge M_N/8$，所以 (16) 中的相对误差乘以 $\log N$ 仍趋零。先略去 $N\delta_k>16\log N$，模型和真实两侧都由 (9) 型角距求和及 $\delta_k^*/\delta_k\to1$ 得 $o(V^2N^{-2})$。其余项的 $\delta(1+\delta)^{-N}$ 因子在 (15) 和 (1) 间相对 $1+o_{\mathcal P}(1)$，从 $\log(1+\delta_k^*)-\log(1+\delta_k)$ 的导数界直接得到。物理分子变动用加权 $\ell^2$ 三角不等式处理，避免除以可能接近零的值。由 (4)，$\|B_k^*-B_{\rm phys}(z_k)\|\le CV M_N^{2\sigma}N^{-a}$；乘每项至多 $C/\sqrt N$ 的权重平方根，并按 $O(M_N^2)$ 点数取平方和，给 $CV M_N^{2\sigma+1}N^{-a-1/2}$ 的范数差。用第 3 节的全整数下界比较，分子差、(14) 及两侧所略项均为 $o(\sqrt{S(N)})$ 的范数贡献。故 (2) 的真实尾等价成立。

## 6. 纯幂端点和剩余算术问题

任取一项非零物理系数 $v_a$。由二维 Dirichlet 鸽巢法，对无界整数索引 $h$ 有 $0<\|h\cdot\alpha\|\le C\|h\|_\infty^{-2}$。具体地，把 $(Q+1)^2$ 个 $0\le h_1,h_2\le Q$ 的相位在圆上排序，找间距不超过 $(Q+1)^{-2}$ 的一对，取差。原频距排除零距离与有界差无限复现。令 $k=a+h$，则 $\zeta_k\to\zeta_a$，其余物理极点固定分离，且零点位移 $O(p_k)$ 小于原弦距的任意固定分数。故 $\|B_{\rm phys}(z_k)\|\ge c_{\rm orbit} \|k\|_\infty^2$。取 $N_k=\lceil 1/\delta_k\rceil$，由 (3)–(4)，$M_{N_k}\asymp\|k\|_\infty$。单项 (7) 给
$$
 N_k D_{N_k}^2\ge c_{\rm orbit} M_{N_k}^4 .
$$
故每个固定 $V>0$ 的原轨道都排除纯 $D_N^2=O(1/N)$，但所有 $\gamma<1$ 的 $O(N^{-\gamma})$ 由 (2) 成立。同一非空冻结族选任意合法 $V>0$ 成员也排除该纯端点。若族共同指数 $\sigma=2$ 且含合法 $V>0$ 成员，第 3 节上界与这里的子序列匹配，归一化上包络为 $M_N^4/N$。一般固定 $\sigma>2$ 的显式对数幂匹配需要关于该族内接触非零物理支撑的近共振序列的额外下界。式 (1)–(2) 给出原固定轨道的各整数尺度及原族的等价谱表达。
