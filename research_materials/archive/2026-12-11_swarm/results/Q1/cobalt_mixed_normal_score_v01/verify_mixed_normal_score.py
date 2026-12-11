"""Exact checks of the fixed Q1 mixed-normal source coefficients."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial


THETA = F(55, 63)
LAMBDAS2 = {(0, 0): 11, (0, 1): 7, (1, 0): 9, (1, 1): 5}


def all_powers(last):
    output = [{(0, 0): 1}]
    for _ in range(last):
        new = {}
        for (i, j), a in output[-1].items():
            for (u, v), b in LAMBDAS2.items():
                key = i+u, j+v
                new[key] = new.get(key, 0)+a*b
        output.append(new)
    return output


def law(n, r, c):
    support = range(max(0, r+c-n), min(r, c)+1)
    weights = [comb(r, j)*comb(n-r, c-j)*THETA**j for j in support]
    normalizer = sum(weights)
    mean = sum(j*w for j,w in zip(support,weights,strict=True))/normalizer
    variance = sum((j-mean)**2*w for j,w in zip(support,weights,strict=True))/normalizer
    return mean,variance


def calibrated_margins():
    polys = all_powers(25)
    checked = central = 0
    for n in range(1,26,2):
        for r,c in product(range(n+1),repeat=2):
            mu,var = law(n,r,c)
            delta = 1-THETA
            def equation(z):
                return n*z-r*c+delta*(r-z)*(c-z)

            assert var <= F(min(r,c,n-r,n-c),4)
            assert equation(mu) == -delta*var
            assert equation(mu+F(n-1,55*n)) >= 0
            assert F(r*c,n)-mu >= delta*F(r*c*(n-r)*(n-c),n**3)
            gram_coeff = F(polys[n][r,c], 2**n*factorial(n))
            lower_coeff = F(polys[n-2].get((r-1,c-1),0),2**(n-2)*factorial(n-2)) if n>=3 else F(0)
            assert gram_coeff*(mu-F(r*c,n)) == -F(2,n)*lower_coeff
            if n>=21 and n <= min(4*r,4*c,4*(n-r),4*(n-c)):
                assert F(r*c,n)-mu > F(225,128*n)
                central+=1
            checked+=1
    return checked,central


def geometry_identity():
    count=0
    for parameter in (F(-2),F(-1,2),F(1,3),F(2,3),F(3,2)):
        cos = (1-parameter**2)/(1+parameter**2)
        sin = 2*parameter/(1+parameter**2)
        values=(cos,sin)
        slopes=(-sin,cos)
        for u,z in product(range(2),repeat=2):
            assert values[u]*slopes[u]*slopes[z]/values[z] == (-1)**(u+1)*(z-sin**2)
            count+=1
    return count


if __name__=="__main__":
    cases,central=calibrated_margins()
    assert cases==3276
    assert geometry_identity()==20
    print(f"{cases} exact margin laws, {central} central sign guards, and 20 geometric identities passed.")
