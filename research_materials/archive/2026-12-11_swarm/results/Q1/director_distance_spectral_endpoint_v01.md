# Q1 距离率的双向谱判据与实际二阶端点

沿用固定立方双频真实系统、实际混合核、原物理读出 $y=y_1$ 及测度 $d\pi=bd\,dm$。记 $\mathcal H=L^2(\pi)$，$\mathcal F$ 为实际闭特征空间。采用[已审的实际因子分解](director_distance_to_haar_v01.md)，有 $A=PP^*$、$0\le A\le I$、$y=P\bar U_1$。令
$$
 d(R)=\inf_{\|g\|_{\mathcal H}\le R}\|\bar U_1-P^*g\|_{\mathcal F},\qquad
 \nu(S)=\|\mathbf 1_S(A)y\|_{\mathcal H}^2,\qquad
 F(t)=\nu((0,t]),\qquad
 J(t)=\left(\int_{[t,1]}\lambda^{-2}\,d\nu(\lambda)\right)^{1/2}.
$$
这里 $S$ 是任一谱集合。截断逆预算 $J(t)$ 及下文所有逼近元始终使用同一个真实读出和原权重。

## 1. 预算与残差的精确谱表示

$A$ 无零谱原子。事实上实际 $w$ 的线性组合给两对相平面正弦、余弦，故实际多项式评价包括所有三角多项式。若 $P^*g=0$，则 $bg$ 与这些多项式正交，故 $g=0$。$P$ 在 $\mathcal F$ 上也单射，由实际评价的连续性和闭特征空间的定义得出。因而极分解写成 $P=A^{1/2}V$，其中 $V:\mathcal F\to\mathcal H$ 是酉算子。于是
$$
 V\bar U_1=A^{-1/2}y,\qquad
 d(R)=\inf_{\|g\|\le R}\|A^{-1/2}y-A^{1/2}g\|.
 \tag{1}
$$
特别地，$\int\lambda^{-1}d\nu=\|\bar U_1\|^2<\infty$。

设 $R_{\rm ex}=(\int_{(0,1]}\lambda^{-2}d\nu)^{1/2}$，允许 $R_{\rm ex}=+\infty$。若 $0<R<R_{\rm ex}$，存在唯一 $\tau>0$，使
$$
 R^2=\int_{(0,1]}\frac{d\nu(\lambda)}{(\lambda+\tau)^2},\qquad
 d(R)^2=\int_{(0,1]}\frac{\tau^2}{\lambda(\lambda+\tau)^2}\,d\nu(\lambda).
 \tag{2}
$$
第一式的右侧连续严格递减，$\tau\downarrow0$ 时增至 $R_{\rm ex}^2$，$\tau\to\infty$ 时趋于零。取 $g_\tau=(A+\tau I)^{-1}y$。它最小化式 (1) 的平方加上 $\tau\|g\|^2$。由于 $\|g_\tau\|=R$，对 $\|g\|\le R$ 比较两个目标值，得到 $g_\tau$ 最小化原约束问题；代入即给第二式。若 $R_{\rm ex}<\infty$，$g=A^{-1}y$ 预算为 $R_{\rm ex}$ 并使误差为零。反过来，若某个有限 $R$ 上的下确界为零，由闭球弱紧及范数的弱下半连续性取到最小点，得 $Ag=y$。因此 $R_{\rm ex}$ 正是最小精确预算。

两个直接的截断界将用于后文。令 $g_t=\mathbf1_{[t,1]}(A)A^{-1}y$，则
$$
 \|g_t\|=J(t),\qquad
 \|\bar U_1-P^*g_t\|^2=\int_{(0,t)}\lambda^{-1}\,d\nu(\lambda).
 \tag{3}
$$
另一方面，对每个预算 $R$，把 $A^{-1}y$ 分成 $g$ 和实际 Fock 残差经 $A^{-1/2}V$ 的像，再投影到 $[t,1]$，得
$$
 J(t)\le R+t^{-1/2}d(R).
 \tag{4}
$$
这一操作仅作用于截断频带上的有界逆。

## 2. 正幂率的双向等价

固定 $1/2<s<1$，置 $\gamma=(s-1/2)/(1-s)$。以下三个估计等价，常数及阈值允许依赖固定系统、$s$ 和起始估计的常数：
$$
 d(R)=O(R^{-\gamma}),\qquad
 F(t)=O(t^{2s}),\qquad
 \|(I-A)^j y\|_{\mathcal H}=O(j^{-s}).
 \tag{5}
