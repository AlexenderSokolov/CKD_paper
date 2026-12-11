# Q1 归一化矩 $L^2$ 端点与 Jacobi 平滑 v01 独立短审

**裁定。接受所绑 v01 的端点等价、反向构造和式 (3)–(6)。** 在真实物理节点 $x=1$，每块在任一无界子列上的同阶 $r_N=q_N$ 若满足 $\sup_N\mathcal L_N(q_N)<\infty$，就足以产生该块的真实 $L^2$ 密度。四块可各用自己的子列，得到原第一物理输出的真正二阶逆谱矩有限。未发现推导内的硬缺式。无条件结论的首缺仍是实际四块各自存在式 (1) 的一致预算及式 (2) 的误差控制；真实矩统一界是其中一个充分的切入点。

审阅席 chat_324b4ac8-8c98-ff8a-ca7f-9a1e007b9f23，未参与正文推导。正文实测 SHA-256 与委派值一致，直接依赖均与冻结表一致。下文公式号指受审正文。

## 1. 同阶检验、真实权重与反向构造

**式 (1)–(2)。** 量词取 $N\ge1$，从任一无界阶子列选 $N\to\infty$。$t^0_{u,N,i}t^0_{v,N,j}$ 为两块真实 Beta 权重下的基积分，均为正。以正文的格点 $z_{ij}=(1-i/N,1-j/N)$，$w^0_{N,ij}=b_{N,ij}t^0_{u,N,i}t^0_{v,N,j}$，故 $\mu_N(\{z_{ij}\})=b_{N,ij}r_{ij}$。将 $\pi^0_{uv}$ 下的两个 Beta 变量作条件独立二项抽样，所得正测度就是 $\pi_N^0$，质量保留 $1/4$。每坐标条件方差 $\le1/(4N)$；以连续测试的一致连续性和 Chebyshev 界取极限，$\pi_N^0\rightharpoonup\pi^0_{uv}$。因此这里保留的是实际未归一 Beta 乘积权重。

若 $\mathcal L_N(r_N)\le C_0$，则 $\|\mu_N\|_{\rm TV}\le C_0/2$，紧方形的连续测试空间可分，可取弱星收敛子列。固定 $k$ 时，升阶行系数除以 $b_N$ 是两个一维落阶乘比的乘积，一致逼近 $B_k(z_{ij})$，均至多一。因此固定层 $E_{N,k}^{\mathsf T}r_N\to\int B_k\,d\mu$，所有层由共同总变差界控制。用核层系数和 $16^{2k+1}/(2k+1)!$ 作支配。式 (2) 直接作用在同阶的 $M_N$，矩阵 Cauchy–Schwarz 界的前因子为 $\sqrt{\mathcal K_N(z,z)}$，一致有界。故 $\mathcal K_\infty\mu=F_\infty$，选择 $r_N=q_N$ 时此误差恒为零，全程没有相邻约束。两个有限测度解之差与其自身积分后得到所有带正系数的矩平方和为零，故消灭多项式，再由稠密性得唯一。

对连续 $f$，格点 Cauchy–Schwarz 与 $\pi_N^0\rightharpoonup\pi^0_{uv}$ 给 $|\mu(f)|\le C_0\|f\|_{L^2(\pi^0_{uv})}$。Hilbert 表示给 $\mu=p\,\pi^0_{uv}$，$p\in L^2(\pi^0_{uv})$，且 $\|p\|_2\le C_0$。这里的密度是相对实际弱极限权重而言。两种测度允许分别相对于正格点权重带符号。

**反向构造。** 若实际方程有这样的 $p$，沿每个 $N\ge1$ 取 $r_N=\int B_Np\,d\pi^0_{uv}$。相除的格点值是条件平均；以同一个二项联合分布用 Jensen，得到 $\mathcal L_N(r_N)\le\|p\|_2$。取 $c_N$ 为 $\mathcal K_N\mu-F_N$ 的 Bernstein 系数。其双次数在 $(N,N)$ 内，且 $c_N=M_N(r_N-q_N)$。真实 $x=1$ 的偶源项首个遗漏阶为 $n+1$，奇 Gram 项为 $n+2$。两尾按实际正系数和取界，给一致范数 $e^{O(n)}/(n+1)!$。从 Jacobi 正交归一基升阶到 Bernstein 后，每个基向量的 Bernstein 系数 $\ell^1$ 范数 $\le2\cdot16^N$。再对 $(N+1)^2$ 个正交系数用 Cauchy–Schwarz，得到 $\|c_N\|_2\le2(N+1)16^N\|\mathcal K_N\mu-F_N\|_2$。这是系数换算，和既有回执的矩换算使用同一个升阶矩阵及其转置。最高层下界 $\lambda_{\min}(M_N)\ge(5/2)^n/n!$ 给
$$
 \|r_N-q_N\|_{M_N}=\|M_N^{-1/2}c_N\|_2
 \le e^{O(n)}\frac{\sqrt{n!}}{(n+1)!}\le \frac{e^{O(n)}}{\sqrt{n!}} .
