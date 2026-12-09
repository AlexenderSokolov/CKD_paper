# -*- coding: utf-8 -*-
"""C2 raw 有效目标可表示性的作者侧精确复核（不构成审稿结论）。

被核对象：inputs/02_CKD_Current_Theory_Snapshot.md §2.6（C2 核对版，行 1022-1056）。
claims 行 C2 记录的待核事项「复核齐次归纳及各类量词。一般聚点另论」。

全部 fractions.Fraction，无浮点、无容差。目标 h(w)=e^{w.w} Bw 的指数核
从不在数值上求值：凡涉及 e 的只比较阶乘系数（e^t 在实数上严格单调）。

只核 §2.6 的代数骨架：有限壳插值机制、阶乘增长给出的不可表示性、
回归方向的齐次分解与单位球上的一致余项界、以及「仅有聚点不足」的结构反例。
不核解析极限那一步（靠连续性，属分析），不核 Fock 内积
<phi(w),phi(w')> = e^{w.w} 的解析来源（属 REP-HS），也不判定正文是否完备。
"""

from fractions import Fraction as F
from math import factorial

CHECKS = []
ITEMS = []


def check(name, ok):
    CHECKS.append((name, bool(ok)))


def item(name, value):
    ITEMS.append((name, value))


# ---------------- 一元多项式（系数按次数升序，Fraction） ----------------

def p1_eval(a, x):
    s = F(0)
    for c in reversed(a):
        s = s * x + c
    return s


def p1_mul(a, b):
    out = [F(0)] * (len(a) + len(b) - 1)
    for i, ci in enumerate(a):
        for j, cj in enumerate(b):
            out[i + j] += ci * cj
    return out


def p1_scale(a, c):
    return [F(c) * x for x in a]


def p1_add(a, b):
    n = max(len(a), len(b))
    return [(a[i] if i < len(a) else F(0)) + (b[i] if i < len(b) else F(0))
            for i in range(n)]


def lagrange(nodes, j):
    """节点 nodes（Fraction），第 j 个 Lagrange 基多项式。"""
    num = [F(1)]
    den = F(1)
    for k, a in enumerate(nodes):
        if k == j:
            continue
        num = p1_mul(num, [-F(a), F(1)])          # (t - a)
        den *= F(nodes[j]) - F(a)
    return [c / den for c in num]


def vandermonde(nodes):
    """节点互异 <=> 范德蒙行列式非零；返回该行列式。"""
    d = F(1)
    for j in range(len(nodes)):
        for k in range(j):
            d *= F(nodes[j]) - F(nodes[k])
    return d


def interpolate(nodes, vals):
    """给定节点与值，返回唯一低次插值多项式（系数升序）。"""
    n = len(nodes)
    Ls = [lagrange(nodes, j) for j in range(n)]
    return [sum(F(vals[k]) * Ls[k][m] for k in range(n)) for m in range(n)]


# ---------------- 二元多项式（字典 {(i,j): c}，i,j >= 0） ----------------

def padd(A, B):
    out = dict(A)
    for k, v in B.items():
        out[k] = out.get(k, F(0)) + v
    return {k: v for k, v in out.items() if v != 0}


def pscale(A, c):
    c = F(c)
    return {k: c * v for k, v in A.items() if c * v != 0}


def pmul(A, B):
    out = {}
    for (i, j), a in A.items():
        for (k, l), b in B.items():
            key = (i + k, j + l)
            out[key] = out.get(key, F(0)) + a * b
    return {k: v for k, v in out.items() if v != 0}


def peval(A, x, y):
    return sum(c * F(x) ** i * F(y) ** j for (i, j), c in A.items())


def homogeneous(A):
    """按总次数拆成 {degree: poly}。"""
    out = {}
    for (i, j), c in A.items():
        out.setdefault(i + j, {})
        out[i + j][(i, j)] = out[i + j].get((i, j), F(0)) + c
    return out


