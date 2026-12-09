# A3.4 扩张例外的根隔离和接近常值点的参数极限

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。作者稿，待独立双审。A3.4 原问题 SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。依赖 [A3.4 物理递推与衔接判据](A3_growth.md) 的冻结版本 `fdc87ec0b9cbeb64ade7645900e5d9f085c9263bfa3b82fc3a460b17fcdca6d0`，以及 [最大链尾证明](../checks/A3_expanding_raw.md) 的版本 `e709a051a4aaca11c224a20466a667e932d28a827ba3de406a9cf3ecf0972fbc`。实际 HEAD 为 `da55a1387b638aecd6501b41c5520513ee90014c`。

在 $k=1$ 的整个参数域 $[(1+\sqrt5)/2,\infty)$，绝对与相对 L1 成功集合都是同一个单点 $\{\lambda_*\}$。该点是 $u_\infty$ 在 $(1743/1000,1744/1000)$ 内的唯一零点，且为简单根。$k=1$ 的并列端点两种误差均发散。另有唯一参数 $\lambda_0>1$ 使 $r_2(\lambda_0)=0$，本稿给出 $\lambda_0\in(709/500,71/50)$，并证明该点的两种误差均发散。$k\ge2$ 的全部成功点数及位置仍待确定。

## 1. 有限递推和 $C^1$ 尾界

同前稿固定实际 $G=(2\log2/5)I_2$、$B=[1+\lambda\ \ -\lambda]$、$Z_1=(\lambda,1)$ 及零初值单位增益 source。令 $a=(2\log2/5)(1+\lambda^2)$、$q_t=\lambda^{t-1}$、$S_t=a(q_t^2-1)/(\lambda+1)$、$f_t=\lambda^{t+1}e^{-S_t}$、$u_t=(-1)^{t-1}e^{-S_t}r_t$。已证的精确关系为
$$
\begin{aligned}
u_1&=\lambda^2,\quad
u_t=u_{t-1}+(-1)^{t-1}f_t+
  \sum_{s\le t-2}(-1)^{t-s+1}e^{-\Delta_{ts}}u_s,\\
\Delta_{ts}&=\frac{a}{\lambda+1}(q_t-q_s)(q_t-\lambda q_s),\\
D_t&=a\lambda(\lambda-1)^2q_{t-2}^2,\qquad
H_t=(t-2)e^{-D_t}\quad(t\ge3).
\end{aligned}
$$
每个长跳的 $\Delta_{ts}\ge D_t$。在 $1<\lambda<2$，置 $w_t=t4^{t-1}$。有 $a<2$、$a'<2$、$a/(\lambda+1)<1$、$|(a/(\lambda+1))'|<2$。乘积中的 $q_t-q_s$ 和 $q_t-\lambda q_s$ 介于 $0$ 与 $q_t$ 之间，导数绝对值至多为 $(t-1)q_t$，因为分别是较大幂与较小幂的差。由乘积公式和 $q_t\le2^{t-1}$ 得
$$
|S_t'|\le2w_t,\quad |\Delta_{ts}'|\le2w_t,\quad
|f_t'|\le3w_tf_t,\quad
\sum_{s\le t-2}|\partial_\lambda e^{-\Delta_{ts}}|\le2w_tH_t .
$$
$f_t'$ 的估计使用 $(t+1)/\lambda\le w_t$（$t\ge2$）。右边各式控制固定实参数的实际导数。

