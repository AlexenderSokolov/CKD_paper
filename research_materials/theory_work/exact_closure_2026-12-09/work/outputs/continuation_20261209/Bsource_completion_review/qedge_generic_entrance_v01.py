"""Three-phase asymmetric metric. Verify the mean correction by a cyclic adjugate, not a linear solve."""
from math import isqrt
import json
primes=[q for q in range(1009,1500) if all(q%j for j in range(2,isqrt(q)+1))]
for p in primes:
    base=5*pow(4,-1,p)%p
    a=pow(base,-33,p);b=pow(base,-24,p)
    disc=(b*b+8*a*a)%p
    roots=[x for x in range(p) if x*x%p==disc]
    if len(roots)==2: break
def div(x,y):return x*pow(y%p,-1,p)%p
def dot(u,v):return sum(a*b for a,b in zip(u,v))%p
def mm(a,b):return [[dot(r,c) for c in zip(*b)] for r in a]
Kraw=[[1,a,a],[a,1,b],[a,b,1]]
Id=[[int(i==j) for j in range(3)] for i in range(3)]
def zero():return [[0]*3 for _ in range(3)]
def ad(A,B):return [[(a+b)%p for a,b in zip(r,s)] for r,s in zip(A,B)]
def cofleft(A):
    out=[]
    for j in range(3):
        i,k=[v for v in range(3) if v!=j]
        out.append((-1)**j*(A[i][1]*A[k][2]-A[i][2]*A[k][1])%p)
    return out

def run(sq):
    lam=div(2+b+sq,2);d0=div(lam,3)
    # Symmetric eigenvalue branch in Q(sqrt(b*b+8*a*a)). Include both reductions,
    # so either embedding of the characteristic-zero positive branch is tested.
    r=[div(2*a,lam-1),1,1];mu=[div(v,sum(r)) for v in r]
    D=[dot(row,mu) for row in Kraw]
    h=[0,-pow(base,-9,p)%p,pow(base,-9,p)] # a fixed physical linear projection up to an overall scalar
    assert dot(mu,h)==0
    f=[div(v,div(1-b,3)-d0) for v in h]
    assert all((div(dot(Kraw[i],f),3)-d0*f[i]-h[i])%p==0 for i in range(3))
    def B(f):
        rhs=[D[i]*(f[i]-dot(mu,f))%p for i in range(3)]
        assert sum(rhs)%p==0
        vals=[0,-rhs[0],-rhs[0]-rhs[1]]
        return [(v-div(sum(vals),3))%p for v in vals]
    C=[B(Kraw[i])[(i+1)%3] for i in range(3)]
    E=div(sum(D[i]*B(f)[i]-C[i]*(f[i]-dot(mu,f)) for i in range(3)),3)
    assert E!=0 # tests a nonvanishing constant in (6), not just its centered part
    sol=[]
    for start in range(3):
        lin,quad=zero(),zero()
        for j in [(start+v)%3 for v in range(3)]:
            J=[[Kraw[i][j] if j==k else 0 for k in range(3)] for i in range(3)]
            quad=ad(quad,mm(J,lin));lin=ad(lin,J)
        assert lin==Kraw
        tau=div(dot(mu,[dot(row,r) for row in quad]),dot(mu,r))
        M=[[(lam*Id[i][j]-lin[i][j])%p for j in range(3)] for i in range(3)]
        Mp=[[(tau*Id[i][j]-quad[i][j])%p for j in range(3)] for i in range(3)]
        # First row of the adjugate is a left eigenrow. Differentiate its quadratic
        # cofactors by an exact polarization and differentiate normalization.
        y=cofleft(M);yp=[(c-a-b)%p for c,a,b in zip(cofleft(ad(M,Mp)),y,cofleft(Mp))]
        assert [div(v,sum(y)) for v in y]==mu
        # mu*h=0, so the normalization derivative term vanishes for this physical test.
        correction=div(dot(yp,h),sum(y))
        assert correction==(E+B(h)[start])%p
        sol.append(correction)
    return {'discriminant_root':sq,'first_order_mean_correction':E,'three_complete_entrance_slopes':sol}
print(json.dumps({'test':'asymmetric 120-degree two-output physical cycle, extra current-cosine metric; both algebraic branches reduced modulo split prime',
                  'prime':p,'branch_tests':[run(sq) for sq in roots]},indent=2))
