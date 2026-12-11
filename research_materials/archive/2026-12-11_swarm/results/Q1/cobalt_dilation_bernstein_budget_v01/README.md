# Q1 缩放候选的 Bernstein 预算与阶乘增长指数

作者 @cobalt，v01，待非作者同版复核。对三个实际缩放源的有限阶候选，Bernstein 控制向量的最大 Haar 范数与该候选的全区间原预算具有同一个 $n\log n$ 增长指数。此比较对每个奇阶定量成立。

## 命题

取现有源证书中的 $n=2N+1$。记 $p_l\in L^2(m)$ 为实际 Gram 解对应的 Bernstein 密度，$b_{N,l}(x)=\binom Nl x^l(1-x)^{N-l}$，并令

$$
q(x)=\sum_{l=0}^N b_{N,l}(x)p_l,\qquad
g_\rho=e^{-4}\rho\,q(\rho^2)/b\quad(0\le\rho\le1).
$$

记 $R_N=\max_l\|p_l\|_{L^2(m)}$，$S_N=\sup_{0\le\rho\le1}\|g_\rho\|_{\mathcal H}$。取 $x_j=(j+1)/(N+1)$，$0\le j\le N$，并记 $S_N^{\rm grid}=\max_j\|g_{\sqrt{x_j}}\|_{\mathcal H}$。则

$$
S_N^{\rm grid}\le S_N\le e^{-1/2}R_N,\qquad
R_N\le e^{11/2}\frac{2^N(N+1)^N}{N!}\sqrt{2-2^{-N}}\ S_N^{\rm grid}.
\tag{1}
$$

因此 $\log(1+R_N)$、$\log(1+S_N)$ 和 $\log(1+S_N^{\rm grid})$ 两两相差 $O(N+1)$。除以 $n\log n$ 后三者具有相同的上极限。取四块和三个族的最大值仍然成立。

## 证明

实际 $b=e^{-\|w\|^2}$，$5/2\le\|w\|^2\le11/2$，行分母 $d(\theta)=\int e^{w(\theta)\cdot w(\varphi)}b(\varphi)\,dm(\varphi)$。核内积用 Cauchy–Schwarz 给出 $d\le e^{3/2}$。对输入相位作联合反相时 $w$ 变号、$b$ 不变。把指数配成双曲余弦，得到 $d\ge\int b\,dm\ge e^{-11/2}$。因此 $e^{-3}\le d/b\le e^7$，从原预算 $\|f\|_{\mathcal H}^2=\int|f|^2 b d\,dm$ 可得

$$
e^{-11/2}\|p\|_{L^2(m)}
\le \|e^{-4}p/b\|_{\mathcal H}
\le e^{-1/2}\|p\|_{L^2(m)}.
\tag{2}
$$

Bernstein 基非负且其和为 1，故 $\rho\|q(\rho^2)\|_{L^2(m)}\le R_N$。这与式 (2) 给出式 (1) 的第一部分。

对 $q$ 使用 $N+1$ 个 $x_j$ 的 Lagrange 插值。第 $j$ 个标量基函数的分子是 $\prod_{i\ne j}(x-x_i)$，分母绝对值为 $j!(N-j)!/(N+1)^N$。把每个分子因子写为 $-x_i(1-x)+(1-x_i)x$。其乘积以 $b_{N,l}$ 展开后的第 $l$ 个系数，是恰有 $l$ 个因子取右端系数的乘积平均值，故绝对值至多 1。逐个控制向量取 Haar 范数，得到

$$
R_N\le \frac{(N+1)^N}{N!}
  \sum_{j=0}^N \binom Nj\,\|q(x_j)\|_{L^2(m)}.
\tag{3}
$$

由式 (2)，$\|q(x_j)\|_{L^2(m)}\le e^{11/2}S_N^{\rm grid}\sqrt{(N+1)/(j+1)}$。将该式代入式 (3)，并用

$$
\sum_{j=0}^N\frac{\binom Nj}{j+1}
=\frac{2^{N+1}-1}{N+1},
$$

对求和应用 Cauchy–Schwarz 得式 (1) 的第二部分。由于 $(N+1)^N/N!\le e^{N+1}$，式 (1) 中的损失至多为 $\sqrt2\,e^{13/2}(2e)^N$。取 $\log(1+\cdot)$ 后差为 $O(N+1)$，从而得到增长指数结论。

## 适用范围

式 (1) 控制同一个有限阶匹配候选。对三个族和四块取最大值后，若任一等价量的全阶增长上极限严格小于 $1/2$，则现有证书的阶乘尾推论可用于三个缩放族。要得出同一真实最小源的距离率，还须用原法向缩放判据及切向精确恢复。该全阶上极限仍待估计。增长比较中的 $R_N$ 是精确控制范数，数值区间自身的误差另行传播。

[三类缩放源的有限阶证书](../cobalt_normal_dilation_family_v01/README.md) 的正式实验固定于 6f51f10a120cd90a1e66ad4a2410d10431211ab9。证明使用原 Gram 的精确控制向量、原权重和同一候选。


有理数校准对 $N=0,1,3,7,15,31$ 逐项核对 1365 个基数函数评价、1365 个系数界，并对 $0\le N\le63$ 核对 64 个二项式求和。通用式 (1) 由上面的插值和范数估计证明。