取闭区间 $[L,U]\subset(1,2)$ 及截断 $T\ge3$。设 $\beta_2(L)=2(1+L^2)/5$。以下四个有理比较可用区间左端复算，其中 $p$ 是选定的整数阈值，
$$
\begin{aligned}
\beta_2(L)\frac{L^{2T}-1}{L+1}&>p,&
\beta_2(L)(L-1)L^{2T}&>8,\\
b:=\beta_2(L)L(L-1)^2L^{2(T-2)}&>p,&
b(L^2-1)&>8 .
\end{aligned}
$$
第一行控制 $S_{T+1}$ 及其后每一步的指数增量，单调性可从 $S_t/\log2=\beta_2(\lambda)(\lambda-1)\sum_{j=0}^{t-2}\lambda^{2j}$ 读出。第二行同样控制 $D_{T+1}$ 及其后增量。故 $f_t,H_t$ 在 $t\ge T+1$ 的相邻比至多 $2\cdot2^{-8}$。乘以 $w_t$ 后，相邻比仍至多 $8\cdot2\cdot2^{-8}<1/2$。记
$$
F=2^{T+3-p},\quad H=2(T-1)2^{-p},\quad w=(T+1)4^T.
$$
由首项和几何尾得到 $\sum_{t>T} f_t\le F$、$\sum_{t>T}H_t\le H$、$\sum_{t>T}|f_t'|\le3wF$、$\sum_{t>T}\sum_{s\le t-2}|\partial_\lambda e^{-\Delta_{ts}}|\le2wH$。

若有限步 $M_T=\max_{s\le T}|u_s|<4$，最大值递推给 $\sup_t|u_t|\le(4+F)/(1-H)$，其中 $\exp(H)\le1/(1-H)$。在本稿使用的闭区间上右侧小于 $5$。于是 $|u_\infty-u_T|\le F+5H$。若同时 $P_T=\max_{s\le T}|u_s'|<20$，令 $P_t=\max_{s\le t}|u_s'|$，求导后的增量满足
$$
|u_t'-u_{t-1}'|\le |f_t'|+10w_tH_t+H_tP_{t-1}.
$$
展开得 $\sup_t P_t\le(20+3wF+10wH)/(1-H)$，在使用导数证书的区间上小于 $21$。因此有限函数及其导数一致收敛，由微积分基本定理对有限步积分取极限，得 $u_\infty$ 为 $C^1$，且
$$
|u_\infty'-u_T'|\le3wF+10wH+21H .
$$

## 2. 有理区间证书与 $k=1$ 的唯一例外

所有端点和分割覆盖如下。有限步及其导数用下方有理区间程序包围。表中的区间是严格包围，尾界对同一闭区间内的全部参数成立。

| 参数区间 | $T$ | 有理闭子区间数 | 全区间有限步证书 | 共同尾阈值 $p$ |
| --- | --- | --- | --- | --- |
| $[17/10,9/5]$ | $6$ | $100$ | $M_6<4$，$P_6<20$，$2<u_6'<8$ | $80$ |
| $[8/5,17/10]$ | $6$ | $100$ | $M_6<4$，$-1/2<u_6<-1/10$ | $32$ |
| $[9/5,199/100]$ | $6$ | $190$ | $M_6<4$，$1/4<u_6<2$ | $32$，用 $L=8/5$ 的尾 |
| $[709/500,71/50]$ | $9$ | $20$ | $M_9<4$，$7/100<u_9<9/100$ | $30$ |

三个尾阈值都给 $F+5H<1/1000$。第一行还给导数误差小于 $1/100$，所以 $u_\infty'>199/100$。程序核对 $u_6(1743/1000)<-1/1000$ 和 $u_6(1744/1000)>1/1000$。连续性和严格单调性给唯一简单根 $\lambda_*$。第二行严格排除 $[8/5,17/10]$ 上的根，第三行排除 $[9/5,199/100]$ 上的根。$[199/100,\infty)$ 上的正下界来自冻结的最大链尾证明。

令 $\mu_1=(1+\sqrt5)/2$。在 $\lambda>\mu_1$ 时，最大滞后指数唯一且 $k=1$。由冻结 A3.4，$u_\infty=0$ 恰当于原单位和相对误差同时趋零。$\mu_1\in(8/5,17/10)$，故 $u_\infty(\mu_1)<0$，该并列点绝对和相对误差均趋于无穷。区间证书也给出 $[8/5,\mu_1)$ 上两种误差均趋于无穷。

