"""Check the physical finite-difference identity with rational arithmetic."""
from fractions import Fraction as F
from math import comb
import json


def physical_check():
    states = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    ys = [F(-y) for _, y in states]
    kappa = [F(2)**(x*x + 2*y*y) for x, y in states]
    q = [[F(2)**(x*u + 2*y*v)/kappa[j] for j, (u, v) in enumerate(states)]
         for x, y in states]
    test = [ys[i] / kappa[i] for i in range(4)]
    def integral(vec):
        return [sum(weight * v for weight, v in zip(row, vec))/4 for row in q]
    trials = []
    for layer in range(1, 6):
        base = 8
        step = 4
        boxes = 2*layer
        end = base + layer*step + boxes*(step-1)
        targets = [ys[i%4] for i in range(end)]
        residual = targets.copy()
        lead = ys
        for _ in range(layer):
            residual = [targets[i] - sum(q[i%4][j%4]*residual[j] for j in range(i))
                        for i in range(end)]
            lead = integral(lead)
        leading_moment = sum(v*w for v, w in zip(test, lead))/4
        probabilities = [F(1)]
        for _ in range(boxes):
            nxt = [F(0)]*(len(probabilities)+step-1)
            for i, v in enumerate(probabilities):
                for j in range(step):
                    nxt[i+j] += v/step
            probabilities = nxt
        actual = F(0)
        for j in range(layer+1):
            for k, probability in enumerate(probabilities):
                t = base + j*step + k
                actual += ((-1)**j * comb(layer, j) * probability
                           * test[(t-1)%4] * residual[t-1])
        assert actual == step**layer * leading_moment > 0
        trials.append(dict(layers=layer, prefix=end, exact_signed_filter=str(actual)))
    return trials


if __name__ == "__main__":
    print(json.dumps(physical_check(), indent=2))
