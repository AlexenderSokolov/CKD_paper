"""Check (5) and the strengthened suffix bound entirely over fractions.
The synthetic positive edge arrays only test the combinatorics.
"""
from fractions import Fraction as F
from itertools import combinations
from math import prod
import json


def check(N, n, x, L):
    def k(t, s):
        return F(2 + ((7*t + 3*s + s*t) % 7), 9)

    def h(i):
        return F((3*i + i*i) % 9 - 4, i+2)

    def edge(sites, query):
        return prod((k(t, s) for s, t in zip(sites, sites[1:]+(query,))), start=F(1))

    def subsets(a, b):
        for j in range(b-a+1):
            yield from combinations(range(a, b), j)

    def unmarked(i):
        return sum(x**len(S)*edge(S, i) for S in subsets(1, i))

    A = unmarked(N+1)
    B = E = regrouped = F(0)
    counts = 0
    for S in subsets(1, N+1):
        mass = x**len(S)*edge(S, N+1)*h(S[0] if S else N+1)
        B += mass
        # m above the final schedule cannot cross and is a full geometric tail.
        E += mass * (-x)**(L[N+1]+1)/(1+x)
        for m in range(L[N+1]+1):
            j = m
            crossing = False
            for i in S:
                if i > n and j == L[i]:
                    crossing = True
                j += 1
            if j <= L[N+1] or not crossing:
                E += mass * (-x)**m
    for i in range(n+1, N+1):
        C = sum((-1)**(L[i]-len(S))*edge(S, i)*h(S[0] if S else i)
                for S in subsets(1, i) if len(S) <= L[i])
        P = sum(x**len(S)*edge((i,)+S, N+1) for S in subsets(i+1, N+1)
                if all(L[i]+1+sum(t < j for t in S) > L[j] for j in range(i+1, N+2)))
        assert A >= x*P*unmarked(i)
        regrouped += x**(L[i]+1)*C*P
        counts += 1
    assert B/(1+x) == E + regrouped
    return counts


if __name__ == "__main__":
    checks = suffixes = 0
    for N in range(2, 9):
        schedules = [tuple(l(i) for i in range(N+2)) for l in
                     (lambda i: 1, lambda i: 1+i//3, lambda i: (4 if i >= 5 else 1),
                      lambda i: max(1, i//2), lambda i: i+1)]
        for n in range(1, N+1):
            for L in schedules:
                for x in (F(1, 7), F(2, 5)):
                    suffixes += check(N, n, x, L)
                    checks += 1
    print(json.dumps(dict(identities=checks, suffix_bounds=suffixes,
                          scope="finite positive-edge combinatorics only"), sort_keys=True))