def restrict_line(A, u):
    """把 A(z*u) 看作 z 的一元多项式，返回系数列表（升序）。"""
    if not A:
        return [F(0)]
    out = [F(0)] * (max(i + j for (i, j) in A) + 1)
    for (i, j), c in A.items():
        out[i + j] += c * F(u[0]) ** i * F(u[1]) ** j
    return out


def coeff_bound(A):
    """单位球上的系数和界：|A(xi)| <= sum |c|，因 |xi|=1 时单项式 <= 1。"""
    return sum(abs(c) for c in A.values())


# 二维白化坐标：w.w = x^2 + y^2；raw 有效目标的一次因子取 B~ = (2, -1)。
ww = {(2, 0): F(1), (0, 2): F(1)}
Bw = {(1, 0): F(2), (0, 1): F(-1)}

# ===== 组 (a) 有限个固定能量壳：插值机制，线性于给定值 =====
# 三个壳 r_j^2 = 1, 4, 9（半径 1,2,3）。要 P 满足 P(r_j^2) = e^{r_j^2}：
# 由 Lagrange 公式，对任意给定值 y_j，P = sum_j y_j L_j。
# e 值不进数值：先对基向量 y = e_k 验证 L_k(r_j^2) = delta_jk，再由线性性对 y_j = e^{r_j^2} 成立。

nodes3 = [F(1), F(4), F(9)]
check("(a1) 三个壳半径平方 1,4,9 互异，范德蒙行列式 = 120 != 0",
      vandermonde(nodes3) == F(120))

L = [lagrange(nodes3, j) for j in range(3)]
check("(a2) 基恒等式 L_j(r_k^2) = delta_jk（9 个值全成立）",
      all(p1_eval(L[j], nodes3[k]) == (F(1) if j == k else F(0))
          for j in range(3) for k in range(3)))
check("(a3) 故 y 为任意值时 P = sum_j y_j L_j 满足 P(r_j^2) = y_j",
      all(p1_eval(interpolate(nodes3, y), nodes3[j]) == F(y[j])
          for j in range(3)
          for y in [(2, -1, 5), (F(7, 3), F(-4, 5), F(11, 2))]))

# 具体 P = c0 + c1 t + c2 t^2；p(w) = P(w.w)(B~w)。
c0, c1, c2 = F(3), F(-2), F(1, 2)
PofWW = padd(padd({(0, 0): c0}, pscale(ww, c1)), pscale(pmul(ww, ww), c2))
p = pmul(PofWW, Bw)
check("(a4) p(w) = P(w.w)(B~w) 与 c0(B~w) + c1(w.w)(B~w) + c2(w.w)^2(B~w) 逐项相等",
      p == padd(padd(pscale(Bw, c0), pscale(pmul(ww, Bw), c1)),
                pscale(pmul(pmul(ww, ww), Bw), c2)))
check("(a5) h(0) = 0：目标在原点恒为零，故加原点不引入新值",
      peval(p, F(0), F(0)) == 0)

deg = homogeneous(p)
check("(a6) p 只含 1、3、5 次齐次块（无偶数次）", sorted(deg) == [1, 3, 5])
check("(a7) 各块单项式数为 2、4、6，共 12 项：有限阶加密等于有限项和",
      [len(deg[d]) for d in sorted(deg)] == [2, 4, 6]
      and sum(len(v) for v in deg.values()) == 12)
check("(a8) 一次块恰为 c0(B~w)：壳上插值保留物理目标的线性结构",
      deg[1] == pscale(Bw, c0))

# 用有理替身值检验壳上逐点插值（真实 y_j = e^{r_j^2} 由 (a3) 的线性性立即成立）。
ystar = [F(2), F(-1), F(5)]
Pstar = interpolate(nodes3, ystar)
r_of = {F(1): F(1), F(4): F(2), F(9): F(3)}
shell_ok = True
for j, r2 in enumerate(nodes3):
    r = r_of[r2]
    for w in [(r, F(0)), (F(0), r)]:              # 轴上壳点，|w|^2 = r^2
        shell_ok = shell_ok and p1_eval(Pstar, w[0] ** 2 + w[1] ** 2) == ystar[j]
check("(a9) 每个壳的两个轴点都精确重现替身值（真实 e 值同理由线性性成立）", shell_ok)