对 $r_2=0$，唯一性来自 $a(\lambda)=\log\lambda/(\lambda-1)$ 两侧严格反向单调。在 $\lambda=709/500$ 与 $\lambda=71/50$，程序分别认证 $u_2<0$ 与 $u_2>0$，故 $r_2$ 反号，唯一根落在开区间内。表末行及其尾界给整个闭区间的 $u_\infty>69/1000$。非零主系数因而给 $\lambda_0$ 的两种 L1 发散。

## 3. 最大指数切换和 $\lambda\downarrow1$

令 $\mu_k>1$ 为 $\mu_k^{k+1}=\mu_k+1$ 的唯一实根。唯一性来自 $\lambda^{k+1}-\lambda-1$ 在 $\lambda>1$ 上严格递增。比较相继两式可知 $\mu_k$ 严格递减至 $1$。在 $[\mu_k,\mu_{k-1})$（$k\ge2$），最小最大滞后指标为 $k$，下端点恰有 $k,k+1$ 并列。在 $\lambda=\mu_k$，两项的 $\lambda^{-j}$ 分别是 $\lambda/(1+\lambda)$ 和 $1/(1+\lambda)$，所以共同的 $F_j$ 值为 $\lambda/(1+\lambda)^2$。以较近的滞后项 $k$ 回解时，并列项相对系数是 $1/\lambda$，由此得到冻结稿的交替常数条件。对 $k\ge2$ 的并列点，原轨道是否通过各衔接方程以及通过时的交替常数值仍需单独核对。

从整数最小性得到
$$
k(\lambda)=\left\lceil\frac{\log(1+\lambda)}{\log\lambda}\right\rceil-1,\qquad
(\lambda-1)\,k(\lambda)\longrightarrow\log2
\quad(\lambda\downarrow1).
$$
在非并列且 $k>1$ 时，最靠近最大值的右邻差
$$
F_k-F_{k+1}
=\lambda^{-k}(1-\lambda^{-1})(1-\lambda^{-k}-\lambda^{-k-1})
\le (1-\lambda^{-1})^2.
$$
最后一因子非负且小于 $1-1/\lambda$，因为上一对幂的和大于 $1$。并列时，用 $F_{k+1}-F_{k+2}$ 给同一上界，此时对应两幂之和恰为 $1/\lambda$。因此冻结稿的非主指数差下界 $\delta$ 在右侧趋于 $0$。从非并列区间逼近任何单个切换点时，最小非主差也趋于零，到点后需把两项一同列为主项。收缩条件里的 $C=\lambda^{k+1}/(\lambda-1)$ 发散。因 $\lambda^{k}$ 保持有界，若前缀长度 $m$ 固定，则 $\epsilon_{m+k}=\exp[-a\delta q_{m+k}^2]\to1$，故 $C\epsilon_{m+k}$ 无法满足冻结稿的收缩条件。并列点的收缩系数 $(1+1/\lambda)/2$ 也趋于 $1$。

最大链尾的非均匀性可从实际跳两步的权重直接看到。对固定 $t$，$f_t\to1$，$H_t\to t-2$，任何覆盖所有靠近 $1$ 的参数的共同逐项上界均不可和。对 $t\ge3$，跳两步系数绝对值不超过 $1/2$ 的最早整数满足
$$
\lambda^{t-3}\ge
\frac{\sqrt{\log2/(a\lambda)}}{\lambda-1}.
$$
取对数得该时刻与 $\log(1/(\lambda-1))/(\lambda-1)$ 渐近等价。此结论量化的是证书开始压低跳两步系数的时刻。对固定 $t\ge2$，实际 $r_t(\lambda)\to0$，见 [A3.5](A3_boundaries_and_contracts.md)。任意靠近 $1$ 的成功点是否存在，以及 $t\to\infty$ 与 $\lambda\downarrow1$ 的联合残差行为，当前仍待证明。

