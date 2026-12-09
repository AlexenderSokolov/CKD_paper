"""Exact modular projections of independent periodic Perron-branch derivatives.

The top (2j)-th Fourier harmonic at metric order j is evaluated inside
F_p[g]/g^(d+1) after choosing a true cyclotomic reduction. Nonzero residue
proves nonzero over the characteristic-zero cyclotomic field in these cases.
"""
from math import factorial, gcd, isqrt
import json

p=65521
assert all(p%j for j in range(2,isqrt(p)+1))

def case(q,b):
    assert gcd(b,q)==1 and (p-1)%q==0
    z=next(t for t in (pow(a,(p-1)//q,p) for a in range(2,p))
           if pow(t,q,p)==1 and all(pow(t,j,p)!=1 for j in range(1,q)))
    z=pow(z,b,p)
    d=q//gcd(q,2)
    one=[1]+[0]*d
    zero=[0]*(d+1)
    def add(x,y): return [(a+b)%p for a,b in zip(x,y)]
    def mul(x,y): return [sum(x[k]*y[j-k] for k in range(j+1))%p for j in range(d+1)]
    def product(seq):
        val=one
        for term in seq:
            val=mul(val,term)
        return val
    # Independent derivation: retain only the +phase half of both input states.
    # The isotropic current and previous planes are null in the bilinear norm on
    # this half. The extra physical current cosine has coefficient z^i/2.
    def k(i,j):
        exponent=-(pow(z,i,p)-pow(z,j,p))**2*pow(8,-1,p)%p
        return [pow(exponent,l,p)*pow(factorial(l),-1,p)%p for l in range(d+1)]
    columns=[[k(i,j) for i in range(q)] for j in range(q)]
    last=columns[-1]
    lam0=product([columns[j][(j+1)%q] for j in range(q)])
    assert lam0==one
    # At u=0 the monodromy range is the final kernel column, its left
    # eigenfunctional is e_0^top. Differentiate the full q-fold transfer on
    # that right eigenvector and project with the genuine left eigenfunctional.
    value=last[:]
    tangent=[zero for j in range(q)]
    for j,col in enumerate(columns):
        new_tangent=[add(value[i],mul(col[i],tangent[j])) for i in range(q)]
        value=[mul(col[i],value[j]) for i in range(q)]
        tangent=new_tangent
    assert all(v==mul(lam0,e) for v,e in zip(value,last))
    den=[q*t%p for t in mul(lam0,last[0])]
    coeff=[]
    for i,num in enumerate(tangent[0]):
        lower=sum(den[i-h]*coeff[h] for h in range(i))
        coeff.append((num-lower)*pow(den[0],-1,p)%p)
    B=(1-(z+pow(z,-1,p))*pow(2,-1,p))%p
    predicted=pow(B*pow(2,-1,p),d,p)*pow(factorial(d),-1,p)%p
    assert coeff[0]==1
    assert not any(coeff[1:d])
    assert coeff[d]==predicted and predicted!=0
    return {'rotation':f'{b}/{q}','d':d,'root_mod_prime':z,'actual_nonzero_top_coefficient_mod_prime':coeff[d],
            'rotation_interval':'1/10 < rotation < 1/5'}

if __name__=='__main__':
    print(json.dumps({'finite_field_prime':p,'cases':[case(q,b) for q,b in [(6,1),(7,1),(8,1),(9,1),(13,2),(15,2)]],
                      'scope':'Top-metric-order cyclic eigenbranch mixed derivative checked at six rational rotations inside the required interval; the general conclusion and final irrational selection are analytic.'},indent=2))
