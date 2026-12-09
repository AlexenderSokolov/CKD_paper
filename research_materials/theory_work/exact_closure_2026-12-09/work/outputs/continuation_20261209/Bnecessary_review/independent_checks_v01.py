"""Independent exact audits for the physical source and matched row. Python stdlib."""
import json
from fractions import Fraction as F
from math import comb

GRID = 1 << 66
CUTOFF = 240


def down(x):
    return F((x * GRID).__floor__(), GRID)


def up(x):
    return -down(-x)


def exp_minus(x):
    """Bound exp(x) by positive terms and a geometric remainder, then reciprocate."""
    assert 0 <= x <= 8
    x0, x1 = down(x), up(x)
    a0 = a1 = e0 = e1 = F(1)
    for j in range(1, 65):
        a0, a1 = down(a0*x0/j), up(a1*x1/j)
        e0, e1 = e0 + a0, e1 + a1
    e1 += a1 * F(8, 65-8)
    return down(1/e1), up(1/e0)


def real_powers(a, d):
    """Chebyshev recurrence for d^k Re(lambda^k) with Re(lambda)=a/d."""
    previous, current, denominator = 1, a, d
    while True:
        yield F(current, denominator)
        previous, current = current, 2*a*current - d*d*previous
        denominator *= d


def kernel_weights():
    angular = zip(real_powers(3, 5), real_powers(5, 13))
    return [exp_minus(4 - 2*sum(next(angular))) for _ in range(CUTOFF)]


def moments(weights, s):
    """Return enclosures of H and sH' including the full positive omitted tail."""
    h0 = h1 = m0 = m1 = F(0)
    for k in range(len(weights), 0, -1):
        lo, hi = weights[k-1]
        h0, h1 = down(s*(h0 + lo)), up(s*(h1 + hi))
        m0, m1 = down(s*(m0 + k*lo)), up(s*(m1 + k*hi))
    j = len(weights) + 1
    mass_tail = s**j / (1-s)
    moment_tail = mass_tail * (j + s/(1-s))
    return h0, h1 + up(mass_tail), m0, m1 + up(moment_tail)


def critical_witness(weights, c):
    def direction(s):
        h0, h1, m0, m1 = moments(weights, s)
        if c*m1 < h0:
            return -1
        assert c*m0 > h1, "root comparison unresolved"
        return 1

    low, high = F(4, 5), F(17, 20)
    assert direction(low) == -1 and direction(high) == 1
    for _ in range(18):
        mid = (low + high)/2
        if direction(mid) < 0:
            low = mid
        else:
            high = mid
    # H and s are monotone in the bracket. Exponentiate b*Lambda where c=a/b.
    a, b = c.as_integer_ratio()
    h_lo = moments(weights, low)[0]
    h_hi = moments(weights, high)[1]
    exp_lo = h_lo**a / high**b
    exp_hi = h_hi**a / low**b
    resolution = 10**6
    enclosure = [F((resolution*exp_lo).__floor__(), resolution),
                 F((resolution*exp_hi).__ceil__(), resolution)]
    assert enclosure[0] > 1 if c == F(33, 200) else enclosure[1] < 1
    return {"s_interval": list(map(str, (low, high))),
            "exp_denominator_times_Lambda": list(map(str, enclosure)),
            "Lambda_sign": 1 if enclosure[0] > 1 else -1}


def two_state_prefix(tmax, levels):
    # A=(1,0), B=(0,1), physical G=diag(log 2,log 4), x_{t+1}=x_{t-1}.
    y = [i % 2 for i in range(tmax)]
    kernel = [[(F(1) if (t-s) % 2 == 0 else F(1, 2 if s%2 == 0 else 4))
               for s in range(t)] for t in range(tmax)]
    # Unit source prediction update uses only strictly earlier physical residuals.
    residuals = [list(map(F, y))]
    for _ in range(levels):
        old = residuals[-1]
        residuals.append([y[t] - sum(q*r for q, r in zip(row, old))
                          for t, row in enumerate(kernel)])
    fixed = []
    for t, row in enumerate(kernel):
        fixed.append(y[t] - sum(q*r for q, r in zip(row, fixed)))
    return kernel, residuals, fixed


def delayed_label():
    tmax = 16
    rows, values, fixed = two_state_prefix(tmax, tmax + 2)
    thresholds = []
    for t in range(1, tmax + 1):
        wrong = [k for k, row in enumerate(values) if row[t-1] != fixed[t-1]]
        tail = max(wrong, default=-1) + 1
        assert tail == max(0, t-2)
        if tail > 0:
            last = F((-1)**(tail-1))
            for i in range(2, t):
                last *= rows[i][i-1]
            assert values[tail-1][t-1] - fixed[t-1] == last
        thresholds.append(tail)
    return {"slots": tmax, "first_nonzero_label_slot": 2, "all_later_layers": thresholds}


def finite_cycle_short_source():
    kmax = 6
    _, rows, _ = two_state_prefix(42, kmax)
    f = [F(0), F(1)]
    output = []
    for k in range(1, kmax + 1):
        f = [(f[0] + f[1]/4)/2, (f[0]/2 + f[1])/2]
        for phase in (0, 1):
            for m in range(15-k):
                delta = sum((-1)**(k-i) * comb(k, i) * rows[k][2*(m+i)+phase]
                            for i in range(k+1))
                assert delta == (-2)**k*f[phase]
        output.append(list(map(str, f)))
    return {"two_cycle_Fock_Haar_means_Kk_y": output, "max_k": kmax,
            "exact_forward_difference_each_parity": True}


def matched_floor():
    # y1=lambda, y2=lambda^2, G=gamma I4 is adjusted separately for each q.
    y1 = (F(3, 5), F(4, 5))
    y2 = (F(-7, 25), F(24, 25))
    cases = []
    for q in (F(1, 2), F(3, 5), F(3, 4)):
        motion = q/(1+q)
        row_fixed = tuple(b - q*a for a, b in zip(y1, y2))
        floor_sq = sum(r*r for r in row_fixed)
        residual = y2
        excess = []
        for k in range(17):
            g = sum(r*r for r in residual) - floor_sq
            assert g == 2*q*(F(3, 5)-q)*motion**k + q*q*motion**(2*k)
            excess.append(g)
            # Physical matched row has r1(k)=y1 at every level and diagonal 1/(1+q).
            residual = tuple((q*r - q*a + b)/(1+q)
                             for r, a, b in zip(residual, y1, y2))
        cases.append({"q": str(q), "floor_squared": str(floor_sq),
                      "linear_cross": str(2*q*(F(3, 5)-q)),
                      "quadratic_coefficient": str(q*q),
                      "g_at_2": str(excess[2]), "g_at_16": str(excess[-1])})
    return cases


if __name__ == "__main__":
    weights = kernel_weights()
    result = {"methods": {"kernel_terms": CUTOFF, "outward_dyadic_grid": str(GRID),
                          "s_bisections": 18, "signed_log_evaluation": "integer powers only"},
              "two_frequency_threshold": {str(c): critical_witness(weights, c)
                                          for c in (F(33, 200), F(83, 500))},
              "delayed_label": delayed_label(),
              "matched_floor": matched_floor(),
              "nonconvolving_two_cycle": finite_cycle_short_source()}
    print(json.dumps(result, indent=2))
