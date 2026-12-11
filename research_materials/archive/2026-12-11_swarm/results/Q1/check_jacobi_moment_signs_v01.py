from collections import defaultdict
from fractions import Fraction
from math import comb, factorial

weights = {(0, 0): 11, (1, 0): 9, (0, 1): 7, (1, 1): 5}
powers = [{(0, 0): 1}]
for _ in range(15):
    advanced = defaultdict(int)
    for (i, j), coefficient in powers[-1].items():
        for (u, v), weight in weights.items():
            advanced[i + u, j + v] += coefficient * weight
    powers.append(advanced)

def gram_system(N, u, v):
    n = 2 * N + 1
    rows = [(i, j) for i in range(N + 1) for j in range(N + 1)]
    denominator = 2**n * factorial(n)
    gram = [[0] * len(rows) for _ in rows]
    for k in range(N + 1):
        p = 2 * k + 1
        factor = denominator // (2**p * factorial(p))
        for a in range(k + 1):
            for b in range(k + 1):
                weight = factor * powers[p][2*a + u, 2*b + v]
                column = [
                    (i*(N+1)+j, comb(N-k, i-a)*comb(N-k, j-b))
                    for i in range(a, a+N-k+1) for j in range(b, b+N-k+1)
                ]
                for i, left in column:
                    for j, right in column:
                        gram[i][j] += weight * left * right
    return denominator, rows, gram, [comb(N,i)*comb(N,j) for i,j in rows]

def solve(gram, b):
    augmented = [row + [rhs] for row, rhs in zip(gram, b)]
    n = len(augmented)
    previous = 1
    for j in range(n - 1):
        pivot = augmented[j][j]
        assert pivot > 0
        for i in range(j + 1, n):
            cross = augmented[i][j]
            for k in range(j + 1, n + 1):
                value = pivot*augmented[i][k] - cross*augmented[j][k]
                augmented[i][k], remainder = divmod(value, previous)
                assert remainder == 0
            augmented[i][j] = 0
        previous = pivot
    result = [Fraction(0)] * n
    for i in range(n - 1, -1, -1):
        numerator = Fraction(augmented[i][n])
        numerator -= sum(augmented[i][k]*result[k] for k in range(i+1,n))
        result[i] = numerator / augmented[i][i]
    assert [sum(a*x for a,x in zip(row,result)) for row in gram] == b
    return result

for N in (3,7):
    for u,v in weights:
        denom, rows, gram, rhs = gram_system(N,u,v)
        answer = [denom*q for q in solve(gram,rhs)]
        assert all(isinstance(q, Fraction) for q in answer)
        mass = sum(a*b for a,b in zip(answer,rhs))
        negative = [(ij,q) for ij,q in zip(rows,answer) if q < 0]
        tv = sum(abs(a)*b for a,b in zip(answer,rhs))
        example = min(negative, key=lambda p: p[1]) if negative else None
        location = example[0] if example else None
        q_entry = float(example[1]) if example else None
        print(f"N={N} n={2*N+1} sector={u}{v} rows={len(rows)} negative={len(negative)} "
              f"z={float(mass):.9f} TV={float(tv):.9f} example={location} q={q_entry}")