$$
三个量词依次为全部充分大实预算、全部充分小正 $t$、全部充分大整数 $j$。

从距离率出发，分解 $y=P(\bar U_1-P^*g)+Ag$ 并投影到 $(0,t]$，得到
$$
 F(t)^{1/2}\le \sqrt t\,d(R)+tR.
$$
取 $R=t^{-(1-s)}$，两项同为 $O(t^s)$。

若 $F(t)\le C t^{2s}$，把 $[t,1]$ 分成比值为 $2$ 的谱带，把 $(0,t)$ 反向分带。在前者每一带，$\lambda^{-2}$ 用其左端控制，在后者将指数改为 $-1$。以 $F$ 在各右端的界控制带质量，两个级数分别给
$$
 J(t)^2\le C_1t^{2s-2},\qquad
 \int_{(0,t)}\lambda^{-1}\,d\nu\le C_2t^{2s-1};
$$
对应的公比分别为 $2^{-(2-2s)}$ 与 $2^{-(2s-1)}$。给大预算 $R$ 取 $t=(\sqrt{C_1}/R)^{1/(1-s)}$，式 (3) 即给距离率。

若 $F(t)\le Ct^{2s}$，在谱定理中用 $(1-\lambda)^{2j}\le e^{-2j\lambda}$，按 $(k/j,(k+1)/j]$ 分带，得平方范数至多 $Cj^{-2s}\sum_{k\ge0}e^{-2k}(k+1)^{2s}$。反过来对小 $t$ 取 $j=\lfloor1/t\rfloor$，在 $(0,t]$ 上 $(1-\lambda)^{2j}\ge e^{-4}$，Haar 层估计给出 $F(t)\le C't^{2s}$。

记 $\sigma=\sup\{s\ge0:\int\lambda^{-2s}\,d\nu<\infty\}$，$\Gamma=\sup(\{0\}\cup\{\gamma>0:d(R)=O(R^{-\gamma})\})$。由强逆矩控制同阶的 $F$，而 $F(t)=O(t^{2s})$ 给所有严格更低阶的逆矩有限，(5) 推出
$$
 \sigma=1-\frac{1}{2(1+\Gamma)} .
 \tag{6}
$$
这里 $\Gamma=+\infty$ 解释为 $\sigma=1$，并采用[已审范围](spectral_window_acceptance_record_v01.json)的 $1/2\le\sigma\le1$。二阶逆矩是否有限仍由 $R_{\rm ex}$ 判定。结合原真实半窗的指数定理，(6) 也给第一坐标及真实双输出半窗最大值下极限指数的同一表达。

## 3. 指数 1 的截断逆预算与四块端点

对每个固定 $a>0$，以下条件等价：
$$
 J(t)=O\big((\log(e/t))^a\big),
 \qquad
 d(R)\le C\exp[-cR^{1/a}]\quad\text{对全部充分大 }R.
 \tag{7}
$$
从右到左，在式 (4) 取 $R=(\log(e/t)/c)^a$。从左到右，在 $(t2^{-k-1},t2^{-k}]$ 上利用对应的 $J$ 界：
$$
 \int_{(0,t)}\lambda^{-1}\,d\nu
 \le \sum_{k\ge0}t2^{-k}J(t2^{-k-1})^2
 \le C't(\log(e/t))^{2a}.
$$
给大预算选 $\log(e/t)=(R/C_J)^{1/a}$，其中 $C_J$ 为预算包络常数。式 (3) 给残差至多 $C''\sqrt t(\log(e/t))^a$，吸收多项式因子即得所述指数。

根据[实际四个反射块](director_four_parity_gram_v02.md)与[已审的极限矩测度方程](director_weak_moment_measure_v01.md)，二阶逆矩有限又等价于下述实际密度条件。四个方形块的方程 $\mathcal K_\infty\mu_{uv}=F_\infty$ 都有解，且每个唯一解均满足
$$
 d\mu_{uv}=p_{uv}\,d(\nu_u\otimes\nu_v),\qquad
 p_{uv}\in L^2(\nu_u\otimes\nu_v).
 \tag{8}
