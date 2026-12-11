# Q1 真实法向源齐次表示 v02（v01 局部勘误）：非作者独立短审

审阅日期：2026-12-11。审阅者：chat_75e57345-6688-119a-d4a3-4e9c8b5dc631，非作者。作者及委派方：chat_35081e20-aaa-4698-8f03-a23df9519883。本稿只对 v01 回执作三处局部勘误，不重审正文、不重跑计算、不改五项裁定与适用域。v01 与被审正文均保持原字节：v01 实测 `763bc1bc6a510d9e9a8820bd62dd627807bcb54419d496ad088b9d4c9fb82498`（12342 字节），正文实测仍为 `15cab2241aae0d035bc1af5a99520ff3953872cabffbe27e90baa9c3700a5e4d`。

**裁定：接受指定冻结版本的五项核对点，未发现硬缺式，无需数学修正。** 本稿只纠正 v01 回执里的三处推导与表述错误（见 §5），这四处均不改变任何一项裁定，也不改变正文任何式子：$b$ 权重与真实白化一致、式 (5) 的三个符号与 $1/j$ 正确、式 (2) 的两轴权重分部导数逐块恒等、秩一替换得到 $\Delta(w)=-4w_{00}w_{11}/\sqrt{55}$ 精确成立、异坐标倍率总不超过 $j/2$ 且偶 $j$ 取等（奇 $j$ 的最大值为 $\sqrt{j^2-1}/2$）、式 (4) 的"先取环境齐次尾再作可见投影"是使其成立的承重次序。**本稿只给环境 Fock 范数下的乘子表示与 $2/\sqrt{55}$ 全阶算子范数上界，不提供全大预算距离率。** 它与[Bernstein 降阶矩构造](bernstein_compressed_moment_lift_v01.md)、[近似矩全预算正幂判据](director_approximate_moment_power_criterion_v01.md)所走的方向互补，两条路线都未闭合实际 Q1 幂率。

## 1. 冻结版本与直接依赖

共享根为 `E:/openresearch/files/ckd-paper/CKD_Research_Handoff_2026-12-11`。下表各项均对实际文件字节重算 SHA-256；正文一项与委派指定值逐字一致。

| 实际输入（相对共享根） | 实测 SHA-256 |
|---|---|
| results/Q1/director_normal_source_homogeneous_v01.md | 15cab2241aae0d035bc1af5a99520ff3953872cabffbe27e90baa9c3700a5e4d |
| results/Q1/director_four_parity_gram_v02.md | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| results/Q1/cobalt_source_tangent_exact_v01/README.md | 1cfb7a4c0d30aaf933e00897c273dc760a5aed07ae85788ab7b4dfa887d67d8c |
| results/Q1/director_distance_to_haar_v01.md | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| results/Q1/bernstein_compressed_moment_lift_v01.md（互补稿） | 5f75ca14b2d630d98a27d07f41c246c8cd8e8314b21efdaa3a5977ec941334a1 |
| results/Q1/normal_source_homogeneous_independent_review_v01.md（本回执前版） | 763bc1bc6a510d9e9a8820bd62dd627807bcb54419d496ad088b9d4c9fb82498 |

正文三行来源表与上表前三行一致，未改写依赖。以下沿用 v01 已做的小算术与一次 $N=256$ 中点求积恒等式核对；本次勘误未新增计算，只重核了倍率表（$j=2,\dots,12$）。

## 2. 五个核对点

| 点 | 位置 | 内容 | 裁定 |
|---|---|---|---|
| 1 | L7、L11 | 真实白化中的 $b$ 权重与原伴随 | 通过 |
| 2 | L67–L72 | 式 (5) 三个符号及式 (1) 的 $1/j$ | 通过 |
| 3 | L74–L84 | 式 (2) 两轴权重分部导数 | 通过（逐块恒等） |
| 4 | L89–L94 | 物理秩一下 $-4/\sqrt{55}$ 的合法逐层替换 | 通过（常数精确） |
| 5 | L87、L53–L57 | 异坐标 $j/2$ 倍率与式 (4) 先截断再投影 | 通过 |

### 2.1 点一：$b$ 权重与原伴随

