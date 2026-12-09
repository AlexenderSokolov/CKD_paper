"""Independent exact algebra on a different physical period-three system.

No quadrature, floating point, fitted asymptotic, or author implementation is
used.  The infinite-limit assertions are audited analytically in the review.
"""
from fractions import Fraction as F
from dataclasses import dataclass
import json


@dataclass(frozen=True)
class G:
    re: F = F(0)
    im: F = F(0)

    def __add__(self, other):
        other = lift(other)
        return G(self.re + other.re, self.im + other.im)

    __radd__ = __add__

    def __neg__(self):
        return G(-self.re, -self.im)

    def __sub__(self, other):
        return self + (-lift(other))

    def __rsub__(self, other):
        return lift(other) - self

    def __mul__(self, other):
        other = lift(other)
        return G(self.re * other.re - self.im * other.im,
                 self.re * other.im + self.im * other.re)

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = lift(other)
        return self * other.conj() * (1 / other.abs2())

    def conj(self):
        return G(self.re, -self.im)

    def abs2(self):
        return self.re ** 2 + self.im ** 2


def lift(x):
    return x if isinstance(x, G) else G(F(x))


# x_{t+1}=-x_t-x_{t-1}, x_1=2,x_0=-1, Gmetric=diag(2 log 2,4 log 2).
states = ((2, -1), (-1, 2), (-1, -1))
labels = [-a-b for a, b in states]
def exponent(x, y):
    return 2*x[0]*y[0] + 4*x[1]*y[1]

K = [[F(2) ** exponent(x, y) for y in states] for x in states]
roots = [F(2) ** (exponent(x, x)//2) for x in states]
H = [[K[i][j]/roots[i]/roots[j] for j in range(3)] for i in range(3)]
Q = [[K[i][j]/K[j][j] for j in range(3)] for i in range(3)]
assert len(set(K[i][i] for i in range(3))) == 3
assert H[0][1] != H[1][2]  # actual kernel is not convolution on this cycle
assert sum(labels) == 0


def form(x, y):
    return sum((x[i].conj() * y[j] * H[i][j]
                for i in range(3) for j in range(3)), G())


energy_checks = pairing_checks = projection_checks = resolvent_checks = 0
for T in range(1, 26):
    x = [G(F((-1)**j*(j+3), 2*j+1), F(j % 5-2, j+2)) for j in range(T)]
    # An arbitrary rational decreasing weight verifies the full Abel identity.
    omega = [F(1, (t+1)*(t+3)) for t in range(T)]
    Z = [sum(Q[t % 3][s % 3] for s in range(t+1)) for t in range(T)]
    coeff = [G(), G(), G()]
    V = []
    lhs = G()
    for t in range(T):
        coeff[t % 3] += x[t]
        query = sum((coeff[j]*H[t % 3][j] for j in range(3)), G())
        lhs += 2*omega[t]*x[t].conj()*query
        value = form(coeff, coeff)
        assert value.im == 0
        V.append(value.re)
    rhs = omega[-1]*V[-1]
    rhs += sum((omega[t]-omega[t+1])*V[t] for t in range(T-1))
    rhs += sum(omega[t]*x[t].abs2() for t in range(T))
    assert lhs.re == rhs
    energy_checks += 1

    # Pair the true derivative-feature drive by phase counts, independently
    # of the author's double-prefix block routine.
    h_eval = [G(), G(), G()]
    prefix_coeff = [G(), G(), G()]
    pairings = []
    corrections = []
    left = G()
    for t in range(T):
        drive = [G(F(labels[i])*Q[i][t % 3]/roots[i]) for i in range(3)]
        h_eval = [h_eval[i]+drive[i] for i in range(3)]
        prefix_coeff[t % 3] += x[t]
        left += omega[t]*x[t].conj()*h_eval[t % 3]
        pairings.append(sum((prefix_coeff[i].conj()*h_eval[i]
                             for i in range(3)), G()))
        if t+1 < T:
            next_drive = [G(F(labels[i])*Q[i][(t+1) % 3]/roots[i])
                          for i in range(3)]
            corrections.append(sum((prefix_coeff[i].conj()*next_drive[i]
                                    for i in range(3)), G()))
    right = omega[-1]*pairings[-1]
    right += sum(((omega[t]-omega[t+1])*pairings[t]
                  -omega[t+1]*corrections[t] for t in range(T-1)), G())
    assert left == right
    pairing_checks += 1

parameters = [G(F(-1, 2), F(3)), G(F(0), F(2)),
              G(F(1, 3), F(1, 4)), G(F(2), F(5)), G(F(21), F(-7))]
size = 27
Z = [sum(Q[t % 3][s % 3] for s in range(t+1)) for t in range(size)]
for p in parameters:
    # Phase-feature evaluation recursion versus the full causal matrix equation.
    state = [G(F(labels[i])*Q[i][0]/roots[i]) for i in range(3)]
    solution = []
    for t in range(size):
        i = t % 3
        value = state[i]/(Z[t]+p)
        solution.append(value)
        lhs = value+p*sum((H[i][j % 3]*solution[j] for j in range(t+1)), G())/Z[t]
        assert lhs == G(F(labels[i])/roots[i])
        resolvent_checks += 1
        damp = p/(Z[t]+p)
        old = state[i]
        state = [state[j]-damp*old*H[j][i]
                 +G(F(labels[j])*Q[j][(t+1) % 3]/roots[j]) for j in range(3)]

        v = [G(F(2, 3), F(1, 7)), G(F(-4, 9), F(5, 6)), G(F(1, 11), F(-3, 5))]
        measurement = sum((v[j]*H[i][j] for j in range(3)), G())
        after = v[:]
        after[i] -= damp*measurement
        beta = (-2*Z[t]*p.re-p.abs2())/(Z[t]+p).abs2()
        assert form(after, after)-form(v, v) == G(beta*measurement.abs2())
        if p.re >= 0:
            assert beta <= 0
        projection_checks += 1

print(json.dumps({
    "model": "period three, x_next=-x_current-x_previous; actual G=diag(2 log 2,4 log 2)",
    "physical_labels": labels,
    "unequal_self_kernels": [str(K[i][i]) for i in range(3)],
    "arithmetic": "exact Gaussian rationals; arbitrary complex prefix inputs",
    "complex_weighted_energy_identities": energy_checks,
    "physical_drive_Abel_pairings": pairing_checks,
    "physical_resolvent_rows": resolvent_checks,
    "complex_projection_energy_identities": projection_checks,
    "total_exact_assertions_counted": energy_checks+pairing_checks+resolvent_checks+projection_checks,
    "limit_claim": "none; analytic review supplies uniform and infinite-limit reasoning"
}, indent=2))
