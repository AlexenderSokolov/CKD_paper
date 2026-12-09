# A3.4 扩张轨道原单位残差的最大链归一化

作者 `chat_e20b6240-3d02-0b8e-5657-3859be1f9ad5`。参与作者 Director（`chat_2cb37310-a5a6-49fd-b3a9-de6b086abaab`）给出最大链归一化和长跳指数差的路线。本文件为作者检查稿。问题 SHA-256 `a9ca7293f60cf9ba1bac5a67a7188e75d2ae9fb68311e4875fe1dea3f51818f0`。

## 对每个固定扩张参数，归一化极限存在

固定 $\lambda>1$、$G=(2\log2/5)I_2$、$A_1=1+\lambda$、$A_2=-\lambda$、$Z_1=(\lambda,1)$。按 [A3.1](../theory/A3.md) 取原物理目标 $BG^{-1/2}\pi_1$ 和零初始化单位增益 source 递推。令 $q_t=\lambda^{t-1}$、$a=(2\log2/5)(1+\lambda^2)$，$y_t=\lambda^2q_t$。以
$$
S_t=\frac{a(q_t^2-1)}{\lambda+1},\qquad
u_t=(-1)^{t-1}e^{-S_t}r_t,\qquad f_t=y_t e^{-S_t}
$$
归一化。对 $s<t$，
$$
\Delta_{ts}=S_t-S_s-a(q_tq_s-q_s^2)
=\frac{a}{\lambda+1}(q_t-q_s)(q_t-\lambda q_s).
$$
把 $r_s=(-1)^{s-1}e^{S_s}u_s$ 代入 A3.1 原单位递推，得到 $u_1=\lambda^2$ 及
$$
u_t=u_{t-1}+(-1)^{t-1}f_t+
\sum_{s=1}^{t-2}(-1)^{t-s+1}e^{-\Delta_{ts}}u_s\quad(t\ge2).
$$
相邻步有 $\Delta_{t,t-1}=0$。对 $s\le t-2$，有 $q_s\le q_{t-2}$，所以两个正因子在 $s=t-2$ 取最小值。于是
$$
\Delta_{ts}\ge\frac{a}{\lambda+1}(q_t-q_{t-2})(q_t-\lambda q_{t-2})
=a\lambda(\lambda-1)^2 q_{t-2}^2 .
$$
取 $H_2=0$，$H_t=(t-2)e^{-a\lambda(\lambda-1)^2q_{t-2}^2}$（$t\ge3$）。令 $M_t=\max_{1\le s\le t}|u_s|$。有
$$
|u_t-u_{t-1}|\le f_t+H_tM_{t-1},\qquad
M_t\le (1+H_t)M_{t-1}+f_t .
$$
$f_{t+1}/f_t=\lambda\exp[-a(\lambda-1)q_t^2]\to0$。对 $t\ge3$，
$$
H_{t+1}/H_t=\frac{t-1}{t-2}
\exp[-a\lambda(\lambda-1)^2(\lambda^2-1)q_{t-2}^2]\to0 .
$$
因此 $\sum_{t=2}^\infty f_t$ 与 $\sum_{t=2}^\infty H_t$ 收敛。递推展开并用 $\prod_t(1+H_t)\le\exp(\sum_t H_t)$ 得全局上界
$$
M_t\le M_*:=
\left(\lambda^2+\sum_{j=2}^\infty f_j\right)
\exp\left(\sum_{j=3}^\infty H_j\right).
$$
增量绝对可和，故 $u_\infty(\lambda)=\lim_tu_t$ 存在，并有
$$
|u_\infty-u_T|\le\sum_{j>T} f_j+M_*\sum_{j>T} H_j.
\tag{1}
$$
对任意固定 $\lambda>1$，两列比值从某一步起均至多 $1/2$，因为前因子非增、指数差的绝对值递增。有效复算时可用有限项加首个未算项的两倍包住各和。式 (1) 也适用于 $r_2=0$：推导中只除以严格正的指数因子。