$$
若采用相邻阶误差版本，只须将同阶评价改为 $N-1$，升阶可复合故固定层极限相同，反向误差也沿已审旧阶构造。真实 $q_N$ 的直接有界性是同阶检验的充分条件；反向构造给出的是带小误差的 $r_N$。

## 2. 四块与实际二阶逆矩

记 $\mathsf K$ 为真实指数核在 Haar 概率上的积分算子，$d$ 为真实行分母，$b$ 为物理权重。$x=1$ 的共同右端组合为 $Y\,\mathsf K B=e^4dY$，其中 $B=e^4b$；四块在各自真实 $L^2$ 权重下等距。四个密度都存在时，按余弦的两块差、正弦的两块和以及 $y_1=\cos(\theta_1+\alpha_1)$ 的真正系数组合，得到 $h\in L^2(m)$，满足 $\mathsf K h=e^4dy_1$。紧致性给 $b,d$ 有界且严格正，所以 $g=e^{-4}h/b\in L^2(bd\,dm)$，且实际 $Ag=y_1$。反过来，取 $h=e^4 b g$，投影到实际四块。$\mathsf K$ 保持奇支和两反射，故各投影解相应块方程。$\cos\alpha_1$、$\sin\alpha_1$ 均非零，因为 $\alpha_1/(2\pi)=\sqrt[3]{2}-1$ 无理，四个物理系数可逐一除去。

真实因子分解 $A=PP^*$ 上，$y_1=P\bar U_1\perp\ker A$。谱定理故给 $Ag=y_1$ 有真实加权 $L^2$ 解等价于 $\int_{(0,1]}\lambda^{-2}\,d\mu_{y_1}(\lambda)<\infty$。各块只须分别产生其唯一密度，组装时没有共同子列的要求。这里得到的是实际二阶端点的等价判据；首缺为四块在实际 $x=1$ 上的无界子列统一 $\mathcal L_N$ 界及趋零同阶 Gram 误差，或直接取 $q_N$ 证明该平方范数界。

## 3. 精确 Jacobi 乘子、移位与角点

**式 (3)。** 实际归一概率 $2\nu_u$ 的参数为 $(\alpha,\beta)=(3/2-u,1/2+u)$。记 $J=N-I$，则 $J\mid S=s\sim{\rm Bin}(N,s)$，$S\mid I=i\sim{\rm Beta}(\alpha+N-i,\beta+i)$。$\mathsf B_N$ 的伴随按 $S$ 取二项平均。对 $s^k$，Beta 后验平均的分子 $(\alpha+J)^{\overline k}$ 是 $J$ 的首一 $k$ 次多项式；按下降阶乘基展开，二项平均给最高系数 $N^{\underline k}$，分母为 $(N+\alpha+\beta)^{\overline k}$。自伴复合算子保持每个次数空间，故相邻次数空间的正交差是其特征方向。$k>N$ 时与所有 $B_{N,i}$ 正交，乘子为零。两坐标张量的**平方**奇异乘子为 $\lambda_{N,k}\lambda_{N,\ell}$，同时缩放输入及格点权重至质量 $1/4$ 不改变乘子。

**式 (4)–(5)。** 设 $A=\alpha+N-i$、$B=\beta+i$，记 $\rho_{a,b}$ 为归一 Beta 密度。对 $0\le i<N$，
$$
 \frac{d}{ds}\rho_{A,B+1}(s)
 =(A+B)\big(\rho_{A-1,B+1}(s)-\rho_{A,B}(s)\big).