本稿取 $b=e^{-5/2-s-2t}$、$s=\cos^2\phi$、$t=\cos^2\psi$，并在 $\mathcal H=L^2(bd\,dm)$ 上把实际伴随写成 $P^*g=\int bg\Phi(w)\,dm$。核对如下。

由 $w_{uv}=\sqrt{\lambda_{uv}}f_u(\phi)f_v(\psi)$、$(\lambda_{uv})=\tfrac12\left(\begin{smallmatrix}11&7\\9&5\end{smallmatrix}\right)$，直接展开
$$
\|w\|^2=\sum_{u,v}\lambda_{uv}f_u^2f_v^2=\tfrac52+s+2t ,
$$
故 $b=e^{-\|w\|^2}$ 精确成立。与[切向稿](cobalt_source_tangent_exact_v01/README.md)的 $b=e^{-4}B$、$B=e^{3/2}e^{-s}e^{-2t}$ 相比，$e^{-4}\cdot e^{3/2}=e^{-5/2}$，两式是同一权重，不是换了归一化。$P^*$ 的形式与[实际因子分解与最小源](director_distance_to_haar_v01.md)的 $P^*f=\int b f\Phi\,dm$、$PP^*=A$ 逐字一致；那里的行归一化 $d$ 与 $d\pi=bd\,dm$ 中的因子相消正是同一约定。因此 $b$ 权重与真实白化、原伴随三方自洽，且 $\|P^*\|\le1$ 的引用处（L87）有据。

### 2.2 点二：式 (5) 的符号与 $1/j$

记 $C=f(\phi)^{\mathsf T}H(\xi)f(\psi)$、$K_j=C^j/j!$。由 $f''=-f$ 得 $C_{\phi\phi}=C_{\psi\psi}=-C$，直接展开 $\partial_\phi^2(C^j)=j(j-1)C^{j-2}C_\phi^2+jC^{j-1}C_{\phi\phi}$，即
$$
\partial_\phi^2K_j=C_\phi^2K_{j-2}-CK_{j-1}.
$$
又 $R_\phi=|Hf(\psi)|^2=C^2+C_\phi^2$，故 $C_\phi^2=R_\phi-C^2$；合并 $C^2K_{j-2}=j(j-1)K_j$ 与 $CK_{j-1}=jK_j$：
$$
\partial_\phi^2K_j=(R_\phi-C^2)K_{j-2}-jK_j=-j^2K_j+R_\phi K_{j-2}.
$$
$\psi$ 方向同理。交错项先展开 $C_\phi C_\psi$：
$$
\partial_\phi\partial_\psi K_j=C_{\phi\psi}K_{j-1}+C_\phi C_\psi K_{j-2},
$$
再用 $CC_{\phi\psi}-C_\phi C_\psi=\Delta$ 与 $CK_{j-2}=(j-1)K_{j-1}$ 消去 $C_\phi C_\psi$，得
$$
\partial_\phi\partial_\psi K_j=jC_{\phi\psi}K_{j-1}-\Delta K_{j-2}.
$$
三个式子（$j\le4$、三组随机有理 $\xi$）经符号代换逐一成立，$CC_{\phi\psi}-C_\phi C_\psi=\Delta$ 也成立。式 (1) 的 $1/j$ 来自 $\partial_w$ 的分量作用：径向在第 $j$ 层给出 $jK_j$，混合方向给出 $C_{\phi\psi}K_{j-1}$，故环境源第 $j$ 层就是 $\lambda^{-1}\int b\,(jYK_j+WC_{\phi\psi}K_{j-1})\,dm$，把径向因子 $j$ 提出便得到式 (1) 第一项的 $1/j$ 与第二项的补偿项（此处不涉及齐次阶的抬升）。

并且式 (1) 的合成本身在一般环境点成立：取 6 组随机 $\xi$、四块、$j=1,\dots,7$，以 $N=256$ 中点求积核
$$
\frac1\lambda\int b\,(jYK_j+WC_{\phi\psi}K_{j-1})\,dm
=\frac1jS_jh_{uv}+\frac1{j\lambda}\int b\Big(\tfrac Y2(R_\phi+R_\psi)+W\Delta\Big)K_{j-2}\,dm
$$
（$S_jh_{uv}=\int b\,h_{uv}K_j\,dm$），奇数层最坏相对误差 $7.4\times10^{-16}$。偶数层 $j=2,4,6$ 两侧同时消没（$|{\cdot}|\lesssim10^{-18}$，而同层典型尺度约 $0.28$），与本稿"偶阶分量为零"及 L85 的理由一致：$\phi\mapsto\phi+\pi$ 使 $f(\phi)\to-f(\phi)$，从而 $C,C_{\phi\psi},Y,W$ 全部反号而 $b,dm$ 不变，偶数 $j$ 下两项各自反号，积分为零。该理由对一般 $H$ 也成立，不只在实际轨道上。

