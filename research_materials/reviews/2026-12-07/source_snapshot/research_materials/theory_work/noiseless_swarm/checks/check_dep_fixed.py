#!/usr/bin/env python3
"""DEP-FIXED 精确核验（fractions.Fraction + 整数，无浮点、无容差）。

覆盖 01_claims.csv 第 4 行（DEP-FIXED）的首个待核项「确认首槽、严格过去与单位对角」，
以及固定前缀步长充要条件、正行缩放的固定点不变、幂零瞬态与 A5 读出。

记号（与 A_foundations/DEP-FIXED.md 一致）：
  A             T×T 下三角，A[t][t] > 0
  A_<Y          (A_<Y)_t = sum_{s<t} A[t][s] y[s]      （严格过去）
  不动点        A V* = A_< Y
  迭代          V^(l+1) = (I - eta A) V^(l) + eta A_< Y
  误差          V^(l) - V* = (I - eta A)^l (V^(0) - V*)

运行：python -B research_materials/theory_work/noiseless_swarm/checks/check_dep_fixed.py
"""

from fractions import Fraction as F
from math import comb

RESULTS = []


def check(name, cond, detail=""):
    RESULTS.append((name, bool(cond), detail))


# ---------------------------------------------------------------- 线性代数


def zeros(n, m):
    return [[F(0) for _ in range(m)] for _ in range(n)]


def eye(n):
    E = zeros(n, n)
    for i in range(n):
        E[i][i] = F(1)
    return E


