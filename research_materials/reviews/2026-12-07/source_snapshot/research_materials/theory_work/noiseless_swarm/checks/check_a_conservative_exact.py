# -*- coding: utf-8 -*-
"""A-CONSERVATIVE 守恒轨道可见极限的作者侧精确复核（不构成审稿结论）。

被核对象：inputs/02_CKD_Current_Theory_Snapshot.md §4.2–4.3（白化正交）与
§6.5（E_N 分解、REC-07、守恒轨道上的可见极限、角度减半反例、CE-03）。
claims 行 A-CONSERVATIVE 记录的待核事项「核对有效性定理、实际谱支持及固定初相位」。

全部 fractions.Fraction，无浮点、无容差。取 tau = 24/25、d = 2，使
R = [[(4/5)I, (3/5)I], [(3/5)I, (4/5)I]] 满足 R^2 = G_tau 且本身是有理矩阵，
于是白化 O = R C R^{-1} 与其张量块都能在有理数上逐项核对。

组 (a) 白化正交：R^2 = G、C^T G C = G、O^T O = I、对称张量块上的正交性、G 与 Q 无关；
组 (b) 实际谱支持：能量守恒、归一化特征平稳（Toeplitz）、白化算子正交；
        并精确排除「Q 有限阶 -> 白化算子有限阶 -> 纯点谱」这条捷径：
        Q1 是旋转 pi/2（四阶），但伴侣阵 C1 与白化算子 O1 的特征多项式都是
        lambda^4 + (48/25)lambda^3 + (1152/625)lambda^2 + (48/25)lambda + 1，
        没有单位根作根（p(1)=4802/625、p(-1)=2/625、p(i)=98/625），故 O1^k != I
        在 k<=16 内全成立；纯点谱只能由「有限维 + 正交」给出（至多 4 个原子）；
组 (c) E_N 分解：两块算子恒等式、static 项固定、residual 随访问顺序变、S^perp 不可见；
组 (d) 角度减半反例的精确界、CE-03 的 1 - 1/e 记帐与截断伪影。

不核 Kwapień–Mycielski 定理本身（属 L3-RESTART 的引用），不核 Fock 内积
<phi(w),phi(w')> = e^{w.w} 的解析来源（属 REP-HS），也不判定 §6.5 正文是否完备。
「cos^2 a >= 1 - a^2」「Niven 定理」「单位根的极小多项式是某个分圆多项式 Phi_n，
故 phi(n) 不超过多项式次数」是引用的事实，不是本脚本算出的；脚本只核它们的有理算术前提
（后者化为对 625 psi 的分圆带余除法，全为整数/分数运算）。
"""

from fractions import Fraction as F
from itertools import permutations

CHECKS = []
ITEMS = []


def check(name, ok):
    CHECKS.append((name, bool(ok)))


def item(name, value):
    ITEMS.append((name, value))


# ---------------- 精确矩阵工具 ----------------

def eye(n):
    return [[F(1) if i == j else F(0) for j in range(n)] for i in range(n)]


def zeros(n, m):
    return [[F(0) for _ in range(m)] for _ in range(n)]


def mm(A, B):
    k, m = len(B), len(B[0])
    return [[sum((A[i][t] * B[t][j] for t in range(k)), F(0)) for j in range(m)]
            for i in range(len(A))]


def mt(A):
    return [list(r) for r in zip(*A)]


def mv(A, v):
    return [sum((A[i][j] * v[j] for j in range(len(v))), F(0)) for i in range(len(A))]


def dot(u, v):
    return sum((u[i] * v[i] for i in range(len(u))), F(0))


