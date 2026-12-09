"""Exact independent physical resolvent checks by Cayley-Hamilton and coherent coordinates."""
import json
from collections import Counter

from sympy import QQ, QQ_I

C = QQ_I
O, I = C.one, C(0, 1)
Z = C.zero
checks = Counter()


def require(name, condition):
    if not condition:
        raise AssertionError(name)
    checks[name] += 1


def dot(a, b):
    return sum((x * y for x, y in zip(a, b, strict=True)), Z)


def conjugate(a):
    return C(a.x, -a.y)


def evaluate(poly, x):
    value = Z
    for a in reversed(poly):
        value = value * x + a
    return value


def derivative(poly):
    return [k * a for k, a in enumerate(poly) if k]


def matvec(mat, x):
    return [dot(row, x) for row in mat]


def plus(a, b):
    return [x + y for x, y in zip(a, b, strict=True)]


def solve_copy(mat, target):
    rows = [r[:] + [t] for r, t in zip(mat, target, strict=True)]
    for j in range(len(rows)):
        # The three distinct coherent centres have an SPD Gram matrix.
        rows[j] = [v / rows[j][j] for v in rows[j]]
        for i in range(len(rows)):
            if i != j:
                k = rows[i][j]
                rows[i] = [v - k * a for v, a in zip(rows[i], rows[j], strict=True)]
    return [row[-1] for row in rows]


def gram_inner(x, y, gram):
    return dot(matvec(gram, x), [conjugate(v) for v in y])


def rank_one(x, j, d, gram):
    result = x[:]
    result[j] -= d * dot(gram[j], x)
    return result


def resolvent_polys(M, y):
    n = len(y)
    det = [O]
    for i in range(n):
        lam = M[i][i]
        det = [x - lam * v for x, v in zip(det + [Z], [Z] + det, strict=True)]
    powers = [y]
    for _ in range(n):
        powers.append(matvec(M, powers[-1]))
    numerator = []
    for j in range(n):
        coefficients = [
            sum((det[k] * powers[h - k][j] for k in range(h + 1)), Z)
            for h in range(n + 1)
        ]
        require("Cayley-Hamilton remainder", coefficients.pop() == Z)
        numerator.append(coefficients)
    return det, numerator


def bilinear(x, y):
    return x[0] * (3 * y[0] + y[1]) + x[1] * (y[0] + 4 * y[1])


def pow2(e):
    return C(QQ(2) ** e)


