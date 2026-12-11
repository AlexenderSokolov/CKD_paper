"""Exact algebra checks for the actual Q1 tangential source decomposition."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial


LAMBDAS = {(0, 0): F(11, 2), (0, 1): F(7, 2), (1, 0): F(9, 2), (1, 1): F(5, 2)}
DIRECTIONS = tuple(LAMBDAS)


def circle(parameter):
    denominator = 1 + parameter**2
    return (1-parameter**2)/denominator, 2*parameter/denominator


def tensor(left, right):
    return tuple(left[u]*right[v] for u, v in DIRECTIONS)


def tangent_identity():
    parameters = (F(-2), F(-1), F(-1, 2), F(0), F(1, 2), F(1), F(3, 2))
    count = 0
    for a, b in product(parameters, repeat=2):
        f, g = circle(a), circle(b)
        fp, gp = (-f[1], f[0]), (-g[1], g[0])
        s, t = f[0]**2, g[0]**2
        ds, dt = -2*f[0]*f[1], -2*g[0]*g[1]
        basis = tensor(f, g), tensor(fp, g), tensor(f, gp), tensor(fp, gp)
        for index, (u, v) in enumerate(DIRECTIONS):
            expansion = [sum(row[index]*row[j] for row in basis) for j in range(4)]
            assert expansion == [int(index == j) for j in range(4)]
            by_parts = (2*f[u]*g[v]+ds*fp[u]*g[v]+2*dt*f[u]*gp[v])/LAMBDAS[u, v]
            explicit = f[u]*g[v]*(8-2*u-4*v-2*s-4*t)/LAMBDAS[u, v]
            assert by_parts == explicit
            count += 1
    return count


def add_layer(left, right):
    result = {}
    for (a, b), value in left.items():
        for (c, d), coefficient in right.items():
            key = a+c, b+d
            result[key] = result.get(key, 0)+value*coefficient
    return result


def coefficient_identity():
    count = 0
    for u, v in DIRECTIONS:
        basis, derivative = {(0,0): F(1)}, {}
        for n in range(1, 10):
            derivative = add_layer(derivative, LAMBDAS)
            for (i, j), coefficient in basis.items():
                shifted = i+u, j+v
                derivative[shifted] = derivative.get(shifted, 0)+coefficient
            if n % 2:
                for i, j in product(range((n+1)//2), repeat=2):
                    assert derivative[2*i+u,2*j+v]/factorial(n) == basis[2*i,2*j]/factorial(n-1)
                    count += 1
            basis = add_layer(basis, LAMBDAS)
    return count


def arcsine_moment(j):
    return F(comb(2*j,j),4**j)


def weighted_moment(u, j):
    if u == 0:
        return arcsine_moment(j+1)
    return arcsine_moment(j)-arcsine_moment(j+1)


def budget_identity():
    squared = {}
    for u, v in DIRECTIONS:
        coefficients = {(0,0): 8-2*u-4*v, (1,0): -2, (0,1): -4}
        polynomial = add_layer(coefficients, coefficients)
        moment = sum(c*weighted_moment(u,i)*weighted_moment(v,j) for (i,j),c in polynomial.items())
        squared[u,v] = moment/LAMBDAS[u,v]**2
        assert squared[u,v] == ((F(7,2)-u-2*v)**2+F(5,4))/(4*LAMBDAS[u,v]**2)
    assert squared[0,0]+squared[1,1] == F(519,3025)
    assert squared[1,0]+squared[0,1] == F(31,189)
    exponential_lower = sum(F(5,2)**j/factorial(j) for j in range(13))
    assert F(519,3025) < F(119,1000)**2*exponential_lower
    assert 8*F(3,2)**9/factorial(9) < F("0.000848")


if __name__ == "__main__":
    assert tangent_identity() == 196
    assert coefficient_identity() == 220
    budget_identity()
    print("196 geometric checks, 220 Gram derivative coefficients and four exact budget integrals verified.")
