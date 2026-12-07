# -*- coding: utf-8 -*-
"""REC-07 乘序与强收敛量词的作者侧精确复核（不构成审稿结论）。

被核对象：inputs/02_CKD_Current_Theory_Snapshot.md 行 3187-3192（分解式）、
行 3212-3228（REC-07 正文）、行 3302-3303（下游 R^T）、行 3991-4001（证明索引）。
核对点编号沿用 reviews/REC-07_review_readiness_quartz.md 的 A-D。

全部 fractions.Fraction，无浮点、无容差。矩阵按行存储；P_t = I - nu_t nu_t^T / kappa_t。
快照约定 E_N = W_g P_N（本脚本沿用该约定，不换号）。

只核有限维、有限步的代数恒等式与量词落点；不核几乎必然极限，不核 REC-08/10 的窗口常数。
"""

from fractions import Fraction as F

CHECKS = []
ITEMS = []


def check(name, ok):
    CHECKS.append((name, bool(ok)))


def item(name, value):
    ITEMS.append((name, value))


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


def madd(A, B):
    return [[A[i][j] + B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def msub(A, B):
    return [[A[i][j] - B[i][j] for j in range(len(A[0]))] for i in range(len(A))]


def mscale(c, A):
    c = F(c)
    return [[c * x for x in r] for r in A]


def same(A, B):
    return A == B


def frob2(A):
    return sum(x * x for r in A for x in r)


def vdot(u, v):
    return sum(F(a) * F(b) for a, b in zip(u, v))


def outer(v):
    return [[F(v[i]) * F(v[j]) for j in range(len(v))] for i in range(len(v))]


def proj(v, kappa=1):
    n = len(v)
    return msub(eye(n), mscale(F(1) / F(kappa), outer(v)))


def prod(mats):
    out = mats[0]
    for M in mats[1:]:
        out = mm(out, M)
    return out


def act(A, v):
    return [sum(A[i][t] * v[t] for t in range(len(v))) for i in range(len(A))]


# ===== 组 (a) 乘序：E_t = E_{t-1} P_t，且 E_N = -W_g P_1...P_N（W 约定） =====

nu1 = [F(3, 5), F(4, 5)]
nu2 = [F(1), F(0)]
P1 = proj(nu1)
P2 = proj(nu2)
Wg1 = mat([[1, 2]])          # 1x2
E0 = mscale(-1, Wg1)         # E_0 = W_0 - W_g

# 真实 source 步：W_t = W_{t-1} + (W_g - W_{t-1}) nu_t nu_t^T / kappa_t
W1 = madd(mat([[0, 0]]), mm(msub(Wg1, mat([[0, 0]])), outer(nu1)))
E1 = msub(W1, Wg1)
check("(a1) 真实 source 步给 E_1 = (W_1 - W_g) = E_0 P_1", same(E1, mm(E0, P1)))
check("(a2) 且 E_1 = -W_g P_1", same(E1, mscale(-1, mm(Wg1, P1))))

W2 = madd(W1, mm(msub(Wg1, W1), outer(nu2)))
E2 = msub(W2, Wg1)
check("(a3) E_2 = E_1 P_2（误差右乘当步投影）", same(E2, mm(E1, P2)))
check("(a4) E_2 = E_0 P_1 P_2（时间递增自左向右）", same(E2, prod([E0, P1, P2])))
check("(a5) E_2 = -W_g P_1 P_2", same(E2, mscale(-1, prod([Wg1, P1, P2]))))
check("(a6) 把乘序读反 E_0 P_2 P_1 不等于 E_2", not same(E2, prod([E0, P2, P1])))
item("E_2", E2)
item("E_0 P_2 P_1", prod([E0, P2, P1]))

# ===== 组 (b) 窗口：E_{t+m-1} = E_{t-1} R^T，R = P_{t+m-1}...P_t =====

R12 = prod([P2, P1])
check("(b1) R_{1,2} = P_2 P_1（最右最早）", same(R12, mm(P2, P1)))
check("(b2) E_2 = E_0 R_{1,2}^T", same(E2, mm(E0, tr(R12))))
check("(b3) 右乘因子是 R^T 不是 R：E_0 R != E_2", not same(mm(E0, R12), E2))
check("(b4) P_t 自伴故 R^T = P_1 P_2", same(tr(R12), mm(P1, P2)))
check("(b5) R^T 是 E_0 到 E_2 的右乘算子，R 不是", same(mm(E0, tr(R12)), E2))

# 去掉 1/kappa 的变体：Q = I - phi phi^T 仍自伴（外积对称），但不再是投影。
# 收缩来自归一化（P_t 单位），不来自对称性；R 与 R^T 的分叉只能靠
# P_1、P_2 不可换来显现（组 (a)(b) 的选点正是为此）。
phi = [F(3), F(4)]                                # kappa = 25，未归一化
Q1 = msub(eye(2), outer(phi))
check("(b6) Q = I - phi phi^T 自伴但不是投影（Q^2 != Q）",
      same(tr(Q1), Q1) and not same(mm(Q1, Q1), Q1))
E0u = mscale(-1, Wg1)
check("(b7) 该变体第一步就放大：||E_0 Q||_F^2 > ||E_0||_F^2",
      frob2(mm(E0u, Q1)) > frob2(E0u))

# ===== 组 (c) 分解式与残差恒等式（H = R^3, S = span{e1,e2}） =====

n1 = [F(1), F(0), F(0)]
n2 = [F(3, 5), F(4, 5), F(0)]
A1 = proj(n1)
A2 = proj(n2)
M = mm(A1, A2)                       # P_N = P_1 P_2, N >= 2
check("(c1) P_1, P_2 各自幂等", same(mm(A1, A1), A1) and same(mm(A2, A2), A2))
check("(c2) P_1 P_2 P_2 = P_1 P_2（N >= 2 后不再变化）", same(mm(M, A2), M))
check("(c3) 投影之积一般不是投影：M^2 != M", not same(mm(M, M), M))

PI_S = mat([[1, 0, 0], [0, 1, 0], [0, 0, 0]])
PI_P = msub(eye(3), PI_S)
check("(c4) P_2 保持 S：P_2 Pi_S = Pi_S P_2", same(mm(A2, PI_S), mm(PI_S, A2)))
check("(c5) P_2 在 S^perp 上恒等：P_2 Pi_P = Pi_P", same(mm(A2, PI_P), PI_P))
check("(c6) P_N 在 S^perp 上恒等：P_N Pi_P = Pi_P", same(mm(M, PI_P), PI_P))
check("(c7) P_N 保持 S：P_N Pi_S = Pi_S P_N", same(mm(M, PI_S), mm(PI_S, M)))
check("(c8) P_N^* 也保持 S 且在 S^perp 恒等", same(mm(tr(M), PI_S), mm(PI_S, tr(M)))
      and same(mm(tr(M), PI_P), PI_P))

Wg3 = mat([[1, 2, 3], [4, 5, 6]])    # 2x3
EN = mm(Wg3, M)                      # E_N = W_g P_N，2x3
static = mm(Wg3, PI_P)
resid = mm(mm(Wg3, M), PI_S)
check("(c9) ||E_N||^2 = ||W_g Pi_perp||^2 + ||W_g P_N Pi_S||^2",
      frob2(EN) == frob2(static) + frob2(resid))
item("frob2(E_N)", frob2(EN))
item("frob2(static)", frob2(static))
item("frob2(resid)", frob2(resid))

# 残差恒等式：左边 = sum_j ||(P_N^* - Pi_perp) W_g^* e_j||^2，右边必须是 P_N^*
def resid_identity(Pstar):
    total = F(0)
    for j in range(2):
        w = [Wg3[j][i] for i in range(3)]       # W_g^* e_j，落在 H 里
        diff = act(msub(Pstar, PI_P), w)
        total += vdot(diff, diff)
    return total


s_star = resid_identity(tr(M))
s_plain = resid_identity(M)
check("(c10) 残差恒等式用 P_N^* 时等于 frob2(resid)", s_star == frob2(resid))
check("(c11) 误写成 P_N 时给不同的数（核对点 D）", s_plain != s_star)
item("sum_j with P_N^*", s_star)
item("sum_j with P_N (wrong)", s_plain)

# ===== 组 (d) 量词落点：只在 ran W_g^* 上成立（H = R^2, S = R^2） =====

v1 = [F(1), F(0)]
v2 = [F(3, 5), F(4, 5)]
B1 = proj(v1)
B2 = proj(v2)
MB = mm(B1, B2)
Wg2 = mat([[1, 0]])                  # 1x2, ran W_g^* = span{e1}
EN2 = mm(Wg2, MB)
check("(d1) E_2 = W_g P_1 P_2 = 0（W_g 与幸存方向正交）", frob2(EN2) == 0)

e1 = [F(1), F(0)]
e2 = [F(0), F(1)]

MBstar_e2 = act(tr(MB), e2)
MB_e2 = act(MB, e2)
check("(d2) P_N^* e_2 != 0，不趋于 Pi_perp e_2 = 0（S = R^2）",
      MBstar_e2 != [F(0), F(0)])
check("(d3) 全空间收敛为假：HS 误差已为 0，而 e_2 上不收敛",
      frob2(EN2) == 0 and MBstar_e2 != [F(0), F(0)])
check("(d4) P_N e_2 != P_N^* e_2（两种写法在此已不同）", MB_e2 != MBstar_e2)
check("(d5) 限定在 ran W_g^* = span{e1} 上成立：P_N^* e_1 = 0", act(tr(MB), e1) == [F(0), F(0)])
item("P_N^* e_2", MBstar_e2)
item("P_N e_2", MB_e2)

# ===== 组 (e) 有限维输出被用到：求和只对输出维那 d 个基向量做 =====
# 用组 (c) 的帧（H = R^3、W_g 为 2x3），此时误差非零，检验才非平凡。

Mstar = tr(M)
sum_d = F(0)
for j in range(2):
    w = [Wg3[j][i] for i in range(3)]           # W_g^* e_j，落在 H 里
    u = act(Mstar, w)
    sum_d += vdot(u, u)
check("(e1) ||W_g P_N||_F^2 = sum_{j=1}^{d} ||P_N^* W_g^* e_j||^2（d = 2）",
      sum_d == frob2(EN))

# e_3 = (0,0,1) 不在 ran W_g^* = span{(1,2,3),(4,5,6)} 里
in_range = False
for a in [F(k, 6) for k in range(-12, 13)]:
    for b in [F(k, 6) for k in range(-12, 13)]:
        if [a * 1 + b * 4, a * 2 + b * 5, a * 3 + b * 6] == [F(0), F(0), F(1)]:
            in_range = True
check("(e2) e_3 不在 ran W_g^* 里（否则下面的检验无意义）", not in_range)
u_extra = act(Mstar, [F(0), F(0), F(1)])
extra = vdot(u_extra, u_extra)
check("(e3) 把范围外的方向也加进求和会超出 ||W_g P_N||_F^2（范围限制是必要的）",
      sum_d + extra > frob2(EN))
item("sum over d basis", sum_d)
item("sum with extra direction", sum_d + extra)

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