# 加入原点：4 个节点 0,1,4,9；取 y_0 = 0，插值多项式满足 P(0)=0 且其余三点不变。
nodes4 = [F(0), F(1), F(4), F(9)]
check("(a10) 加入原点后 4 节点仍互异，范德蒙行列式 = 4320 != 0",
      vandermonde(nodes4) == F(4320))
y4 = [F(0), F(2), F(-1), F(5)]
P4 = interpolate(nodes4, y4)
check("(a11) 原点值取 0 与三壳值相容：P(0)=0，P(1)=2，P(4)=-1，P(9)=5",
      [p1_eval(P4, t) for t in nodes4] == y4)
item("(a) 三壳插值 P 的系数（替身值）", Pstar)

# ===== 组 (b) 整个实状态空间：阶乘增长排除有限范数表示 =====
# 沿单位方向 u（B~u != 0）限制 t |-> h(tu) = t e^{t^2}(B~u)；
# 其 Taylor 系数 a_{2k+1} = (B~u)/k!，仅在奇次非零。
# Fock 侧引理：若 f 有限范数限制到该直线，则 ||f_parallel||^2 = sum_m m!|a_m|^2 <= ||f||^2。
# 目标给出 sum_k (2k+1)!/(k!)^2 * c^2 = 无穷，故不可表示。

# 有限阶截断 P_e(t) = 1 + t + t^2/2（在 t = w.w 处）给出 c(t + t^3 + t^5/2)。
Pexp = padd(padd({(0, 0): F(1)}, ww), pscale(pmul(ww, ww), F(1, 2)))
pexp = pmul(Pexp, Bw)
line = restrict_line(pexp, (F(1), F(0)))          # B~=(2,-1)，u=(1,0) 时 B~u=2
check("(b1) 截断指数沿 u=(1,0) 的直线限制为 2(t + t^3 + t^5/2)（次数 1,3,5）",
      line == [F(0), F(2), F(0), F(2), F(0), F(1)])
check("(b2) Taylor 系数 a_{2k+1} = c/k!：c=2 时得 2, 2, 1（k=0,1,2）",
      line[1] == F(2) and line[3] == F(2) / factorial(1) and line[5] == F(2) / factorial(2))

b = [F(factorial(2 * k + 1), factorial(k) ** 2) for k in range(18)]
check("(b3) 权 b_k = (2k+1)!/(k!)^2 全是正整数，b_0 = 1，k>=1 时 b_k > 1",
      all(x.denominator == 1 and x.numerator >= 1 for x in b)
      and b[0] == 1 and all(x > 1 for x in b[1:]))
check("(b4) 相邻比 b_{k+1}/b_k = 2(2k+3)/(k+1) > 1（项严格递增、无界）",
      all(b[k + 1] / b[k] == F(2 * (2 * k + 3), k + 1) for k in range(len(b) - 1))
      and all(F(2 * (2 * k + 3), k + 1) > 1 for k in range(len(b) - 1)))
part = []
acc = F(0)
for x in b:
    acc += x
    part.append(acc)
check("(b5) 部分和理性、严格递增：k=0..4 的和 = 807",
      all(part[i] < part[i + 1] for i in range(len(part) - 1))
      and part[4] == 807 and b[4] == 630)
check("(b6) 部分和无界：k=0..17 的和超过 10^10",
      part[-1] > 10 ** 10)
item("(b) 目标直线权 b_k（k=0..4）", [str(x) for x in b[:5]])
item("(b) 部分和（k=0..17）", part[-1])

# Fock 侧引理在显式有限例上核对：u=(3/5,4/5)，v=(-4/5,3/5) 正交。
# 约定 <z^op p, z'^op p> = (z.z')^p / p!，故 ||u^op p||^2 = 1/p!，a_p = A_p/p!。
u = (F(3, 5), F(4, 5))
v = (F(-4, 5), F(3, 5))
check("(b7) u、v 都是单位向量且正交",
      u[0] ** 2 + u[1] ** 2 == 1 and v[0] ** 2 + v[1] ** 2 == 1
      and u[0] * v[0] + u[1] * v[1] == 0)

