"""Exact checks in Q(i) with one actual nonconserving metric and true AR labels."""
from sympy import QQ, QQ_I
import json

C = QQ_I
zero = C.zero
one = C.one
I = C(0,1)


def norm2(z):
    return z.x*z.x + z.y*z.y


def powers_of_two(k):
    return C(QQ(2)**k)


def causal(p,Z,G,b):
    u, slope = [], []
    for t in range(len(Z)):
        past = sum((G[t][s]*u[s] for s in range(t)), zero)
        dpast = sum((G[t][s]*slope[s] for s in range(t)), zero)
        now = (Z[t]*b[t]-p*past)/(Z[t]+p)
        u.append(now)
        slope.append((-now-past-p*dpast)/(Z[t]+p))
    return u,slope


def run(T):
    phase = [(1,0),(0,1),(-1,0),(0,-1)]
    z = [phase[i%4] for i in range(T)]
    G = [[powers_of_two(-((a-c)**2+2*(b-d)**2)) for c,d in z] for a,b in z]
    k = [powers_of_two(a*a+2*b*b) for a,b in z]
    Q = [[G[i][j]*k[i]/k[j] for j in range(T)] for i in range(T)]
    Z = [sum(row[:i+1],zero) for i,row in enumerate(Q)]
    b = [-C(v)/s for (_,v),s in zip(z,k)]
    source = []
    for t in range(T):
        source.append(b[t]-sum((G[t][s]*source[s] for s in range(t)), zero))
    count=0
    for rho in [one,one+C(QQ(1,32*T))]:
        for phase_w in [one,-one,I,-I,C(QQ(3,5),QQ(4,5)),C(QQ(3,5),QQ(-4,5))]:
            w = rho*phase_w
            if w==one:
                continue
            p=w/(one-w)
            tau=1/ rho.x**2
            tau=1-tau
            assert 2*p.x == -1-tau*norm2(p)
            u,du=causal(p,Z,G,b)
            ustar,_=causal(p,Z,G,source)
            H=[zero]*T
            dH=[zero]*T
            E=b[:]
            for t in range(T):
                # True drive U_t evaluated at each normalized coherent center f_i.
                H=[value+Q[i][t]*b[i] for i,value in enumerate(H)]
                g=H[t]/(Z[t]+p)
                dg=(dH[t]-g)/(Z[t]+p)
                assert (g,dg)==(u[t],du[t])
                d=p/(Z[t]+p)
                dp=Z[t]/(Z[t]+p)**2
                bstar_term=source[t]/(one-w*(one-one/Z[t]))+(one+p)*d*(source[t]-E[t])
                assert bstar_term==(one+p)*ustar[t]
                assert norm2(one-d)-1 == (Z[t].x-(1-tau*Z[t].x)*norm2(p))/norm2(Z[t]+p)
                old = H[t]
                deriv = dH[t]
                e = E[t]
                dH=[x-G[i][t]*(dp*old+d*deriv) for i,x in enumerate(dH)]
                H=[x-G[i][t]*d*old for i,x in enumerate(H)]
                E=[x-G[i][t]*d*e for i,x in enumerate(E)]
                count+=1
    return count

if __name__ == '__main__':
    print(json.dumps({'field':'Gaussian rationals','slots_checked':sum(run(t) for t in (1,3,7,12)),
                       'prefixes':[1,3,7,12],'circle_radii':['1','1+1/(32T)'],
                       'identities':['true physical driven resolvent','resolvent derivative',
                                     'propagated actual source','complex projection energy']},
                     sort_keys=True,indent=2))
