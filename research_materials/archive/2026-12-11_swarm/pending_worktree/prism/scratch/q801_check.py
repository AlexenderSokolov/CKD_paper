# q801_check.py part 1
from fractions import Fraction
from math import comb, factorial
import sys
F = sys.stdout.write
LAM = {(0,0):Fraction(11,2),(1,0):Fraction(9,2),(0,1):Fraction(7,2),(1,1):Fraction(5,2)}

def coefF(n,p,q):
    tot = Fraction(0)
    for d in range(0, min(p,q)+1):
        b = p-d; c = q-d; a = n-b-c-d
        if a < 0: continue
        m = factorial(n)//(factorial(a)*factorial(b)*factorial(c)*factorial(d))
        tot += m * Fraction(11,2)**a * Fraction(9,2)**b * Fraction(7,2)**c * Fraction(5,2)**d
    return tot

def Dmat(uv,k):
    return [coefF(2*k+1,2*i+uv[0],2*j+uv[1])/factorial(2*k+1)*(k+1)**2
            for i in range(k+1) for j in range(k+1)]

def Ae(k):
    return [coefF(2*k,2*i,2*j)/factorial(2*k) for i in range(k+1) for j in range(k+1)]
def Emat(N,k):
    R=N+1; C=k+1
    E=[[Fraction(0)]*(C*C) for _ in range(R*R)]
    for i in range(R):
        for j in range(R):
            for a in range(C):
                for b in range(C):
                    ia=i-a; jb=j-b
                    if 0<=ia<=N-k and 0<=jb<=N-k:
                        E[i*R+j][a*C+b]=Fraction(comb(N-k,ia)*comb(N-k,jb))
    return E
def mm(A,B):
    K=len(B)
    return [[sum(A[i][t]*B[t][j] for t in range(K)) for j in range(len(B[0]))]
            for i in range(len(A))]

def mv(A,v):
    return [sum(A[i][t]*v[t] for t in range(len(v))) for i in range(len(A))]

def solve(M,v):
    n=len(v)
    A=[row[:]+[v[i]] for i,row in enumerate(M)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(A[r][c]))
        A[c],A[p]=A[p],A[c]
        iv=A[c][c]
        A[c]=[x/iv for x in A[c]]
        for r in range(n):
            if r!=c and A[r][c]:
                f=A[r][c]
                A[r]=[A[r][t]-f*A[c][t] for t in range(n+1)]
    return [A[i][n] for i in range(n)]

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
# MORE
def bvec(K):
    return [Fraction(comb(K,i)*comb(K,j)) for i in range(K+1) for j in range(K+1)]
# MORE

def sub(a,b):
    return [x-y for x,y in zip(a,b)]
def transpose(E):
    R=len(E); C=len(E[0])
    return [[E[i][j] for i in range(R)] for j in range(C)]

def buildM(uv,N):
    dim=(N+1)**2
    M=[[Fraction(0)]*dim for _ in range(dim)]
    bN=bvec(N)
    for i in range(dim):
        for j in range(dim):
            M[i][j]=LAM[uv]*bN[i]*bN[j]
    for k in range(1,N+1):
        D=Dmat(uv,k)
        E=Emat(N,k)
        for i in range(dim):
            for j in range(dim):
                M[i][j]+=sum(E[i][t]*D[t]*E[j][t] for t in range(len(D)))
    return M
