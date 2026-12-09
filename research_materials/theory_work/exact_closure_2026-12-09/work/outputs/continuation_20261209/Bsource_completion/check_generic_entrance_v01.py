"""Independent real-quadratic-field Taylor check at a genuine periodic metric."""
from fractions import Fraction as F
import json

base=F(5,4)
circle=((1,0),(0,1),(-1,0),(0,-1))
def state(i):
    return circle[i%4]+circle[(i-1)%4]
def energy(z):
    return sum(a*x*x for a,x in zip((2,1,1,1),z))
def edge(i,j):
    return base**(-2*energy([a-b for a,b in zip(state(i),state(j))]))
def gauge(i):
    return base**(2*energy(state(i)))
a,b,c=edge(0,2),edge(1,3),edge(0,1)
disc=(a-b)**2+16*c*c


class Q:
    def __init__(self,a=0,b=0):
        self.a,self.b=(a.a,a.b) if isinstance(a,Q) else (F(a),F(b))
    def __add__(self,z):
        z=Q(z)
        return Q(self.a+z.a,self.b+z.b)
    __radd__=__add__
    def __neg__(self):
        return Q(-self.a,-self.b)
    def __sub__(self,z):
        return self+-Q(z)
    def __rsub__(self,z):
        return Q(z)+-self
    def __mul__(self,z):
        z=Q(z)
        return Q(self.a*z.a+disc*self.b*z.b,self.a*z.b+self.b*z.a)
    __rmul__=__mul__
    def __truediv__(self,z):
        z=Q(z)
        d=z.a*z.a-disc*z.b*z.b
        return self*Q(z.a/d,-z.b/d)
    def __eq__(self,z):
        z=Q(z)
        return self.a==z.a and self.b==z.b


def dot(p,q):
    return sum((x*y for x,y in zip(p,q)),Q())
def mult(p,q):
    return [[dot(row,col) for col in zip(*q)] for row in p]
def solve(M,v):
    S=[list(row)+[z] for row,z in zip(M,v)]
    for i in range(len(S)):
        j=next(k for k in range(i,len(S)) if S[k][i]!=0)
        S[i],S[j]=S[j],S[i]
        pivot=S[i][i]
        S[i]=[v/pivot for v in S[i]]
        for j in range(len(S)):
            if j!=i:
                d=S[j][i]
                S[j]=[a-d*b for a,b in zip(S[j],S[i])]
    return [row[-1] for row in S]


K=[[Q(edge(i,j)/4) for j in range(4)] for i in range(4)]
d0=Q(2+a+b,1)/8
ratio=(4*d0-(1+a))/(2*c)
mu=[Q(1),ratio,Q(1),ratio]
mass=sum(mu)
mu=[v/mass for v in mu]
D=[dot(mu,[edge(i,j) for i in range(4)]) for j in range(4)]
assert all(dot(mu,col)==d0*mu[j] for j,col in enumerate(zip(*K)))
def primitive(rhs):
    assert sum(rhs)==0
    vals=[Q()]
    for j in range(3):
        vals.append(vals[-1]-rhs[j])
    m=sum(vals)/4
    return [v-m for v in vals]
def B(f):
    return primitive([D[i]*(f[i]-dot(mu,f)) for i in range(4)])
C=[B([Q(edge(i,j)) for i in range(4)])[(j+1)%4] for j in range(4)]
def E(f):
    bf=B(f)
    return sum(D[j]*bf[j]-C[j]*(f[j]-dot(mu,f)) for j in range(4))/4

# Independently differentiate the left Perron eigenvector of the full chronological
# product I+x A1+x^2 A2. This does not use the averaged cohomological balance.
I=[[Q(i==j) for j in range(4)] for i in range(4)]
A1=[[4*z for z in row] for row in K]
physical=0
general=0
for start in range(4):
    M1=[[Q() for j in range(4)] for i in range(4)]
    M2=[[Q() for j in range(4)] for i in range(4)]
    for j in [(start+k)%4 for k in range(4)]:
        U=[[Q(edge(i,j)) if j==l else Q() for l in range(4)] for i in range(4)]
        extra=mult(U,M1)
        M2=[[M2[i][l]+extra[i][l] for l in range(4)] for i in range(4)]
        M1=[[M1[i][l]+U[i][l] for l in range(4)] for i in range(4)]
    assert M1==A1
    # Unknowns eta[0:4] and second eigenvalue coefficient tau.
    matrix=[[M1[i][j]-4*d0*I[i][j] for i in range(4)]+[-mu[j]] for j in range(4)]
    matrix.append([Q(1)]*4+[Q()])
    sol=solve(matrix,[-dot(mu,row) for row in zip(*M2)]+[Q()])
    eta=sol[:4]
    for j in range(4):
        f=[Q(i==j)-mu[j] for i in range(4)]
        H=[dot(row,f)-d0*f[i] for i,row in enumerate(K)]
        assert dot(eta,H)==E(f)+B(H)[start]
        general+=1
    for coord in range(2):
        H=[Q(F(circle[(i+1)%4][coord],gauge(i))) for i in range(4)]
        # H is odd and each opposite pair diagonalizes K on its odd coordinate.
        f=[H[i]/((1-(a if i%2==0 else b))/4-d0) for i in range(4)]
        assert dot(mu,f)==0
        assert all(dot(row,f)-d0*f[i]==H[i] for i,row in enumerate(K))
        assert dot(eta,H)==E(f)+B(H)[start]
        physical+=1
print(json.dumps({'scope':'Exact first-order coefficient checks on a periodic physical example only; the generic connected-torus theorem is analytic.',
                  'replay_field':'Q(sqrt((edge02-edge13)^2+16 edge01^2))',
                  'true_quarter_turn_physical_coordinates':physical,
                  'centered_auxiliary_tests':general,'direct_cycle_derivatives':4,
                  'actual_metric':'g diag(2,1,1,1), g=4 log(5/4)'},indent=2))
