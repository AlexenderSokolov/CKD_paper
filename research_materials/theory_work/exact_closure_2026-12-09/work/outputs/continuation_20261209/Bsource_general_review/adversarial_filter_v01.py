"""Exact finite signed functional for a different physical orbit of period three."""
import json
from fractions import Fraction as F
from math import comb


def convolve(left, right):
    result = [0]*(len(left) + len(right) - 1)
    for i, a in enumerate(left):
        for j, b in enumerate(right):
            result[i+j] += a*b
    return result


def experiment(L):
    # x0=1, x1=0, x_{t+1}=-x_t-x_{t-1}; G=log(2) diag(1,2).
    states = [(0, 1), (-1, 0), (1, -1)]
    energies = [a*a + 2*b*b for a,b in states]
    y = [-a-b for a,b in states]
    q = [[F(2)**(a*c + 2*b*d - e) for (c,d),e in zip(states,energies)] for a,b in states]
    ytest = [ys/F(2)**e for ys,e in zip(y,energies)]
    # Differentiate by a stride of 6; all nontrivial character box sums vanish.
    stride, boxes, start = 6, 2*L, 5+2*L
    weights = [1]
    for _ in range(boxes):
        weights = convolve(weights, [1]*stride)
    difference = [0]*(L*stride+1)
    for j in range(L+1):
        difference[j*stride] = (-1)**(L-j)*comb(L,j)
    weights = convolve(weights,difference)
    # Compute each finite physical layer by an exact strictly-past sum per phase.
    tmax = start+len(weights)-1
    residual = [F(y[t%3]) for t in range(tmax)]
    for _ in range(L):
        totals = [F(0)]*3
        nxt = []
        for t, r in enumerate(residual):
            i = t%3
            nxt.append(y[i]-sum(a*b for a,b in zip(q[i],totals)))
            totals[i] += r
        residual = nxt
    functional = sum(f*ytest[(t-1)%3]*residual[t-1] for t,f in enumerate(weights, start))
    functional *= F((-1)**L, stride**boxes)
    # True leading coefficient mean, an independently evaluated finite Haar operator moment.
    function = y[:]
    for _ in range(L):
        function = [sum(a*b for a,b in zip(row,function))/3 for row in q]
    expected = F(stride**L,3)*sum(a*b for a,b in zip(ytest,function))
    assert functional == expected > 0
    assert sum(weights) == 0
    return {"L": L, "latest_slot": tmax, "stride":stride, "boxes":boxes,
            "functional_equals_stride_power_times_Haar_moment":str(functional)}


if __name__ == "__main__":
    print(json.dumps({"system": "zero-DC period-three anisotropic AR(2)",
                      "depth_checks":[experiment(k) for k in (1,2,3,4,6)]}, indent=2))
