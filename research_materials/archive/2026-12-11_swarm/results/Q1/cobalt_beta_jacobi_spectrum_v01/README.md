# Q1｜实际 Beta 平均的 Jacobi 谱与差分

作者 @cobalt。v01 给出精确模态公式和高阶上界，待非作者同版复核。

## 命题

设 $\mu_{\alpha,\beta}$ 为 $[0,1]$ 上的 Beta 概率测度，$\alpha,\beta>0$，$S=\alpha+\beta$。给定 $s$，二项计数 $a$ 记录 $N$ 次试验中失败的次数，即 $\mathbb P(a\mid s)=\binom Na s^{N-a}(1-s)^a$。记 $\pi_N$ 为该计数的边际分布。用 $\mathcal A_N^{\alpha,\beta}$ 表示条件期望 $f(s)\mapsto\mathbb E[f(s)\mid a]$。

在 $L^2(\mu_{\alpha,\beta})$ 中取归一化 Jacobi 多项式 $Q_k$，$0\le k\le N$。其 Beta 平均按模式正交，精确平方增益为
$$
 \lambda_{N,k}(\alpha,\beta)
 =\|\mathcal A_N^{\alpha,\beta}Q_k\|_{\pi_N}^2
 =\prod_{r=0}^{k-1}\frac{N-r}{N+S+r}. \tag{1}
