# Exact rational calibration of prism x=0 signed-mass identities (blocks 00/10/01/11)
# Self-contained stdlib only. Usage: python -I -B prism_q1_calib.py [maxN_extra]
import sys
from fractions import Fraction
from math import comb, factorial

F = sys.stdout.write

LAM = {(0,0):Fraction(11,2),(1,0):Fraction(9,2),(0,1):Fraction(7,2),(1,1):Fraction(5,2)}
L00,L10,L01,L11 = Fraction(11,2),Fraction(9,2),Fraction(7,2),Fraction(5,2)

def coefF(n,p,q):
    # [X^p Z^q] (L00 + L10 X + L01 Z + L11 XZ)^n , p,q<=n
    tot = Fraction(0)
    for d in range(0, min(p,q)+1):
        b = p-d; c = q-d; a = n-b-c-d
        if a < 0: continue
        tot += (factorial(n)//(factorial(a)*factorial(b)*factorial(c)*factorial(d))) \
               * L00**a * L10**b * L01**c * L11**d
    return tot

def Dmat(uv,k):
    n = 2*k+1
    return [[coefF(n,2*i+uv[0],2*j+uv[1])/factorial(n) for j in range(k+1)] for i in range(k+1)]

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
    K=len(B); m=len(B[0])
    return [[sum(A[i][t]*B[t][j] for t in range(K)) for j in range(m)] for i in range(len(A))]

def mv(A,x):
    return [sum(A[i][t]*x[t] for t in range(len(x))) for i in range(len(A))]

def solve(M,rhs):
    n=len(M)
    A=[row[:]+[rhs[i]] for i,row in enumerate(M)]
    for c in range(n):
        piv=max(range(c,n),key=lambda r: abs(A[r][c]))
        if A[piv][c]==0: raise ValueError("singular")
        A[c],A[piv]=A[piv],A[c]
        pv=A[c][c]
        for r in range(n):
            if r!=c and A[r][c]!=0:
                f=A[r][c]/pv
                A[r]=[x-f*y for x,y in zip(A[r],A[c])]
    return [A[i][n]/A[i][i] for i in range(n)]

def bvec(N):
    return [Fraction(comb(N,i)*comb(N,j)) for i in range(N+1) for j in range(N+1)]

def buildM(uv,N):
    sz=(N+1)**2
    M=[[Fraction(0)]*sz for _ in range(sz)]
    for k in range(N+1):
        D=Dmat(uv,k); E=Emat(N,k); C=k+1; nc=C*C
        for r in range(sz):
            Er=E[r]
            for s in range(sz):
                Es=E[s]; acc=Fraction(0)
                for t in range(nc):
                    e=Er[t]
                    if e: acc += e*D[t//C][t%C]*Es[t]
                M[r][s]+=acc
    return M

def check(uv,N):
    R=N+1; sz=R*R
    M = buildM(uv,N)
    bN = bvec(N)
    q = solve(M,bN)
    # single-step x=0 objects
    A = buildM(uv,N-1)
    D = Dmat(uv,N)                      # (N+1)x(N+1) diagonal
    E = Emat(N,N-1)                     # 0/1 elevation J%xJ
    n2 = N*N
    Dinv = [Fraction(1)/D[i//R][i%R] for i in range(sz)]
    # fix: build properly below
    S = [[Fraction(0)]*n2 for _ in range(n2)]
    for r in range(sz):
        dr = Dinv[r]; Er = E[r]
        for s1 in range(n2):
            if Er[s1]:
                for s2 in range(n2):
                    if Er[s2]:
                        S[s1][s2] += Er[s1]*dr*Er[s2]
    IAS = [[Fraction(1 if i==j else 0) for j in range(n2)] for i in range(n2)]
    AS = mm(A,S)
    for i in range(n2):
        for j in range(n2):
            IAS[i][j] += AS[i][j]
    b0 = bvec(N-1)
    y = solve(IAS, b0)
    Ey = mv(E,y)
    q2 = [Ey[r]/D[r//R][r%R] for r in range(sz)]
    assert q2 == q, "single-step q mismatch"
    assert mv(M,q) == bN, "M q != b"
    m = mv(S,y)
    # (I + S A) m == S b_{N-1}  (equivalent to (A+S^{-1})m=b_{N-1})
    SAm = mv(mm(S,A),m); Sb0 = mv(S,b0)
    assert [SAm[i]+m[i] for i in range(n2)] == Sb0, "(I+SA)m != S b"
    # elevation identity M == diag(D) + E A E^T
    EAE = mm(mm(E,A),[row[:] for row in list(map(list,zip(*E)))])
    for r in range(sz):
        for s in range(sz):
            val = M[r][s] - EAE[r][s]
            assert val == (D[r//R][r%R] if r==s else Fraction(0)), "elevation identity fails"
    # alternating sums of G = Dq
    G = [D[r//R][r%R]*q[r] for r in range(sz)]
    altmax = Fraction(0)
    for j in range(R):
        altmax = max(altmax, abs(sum((-1)**i * G[i*R+j] for i in range(R))))
    for i in range(R):
        altmax = max(altmax, abs(sum((-1)**j * G[i*R+j] for j in range(R))))
    assert altmax == 0, "alternating sums nonzero"
    # negative mass vs Psi
    Vm = sum(bN[r]*max(-q[r],Fraction(0)) for r in range(sz))
    yminus = [max(-v,Fraction(0)) for v in y]
    Sb = mv(S,b0)
    Psi = sum(Sb[i]*yminus[i] for i in range(n2))
    assert Vm <= Psi, "V- <= Psi fails"
    zN = sum(bN[r]*q[r] for r in range(sz))
    zP = sum(b0[i]*solve(A,b0)[i] for i in range(n2))
    assert zN < zP, "z not decreasing"
    fl = lambda x: float(x)
    F("uv=%d%d N=%d minq=%s negq=%d miny=%s negy=%d minm=%s negm=%d Vm=%.6e Psi=%.6e z=%.6e zprev=%.6e OK alt=0 elev=1\n" % (
        uv[0],uv[1],N, fl(min(q)), sum(1 for v in q if v<0), fl(min(y)), sum(1 for v in y if v<0),
        fl(min(m)), sum(1 for v in m if v<0), fl(Vm), fl(Psi), fl(zN), fl(zP)))

for N in (1,2,3):
    for uv in ((0,0),(1,0),(0,1),(1,1)):
        check(uv,N)
if len(sys.argv)>1 and sys.argv[1]=="4":
    check((0,0),4)
F("ALL CHECKS PASSED\n")
