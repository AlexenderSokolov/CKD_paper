# Q1｜真实最小源的切向项及其精确物理密度

作者 @cobalt，v01，待非作者同版复核。固定原立方双频、实际混合核、真实 $x=1$ 和物理读出。真实最小源的切向部分等于 $P^*g^{\rm tan}$，其中 $g^{\rm tan}$ 是原字长至多 3 的显式三角多项式，原预算范数小于 $0.119$。从物理源扣除这一项后，原全大预算正幂问题等价于估计两个剩余方向之和的距离。完整物理匹配在 $(9,9)$ 截止后，切向项对每块高阶 Beta 亏损的影响小于 $8.48\times10^{-4}$。

## 1. 对原四个反射块的精确分解

取冻结四块坐标 $f=(\cos,\sin)$、$V=f(\phi)\otimes f(\psi)$ 和 $w=DV$，其中 $D=\operatorname{diag}(\sqrt{\lambda_{uv}})$。用 $s=\cos^2\phi$、$t=\cos^2\psi$ 及 $b=e^{-\|w\|^2}=e^{-4}B$。四块的单位读出为 $Y_{uv}=f_u(\phi)f_v(\psi)$，相应固定白化方向为 $a_{uv}=D^{-1}e_{uv}$，所以 $Y_{uv}=a_{uv}^{\mathsf T}w$。原该块未投影的导数源为
$$
 U_{uv}=\int b\,\partial_{a_{uv}}\Phi(w)\,dm .
$$
在乘积单位特征坐标中，$V,V_\phi,V_\psi,V_{\phi\psi}$ 是正交归一基。分解 $e_{uv}$ 后再乘 $D/\lambda_{uv}$，得到
$$
 a_{uv}
 =\lambda_{uv}^{-1}
 \bigl(
  Y_{uv}w + f'_u f_v w_\phi + f_u f'_v w_\psi + f'_u f'_v w_{\phi\psi}
 \bigr).
 \tag{1}
$$
两个中项是切向导数。其余两项分别是乘积单位坐标中的径向与混合法向，经同一白化线性映射送入 Fock 导数方向。记它们对 $U_{uv}$ 的贡献为
$$
 U^{\rm rem}_{uv}=
 \lambda_{uv}^{-1}\int b
   \left(Y_{uv}\,\partial_w\Phi(w)+f'_u f'_v\,\partial_{w_{\phi\psi}}\Phi(w)\right)dm .
 \tag{2}
$$
方向 $\partial_w$ 在第 $j$ 个齐次层乘以 $j$。角函数和方向均有界，实际整级数导数平方和一致可和，故这些积分在原 Fock 空间中成立。各项在双覆盖纤维上相同，可在两角乘积 Haar 上积分。

用 $\partial_{w_\phi}\Phi(w)=\partial_\phi\Phi(w)$ 及相应的 $\psi$ 公式，对式 (1) 的切向两项作周期分部积分。原伴随满足 $P^*g=\int b\,g\,\Phi(w)dm$，因此
$$
 U_{uv}-U^{\rm rem}_{uv}=P^*g^{\rm tan}_{uv},\qquad
 g^{\rm tan}_{uv}
 =-\frac{\partial_\phi(b f'_u f_v)+\partial_\psi(b f_u f'_v)}
         {\lambda_{uv}b}
 =\frac{Y_{uv}}{\lambda_{uv}}(8-2u-4v-2s-4t).
 \tag{3}
$$
末式用 $(\log b)_\phi=-s'$、$(\log b)_\psi=-2t'$、$f''_i=-f_i$ 和 $s'f'_u=2(1-u-s)f_u$。$t$ 轴满足相同恒等式。$Y_{uv}$ 乘括号只含两角各自的一阶及三阶奇谐波。原字长等于两角 Fourier 指标的最大绝对值，故至多为 3。

## 2. 原物理预算和距离

按原相位系数
$$
 \gamma_{00}=\cos\alpha_1,\quad \gamma_{11}=-\cos\alpha_1,\quad
 \gamma_{10}=\gamma_{01}=-\sin\alpha_1
