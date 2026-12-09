"""Independent exact finite checks for BP.3. Uses no author code."""
from fractions import Fraction as R
from math import comb, factorial
import json


def inner(x, y, kernel):
    return sum(x[i] * entry * y[j]
               for i, row in enumerate(kernel)
               for j, entry in enumerate(row))


def project_on_complement(vector, direction, gram):
    result = vector[:]
    result[direction] -= sum(g*t for g, t in zip(gram[direction], vector))
    return result


def four_phase():
    points = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    gram = [[R(2)**(-((a-c)**2+2*(b-d)**2))
             for c, d in points] for a, b in points]
    # Maintained coefficients of the physical readout at distinct centers.
    coeff = [R(0)] * 4
    err = None
    for t in range(12):
        a, b = points[t % 4]
        query_kernel = [R(2)**(2*a*c + 4*b*d) for c, d in points]
        err = -b - sum(k*w for k, w in zip(query_kernel, coeff))
        coeff[t % 4] += err/query_kernel[t % 4]

    def backwards(endpoint, n):
        vector = [R(int(i == endpoint)) for i in range(4)]
        for lag in range(1, n+1):
            vector = project_on_complement(vector, (endpoint-lag) % 4, gram)
        return inner(vector, vector, gram)

    sq = backwards(11 % 4, 11)
    assert err == R(-561361139, 1099511627776)
    assert sq == R(210489099806723052663, 77371252455336267181195264)
    for n in range(1, 27):
        for endpoint in range(4):
            assert backwards(endpoint, n) <= backwards(endpoint, n-1)
        assert sum(backwards(i, n) for i in range(4))*(n+1) <= 16

    num_lags = 0
    for direction in [-1, 1]:
        for seed in range(4):
            vector = [R(int(i == seed)) for i in range(4)]
            states = []
            energy = 0
            for i in range(19):
                states.append(vector)
                phase = (3+direction*i) % 4
                energy += sum(k*w for k, w in zip(gram[phase], vector))**2
                vector = project_on_complement(vector, phase, gram)
                assert inner(vector, vector, gram) + energy == 1
            for lag in range(-22, 23):
                total = 0
                for i, v in enumerate(states):
                    phase = (3+direction*(i+lag)) % 4
                    total += sum(k*w for k, w in zip(gram[phase], v))**2
                assert total <= 4*(1+abs(lag))**2
                num_lags += 1
    return {"source_physical_last": str(err), "backwards_squared": str(sq),
            "monotonicity_checks": 104, "haar_checks": 26,
            "two_sided_lag_checks": num_lags}


def restricted_orbit():
    # Integer change V=[[5,2],[3,1]], hV=(0,2) for h=(6,-10).
    # k=1,p=3. The second transformed coordinate advances by -1/6.
    alpha = (R(7, 19), R(-1, 6))
    beta = (5*alpha[0]+2*alpha[1], 3*alpha[0]+alpha[1])
    assert 6*beta[0]-10*beta[1]+R(1, 3) == 0
    x0 = (R(11, 13), R(5, 23))
    theta = (5*x0[0]+2*x0[1], 3*x0[0]+x0[1])
    count = 0
    for t in range(-31, 32):
        for i, j in [(1, 0), (-2, 5), (0, -3), (6, -10), (0, 0)]:
            for k in [0, 1, 2]:
                physical = i*(theta[0]+t*beta[0])+j*(theta[1]+t*beta[1])+R(k*(2+t), 3)
                residue = t % 6
                sliced = ((5*i+3*j)*(x0[0]+t*alpha[0])
                          +(2*i+j)*(x0[1]+residue*alpha[1])+R(k*(2+residue), 3))
                assert (physical-sliced).denominator == 1
                count += 1
    return {"reduced_period": 6, "mode_and_endpoint_checks": count}


def irrational_pair():
    def sufficient(j):
        m = 6*j
        n = 1 << m
        h = R(1, 1 << (4*j))
        # Separate exact upper bounds in period-one units.
        oscillation = 10*(1+2*(1 << (3*j)))*h
        mass = (R(comb(m+2, 2), n+1)
                +4*min(1, R(64*4**(m+1), factorial(m+1))))
        margin = R(1, 48)-oscillation
        return margin > 0 and margin**2 * (2*h) > mass

    assert sufficient(12)
    assert not any(sufficient(j) for j in range(1, 12))
    T = 2**72+1
    L = 8*T*(457+65*T.bit_length())
    assert L == 196526003551103155213214352
    # The weight and elementary transcendental roundups reduce to these
    # integer inequalities via e<11/4 and pi<22/7.
    assert (R(11, 4)**4 < 64 and R(11, 4)**2 < 8 and R(11, 4) < 4)
    assert (2*R(22, 7))**2*2 < 100
    assert 2*12*64*(65**63) < 2**454
    return {"T0": T, "N_at_T0": T-1, "L0_at_T0": L,
            "passing_dyadic_test": 12, "earlier_tested_dyadic_values": 11}


if __name__ == "__main__":
    print(json.dumps({"four_phase": four_phase(), "restricted_orbit": restricted_orbit(),
                      "irrational_pair": irrational_pair()}, sort_keys=True, indent=2))
