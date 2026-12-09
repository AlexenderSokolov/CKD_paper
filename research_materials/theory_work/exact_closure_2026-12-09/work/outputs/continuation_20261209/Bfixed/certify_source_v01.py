"""Exact finite algebra and a physical circle threshold for the BP.3 author proof."""
from fractions import Fraction as Q
from math import comb, factorial
import json


def inv_lower(A):
    n = len(A)
    out = [[Q(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(i + 1):
            out[i][j] = (int(i == j) - sum(A[i][l] * out[l][j] for l in range(j, i))) / A[i][i]
    return out


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def gram_inner(x,y,G):
    return sum(a*dot(row,y) for a,row in zip(x,G))


def four_phase_check():
    # Real AR(2) x_{t+1}=-x_{t-1}, (x_1,x_0)=(1,0), G=ln(2)diag(2,4).
    # The true normalized Fock Gram and all unnormalized physical kernels are rational.
    phases = [(1,0),(0,1),(-1,0),(0,-1)]
    states = phases * 3
    G = [[Q(2) ** (-((a-c)**2+2*(b-d)**2)) for c,d in states] for a,b in states]
    n = len(states)
    tri = [[g if j<=i else Q(0) for j,g in enumerate(row)] for i,row in enumerate(G)]
    inv = inv_lower(tri)
    khalf = [Q(2)**(a*a+2*b*b) for a,b in states]
    physical = [[tri[i][j]*khalf[i]/khalf[j] for j in range(n)] for i in range(n)]
    labels = [-b for a,b in states]
    physical_residual = [dot(row,labels) for row in inv_lower(physical)]
    normalized_residual = [dot(row,[y/k for y,k in zip(labels,khalf)]) for row in inv]
    assert physical_residual == [r*k for r,k in zip(normalized_residual,khalf)]
    # Express dual vectors through coherent centers, then apply the backward projections.
    seeds = [[Q(int(i==j)) for j in range(n)] for i in range(n)]
    backwards_squared = []
    for i in range(n):
        v = seeds[i][:]
        for j in range(i-1,-1,-1):
            v[j] -= dot(G[j],v)
        assert all(a==b for a,b in zip(v,inv[i]))
        backwards_squared.append(gram_inner(v,v,G))
    # Exact independent energy telescoping test using a physical coherent seed.
    evolution = seeds[0][:]
    dissipated = Q(0)
    for i in range(n):
        innovation = dot(G[i],evolution)
        evolution[i] -= innovation
        dissipated += innovation**2
        assert gram_inner(evolution,evolution,G) + dissipated == 1
    return {"slots":n,"true_source_last":str(physical_residual[-1]),
            "dual_last_squared":str(backwards_squared[-1]),"energy_checks":n}


def circle_threshold():
    # cos(omega)=3/5, sin(omega)=4/5, x_1=1, x_0=3/5, B=[6/5,-1], G=I.
    # M^2<=2; the more conservative M=2 in the Taylor term, D=10,
    # B_*=12, exp(4)<64, eps=1/2, delta=1/4.
    for j in range(1,100):
        n = 2**(6*j)
        k = 6*j
        h = Q(1,2**(4*j))
        lipschitz_term = 10*(1+2*2**(3*j))*h
        tau2 = min(Q(1),Q(64*4**(k+1),factorial(k+1)))
        mean_square = Q(comb(2+k,k),n+1) + 4*tau2
        remaining = Q(1,48)-lipschitz_term
        if remaining>0 and mean_square/(2*h) < remaining**2:
            T = n+1
            long_depth = 8*T*(457+65*T.bit_length())
            return {"j":j,"n":n,"k":k,"T0":T,"eps":"1/2","delta":"1/4",
                    "sufficient_L0_at_T0":long_depth,
                    "L0_for_all_T":"8*T*(457+65*bit_length(T))"}
    raise AssertionError("certificate search failed")


if __name__ == "__main__":
    print(json.dumps({"finite_rational":four_phase_check(),"irrational_circle":circle_threshold()},
                     sort_keys=True,indent=2))
