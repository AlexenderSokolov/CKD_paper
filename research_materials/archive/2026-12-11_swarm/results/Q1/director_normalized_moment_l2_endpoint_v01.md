# Q1 实际归一化 Bernstein 矩的平方范数与 Jacobi 衰减

固定原立方双频、实际混合核、四个实际反射块及物理节点 $x=1$。采用[实际四块](director_four_parity_gram_v02.md)的未归一权重 $\pi^0_{uv}=\nu_u\otimes\nu_v$，质量为 $1/4$。用 $B_{N,i}(s)=s^{N-i}(1-s)^i$，记 $t^0_{u,N,i}=\int B_{N,i}\,d\nu_u$。定义格点权重及归一化平方范数
$$
 w^0_{N,ij}=\binom Ni\binom Nj t^0_{u,N,i}t^0_{v,N,j},\qquad
 \mathcal L_N(r)^2=\sum_{i,j}w^0_{N,ij}
       \left|\frac{r_{ij}}{t^0_{u,N,i}t^0_{v,N,j}}\right|^2 .
 \tag{1}
$$
记 $M_N,q_N$ 为原实际 Gram 系数矩阵及真实有限解的矩向量，$n=2N+1$。

## 1. 实际二阶端点的格点检验

下列两项在每个实际块等价：

1. 存在无界阶子列和实向量 $r_N$，使 $\sup_N\mathcal L_N(r_N)<\infty$，且
   $$
     \|r_N-q_N\|_{M_N}\longrightarrow0,\qquad
     \|z\|_{M_N}^2=z^{\mathsf T}M_Nz .
     \tag{2}
   $$
2. 块的真实全阶方程 $\mathcal K_\infty\mu=F_\infty$ 有解，且其唯一解为 $d\mu=p\,d\pi^0_{uv}$，其中 $p\in L^2(\pi^0_{uv})$。

从第 2 项可以沿全部 $N\ge1$ 取 $\mathcal L_N(r_N)\le\|p\|_{L^2(\pi^0_{uv})}$，且式 (2) 左侧至多为 $e^{Cn}/\sqrt{n!}$。因此四块满足第 1 项时，原第一物理输出的二阶逆谱矩有限。特别地，直接对真实矩 $q_N$ 在某个无界子列验证 $\sup_N\mathcal L_N(q_N)<\infty$ 即为充分条件，误差项在此取零。四块可使用各自的子列。当前有限矩计算仍缺少这个统一界。

### 证明

把 $v_{N,ij}=r_{ij}/(t^0_{u,N,i}t^0_{v,N,j})$，定义两种格点测度
$$
 \pi_N^0=\sum_{i,j}w^0_{N,ij}\delta_{(1-i/N,\,1-j/N)},\qquad
 \mu_N=v_N\pi_N^0.
$$
$\pi_N^0$ 是原权重 $\pi^0_{uv}$ 经两次独立二项抽样产生的格点测度。条件于 $(s,t)$，格点两坐标的均值为 $(s,t)$，方差均不超过 $1/(4N)$。由一致连续性和 Chebyshev 不等式，连续测试函数的条件平均一致趋于自身。因此 $\pi_N^0$ 弱收敛到 $\pi^0_{uv}$。

由 (1) 与 Cauchy–Schwarz，$\|\mu_N\|_{\rm TV}\le \frac12\mathcal L_N(r_N)$。取一弱收敛子列，极限记为 $\mu$。沿用[已审极限矩测度证明](director_weak_moment_measure_v01.md)的升阶恒等式，对每个固定 $k$，$E_{N,k}^{\mathsf T}r_N$ 趋于 $\int B_k\,d\mu$，其中 $B_k$ 为全部双变量 Bernstein 基的列向量。各分量被共同 TV 常数控制。此处直接使用同阶的
$$
 \left|B_N(z)^{\mathsf T}M_Nr_N-F_N(z)\right|
 \le\sqrt{\mathcal K_N(z,z)}\,\|r_N-q_N\|_{M_N}.
$$
再把首项按 Gram 层展开，以每层的对角系数和 $16^{2k+1}/(2k+1)!$ 提供一致可和支配。极限得到 $\mathcal K_\infty\mu=F_\infty$，其解由正系数与多项式稠密性唯一。

对任一连续测试函数 $f$，格点 Cauchy–Schwarz 给
$$
 \left|\int f\,d\mu\right|
 \le \limsup_N \mathcal L_N(r_N)\left(\int|f|^2\,d\pi_N^0\right)^{1/2}
 \le C\|f\|_{L^2(\pi^0_{uv})}.
$$
连续函数稠密，Hilbert 表示定理给 $p\in L^2(\pi^0_{uv})$。它和 $\mu$ 在连续测试上相等，故 $d\mu=p\,d\pi^0_{uv}$。

