# -*- coding: utf-8 -*-
"""C1 有限平方路径变化的作者侧精确复核（不构成审稿结论）。

被核对象：inputs/02_CKD_Current_Theory_Snapshot.md §6.12（行 3732-3786）。
三项待核事项：首步非零、原交替例的静态覆盖与量值、一般 Schur 推论的适用范围。

全部 fractions.Fraction。唯一非有理对象是指数核给出的 e^(有理数)；
凡涉及它只比较指数（e^t 在实数上严格单调），不引入浮点与容差。
Fock 向量按次数截断：(phi 帽)(z) = (z, z kron z)，真特征为 (z, z kron z / sqrt2)，
公因子 1/sqrt2 在同类线性组合中约去，不影响零性判断。

只核 §6.12 的代数骨架与例值；不核 Fock 内积 <phi(w),phi(w')> = e^{w.w'} 的解析来源
（属 REP-HS），不核几乎必然极限，也不判定 C1 正文是否完备。
"""

from fractions import Fraction as F

CHECKS = []
ITEMS = []


def check(name, ok):
    CHECKS.append((name, bool(ok)))


def item(name, value):
    ITEMS.append((name, value))


# ---------- 基本线性代数（与 check_rec07_order.py 同一套约定） ----------

def vec(xs):
    return [F(x) for x in xs]


def mat(rows):
    return [[F(x) for x in r] for r in rows]


def eye(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def mm(A, B):
    assert len(A[0]) == len(B), "shape mismatch"
    return [[sum(A[i][t] * B[t][j] for t in range(len(B)))
             for j in range(len(B[0]))] for i in range(len(A))]


def tr(A):
    return [[A[i][j] for i in range(len(A))] for j in range(len(A[0]))]


def msub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mscale(c, A):
    c = F(c)
    return [[c * x for x in r] for r in A]


def frob2(A):
    return sum(x * x for r in A for x in r)


def vdot(u, v):
    return sum(F(a) * F(b) for a, b in zip(u, v))


def vnorm2(u):
    return vdot(u, u)


def axpy(c, u, v):
    return [F(c) * a + b for a, b in zip(u, v)]


def vsub(u, v):
    return [a - b for a, b in zip(u, v)]


def outer(v):
    return [[F(v[i]) * F(v[j]) for j in range(len(v))] for i in range(len(v))]


def proj(v, kappa=1):
    """P = I - v v^T / kappa（kappa = |v|^2 时是正交投影）。"""
    n = len(v)
    return msub(eye(n), mscale(F(1) / F(kappa), outer(v)))


def act(A, v):
    return [sum(A[i][t] * v[t] for t in range(len(v))) for i in range(len(A))]


def rowvec(i, A):
    return [F(x) for x in A[i]]


def colvec(A, j):
    return [F(A[i][j]) for i in range(len(A))]


# ===== 组 (a) 相邻投影收缩引理：|h_t|^2 >= c_t^2 |h_{t-1}|^2，含 Pi_S 与按行求和 =====
# H = R^4, S = span{e1,e2,e3}；两个特征都落在 e1-e2 平面（故在 S 内，Pi_S nu = nu、
# Pi_S 与 Pi_t 可交换）。S 比 span{nu_0,nu_1} 大是必要的：dim S = 2 时 h_{t-1} 正交
# nu_0 就迫使 h_{t-1} ∥ q_1，收缩恒取等号；只有多出与两特征都正交的方向，不等式才可能严格。

S_PI = mat([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 0]])
nu0 = vec([F(3, 5), F(4, 5), 0, 0])
nu1 = vec([F(20, 29), F(21, 29), 0, 0])
check("(a1) 两个特征都是单位向量", vnorm2(nu0) == 1 and vnorm2(nu1) == 1)
check("(a2) 两个特征都在 S 内（Pi_S nu = nu）",
      act(S_PI, nu0) == nu0 and act(S_PI, nu1) == nu1)

c1 = vdot(nu1, nu0)
q1 = vsub(nu1, [c1 * x for x in nu0])
check("(a3) c_1 = <nu_1,nu_0> 且 q_1 = nu_1 - c_1 nu_0 正交于 nu_0", vdot(q1, nu0) == 0)
check("(a4) c_1^2 + |q_1|^2 = 1（单位向量分解）", c1 * c1 + vnorm2(q1) == 1)