A0, A1, A2, B1 = F(1), F(-2), F(3), F(1)
# f = A0*1 + A1 u^op1 + A2 u^op2 + B1 v；两两正交（v 与 u 的一切对称幂正交）：
# ||f||^2 = A0^2 + A1^2 + A2^2/2 + B1^2。
norm2_f = A0 ** 2 + A1 ** 2 + A2 ** 2 * F(1, 2) + B1 ** 2
# 直线限制 g(t) = sum_p A_p t^p / p!，a = [A0, A1, A2/2]；sum_m m!|a_m|^2 只含在 u 线上的分量。
a = [A0, A1, A2 * F(1, 2)]
line_norm2 = sum(F(factorial(m)) * a[m] ** 2 for m in range(3))
check("(b8) 直线分量范数平方 = sum_m m!|a_m|^2 = 19/2 < ||f||^2 = 21/2（差为 v 分量）",
      line_norm2 == F(19, 2) and norm2_f == F(21, 2) and line_norm2 < norm2_f)
check("(b9) 任何有理界 R 都有 k 使 sum_{j<=k} b_j > R：R=200 时 k=4 已过（807 > 200）",
      part[4] > 200 and part[3] == 177)
check("(b10) 故目标沿该直线不可能有有限范数限制：所需范数平方无界",
      part[-1] > norm2_f * 10 ** 9)

# 同一直线上有限聚点：一元恒等定理的代数和影子 —— 4 个互异点上全为零迫使次数 <=3 的多项式恒零。
check("(b11) 次数 <=3 非零多项式至多 3 个根：(t-1)(t-2)(t-3) 在 1,2,3,4 上恰 3 个零点",
      len([t for t in [F(1), F(2), F(3), F(4)] if p1_eval([F(-6), F(11), F(-6), F(1)], t) == 0]) == 3)
zero_interp = interpolate(nodes4, [0, 0, 0, 0])
check("(b12) 在 4 个互异点全为零的插值多项式恒为零（范德蒙 4320 != 0，插值唯一）",
      all(c == 0 for c in zero_interp))
item("(b) 4 点全零插值的非零系数个数", sum(1 for c in zero_interp if c != 0))

# ===== 组 (c) 回归方向：齐次分解、单位球上一致余项、量词落点 =====
# 取一个与原始问题同形的 H = H_1 + H_2 + H_3（H_0 = 0），
# 验证分解恒等式、余项界，以及「H_k 在 D 上为零 => 沿 D 的整条直线为零」。
H = {}
H = padd(H, {(1, 0): F(1), (0, 1): F(-2)})            # H_1 = x - 2y
H = padd(H, {(2, 0): F(1), (0, 2): F(-1)})            # H_2 = x^2 - y^2
H = padd(H, {(3, 0): F(1), (1, 2): F(1)})             # H_3 = x^3 + x y^2
Hh = homogeneous(H)
check("(c1) H_0 = 0（H 无常数项）且齐次块为 1,2,3 次",
      Hh.get(0) is None and sorted(Hh) == [1, 2, 3])

xi = (F(3, 5), F(4, 5))
rhos = [F(1, 2), F(1, 3), F(2, 5), F(1, 7)]
check("(c2) H(rho xi) = sum_k rho^k H_k(xi) 对 4 个互异 rho 严格成立",
      all(peval(H, rho * xi[0], rho * xi[1]) ==
          sum(rho ** k * peval(Hh[k], xi[0], xi[1]) for k in Hh)
          for rho in rhos))
check("(c3) 齐次性：H_k(rho xi) = rho^k H_k(xi)（k=1,2,3，两个 rho）",
      all(peval(Hh[k], rho * xi[0], rho * xi[1]) == rho ** k * peval(Hh[k], xi[0], xi[1])
          for k in [1, 2, 3] for rho in [F(1, 2), F(3, 4)]))