余下的例外集合认证需在 $1<\lambda<8/5$ 的 $k\ge2$ 段隔离、计数或排除 $k$ 条衔接函数的共同零点，并在通过衔接的并列点核对交替常数。已给出的收敛级数可作非零认证和根隔离的输入；逼近任意实参数处的函数值不足以判定其精确等于零。

## 4. 复算命令

下方程序从参数区间逐行包围带导数的有限递推。每个闭子区间的端点用分母 $10^{24}$ 外向取整，四则运算均保留这个有理包围。计算 $2^{-x}$ 时先取单调端点并提出整数幂，然后用 $e^{-z}$ 的奇阶和偶阶 Taylor 多项式作上下界，$0\le z<1$。$\log 2$ 的有理包围来自 $\log2=2\sum_{j\ge0}[(2j+1)3^{2j+1}]^{-1}$，截断余项用几何级数。所有导数采用乘积法则、商法则及 $(2^{-x})'=-\log2\,x'2^{-x}$。有限区间包围与上面的全尾界共同支持根隔离。

在包根运行以下 PowerShell 命令。

~~~powershell
@'
from pathlib import Path
doc = Path("outputs/theory/A3_expanding_root_isolation.md").read_text(encoding="utf-8")
code = doc.split("~~~python\n", 1)[1].split("\n~~~", 1)[0]
exec(compile(code, "A3_expanding_root_certificate", "exec"))
'@ | python -B -
~~~

~~~python
from fractions import Fraction as Q

SCALE = 10**24

