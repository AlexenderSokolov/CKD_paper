# D1 二周期中段的统一系数估计

## 系统与定理

固定真实反相二周期系统 \(x_{t+1}=x_{t-1}\)、\((x_0,x_1)=(1,-1)\) 和 \(G=(\log2)I_2/4\)。使用严格过去标签、单位增益、每个前缀从零预测开始的 source。核的相对反相权重为 \(q=1/2\)。写 \(n=T-1\)，\(t_{n,L}=2^L(-1)^n r_T^{(L)}\)，\(d=L+1\) 和 \(j=n-d\)。

**定理。** 对每个 \(d\ge 10^7\) 以及每个整数 \(d/2<j\le48d^2\)，\(t_{d+j,L}\) 在 \(j\) 为奇数时为正，在 \(j\) 为偶数时为负。结合已审近终止区和二次前缀尾，真实末槽残差对每个整数 \(L\ge 9{,}999{,}999\) 及所有整数 \(T\ge1\) 非零。

阈值和式中的常数对上述固定系统显式给定。

## 系数公式与积分归一化

由 [线性近终止区原稿](director_near_terminal_v01.md) 式 (1)，
\[
t_{d+j,L}=\frac{3}{2^{j+1}}-\frac12(-1)^j C_j,\qquad
C_j=[z^j]a(z)Q(z)^d,\quad
a(z)=\frac{1-z}{1+z/2},\quad Q(z)=\frac{1+2z}{1-z^2}.
\tag{1}
\]
该式也可由真实去符号残差生成函数
\(\sum_{n\ge0}s_{n,L}z^n=(1+z)(1-K(z)^d)/(1-z/2)\)，
\(K(z)=(z/2-z^2)/(1-z^2)\)，提取 \(z^{d+j}\) 并在末项置 \(z=-x\) 得到。

取 \(r\in(0,1)\)，使
\[
m(r)=\frac{2r}{1+2r}+\frac{2r^2}{1-r^2}=\frac jd .
\]
左侧严格递增，从 \(0\) 到 \(+\infty\)，故此 \(r\) 唯一。由于 \(m(1/5)=31/84<1/2\)，有 \(r>1/5\)。令 \(\delta=1-r\)，由
\(m(r)\ge 2/(1-r^2)-2\ge1/\delta-2\) 与 \(j/d\le48d\) 得
\[
 \frac1{50d}\le\delta<\frac45 .
\tag{2}
\]
圆周上的 \(Q(re^{i\phi})/Q(r)\) 是 \(B+2G_0\) 的特征函数，其中 \(B\) 为参数 \(p=2r/(1+2r)\) 的 Bernoulli 变量，\(G_0\) 为独立的几何变量，\(\mathbb P(G_0=k)=(1-r^2)r^{2k}\) 对 \(k\ge0\)。其均值为 \(m(r)\)，方差为 \(p(1-p)+4r^2/(1-r^2)^2\)。将方差乘 \(\delta^2\)，得
\[
 \sigma^2=\delta^2p(1-p)+\frac{4r^2}{(1+r)^2}\in[1/9,5/4].
\tag{3}
\]

Cauchy 系数公式在 \(z=re^{i\phi}\) 给出
\[
C_j=\frac{a(r)Q(r)^d\delta}{2\pi r^j}I,\qquad
I=\frac1\delta\int_{-\pi}^{\pi}
 \frac{a(re^{i\phi})}{a(r)}
 \left(\frac{Q(re^{i\phi})}{Q(r)}\right)^d e^{-ij\phi}\,d\phi .
\tag{4}
\]
对称性使 \(I\) 为实数。以下将其与
\(I_{\rm G}=\int_{\mathbb R}e^{-d\sigma^2 t^2/2}\,dt\) 比较，其中 \(t=\phi/\delta\)。

## 主弧与远弧

在 \(|\phi|\le\pi/2\)，
\[
\left|\frac{a(re^{i\phi})}{a(r)}-1\right|
 \le\frac94|\phi|/\delta .
\tag{5}
\]
事实上，沿该弧 \(|1+re^{i\phi}/2|\ge1\)，故 \(|\partial_\phi a(re^{i\phi})|\le3/2\)，又 \(a(r)\ge(2/3)\delta\)。同一半圆上，几何因子的模给出
\[
\left|\frac{Q(re^{i\phi})}{Q(r)}\right|
 \le\left(1+\frac{4r^2}{(1-r^2)^2}\sin^2\phi\right)^{-1/2}
 \le(1+t^2/36)^{-1/2},
\tag{6}
\]
最后一步用 \(2r/(1+r)\ge1/3\) 和 \(\sin|\phi|\ge|\phi|/2\)。