反方向取 $r_{ij}=\int p B_{N,i}B_{N,j}\,d\pi^0_{uv}$。相除后的格点值是对 $p$ 的条件平均，Jensen 给 $\mathcal L_N(r_N)\le\|p\|_{L^2(\pi^0_{uv})}$。由全阶方程，
$$
 B_N^{\mathsf T}M_N(r_N-q_N)=\mathcal K_N\mu-F_N
                =(F_\infty-F_N)-(\mathcal K_\infty-\mathcal K_N)\mu .
$$
最早遗漏的偶次右端为 $n+1$，奇 Gram 层为 $n+2$。实际系数和给一致范数上界 $e^{Cn}/(n+1)!$。[已审 Bernstein 系数界](jacobi_uniform_source_independent_review_v01.md)把双次数至多 $N$ 的多项式换成 Bernstein 系数，至多乘 $2(N+1)16^N$。最高实际对角层给 $\lambda_{\min}(M_N)\ge (5/2)^n/n!$。因此该系数误差乘 $M_N^{-1/2}$ 后至多为 $e^{Cn}/\sqrt{n!}$，即式 (2)。若式 (2) 改为相邻阶误差 $\|E_{N,N-1}^{\mathsf T}r_N-q_{N-1}\|_{M_{N-1}}\to0$，命题仍成立：用第 $N-1$ 阶评价代替第 $N$ 阶，固定层的极限相同，反向构造的相邻阶误差由已审极限测度证明给出。四块密度按原物理相位系数合成 $h\in L^2(m)$，取 $g=e^{-4}h/b$，即有 $Ag=y_1$。反之，实际 $Ag=y_1$ 给同样的四块密度，因四个实际物理系数都非零。结合已审谱分解，精确二阶逆矩有限等价于存在这样的 $g$。

## 2. 归一化矩和差分的精确 Jacobi 衰减

先用一维 Beta **概率** $\mu_{\alpha,\beta}$ 写证明。实际一维的 $2\nu_u$ 对应 $\alpha=3/2-u,\ \beta=1/2+u$。设 $S$ 服从该 Beta 概率，给定 $S=s$ 时令 $I$ 服从参数 $N,1-s$ 的二项分布。记 $\mathsf B_N p(i)=\mathbb E[p(S)\mid I=i]$，格点分布权重记为 $W_N$。后验为 $\mathrm{Beta}(\alpha+N-i,\beta+i)$。在归一 Jacobi 基 $Q_k$ 上，
$$
 \mathsf B_N^*\mathsf B_N Q_k=\lambda_{N,k}Q_k,\qquad
 \lambda_{N,k}=
 \frac{N(N-1)\cdots(N-k+1)}
      {(N+\alpha+\beta)(N+\alpha+\beta+1)\cdots(N+\alpha+\beta+k-1)}
 \quad(0\le k\le N).
 \tag{3}
$$
空积为 $1$，$k>N$ 时特征值为零。

的确，$\mathsf B_N^*$ 是给定 $S$ 的二项条件平均，所以复合算子自伴。对单项 $s^k$，首先作 Beta 后验平均，结果是
$(\alpha+N-i)^{\overline{k}}/(N+\alpha+\beta)^{\overline{k}}$，其中横线表示上升阶乘。再根据 $S=s$ 平均，利用二项的下降阶乘矩，得到次数至多 $k$ 的多项式，最高系数就是 (3)。所以复合算子保持每个次数空间，自伴性使其中每个一维 Jacobi 增量成为特征空间。对 $k>N$，直接以 $B_{N,i}$ 与 $Q_k$ 的正交性得零。张量两坐标，原四块的归一化矩算子平方奇异值恰为 $\lambda_{N,k}\lambda_{N,\ell}$，两坐标的实际 $\alpha+\beta$ 都是 $2$。