def ceildiv(p, q):
    return -((-p)//q)

def point(x):
    scaled = Q(x)*SCALE
    p, q = scaled.numerator, scaled.denominator
    return (p//q, ceildiv(p, q))

def add(a, b):
    return (a[0]+b[0], a[1]+b[1])

def neg(a):
    return (-a[1], -a[0])

def sub(a, b):
    return add(a, neg(b))

def mul(a, b):
    products = [x*y for x in a for y in b]
    return (min(products)//SCALE, ceildiv(max(products), SCALE))

def div(a, b):
    assert b[0] > 0
    inverse = (SCALE**2//b[1], ceildiv(SCALE**2, b[0]))
    return mul(a, inverse)

def span(left, right):
    return (point(left)[0], point(right)[1])

def strictly_inside(a, lower, upper):
    return Q(a[0], SCALE) > lower and Q(a[1], SCALE) < upper

log_lo = 2*sum(Q(1, (2*j+1)*3**(2*j+1)) for j in range(20))
log_hi = log_lo + Q(2, 41*3**41)/(1-Q(1, 9))
LOG2 = span(log_lo, log_hi)
assert strictly_inside(LOG2, Q(2, 3), 1)

def exp2_point_box(exponent):
    integer, remainder = divmod(exponent, SCALE)
    assert integer >= 0
    z = mul((remainder, remainder), LOG2)
    # From z >= 0 and z < 1, even degrees bound from above,
    # odd degrees bound from below. All polynomial arithmetic encloses.
    total = term = point(1)
    for degree in range(1, 14):
        term = mul(term, z)
        term = (term[0]//degree, ceildiv(term[1], degree))
        total = add(total, neg(term) if degree % 2 else term)
        if degree == 12:
            upper = total[1]
    return (total[0]//(2**integer), ceildiv(upper, 2**integer))

def exp2_negative(box):
    lo, hi = box
    assert hi >= 0
    return (exp2_point_box(hi)[0], exp2_point_box(max(0, lo))[1])

def c(x):
    return (point(x), point(0))

def dadd(a, b):
    return (add(a[0], b[0]), add(a[1], b[1]))

def dneg(a):
    return (neg(a[0]), neg(a[1]))

def dsub(a, b):
    return dadd(a, dneg(b))

def dmul(a, b):
    return (mul(a[0], b[0]), add(mul(a[1], b[0]), mul(a[0], b[1])))

def ddiv(a, b):
    value = div(a[0], b[0])
    derivative = div(sub(a[1], mul(value, b[1])), b[0])
    return (value, derivative)

def dexp2(a):
    value = exp2_negative(a[0])
    return (value, neg(mul(mul(LOG2, a[1]), value)))

def prefix(left, right, steps):
    lam = (span(left, right), point(1))
    lam2 = dmul(lam, lam)
    factor = ddiv(dmul(c(Q(2, 5)), dadd(c(1), lam2)), dadd(lam, c(1)))
    q, u = [c(1)], [lam2]
    for t in range(1, steps):
        q.append(dmul(q[-1], lam))
        exponent = dmul(factor, dsub(dmul(q[t], q[t]), c(1)))
        forcing = dmul(dmul(lam2, q[t]), dexp2(exponent))
        row = dadd(u[-1], dneg(forcing) if t % 2 else forcing)
        for s in range(t-1):
            gap = dmul(factor, dmul(dsub(q[t], q[s]), dsub(q[t], dmul(lam, q[s]))))
            term = dmul(dexp2(gap), u[s])
            row = dadd(row, dneg(term) if (t-s+1) % 2 else term)
        u.append(row)
    return u

def grid(left, right, cells, steps, value_range=None, slope_range=None):
    for j in range(cells):
        p = left + (right-left)*j/cells
        q = left + (right-left)*(j+1)/cells
        rows = prefix(p, q, steps)
        assert all(strictly_inside(value, -4, 4) for value, slope in rows), (p,q,"value budget")
        if value_range is not None:
            assert strictly_inside(rows[-1][0], *value_range), (p,q,"value",rows[-1][0])
        if slope_range is not None:
            assert all(strictly_inside(slope, -20, 20) for value, slope in rows), (p,q,"slope budget")
            assert strictly_inside(rows[-1][1], *slope_range), (p,q,"slope",rows[-1][1])

def tail(left, steps, threshold, derivative=False):
    beta2 = Q(2, 5)*(1+left**2)
    assert beta2*(left**(2*steps)-1)/(left+1) > threshold
    assert beta2*(left-1)*left**(2*steps) > 8
    d_first = beta2*left*(left-1)**2*left**(2*(steps-2))
    assert d_first > threshold and d_first*(left**2-1) > 8
    F = Q(2**(steps+3), 2**threshold)
    H = Q(2*(steps-1), 2**threshold)
    assert (4+F)/(1-H) < 5
    assert F+5*H < Q(1, 1000)
    if derivative:
        weight = (steps+1)*4**steps
        assert (20+3*weight*F+10*weight*H)/(1-H) < 21
        assert 3*weight*F+10*weight*H+21*H < Q(1, 100)

grid(Q(17,10), Q(9,5), 100, 6, slope_range=(2, 8))
tail(Q(17,10), 6, 80, derivative=True)
for point_lam, limits in (
    (Q(1743,1000), (Q(-1,100), Q(-1,1000))),
    (Q(1744,1000), (Q(1,1000), Q(1,100))),
):
    assert strictly_inside(prefix(point_lam, point_lam, 6)[-1][0], *limits)
print("derivative and unique-root bracket [1743/1000, 1744/1000] verified")

grid(Q(8,5), Q(17,10), 100, 6, value_range=(Q(-1,2), Q(-1,10)))
grid(Q(9,5), Q(199,100), 190, 6, value_range=(Q(1,4), 2))
tail(Q(8,5), 6, 32)
print("sign exclusion on [8/5,17/10] and [9/5,199/100] verified")

left, right = Q(709,500), Q(71,50)
assert strictly_inside(prefix(left, left, 2)[-1][0], Q(-1,100), 0)
assert strictly_inside(prefix(right, right, 2)[-1][0], 0, Q(1,100))
grid(left, right, 20, 9, value_range=(Q(7,100), Q(9,100)))
tail(left, 9, 30)
print("r2-zero bracket and u_infinity > 69/1000 there verified")
~~~