$$
这是两个 Beta 归一常数之比给出的等式。$A>1$、$B>0$ 使边项消失，乘 $p$ 积分得到 $(N+2)\Delta_i\mathsf B_N p=-\mathsf B_{N-1}^{\alpha+1,\beta+1}(p')(i)$。Jacobi 的自伴微分算子在 $Q_k$ 上的特征值为 $k(k+\alpha+\beta-1)$，故用原概率密度乘 $s(1-s)$ 的能量积分，再按移位概率的归一系数换算，得到
$$
 \|Q'_k\|_{\alpha+1,\beta+1}^2
 =\frac{(\alpha+\beta)(\alpha+\beta+1)}{\alpha\beta}\,k(k+\alpha+\beta-1)
 =8k(k+1).
$$
同一积分对低阶多项式分部，说明导数在移位权下确在 $k-1$ 阶 Jacobi 方向。移位先验的参数和为 $4$，样本数为 $N-1$，所以
$\lambda_{N-1,k-1}^{(+)}=(N-1)^{\underline{k-1}}/(N+3)^{\overline{k-1}}
=\frac{N+2}{N}\lambda_{N,k}$。因此式 (5) 的 $8$ 和 $(N+2)/N$ 都成立。二维单、双差分的平方乘子按各轴的原权或移位权张量化；$k=0$ 方向差分为零。

**式 (6)。** 实际 $\alpha+\beta=2$。$\log[(N-j)/(N+2+j)]\le-(2+2j)/(N+2+j)$，对 $0\le j<k\le N$ 求和给 $\log\lambda_{N,k}\le-k(k+1)/(2N+1)$。$\max(k,\ell)\ge m$ 的模取平方根后统一给 $\exp[-m(m+1)/(4N+2)]$。实际一维 Beta–二项概率为
$$
 W_N(i)=\frac{1}{N+1}
 \frac{(\alpha)^{\overline{N-i}}}{(N-i)!}\frac{(\beta)^{\overline i}}{i!}.
$$
若 $(\alpha,\beta)=(3/2,1/2)$，相邻比 $(N-i)/(N-i+1/2)\cdot(i+1/2)/(i+1)<1$，最小格点在 $i=N$；另一块在 $i=0$。共同的最小值是 $\binom{2N}{N}/[4^N(N+1)]\asymp(N+1)^{-3/2}$。二维最小角点为两轴的乘积，实际未归一化权重再乘 $1/4$。故用实际格点平方范数控制单点至多付 $C(N+1)^{3/2}$。与平方奇异乘子合并得到式 (6) 的指数和前因子。该平滑界仍需真实响应自身的 Jacobi 模预算，单独不能提供端点统一界。

## 4. 两份原日志及证据范围

- **同阶物理密度日志。** 匹配阶为 $n=7,15,31,47$，四块、$x=1,1/2$，共 32 个独立记录。实读 $x=1$ 的 16 行中，$n=7$ 的块 $11$ 与 $n=47$ 的块 $01,11$ 各有负值见证。第 47 阶块 $11$ 的最小值上界为 $-1.8327801654237$，该阶四块的最大块 $L^2$ 上界为 $1.8855427904069$。这些量属于该匹配阶的密度。<run id="d211ba1c-c3e5-4859-9419-96e38304b8e0" />
- **归一化旧矩日志。** 日志以目标回接阶 $n=7,15,31,47,63$ 标行，四块、两个节点共 40 行。所测归一化阵列是相邻回接用的旧矩，其旧奇阶为 $n-2$。在 $x=1$ 的 20 行中，旧矩最小值下界与直接 Haar 回接下界均为正。位置加权的局部充分下界有 19 行为正，缺一行为目标 $n=7$、块 $11$。它与同阶密度符号属于不同对象。<run id="f8e97859-08e4-4d6b-90b8-bfa2eae5cc1e" />

原日志用独立 JSON 结果行核对范围和数值，未重复计入镜像记录，也未执行认证程序。有限密度和旧矩证据均不提供无界子列上的式 (1) 一致界。

## 5. 实测 SHA-256

表内路径相对本回执。原日志附可定位的实际结果行。

| 输入 | 实测 SHA-256 | 使用范围 |
| --- | --- | --- |
| [director_normalized_moment_l2_endpoint_v01.md](director_normalized_moment_l2_endpoint_v01.md) | `3a1f7ad3aecc03a344316a744cd02fa25448314c82f8c7e48757839ec9244e27` | 本次受审正文 |
| [director_four_parity_gram_v02.md](director_four_parity_gram_v02.md) | `a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a` | 实际四块与块权重 |
| [jacobi_uniform_source_independent_review_v01.md](jacobi_uniform_source_independent_review_v01.md) | `fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e` | Jacobi 基及实际坐标反演 |
| [director_weak_moment_measure_v01.md](director_weak_moment_measure_v01.md) | `46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8` | 升阶弱极限、反向截断与系数界 |
| [weak_moment_measure_independent_review_v01.md](weak_moment_measure_independent_review_v01.md) | `ceefc4a287022e69d0f53231c42d18645864d8994d35c60606e7c0a89662378c` | 极限测度已审范围 |
| [director_distance_to_haar_v01.md](director_distance_to_haar_v01.md) | `28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460` | 实际 $A=PP^*$ 与最小源 |
| [cobalt_jacobi_negative_corner_v01/README.md](cobalt_jacobi_negative_corner_v01/README.md) | `4aa2fad02cb0802d06d6da0855ddd4f77c58015ae14fcd76cea64d19231ba8a7` | 同阶物理密度的证书口径 |
| [cobalt_local_haar_difference_v01/README.md](cobalt_local_haar_difference_v01/README.md) | `cd3a4d2a5308e90ab69fdd5d302448fc1c9f898a27872fc62493d62495c5182b` | 目标阶与旧阶的证书口径 |
| 同阶物理密度原日志（d211ba1c-c3e5-4859-9419-96e38304b8e0） | `66ec8da4a983a07b3cc33a2a1fd571c9c104196ba5322181cce8a4a9daffe5b7` | 结果行 78–609，汇总行 611 |
| 归一化旧矩原日志（f8e97859-08e4-4d6b-90b8-bfa2eae5cc1e） | `eff53b3eed012fc147c206ab51390a0d9ba5118cbd9f36fc980adaba10be0144` | 结果行 99–1098，汇总行 1100 |

