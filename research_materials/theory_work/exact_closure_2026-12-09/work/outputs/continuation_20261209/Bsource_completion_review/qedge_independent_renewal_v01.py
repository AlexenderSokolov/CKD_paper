"""Exact checks on a period-six AR(2) using endpoint polynomial transfers."""
from fractions import Fraction as F
from math import ceil
import json

T = 18
x = F(2, 3)
state = [(1,0)]
for i in range(1,T):
    u, v = state[-1]
    state.append((u-v,u))
# G = 2 log 2 times [[2,1],[1,3]], an actual positive-definite mixed metric.
def quad(z):
    u,v = z
    return 2*u*u + 2*u*v + 3*v*v

def bilinear(z,w):
    u,v=z
    a,b=w
    return 2*u*a+u*b+v*a+3*v*b

gauge = [F(2)**quad(z) for z in state]
y = [z[0]-z[1] for z in state]
edge = [[F(2)**(-quad(tuple(a-b for a,b in zip(s,r)))) for r in state] for s in state]
a = min(min(row) for row in edge)
q = [[F(2)**(2*(bilinear(s,r)-quad(r))) for r in state] for s in state]
for i in range(T):
    for j in range(T):
        assert q[i][j] == edge[i][j]*gauge[i]/gauge[j]

# The source fixed point and the original zero-start update use the actual Q directly.
fixed = []
for i in range(T):
    fixed.append(y[i]-sum(q[i][j]*fixed[j] for j in range(i)))
residuals = [y]
for layer in range(1,T):
    residuals.append([y[i]-sum(q[i][j]*residuals[-1][j] for j in range(i)) for i in range(T)])
mark = [(v-r)/g for v,r,g in zip(y,fixed,gauge)]

# Transfer the complete generating polynomials to all future queries. Use a new
# buffer for the old endpoint and shift coefficients by one when adding a site.
unmarked = [[F(1)]+[F(0)]*T for _ in range(T)]
marked = [[F(0)]*(T+1) for _ in range(T)]
shapes, marked_shapes = [], []
for j in range(T):
    uj, mj = unmarked[j].copy(), marked[j].copy()
    shapes.append(uj)
    marked_shapes.append(mj)
    for i in range(j+1,T):
        for k in range(j+1):
            unmarked[i][k+1] += edge[i][j]*uj[k]
            marked[i][k+1] += edge[i][j]*(mj[k]+(mark[j] if k==0 else 0))

# Check every passage from physical signed coefficient to actual residual, including floor-zero depths separately.
for i in range(T):
    for k in range(1,i+1):
        actual = residuals[k][i]-fixed[i]
        assert actual == (-1)**k * gauge[i]*marked_shapes[i][k]

def moments(poly):
    weights = [v*x**k for k,v in enumerate(poly)]
    return sum(weights), sum(k*v for k,v in enumerate(weights))

AU = [moments(P) for P in shapes]
lag_count = 0
for i,(A,M) in enumerate(AU):
    U = M/A
    predecessors = [(x*edge[i][j]*z/A,m/z) for j,(z,m) in enumerate(AU[:i])]
    assert A*(1-sum(p for p,_ in predecessors)) == 1
    assert sum(p*(1+u) for p,u in predecessors) == U
    assert sum(p*(1+u-U) for p,u in predecessors) == U/A
    for j,(p,_) in enumerate(predecessors):
        lag = i-j
        assert x*a*a <= p*(1+x)**lag
        assert p*(1+x*a)**lag <= x/a
        lag_count += 1

# Exhaust the slope cells for floors through len=84 on [1/5,4/5]. Also insert
# all changes of ceil(1/c), ceil(2/c), and test each endpoint separately.
N = 84
grid = {F(1,5),F(4,5)}
for t in range(1,N+1):
    for k in range(t+1):
        c = F(k,t)
        if F(1,5) <= c <= F(4,5):
            grid.add(c)
grid = sorted(grid)
samples = grid + [(l+r)/2 for l,r in zip(grid,grid[1:])]
floor_blocks = 0
for c in samples:
    step, d = ceil(1/c), ceil(2/c)
    L = [(j*c.numerator)//c.denominator for j in range(N+1)]
    for n in range(1,N-d-step+1):
        jump = next(j for j in range(n+d+1,n+d+step+1) if L[j]>L[j-1])
        assert L[jump]-L[jump-d]>=2
        # At a jump the preceding floor values are monotone, so d=1 is worst.
        assert min(L[jump]-L[jump-u] for u in range(1,d+1)) >= 1
        floor_blocks += 1

print(json.dumps({'physical_orbit':'x[t+1]=x[t]-x[t-1], (1,0), six-period',
                  'metric':'2log(2)*[[2,1],[1,3]]','minimum_edge':str(a),
                  'nonconvolution_same_lag_1':[str(edge[1][0]),str(edge[2][1])],
                  'slots':T,'positive_lag_tests':lag_count,'signed_physical_tests':T*(T-1)//2,
                  'floor_cell_and_endpoint_tests':len(samples),'floor_block_tests':floor_blocks,
                  'last_shape_mass':str(AU[-1][0]),'passed':True}, indent=2))