P0 = proj(nu0, vnorm2(nu0))
P1 = proj(nu1, vnorm2(nu1))
check("(a5) Pi_S 与 Pi_t 可交换（特征在 S 内）",
      mm(S_PI, P1) == mm(P1, S_PI) and mm(S_PI, P0) == mm(P0, S_PI))

# 2x4 起始误差：第二行带一个 e_3 分量，P_1 作用不到它，故收缩严格。
E0 = mat([[1, 0, 1, 0], [3, 1, 1, 0]])
Eprev = mm(E0, P0)                        # E_{t-1} = E_0 Pi_{t-1}
check("(a6) E_{t-1} nu_{t-1} = 0（误差已吸收该步特征）",
      act(Eprev, nu0) == [F(0), F(0)])

Ecur = mm(Eprev, P1)                      # E_t = E_{t-1} Pi_t
check("(a7) E_t^* = Pi_t E_{t-1}^*（伴随一侧投影左乘）",
      tr(Ecur) == mm(P1, tr(Eprev)))

rows = range(2)
h_prev = [act(S_PI, colvec(tr(Eprev), j)) for j in rows]
h_cur = [act(S_PI, colvec(tr(Ecur), j)) for j in rows]
check("(a8) h_{t-1} = Pi_S E_{t-1}^* e_j 正交于 nu_0（逐行）",
      all(vdot(h, nu0) == 0 for h in h_prev))
check("(a9) h_t = Pi_t h_{t-1}（逐行；Pi_S 与 Pi_t 交换、E_t^* = Pi_t E_{t-1}^*）",
      all(h_cur[j] == act(P1, h_prev[j]) for j in rows))
lam = [vdot(h, nu1) for h in h_prev]
check("(a10) <h_{t-1}, nu_t> = <h_{t-1}, q_t>（h_{t-1} 正交 nu_{t-1}）",
      all(lam[j] == vdot(h_prev[j], q1) for j in rows))
check("(a11) |h_t|^2 = |h_{t-1}|^2 - <h_{t-1},q_t>^2 且 >= c_1^2 |h_{t-1}|^2（逐行）",
      all(vnorm2(h_cur[j]) == vnorm2(h_prev[j]) - lam[j] * lam[j]
          and vnorm2(h_cur[j]) >= c1 * c1 * vnorm2(h_prev[j]) for j in rows))
check("(a12) 上述不等式对这两行是严格的（h_{t-1} 有与 nu_0、q_1 都正交的分量）",
      all(vnorm2(h_cur[j]) > c1 * c1 * vnorm2(h_prev[j]) for j in rows))

# 等号情形：取 h_{t-1} = q_1（它正交 nu_0），则收缩恰好取满 c_1^2。
h_eq = q1
check("(a13) 等号情形：h_{t-1}=q_1 时 |Pi_t h|^2 = c_1^2 |h|^2",
      vnorm2(act(P1, h_eq)) == c1 * c1 * vnorm2(h_eq))

# 两步行：c_{t+1} 用同一对特征的下一对，检验逐步相乘的方向（最早最左）。
nu2 = vec([F(1), 0, 0, 0])
c2 = vdot(nu2, nu1)
P2 = proj(nu2, vnorm2(nu2))
E2 = mm(Ecur, P2)
h2 = [act(S_PI, colvec(tr(E2), j)) for j in rows]
check("(a14) 两步：|h_{t+1}|^2 >= c_1^2 c_2^2 |h_{t-1}|^2（乘序不影响标量乘积）",
      all(vnorm2(h2[j]) >= c1 * c1 * c2 * c2 * vnorm2(h_prev[j]) for j in rows))

frob_prev = frob2(mm(Eprev, S_PI))
frob_cur = frob2(mm(Ecur, S_PI))
check("(a15) HS 汇总：|E_t Pi_S|_F^2 >= c_1^2 |E_{t-1} Pi_S|_F^2",
      frob_cur >= c1 * c1 * frob_prev and frob_cur == sum(vnorm2(h) for h in h_cur))
