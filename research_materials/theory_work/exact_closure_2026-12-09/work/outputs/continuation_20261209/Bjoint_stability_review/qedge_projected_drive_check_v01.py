"""Exact finite AR(2) diagnostic in Gram coordinates of the physical orbit span."""
from sympy import Matrix, QQ, QQ_I
import json

length = 15
states = [(1, 0)]
for _ in range(5):
    a,b=states[-1]
    states.append((a-b,a))
def dot(s,t):
    a,b=s
    c,d=t
    return 2*a*c+a*d+b*c+3*b*d
y = [a-b for a,b in states]
g = [QQ(2)**dot(s,s) for s in states]
Q = [[QQ(2)**(2*(dot(s,t)-dot(t,t))) for t in states] for s in states]
G = [[QQ(2)**(2*dot(s,t))/(g[j]*g[k]) for k,t in enumerate(states)] for j,s in enumerate(states)]
Gmat = Matrix(G)
assert Gmat.is_positive_definite
Z = [sum(Q[j%6][k%6] for k in range(j+1)) for j in range(length)]
b = [y[j]/g[j] for j in range(6)]
# For the projected drive U_s, inner products with true unit features f_i are b_i Q_is.
# Solve the full positive Gram system to get U_s in the primal (nonorthogonal) basis.
rhs = Matrix(6,6,lambda i,j: b[i]*Q[i][j])
C = Gmat.inv()*rhs
assert Gmat*C == rhs
cdrive = [[QQ_I.convert(C[i,j]) for i in range(6)] for j in range(6)]
iunit = QQ_I(0,1)
zero = QQ_I.zero

def evaluate(vector, query):
    return sum(QQ_I(G[query][i])*vector[i] for i in range(6))

def step(vector, slot, p):
    j=slot%6
    out=vector[:]
    out[j] -= p/(QQ_I(Z[slot])+p)*evaluate(vector,j)
    return out

def extra(slot, vector, p):
    j=slot%6
    val=-iunit*QQ_I(Z[slot])/(QQ_I(Z[slot])+p)**2 * evaluate(vector,j)
    return [val if i==j else zero for i in range(6)]

def addition(left,right):
    return [u+v for u,v in zip(left,right)]

def scalar_solve(rhs,p):
    # Solve the normalized physical triangular system (I+p A)u=rhs.
    u=[]
    for t in range(len(rhs)):
        k=t%6
        past=sum(QQ_I(G[k][s%6])*u[s] for s in range(t))
        u.append((QQ_I(Z[t])*rhs[t]-p*past)/(QQ_I(Z[t])+p))
    return u

def apply_A(u):
    return [sum(QQ_I(G[t%6][s%6])*u[s] for s in range(t+1))/QQ_I(Z[t]) for t in range(len(u))]

def check(v):
    p=QQ_I(QQ(-1,2),v)
    rhs=[QQ_I(b[t%6]) for t in range(length)]
    scalar=scalar_solve(rhs,p)
    derivative=scalar_solve([-iunit*z for z in apply_A(scalar)],p)
    H,Hv=cdrive[0][:],[zero]*6
    for t in range(length):
        j=t%6
        assert evaluate(H,j)/(QQ_I(Z[t])+p)==scalar[t]
        assert (evaluate(Hv,j)-iunit*scalar[t])/(QQ_I(Z[t])+p)==derivative[t]
        # Decompose an actual prefix into blocks from its right end, with varying lengths.
        end=t
        summed=[zero]*6
        while end>=0:
            start=max(0,end-1-(end%4))
            term=cdrive[start%6][:]
            for slot in range(start,end):
                term=addition(step(term,slot,p),cdrive[(slot+1)%6])
            for slot in range(end,t):
                term=step(term,slot,p)
            summed=addition(summed,term)
            end=start-1
        assert summed==H
        Hv=addition(step(Hv,t,p),extra(t,H,p))
        H=addition(step(H,t,p),cdrive[(t+1)%6])

# Confirm the constant and first-order coefficients of a whole finite-cycle
# microblock for every starting phase, without assuming that the factors commute.
d = [sum(row)/6 for row in Q]
J = [Matrix(6,6,lambda i,j: G[k][j]/d[k] if i==k else 0) for k in range(6)]
S=sum(J,Matrix.zeros(6))/6
assert J[0]*J[1] != J[1]*J[0]
for shift in range(6):
    for periods in [1,2,3]:
        first_order=Matrix.zeros(6)
        for t in range(6*periods):
            first_order-=J[(t+shift)%6]
        assert first_order==-6*periods*S
checks = [QQ(-17,5),QQ(0),QQ(9,4),QQ(35)]
for v in checks:
    check(v)
print(json.dumps({'ar2':'x[t+1]=x[t]-x[t-1]; (1,0); G=2log(2)[[2,1],[1,3]]',
             'physical_gram_span_dimension':6,'slots':length,'boundary_v':[str(v) for v in checks],
             'scalar_resolvent_and_tangent_comparisons':2*length*len(checks),
             'exact_projected_state_block_comparisons':length*len(checks),
             'noncommuting_whole_cycle_linear_term_comparisons':18,'passed':True},indent=2))