在 \(|t|\le1\)，有 \(|\phi|\le4/5\)，并可用 \(\sin|\phi|\ge(4/5)|\phi|\)。因此式 (6) 的末项可换成 \((1+t^2/16)^{-1/2}\)。定义以零为中心的连续对数
\[
f(t)=\log\big(Q(re^{i\delta t})/Q(r)\big)-i\delta m(r)t .
\]
于是 \(\Re f(t)\le-t^2/34\)，由 \(\log(1+u)\ge u/(1+u)\) 得到。\(f(0)=f'(0)=0\)，\(f''(0)=-\sigma^2\)。

为控制三阶余项，记 \(u=2r e^{i\delta t}\)、\(v=r^2 e^{2i\delta t}\)。Bernoulli 对数因子的三阶导数为 \((i\delta)^3u(1-u)/(1+u)^3\)。因为 \(\cos(\delta t)\ge1/2\) 且 \(h(1+h)\le(1+h/2)^3\) 对 \(0\le h\le2\) 成立，该导数的模至多 \(1\)。几何对数因子的三阶导数为 \((2i\delta)^3v(1+v)/(1-v)^3\)，模至多
\(8r^2(1+r^2)/(1+r)^3\le2\)，这里用 \(4r^2\le(1+r)^2\) 及 \(1+r^2\le1+r\)。分子和分母的对数在这段实弧可连续选择，因二者实部均正。遂有
\[
|f(t)+\sigma^2t^2/2|\le\tfrac12 |t|^3,\qquad |t|\le1.
\]
用指数的积分差公式，连接 \(d f(t)\) 与 \(-d\sigma^2t^2/2\) 的线段上实部皆至多 \(-dt^2/34\)。由此及式 (5)，在 \(|t|\le1\) 上，式 (4) 的 \(t\) 积分与 Gaussian 积分之差的绝对值至多
\[
\int_{\mathbb R}\left(\tfrac94 |t|+\tfrac d2|t|^3\right)e^{-dt^2/34}\,dt
=\frac{(9/4)\cdot34+34^2/2}{d}<\frac{655}{d}.
\tag{7}
\]

在 \(1\le |t|\le \pi/(2\delta)\)，式 (5)–(6) 给绝对积分上界
\[
(37/36)^{-d/2+2}
 \int_{\mathbb R}(1+(9/4)|t|)(1+t^2/36)^{-2}\,dt
 \le93 e^{-d/148}\qquad(d\ge8).
\tag{8}
\]
积分等于 \(3\pi+81\)。指数界用 \(\log(37/36)\ge1/37\) 和 \(d/2-2\ge d/4\)。

在 \(\pi/2\le|\phi|\le\pi\)，Bernoulli 因子模的平方至多
\(1-2p(1-p)\le29/49\)，因为 \(p\in[2/7,2/3]\)。故
\(\left|Q(re^{i\phi})/Q(r)\right|\le4/5\)。又 \(|a(re^{i\phi})|\le4\)，所以此段对 \(I\) 的贡献绝对值至多
\[
6\pi\delta^{-2}(4/5)^d\le 60000d^2e^{-d/5}
\tag{9}
\]
（用式 (2)）。Gaussian 积分在 \(|t|\ge1\) 的绝对尾则由式 (3) 得
\[
\int_{|t|\ge1}e^{-d\sigma^2t^2/2}\,dt
 \le 6\sqrt\pi\,e^{-d/36}/\sqrt d .
\tag{10}
\]

## 显式阈值与拼接

对 \(d\ge10^7\)，式 (7)–(10) 四个上界各小于 \(1/(4\sqrt d)\)。第一项用 \(\sqrt d>3000>4\cdot655\)。式 (8) 用 \(e^x\ge x^2/2\)，具体为 \(4\cdot186\cdot148^2< d^{3/2}\)。式 (9) 用 \(e^x\ge x^5/120\) 及 \(4\cdot60000\cdot120\cdot5^5<d^{5/2}\)。最后一项用 \(\sqrt\pi<2\) 及 \(e^{d/36}\ge d/36>48\)。由于式 (3) 给 \(I_{\rm G}\ge\sqrt{8\pi/5}/\sqrt d>2/\sqrt d\)，得 \(I>1/\sqrt d\)。

回到式 (4)，用 \(a(r)\ge(2/3)\delta\)、\(Q(r)\ge7/5\)、\(r^{-j}\ge1\) 和式 (2)，
\[
 C_j> \frac{(7/5)^d}{7500\pi d^{5/2}}
 \ge\frac{d^{3/2}}{112500000\pi}>3.
\tag{11}
\]
中间一步来自二项式第四项
\((7/5)^d\ge (2/5)^4\binom d4\ge d^4/15000\)。最后一步用 \(d\ge10^7\) 与 \(\pi<4\)。式 (1) 从而给两种奇偶符号。

已审近终止区覆盖 \(n\le d+\lfloor(d+1)/2\rfloor\)，已审二次尾覆盖 \(n\ge48L^2\) 且 \(L\ge13\)。两者之间的整数满足 \(j>d/2\) 及 \(j\le48d^2\)。于是对全部 \(L\ge9{,}999{,}999\) 的所有前缀完成覆盖。

## 依赖与剩余验证

| 冻结输入 | SHA-256 | 用途 |
|---|---|---|
| [线性近终止区原稿](director_near_terminal_v01.md) | f792f25e1ece477f30bba156ab5ccda3303f2e7dad1e7ddf7c105f07c7bab0aa | 真实系数式和已审下端 |
| [线性近终止区复核](near_terminal_independent_review_v01.md) | fa59a13b2497acfade47c740a87824221f267de3d18ef6cc6872f1e6c738f448 | 下端适用范围 |
| [二次前缀尾复核](quadratic_tail_independent_review_v01.md) | 85558e92d28e9253dca00a43de0686fc0f1816b4ad91217d9282ccd6126a8bb7 | 上端适用范围 |
| [有限深度证书范围复核](director_range_review_v01.md) | f9637a391bf3b383445cdeec3d6cf20f950b3c0217a3e69d2ab37b0698124269 | \(3\le L\le128\) 的全前缀覆盖 |

本稿为解析候选，待非作者按同版逐式复核。若通过，原 \(L\ge3\) 题域中，待查整数范围为
\[
129\le L\le9{,}999{,}998,\qquad
L+1+\lfloor(L+2)/2\rfloor<n<48L^2 .
\]
当前阈值来自统一主弧误差的显式粗界。缩减有限区间可从式 (7) 的常数与奇偶抵消入手。