相邻差分也有同一指数衰减。用 $p$ 的次数至多 $N$ 的多项式分量，令 $\Delta_i f=f(i+1)-f(i)$。由后验 Beta 分部积分，
$$
 (N+2)\Delta_i\mathsf B_N^{\alpha,\beta}p
             =-\mathsf B_{N-1}^{\alpha+1,\beta+1}(p')(i).
 \tag{4}
$$
分部积分的边项为零，因为 $0\le i<N$ 时 $A=\alpha+N-i>1$、$B=\beta+i>0$，而待微分密度与 $s^{A-1}(1-s)^B$ 成正比。导数把 $Q_k$ 送到移位权重的第 $k-1$ 阶 Jacobi 方向。归一概率下，
$$
 \|Q'_k\|_{\alpha+1,\beta+1}^2
       =\frac{(\alpha+\beta)(\alpha+\beta+1)}{\alpha\beta}
                        k(k+\alpha+\beta-1).
$$
这可对自伴多项式算子 $-\frac1w\frac{d}{ds}(s(1-s)w\,\frac d{ds})$ 分部积分得到，其中 $w$ 是原 Beta 密度。它保持次数，次数 $k$ 的最高系数为 $k(k+\alpha+\beta-1)$；分部积分还给导数对移位低阶多项式的正交性。实际四块的导数系数因而为 $8k(k+1)$。再用移位权重的
$\lambda_{N-1,k-1}^{(+)}=\frac{N+2}{N}\lambda_{N,k}$，得到在移位格点权重 $W_{N-1}^{(+)}$ 下的精确平方增益
$$
 \|(N+2)\Delta\mathsf B_N Q_k\|^2_{W_{N-1}^{(+)}}
       =8k(k+1)\frac{N+2}{N}\lambda_{N,k},\qquad 1\le k\le N .
 \tag{5}
$$
常数方向的差分为零。单向差分与混合差分的二维平方增益分别是 (5) 与 (3)、以及两份 (5) 的乘积。每个差分坐标使用自己的移位格点权重。

具体地，若 $p_{\ge m}$ 仅含 $\max(k,\ell)\ge m$ 的 Jacobi 模，$1\le m\le N$，其原四块归一化矩满足
$$
 \|\mathsf B_N^{(2)}p_{\ge m}\|_{\ell^\infty}
 \le C(N+1)^{3/2}\exp\!\left[-\frac{m(m+1)}{4N+2}\right]
      \|p_{\ge m}\|_{L^2(\pi^0_{uv})}.
 \tag{6}
$$
实际 $\log\lambda_{N,k}\le-k(k+1)/(2N+1)$，由逐项比较 $\log\frac{N-j}{N+2+j}\le-(2+2j)/(N+2+j)$ 后求和得到。一维 Beta–二项权重
$$
 W_N(i)=\frac1{N+1}\frac{(\alpha)^{\overline{N-i}}}{(N-i)!}
                       \frac{(\beta)^{\overline i}}{i!}
 \gtrsim(N+1)^{-3/2},
$$
因为实际两个单项比分别与 $(j+1)^{1/2}$、$(j+1)^{-1/2}$ 可比，由半整数 Beta 公式和 Stirling 界即得。张量后用 $\ell^2(W_N\otimes W_N)$ 控制单格点，再由实际概率权重与 $\pi^0_{uv}$ 的固定因子换算，得 (6)。式 (6) 量化了密度的高阶振荡平均到旧矩时的衰减。要用于全阶证明，仍需实际源的 Jacobi 系数界或式 (1) 的统一平方范数。

## 3. 有限日志的范围

物理密度运行 d211ba1c-c3e5-4859-9419-96e38304b8e0 覆盖第 7、15、31、47 阶的四块及两个节点，共 32 组。其 16 组 $x=1$ 中，3 组有负值见证。第 47 阶实际块 $11$ 的密度最小值上界为 $-1.8327801654237$。第 47 阶四块的实际块范数上界仍不超过 $1.8855427904069$。旧矩运行 f8e97859-08e4-4d6b-90b8-bfa2eae5cc1e 另查第 7、15、31、47、63 阶目标回接的旧矩。其 20 组 $x=1$ 的归一化旧矩和直接 Haar 回接均获得正下界，19 组的位置加权充分下界为正。两轮检验各自使用原日志所记的匹配阶或旧阶。负密度见证排除了这几个指定阶上全域正密度的充分假设。全阶端点仍要求式 (1) 的统一界。

| 冻结依赖 | SHA-256 |
|---|---|
| [实际四块、原物理权重与读出](director_four_parity_gram_v02.md) | a7f91b95b143b1b251cd1be1c29b19a6bd7603e4e36f5d278c9b23f80bb7e83a |
| [实际 Jacobi 基及系数界回执](jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [实际极限矩测度证明](director_weak_moment_measure_v01.md) | 46601dc15de095cad3bf3c78d47e2ebad7f5d6ce77c20b173b1c892768ce93f8 |
| [实际极限矩测度回执](weak_moment_measure_independent_review_v01.md) | ceefc4a287022e69d0f53231c42d18645864d8994d35c60606e7c0a89662378c |
| [实际因子分解与最小源](director_distance_to_haar_v01.md) | 28c40891ed7b6f0f84fdf72be9618f1f5009a1004b210af16cbb264277c04460 |
| 实际密度原日志 d211ba1c-c3e5-4859-9419-96e38304b8e0 | 66ec8da4a983a07b3cc33a2a1fd571c9c104196ba5322181cce8a4a9daffe5b7 |
| 归一化旧矩原日志 f8e97859-08e4-4d6b-90b8-bfa2eae5cc1e | eff53b3eed012fc147c206ab51390a0d9ba5118cbd9f36fc980adaba10be0144 |

作者推导完成，待同版非作者复核。