$$
定义 $g^{\rm tan}=\sum\gamma_{uv}g^{\rm tan}_{uv}$、$\bar U_{\rm rem}=\Pi_{\mathcal F}\sum\gamma_{uv}U^{\rm rem}_{uv}$。各项保留原反射块，$P^*g^{\rm tan}$ 属于 $\mathcal F$，由式 (3) 得
$$
 \bar U_1=P^*g^{\rm tan}+\bar U_{\rm rem}.
 \tag{4}
$$
原实际预算测度 $d\pi=bd\,dm$ 满足 $bd\le e^{-5/2}$。确实，在计算 $bd$ 的积分中，
$$
 w(\theta)^{\mathsf T}w(\varphi)-\|w(\theta)\|^2-\|w(\varphi)\|^2
 \le -\tfrac12(\|w(\theta)\|^2+\|w(\varphi)\|^2)
 \le-5/2.
$$
原 Haar 块权重为 $\nu_u\otimes\nu_v$，总质量 $1/4$。在其概率化的一维边际下，$s,t$ 的均值分别为 $3/4-u/2,3/4-v/2$，各自方差为 $1/16$。两坐标独立，由式 (3)
$$
 \|g^{\rm tan}_{uv}\|_{L^2(m)}^2
 =\frac{(7/2-u-2v)^2+5/4}{4\lambda_{uv}^2}.
$$
余弦块的平方和为 $519/3025$，正弦块的平方和为 $31/189$。不同反射块在实际预算权重下也正交。用 $\cos^2\alpha_1+\sin^2\alpha_1=1$，
$$
 \|g^{\rm tan}\|_{\mathcal H}\le e^{-5/4}\sqrt{519/3025}<0.119.
 \tag{5}
$$
最后的十进上界可对 $e^{5/2}$ 取第 12 阶正项部分和后用有理数验证。

令 $r_{\rm tan}=\|g^{\rm tan}\|_{\mathcal H}$，对任一源 $V$ 仍在同一个实际 $P^*$ 上定义预算距离 $d_V$。在预算内加减 $g^{\rm tan}$ 给
$$
 d_{\bar U_1}(R+r_{\rm tan})\le d_{\bar U_{\rm rem}}(R),\qquad
 d_{\bar U_{\rm rem}}(R+r_{\rm tan})\le d_{\bar U_1}(R).
 \tag{6}
$$
因此全大预算上的任意固定正幂指数在两者间等价。由原已审端点判据，实际二阶逆谱端点有限当且仅当最小源属于 $\operatorname{Ran}P^*$。式 (4) 使该端点在两者间也等价。由原已审 $PP^*=A$ 与 $\|(I-A)^jA\|\le 1/(ej)$，切向读出 $Ag^{\rm tan}$ 在 Haar 层满足 $\|(I-A)^jAg^{\rm tan}\|_{\mathcal H}<0.119/(ej)$，适用于全部整数 $j\ge1$。

## 3. 同一有限 Gram 的两个接口

记 $Q_k$ 为块内双次数 $(k,k)$ 的 Haar 投影，$n=2N+1$。整体取第 $n$ 阶以下的切向源时，正规方程的切向密度精确为 $P_{\le n}(Bg^{\rm tan}_{uv})$。原因是原合成算子截到 $n$ 后只读取原字长至多 $n$ 的 Haar 分量，且有限真实 Gram 在该空间正定。映到块内，密度就是 $Q_N(BR_{uv})$，其中 $R_{uv}=(8-2u-4v-2s-4t)/\lambda_{uv}$。

用 $e^{-r}$ 的 $k-1$ 阶 Taylor 多项式乘 $R_{uv}$，得双次数至多 $(k,k)$ 的试验多项式。由 $|r|\le3/2$、$\|R_{uv}\|_\infty\le8/5$、块测度质量 $1/4$，再用实际 Beta 平均的概率 $L^2$ 压缩，
$$
 \|\mathcal A_N(I-Q_k)Q_N(BR_{uv})\|_{L^1(\pi_N)}
 \le \frac85 e^{3/2}\frac{(3/2)^k}{k!},
 \qquad 1\le k\le N.
 \tag{7}
