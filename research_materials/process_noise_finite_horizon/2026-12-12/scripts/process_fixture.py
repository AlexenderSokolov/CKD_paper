"""Exact rational AR(2) process generator; true dynamics are evaluator-only."""
from fractions import Fraction as F
import hashlib
import json
import numpy as np

def system():
    tau=F(1,2)
    q=((F(3,5),-F(4,5)),(F(4,5),F(3,5)))
    a1=tuple(tuple(tau*(q[i][j]-int(i==j)) for j in range(2)) for i in range(2))
    g=tuple(tuple(F(int(i==j)) if (i<2)==(j<2) else tau*int(i%2==j%2)
                  for j in range(4)) for i in range(4))
    return {"tau":tau,"Q":q,"A1":a1,"A2":q,"G":g,
            "x0":(F(0),F(0)),"x1":(F(1),F(0)),"a0":F(8,3)}

def matvec(a,x):
    return tuple(sum((c*v for c,v in zip(row,x)),F(0)) for row in a)

def symbol_stream(seed,horizon):
    rng=np.random.Generator(np.random.PCG64(seed))
    # One row per time, preserving prefixes across requested horizons.
    raw=rng.integers(0,2,size=(horizon,2))
    return [(int(row[0]),1 if row[1] else -1) for row in raw]

def innovations(seed,horizon,b):
    b=F(str(b)) if not isinstance(b,F) else b
    return [tuple(b*sign if i==coord else F(0) for i in range(2))
            for coord,sign in symbol_stream(seed,horizon)]

def simulate_process(a1,a2,x0,x1,innovation_values):
    xs=[tuple(F(x) for x in x0),tuple(F(x) for x in x1)]
    for innovation in innovation_values:
        u=matvec(a1,xs[-1]); v=matvec(a2,xs[-2])
        xs.append(tuple(a+b+F(c) for a,b,c in zip(u,v,innovation)))
    return xs

def exact_state_hash(xs):
    data=json.dumps([[str(x) for x in row] for row in xs],separators=(",",":"))
    return hashlib.sha256(data.encode()).hexdigest()
