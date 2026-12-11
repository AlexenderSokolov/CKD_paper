# D1 固定二周期的零点与小容差达标深度

对固定真实反相二周期和 $q=1/2$ 的 source，已有两份独立回执接受全深度非零拼接。本文将该拼接与已审容差推论合并，并补证容差上端点。上端点是本稿新增的部分，待非作者同版复核。

## 系统和定理

固定 $x_{t+1}=x_{t-1}$、$(x_0,x_1)=(1,-1)$、$G=(\log 2)I_2/4$，标签为真实 $y_t=x_{t+1}$。每个前缀从零预测开始，source 增益为 $1$，末槽只使用严格过去的 $T-1$ 个标签。奇滞后的归一化核权重为 $1/2$，偶滞后为 $1$。

记实际末槽残差为 $r_T^{(L)}$。令 $D_T(\varepsilon)$ 为满足 $|r_T^{(L)}|\le\varepsilon$ 的最小非负整数深度。令 $n_T(\varepsilon)$ 为使后续每个整数深度都达标的最小非负整数深度。空集的最小值为 $+\infty$。

1. 对每个整数 $T\ge1,L\ge0$，$r_T^{(L)}=0$ 当且仅当 $(T,L)\in\{(5,1),(8,1)\}$。
2. 设 $n=T-1\ge2$，$a=2^{-n}$，$\varepsilon_*=4(n-1)a$。对 $0\le\varepsilon<\varepsilon_*$，首次达标在 $T=5,8$ 取 $1$，其余 $T\ge3$ 在 $\varepsilon\ge2a$ 时取 $n-1$，在 $\varepsilon<2a$ 时取 $+\infty$。持续达标在 $\varepsilon\ge3a$ 时取 $n-1$，在 $\varepsilon<3a$ 时取 $+\infty$。
3. 在闭端点 $\varepsilon=\varepsilon_*$，有
   $$
   D_T(\varepsilon_*)=
   \begin{cases}
   0,&T=3,4,\\
   1,&T=5,6,8,\\
   n-2,&T\ge7,\ T\ne8,
   \end{cases}
   \qquad
   n_T(\varepsilon_*)=
   \begin{cases}
   0,&T=3,4,\\
   1,&T=5,\\
   n-2,&T\ge6.
   \end{cases}
   \tag{1}
   $$
4. $T=1$ 时两种深度均在 $\varepsilon\ge1$ 取 $0$。$T=2$ 时，首次达标在 $\varepsilon\ge1$ 取 $0$，持续达标在 $\varepsilon\ge3/2$ 取 $0$。这三个结论在各自阈值以下均取 $+\infty$。

## 零点与严格小容差

写 $s_{n,L}=(-1)^n r_{n+1}^{(L)}$。由[已审容差稿](director_terminal_tolerance_v01.md)的浅层公式，$s_{n,0}=1$，且对整数 $m\ge0$，
$$
 s_{2m,1}=1-m/2,\qquad s_{2m+1,1}=3/2-m/2,\qquad
 s_{2m,2}=(m^2-3m+8)/8,\qquad s_{2m+1,2}=(m^2-11m+12)/8.
$$
深度 $1$ 的两式只在 $n=4,7$ 为零。深度 $2$ 的两式判别式为 $-23,73$，均无整数根。对 $3\le L\le54$，使用原 $3\le L\le128$ [全前缀证书](director_range_review_v01.md)的相应部分。

对 $L\ge55$，写 $d=L+1$、$j=n-d$。[近端](director_near_terminal_v01.md)覆盖 $n\le d+\lfloor(d+1)/2\rfloor$，[二次尾](director_quadratic_tail_v01.md)覆盖 $n\ge48L^2$。其间每个整数都满足 $d/2<j\le48d^2$，进入[中段定理](director_middle_threshold_56_v01.md)。逐式与对抗回执均核过该拼接。故全部 $L\ge3$ 的真实残差非零。

已审容差稿给出三个绝对值。早层 $0\le L\le n-2$ 的非零最小值为 $\varepsilon_*$，在 $L=n-2$ 取到。$L=n-1$ 的绝对值为 $2a$，全部 $L\ge n$ 层为 $3a$。与零点分类合并即得严格小容差及 $T=1,2$ 的结论。

## 上端点