### 2.3 点三：式 (2) 的两轴权重分部导数

密度恒等式
$$
\lambda b\,h_{uv}=-\tfrac12(\partial_\phi^2+\partial_\psi^2)(bY)+\partial_\phi\partial_\psi(bW)
$$
与给出的三项表：对四个 $(u,v)$ 用 $s'f_u'=2(1-u-s)f_u$、$t'f_v'=2(1-v-t)f_v$、$(\log b)_\phi=-s'$、$(\log b)_\psi=-2t'$ 作精确符号验证，
$$
\partial_\phi^2(bY)=bY(-7+4u+12s-4s^2),\quad
\partial_\psi^2(bY)=bY(-13+8v+32t-16t^2),\quad
\partial_\phi\partial_\psi(bW)=bY(3-2u-2s)(5-4v-4t)
$$
逐块全部成立，且 $\lambda bh_{uv}$ 恰等于右端。式 (2) 括号
$$
10-2u-4v-6s-16t+2s^2+8t^2+(3-2u-2s)(5-4v-4t)
$$
是 $-\tfrac12(-7+4u+12s-4s^2)-\tfrac12(-13+8v+32t-16t^2)$ 加交错项，也逐块对上。谐波次数陈述（第一项两角各至五次、二次项各至三次）与 $s^2,t^2$ 的次数一致。

### 2.4 点四：秩一下的 $-4/\sqrt{55}$

$H(\xi)=(\sqrt{\lambda_{ab}}\xi_{ab})$ 是 $2\times2$ 矩阵，故 $\Delta=\det H(\xi)=\sqrt{\lambda_{00}\lambda_{11}}\,\xi_{00}\xi_{11}-\sqrt{\lambda_{01}\lambda_{10}}\,\xi_{01}\xi_{10}$。注意这里 $\Delta$ 不是 $\xi_{00}\xi_{11}-\xi_{01}\xi_{10}$；这一层常被误读，也正是常数正确与否的分界。

实际轨道 $\xi=w(\phi',\psi')$ 上 $D^{-1}\xi=V=f(\phi')\otimes f(\psi')$ 为秩一，$\xi_{ab}=\sqrt{\lambda_{ab}}V_{ab}$，于是
$$
\frac{\xi_{00}\xi_{11}}{\sqrt{\lambda_{00}\lambda_{11}}}=V_{00}V_{11}=V_{01}V_{10}=\frac{\xi_{01}\xi_{10}}{\sqrt{\lambda_{01}\lambda_{10}}},
$$
正是本稿 L91–L92 所写的秩一关系。代入 $\lambda$：$\lambda_{00}\lambda_{11}=55/4$，$\lambda_{01}\lambda_{10}=63/4$，差 $-2$；又 $\sqrt{\lambda_{00}\lambda_{11}}=\sqrt{55}/2$。因此
$$
\Delta(w)=\Big(\lambda_{00}\lambda_{11}-\lambda_{01}\lambda_{10}\Big)V_{00}V_{11}
=-2V_{00}V_{11}=-\frac{2}{\sqrt{55}/2}\,w_{00}w_{11}
=-\frac{4}{\sqrt{55}}w_{00}w_{11}.
$$
符号为负、常数为 $4/\sqrt{55}$，均精确成立：$-2$ 来自 $55/4-63/4$，分母 $\sqrt{55}/2$ 来自同一个 $\sqrt{\lambda_{00}\lambda_{11}}$，故常数并非拟合值而是由四个 $\lambda$ 直接定出（$4/\sqrt{55}\approx0.53936$）。替换的合法性链条也成立：$\Delta+4\xi_{00}\xi_{11}/\sqrt{55}$ 在实际轨道上逐点为零，乘任何 $S_{j-2}(W/\lambda)$ 仍逐点为零；而 $\langle\Phi(w),q\rangle=q(w)$ 的再生性使该多项式与 $\mathcal F$ 正交，故两种乘子的可见投影相同。因此式 (1) 中行列式项求和后的实际投影确实可写成 $\Pi\mathcal C(P^*(W/\lambda))$。