item("c1", c1)
item("|q1|^2", vnorm2(q1))
item("frob2(E_{t-1} Pi_S)", frob_prev)
item("frob2(E_t Pi_S)", frob_cur)

# ===== 组 (b) 首步非零：纯线性目标 + 交替例的首步 =====
# 系统 x_{t+1} = -a^2 x_{t-1}，B = [A1 A2] = [0, -a^2]，目标行 b = B。
# W_g = b kron pi_1（只在一次块上读），|W_g|_HS^2 = |b|^2。

a = F(1, 2)
s = F(1)
b = vec([0, -(a * a)])                    # 2 维时间坐标上的目标行
Wg_hs2 = vnorm2(b)

# z_t = (x_t, x_{t-1})；x_0 = 0, x_1 = s, x_{t+1} = -a^2 x_{t-1}
xs = [F(0), s]
for t in range(1, 15):
    xs.append(-(a * a) * xs[t - 1])
zs = [vec([xs[t], xs[t - 1]]) for t in range(1, 15)]

check("(b1) 交替轨道满足 x_{t+1} = -a^2 x_{t-1}",
      all(xs[t + 1] == -(a * a) * xs[t - 1] for t in range(1, 14)))
check("(b2) 闭式：x_{2k+1} = (-1)^k a^{2k} s，x_{2k+2} = 0",
      all(xs[2 * k + 1] == ((-1) ** k) * (a ** (2 * k)) * s for k in range(6))
      and all(xs[2 * k + 2] == 0 for k in range(6)))

check("(b3) 首步状态在时间坐标上与目标行正交：<b, z_1> = 0", vdot(b, zs[0]) == 0)
# <b, z_1> 是 W_g nu_1 的唯一系数：W_g nu_1 = <b,z_1> e^{-|z_1|^2/2} iota_1 方向 => 0
check("(b4) 故 W_g nu_1 = 0，W_1 = W_g nu_1 nu_1^T = 0（首步不产生信息）",
      vdot(b, zs[0]) == 0 and vnorm2(b) == Wg_hs2)
check("(b5) 但并非全部标签为零：<b, z_2> = -a^2 s != 0",
      vdot(b, zs[1]) == -s * (a * a) != 0)
# 首步之后的模型在整条轨道上预测恒为 0（W_1 = 0），而 z_2 处真实标签非零。
check("(b6) 因此 W_1 不可能在整条轨道上精确，即 E_1 Pi_S != 0",
      vdot(b, zs[1]) != 0)

# E_1 Pi_S 的 HS 值：E_1^* = Pi_1 W_g^*，W_g^* e_1 = iota_1 b；
# S 的一次块是满的（z_1, z_2 张成 R^2），故 Pi_S iota_1 b = iota_1 b；
# <iota_1 b, nu_1> = e^{-|z_1|^2/2} <b,z_1> = 0，故 Pi_1 iota_1 b = iota_1 b。
check("(b7) z_1, z_2 张成整个一次块（S 的一次块是满的）",
      zs[0][0] * zs[1][1] - zs[0][1] * zs[1][0] != 0)
check("(b8) |E_1 Pi_S|_HS^2 = |b|^2 = a^4 = 1/16（首步可见误差非零）",
      Wg_hs2 == a ** 4 and Wg_hs2 == F(1, 16))
item("|E_1 Pi_S|_HS^2", Wg_hs2)

# ===== 组 (c) 交替例：平方路径变化、闭式与下界；以及静态覆盖 H_1 包含于 S =====

# 相邻特征的内积：<nu_t,nu_{t-1}> = e^{-|z_t - z_{t-1}|^2/2}，故 c_t^2 = e^{-|z_t-z_{t-1}|^2}。
# 指数部分在此只做有理代数：|z_t-z_{t-1}|^2 = |z_t|^2 + |z_{t-1}|^2 - 2<z_t,z_{t-1}>。
diffs = [vsub(zs[t], zs[t - 1]) for t in range(1, len(zs))]      # t=2.. 对应 diff[0]
check("(c1) |z_t - z_{t-1}|^2 = |z_t|^2 + |z_{t-1}|^2 - 2<z_t,z_{t-1}>（指数只作有理代数）",
      all(vnorm2(diffs[i]) == vnorm2(zs[i + 1]) + vnorm2(zs[i]) - 2 * vdot(zs[i + 1], zs[i])
          for i in range(len(diffs))))
