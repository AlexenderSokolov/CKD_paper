"""Exact degree checks for the Q1 dilation reduction."""

from fractions import Fraction as F
from itertools import product


def multiply(left, right):
    out = [F(0)]*(len(left)+len(right)-1)
    for i,a in enumerate(left):
        for j,b in enumerate(right):
            out[i+j] += a*b
    return out


def differentiation_weights(p):
    weights = []
    for i in range(p+1):
        polynomial = [F(1)]
        for j in range(p+1):
            if j != i:
                polynomial = multiply(polynomial,[F(j,j-i),F(1,j-i)])
        weights.append(polynomial[1])
    return weights


def verify_weights():
    checks = 0
    for p in range(1,13):
        alpha = differentiation_weights(p)
        for j in range(p+1):
            assert sum(a*(-i)**j for i,a in enumerate(alpha)) == int(j==1)
            checks+=1
        for gamma in (F(1,9), F(2,3), F(2)):
            t_power = gamma/(gamma+p+1)
            derivative_power = p*t_power
            inverse_power = gamma-(gamma+1)*t_power
            assert derivative_power==inverse_power < gamma
            checks+=1
    return checks


def verify_creation():
    checks = 0
    for n in range(31):
        for a,b in product(range(n+1),repeat=2):
            if a+b<=n:
                # Squared coefficient of M_Q (N+2)^(-1), lambda_10 lambda_01=63/4.
                gain_squared = F(4*(a+1)*(b+1),63*(n+2)**2)
                assert gain_squared <= F(1,63)
                checks+=1
    return checks


if __name__ == "__main__":
    print(f"{verify_weights()} rational differentiation checks and "
          f"{verify_creation()} quadratic creation coefficients passed.")
