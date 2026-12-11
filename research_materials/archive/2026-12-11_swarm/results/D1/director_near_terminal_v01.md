# D1｜二周期生成函数与线性近终止区

**命题。** 固定相邻初态 $(x_0,x_1)=(1,-1)$、真实系统 $x_{t+1}=x_{t-1}$ 及实际度量 $G=(\log 2)I_2/4$。使用每个前缀重新从零开始、单位增益、严格过去标签的 source 递推，核的反相权重为 $q=1/2$。令 $n=T-1$、$s_{n,L}=(-1)^n r_T^{(L)}$ 和 $t_{n,L}=2^Ls_{n,L}$。则对每个整数 $L\ge0$，
$$
0\le n\le L+1+\left\lfloor\frac{L+2}{2}\right\rfloor
\quad\Longrightarrow\quad r_T^{(L)}\ne0 .
$$
在 $n=L+1+j$、$0\le j\le\lfloor(L+2)/2\rfloor$ 的区间内，$t_{n,L}$ 在 $j=0$ 或 $j$ 为奇数时为正，在正偶数 $j$ 时为负。新稿待非作者独立审阅。

## 生成函数、递推与边值

去符号后的严格过去卷积在奇滞后处给 $+1/2$，在偶滞后处给 $-1$。因此
$$
K(z)=\frac{z/2-z^2}{1-z^2},\qquad
S_L(z)=\sum_{n\ge0}s_{n,L}z^n
=\frac{1}{1-z}\sum_{\ell=0}^LK(z)^\ell
=\frac{1+z}{1-z/2}\bigl(1-K(z)^{L+1}\bigr).
$$
这就是 [既有逐式审阅](equation_review_v01.md) 所核的真实递推，使用 $n=T-1$。以 $u$ 记录深度并对 $S_L$ 作加权求和，得
$$
\sum_{L,n\ge0}t_{n,L}z^n u^L
=\frac{1+z}{(1-2u)(1-z^2-u z+2u z^2)} .
$$
乘回第二个分母后逐项比较，对 $n\ge2,L\ge1$ 有
$$
t_{n,L}-t_{n-2,L}=t_{n-1,L-1}-2t_{n-2,L-1}.
$$
完整边值是 $t_{n,0}=1$、$t_{0,L}=2^L$，以及 $t_{1,L}=3\cdot2^{L-1}$（$L\ge1$）。

$K(z)^{L+1}$ 的最低次数为 $L+1$。所以当 $n=0$ 时 $t_{n,L}=2^L$，当 $1\le n\le L$ 时 $t_{n,L}=3\cdot 2^{L-n}$，均严格为正。再令 $d=L+1$、$j=n-L-1$，把 $K(z)^d$ 提取首项系数并令 $z=-x$，得到
$$
t_{L+1+j,L}=\frac{3}{2^{j+1}}-\frac12(-1)^j C_j,\qquad
C_j=[x^j]\frac{1-x}{1+x/2}\frac{(1+2x)^d}{(1-x^2)^d}.
\tag{1}
$$
直接取前三项，得到已有闭式 $t_{L+1,L}=1$、$t_{L+2,L}=L+1$、$t_{L+3,L}=1-L^2$。最后一式在 $L=1$ 为零，此时 $j=2$ 超出本命题的近终止区。

## 系数增长与符号

记 $P_j=[x^j](1+2x)^d(1-x^2)^{-d}$。这是正系数和，且 $P_0=1$。当 $1\le j\le\lfloor(d+1)/2\rfloor$ 时，$P_{j-1}$ 中任一项用到 $(1-x^2)^{-d}$ 的第 $2\ell$ 次项，配上 $(1+2x)^d$ 的第 $j-1-2\ell$ 次项。将后一项提高一次，得到 $P_j$ 的一个不同项，系数比为
$$
2\frac{d-j+1+2\ell}{j-2\ell}
\ \ge\ 2\frac{d-j+1}{j}\ \ge\ 2.
$$
这一步的分母为正且对应的二项式都在定义范围内，因为 $0\le2\ell\le j-1$、$j\le d$。$P_j$ 未被配对的项系数非负。故
$$
P_j\ge2P_{j-1}\qquad
(1\le j\le\lfloor(d+1)/2\rfloor).
\tag{2}
$$

由 $(1-x)/(1+x/2)=1+\sum_{\ell\ge1}(-1)^\ell 3\,2^{-\ell}x^\ell$，
$$
C_j=P_j-\tfrac32P_{j-1}
+\sum_{\ell=2}^j(-1)^\ell3\,2^{-\ell}P_{j-\ell}.
$$
从 $\ell=2$ 起，把相邻正负项配对。每对非负，因为 (2) 给出 $P_{j-\ell}\ge P_{j-\ell-1}$，一旦末项未配对，它也是正项。因此在上述区间内，
$$
C_j\ge P_j-\tfrac32P_{j-1}\ge\tfrac14 P_j\ge2^{j-2}>0 .
\tag{3}
$$
当 $j$ 为奇数时，式 (1) 的两项同为正。正偶数 $j$ 满足 $j\ge2$ 和 $2^{j-2}>3/2^j$，代入 (3) 给 $t_{L+1+j,L}<0$。$j=0$ 时由式 (1) 直接得 $t_{L+1,L}=1$，覆盖了近终止区的全部整数。

## 与已审结论的衔接

在 $3\le L\le128$，全前缀结论已有 [逐式审阅](equation_review_v01.md) 和 [范围审阅](director_range_review_v01.md)。在 $L\ge13$，[二次尾的独立审阅](quadratic_tail_independent_review_v01.md) 排除了 $n\ge48L^2$ 的两种奇偶分支。若本稿通过审阅，原候选域 $L\ge3$ 中的未排除范围将缩为
$$
L\ge129,\qquad L+1+\left\lfloor\frac{L+2}{2}\right\rfloor<n<48L^2.
$$
这里的上下端点都已纳入非零区域，余域是否存在整数零点仍待判定。