def run(T):
    # x0=0, x1=1, x[t+1]=-x[t]-x[t-1]. All three self-kernels differ.
    centres = [(1, 0), (-1, 1), (0, -1)]
    phases = [i % 3 for i in range(T)]
    energies = [bilinear(x, x) for x in centres]
    roots = list(map(pow2, energies))
    physical = [
        [pow2(2 * (bilinear(x, y) - energies[j])) for j, y in enumerate(centres)]
        for x in centres
    ]
    gram = [
        [pow2(2 * bilinear(x, y) - energies[i] - energies[j])
         for j, y in enumerate(centres)]
        for i, x in enumerate(centres)
    ]
    labels = [C(-a - b) for a, b in centres]
    b = [y / k for y, k in zip(labels, roots, strict=True)]
    target = solve_copy(gram, b)
    drives = [solve_copy(gram, [b[i] * physical[i][j] for i in range(3)]) for j in range(3)]
    Q = [[physical[i][j] if s <= t else Z for s, j in enumerate(phases)] for t, i in enumerate(phases)]
    weights = [sum(row, Z) for row in Q]
    A = [[a / w for a in row] for row, w in zip(Q, weights, strict=True)]
    ident = [[C(int(i == j)) for j in range(T)] for i in range(T)]
    M = [[ident[i][j] - A[i][j] for j in range(T)] for i in range(T)]
    J = [[ident[i][j] - Q[i][j] for j in range(T)] for i in range(T)]
    yy = [labels[i] for i in phases]
    star = yy[:]
    term = yy
    for _ in range(1, T):
        term = matvec(J, term)
        star = plus(star, term)
    require("physical source inverse", matvec(Q, star) == yy)
    det, num = resolvent_polys(M, yy)
    det2, numstar = resolvent_polys(M, star)
    require("shared determinant", det2 == det)
    # The scalar diagonal is the actual physical denominator even in normalized coordinates.
    for t, i in enumerate(phases):
        for s, j in enumerate(phases[:t + 1]):
            require("physical similarity", roots[j] * Q[t][s] == roots[i] * gram[i][j])
    qs = [QQ(1), QQ(2, 5), QQ(-3, 4), QQ(1, 202)]
    phases_w = [-O, O] + [C((1 - q*q) / (1 + q*q), 2*q / (1 + q*q)) for q in qs]
    for rho in [O, O + C(QQ(1, 8*T))]:
        for lam in phases_w:
            w = rho * lam
            if w == O:
                require("removable point at w=1 for full resolvent", evaluate(det, w) != Z)
                continue
            p = w / (O - w)
            dw_dp = (O - w)**2
            den, dden = evaluate(det, w), evaluate(derivative(det), w)
            require("contour denominator nonzero", den != Z)
            H, Hp, E, Eproj = [Z]*3, [Z]*3, target[:], target[:]
            for t, j in enumerate(phases):
                H = plus(H, drives[j])
                z = weights[t]
                d = p / (z + p)
                dh = z / (z + p)**2
                G = evaluate(num[t], w) / den
                Gp = (evaluate(derivative(num[t]), w) - G * dden) / den
                expected = (O - w) * G / roots[j]
                slope = dw_dp * ((O - w) * Gp - G) / roots[j]
                val = dot(gram[j], H)
                u = val / (z + p)
                require("physical homogeneous vs Cayley-Hamilton", u == expected)
                require("physical derivative vs differentiated quotient", (dot(gram[j], Hp) - u) / (z + p) == slope)
                require("actual source projection", dot(gram[j], Eproj) == star[t]/roots[j])
                s = (star[t]/roots[j]) / (O - w*(O - O/z))
                s += (O + p) * d * (dot(gram[j], Eproj) - dot(gram[j], E))
                require("propagated source vs Cayley-Hamilton", s == evaluate(numstar[t], w) / den / roots[j])
                Hp = rank_one(Hp, j, d, gram)
                Hp[j] -= dh * val
                H = rank_one(H, j, d, gram)
                E = rank_one(E, j, d, gram)
                Eproj = rank_one(Eproj, j, O, gram)

    # Nonconstant complex multipliers in the disk and all six contiguous backward lengths.
    coeffs = [C(QQ(1,2),QQ(1,3)), C(QQ(4,3),QQ(-1,5)), C(QQ(3,4),QQ(1,4))]
    x0 = [O + I, -I, O]
    gamma = min((O - (O-d)*conjugate(O-d)).x for d in coeffs)
    for start in range(3):
        sequence = [(t + start) % 3 for t in range(6)]
        x = x0[:]
        measured = []
        ds = []
        for t, j in enumerate(sequence):
            d = coeffs[j]
            m = dot(gram[j], x)
            v = rank_one(x, j, d, gram)
            loss = O - (O-d)*conjugate(O-d)
            require("complex energy", gram_inner(x, x, gram)-gram_inner(v, v, gram) == loss*m*conjugate(m))
            require("accretive inverse diagonal", (O/d).x - QQ(1,2) >= gamma/8)
            endpoint = [C(int(i == j)) for i in range(3)]
            for k in reversed(sequence[:t]):
                endpoint = rank_one(endpoint, k, conjugate(coeffs[k]), gram)
            require("chronological adjoint orientation", gram_inner(x0, endpoint, gram) == m)
            ds.append(d*m)
            require("complex causal sampling inverse",
                    ds[t]/d + sum((gram[j][k]*a for k,a in zip(sequence[:t], ds[:t], strict=True)), Z)
                    == dot(gram[j], x0))
            measured.append(m*conjugate(m))
            x = v
        require("coercive window energy", gamma * sum(measured, Z).x <= gram_inner(x0,x0,gram).x)


if __name__ == "__main__":
    for t in (1, 3, 7, 10):
        run(t)
    print(json.dumps({"example": "x[t+1]=-x[t]-x[t-1], G=2 log(2) [[3,1],[1,4]], x0=0, x1=1",
                      "method": "Physical characteristic-polynomial resolvents vs projected coherent-state dynamics in Q(i)",
                      "prefixes": [1,3,7,10], "counts": dict(sorted(checks.items())), "total": sum(checks.values())},
                     indent=2))