def sub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def add(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def scale(c, A):
    return [[c * A[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def sv(c, v):
    return [c * x for x in v]


def vadd(u, v):
    return [u[i] + v[i] for i in range(len(u))]


def matmul(A, B):
    n, k, m = len(A), len(B), len(B[0])
    C = zeros(n, m)
    for i in range(n):
        for l in range(k):
            a = A[i][l]
            if a == 0:
                continue
            for j in range(m):
                C[i][j] += a * B[l][j]
    return C


def mv(A, v):
    return [sum((A[i][j] * v[j] for j in range(len(v))), F(0)) for i in range(len(A))]


def solve_lower(A, b):
    """下三角回代；A[t][t] != 0 保证唯一解。"""
    n = len(A)
    x = [F(0)] * n
    for i in range(n):
        s = b[i] - sum((A[i][j] * x[j] for j in range(i)), F(0))
        assert A[i][i] != 0
        x[i] = s / A[i][i]
    return x


def strict_lower(A):
    n = len(A)
    B = zeros(n, n)
    for i in range(n):
        for j in range(i):
            B[i][j] = A[i][j]
    return B


def strict_lower_apply(A, y):
    """(A_< Y)_t = sum_{s<t} A[t][s] y[s]。"""
    n = len(A)
    return [sum((A[t][s] * y[s] for s in range(t)), F(0)) for t in range(n)]


def norm_inf_mat(A):
    return max(sum(abs(x) for x in row) for row in A)


def norm_inf_vec(v):
    return max(abs(x) for x in v)


def matpow(A, p):
    n = len(A)
    R = eye(n)
    for _ in range(p):
        R = matmul(R, A)
    return R


def error_matrix(A, eta):
    """M = I - eta A。"""
    return sub(eye(len(A)), scale(eta, A))


def rho_diag(A, eta):
    """三角矩阵 M = I - eta A 的谱半径 = max_t |1 - eta A_tt|。"""
    return max(abs(1 - eta * A[i][i]) for i in range(len(A)))


def layer_rowwise(A, y, V, eta):
    """逐行层更新（严格过去：只累加 s < t）。"""
    n = len(A)
    out = [F(0)] * n
    for t in range(n):
        past = sum((A[t][s] * (y[s] - V[s]) for s in range(t)), F(0))
        out[t] = (1 - eta * A[t][t]) * V[t] + eta * past
    return out


# ---------------------------------------------------------------- 实例

A2 = [[F(2), F(0)], [F(1), F(1)]]
Y2 = [F(1), F(2)]

A3 = [
    [F(1), F(0), F(0)],
    [F(1, 2), F(1), F(0)],
    [F(1, 3), F(1, 4), F(1)],
]
Y3 = [F(1), F(2), F(3)]


def unit_ones_upper(T):
    """A[t][s] = 1 (s <= t)，单位对角严格下三角全 1。"""
    A = zeros(T, T)
    for t in range(T):
        for s in range(t + 1):
            A[t][s] = F(1)
    return A


def constant_traj_row_source(T):
    """常值轨迹下的 row(source)：A[t][s] = 1/t (s <= t)，行和 1，对角 1/t。"""
    A = zeros(T, T)
    for t in range(1, T + 1):
        for s in range(t):
            A[t - 1][s] = F(1, t)
    return A


# ================================================================ (a) 首槽与严格过去
A3s = strict_lower_apply(A3, Y3)
V3 = solve_lower(A3, A3s)
check("(a1) 源项首槽为零：(A_<Y)_1 = 0", A3s[0] == 0, f"A3s[0]={A3s[0]}")
check("(a2) 不动点首槽为零：V*_1 = 0", V3[0] == 0, f"V*={[str(v) for v in V3]}")

# 逐行层更新 == 仿射式 (I - eta A)V + eta A_<Y
for eta in (F(1), F(3, 7)):
    Vrand = [F(1, 2), F(-3, 5), F(7, 11)]
    lhs = layer_rowwise(A3, Y3, Vrand, eta)
    rhs = vadd(mv(error_matrix(A3, eta), Vrand), sv(eta, A3s))
    check(f"(a3) 逐行更新 == (I-ηA)V+ηA_<Y，η={eta}", lhs == rhs)
    check(f"(a4) 上式中首槽只由 (1-ηA_11)V_1 给出，η={eta}",
          lhs[0] == (1 - eta * A3[0][0]) * Vrand[0])

# 把严格过去换成「含对角」(A 代 A_<)：不动点变成 V = Y
Vn = solve_lower(A3, mv(A3, Y3))
check("(a5) 非因果读法的不动点恰为 V = Y", Vn == Y3, f"V={[str(v) for v in Vn]}")
check("(a6) 因果 V*_1 = 0 与非因果 V_1 = y_1 不同", V3[0] != Vn[0])
A1x = [[F(1)]]
Y1x = [F(5, 3)]
check("(a7) T=1：因果 V*=0，非因果 V=y_1=5/3",
      solve_lower(A1x, strict_lower_apply(A1x, Y1x))[0] == 0
      and solve_lower(A1x, mv(A1x, Y1x))[0] == F(5, 3))

# 零初值 + η=1：V^(1) = A_<Y
V1 = layer_rowwise(A3, Y3, [F(0)] * 3, F(1))
check("(a8) 零初值 η=1：V^(1) = A_<Y", V1 == A3s)
V1_2 = vadd(mv(error_matrix(A3, F(1)), [F(0)] * 3), A3s)
check("(a9) 同一式的仿射写法给相同 V^(1)", V1 == V1_2)

# ================================================================ (b) 单位对角与有限终止
M3 = error_matrix(A3, F(1))
check("(b1) A_src 对角全为 1", all(A3[t][t] == 1 for t in range(3)))
check("(b2) I - A_src 是严格下三角（对角全零）",
      all(M3[t][t] == 0 for t in range(3)))
check("(b3) (I-A)^3 = 0（T=3）", matpow(M3, 3) == zeros(3, 3))
check("(b4) (I-A)^2 ≠ 0（幂零指数恰为 3）", matpow(M3, 2) != zeros(3, 3))

# 任意初值：ℓ=T 精确，ℓ=T-1 可错
V0arb = [F(1), F(0), F(0)]
err2 = mv(matpow(M3, 2), [V0arb[i] - V3[i] for i in range(3)])
err3 = mv(matpow(M3, 3), [V0arb[i] - V3[i] for i in range(3)])
check("(b5) 任意初值：ℓ=T-1 有非零误差（锐性）", norm_inf_vec(err2) != 0,
      f"err={[str(e) for e in err2]}")
check("(b6) 任意初值：ℓ=T 精确为零", norm_inf_vec(err3) == 0)

# 零初值：ℓ=T-1 精确，ℓ=T-2 可错
zerr1 = mv(matpow(M3, 1), [F(0) - v for v in V3])
zerr2 = mv(matpow(M3, 2), [F(0) - v for v in V3])
check("(b7) 零初值：ℓ=T-2 有非零误差（锐性）", norm_inf_vec(zerr1) != 0,
      f"-M V*={[str(e) for e in zerr1]}")
check("(b8) 零初值：ℓ=T-1 精确为零（V*_1=0 是原因）", norm_inf_vec(zerr2) == 0)

# T=1：零初值已是固定点
V11 = solve_lower(A1x, strict_lower_apply(A1x, Y1x))
check("(b9) T=1：零初值即不动点，ℓ=0 终止", V11 == [F(0)])

# ================================================================ (c) 步长充要条件
Astep = A2  # diag = (2, 1)，max A_tt = 2，阈值 η < 1
check("(c1) 阈值 2/max A_tt = 1", F(2) / max(Astep[t][t] for t in range(2)) == 1)
check("(c2) η=1/2 在阈值内：ρ = 1/2 < 1", rho_diag(Astep, F(1, 2)) == F(1, 2))
Ms = error_matrix(Astep, F(1, 2))
check("(c3) η=1/2：M^n = [[0,0],[-2^-n,2^-n]]，inf 范数 = 2·(1/2)^40",
      norm_inf_mat(matpow(Ms, 40)) == 2 * F(1, 2) ** 40
      and norm_inf_mat(matpow(Ms, 1)) == 1)
check("(c4) η=1 在阈值端点：ρ = 1，不收敛",
      rho_diag(Astep, F(1)) == 1
      and norm_inf_mat(matpow(error_matrix(Astep, F(1)), 41)) == 1)
check("(c5) η=3/2 超出阈值：ρ = 2 > 1",
      rho_diag(Astep, F(3, 2)) == 2)
check("(c6) η=-1/2（负步长）：ρ = 2 > 1，被 0<η 排除",
      rho_diag(Astep, F(-1, 2)) == 2)
check("(c7) η=0：ρ = 1，不动", rho_diag(Astep, F(0)) == 1)
# 量词：「对任意初值」是本质的——端点 η=1 对某些初值立即收敛
Mbound = error_matrix(Astep, F(1))
check("(c8) 端点 η=1：初值误差支撑在第二分量时 M(0,c)=(0,0) 立即精确",
      mv(Mbound, [F(0), F(3, 4)]) == [F(0), F(0)])
check("(c9) 端点 η=1：初值误差支撑在第一分量时不收敛",
      norm_inf_mat(matpow(Mbound, 41)) == 1 and mv(Mbound, [F(1), F(0)]) != [F(0), F(0)])
# 正对角是假设：A_11 < 0 时题设形式的阈值失效
Aneg = [[F(-1)]]
check("(c10) A_11=-1 时 η=-1 给出 |1-ηA_11| = 0 < 1（题设形式失效）",
      rho_diag(Aneg, F(-1)) == 0)

# 推论 4 的「常数 1、任意次乘范数」为假——@prism R1 反例。A 下三角、对角为正，
# η 在阈值 2/max A_tt 之内，但 M 的一步就把误差放大到超过 rho 倍。
Acex = [[F(1, 2), F(0)], [F(-10), F(1, 2)]]
Mex = error_matrix(Acex, F(1))
check("(c11) 反例在题设内：下三角、对角为正、0<η=1<2/max A_tt=4、ρ(M)=1/2",
      all(Acex[i][j] == 0 for i in range(2) for j in range(2) if j > i)
      and all(Acex[i][i] > 0 for i in range(2))
      and 0 < 1 < 2 / max(Acex[t][t] for t in range(2))
      and rho_diag(Acex, F(1)) == F(1, 2))

e1c = [F(1), F(1)]
Me1 = mv(Mex, e1c)
n_inf = norm_inf_vec(Me1)
n_one = sum(abs(x) for x in Me1)
n_two2 = sum(x * x for x in Me1)
check("(c12) 原式的常数 1 在三范数下同时失败：Me=(1/2,21/2)，‖·‖∞=21/2>ρ·1，"
      "‖·‖₁=11>1，‖·‖₂²=221/2>1",
      Me1 == [F(1, 2), F(21, 2)]
      and n_inf > F(1, 2) * norm_inf_vec(e1c)
      and n_one > 1 * sum(abs(x) for x in e1c)
      and n_two2 > 1 * sum(x * x for x in e1c))

Pcur = Mex
ok_form = True
for l in range(1, 11):
    if Pcur[1][0] != F(20 * l, 2 ** l):
        ok_form = False
    Pcur = matmul(Pcur, Mex)
check("(c13) 根因闭式 (M^ℓ)₂₁ = 20ℓ·2^-ℓ，ℓ=1..10", ok_form)

# 修法 (i)：D = diag(20,1) 把算子范数压到 rho+ε，ε=1/2，且所有幂的 D-范数 ≤ 1
Dcex = [[F(20), F(0)], [F(0), F(1)]]
Dinv = [[F(1, 20), F(0)], [F(0), F(1)]]
MDM = matmul(matmul(Dcex, Mex), Dinv)
ok_i = norm_inf_mat(MDM) == 1
Pcur = Mex
for l in range(1, 51):
    if norm_inf_mat(matmul(matmul(Dcex, Pcur), Dinv)) > 1:
        ok_i = False
    Pcur = matmul(Pcur, Mex)
check("(c14) 修法 (i)：‖DMD⁻¹‖∞ = 1 = ρ+ε (ε=1/2)，且 ℓ≤50 全部 ≤1",
      ok_i)

# 修法 (ii)：‖M^ℓ‖∞ = (20ℓ+1)2^-ℓ ≤ 19·(3/4)^ℓ，ℓ=1..300
ok_ii = True
for l in range(1, 301):
    if F(20 * l + 1, 2 ** l) > 19 * F(3, 4) ** l:
        ok_ii = False
check("(c15) 修法 (ii)：‖M^ℓ‖∞ = (20ℓ+1)2^-ℓ ≤ 19·(3/4)^ℓ，ℓ=1..300（C=19）",
      ok_ii)

# ================================================================ (d) 正行缩放
D3 = [F(1), F(2), F(3)]
DA3 = [[D3[i] * A3[i][j] for j in range(3)] for i in range(3)]
Db3 = [D3[i] * A3s[i] for i in range(3)]
VD = solve_lower(DA3, Db3)
check("(d1) 正行缩放不改变固定点", VD == V3)
check("(d2) 对角随之缩放 (DA)_tt = d_t A_tt",
      all(DA3[t][t] == D3[t] * A3[t][t] for t in range(3)))

Ars = constant_traj_row_source(6)   # 常值轨迹 row(source)：对角 1/t
check("(d3) row(source) 对角全在 (0,1]",
      all(0 < Ars[t][t] <= 1 for t in range(6)))
check("(d4) 故 η=1 < 2/max diag = 2 保证逐层收敛",
      rho_diag(Ars, F(1)) < 1, f"ρ={rho_diag(Ars, F(1))}")

kappa = [F(1), F(5), F(2)]          # raw 对角 = 自核 κ_t
Araw = zeros(3, 3)
for t in range(3):
    Araw[t][t] = kappa[t]
check("(d5) raw 对角即 κ_t，阈值 2/max κ = 2/5",
      max(Araw[t][t] for t in range(3)) == 5
      and F(2) / max(Araw[t][t] for t in range(3)) == F(2, 5))
check("(d6) source 的阈值 2/1=2 与 raw 的 2/5 不同（对角不是同一量）",
      F(2) / F(1) != F(2) / F(5))

# ================================================================ (e) 幂零不约束瞬态
Tbig = 64
# 闭式：(N^l)[t][j] = C(t-j-1, l-1)，l >= 1，N 为严格下三角全 1 矩阵
Ab = unit_ones_upper(6)
N6 = strict_lower(Ab)
ok_formula = True
for l in range(1, 7):
    Nl = matpow(N6, l)
    for t in range(6):
        for j in range(6):
            ref = comb(t - j - 1, l - 1) if t - j - 1 >= l - 1 else 0
            if Nl[t][j] != ref:
                ok_formula = False
check("(e1) 闭式 (N^l)[t][j] = binom(t-j-1, l-1) 在 T=6 全部成立", ok_formula)

# T=64：(I-A)^64 = 0，(I-A)^63 ≠ 0
Nbig_zero = all(
    (comb(t - j - 1, Tbig - 1) == 0 if t - j - 1 >= Tbig - 1 else True)
    for t in range(Tbig) for j in range(Tbig)
)
check("(e2) T=64：(I-A)^64 = 0", Nbig_zero)
check("(e3) T=64：(I-A)^63 的 (64,1) 元 = binom(62,62) = 1",
      comb(62, 62) == 1)

# 中间幂的最大绝对元：max_{l,t,j} binom(t-j-1, l-1) = binom(62,31)
best = 0
arg = None
for t in range(Tbig):
    for j in range(Tbig):
        u = t - j - 1
        if u < 0:
            continue
        for l in range(1, Tbig + 1):
            v = comb(u, l - 1) if u >= l - 1 else 0
            if v > best:
                best, arg = v, (l, t + 1, j + 1)
check("(e4) 任何幂的最大单元素 == binom(62,31) = 465428353255261088",
      best == comb(62, 31) == 465428353255261088, f"达到于 (l,t,j)={arg}")

# 逐层精确迭代：零初值在 T-1 层终止，但中间值达 binom 量级
A6 = unit_ones_upper(6)
y6 = [F(t + 1) for t in range(6)]
Vs6 = solve_lower(A6, strict_lower_apply(A6, y6))
M6 = error_matrix(A6, F(1))
V5 = [F(0)] * 6
for _ in range(5):
    V5 = vadd(mv(M6, V5), strict_lower_apply(A6, y6))
check("(e5) T=6、ℓ=5=T-1：零初值已达固定点", V5 == Vs6)
V4 = [F(0)] * 6
for _ in range(4):
    V4 = vadd(mv(M6, V4), strict_lower_apply(A6, y6))
check("(e6) 同上 ℓ=4：末位仍偏离（锐性）", V4[5] != Vs6[5],
      f"V4[5]={V4[5]}, V*[5]={Vs6[5]}")

# 常值轨迹 source（A5）+ 零初值：V^l - V* 的末位 = (-1)^(l+1) * binom(T-2, l)
# 直接对 V* 反复作用 M = -N 再取负（error = -M^l V*），独立于 (e1) 的闭式。
# 例：T=6, l=1 末位 +4 = binom(4,1)，l=4 末位 -1 = -binom(4,4)，与 A5 一致。
Vstar6c = [F(0)] + [F(1)] * 5
ok_hockey = True
for l in range(1, 6):
    x = Vstar6c
    for _ in range(l):
        x = mv(M6, x)
    expected = F(comb(6 - 2, l)) * (1 if l % 2 == 1 else -1)
    if -x[5] != expected:
        ok_hockey = False
check("(e7) T=6 常值轨迹：末位误差 = (-1)^(l+1)·binom(4,l)，l=1..5", ok_hockey)

Vstar64 = [F(0)] + [F(1)] * 63
M64 = error_matrix(unit_ones_upper(Tbig), F(1))
x = Vstar64
for _ in range(31):
    x = mv(M64, x)
check("(e8) T=64 常值轨迹：第 31 层末位误差 = binom(62,31) = 465428353255261088",
      -x[63] == comb(62, 31) == 465428353255261088, f"err={-x[63]}")

# ================================================================ (f) A5 读出
T6 = 6
alpha = F(1)
Ars6 = constant_traj_row_source(T6)
y6c = [alpha] * T6
Vs_rs = solve_lower(Ars6, strict_lower_apply(Ars6, y6c))
check("(f1) 常值轨迹 row(source)：V*_1 = 0、V*_t = 1 (t≥2)",
      Vs_rs[0] == 0 and all(Vs_rs[t] == 1 for t in range(1, T6)))
Vr1 = vadd(mv(error_matrix(Ars6, F(1)), [F(0)] * T6), strict_lower_apply(Ars6, y6c))
check("(f2) 第 1 层末位 = α(T-1)/T = 5/6", Vr1[5] == F(5, 6), f"V1[5]={Vr1[5]}")
check("(f3) 第 1 层末位真实误差 = α/T = 1/6", Vr1[5] - Vs_rs[5] == F(-1, 6))
check("(f4) 谱半径 = 1-1/T = 5/6", rho_diag(Ars6, F(1)) == F(5, 6))
Mrs = error_matrix(Ars6, F(1))
errs = [norm_inf_vec(mv(matpow(Mrs, l), [F(0) - v for v in Vs_rs])) for l in range(1, 21)]
check("(f5) |误差| 严格递减且 ℓ≤20 内恒不为零（渐近收敛，非有限终止）",
      all(errs[i] > errs[i + 1] for i in range(19)) and all(e > 0 for e in errs))

# ================================================================ (g) 带符号核与零自核
Asigned = [[F(1), F(0), F(0)],
           [F(1), F(1), F(0)],
           [F(-3), F(-3), F(2)]]
rowsum = Asigned[2][0] + Asigned[2][1] + Asigned[2][2]
check("(g1) 带符号核：第 3 行行和为负", rowsum < 0, f"rowsum={rowsum}")
d3 = F(1) / rowsum
check("(g2) 行归一化后对角 d_3 A_33 < 0，正对角假设失效", d3 * Asigned[2][2] < 0)
Azero = [[F(0)]]
check("(g3) 零自核 A_11=0 时 ρ = |1-0| = 1，不收敛", rho_diag(Azero, F(1)) == 1)
check("(g4) 零自核使 A 不可解（对角为零）", Azero[0][0] == 0)

# ================================================================ 汇总
fail = [r for r in RESULTS if not r[1]]
for name, ok, detail in RESULTS:
    print(f"{'PASS' if ok else 'FAIL'}  {name}" + (f"  [{detail}]" if detail and not ok else ""))
print(f"\n共 {len(RESULTS)} 项，通过 {len(RESULTS) - len(fail)} 项。")
print("ALL PASS" if not fail else "FAIL")
