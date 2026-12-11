"""Independent rational checks of the four Q1 constant-node Gram blocks."""

from fractions import Fraction as F
from itertools import product
from math import comb, factorial


BLOCKS = ((0, 0), (0, 1), (1, 0), (1, 1))
LAMBDAS = dict(zip(BLOCKS, (F(11, 2), F(7, 2), F(9, 2), F(5, 2)), strict=True))


def power_coefficients(degree):
    coefficients = {(0, 0): F(1)}
    for _ in range(degree):
        new = {}
        for (i, j), a in coefficients.items():
            for (u, v), b in LAMBDAS.items():
                key = i+u, j+v
                new[key] = new.get(key, 0)+a*b
        coefficients = new
    return coefficients


def indices(N):
    return tuple(product(range(N+1), repeat=2))


def to_degree(N, k):
    return [[(comb(N-k, i-a)*comb(N-k, j-b)
              if 0 <= i-a <= N-k and 0 <= j-b <= N-k else 0)
             for a,b in indices(k)] for i,j in indices(N)]


def diagonal(k, block):
    u, v = block
    coefficients = power_coefficients(2*k+1)
    return [coefficients[2*i+u,2*j+v]/factorial(2*k+1) for i,j in indices(k)]


def transpose(matrix):
    return tuple(zip(*matrix, strict=True))


def multiply(left, right):
    columns = transpose(right)
    return [[sum(a*b for a,b in zip(row,col,strict=True)) for col in columns] for row in left]


def plus_identity(matrix):
    return [[value+int(i==j) for j,value in enumerate(row)] for i,row in enumerate(matrix)]


def apply(matrix, vector):
    return [sum(x*y for x,y in zip(row,vector,strict=True)) for row in matrix]


def dot(a, b):
    return sum(x*y for x,y in zip(a,b,strict=True))


def gram(N, block):
    size = len(indices(N))
    result = [[F(0) for _ in range(size)] for _ in range(size)]
    for k in range(N+1):
        elevation = to_degree(N,k)
        d = diagonal(k,block)
        weighted = [[a*b for a,b in zip(row,d,strict=True)] for row in elevation]
        contribution = multiply(weighted,transpose(elevation))
        for i,j in product(range(size), repeat=2):
            result[i][j] += contribution[i][j]
    return result


def one_coefficients(N):
    return [F(comb(N,i)*comb(N,j)) for i,j in indices(N)]


def solve(matrix, rhs):
    size = len(rhs)
    rows = [[F(value) for value in row]+[F(value)] for row,value in zip(matrix,rhs,strict=True)]
    for k in range(size):
        pivot = rows[k][k]
        assert pivot != 0
        for i in range(k+1,size):
            quotient = rows[i][k]/pivot
            for j in range(k+1,size+1):
                rows[i][j] -= quotient*rows[k][j]
    result = [F(0)]*size
    for i in reversed(range(size)):
        result[i] = (rows[i][-1]-sum(rows[i][j]*result[j] for j in range(i+1,size)))/rows[i][i]
    assert apply(matrix,result) == list(rhs)
    return result


def actual_case(N, block):
    E = to_degree(N,N-1)
    Et = transpose(E)
    b = one_coefficients(N-1)
    B = one_coefficients(N)
    d = diagonal(N,block)
    A, M = gram(N-1,block), gram(N,block)
    scaled = [[value/di for value in row] for row,di in zip(E,d,strict=True)]
    S = multiply(Et,scaled)
    assert apply(E,b) == B
    y = solve(plus_identity(multiply(A,S)),b)
    q = solve(M,B)
    assert q == apply(scaled,y)
    m = apply(S,y)
    assert m == apply(Et,q)
    assert apply(plus_identity(multiply(S,A)),m) == apply(S,b)
    z = dot(B,q)
    assert dot(b,m) == z and 0 < z < dot(b,solve(A,b))
    assert dot(y,m) == sum(di*qi**2 for di,qi in zip(d,q,strict=True))
    assert dot(y,m) <= z and z < 1/LAMBDAS[block]
    assert min(q) > 0 and min(y) > 0 and min(m) > 0
    G = apply(E,y)
    for i in range(N+1):
        assert sum((-1)**j*G[i*(N+1)+j] for j in range(N+1)) == 0
        assert sum((-1)**j*G[j*(N+1)+i] for j in range(N+1)) == 0


def counterexamples():
    A = [[10,3],[3,1]]
    S = [[F(1,100),F(1,100)],[F(1,100),10]]
    b = [1,1]
    y = solve(plus_identity(multiply(A,S)),b)
    assert y == [F(-190700,112599),F(10900,112599)]
    assert dot(y,y) > dot(b,b) and dot(b,y) < 0 < dot(b,apply(S,y))
    E = to_degree(3,2)
    witness = [1,1,1,1,-1,1,1,1,1]
    assert min(apply(E,witness)) > 0


if __name__ == "__main__":
    cases = list(product(range(1,4),BLOCKS))+[(4,(0,0))]
    for N, block in cases:
        actual_case(N,block)
    counterexamples()
    print(f"{len(cases)} exact actual Gram checks passed. Both logical counterexamples verified.")