### 2.5 点五：异坐标倍率与式 (4) 的次序

设从第 $j-2$ 层进到第 $j$ 层，总次数 $j$。乘 $\xi_a\xi_b$ 在正交归一单项式 $\xi^\alpha/\sqrt{\alpha!}$ 上的倍率是 $\sqrt{(\alpha_a+1)(\alpha_b+1)}$。$a\ne b$ 时 $\alpha_a+\alpha_b=m:=j-2$，$(x+1)(m-x+1)$ 以 $x$ 接近 $(m-1)/2$ 取最大：
- $j$ 偶（$m$ 偶）：$x=m/2=j/2-1$ 处得 $j^2/4$，倍率恰为 $j/2$；
- $j$ 奇（$m$ 奇）：$x=(m-1)/2$ 或 $(m+1)/2$ 处得 $(j^2-1)/4$，倍率恰为 $\sqrt{j^2-1}/2$。

故倍率总 $\le j/2$，偶 $j$ 取等，奇 $j$ 的最大值为 $\sqrt{j^2-1}/2$（$j=2,\dots,12$ 逐一核过；$j=3$ 时 $\sqrt2\approx1.41421$，$j=5$ 时 $\sqrt6\approx2.44949$）。$a=b$ 时 $\sqrt{(\alpha_a+1)(\alpha_a+2)}\le\sqrt{(j-1)j}<j$。乘 $1/j$ 后得齐次移位有界。即使奇 $j$ 只用 $j/2$，$(4/(j\sqrt{55}))\cdot(j/2)=2/\sqrt{55}$ 仍给出式 (3) 的全阶算子范数 $\|\mathcal C\|\le2/\sqrt{55}$（$\approx0.26968$）；奇 $j$ 的实际界更紧，无常数损失。

式 (4) 的正确性依赖其次序：乘子把源阶 $j-2$ 抬到 $j$，故保留 $j>n$ 等价于保留源阶 $>n-2$；先在环境空间取齐次尾 $F_{>n-2}=(P^*(W/\lambda))_{>n-2}$，再作 $\Pi$，因 $\Pi$ 是压缩，$\|\Pi\mathcal C F_{>n-2}\|\le\|\mathcal C\|\,\|F_{>n-2}\|\le\frac{2}{\sqrt{55}}\|(P^*(W/\lambda))_{>n-2}\|$ 即得式 (4)。反之"先投影再截断"得 $(\Pi\mathcal CF)_{>n}$，一般不等于 $\Pi\mathcal C F_{>n-2}$，本稿 L98 明说先在环境空间取尾，故式 (4) 按所写次序成立，而反次序不在本稿主张范围。这是承重次序，不是记法选择。

## 3. 接受范围

接受范围限于上述五点，以及它们共同支撑的式 (1)–(4) 作为环境 Fock 范数下的有限密度表示与 $2/\sqrt{55}$ 乘子界：原固定立方双频、实际混合度量、真实 $x=1$、原物理读出、四块 $(\lambda_{uv})=\tfrac12\left(\begin{smallmatrix}11&7\\9&5\end{smallmatrix}\right)$、$b=e^{-\|w\|^2}$、$P^*g=\int bg\Phi\,dm$。常数依赖固定四块度量与原预算测度，正文对此的陈述准确。首个硬缺式：在声明范围内无。最小数学修正：无需。

本席未复查四块 Gram、切向分解、物理伴随的上游正确性（采用其同版已审范围），未核 $2/\sqrt{55}$ 之外的任何全大预算量词，也未核查"第一项密度两角各至五次"之外的高阶界细节。

## 4. 与 Bernstein 混合法向系数稿的互补，及不提供距离率

