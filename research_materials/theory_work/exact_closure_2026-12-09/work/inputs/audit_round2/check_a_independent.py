"""Small independent exact checks for the A0/A1 audit.

This file never writes into the received package.  Symbolic identities and
rational witnesses supplement, and do not replace, the proof in A_review.md.
Run: python -B /workspace/scratch/72aee45cc396/audit_round2/check_a_independent.py
"""
import json
from pathlib import Path
import sympy as s

out = {}

c = s.symbols('c', real=True)
C = s.Matrix([[2*c, -1], [1, 0]])
G = s.Matrix([[1, -c], [-c, 1]])
B = s.Matrix([[2*c, -1]])
assert s.simplify(C.T*G*C-G) == s.zeros(2)
assert s.simplify((B*G.inv()*B.T)[0]-1/(1-c*c)) == 0
out['ar2_metric_invariance'] = True
out['actual_target_squared_norm_per_block'] = '1/(1-cos(theta)^2)'

a, b, d = s.symbols('a b d', integer=True)
norm = s.prod(a+u*b*s.sqrt(2)+v*d*s.sqrt(3)
              for u in (-1, 1) for v in (-1, 1))
formula = (a*a+2*b*b-3*d*d)**2-8*a*a*b*b
assert s.expand(norm-formula) == 0
out['algebraic_norm_identity'] = str(s.expand(norm))

A, J, theta = s.symbols('A J theta', real=True)
pair = ((A+s.I*J)*s.exp(-s.I*theta)
        +(A-s.I*J)*s.exp(s.I*theta))/2
assert s.simplify(s.expand_complex(pair)-A*s.cos(theta)-J*s.sin(theta)) == 0
out['negative_frequency_sign_pair'] = True

P1 = s.diag(0, 1)
P2 = s.Matrix([[1, -1], [-1, 1]])/2
h = s.Matrix([0, 1])
alternate = []
for k in range(1, 9):
    h = P2*P1*h
    assert h == s.Matrix([-s.Rational(1, 2**k), s.Rational(1, 2**k)])
    assert (h.T*h)[0] == s.Rational(2, 4**k)
    alternate.append(str((h.T*h)[0]))
assert P2*(P2*P1*s.Matrix([0, 1])) == P2*P1*s.Matrix([0, 1])
out['alternating_two_direction_squared_residuals'] = alternate

nus = [s.Matrix([1, 0]), s.Matrix([s.Rational(3, 5), s.Rational(4, 5)]),
       s.Matrix([s.Rational(5, 13), -s.Rational(12, 13)])]
projections = [s.eye(2)-v*v.T for v in nus]
U = s.Matrix.hstack(*nus)
aux = []
ordered = s.eye(2)
for v, P in zip(nus, projections):
    aux.append(ordered*v)
    ordered = ordered*P
AA = s.Matrix.hstack(*aux)
T = s.eye(3)
for i in range(3):
    for j in range(i+1, 3):
        T[i, j] = (nus[i].T*nus[j])[0]
R = ordered.T
assert U == AA*T
assert T+T.T == s.eye(3)+U.T*U
assert AA*AA.T == s.eye(2)-R.T*R
out['rec10_order_and_gram_identities'] = True

scales = [1, 2, 4]
gram = s.Matrix([[s.Rational(2)**(-(u-v)**2) for v in scales] for u in scales])
labels = [4*u*s.Rational(2)**(-u*u) for u in scales]
coeff = []
for n in range(3):
    coeff.append(labels[n]-sum(coeff[j]*gram[j,n] for j in range(n)))
defect2 = labels[0]-sum(coeff[j]*gram[j,0] for j in range(2))
assert coeff[:2] == [s.Integer(2), -s.Rational(1, 2)]
assert defect2 == s.Rational(1, 4)
tail_gram = s.Rational(4)**(-9)/(1-s.Rational(1,4))
assert tail_gram == s.Rational(1,196608)
assert 65*tail_gram < s.Rational(1,2500)
out['expanding_normalized_coefficients'] = list(map(str, coeff))
out['expanding_first_feature_defect_after_two'] = str(defect2)
out['expanding_tail_gram_bound'] = str(tail_gram)
out['expanding_uniform_visible_lower_bound'] = '23/100'

z = s.symbols('z')
# Exact support-preserving Clark identity on an independent three-atom model.
atoms = [s.Integer(1), -s.Integer(1), s.I]
weights = [s.Rational(1,2), s.Rational(1,3), s.Rational(1,6)]
values = [s.Integer(2), -s.Integer(3), s.Integer(0)]
bins = [p/(1-z*s.conjugate(q)) for p,q in zip(weights,atoms)]
full_den = sum(bins)
in_den = sum(bins[:2])
numer = sum(f*bq for f,bq in zip(values,bins))
F = numer/full_den
FK = numer/in_den
Vtail = bins[-1]/full_den
assert s.cancel(F-FK+FK*Vtail) == 0
P = sum(weights[:2])
assert s.cancel((numer/P)/(in_den/P)-FK) == 0
out['support_preserving_clark_identity'] = True
out['finite_probability_renormalization_cancels'] = True
out['method'] = 'SymPy exact symbolic arithmetic and exact rational numbers; no floating point'
out['limits'] = 'Finite algebra checks only; the infinite-N conclusions use the analytic proof in A_review.md.'

path = Path(__file__).with_name('check_a_independent.json')
path.write_text(json.dumps(out, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')
print(json.dumps(out, ensure_ascii=False, indent=2))