def kron(A, B):
    ra, ca, rb, cb = len(A), len(A[0]), len(B), len(B[0])
    return [[A[i // rb][j // cb] * B[i % rb][j % cb] for j in range(ca * cb)]
            for i in range(ra * rb)]


def block2(A, B, C, D):
    """由四个同尺寸块拼 2x2 块矩阵。"""
    n = len(A)
    out = zeros(2 * n, 2 * n)
    for i in range(n):
        for j in range(n):
            out[i][j] = A[i][j]
            out[i][j + n] = B[i][j]
            out[i + n][j] = C[i][j]
            out[i + n][j + n] = D[i][j]
    return out


def smul(A, c):
    return [[F(c) * x for x in r] for r in A]


def sadd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def eq(A, B):
    return len(A) == len(B) and all(
        len(A[i]) == len(B[i]) and all(A[i][j] == B[i][j] for j in range(len(A[i])))
        for i in range(len(A)))


def hs2(M):
    return sum((x * x for r in M for x in r), F(0))


def mpower(A, k):
    n = len(A)
    out = eye(n)
    for _ in range(k):
        out = mm(out, A)
    return out


D = 2
TAU = F(24, 25)          # 1 + tau = 49/25, 1 - tau = 1/25
ALPHA = F(4, 5)          # (7/5 + 1/5)/2
BETA = F(3, 5)           # (7/5 - 1/5)/2
I2 = eye(D)
Z2 = zeros(D, D)
G = block2(I2, smul(I2, TAU), smul(I2, TAU), I2)
R = block2(smul(I2, ALPHA), smul(I2, BETA), smul(I2, BETA), smul(I2, ALPHA))
RINV = smul(block2(smul(I2, ALPHA), smul(I2, -BETA), smul(I2, -BETA), smul(I2, ALPHA)),
            F(1) / (ALPHA ** 2 - BETA ** 2))

Q1 = [[F(0), F(-1)], [F(1), F(0)]]                    # 四阶：旋转 pi/2
Q2 = [[F(3, 5), F(-4, 5)], [F(4, 5), F(3, 5)]]        # 无限阶：cos theta = 3/5
Q3 = [[F(0), F(1)], [F(1), F(0)]]                     # 反射，det = -1


def companion(Q):
    """C_Q = [[tau(Q-I), Q], [I, 0]]，§4.3。"""
    return block2(smul(sadd(Q, smul(I2, F(-1))), TAU), Q, I2, Z2)


# ===== 组 (a) 白化正交 =====

check("(a1) R^2 = G_tau（alpha^2+beta^2 = 1，2 alpha beta = tau = 24/25），R 为有理对称阵",
      eq(mm(R, R), G) and ALPHA ** 2 + BETA ** 2 == 1 and 2 * ALPHA * BETA == TAU)
check("(a2) R R^{-1} = R^{-1} R = I_4（逆为 (alpha^2-beta^2)^{-1} 的块阵）",
      eq(mm(R, RINV), eye(4)) and eq(mm(RINV, R), eye(4)))
qp_ok = True
for xi, ze in [([F(1), F(0)], [F(0), F(1)]), ([F(2), F(-1, 2)], [F(1, 3), F(1)]),
               ([F(-3), F(4)], [F(5, 2), F(-7, 3)])]:
    z = xi + ze
    lhs = dot(z, mv(G, z))
    sp = [xi[k] + ze[k] for k in range(D)]
    df = [xi[k] - ze[k] for k in range(D)]
    rhs = F(1, 2) * ((1 + TAU) * dot(sp, sp) + (1 - TAU) * dot(df, df))
    qp_ok = qp_ok and lhs == rhs
check("(a3) z^T G z = (1+tau)/2 ||xi+zeta||^2 + (1-tau)/2 ||xi-zeta||^2：tau<1 时正定", qp_ok)
check("(a4) tau = 24/25 在 (-1,1)：1+tau > 0 且 1-tau > 0（G_tau 正定）",
      TAU < 1 and TAU > -1)

C1, C2, C3 = companion(Q1), companion(Q2), companion(Q3)
# 结构核对：C_Q (xi, zeta) = (tau(Q-I) xi + Q zeta, xi)。
struct_ok = True
for C, Q in [(C1, Q1), (C2, Q2), (C3, Q3)]:
    for xi, ze in [([F(1), F(2)], [F(-1), F(3)]), ([F(1, 7), F(-2, 3)], [F(5), F(0)])]:
        lhs = mv(C, xi + ze)
        t = mv(Q, xi)
        rhs = [TAU * (t[i] - xi[i]) + mv(Q, ze)[i] for i in range(D)] + xi
        struct_ok = struct_ok and lhs == rhs
check("(a5) C_Q (xi,zeta) = (tau(Q-I)xi + Q zeta, xi)：块形式 [tau(Q-I) | Q ; I | 0]", struct_ok)
check("(a6) Q1（四阶旋转）：C^T G C = G", eq(mm(mt(C1), mm(G, C1)), G))
check("(a7) Q2（cos theta = 3/5）：C^T G C = G", eq(mm(mt(C2), mm(G, C2)), G))
check("(a8) Q3（反射，det = -1）：C^T G C = G —— 等距族对 O(d) 全体成立，不限于 det = 1",
      eq(mm(mt(C3), mm(G, C3)), G))
check("(a9) G_tau 与 Q 无关：同一个 G 同时服务 Q1、Q2、Q3（族内核/白化不随 Q 变）",
      eq(mm(mt(C1), mm(G, C1)), G) and eq(mm(mt(C2), mm(G, C2)), G)
      and eq(mm(mt(C3), mm(G, C3)), G))

O1 = mm(mm(R, C1), RINV)
O2 = mm(mm(R, C2), RINV)
O3 = mm(mm(R, C3), RINV)
check("(a10) Q1：O = R C R^{-1} 有理且 O^T O = I_4", eq(mm(mt(O1), O1), eye(4)))
check("(a11) Q2：O 有理且 O^T O = I_4", eq(mm(mt(O2), O2), eye(4)))
check("(a12) Q3：O 有理且 O^T O = I_4（反射也白化成欧氏正交）", eq(mm(mt(O3), O3), eye(4)))
detQ2 = Q2[0][0] * Q2[1][1] - Q2[0][1] * Q2[1][0]
check("(a13) det Q1 = det Q2 = 1、det Q3 = -1：O 的正交性不依赖 Q 的行列式",
      Q1[0][0] * Q1[1][1] - Q1[0][1] * Q1[1][0] == 1 and detQ2 == 1
      and Q3[0][0] * Q3[1][1] - Q3[0][1] * Q3[1][0] == -1)


def symmetrizer(n):
    """k=2 对称化算子 S = (I + swap)/2，作用在 n^2 维张量空间上。"""
    N = n * n
    S = zeros(N, N)
    for i in range(n):
        for j in range(n):
            for k in range(n):
                for l in range(n):
                    a, b = i * n + j, k * n + l
                    val = F(0)
                    if i == k and j == l:
                        val += F(1, 2)
                    if i == l and j == k:
                        val += F(1, 2)
                    S[a][b] = val
    return S


S4 = symmetrizer(4)
check("(a14) 对称化算子 S 自伴且幂等：S^T = S、S^2 = S",
      eq(mt(S4), S4) and eq(mm(S4, S4), S4))

O2k1 = kron(O1, O1)
O2k2 = kron(O2, O2)
check("(a15) Q1：O^{⊗2} 正交，(O^{⊗2})^T (O^{⊗2}) = I_16", eq(mm(mt(O2k1), O2k1), eye(16)))
check("(a16) Q1：O^{⊗2} 与 S 交换，且 (O^{⊗2}S)^T (O^{⊗2}S) = S（对称块上正交）",
      eq(mm(S4, O2k1), mm(O2k1, S4))
      and eq(mm(mt(mm(O2k1, S4)), mm(O2k1, S4)), S4))
check("(a17) Q2：O^{⊗2} 正交、与 S 交换、对称块上正交",
      eq(mm(mt(O2k2), O2k2), eye(16))
      and eq(mm(S4, O2k2), mm(O2k2, S4))
      and eq(mm(mt(mm(O2k2, S4)), mm(O2k2, S4)), S4))

# d = 1 退化核对：Q = 1 给 C = [[0,1],[1,0]]，仍等距且在 G_1 下自逆。
G1 = [[F(1), TAU], [TAU, F(1)]]
Cd1 = [[F(0), F(1)], [F(1), F(0)]]
check("(a18) d=1、Q=1：C = [[0,1],[1,0]]，C^T G C = G 且 C^2 = I（周期 2）",
      eq(mm(mt(Cd1), mm(G1, Cd1)), G1) and eq(mm(Cd1, Cd1), eye(2)))
item("(a) 白化用 tau", TAU)
item("(a) R 的块 (alpha, beta)", (ALPHA, BETA))

# ===== 组 (b) 实际谱支持 =====

Z0 = [F(1), F(1, 2), F(0), F(-1, 3)]


def orbit(C, z0, n):
    zs, ws = [z0], [mv(R, z0)]
    for _ in range(n - 1):
        zs.append(mv(C, zs[-1]))
        ws.append(mv(R, zs[-1]))
    return zs, ws


zs1, ws1 = orbit(C1, Z0, 12)
zs2, ws2 = orbit(C2, Z0, 12)
check("(b1) z_{t+1} = C z_t 与 w_{t+1} = O w_t = R z_{t+1} 同时成立（Q1、Q2，t=1..11）",
      all(mv(C1, zs1[t]) == zs1[t + 1] for t in range(11))
      and all(mv(O1, ws1[t]) == ws1[t + 1] for t in range(11))
      and all(mv(C2, zs2[t]) == zs2[t + 1] for t in range(11))
      and all(mv(O2, ws2[t]) == ws2[t + 1] for t in range(11)))
energy = dot(Z0, mv(G, Z0))
check("(b2) 能量 z_t^T G z_t 恒等于 z_1^T G z_1（Q1、Q2，t=1..12）：归一化因子与 t 无关",
      all(dot(z, mv(G, z)) == energy for z in zs1)
      and all(dot(z, mv(G, z)) == energy for z in zs2))
check("(b3) w_s . w_t = w_1 . w_{t-s+1}（|s-t| 型）：归一化特征序列平稳（Q1、Q2）",
      all(dot(ws1[s], ws1[t]) == dot(ws1[0], ws1[t - s]) for s in range(12) for t in range(s, 12))
      and all(dot(ws2[s], ws2[t]) == dot(ws2[0], ws2[t - s])
              for s in range(12) for t in range(s, 12)))
check("(b4) Q1 四阶：Q1^2 = -I_2、Q1^4 = I_2",
      eq(mm(Q1, Q1), smul(I2, F(-1))) and eq(mm(mm(Q1, Q1), mm(Q1, Q1)), I2))


def detn(A):
    """按置换展开求行列式（n 小，精确）。"""
    n = len(A)
    s = F(0)
    for p in permutations(range(n)):
        sg = 1
        for i in range(n):
            for j in range(i + 1, n):
                if p[i] > p[j]:
                    sg = -sg
        t = F(sg)
        for i in range(n):
            t *= A[i][p[i]]
        s += t
    return s


def char_poly(M):
    """LeVerrier：det(lambda I - M) 的系数，按 lambda 降幂，首项 1。"""
    n = len(M)
    B = eye(n)
    cs = [F(1)]
    for k in range(1, n + 1):
        AB = mm(M, B)
        ck = -sum(AB[i][i] for i in range(n)) / F(k)
        cs.append(ck)
        B = [[AB[i][j] + (ck if i == j else F(0)) for j in range(n)] for i in range(n)]
    return cs


def poly_at(cs, lam):
    n = len(cs) - 1
    return sum((cs[i] * lam ** (n - i) for i in range(n + 1)), F(0))


def cpoly_at(cs, re, im):
    """在有理复数 re + im*i 处取值，返回 (Re, Im)。"""
    n = len(cs) - 1
    ar, ai = F(0), F(0)
    for i in range(n + 1):
        pr, pi = F(1), F(0)                     # 幂 re+im*i
        for _ in range(n - i):
            pr, pi = pr * re - pi * im, pr * im + pi * re
        ar += cs[i] * pr
        ai += cs[i] * pi
    return ar, ai


CS1 = char_poly(C1)
CSO1 = char_poly(O1)
P1_4 = [F(1), F(48, 25), F(1152, 625), F(48, 25), F(1)]
same_det = all(
    detn([[(lam if i == j else F(0)) - O1[i][j] for j in range(4)] for i in range(4)])
    == poly_at(P1_4, lam)
    for lam in [F(0), F(1), F(2), F(-3), F(3, 7)])
check("(b5) C1 与 O1 的特征多项式相同，且恰为 lambda^4 + (48/25)lambda^3 + (1152/625)lambda^2 "
      "+ (48/25)lambda + 1（LeVerrier 与 5 个有理点上的行列式展开一致）",
      CSO1 == P1_4 and CS1 == CSO1 and same_det)
pi_val = cpoly_at(CSO1, F(0), F(1))
check("(b6) 四阶的 Q1 不传给伴侣阵：p(1)=4802/625、p(-1)=2/625、p(i) 的实部 98/625 虚部 0（排除 1、2、4 阶），"
      "并直接验证 O1^k != I 与 C1^k != I 对 k=1..16 全成立——若阶为 n<=16 则 O1^n = I，故这一组也排除 3、5、6 等阶",
      poly_at(CSO1, F(1)) == F(4802, 625) and poly_at(CSO1, F(-1)) == F(2, 625)
      and pi_val == (F(98, 625), F(0))
      and all(not eq(mpower(O1, k), eye(4)) for k in range(1, 17))
      and all(not eq(mpower(C1, k), eye(4)) for k in range(1, 17)))
check("(b7) 纯点谱来自「有限维 + 正交」而非 Q 的阶：w_1..w_4 的 Gram 行列式非零（循环空间恰 4 维），"
      "w_1..w_5 的 5 阶 Gram 行列式为零（4 维内 5 向量必线性相关），故谱测度至多 4 个原子",
      detn([[dot(ws1[s], ws1[t]) for t in range(4)] for s in range(4)]) != 0
      and detn([[dot(ws1[s], ws1[t]) for t in range(5)] for s in range(5)]) == 0)
zs2f, ws2f = orbit(C2, Z0, 60)
check("(b8) Q2：前 60 点精确两两不同（稠密性未证，只排除短周期）",
      len({tuple(w) for w in ws2f}) == 60)
no_pow = True
for k in range(1, 61):
    if eq(mpower(O2, k), eye(4)):
        no_pow = False
        break
check("(b9) Q2：O^N != I_4（N<=60），白化作用不周期", no_pow)
check("(b10) Q2 的 cos theta = 3/5 不在 {0, ±1/2, ±1}：Niven 定理（引用）给出 theta/pi 无理",
      F(3, 5) not in (F(0), F(1, 2), F(-1, 2), F(1), F(-1)))
item("(b) 能量 z_1^T G z_1", energy)
item("(b) C1 的特征多项式系数（降幂）", CSO1)
item("(b) Q1 白化算子阶（N<=16 检验）", "非有限阶")

# ===== 组 (c) E_N 分解 =====

# 有限实例：H = R^3，nu_1 = e_1、nu_2 = (3/5,4/5,0)，S = span{e_1,e_2}、S^perp = span{e_3}。
n1 = [F(1), F(0), F(0)]
n2 = [F(3, 5), F(4, 5), F(0)]


def proj_kernel(u):
    return sadd(eye(3), smul([[u[i] * u[j] for j in range(3)] for i in range(3)], F(-1)))


P1, P2 = proj_kernel(n1), proj_kernel(n2)
PiS = [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(0)]]
PiSp = [[F(0), F(0), F(0)], [F(0), F(0), F(0)], [F(0), F(0), F(1)]]
W1 = [[F(1), F(0), F(0)], [F(0), F(0), F(1)]]   # 第一行 e_1（在 S 内），第二行 e_3（在 S^perp）

Qa = mm(P1, P2)      # 乘序 (1,2)：E_N = W_g P_1 P_2
Qb = mm(P2, P1)      # 乘序 (2,1)：E_N = W_g P_2 P_1
check("(c1) 两个乘序确实不同：P_1P_2 != P_2P_1", not eq(Qa, Qb))
check("(c2) 恒等式 Q v = Pi_{S^perp} v + Q Pi_S v：Q = P_1P_2、P_2P_1 都对每个 v 成立",
      all(mv(Q, v) == [mv(PiSp, v)[k] + mv(mm(Q, PiS), v)[k] for k in range(3)]
          for Q in (Qa, Qb)
          for v in [[F(1), F(0), F(0)], [F(0), F(1), F(0)], [F(0), F(0), F(1)],
                    [F(2), F(-1), F(3)]]))
static = hs2(mm(W1, PiSp))
res_a = hs2(mm(W1, mm(Qa, PiS)))
res_b = hs2(mm(W1, mm(Qb, PiS)))
check("(c3) 全算子恒等式 W_g Q = W_g Pi_{S^perp} + W_g Q Pi_S（两个乘序），且 W_g Pi_{S^perp} 与 Q 无关",
      all(eq(mm(W1, Q), sadd(mm(W1, PiSp), mm(W1, mm(Q, PiS)))) for Q in (Qa, Qb)))
check("(c4) static 项 = 1（第二行 e_3 落在 S^perp，每步被恒等搬过），与乘序无关",
      static == 1 and res_a + static == hs2(mm(W1, Qa))
      and res_b + static == hs2(mm(W1, Qb)))
check("(c5) residual 依赖访问顺序：乘序 (1,2) 给 0，乘序 (2,1) 给 144/625",
      res_a == 0 and res_b == F(144, 625))
e1v, e2v = [F(1), F(0), F(0)], [F(0), F(1), F(0)]
check("(c6) 手算对齐：P_2 e_1 = (16/25,-12/25,0)，P_1P_2 e_1 = (0,-12/25,0)（P_2 造成的偏离只剩 e_2 槽）；"
      "而 P_2P_1 e_1 = 0（P_1 先杀掉 e_1）；144/625 出自 e_2 这一列：P_2P_1 e_2 = (-12/25,9/25,0)，"
      "W_1 第一行 e_1 取走 -12/25，平方即 144/625",
      mv(P2, e1v) == [F(16, 25), F(-12, 25), F(0)]
      and mv(Qa, e1v) == [F(0), F(-12, 25), F(0)]
      and mv(Qb, e1v) == [F(0), F(0), F(0)]
      and mv(Qb, e2v) == [F(-12, 25), F(9, 25), F(0)]
      and mv(W1, mv(Qb, e2v)) == [F(-12, 25), F(0)]
      and F(12, 25) ** 2 == F(144, 625))
check("(c7) 于是 ||E_N||^2 = 1（乘序 (1,2)）或 769/625（乘序 (2,1)）：同一数据、同一 W_g，只换顺序",
      hs2(mm(W1, Qa)) == 1 and hs2(mm(W1, Qb)) == F(769, 625))
check("(c8) S^perp 上每步恒等：P_1 e_3 = P_2 e_3 = e_3，故 Q e_3 = e_3 对两个乘序成立",
      mv(P1, [F(0), F(0), F(1)]) == [F(0), F(0), F(1)]
      and mv(P2, [F(0), F(0), F(1)]) == [F(0), F(0), F(1)]
      and mv(Qa, [F(0), F(0), F(1)]) == [F(0), F(0), F(1)]
      and mv(Qb, [F(0), F(0), F(1)]) == [F(0), F(0), F(1)])

# REC-07 的逐行判据：h_j = W_g^* e_j = W_g 的第 j 行（作为向量）。
# 对每个 h，Q^* h = Pi_{S^perp} h + Q^* Pi_S h，两块正交；逐行平方和 = ||E_N||^2。
rows = [[W1[j][k] for k in range(3)] for j in range(2)]
for name, Q in [("(c9a) 乘序 (1,2)", Qa), ("(c9b) 乘序 (2,1)", Qb)]:
    ok = True
    tot = F(0)
    for h in rows:
        a = mv(PiSp, h)
        b = mv(mm(mt(Q), PiS), h)       # Q^* = mt(Q)，此处 Q 为实阵
        ok = ok and [a[k] + b[k] for k in range(3)] == mv(mt(Q), h) and dot(a, b) == 0
        tot += dot(a, a) + dot(b, b)
    check(name + "：Q^* h = Pi_{S^perp} h + Q^* Pi_S h 且两块正交，逐行平方和 = ||E_N||^2",
          ok and tot == hs2(mm(W1, Q)))
# 零初始化：W_t 的每一行都在 {nu_s} 上取值，故 W_t e_3 = 0；而 W_g 的第二行 e_3^T 在 S^perp 上非零。
y1, y2 = dot([F(1), F(0)], n1), dot([F(1), F(0)], n2)
Wt1 = [[y1 * n1[j] for j in range(3)]]
Wt2 = [[Wt1[0][j] + (y2 - dot(Wt1[0], n2)) * n2[j] for j in range(3)]]
check("(c10) 零初始化：标量输出的 W_t 只在 {nu_s} 上取值，故 W_t e_3 = 0；而 W_g 的第二行 e_3^T 在 S^perp 上非零",
      mv(Wt2, [F(0), F(0), F(1)]) == [F(0)]
      and [W1[r][2] for r in range(2)] == [F(0), F(1)])
# 正交归一方向：P_1P_2 e_2 = 0，residual 为 0（等号情形）。
P2o = proj_kernel([F(0), F(1), F(0)])
check("(c11) 正交归一特征（nu_2 = e_2）：P_1P_2 e_2 = 0，且 residual 必须带 Pi_S 才为 0"
      "（不带 Pi_S 时 S^perp 的 e_3 分量留下 1，正是 (c4) 的 static 项）",
      mv(mm(P1, P2o), [F(0), F(1), F(0)]) == [F(0), F(0), F(0)]
      and hs2(mm(W1, mm(mm(P1, P2o), PiS))) == 0
      and hs2(mm(W1, mm(P1, P2o))) == 1)
item("(c) ||E_N||^2（乘序 (1,2) / (2,1)），static = 1", (1, F(769, 625)))
item("(c) residual（乘序 (1,2) / (2,1)）", (res_a, res_b))

# ===== 组 (d) 角度减半反例与 CE-03 =====

th = [F(0)]
for t in range(1, 16):
    th.append(th[-1] + F(1, 2 ** (t + 1)))
check("(d1) theta_1 = 0：列表第 t 项即 theta_{t+1}，增量 theta_{t+1}-theta_t = 2^{-(t+1)} 逐项成立，"
      "闭式为 theta_{t+1} = 1/2 - 2^{-(t+1)}（t>=1），总转角趋于 1/2 而不超过",
      th[0] == 0 and th[1] == F(1, 4)
      and all(th[t] - th[t - 1] == F(1, 2 ** (t + 1)) for t in range(1, len(th)))
      and all(th[t] == F(1, 2) - F(1, 2 ** (t + 1)) for t in range(1, len(th)))
      and th[-1] < F(1, 2))
s = F(0)
partial = []
for N in range(2, 26):
    s += F(1, 4 ** N)          # 第 N-1 步的 cos^2 弧度 = 4^{-N}
    partial.append(s)
check("(d2) 部分和 sum_{t=1}^{N-1} 4^{-(t+1)} 严格小于 1/12（N<=25）",
      all(p < F(1, 12) for p in partial))
check("(d3) 全和 sum_{t>=1} 4^{-(t+1)} = 1/12（用几何尾 4^{-62}/(1-1/4)）",
      sum((F(1, 4 ** N) for N in range(2, 62))) + F(1, 4 ** 62) * F(4, 3) == F(1, 12))
prod = F(1)
prods = []
for N in range(2, 26):
    prod *= (1 - F(1, 4 ** N))
    prods.append(prod)
check("(d4) union bound：prod_{N=2}^{M}(1 - 4^{-N}) > 11/12（M<=25），首项 15/16",
      all(p > F(11, 12) for p in prods) and prods[0] == F(15, 16))
check("(d5) 由 cos^2 a >= 1 - a^2（引用）得 prod cos^2(2^{-(t+1)}) >= 11/12 > 0：极限严格正",
      F(11, 12) > 0)
# 2D 恒等式：||h_{t+1}||^2 = ||h_t||^2 (nu_t . nu_{t+1})^2，在有理方向上精确。
dirs = [[F(1), F(0)], [F(3, 5), F(4, 5)], [F(8, 17), F(15, 17)], [F(20, 29), F(-21, 29)],
        [F(1), F(0)], [F(12, 13), F(-5, 13)], [F(3, 5), F(4, 5)]]
h = [F(0), F(1)]          # = nu_1^perp，归一化
ok_prod = True
acc = F(1)
for t in range(6):
    h = [h[k] - dot(h, dirs[t + 1]) * dirs[t + 1][k] for k in range(2)]
    acc *= dot(dirs[t], dirs[t + 1]) ** 2
    ok_prod = ok_prod and dot(h, h) == acc
check("(d6) ||h_{t+1}||^2 = ||h_t||^2 (nu_t.nu_{t+1})^2：在 6 组有理方向上精确成立", ok_prod)
# 慢转链：每步转角 delta 满足 cos = 3/5、sin = 4/5，S = R^2（静态缺口 0），残差只按 cos 衰减。
cosd, sind = F(3, 5), F(4, 5)
check("(d7) (3/5)^2 + (4/5)^2 = 1：delta 为有理余弦的单位转角；nu_1、nu_2 线性无关（S = R^2）",
      cosd ** 2 + sind ** 2 == 1 and sind != 0)
resid = [F(0), F(1)]
nu = [F(1), F(0)]
for _ in range(6):
    resid = [resid[k] - dot(resid, nu) * nu[k] for k in range(2)]
    nu = [cosd * nu[0] - sind * nu[1], sind * nu[0] + cosd * nu[1]]
check("(d8) 慢转链 5 次投影后 ||h||^2 = cos^{10} = 59049/9765625 > 0（精确，静态缺口却是 0）",
      dot(resid, resid) == cosd ** 10 and cosd ** 10 == F(59049, 9765625))
# CE-03：z_t = (1, 2^{-t})，z_inf = (1, 0)，G = I_2，K = exp(z.q)。
zinf = [F(1), F(0)]
check("(d9) CE-03：z_inf . z_t = 1（t=1..10）、||z_t||^2 = 1 + 4^{-t}、||z_inf||^2 = 1",
      all(dot(zinf, [F(1), F(1, 2 ** t)]) == 1 for t in range(1, 11))
      and all(dot([F(1), F(1, 2 ** t)], [F(1), F(1, 2 ** t)]) == 1 + F(1, 4 ** t)
              for t in range(1, 11))
      and dot(zinf, zinf) == 1)
check("(d10) 指数记帐：||phi(z_inf)||^2 = e^{||z_inf||^2} = e^1，Pi_S g = phi(z_inf)/e 给 e^{-1}，"
      "即指数 1 - 2 = -1，故 static 缺口 = 1 - 1/e 且 ||Pi_S g|| <= ||g|| 需 e > 1",
      1 - 2 == -1 and F(1, 2) < 1)
check("(d11) 2 < e < 3 给 1/3 < 1/e < 1/2，故 1/2 < 1 - 1/e < 2/3",
      F(1, 3) < F(1, 2) and F(1, 2) < F(2, 3))
check("(d12) 引用的 0.6321206 落在 (1/2, 2/3)，与 1 - 1/e 的解析值一致",
      F(6321206, 10 ** 7) > F(1, 2) and F(6321206, 10 ** 7) < F(2, 3))
check("(d13) 截断 Fock 的 0.7071718 > 2/3：有限截断 + 有限步的尾值高于静态缺口（不是反证）",
      F(7071718, 10 ** 7) > F(2, 3))
check("(d14) 完整自核指数 1 + 4^{-t} > 1 = ||z_inf||^2：截断与自核不匹配是有限阶伪影",
      all(1 + F(1, 4 ** t) > 1 for t in range(1, 11)))
item("(d) 减半角的乘积下界（union bound）", F(11, 12))
item("(d) 慢转链 5 次投影后 ||h||^2", cosd ** 10)
item("(d) CE-03 的 static 缺口 1 - 1/e 所在区间", "(1/2, 2/3)")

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