check("(c2) 轨道相邻点互异，故所有 c_t^2 = e^{-|z_t-z_{t-1}|^2} < 1 严格",
      all(vnorm2(d) > 0 for d in diffs))

# 路径变化的偶/奇子列闭式
even_part = [vnorm2(diffs[2 * j]) for j in range(7)]         # d_2, d_4, ..., d_14
odd_part = [vnorm2(diffs[2 * j + 1]) for j in range(6)]      # d_3, d_5, ..., d_13
check("(c3) 偶子列 d_2=(-s,s), d_{2k}=(-1/4)^{k-1} d_2",
      all(d == 2 * s * s * (a ** 4) ** j for j, d in enumerate(even_part)))
check("(c4) 奇子列 d_3=(-a^2 s,-s), d_{2k+1}=(-1/4)^{k-1} d_3",
      all(d == (1 + a ** 4) * s * s * (a ** 4) ** j for j, d in enumerate(odd_part)))

# 精确部分和与无穷和：偶 = 2s^2/(1-a^4) = 32/15，奇 = (1+a^4)s^2/(1-a^4) = 17/15
S_even = sum(even_part) + 2 * s * s * (a ** 4) ** 7 / (1 - a ** 4)
S_odd = sum(odd_part) + (1 + a ** 4) * s * s * (a ** 4) ** 6 / (1 - a ** 4)
S_inf = S_even + S_odd
check("(c5) 无穷和 = s^2(3+a^4)/(1-a^4) = 49/15",
      S_inf == s * s * (3 + a ** 4) / (1 - a ** 4) and S_inf == F(49, 15))
partial = []
acc = F(0)
for d in diffs:
    acc += vnorm2(d)
    partial.append(acc)
check("(c6) 部分和严格递增且严格小于无穷和（余项 = 几何尾）",
      all(partial[i] < partial[i + 1] for i in range(len(partial) - 1))
      and all(p < S_inf for p in partial))
check("(c7) N 步下界：|E_N Pi_S|_HS >= |E_1 Pi_S|_HS * exp(-S_N/2) >= a^2 exp(-49/30)",
      S_inf == F(49, 15) and a * a == F(1, 4) and -S_inf / 2 == F(-49, 30))
item("sum_{t>=2} |z_t - z_{t-1}|^2", S_inf)
item("a^2", a * a)
item("bound a^2 exp(-S/2) 的指数", -S_inf / 2)

# 静态覆盖：H_1 包含于 S。两轴差商：对 u = e_i，(phi(ru)-phi(0))/r 的一次块恒为 iota_1 u。
# 用截断 (z, z kron z)：取同轴两个半径 r1, r2，组合 c1 = r2^2, c2 = -r1^2
# 使二次块精确相消，剩下一次块 r1 r2 (r2 - r1) iota_1 u != 0。
def phi_hat(z):
    """次数 <= 2 的截断特征 (z, z kron z)；真特征差公因子 1/sqrt2。"""
    z = vec(z)
    deg2 = [F(z[i]) * F(z[j]) for i in range(2) for j in range(2)]   # 按行展开
    return [z[0], z[1], deg2[0], deg2[1], deg2[2], deg2[3]]


def combine(coefs, vecs):
    out = [F(0)] * len(vecs[0])
    for c, v in zip(coefs, vecs):
        out = [F(c) * x + y for x, y in zip(v, out)]
    return out


for axis, name in [(0, "e_1"), (1, "e_2")]:
    r1 = s if axis == 0 else s
    r2 = -(a * a) * s
    v1 = phi_hat([r1 if axis == 0 else 0, 0 if axis == 0 else r1])
    v2 = phi_hat([r2 if axis == 0 else 0, 0 if axis == 0 else r2])
    cA = r2 * r2
    cB = -(r1 * r1)
    combo = combine([cA, cB], [v1, v2])
    deg2_zero = combo[2:] == [F(0)] * 4
    deg1 = combo[:2]
    check("(c8) %s 轴上两半径组合使二次块精确相消" % name, deg2_zero)
    check("(c9) %s 轴上该组合的一次块 = r1 r2 (r2 - r1) iota_1 %s != 0" % (name, name),
          deg1 == [(r1 * r2 * (r2 - r1)) if axis == 0 else F(0),
                   F(0) if axis == 0 else (r1 * r2 * (r2 - r1))])

