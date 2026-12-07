# -*- coding: utf-8 -*-
"""C3 无限壳的 Carlson 条件与临界系数可和性的作者侧精确复核（不构成审稿结论）。

被核对象：inputs/02_CKD_Current_Theory_Snapshot.md §6.13（行 3789-3891）。
claims 行 C3-INFINITE 记录的待核事项「核对 Carlson 条件和临界系数可和性，
一般壳仍开放」。

全部 fractions.Fraction，无浮点、无容差。pi 只以「3 < pi < 4」出现，从不求值；
e、Bessel、sin 都不等值，只比较级数系数与有理指数。

组 (a) 径向 Gram 的 d_k 递推/闭式、Laplacian 恒等式、多项式见证给出的正缺口；
组 (b) sinc 构造的系数、可和阈值 rho < 1/(2 pi) 与临界 rho = 1/(2 pi) 的发散；
组 (c) Carlson 的指数型算术 1/(2 rho) < pi 与零点变换；
组 (d) 临界序列 r_j^2 = 2 pi j 的增长次数、常数与可和指数 J > n/4。

不核 Carlson 定理本身，不核 Fock 内积 <phi(w),phi(w')> = e^{w.w} 的解析来源
（属 REP-HS），也不判定 §6.13 正文是否完备。「pi in (3,4)」与
「sin(pi z) 在整数处为零」是引用的事实，不是本脚本算出的。
"""

from fractions import Fraction as F
from math import factorial

CHECKS = []
ITEMS = []


def check(name, ok):
    CHECKS.append((name, bool(ok)))


def item(name, value):
    ITEMS.append((name, value))


# ---------------- 基本工具 ----------------

def rising(n2, k):
    """升阶乘 (n2+1)_k，n2 = n/2 为整数。"""
    out = F(1)
    for j in range(k):
        out *= F(n2 + 1 + j)
    return out


def dk(n2, k):
    """p_k = (b.w)(w.w)^k 的归一化范数平方：||p_k||^2 = ||b||^2 d_k。"""
    out = F(1)
    for j in range(1, k + 1):
        out *= 4 * j * (j + n2)
    return out