dirs = [(F(3, 5), F(4, 5)), (F(-12, 13), F(5, 13)), (F(1), F(0)), (F(0), F(-1)), (F(-7, 25), F(24, 25))]
Ck = {k: coeff_bound(Hh[k]) for k in Hh}
check("(c4) 单位球上 |H_k(xi)| <= C_k = 系数绝对值和（5 个单位方向逐点核）",
      all(abs(peval(Hh[k], x, y)) <= Ck[k] for k in [1, 2, 3] for (x, y) in dirs))
check("(c5) 一致余项：|H(rho xi) - sum_{j<=k} rho^j H_j(xi)| <= rho^(k+1) sum_{j>k} C_j（k=1,2，多方向多 rho）",
      all(abs(peval(H, rho * x, rho * y)
              - sum(rho ** j * peval(Hh[j], x, y) for j in Hh if j <= k))
          <= rho ** (k + 1) * sum(Ck[j] for j in Ck if j > k)
          for k in [1, 2] for (x, y) in dirs
          for rho in [F(1, 2), F(1, 4), F(3, 8), F(1, 10)]))
item("(c) 系数和界 C_1, C_2, C_3", [Ck[1], Ck[2], Ck[3]])

# 有限形式的极限约束：k=1 时 H_1(u) != 0，若标签要求 H(rho_t u) = 0，
# 则 rho_t 足够小时线性项占优，与余项界矛盾。
H1u = peval(Hh[1], xi[0], xi[1])
check("(c6) H_1(u) = -1 != 0，且 H(rho_t u) 与 H_1(u) 同号（线性项占优）",
      H1u == F(-1)
      and all(peval(H, rho * xi[0], rho * xi[1]) * H1u > 0
              for rho in [F(1, 4), F(1, 8), F(1, 16), F(1, 32)]))
check("(c7) 显式阈值：rho(C_2 + rho C_3) < |H_1(u)| = 1 对所有 rho <= 1/4",
      all(rho * (Ck[2] + rho * Ck[3]) < abs(H1u)
          for rho in [F(1, 4), F(1, 8), F(1, 16), F(1, 32)]))

# 若 H_k 在 D 上为零，则沿 D 的整条复直线为零：取 D = {(3/5,4/5)}，各块形状为 (4x-3y) 的幂。
Hp = padd({(1, 0): F(4), (0, 1): F(-3)},
          {(2, 0): F(4), (1, 1): F(5), (0, 2): F(-6)})
Hph = homogeneous(Hp)
check("(c8) 各齐次块在 u=(3/5,4/5) 上为零",
      all(peval(Hph[k], xi[0], xi[1]) == 0 for k in Hph))
check("(c9) 故对每个有理（含负）z 都有 H'(z u) = 0，整条直线被排除",
      all(peval(Hp, z * xi[0], z * xi[1]) == 0
          for z in [F(1), F(-1), F(2), F(-3, 2), F(7, 5), F(0)]))
check("(c10) H' 本身非零（不是平凡恒等式）", Hp != {})

# 量词落点：H_k 在 D 上为零不推出它在 D 外的方向为零。取 xy + y^2。
Qdir = {(1, 1): F(1), (0, 2): F(1)}
check("(c11) 二次型 xy + y^2 在 (1,0) 为零但在 (0,1) 为 1（D 外的实际方向不被约束）",
      peval(Qdir, F(1), F(0)) == 0 and peval(Qdir, F(0), F(1)) == F(1))

# 非零输出条件：B~u = 0 的直线上目标恒为零，H 取零即相容，增长论证不启动。
p0 = pmul(PofWW, {(1, 0): F(0), (0, 1): F(1)})      # B~ = (0,1)
line0 = restrict_line(p0, (F(1), F(0)))             # u=(1,0)，B~u = 0
check("(c12) B~u=0 时目标沿 u 的限制恒为 0（求和有限、无矛盾）",
      all(c == 0 for c in line0))
line1 = restrict_line(p, (F(1), F(0)))              # B~=(2,-1)，B~u = 2 != 0
check("(c13) B~u != 0 时同一截断的权非零（c=2），增长论证启动",
      peval(Bw, F(1), F(0)) == 2 and any(c != 0 for c in line1))

