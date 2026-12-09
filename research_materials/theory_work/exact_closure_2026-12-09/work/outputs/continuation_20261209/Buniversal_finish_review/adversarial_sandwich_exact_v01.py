"""Independent exact check of the collocated decomposition and its boundaries.

This does not test or establish the uniform sandwich hypothesis J.
"""
from fractions import Fraction as F
import json

states = ((2, -1), (-1, 2), (-1, -1))
def bilinear(x, y):
    return 2*x[0]*y[0]+4*x[1]*y[1]
kernel = [[F(2)**bilinear(x, y) for y in states] for x in states]
root = [F(2)**(bilinear(x, x)//2) for x in states]
gram = [[kernel[i][j]/root[i]/root[j] for j in range(3)] for i in range(3)]
source = [[kernel[i][j]/kernel[j][j] for j in range(3)] for i in range(3)]
depth = 5
size = 34
coeff = [[F((-1)**(i+j)*(i+1)*(j+2), i+j+2) for j in range(3)]
         for i in range(depth+1)]

row_den = [sum(source[t % 3][s % 3] for s in range(t+1)) for t in range(size)]
d = [sum(coeff[i][(t-i) % 3] for i in range(min(depth, t)+1)) for t in range(size)]
boundary = []
reindex_count = phase_count = inverse_count = energy_count = 0
q = []
for t in range(size):
    direct = sum(coeff[i][s % 3]*gram[(s+i) % 3][t % 3]
                 for s in range(t+1) for i in range(depth+1)) / row_den[t]
    image = sum(d[j]*gram[j % 3][t % 3] for j in range(t+1)) / row_den[t]
    tail = sum(coeff[i][s % 3]*gram[(s+i) % 3][t % 3]
               for i in range(1, depth+1) for s in range(max(0, t-i+1), t+1))
    assert direct == image+tail/row_den[t]
    reindex_count += 1
    boundary.append(tail)
    if t >= depth+2:
        assert boundary[t] == boundary[t-3]
        phase_count += 1
    q.append(tail-sum(gram[t % 3][j % 3]*q[j] for j in range(t)))
    assert sum(gram[t % 3][j % 3]*q[j] for j in range(t+1))/row_den[t] == tail/row_den[t]
    inverse_count += 1

# The eventual boundary numerator is a continuous function of the physical
# phase. Interpolate it by one fixed vector in the actual feature span.
k = [boundary[3*(depth+1)+j] for j in range(3)]
aug = [gram[i][:]+[k[i]] for i in range(3)]
for i in range(3):
    pivot = aug[i][i]
    assert pivot > 0
    aug[i] = [x/pivot for x in aug[i]]
    for j in range(3):
        if j != i:
            scale = aug[j][i]
            aug[j] = [x-scale*y for x, y in zip(aug[j], aug[i])]
v = [aug[i][-1] for i in range(3)]
norm_v = sum(v[i]*v[j]*gram[i][j] for i in range(3) for j in range(3))
remainder = v[:]
innovations = []
loss = F(0)
for t in range(size):
    innovation = k[t % 3]-sum(gram[t % 3][j % 3]*innovations[j] for j in range(t))
    assert innovation == sum(remainder[j]*gram[t % 3][j] for j in range(3))
    innovations.append(innovation)
    remainder[t % 3] -= innovation
    loss += innovation**2
    remaining = sum(remainder[i]*remainder[j]*gram[i][j]
                    for i in range(3) for j in range(3))
    assert loss+remaining == norm_v
    energy_count += 1

print(json.dumps({
    'model': 'same independent zero-DC nonconvolving period-three physical system',
    'forward_shifts': depth+1,
    'direct_drive_vs_reindexed_Ad_plus_e': reindex_count,
    'eventual_phase_boundary_equalities': phase_count,
    'actual_Z_boundary_preimage_equalities': inverse_count,
    'fixed_feature_projection_energy_identities': energy_count,
    'exact_checks': reindex_count+phase_count+inverse_count+energy_count,
    'sandwich_J_status': 'UNPROVED; not estimated by these finite checks'
}, indent=2))