当 $u_\infty\ne0$，$|r_t|=e^{S_t}(|u_\infty|+o(1))$，$|r_t|/y_t=\lambda^{-2}q_t^{-1}e^{S_t}(|u_\infty|+o(1))$。由于 $q_t\to\infty$ 并且 $S_t$ 是 $q_t^2$ 的正系数仿射式，两个误差都趋于 $+\infty$。这是同一物理目标下的两个 L1 结论。

## 显式失败区间 $\lambda\ge199/100$

置 $L=199/100$，$m_t=f_t/u_1$。有 $m_2=\lambda e^{-a(\lambda-1)}$，并且 $m_{t+1}/m_t=\lambda e^{-a(\lambda-1)q_t^2}$。对 $\lambda\ge L$，$a>1$，由 $\log 2>2/3$ 及 $4(1+L^2)/15>1$。对 $k=1,3$，$\lambda e^{-k a(\lambda-1)}$ 关于 $\lambda$ 递减，因为其对数导数是 $1/\lambda-k[a'(\lambda)(\lambda-1)+a]<0$。在 $L$，有 $a(L)(L-1)/\log2=2(1+L^2)(L-1)/5>7/4$。用 $2^{7/4}>10/3$（$2^7\cdot3^4>10^4$）及 $L<2$ 得 $m_2<3/5$。又因 $q_t^2\ge L^2>3$（$t\ge2$），得
$$
m_{t+1}/m_t \le \lambda e^{-3a(\lambda-1)}
\le L e^{-3a(L)(L-1)}<1/16 .
$$
这里 $3(7/4)>5$，故最后一步由 $L<2$ 得到。于是
$$
u_2/u_1=1-m_2>2/5,\quad M_2=u_1,\quad
\sum_{j=3}^\infty m_j<(3/5)(1/16)/(1-1/16)=1/25 .
$$

记 $k=t-3\ge0$，则 $q_{t-2}^2=\lambda^{2k}\ge3^k\ge k+1$。严格有理比较 $2(1+L^2)L(L-1)^2/5>3$ 给出
$$
H_t\le(k+1)2^{-3(k+1)},\qquad \sum_{t\ge3}H_t\le8/49.
$$
从 $M_2=u_1$ 开始展开上界，利用 $e^x\le1/(1-x)$（$0\le x<1$，逐项比较幂级数），得 $M_t/u_1\le(26/25)/(1-8/49)=1274/1025$。所以
$$
\frac{|u_\infty-u_2|}{u_1}
\le\frac1{25}+\frac{1274}{1025}\frac8{49}=\frac{249}{1025},\qquad
u_\infty/u_1>\frac25-\frac{249}{1025}=\frac{161}{1025}.
$$
所有上界均以实际 $a(\lambda)$ 推导，$G$ 在区间及整条半轴上固定。

## 零主系数与全扩张域的可复核判据

[扩张分类正文](../theory/A3_growth.md) 从同一原单位递推回解有界相对尾。对每个 $\lambda>1$，$k$ 是使 $\lambda^{k+1}\ge\lambda+1$ 的最小正整数。除并列点外，$k$ 是指数 $\lambda^{-k}(1-\lambda^{-k})$ 的唯一最大下标。并列时有两个相邻最大下标，回解时选靠近当前时刻的那个，其余并列项的相对系数为 $\lambda^{-1}<1$。因果方程从 $t=m+k$ 起可以回解，而 $m$ 至 $m+k-1$ 的 $k$ 条原始方程给出衔接零集。它检验原轨道是否等于有界尾。并列时的额外级数给出 $(-1)^t r_t$ 的极限，其为零恰当于绝对误差也趋零。该方法覆盖最大链系数为零的参数，不需要按不显式的指数次项排序。

有限级数复算时，先从 $t=1$ 按实际 $\rho$ 递推计算前 $m-1$ 槽，再用 $\sum_{h=0}^{H}T^hc$ 计算衔接所需的有限尾坐标。每次应用 $T$ 至多向后访问 $k$ 个额外槽，各行和有限，故任意有限截断能用有限算术获得。用正文的 $\gamma^{H+1}\|c\|_\infty/(1-\gamma)$ 对每个尾坐标向外包围，然后在衔接方程中按各系数绝对值传播半径。计算交替常数时也截断外和，用 $y_{s+1}\epsilon_{s+k+1}/(y_s\epsilon_{s+k})\le1/2$ 后的几何余量。这样离零有正距离的函数值可有限认证；精确等号直接作为成功集合的定义。

$r_2=0$ 的参数恰满足 $a=\log\lambda/(\lambda-1)$。左侧在 $\lambda>1$ 严格递增，右侧等于 $\int_0^1[1+u(\lambda-1)]^{-1}\,du$，严格递减。左侧在 $1$ 的右极限为 $4\log2/5<1$，右侧的右极限为 $1$，而左侧在无穷大时发散。故存在唯一此类参数。两套证明均允许该点，衔接方程只除以严格正的核系数。

## 成功集合非空的精确证书

在 $[L_0,U_0]=[17/10,9/5]$ 上，$\lambda^2>\lambda+1$，故 $k=1$ 且没有并列。正文证明：在此情形，$u_\infty=0$ 当且仅当原单位和相对误差均趋零。下面证明两端的 $u_\infty$ 异号。

因 $S_t/\log2=2(1+\lambda^2)(\lambda-1)\sum_{j=0}^{t-2}\lambda^{2j}/5$，其在 $\lambda>1$ 递增。用 $L_0$ 代入核对 $S_6/\log2>32$ 和 $a(\lambda-1)q_6^2/\log2>2$。同理，以 $D_t=a\lambda(\lambda-1)^2q_{t-2}^2$（$t\ge3$），代入 $L_0$ 可核对 $D_6/\log2>16$、$(D_7-D_6)/\log2>2$。由于 $q_t$ 几何增长，这两个增量下界分别适用于 $f_{t+1}/f_t$ 和 $H_{t+1}/H_t$ 的指数，对 $t\ge6$ 令两比值均小于 $1/2$。使用 $\lambda<2$ 得
$
f_6<2^7 2^{-32}=2^{-25},\qquad H_6<4\cdot2^{-16},\qquad
\sum_{t\ge6}f_t\le 2^{-24},\qquad \sum_{t\ge6}H_t\le 1/8192 .
$
下方有理区间复算给出两端 $M_5<4$，且
$
u_5(L_0)\in(-19/100,-17/100),\qquad u_5(U_0)\in(30/100,32/100).
$
从第五步展开最大值估计，两端 $M_t\le(4+2^{-24})/(1-1/8192)<5$，故两端 $|u_\infty-u_5|\le2^{-24}+5/8192<1/1000$，证明 $u_\infty(L_0)<0<u_\infty(U_0)$。

对任意紧区间 $[L_1,U_1]\subset(1,\infty)$，有
$
f_t\le U_1^{t+1}\exp\left[-\frac{a(L_1)(L_1^{2(t-1)}-1)}{U_1+1}\right],\quad
H_t\le(t-2)\exp\left[-a(L_1)L_1(L_1-1)^2 L_1^{2(t-3)}\right].
$
两个支配序列均可和，因为相邻项比值趋零。于是 $M_*$ 在该紧区间可取统一上界，归一化增量级数一致收敛。所有有限步均连续，因此 $u_\infty$ 在 $(1,\infty)$ 连续。介值定理给出至少一个 $\lambda_*\in(17/10,9/5)$ 的 $u_\infty$ 为零。这是同一真实系统族的双成功见证。

### 复算命令

下方 Python 区块只用标准库确切有理运算。从包根运行如下 PowerShell 命令。$\log2$ 以 $2\sum_{j\ge0}[(2j+1)3^{2j+1}]^{-1}$ 包围，此级数来自 $2\int_0^{1/3}(1-u^2)^{-1}du$。计算 $2^{-x}$ 时先提出 $2^{-\lfloor x\rfloor}$，再对剩下指数使用 $e^{-z}$ 的交错级数。此时 $0\le z<1$，奇数阶与偶数阶分别给出下界与上界。无穷时间结论来自上面的解析余量。

~~~powershell
@'
from pathlib import Path
doc = Path("outputs/checks/A3_expanding_raw.md").read_text(encoding="utf-8")
code = doc.split("~~~python\n", 1)[1].split("\n~~~", 1)[0]
exec(compile(code, "A3_growth_certificate", "exec"))
'@ | python -B -
~~~

~~~python
from fractions import Fraction as Q
from math import factorial

def singleton(x):
    return (x, x)

def add(x, y):
    return (x[0] + y[0], x[1] + y[1])

def scale(x, factor):
    ends = (x[0] * factor, x[1] * factor)
    return (min(ends), max(ends))

def multiply(x, y):
    products = [a * b for a in x for b in y]
    return (min(products), max(products))

def beta2(x):
    return 2 * (1 + x*x) / 5

log_lo = 2 * sum(Q(1, (2*j + 1) * 3**(2*j + 1)) for j in range(14))
log_hi = log_lo + Q(2, 29 * 3**29) / (1 - Q(1, 9))
assert log_lo > Q(2, 3) and log_hi < 1

def exp_poly(x, degree):
    return sum((-x)**j / factorial(j) for j in range(degree + 1))

def pow2_negative(x):
    integer_part = x.numerator // x.denominator
    fractional_part = x - integer_part
    lower = exp_poly(fractional_part * log_hi, 11)
    upper = exp_poly(fractional_part * log_lo, 10)
    return scale((lower, upper), Q(1, 2**integer_part))

L = Q(199, 100)
assert Q(4, 15)*(1 + L*L) > 1
assert beta2(L)*(L-1) > Q(7, 4)
assert 2**7 * 3**4 > 10**4
assert beta2(L)*L*(L-1)**2 > 3 and L**2 > 3
assert Q(2, 5) - Q(1, 25) - Q(1274, 1025)*Q(8, 49) == Q(161, 1025)

def u_prefix(lam):
    q = [lam**i for i in range(5)]
    u = [singleton(lam**2)]
    for t in range(1, 5):
        forcing_exponent = beta2(lam)*(q[t]**2 - 1)/(lam + 1)
        f = scale(pow2_negative(forcing_exponent), lam**2*q[t])
        value = add(u[t-1], scale(f, (-1)**t))
        for s in range(t-1):
            gap = beta2(lam)*(q[t]-q[s])*(q[t]-lam*q[s])/(lam+1)
            correction = multiply(pow2_negative(gap), u[s])
            value = add(value, scale(correction, (-1)**(t-s+1)))
        u.append(value)
    return u

left, right = Q(17, 10), Q(9, 5)
assert left**2 > left+1
for lam, lower, upper in (
    (left, Q(-19, 100), Q(-17, 100)),
    (right, Q(30, 100), Q(32, 100)),
):
    u = u_prefix(lam)
    assert max(abs(x) for pair in u for x in pair) < 4
    assert lower < u[-1][0] <= u[-1][1] < upper
    print(lam, "u5 in", lower, upper)

assert beta2(left)*(left**10-1)/(left+1) > 32
assert beta2(left)*(left-1)*left**10 > 2
gap6 = beta2(left)*left*(left-1)**2 * left**6
assert gap6 > 16 and gap6*(left**2-1) > 2
f_tail = Q(1, 2**24)
h_tail = Q(1, 8192)
assert (4 + f_tail)/(1-h_tail) < 5
assert f_tail+5*h_tail < Q(1, 1000)
print("u_infinity(17/10) < 0 < u_infinity(9/5), with exact arithmetic")
~~~

## 冻结版本

项目 HEAD `da55a1387b638aecd6501b41c5520513ee90014c`。冻结清单 SHA-256 `e5210bcbf49cb1ec7215028072902eba50575c0acc93a85b339c6b5ae922d02d`。问题注册表 `54d35b6443b0c81f8de6fbd8cdacba61fe84b7d58fd18ee23fe426df2b7aa740`。A 任务卡 `a0349d35f28a6b4b387a4add98354ede3f41ebca27d7d36b8246a7cb92aeab72`。A3.1 审定正文 `5db9edf9ca6e1858bf9a1e21d4e53964b145744da63d91e2b6f6c7cc91218588`。R0.3 物理协议对照稿 `eae462c9d3ef2fccfeefd0a35bda00ed7d4797e9c90b3665819db389d4dd2645`。