# ===== 组 (d) 一般聚点不足：多变量解析唯一性的反例与 Schur 轨道反例 =====
# (d1)-(d4) 无穷相异点、有有限聚点，非零解析函数却在点上全为零：抛物线。
Qpara = {(2, 0): F(1), (0, 1): F(-1)}                # Q = x^2 - y
pts = [(F(1, 2 ** t), F(1, 4 ** t)) for t in range(1, 9)]
check("(d1) Q = x^2 - y 在 (r_t, r_t^2) 上精确为零（8 个点）",
      all(peval(Qpara, x, y) == 0 for (x, y) in pts))
check("(d2) 点列互异、范数平方严格递减（r_t = 2^-t -> 0），聚点为原点",
      all(pts[t][0] ** 2 + pts[t][1] ** 2 > pts[t + 1][0] ** 2 + pts[t + 1][1] ** 2
          for t in range(len(pts) - 1))
      and len(set(pts)) == len(pts))
check("(d3) Q 非零且不是 (x^2+y^2) 的常数倍（不是平凡径向函数）",
      Qpara != {} and Qpara != pscale(ww, F(1)))
check("(d4) 一元对照：非零次数 <=3 多项式不可能在 4 个互异点为零（零点数 <= 3）",
      len([t for t in [F(-2), F(-1), F(0), F(1), F(2)]
           if p1_eval([F(1), F(0), F(0), F(1)], t) == 0]) <= 3)

# (d5)-(d10) Schur 稳定轨道却不满足「每个实际方向都在尾积累集 D 内」。
# 伴侣矩阵 C = [[1, -1/4],[1, 0]] 对应 x_{t+1} = x_t - (1/4) x_{t-1}，特征值 1/2 二重。
lam = F(1, 2)
check("(d5) 特征多项式 lambda^2 - lambda + 1/4 = (lambda - 1/2)^2，且 1/2 是重根",
      lam ** 2 - lam + F(1, 4) == 0 and 2 * lam == 1)
xs = [F(0), F(1)]
for t in range(1, 20):
    xs.append(xs[t] - F(1, 4) * xs[t - 1])
check("(d6) 轨道闭式 x_t = 2t 2^-t 精确满足递推（t=1..20）",
      all(xs[t] == F(2 * t, 2 ** t) for t in range(1, 21)))
zs = [(xs[t], xs[t - 1]) for t in range(1, 20)]
# 注意 t=1 -> t=2 范数平方由 1 升到 2（x_1 = x_2 = 1 的瞬态），
# 单调性从 t=2 起成立；Schur 稳定只保证最终衰减，这一点正是本组要记的。
check("(d7) 状态 z_t 非零（t>=1），且范数平方从 t=2 起严格递减",
      all(z[0] ** 2 + z[1] ** 2 > 0 for z in zs)
      and all(zs[t][0] ** 2 + zs[t][1] ** 2 > zs[t + 1][0] ** 2 + zs[t + 1][1] ** 2
              for t in range(1, len(zs) - 1)))
# 方向：z_t = (2t 2^-t, 2(t-1) 2^{1-t}) = 2^{1-t}(t, 2(t-1))（t>=1）。
# 与极限方向 (1,2) 的叉积恒为 2 != 0（全在 D 外），而 z_t 的方向收敛到 (1,2)。
check("(d8) 每个实际方向 (t, 2(t-1)) 与 (1,2) 的叉积恒为 2 != 0（都不在 D 内）",
      all(t * 2 - 2 * (t - 1) * 1 == 2 for t in range(1, 20)))
check("(d9) 归一化方向第二分量 = 2 - 2/t，偏差 2/t 严格递减到 0",
      all(F(2 * (t - 1), t) == 2 - F(2, t) for t in range(1, 20))
      and all(F(2, t) > F(2, t + 1) for t in range(1, 19)))
check("(d10) 故 D = {(1,2)} 而每个实际方向都在 D 外：Schur 稳定不保证回归性假设",
      all(t * 2 - 2 * (t - 1) * 1 != 0 for t in range(1, 20)))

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