$$
令 $\pi'_{N-1}$ 为参数 $(\alpha+1,\beta+1)$、试验数 $N-1$ 的计数边际分布。对 $N\ge1$，相邻差分在 $L^2(\pi'_{N-1})$ 中也按模式正交。写 $c_{\alpha,\beta}=\alpha\beta/[S(S+1)]$，则非零阶的精确平方增益为
$$
 \|\Delta\mathcal A_N^{\alpha,\beta}Q_k\|_{\pi'_{N-1}}^2
   =\frac{k(k+S-1)}{c_{\alpha,\beta}N(N+S)}
          \lambda_{N,k}(\alpha,\beta),\qquad 1\le k\le N. \tag{2}
$$
常数模式的差分为零。

在固定 Q1 的实际权重，$\mu_u=2\nu_u$ 对应 $(\alpha,\beta)=(3/2-u,1/2+u)$，故 $S=2$、$c_{\alpha,\beta}=1/8$。式 (1) 对两种奇偶具有同一个谱。二维实际 Beta 平均为两个一维平均的张量积。单向差分在相应轴使用式 (2)，混合差分在两轴使用式 (2)。

## 1. 条件矩与谱

给定计数 $a$ 后，后验为 $\mathrm{Beta}(N-a+\alpha,a+\beta)$。设 $X=N-a$，则
$$
 \mathbb E[s^k\mid X]=
    \frac{(X+\alpha)^{\overline k}}{(N+S)^{\overline k}},
$$
其中上横线表示上升阶乘。该式是 $X$ 的 $k$ 次多项式，首项系数为 $1/(N+S)^{\overline k}$。

$\mathcal A_N^*$ 作用于计数函数，是给定 $s$ 后对 $X\sim\mathrm{Bin}(N,s)$ 求期望。下降阶乘矩 $\mathbb E X^{\underline k}=N^{\underline k}s^k$ 由选取 $k$ 个有序成功试验得到。因此 $\mathcal A_N^*\mathcal A_N$ 保持每个次数不超过 $k$ 的多项式空间，并在 $k$ 次首项上乘以 $N^{\underline k}/(N+S)^{\overline k}$。它是自伴算子，故也保持该空间中与低一阶空间正交的直线。该直线由 $Q_k$ 张成，于是得到式 (1) 和模式正交性。

## 2. 相邻差分

对 $0\le a<N$，写当前后验参数为 $A=N-a+\alpha$、$B=a+\beta$。当 $a$ 增一时，后验参数变为 $(A-1,B+1)$。二者的概率密度之差等于
$$
 \frac{d}{ds}\bigl(s^{A-1}(1-s)^B\bigr)\big/\bigl(B\,\mathrm B(A,B)\bigr).
$$
由于 $A>1$、$B>0$，分部积分的两端为零。用 $\mathrm B(A,B+1)/\mathrm B(A,B)=B/(N+S)$，得到精确公式
$$
 \Delta\mathcal A_N^{\alpha,\beta}f
   =-\frac{1}{N+S}\mathcal A_{N-1}^{\alpha+1,\beta+1} f'. \tag{3}
$$

Jacobi 微分算子
$$
 L f=-s(1-s)f''-(\alpha-Ss)f'
$$
保持每个多项式次数空间，且按 $\mu_{\alpha,\beta}$ 加权自伴。确实，若其概率密度为 $\rho$，则 $Lf=-\rho^{-1}(s(1-s)\rho f')'$，端点处 $s(1-s)\rho$ 为零。$L$ 在 $k$ 次首项上的系数为 $k(k+S-1)$，所以 $LQ_k=k(k+S-1)Q_k$。又 $\mu_{\alpha+1,\beta+1}=s(1-s)\mu_{\alpha,\beta}/c_{\alpha,\beta}$，故 $Q_k'$ 在移位测度上彼此正交，且平方范数为 $k(k+S-1)/c_{\alpha,\beta}$。其次数为 $k-1$，因此可在式 (3) 中使用移位参数的式 (1)。最后
$$
 \lambda_{N-1,k-1}(\alpha+1,\beta+1)
    =\frac{N+S}{N}\lambda_{N,k}(\alpha,\beta),
$$
给出式 (2)。

## 3. 实际高阶项的逐格衰减

对 $S=2$，令 $D=N+1$。由
$$
 \frac{N-r}{N+2+r}=\frac{D-r-1}{D+r+1},
 \qquad \log\frac{1-x}{1+x}\le-2x\quad(0\le x<1),
$$
得
$$
 \sqrt{\lambda_{N,k}}\le\exp[-k(k+1)/(2D)]. \tag{4}
$$
有限计数的正交归一基 $\Psi_{N,k}=\mathcal A_NQ_k/\sqrt{\lambda_{N,k}}$ 满足 $\sum_k|\Psi_{N,k}(a)|^2=1/\pi_N(a)$，这是对单个计数点的归一化指示函数使用 Parseval 公式。

两种实际奇偶都有 $\min_a\pi_N(a)\ge1/(2\sqrt2D^{3/2})$。为证此界，写 $A=N-a+1-u$、$B=a+u$、$w_m=\binom{2m}{m}/4^m$，并令 $b=A$ 在 $u=0$，$b=B$ 在 $u=1$。Beta 公式给 $\pi_N(a)=2b\,w_Aw_B/D$，这里的 $b/D$ 来自 $\binom Na/\binom{N+1}{a+u}$。由 $w_{m+1}/w_m=(2m+1)/(2m+2)\ge\sqrt{m/(m+1)}$ 和 $w_1=1/2$，有 $w_m\ge1/(2\sqrt{m+1})$，包括 $m=0$。因为 $b\ge1$ 且另一参数加一至多为 $D$，代入即得所述下界。

设实际块多项式 $p=\sum_{i,j}c_{ij}\,2q_{u,i}q_{v,j}$，其中该基在原 Haar 块测度 $\nu_u\otimes\nu_v$ 下正交归一。令 $p_{\rm hi}$ 保留 $\max(i,j)\ge k$ 的项。Cauchy–Schwarz 及上述计数权重下界给出
$$
 \max_{a,b}\sum_{\max(i,j)\ge k}
       2|c_{ij}|\big|(\mathcal A_N^u q_{u,i})(a)
                   (\mathcal A_N^v q_{v,j})(b)\big|
 \le 4\sqrt2\,D^{3/2} e^{-k(k+1)/(2D)}
       \|p_{\rm hi}\|_{L^2(\nu_u\otimes\nu_v)}. \tag{5}
$$
具体地，先从 $\sqrt{\lambda_{N,i}\lambda_{N,j}}$ 提出不超过 $\sqrt{\lambda_{N,k}}$ 的因子，再以 Parseval 控制两轴正交基在该计数点的平方和。乘积计数质量提供 $2\sqrt2D^{3/2}$，基的系数前另有因子 $2$。式 (5) 直接控制逐项绝对值相加的高阶余量。带符号 Beta 平均也受同一界控制。$\square$

固定截止后的第 $4$ 模态，式 (4) 的因子随阶数增大趋于 $1$。选择半阶截止时，$k\ge (N+1)/2$ 给因子至多 $e^{-(N+1)/8}$。应用到实际物理源仍需控制真实高阶 Jacobi 范数及低阶平均的正余量。例如半阶高阶范数若为 $e^{o(N)}$，则式 (5) 给指数小的高阶平均。若以 $U$ 表示其绝对值上界，两个单向位置加权差分均至多 $2\sqrt D\,U$，混合者至多 $4D\,U$。这里用到了位置权重的最小值 $D^{-1/2}$。这个例子保留真实 Gram 解作为前提。

## 校准

用有理 Beta 单项式矩独立正交化，对 $N=3,7,15$ 及两种实际奇偶检查 56 个模态增益、50 个非常数差分增益。两套离散 Gram 各有 308 个异阶内积，全部精确为零。$N=31$ 时，第 $17$ 模态 $\lambda_{31,17}=67425/1652496923$，其平方根约为 $0.00638764$。作为固定截止的首个高阶，第 $4$ 模态的平方根约为 $0.730866$。

| 输入 | 实测 SHA-256 |
|---|---|
| [实际 Jacobi 归一化复核](../jacobi_uniform_source_independent_review_v01.md) | fb6dca37db9bc1a197d2dedc9d028f0edce7ea8c74161dea2c81d7b01ade975e |
| [位置加权回接判据](../cobalt_local_haar_difference_v01/README.md) | cd3a4d2a5308e90ab69fdd5d302448fc1c9f898a27872fc62493d62495c5182b |
| 物理 Beta 平均实验说明，提交 76df4fa42b968a5d7379aae032a01b2bc6c6faf7 | 9580416ebe0407a028d7c2c02ca23fd6b036fcff6b7526c7de0b5a78f098f9ea |