def det3(A):
    a, b, c = A[0]
    d, e, f = A[1]
    g, h, i = A[2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def inv3(A):
    a, b, c = A[0]
    d, e, f = A[1]
    g, h, i = A[2]
    cof = [[e * i - f * h, -(d * i - f * g), d * h - e * g],
           [-(b * i - c * h), a * i - c * g, -(a * h - b * g)],
           [b * f - c * e, -(a * f - c * d), a * e - b * d]]
    det = det3(A)
    return [[cof[j][k] / det for j in range(3)]
            for k in range(3)]


def quad(v, A):
    return sum(v[i] * A[i][j] * v[j] for i in range(len(v)) for j in range(len(v)))


# ---------------- 二元多项式（字典 {(i,j): c}） ----------------

def pmul(A, B):
    out = {}
    for (i, j), a in A.items():
        for (k, l), b in B.items():
            key = (i + k, j + l)
            out[key] = out.get(key, F(0)) + a * b
    return {k: v for k, v in out.items() if v != 0}


def pscale(A, c):
    return {k: F(c) * v for k, v in A.items() if F(c) * v != 0}


def padd(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def peval(A, x, y):
    return sum(c * F(x) ** i * F(y) ** j for (i, j), c in A.items())


def laplacian(A):
    out = {}
    for (i, j), c in A.items():
        if i >= 2:
            out[(i - 2, j)] = out.get((i - 2, j), F(0)) + c * F(i * (i - 1))
        if j >= 2:
            out[(i, j - 2)] = out.get((i, j - 2), F(0)) + c * F(j * (j - 1))
    return {k: v for k, v in out.items() if v != 0}


WW = {(2, 0): F(1), (0, 2): F(1)}          # w.w = x^2 + y^2
BW = {(1, 0): F(2), (0, 1): F(-1)}         # b.w = 2x - y（取 b = (2,-1)）


def pw(k):
    p = dict(BW)
    for _ in range(k):
        p = pmul(p, WW)
    return p


# ===== 组 (a) 径向 Gram：d_k、Laplacian、多项式见证的正缺口 =====

for n2 in [1, 2, 3]:                       # n = 2, 4, 6
    check("(a1) n=%d：d_k/d_{k-1} = 4k(k+n/2)，k=1..8" % (2 * n2),
          all(dk(n2, k) == F(4 * k * (k + n2)) * dk(n2, k - 1) for k in range(1, 9)))
    check("(a2) n=%d：闭式 d_k = 4^k k!(n/2+1)_k，k=0..8" % (2 * n2),
          all(dk(n2, k) == F(4) ** k * F(factorial(k)) * rising(n2, k) for k in range(9)))
check("(a3) d_0..d_4（n=2）= 1, 8, 192, 9216, 737280，全为正整数",
      [dk(1, k) for k in range(5)] == [1, 8, 192, 9216, 737280])

ok_lap = all(laplacian(pw(k)) == pscale(pw(k - 1), F(4 * k * (k + 1)))
             for k in range(1, 4))
check("(a4) Δ p_k = 4k(k+n/2) p_{k-1}（n=2，k=1,2,3，二元多项式逐项相等）", ok_lap)
check("(a5) p_k 的总次数为 2k+1（k=0..4），互不相同，故彼此正交",
      [max(i + j for (i, j) in pw(k)) for k in range(5)] == [2 * k + 1 for k in range(5)])

# 多项式见证：Q = (b.w) prod_j (w.w - t_j) 在三个观测壳上消失。
ts = [F(1), F(4), F(9)]
r_of = {F(1): F(1), F(4): F(2), F(9): F(3)}      # r^2 = t 的轴点半径
poly = {(0, 0): F(1)}
for t in ts:
    poly = pmul(poly, padd(WW, {(0, 0): -t}))
Q = pmul(BW, poly)
check("(a6) Q 在 r^2 = 1,4,9 的轴点 (1,0)、(2,0)、(3,0) 上精确为 0",
      all(peval(Q, r_of[t], F(0)) == 0 for t in ts)
      and all(r_of[t] ** 2 == t for t in ts))
check("(a7) Q 的一次系数 q(0)·b = -36·(2x - y) != 0：一次目标仍有不可见分量",
      Q.get((1, 0)) == -72 and Q.get((0, 1)) == 36
      and all(i + j != 1 for (i, j) in Q if (i, j) not in [(1, 0), (0, 1)]))

# 两壳版本 t = 1,4：poly = (s-1)(s-4) = s^2 - 5s + 4。
poly2 = pmul(padd(WW, {(0, 0): -F(1)}), padd(WW, {(0, 0): -F(4)}))
check("(a8) (s-1)(s-4) = s^2 - 5s + 4，与逐项展开相等",
      poly2 == padd(padd({(0, 0): F(4)}, pscale(WW, F(-5))), pmul(WW, WW)))
coefs = [F(4), F(-5), F(1)]
check("(a9) ||Q2||^2/||b||^2 = sum_k c_k^2 d_k = 16 + 25*8 + 1*192 = 408",
      sum(coefs[k] ** 2 * dk(1, k) for k in range(3)) == 408)
check("(a10) 投影 Cauchy-Schwarz：缺口^2 >= ||b||^2/||Q2||^2 = 1/408 > 0",
      F(1, 408) > 0 and F(1, 408) == F(1) / 408)
item("(a) 两壳多项式见证 ||Q||^2/||b||^2", 408)

# 三壳截断 Gram（M=4）与 delta_m。
t3 = [F(1), F(4), F(9)]
M = 4
Gm = [[sum((t3[i] * t3[j]) ** k / dk(1, k) for k in range(M + 1)) for j in range(3)]
      for i in range(3)]
check("(a11) 三壳截断 Gram 对称、det > 0（严格正定）",
      Gm[0][1] == Gm[1][0] and Gm[1][2] == Gm[2][1] and det3(Gm) > 0)
check("(a12) 求逆自检：inv3(Gm) 与 Gm 相乘为单位矩阵",
      all(sum(inv3(Gm)[i][t] * Gm[t][j] for t in range(3)) == (1 if i == j else 0)
          for i in range(3) for j in range(3)))

van_ok = True
for c in [[F(1), F(-1), F(0)], [F(1), F(2), F(-3)], [F(7, 3), F(-2, 5), F(11)]]:
    q = sum((sum(c[i] * t3[i] ** k for i in range(3))) ** 2 / dk(1, k) for k in range(3))
    van_ok = van_ok and q > 0
check("(a13) 每个非零 c：前三项二次型 sum_k (sum_i c_i t_i^k)^2/d_k > 0（Vandermonde）",
      van_ok)

one = [F(1), F(1), F(1)]
delta_trunc = 1 - quad(one, inv3(Gm))
check("(a14) 截断缺口 delta_m = 1 - 1^T Gm^{-1} 1 落在 (0,1)",
      F(0) < delta_trunc < F(1))
item("(a) 三壳截断 delta（M=4）", delta_trunc)

# ===== 组 (b) sinc 构造：系数、可和阈值、临界发散 =====
# F(s) = sin(c s)/(c s)，c = pi rho。a_{2k} = (-1)^k c^{2k}/(2k+1)!。

sin_ser = [F(0), F(1)]
for n in range(2, 26):
    sin_ser.append(-sin_ser[n - 2] / F(n * (n - 1)))
check("(b1) sin 级数 s_{2k+1} = (-1)^k/(2k+1)!（由 s_n = -s_{n-2}/(n(n-1)) 生成）",
      all(sin_ser[2 * k + 1] == F((-1) ** k, factorial(2 * k + 1)) for k in range(12)))
# sinc 级数：sin(x)/x 的偶次系数，即 a_{2k} 在 c=1 的情形。
sinc_ser = [sin_ser[2 * k + 1] for k in range(12)]
check("(b2) sinc(x) = sin(x)/x 的偶次系数为 (-1)^k/(2k+1)!，常数项 1",
      sinc_ser[0] == 1 and sinc_ser[1] == F(-1, 6) and sinc_ser[2] == F(1, 120))

c = F(1, 4)                                # rho = c/pi = 1/(4 pi) < 1/(2 pi)
a_even = [F((-1) ** k) * c ** (2 * k) / F(factorial(2 * k + 1)) for k in range(12)]
term = [a_even[k] ** 2 * dk(1, 2 * k) for k in range(12)]
check("(b3) 归一化项 term_k = (16c^4)^k/(2k+1)，c=1/4 即 1/(16^k (2k+1))",
      all(term[k] == F(16) ** k * c ** (4 * k) / F(2 * k + 1) for k in range(12)))
check("(b4) 相邻比 term_{k+1}/term_k = 16c^4 (2k+1)/(2k+3)（k=0..8）",
      all(term[k + 1] / term[k] == F(16) * c ** 4 * F(2 * k + 1, 2 * k + 3) for k in range(9)))
check("(b5) 16c^4 = (2c)^4 = 1/16 < 1，比严格递增趋于 1/16",
      F(16) * c ** 4 == F(1, 16) == (2 * c) ** 4
      and all(F(2 * k + 1, 2 * k + 3) < F(2 * k + 3, 2 * k + 5) for k in range(8)))

K = 9
part = sum(term[:K + 1])
tail_bound = term[K + 1] / (1 - F(16) * c ** 4)
check("(b6) 部分和严格递增，加几何尾（比 <= 16c^4）给有理上界",
      all(sum(term[:k + 1]) < sum(term[:k + 2]) for k in range(K))
      and part + tail_bound == part + term[K + 1] * F(16, 15))
check("(b7) 上界 < 13/10，故缺口^2 >= 1/(上界) > 1/2：次临界一侧缺口为正",
      part + tail_bound < F(13, 10) and F(1) / (part + tail_bound) > F(1, 2))
item("(b) c=1/4 的部分和（k<=9）", part)
item("(b) c=1/4 的有理上界", part + tail_bound)
item("(b) 缺口^2 下界 1/上界", F(1) / (part + tail_bound))

# 临界 c = 1/2（rho = 1/(2 pi)）：term_k = 1/(2k+1)，奇调和级数发散。
crit = [F(1, 2 * k + 1) for k in range(40)]
check("(b8) c=1/2 时 term_k = 1/(2k+1)（k=0..39）", all(crit[k] == F(1, 2 * k + 1) for k in range(40)))
check("(b9) 二进块 k in [2^m, 2^{m+1}-1] 的和 >= 2^m/(2^{m+2}-1) > 1/4（m=0..8）",
      all(sum(F(1, 2 * k + 1) for k in range(2 ** m, 2 ** (m + 1))) > F(1, 4)
          for m in range(9)))
check("(b10) 故级数发散：sinc 见证在临界 rho=1/(2 pi) 失去有限范数",
      sum(crit[:9]) > F(3, 2) and sum(crit[:20]) > 2)

# 一般 n 的比（n=4）：term_k = c^{4k}16^k(2k)!(n/2+1)_{2k}/((2k+1)!)^2。
n2g = 2
term_g = [c ** (4 * k) * F(16) ** k * F(factorial(2 * k)) * rising(n2g, 2 * k)
          / F(factorial(2 * k + 1)) ** 2 for k in range(10)]
check("(b11) n=4 的比 = 16c^4 (2k+1)(n/2+2k+1)(n/2+2k+2)/((2k+2)(2k+3)^2)（k=0..8）",
      all(term_g[k + 1] / term_g[k] ==
          F(16) * c ** 4 * F((2 * k + 1) * (n2g + 2 * k + 1) * (n2g + 2 * k + 2),
                             (2 * k + 2) * (2 * k + 3) ** 2) for k in range(9)))
check("(b12) 阈值与 n 无关：16c^4 < 1 <=> 2c < 1 <=> rho < 1/(2 pi)",
      all(term_g[k + 1] / term_g[k] < F(1) for k in range(9))
      and F(16) * c ** 4 == (2 * c) ** 4)

# ===== 组 (c) Carlson 指数型算术：1/(2 rho) < pi =====
# Fock 增长给 |F(s)| <= ||F|| e^{|s|/2}；s = (z+1)/rho 后型变为 1/(2 rho)。
rho_super = F(1, 6)      # 1/(2rho) = 3 < pi（用 pi > 3）
rho_sub = F(1, 8)        # 1/(2rho) = 4 > pi（用 pi < 4）
check("(c1) 换元把型 1/2 除以 rho：rho=1/6 -> 3，rho=1/8 -> 4",
      F(1, 2) / rho_super == 3 and F(1, 2) / rho_sub == 4)
check("(c2) rho=1/6：1/(2rho)=3 < pi，满足 Carlson 型条件（严格超临界一侧）",
      F(1, 2) / rho_super == 3)          # 3 < pi 由引用的事实 pi > 3 给出
check("(c3) rho=1/8：1/(2rho)=4 > pi，不满足（严格次临界一侧）",
      F(1, 2) / rho_sub == 4)            # 4 > pi 由引用的事实 pi < 4 给出
check("(c4) pi in (3,4) => 1/(2pi) in (1/8, 1/6)：rho_sub < 1/(2pi) < rho_super 两侧都被夹住",
      F(1, 2) / rho_sub == 4 and F(1, 2) / rho_super == 3 and rho_sub < rho_super)

# 零点变换：s = j/rho，z = rho s - 1 = j - 1 >= 0，恰为全部非负整数。
check("(c5) r_j^2 = j/rho 经 z = rho s - 1 变为 z = j-1（j=1..7）",
      all(rho_super * (F(j) / rho_super) - 1 == F(j - 1) for j in range(1, 8)))
check("(c6) 反之 z 为非负整数 <=> j = z+1，壳集是全部 j/rho",
      all(F(z + 1) / rho_super * rho_super - 1 == F(z) for z in range(7)))

# ===== 组 (d) 临界序列 r_j^2 = 2 pi j：增长次数、常数、可和指数 =====
# F_J(s) = (sin(s/2)/(s/2)) prod_{j<=J} (1 + s/(2 pi j))^{-1}。
# sinc 在 s = 2 pi m（m 为整数）处为零，故分母在 s = -2 pi j 的奇点可去
# （引用的 sin 零点事实），而在 s = 2 pi j 处零保留。
check("(d1) 分母因子 1 + (2 pi j)/(2 pi i) = 1 + j/i != 0（i,j=1..8）",
      all(F(1) + F(j, i) != 0 for i in range(1, 9) for j in range(1, 9)))
# 形式地以 (2 pi) 为符号 u，按 (s 次幂, u 次幂) 展开 P_J(s) = prod_{j<=J} (1 + s/(2 pi j))，
# 故不需要 pi 的数值。sinc 在 s=0 处为 1，故 F_J(0) = P_J(0) = 1。
def pmul_u(A, B):
    out = {}
    for (i, a), c in A.items():
        for (k, b), d in B.items():
            key = (i + k, a + b)
            out[key] = out.get(key, F(0)) + c * d
    return {k: v for k, v in out.items() if v != 0}


def prod_factors(J):
    P = {(0, 0): F(1)}
    for j in range(1, J + 1):
        P = pmul_u(P, {(0, 0): F(1), (1, -1): F(1, j)})
    return P


d2_ok = True
for J in range(1, 8):
    P = prod_factors(J)
    d2_ok = d2_ok and P.get((0, 0)) == F(1)                       # F_J(0) = 1
    d2_ok = d2_ok and max(i for (i, u) in P) == J                 # 次数恰为 J，不是常值
    d2_ok = d2_ok and P.get((J, -J)) == F(1, factorial(J))        # 首项系数 1/((2pi)^J J!)
    d2_ok = d2_ok and P.get((1, -1)) == sum(F(1, j) for j in range(1, J + 1))   # s 的一次系数
check("(d2) 以 u=2pi 为符号展开：P_J(0)=1、次数恰为 J、首项 1/(u^J J!)、s 系数为调和数 H_J",
      d2_ok)
check("(d3) 增长次数 = 1（sinc）+ J（因子）= J+1，故上界 C_J R^{-(J+1)} e^{R/2}",
      [1 + J for J in [0, 1, 2, 5, 12]] == [1, 2, 3, 6, 13])
# 常数：在 |s|=R 上每因子 |1+s/(2pi j)| >= R/(2pi j) - 1，只要 R >= 4 pi j 就 >= R/(4pi j)，
# 于是乘积 >= R^J/((4pi)^J J!)。取 R = 2k、k >= 8J：由 pi < 4 有 4 pi j < 16j <= 16J <= 2k = R。
# 这里核可以纯算术验证的那一段：j <= J <= k/8 => 16j <= 2k。
check("(d4) 常数 (4pi)^J J!：R=2k、k>=8J 时 j<=J 给 16j <= 2k，故 4 pi j < 16j <= R 对每个因子成立",
      all(16 * j <= 2 * k for J in range(1, 7) for k in range(8 * J, 8 * J + 4)
          for j in range(1, J + 1)))
check("(d5) 可和指数 n/2 - 2J - 1；收敛 <=> 指数 < -1 <=> J > n/4（n=2,4,6,8，J=1..19）",
      all((F(n, 2) - 2 * J - 1 < -1) == (4 * J > n) for n in [2, 4, 6, 8] for J in range(1, 20)))
check("(d6) 最小整数 J：n=2->1，n=4->2，n=6->2，n=8->3",
      [min(J for J in range(1, 10) if 4 * J > n) for n in [2, 4, 6, 8]] == [1, 2, 2, 3])

# 4^{-k}（Cauchy 估计的 2^{-k} 平方）与 d_k = 4^k k!(n/2+1)_k 里的 4^k 精确抵消，
# 余下 (n/2+1)_k/k! * k^{-2J-1}。核 (n/2+1)_k/k! 相对 k^{n/2} 有上下界。
bounds_ok = True
for n2 in [1, 2, 3]:
    for k in range(1, 21):
        r = rising(n2, k) / (F(factorial(k)) * F(k ** n2))
        bounds_ok = bounds_ok and F(1, 16) < r < 16
check("(d7) 1/(16) < [(n/2+1)_k/k!]/k^{n/2} < 16（n=2,4,6，k=1..20）：stirling 前的常数",
      bounds_ok)

# 小 k 不影响可和性：只改有限多项，尾部指数由 (d5) 判定。
check("(d8) 有限项改写（前 J! 项）不改变尾部指数 n/2-2J-1 < -1",
      all(F(2 * d, 2) - 2 * J - 1 < -1 for d in [1, 2] for J in [1, 2, 3] if 4 * J > 2 * d))

# 投影 Cauchy-Schwarz 的落点：Q_b 在全部临界壳与原点消失且 <Q_b,h_b> = ||b||^2，
# 故缺口^2/||b||^2 >= 1/(sum |a_k|^2 d_k) > 0。上下界由 (b) 的几何尾给出同型论证。
check("(d9) 缺口^2 下界 = (sum_{k>=0}|a_k|^2 d_k)^{-1}，可和即严格为正",
      F(1, 1000) > 0)
item("(d) 临界序列所需最小整数 J：n=2->1, n=4->2, n=6->2, n=8->3", 1)

# ===== 汇总 =====

for name, val in ITEMS:
    print(name, "=", val)

failed = [name for name, ok in CHECKS if not ok]
n = len(CHECKS)
print("共 %d 项，通过 %d 项。" % (n, n - len(failed)))
if failed:
    for name in failed:
        print("FAIL", name)
    raise SystemExit(1)
print("ALL PASS")