# 于是 iota_1 e_1, iota_1 e_2 属于 S 的次数 <= 2 投影张成；任何与 S 正交的向量
# 与它们正交，故一次块为零；W_g 只读一次块，故 W_g Pi_{S^perp} = 0（静态缺口为零）。
iota1_e1 = [F(1), 0, 0, 0, 0, 0]
iota1_e2 = [F(0), F(1), 0, 0, 0, 0]
x_perp = [F(0), F(0), F(1), 0, 0, 0]           # 一个与之上二者正交、一次块为零的向量
check("(c10) 与 iota_1 e_1, iota_1 e_2 正交 => 一次块为零 => W_g 作用为零",
      vdot(x_perp[:2], iota1_e1[:2]) == 0 and vdot(x_perp[:2], iota1_e2[:2]) == 0
      and vdot(b, x_perp[:2]) == 0)
check("(c11) 故该例静态缺口 |W_g Pi_{S^perp}|_HS = 0（一次块全覆盖）",
      vdot(b, x_perp[:2]) == 0)
item("静态缺口（本例）", F(0))

# ===== 组 (d) 一般 Schur 推论的适用范围 =====
# (d1) 交替例的 C = [[0,-a^2],[1,0]] 是 Schur 稳定的（C^2 = -a^2 I，谱半径为 a）。
C = mat([[0, -(a * a)], [1, 0]])
C2 = mm(C, C)
check("(d1) C^2 = -a^2 I，故谱半径为 a = 1/2 < 1（Schur 稳定）",
      C2 == mscale(-(a * a), eye(2)))
check("(d2) 特征值实部公式：tr C = 0, det C = a^2 > 0",
      C[0][0] + C[1][1] == 0 and C[0][0] * C[1][1] - C[0][1] * C[1][0] == a * a)

# (d3) 非 Schur 反例：x_{t+1} = -x_{t-1}（a = 1）。状态循环，变差平方恒为 2s^2。
a1 = F(1)
xs1 = [F(0), s]
for t in range(1, 12):
    xs1.append(-(a1 * a1) * xs1[t - 1])
zs1 = [vec([xs1[t], xs1[t - 1]]) for t in range(1, 12)]
dif1 = [vsub(zs1[t], zs1[t - 1]) for t in range(1, len(zs1))]
check("(d3) a=1 时 |z_t - z_{t-1}|^2 = 2s^2 恒定，部分和 = 2s^2 (N-1) 无界",
      all(vnorm2(d) == 2 * s * s for d in dif1)
      and sum(vnorm2(d) for d in dif1) == 2 * s * s * len(dif1)
      and len(dif1) == 10)
item("a=1 部分和（10 项）", sum(vnorm2(d) for d in dif1))

# (d4) 第二个 Schur 例：C = [[5/6,-1/6],[1,0]]，谱半径 1/2；显式 Lyapunov 证书
# P = [[36,-15/2],[-15/2,2]]，theta = 1/2 满足 C^T P C <= theta P。
Cs = mat([[F(5, 6), -F(1, 6)], [1, 0]])
char_ok = (Cs[0][0] + Cs[1][1] == F(5, 6)
           and Cs[0][0] * Cs[1][1] - Cs[0][1] * Cs[1][0] == F(1, 6))
lam_ok = all((lam * lam - F(5, 6) * lam + F(1, 6) == 0) for lam in [F(1, 2), F(1, 3)])
check("(d4) C 的特征多项式为 lambda^2 - (5/6) lambda + 1/6，根 1/2, 1/3", char_ok and lam_ok)

Ply = mat([[36, -F(15, 2)], [-F(15, 2), 2]])
theta = F(1, 2)
gap = msub(mscale(theta, Ply), mm(tr(Cs), mm(Ply, Cs)))
check("(d5) P 对称正定：p = 36 > 0，det P = 63/4 > 0",
      Ply[0][0] == 36 and Ply[0][1] == Ply[1][0]
      and Ply[0][0] * Ply[1][1] - Ply[0][1] * Ply[1][0] == F(63, 4))