本稿给出的 $\|\mathcal C\|\le2/\sqrt{55}$ 是**环境 Fock 空间**上的正向前推：把实际最小源在切向之外的混合法向部分写成显式密度的合成层加二次乘子，并把行列式部分压缩为一个范数有界的全阶乘子。它没有回答反问题。如本稿 L100 自述："要给全大预算距离率，仍需对这组特定密度给出级数作用后到 $\operatorname{Ran}P^*$ 的预算逼近……环境乘子界本身没有提供这种逆估计。" 这与[近似矩判据](director_approximate_moment_power_criterion_v01.md)的命题一致：正幂距离率等价于在共同无界奇阶上存在试验矩使带权 TV $T_N\le e^{An}$ 且 Gram 误差 $\eta_N\le e^{-\delta n}$；$2/\sqrt{55}$ 只控制乘子的正向范数，既不给 $T_N$ 的增长上界，也不给 $\eta_N$ 的衰减。因此本稿**不提供预算距离率**，也就不改判实际 Q1 幂率。

互补方向正是[Bernstein 降阶矩构造](bernstein_compressed_moment_lift_v01.md)：后者以每块的 $T_N$、$q_N^{uv}$ 和降阶 Bernstein 构造给出条件率 (5)–(6) 与完整尾 (18)，把"预算 → 矩系数"的逆向通道做成可判别的有限量；本稿把"源 → 环境乘子"的正向通道做成显式密度加 $2/\sqrt{55}$ 界。两条路线的缺口不同：Bernstein 侧缺实际 $T_N$ 的全尺度（或共同二倍尺度）有界性，本稿侧缺从环境乘子回到 $\operatorname{Ran}P^*$ 的预算逆估计。二者可并列引用，但都不能单独关闭 Q1；也不宜把 $2/\sqrt{55}$ 当作预算常数引用到距离率命题。

## 5. v02 相对 v01 的勘误清单

| 位置 | v01 原文 | v02 更正 | 是否影响裁定 |
|---|---|---|---|
| 摘要与 §2.5 | 异坐标倍率"取到等号"，上确界 $j/2$ | 倍率总 $\le j/2$；偶 $j$ 取等，奇 $j$ 最大 $\sqrt{j^2-1}/2$ | 否，$2/\sqrt{55}$ 仍成立且无常数损失 |
| §2.2 | $C_\phi^2-C^2=-R_\phi$ | $C_\phi^2=R_\phi-C^2$，再合并 $C^2K_{j-2}$、$CK_{j-1}$ | 否，式 (5) 三式不变 |
| §2.2 | 交错式来自 $\partial_\phi\partial_\psi(C^j)/j!=jC_{\phi\psi}K_{j-1}$ | 先得 $C_{\phi\psi}K_{j-1}+C_\phi C_\psi K_{j-2}$，再用 $CC_{\phi\psi}-C_\phi C_\psi=\Delta$、$CK_{j-2}=(j-1)K_{j-1}$ 化到 $jC_{\phi\psi}K_{j-1}-\Delta K_{j-2}$ | 否，结果即正文所写 |
| §2.2 | 式 (1) 的 $1/j$ 来自"$\partial_w$ 把齐次阶抬高一层" | 径向给 $jK_j$、混合给 $C_{\phi\psi}K_{j-1}$，源第 $j$ 层即 $\lambda^{-1}\int b(jYK_j+WC_{\phi\psi}K_{j-1})dm$ | 否，只改表述 |
| §2.4 | $V=f(\phi')\otimes f(\phi')$ | $V=f(\phi')\otimes f(\psi')$ | 否，取值 $V_{00}V_{11}=V_{01}V_{10}$ 与常数不变 |

上述五处均为回执自身的推导／笔误，正文对应式子（式 (5)、式 (1)、式 (3)–(4)、$-4/\sqrt{55}$）均正确，未发现正文需要修改之处。

## 6. 验证记录与边界

本次仅做正文与依赖的实测哈希复读、v01 字节的留存核验，以及倍率表 $j=2,\dots,12$ 的精确小算术；沿用 v01 已有的有理与符号代换（$j\le7$，三至六组随机 $\xi$）与一次 $N=256$ 中点求积恒等式核对。没有运行语料自带的检查或扫描程序，没有大矩阵、节点或原实验重跑，没有改正文、依赖或其他稿，没有提交、发布或对外发送。唯一新增文件为本 v02 回执，v01 与冻结正文均保持原字节。