$$
证明如下。若 $Ag=y$，取 $h=e^4 b g\in L^2(m)$。核积分方程为 $K h=e^4d\,y$，其中这里的 $K h$ 表示以 Haar 概率积分。真 $B=e^4b$ 在共同反相下为偶，故核的奇次层作用于 $B$ 为零，$e^4d$ 正是实际偶次核作用于 $B$ 的公用右端。投影到物理反射分量，并用 $W_{uv}$ 的等距写出 $h$ 的四块。其物理读出系数为 $\cos\alpha_1,-\cos\alpha_1,-\sin\alpha_1,-\sin\alpha_1$，分别对应 $00,11,10,01$，都非零。各块除去相应系数，所得 $p_{uv}$ 满足该块方程。方程等式先在原权重下几乎处处成立，由连续性及方形内域的全支撑延至整个方形。若有式 (8)，将四个密度按原反射和相位系数合成 $h$，令 $g=e^{-4}h/b$，即得 $Ag=y$。紧致性给 $b,d$ 有正上下界，所以两方向的物理范数换算均成立。由式 (2) 前后所述的精确预算判据，式 (8) 等价于 $R_{\rm ex}<\infty$。

## 4. 已审有限证书与真实半窗推论

[第 47 阶原物理证书](cobalt_quartz_attenuation_47_review_v01/README.md)给 $d(0.741)\le5.72\times10^{-15}$。式 (4) 对每个 $0<t\le1$ 给同一个实际截断预算界
$$
 J(t)\le0.741+5.72\times10^{-15}/\sqrt t.
$$
特别地，对全部 $10^{-24}\le t\le1$，$J(t)\le0.74672$。它控制固定的谱截断区间，端点归属需控制 $t\downarrow0$ 时的共同预算。

若实际四块的有限测度都存在，则[极限测度结论](director_weak_moment_measure_v01.md)给 $d(R)\le e^{-cR^{1/3}\log R}$。此时 $\Gamma=+\infty$，所以实际 $\sigma=1$。并且可取 $R_j=C_0(\log j/\log\log j)^3$，其中 $C_0$ 固定且足够大，使 $d(R_j)\le j^{-1/2}$。代入[已审两项 Haar 界](director_distance_to_haar_v01.md)式 (3)，得到
$$
 \|(I-A)^j y\|_{\mathcal H}\le Cj^{-1}(\log j/\log\log j)^3
$$
对全部充分大整数 $j$ 成立。沿用[真实半窗回接](director_distance_to_physical_window_v01.md)的两个输出比较、点值换范数因子 $\log j/\log\log j$ 和逐槽余项。对任一固定 $c_*>0$，保持原 $L(t)=\max(1,\lfloor c_*\log t\rfloor)$、过往 $t-1$ 个标签、每前缀零初始化的 matched-row，在原半窗上得到
$$
 \max_{\lceil T/2\rceil\le t\le T}\|r_t^{(L(t))}\|_2
 \le C_{c_*}\frac{1}{\log T}
       \left(\frac{\log\log T}{\log\log\log T}\right)^4 .
 \tag{9}
$$
其中有限前缀比较余项 $O_{c_*}((\log T)^2/\sqrt T)$ 被右侧吸收。式 (9) 的前提仍是四块实际的测度存在性。若要判定精确二阶逆矩，需继续核实式 (8) 的密度条件。

| 冻结依赖 | SHA-256 |
|---|---|
| [实际因子分解与两项谱界](director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| [实际四块与原读出](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [实际极限测度证明](director_weak_moment_measure_v01.md) | 46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8 |
| [极限测度非作者回执](weak_moment_measure_independent_review_v01.md) | ceefc4a287022e69d0f53231c42d18645864d8994d35c60606e7c0a89662378c |
| [原谱阶与真实窗口验收记录](spectral_window_acceptance_record_v01.json) | c971bff4af8c30402ce3e8c5f4dea6df9042f1d45ad84dbac3144839c73bb1b2 |
| [真实半窗推论的物理接口](director_distance_to_physical_window_v01.md) | 0d75e7d8b779b1d131754042432b809498fa839231f574acd4d3f2ca99fa4c43 |
| [真实半窗物理接口非作者回执](distance_to_physical_window_independent_review_v01.md) | 0b1e9ef8eba58c95c1e48d3b6d2b5e5cd2b6ed64528b0e1ec3adfbc55d751346 |
| [第 47 阶固定预算证书](cobalt_quartz_attenuation_47_review_v01/README.md) | 78c4ce057c3eb1958f5859b2dae06d804f460c0e47560938b467661e1e339a45 |

作者推导完成，待同版非作者复核。