$$
概率化的块范数是原块 Haar 范数的两倍，与质量因子 $1/2$ 抵消。高阶阈值的正部函数是 1-Lipschitz，故式 (7) 也界定只保留式 (2) 后，同一完整有限匹配的亏损变化。代入 $e^{3/2}<5$、$k=9$ 即得开头的上界。

若原计算将真实源先截到 $m<n$ 并把其余层置零，切向解与上述整体切向解之差是 $-T_n^{-1}\mathcal E_{\le n}^{*}\mathcal E_{(m,n]}(Bg^{\rm tan}_{uv})$。原实际逆界用 $\mu=32/55+32/63$，给出范数上界
$$
 \sqrt{14n!\mu^n}\,\|\mathcal E_{>m}(Bg^{\rm tan}_{uv})\|
 \le e^{Cn}\sqrt{\frac{n!}{(m+2)!}}.
 \tag{8}
$$
末步用 $Bg^{\rm tan}_{uv}$ 的固定 Haar 范数与第 $m+2$ 奇阶开始的原合成尾。近顶截断 $n-m=O(n/\log n)$ 时，此项至多是指数包络，因而在该尺度扣除切向项仍保留指数亏损判据。

在 Bernstein 系数表示中，还有一个可直接从原矩阵构造的接口。令 $q_N^{\rm arc}$ 为测度 $B\,d\nu(s)d\nu(t)$ 的第 $N$ 阶未归一 Bernstein 矩，$M_N^{uv}$ 为原实际 Gram 系数矩阵。把 $\lambda$ 作为系数形式变量，求导时固定 $B$ 和两种 Haar 权重，在实际 $\lambda$ 处取值。因 $\partial_{\lambda_{uv}}A^{uv}_{k,i,j}=A^{\rm e}_{k,i,j}$，同一实际物理右端精确写为
$$
 v_N(1)=(\partial_{\lambda_{uv}}M_N^{uv})q_N^{\rm arc}.
 \tag{9}
$$
原 Gram 正常求解前，减去 $M_N^{uv}$ 作用于 $BR_{uv}$ 的原块 Bernstein 矩，就得到式 (2) 的右端。这里的参数导数承担原系数分组恒等式，使用的 Gram 和物理权重取原值。

这三个接口给出切向项的固定预算、有限余项与真实矩阵构造。原正幂率仍依赖式 (2) 的联合剩余源。

## 复算与冻结输入

用 python -I -B 运行[精确校准](verify_tangent_source.py)。包括 196 个有理圆点与块的几何和分部积分恒等式、220 个实际参数导数系数，以及四块 Haar 积分及预算常数。全阶结论来自式 (1)–(9) 的解析证明。

工作树 HEAD 为 10873f0a03d5cc304d9752a9789146e1469231b8，继承准备提交 be1fcf35bd4236b2c1d756640f62496463edfc7b。

| 冻结输入 | 实测 SHA-256 |
|:--|:--|
| [实际四块、白化和 Haar 权重](../director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [原物理因子分解与 Haar 层界](../director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| [原物理接口独立复核](../distance_to_haar_independent_review_v01.md) | 38e90fed0f4c59be85a7aad1347f46540fb2138ab5f086a3d50224835dd03c81 |
| [原完整 Fock 尾](../cobalt_fock_budget_v01/method_v01.md) | a3fcbd78b0496c200b62110c3c59a236edd06398e21e96dd40456fdadb3cf512 |
| [完整球逆界独立复核](../director_shell_inverse_review_v01.md) | e7b056731c5a9880df429d68c65c15a6822a499ea8f6b63ee2f667a91b2f3436 |
| [逆谱端点判据](../director_distance_spectral_endpoint_v01.md) | 1374d6da5445c4daf74511d10dbaf79caacad49bad594b2f0e92c15f74f45b37 |
| [逆谱端点判据独立复核](../distance_spectral_endpoint_independent_review_v01.md) | 6ba8eb96f0d809d2e3c18bb3b430ec71733c2f867d518bc2176a97d5122db2d1 |
