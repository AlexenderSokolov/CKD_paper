"""Independent exact interval tests for a mixed-metric saddle and an irrational rank-one return."""
from fractions import Fraction as F
from math import ceil, floor
import json

def polynomial(values,x):
    ans=F(0)
    for value in reversed(values):
        ans=ans*x+value
    return ans

def moving_saddles():
    # True nonconstant period-six source system, G=2 log(2)[[2,1],[1,3]].
    states=[(1,0)]
    for _ in range(17):
        a,b=states[-1]
        states.append((a-b,a))
    def edge(i,j):
        a,b=(x-y for x,y in zip(states[i],states[j]))
        return F(2)**(-2*a*a-2*a*b-3*b*b)
    coeffs=[]
    bounds=[]
    for i in range(len(states)):
        p=[F(1)]+[F(0)]*i
        for j,pre in enumerate(coeffs):
            e=edge(i,j)
            for degree,v in enumerate(pre):
                p[degree+1] += e*v
        coeffs.append(p)
        if i<6:
            continue
        T=i+1
        L=7*T//13
        # K'(log x)=L iff sum (j-L) p_j x^j=0.
        eq=[(j-L)*v for j,v in enumerate(p)]
        lo,hi=F(0),F(1)
        while polynomial(eq,hi)<0:
            hi*=2
        for _ in range(32):
            mid=(lo+hi)/2
            if polynomial(eq,mid)<0:
                lo=mid
            else:
                hi=mid
        assert 0<lo<hi and polynomial(eq,lo)<=0<=polynomial(eq,hi)
        # V(x*) is the centered second moment about L at the optimizer.
        var_n=[(j-L)**2*v for j,v in enumerate(p)]
        plo,phi=polynomial(p,lo),polynomial(p,hi)
        varlo,varhi=polynomial(var_n,lo)/phi,polynomial(var_n,hi)/plo
        assert 0<varlo<=varhi
        lower=(plo/hi**L)**2/varhi
        upper=(phi/lo**L)**2/varlo
        assert upper/lower < F(100001,100000)
        bounds.append((lower,upper))
    max_adj=max(max(hi1/lo0,hi0/lo1) for (lo0,hi0),(lo1,hi1) in zip(bounds,bounds[1:]))
    return {'saddle_slots':len(bounds),'uniform_upper_for_finite_adjacent_ratio_of_2pi_D_squared':ceil(max_adj),
            'common_relative_interval_width_bound':'1/100000'}

def periodic_tent(x):
    frac=x-floor(x)
    return min(frac,1-frac)

def rank_one():
    # gamma=sqrt(3)-1, alpha=gamma/5. The true two-phase rotation (alpha,1/5)
    # is realized by diagonal real oscillators with those two frequencies.
    # We test the Lipschitz lemma with a different tent on each of five components.
    lo,hi=F(0),F(1)
    for _ in range(120):
        mid=(lo+hi)/2
        if mid*mid+2*mid<2:
            lo=mid
        else:
            hi=mid
    M=(lo+hi)/2
    old=(1,0)
    cur=(0,1)
    outputs=[]
    for digit in [1,2]*4:
        old,cur=cur,(digit*cur[0]+old[0],digit*cur[1]+old[1])
        a,q=cur
        if q==1:
            continue
        gap=max(abs(lo-F(a,q)),abs(hi-F(a,q)))
        assert q*q*gap<1
        total=F(0)
        rad=F(0)
        for s in range(5):
            A=1+s
            phase=F(s+2,13)
            # These are precisely orbit slots r=s+5j from r=0 through 5q-1.
            for j in range(q):
                u=F(s,5)+j
                total+=A*periodic_tent(u*M-phase)
                rad+=A*u*(hi-lo)/2
        target=q*F(sum(range(1,6)),4)
        bound=abs(total-target)+rad
        assert bound<2*sum(range(1,6))
        T=5*q+1
        assert T-1==5*q
        L=F(7,13)*T
        assert abs(F(7,13)*(T-1)-floor(L))<=1
        outputs.append({'q':q,'T':T,'aggregate_error_upper':ceil(bound)})
    return outputs

if __name__=='__main__':
    print(json.dumps({'mixed_metric_moving_optimizer':moving_saddles(),
                      'rank_one_irrational_return_prefixes':rank_one(),
                      'scope':'Exact finite tests of two ingredients. Analytic comparison determines the theorem.'},indent=2))