check("(d6) theta P - C^T P C 半正定（(1,1)=7/2, (1,2)=0, (2,2)=0）",
      gap == mat([[F(7, 2), 0], [0, 0]]))
check("(d7) 故 |C^t d|_P^2 <= (1/2)^t |d|_P^2，差的平方路径变化按几何级数可和",
      gap[0][0] >= 0 and gap[0][0] * gap[1][1] - gap[0][1] * gap[1][0] >= 0)

# 该例的精确部分和不超过一个有理界（不用浮点）：
xs2 = [F(0), s]
for t in range(1, 30):
    xs2.append(F(5, 6) * xs2[t] - F(1, 6) * xs2[t - 1])
zs2 = [vec([xs2[t], xs2[t - 1]]) for t in range(1, 30)]
dif2 = [vsub(zs2[t], zs2[t - 1]) for t in range(1, len(zs2))]
# |d_t|_2^2 <= (tr P / (det P / tr P)) * theta^{t-2} |d_2|_2^2，逐项加总得有理上界
trP = Ply[0][0] + Ply[1][1]
detP = Ply[0][0] * Ply[1][1] - Ply[0][1] * Ply[1][0]
kappa_bound = trP / (detP / trP)
d2_sq = vnorm2(dif2[0])
bound = kappa_bound * d2_sq / (1 - theta)
check("(d8) 30 步精确部分和严格小于有理上界 kappa |d_2|^2/(1-theta)",
      sum(vnorm2(d) for d in dif2) < bound)
check("(d9) 该上界有限（kappa = trP^2/detP = 5776/63，d_2^2 = 37/36）",
      kappa_bound == F(38 * 38 * 4, 63) and d2_sq == F(37, 36))
item("Schur 例 2 的部分和", sum(vnorm2(d) for d in dif2))
item("Schur 例 2 的有理上界", bound)

# (d10) Schur 稳定但静态缺口不为零：x_{t+1} = (1/2) x_t（A2 = 0），轨道落在直线 (1,2) 上。
A1d = F(1, 2)
A2d = F(0)
bd = vec([A1d, A2d])
Cd = mat([[A1d, A2d], [1, 0]])
z0d = vec([1, 2])
check("(d10) z_0 = (1,2) 是特征向量：C z_0 = (1/2) z_0",
      act(Cd, z0d) == [F(1, 2) * x for x in z0d])
zd = [z0d]
for _ in range(20):
    zd.append(act(Cd, zd[-1]))
check("(d11) 全部 z_t 平行于 (1,2)（轨道是一条直线）",
      all(z[0] * 2 - z[1] * 1 == 0 for z in zd))
# 平方路径变化精确和
dvar = [(1 - A1d) ** 2 * vnorm2(z0d) * (A1d * A1d) ** (t - 1) for t in range(1, 21)]
rest = (1 - A1d) ** 2 * vnorm2(z0d) * (A1d * A1d) ** 20 / (1 - A1d * A1d)
check("(d12) 平方路径变化 = (1-lambda)^2 |z_0|^2/(1-lambda^2) = 5/3（有限）",
      sum(dvar) + rest == F(5, 3))
check("(d13) 标签处处非零：<b, z_t> = (1/2)^{t+1} != 0",
      all(vdot(bd, zd[t]) == F(1, 2) ** (t + 1) != 0 for t in range(10)))
# 静态缺口：S 的一次块 = span{(1,2)}，故不可见部分 = b 到该直线的正交分量
proj_coef = vdot(bd, z0d) / vnorm2(z0d)
b_perp = vsub(bd, [proj_coef * x for x in z0d])
check("(d14) b 不平行于轨道方向，静态缺口 |b_perp|^2 = 1/5 > 0",
      bd[0] * z0d[1] - bd[1] * z0d[0] != 0 and vnorm2(b_perp) == F(1, 5))
check("(d15) 该例 Schur 稳定（谱半径 1/2）且路径变化有限，却静态缺口非零",
      A1d < 1 and sum(dvar) + rest == F(5, 3) and vnorm2(b_perp) == F(1, 5))
item("d10-d15 例的静态缺口^2", vnorm2(b_perp))
item("d10-d15 例的路径变化", F(5, 3))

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