先设 $n\ge11$。在 $0\le L\le n-3$ 中取 $k=n-L\ge3$、$d=L+1$、$j=k-1$，并记 $t_{n,L}=2^Ls_{n,L}\in\mathbb Z$。若 $2^k>4(n-1)$，整数性给任一非零残差
$$
 |r_{n+1}^{(L)}|/a=2^k|t_{n,L}|\ge2^k>4(n-1).
$$
若 $2^k\le4(n-1)$，则 $3k\le n+4$。对 $3\le k\le5$，这由 $n\ge11$ 得到。对 $k\ge6$，有 $n+4\ge2^{k-2}+5\ge3k$，后一个比较从 $k=6$ 起成立且逐阶保持。因此 $j\le\lfloor(d+1)/2\rfloor$，进入已审近端系数范围。

当 $j\ge3$，沿用容差稿的 $C_j\ge2^{j-2}d$。由带符号系数式，
$$
 2^k|t_{n,L}|=\bigl|3-(-1)^j 2^j C_j\bigr|
 \ge 2^{2j-2}d-3
 > 4(d+j-1)=4(n-1).
$$
严格不等式来自 $2^{2j-2}-4\ge4j$ 对每个整数 $j\ge3$ 成立，且 $d\ge1$。当 $j=2$，精确式 $t_{n,n-3}=1-(n-3)^2$ 给出 $2^k|t_{n,n-3}|=8((n-3)^2-1)>4(n-1)$。所以 $n\ge11$ 时，$L=n-2$ 是首个达标层，之后各层均达标。

小整数直接用有理数递推核对。取 $r_{n+1}^{(0)}=(-1)^n$，沿
$$
 r_{n+1}^{(L+1)}=(-1)^n-\sum_{i=0}^{n-1}q_{n-i}r_{i+1}^{(L)},\qquad q_{2i}=1,\quad q_{2i+1}=1/2
$$
计算到 $L=n$ 即可，因为后续残差固定为绝对值 $3a$。表中列的是闭端点处的全部早层达标深度及两个判据的值。

| $n$ | 达标的 $0\le L\le n-2$ | $D_{n+1}$ | $n_{n+1}$ |
|:--:|:--:|:--:|:--:|
| 2 | $0$ | 0 | 0 |
| 3 | $0,1$ | 0 | 0 |
| 4 | $1,2$ | 1 | 1 |
| 5 | $1,3$ | 1 | 3 |
| 6 | $4$ | 4 | 4 |
| 7 | $1,5$ | 1 | 5 |
| 8 | $6$ | 6 | 6 |
| 9 | $7$ | 7 | 7 |
| 10 | $8$ | 8 | 8 |

式 (1) 中 $T=6$ 的首次达标例外由 $L=1$ 的绝对值等于 $\varepsilon_*$ 产生。它在严格小容差时仍按第二条计算。全部常数来自所固定的实际系统。

## 冻结输入

| 输入 | SHA-256 |
|:--|:--|
| [近端](director_near_terminal_v01.md) | f792f25e1ece477f30bba156ab5ccda3303f2e7dad1e7ddf7c105f07c7bab0aa |
| [中段](director_middle_threshold_56_v01.md) | 3e470d90afe2d70a3a570edc9eec0b20e9ca39e27a29dcf648248f184fbb4fcd |
| [中段逐式回执](middle_threshold_56_equation_review_v01.md) | 5951ed0273271f3c45b4ad9174e3d3b9a625ff155dc0899f7631d4e95e355fc9 |
| [中段对抗回执](middle_threshold_56_adversarial_review_v01.md) | 0f861ba358712a27db8e98111485ecef630e100389287779aa928a613711c45c |
| [二次尾](director_quadratic_tail_v01.md) | a98b5f41e11f8052fe4ea7945f1771b5c1ad077e0a865b0bebab32fa6db21e8f |
| [低深度证书](director_range_review_v01.md) | f9637a391bf3b383445cdeec3d6cf20f950b3c0217a3e69d2ab37b0698124269 |
| [严格容差稿](director_terminal_tolerance_v01.md) | 8d7783d4ab70589d30f4160d1e1c3e18895f97eaeee6315727cf807caf3bc560 |
| [严格容差独立回执](terminal_tolerance_independent_review_v01.md) | f164d7312628480429089136e5832d44d4b6fee8e032383ad59a037553b4526b |
