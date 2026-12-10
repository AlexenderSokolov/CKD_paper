#!/usr/bin/env python3
"""Independent adversarial algebra and byte-preservation checks for run06.

Reviewer /root/review06_adversarial. No author implementation is imported.
Author replays run in temporary copies only. Infinite assertions remain subject
to the separate analytic reviews; finite computations do not decide endpoints.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile

import sympy as sp

HERE = Path(__file__).resolve().parent
WORK = Path(__file__).resolve().parents[4]
CONT = WORK / "outputs/continuation_20261209"
REVIEWER = "/root/review06_adversarial"
PACKETS = {
    "cone_valley": ("Aarithmetic_run06/cone_manifest_v01.json", "Aarithmetic_run06/cone_valley_lower_v01.md", "aa1b92f7adf1525aed9dfb77a8e3b348a98dfd8ec5ebd8b3c751297cedf8829e", None, None),
    "endpoint_pell": ("Aarithmetic_run06/endpoint_manifest_v01.json", "Aarithmetic_run06/endpoint_pell_reduction_v01.md", "2902823e75e6fa442c04596d271f716021a0f5872f6f219d0c4197d2063c1043", None, None),
    "fixed_prefix": ("Bpropagation_run06/fixed_prefix_manifest_v01.json", "Bpropagation_run06/fixed_prefix_depth_classification_v01.md", "0228b3596f0b4cfd84b9a9264e4d5e2535661bffe069c49b72e9ee48f7f07e3d", "check_fixed_prefix_depth_v01.py", "fixed_prefix_depth_certificate_v01.json"),
    "source_mean": ("Bsource_run06/perron_mean_manifest_v01.json", "Bsource_run06/perron_mean_arithmetic_free_v01.md", "05ba9b2ab5cf9d1b6aaa08b9ce264fd431a03297669da1a43a474b89c77f2d9b", "check_perron_mean_v01.py", "perron_mean_checks_v01.json"),
    "source_zeros": ("Bsource_run06/physical_entrance_zeros_manifest_v01.json", "Bsource_run06/physical_entrance_zeros_v01.md", "b27d191b98dc529475d58d056053cd760a400567396e937f253ee1c75f4880ec", "check_physical_entrance_zeros_v01.py", "physical_entrance_zeros_checks_v01.json"),
    "joint_lyapunov": ("Bjoint_run06/lyapunov_factorization_author_manifest_v01.json", "Bjoint_run06/lyapunov_factorization_v01.md", "b9cddfccf478291a2efa54aa777f2c3636b81cab16b78e06bd056859891f098e", "check_lyapunov_factorization_v01.py", "lyapunov_factorization_checks_v01.json"),
    "physical_drive": ("Bjoint_run06/physical_drive_author_manifest_v01.json", "Bjoint_run06/physical_drive_checkpoint_v01.md", "f5cbfc95fba546e6b03ccc1da9241c41dfd6ce14d33fd5d30be1e278d8504e51", "check_physical_drive_checkpoint_v01.py", "physical_drive_checkpoint_checks_v01.json"),
}


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def work_rel(raw):
    if raw.startswith("work/"):
        return raw[5:]
    if raw.startswith("../"):
        return "../" + raw  # PKG-relative external dependency to WORK-relative.
    return raw


def manifest_inventory(name):
    mf, proof, expected, _, _ = PACKETS[name]
    data = json.loads((CONT / mf).read_text())
    entries = {}
    for key in ("artifacts", "files", "required_artifacts", "dependencies"):
        for entry in data.get(key, []):
            rel = work_rel(entry["path"])
            old = entries.setdefault(rel, entry["sha256"])
            assert old == entry["sha256"], (name, rel, "conflicting declarations")
    entries[str((CONT / mf).relative_to(WORK))] = sha(CONT / mf)
    entries.setdefault(str((CONT / proof).relative_to(WORK)), expected)
    if name == "source_zeros":
        rel = "outputs/continuation_20261209/Bsource_run06/authorship_addendum_v01.md"
        entries[rel] = "8bcfe05ce16cdd4ede7c8c22458cdb1fd6ca641db68fbb4dfaba1148eeb2af44"
    for rel, digest in entries.items():
        assert sha(WORK / rel) == digest, (name, rel, "hash mismatch")
    assert sha(CONT / proof) == expected
    return entries


def eq(a, b=0):
    if isinstance(a, sp.MatrixBase):
        return all(sp.simplify(x) == 0 for x in a - b)
    return sp.simplify(a - b) == 0


def cone_checks():
    t, s, X, ell, B, tau = sp.symbols("t s X ell B tau", positive=True)
    f = (t + sp.Rational(1, 2)) * sp.log(t) - t - t * sp.log(s)
    assert eq(sp.diff(f, t), sp.log(t / s) + 1 / (2 * t))
    assert eq(sp.diff(f, t, 2), 1 / t - 1 / (2 * t**2))
    # Differentiate the implicit relation before substituting derivative names.
    u = sp.Function("u")(t)
    F1, F2 = sp.Function("F1"), sp.Function("F2")
    implicit2 = sp.diff(F1(t) + F2(u), t, 2)
    isolated = sp.solve(implicit2, sp.diff(u, t, 2))[0]
    wanted = -(sp.diff(F1(t), t, 2) + sp.diff(F2(u), u, 2) * sp.diff(u, t)**2) / sp.diff(F2(u), u)
    assert eq(isolated, wanted)
    residue_cases = 0
    for h in range(1, 41):
        bnd = math.isqrt(h)
        assert (bnd + 1)**2 > h
        for p1 in range(h):
            for p2 in range(h):
                seen = {}
                collision = None
                for a in range(bnd + 1):
                    for b in range(bnd + 1):
                        r = (a * p1 + b * p2) % h
                        if r in seen:
                            old = seen[r]
                            collision = (a - old[0], b - old[1])
                            break
                        seen[r] = (a, b)
                    if collision is not None:
                        break
                assert collision is not None and collision != (0, 0)
                assert max(map(abs, collision)) <= bnd
                assert (collision[0] * p1 + collision[1] * p2) % h == 0
                residue_cases += 1
    r_low = B * ell / sp.sqrt(X)
    r_crit = B * ell**sp.Rational(3, 2) / sp.sqrt(X)
    assert eq(X / (r_low * ell), X**sp.Rational(3, 2) / (B * ell**2))
    assert eq(X / (r_crit * ell), X**sp.Rational(3, 2) / (B * ell**sp.Rational(5, 2)))
    balances = []
    for tv in [sp.Rational(5, 2), sp.Integer(3), sp.Rational(9, 2), sp.Integer(10)]:
        r = B * (ell / X)**(1 / tv)
        main = r * X / ell
        error = sp.sqrt(X / ell) * r**(1 - tv / 2)
        assert eq(sp.powsimp(error / main, force=True), B**(-tv / 2))
        assert eq(sp.powsimp(X / (r * ell), force=True), X**(1 + 1 / tv) / (B * ell**(1 + 1 / tv)))
        assert -sp.Rational(1, 2) + 1 / tv < 0
        balances.append(str(tv))
    return {"route": "Independent implicit differentiation, exhaustive residue-collision test, and exact asymptotic exponent balancing", "residue_cases": residue_cases, "denominators_including_square_boundaries": [1, 40], "large_tau_balances": balances, "not_computationally_proved": ["uniform cone lattice estimate", "oscillatory integral and all-N count", "physical Hardy lower interface"]}


def endpoint_checks():
    a, b, m, q, p, r, t, beta1, beta2 = sp.symbols("a b m q p r t beta1 beta2", real=True)
    norm = sp.prod(-m + sa * a * sp.sqrt(2) + sb * b * sp.sqrt(3) for sa in [-1, 1] for sb in [-1, 1])
    assert eq(sp.expand(norm), (m*m + 2*a*a - 3*b*b)**2 - 8*m*m*a*a)
    lattice = sp.diag(1/t, 1/t, t*t) * sp.Matrix([[1, 0, 0], [0, 1, 0], [beta1, beta2, -1]])
    dual = sp.Matrix([t*(p-q*beta1), t*(r-q*beta2), q/t**2])
    assert eq(lattice.det(), -1)
    assert eq(lattice.T * dual, sp.Matrix([p, r, -q]))
    # Cross product covolume identity on exact unimodular shears.
    covolume_cases = 0
    for u in range(-3, 4):
        for v in range(-3, 4):
            basis = sp.Matrix([[1, u, u*v], [0, 1, v], [0, 0, 1]])
            db = basis.inv().T
            assert db[:, 1].cross(db[:, 2]) == basis[:, 0]
            covolume_cases += 1
    d = sp.symbols("d", positive=True)
    assert eq((p*p-d*q*q) - (p-q*sp.sqrt(d))*(p+q*sp.sqrt(d)))
    assert sp.Rational(179155, 100000) > sp.Rational(3, 2)
    # The strict C0^3 < 4 follows already from pi > 3 and 3^3 > 2^4.
    assert 3**3 > 2**4
    assert eq((sp.symbols("mu", positive=True)**2 / 16)**(-2), 256 / sp.symbols("mu", positive=True)**4)
    nearest_cases = []
    for qq in range(1, 65):
        vals = []
        for dd in [2, 3]:
            root = math.isqrt(dd * qq * qq)
            pp = root + int(4*dd*qq*qq > (2*root+1)**2)
            assert (2*pp-1)**2 < 4*dd*qq*qq < (2*pp+1)**2
            vals.append(pp*pp-dd*qq*qq)
        assert vals[0] != 0 and vals[1] != 0
        nearest_cases.append(vals)
    return {"route": "Exact field-norm expansion, dual-lattice pairing, primitive-plane cross products, difference-of-squares and nearest-integer inequalities", "unimodular_covolume_cases": covolume_cases, "nearest_denominators": [1, 64], "norm_polynomial": str(sp.expand(norm)), "does_not_decide": ["lambda_d positive or zero", "lambda_s positive or zero", "Littlewood for the specified pair", "the all-integer valley exponent"]}


def fixed_checks():
    l, v = sp.symbols("l v", real=True)
    Q = sp.Matrix([[1, 0, 0], [sp.Rational(1, 2), 1, 0], [sp.Rational(1, 4), sp.Rational(1, 4), 1]])
    Z = list(Q * sp.ones(3, 1))
    A = sp.diag(*[1/z for z in Z]) * Q
    M = sp.eye(3) - A
    y = sp.Matrix([[0, 1, 0], [0, 0, 1], [1, 0, 0]])
    rstar = Q.inv() * y
    # An exact symbolic-in-depth recurrence certificate, not a finite scan.
    R = sp.Matrix([[0, 1, 0], [0, -sp.Rational(1, 2)+v/2, 1], [1, -sp.Rational(1, 8)+(1-2*l)*v/8, -sp.Rational(1, 4)+v/4]])
    assert eq(R.subs({l: 0, v: 1}), y)
    assert eq(R.subs({l: l+1, v: v/3}, simultaneous=True), M*R + sp.diag(*A.diagonal())*y)
    assert eq(R.subs(v, 0), rstar)
    P0 = (3*M-sp.eye(3))**2
    P = sp.eye(3)-P0
    N = (M-sp.eye(3)/3)*P
    assert eq(P0**2, P0) and eq(P**2, P) and eq(P0*P, sp.zeros(3))
    assert eq(N**2, sp.zeros(3)) and N != sp.zeros(3)
    Hs = [sp.eye(3), sp.Matrix([[1, sp.Rational(1, 2), 0], [sp.Rational(1, 2), 1, 0], [0, 0, 1]]), sp.Matrix([[1, sp.Rational(1, 8), sp.Rational(1, 4)], [sp.Rational(1, 8), 1, 0], [sp.Rational(1, 4), 0, 1]])]
    expected = [((4*l-10)*v+(4*l*l-4*l+5)*v*v)/64, ((-12*l-2)*v+(4*l*l-4*l+5)*v*v)/64, (4*l*l-4*l+5)*v*v/64]
    for H, want in zip(Hs, expected):
        assert all(H[:j, :j].det() > 0 for j in range(1, 4))
        difference = (R[2, :]*H*R[2, :].T-rstar[2, :]*H*rstar[2, :].T)[0]
        assert eq(difference, want)
    n = sp.symbols("n", nonnegative=True)
    assert all(c < 0 for c in sp.Poly((-12*l**3+2*l**2-4*l+5).subs(l, n+3), n).all_coeffs())
    assert all(c > 0 for c in sp.Poly((3*l*l-(l+1)**2).subs(l, n+2), n).all_coeffs())
    assert eq(4*l*l-4*l+5, 4*(l-sp.Rational(1, 2))**2+4)
    # Construct the physical six-dimensional metric directly from the orbit.
    perm = sp.Matrix([[0, 0, 1], [1, 0, 0], [0, 1, 0]])
    embed = sp.eye(3).col_join(perm.T)
    gram = sp.Matrix([[4, 3, 2], [3, 4, 2], [2, 2, 4]])
    G = embed*gram*embed.T/4+sp.eye(6)-embed*embed.T/2
    companion = sp.zeros(3).row_join(perm**2).col_join(sp.eye(3).row_join(sp.zeros(3)))
    assert eq(embed.T*G*embed, gram)
    assert eq(companion*embed, embed*perm)
    assert all(G[:j, :j].det() > 0 for j in range(1, 7))
    assert eq(companion.T*companion, sp.eye(6))
    assert companion.T*G*companion != G
    return {"route": "Closed-form vector residual satisfies the original affine recurrence symbolically in arbitrary depth, with exact base case; physical metric constructed independently", "symbolic_all_depth_sample_identity": True, "threshold_metric_count": 3, "Jordan_nilpotency_order": 2, "equality_sign_patterns": ["depths 0,1,2 pass; every L>=3 fails", "depth 0 fails; every L>=1 passes", "every finite depth fails"], "not_computationally_proved": ["general fixed-prefix exponential-polynomial theorem", "any uniform growing-T limit"]}


def circle_reduce(expr, c, s):
    num, den = sp.together(expr).as_numer_denom()
    return sp.rem(sp.expand(num), c*c+s*s-1, c) == 0


def mean_checks():
    c, s = sp.symbols("c s", real=True)
    c2, s2 = c*c-s*s, 2*c*s
    nodes = []
    ys = []
    for j in range(8):
        co, si = sp.cos(sp.pi*j/4), sp.sin(sp.pi*j/4)
        co2, si2 = sp.cos(sp.pi*j/2), sp.sin(sp.pi*j/2)
        nodes.append(sp.Matrix([co, co2, co*c+si*s, co2*c2+si2*s2]))
        ys.append(sp.Matrix([co*c-si*s, co2*c2-si2*s2]))
    U = [(z.T*z)[0] for z in nodes]
    K1 = sp.Matrix(8, 8, lambda i, j: -((nodes[i]-nodes[j]).T*(nodes[i]-nodes[j]))[0]/16)
    ones = sp.ones(8, 1)
    k1one = K1*ones
    d1 = (ones.T*k1one)[0]/8
    phi1 = k1one-d1*ones
    for j in range(8):
        assert circle_reduce(phi1[j]-(1-U[j]/2), c, s)
    derivative = sum((phi1[j]-U[j]/2)*ys[j][1] for j in range(8))/8
    target = -(c2+c2*c2-s2*s2)/4
    assert circle_reduce(derivative-target, c, s)
    assert all(circle_reduce(sum(ys[j][k] for j in range(8))/8, c, s) for k in [0, 1])
    # Exact first-step balance for arbitrary signed vector test and a positive kernel.
    mu = sp.Matrix([[sp.Rational(1, 6), sp.Rational(1, 3), sp.Rational(1, 2)]])
    kernel = sp.Matrix([[1, sp.Rational(1, 4), sp.Rational(1, 3)], [sp.Rational(1, 4), 1, sp.Rational(1, 2)], [sp.Rational(1, 3), sp.Rational(1, 2), 1]])
    tests = sp.Matrix([[2, -1], [-3, 4], [5, -2]])
    x = sp.symbols("x", positive=True)
    for j in range(3):
        D = (mu*kernel[:, j])[0]
        ej = sp.zeros(1, 3); ej[j] = 1
        updated = (mu+x*D*ej)/(1+x*D)
        assert eq(updated*tests-mu*tests, x*D*(tests[j, :]-updated*tests))
    assert F(1, 4)-F(661, 8192) > F(1, 8)
    assert F(656)+2*(1+F(1, 64))+2 < 661
    return {"route": "Exact eight-node trigonometric quadrature reconstructs the first eigenfunction perturbation and physical mark derivative, plus independent rational first-step balances", "quadrature_nodes": 8, "integrands_maximum_degree": 6, "finite_balance_tests": 3, "physical_mean_derivative": "-(cos(2 alpha)+cos(4 alpha))/4", "negative_margin_at_g_max": str(F(1, 4)-F(661, 8192)), "not_computationally_proved": ["arithmetic-free compactness and limit uniqueness", "uniform infinite coefficient extraction", "the zero-mean exceptional-phase class"]}


def clean(poly):
    return {k: v for k, v in poly.items() if v}


def padd(*polys):
    out = defaultdict(F)
    for poly in polys:
        for k, v in poly.items():
            out[k] += v
    return clean(out)


def pscale(poly, scalar):
    return clean({k: v*scalar for k, v in poly.items()})


def pmul(p, q):
    out = defaultdict(F)
    for (a, b), x in p.items():
        for (c, d), y in q.items():
            out[(a+c, b+d)] += x*y
    return clean(out)


def ppow(p, n):
    out = {(0, 0): F(1)}
    for _ in range(n):
        out = pmul(out, p)
    return out


def zeros_checks():
    # Full bivariate Fourier perturbation of the Perron equation. This does not
    # start by assuming the manuscript's proposed highest coefficient.
    U = {(0, 0): F(3, 2), (2, 0): F(1, 4), (-2, 0): F(1, 4)}
    Us = {(b, a): v for (a, b), v in U.items()}
    inner = {(1, 1): F(1, 4), (1, -1): F(3, 4), (-1, 1): F(3, 4), (-1, -1): F(1, 4)}
    minus_distance = padd(pscale(U, F(-1, 2)), pscale(Us, F(-1, 2)), inner)
    K = [pscale(ppow(minus_distance, j), F(1, math.factorial(j))) for j in range(6)]
    phi = [{(0, 0): F(1)}]
    eigen = [F(1)]
    Fs = []
    degrees = []
    for j in range(1, 6):
        S = {}
        max_source_degree = 0
        for ll in range(1, j+1):
            source_phi = {(b, a): v for (a, b), v in phi[j-ll].items()}
            full = pmul(K[ll], source_phi)
            max_source_degree = max(max_source_degree, max((abs(b) for a, b in full), default=0))
            S = padd(S, {(a, 0): v for (a, b), v in full.items() if b == 0})
        dj = S.get((0, 0), F(0))
        eigen.append(dj)
        phij = padd(S, {(0, 0): -dj}, *[pscale(phi[j-ll], -eigen[ll]) for ll in range(1, j)])
        assert phij.get((0, 0), F(0)) == 0
        assert max((abs(a) for a, b in phij), default=0) <= 2*j
        assert max_source_degree <= 2*j
        phi.append(phij)
        degrees.append(max_source_degree)
    for j in range(6):
        Fj = {}
        for ll in range(j+1):
            gauge = pscale(ppow(U, ll), F((-1)**ll, 2**ll*math.factorial(ll)))
            Fj = padd(Fj, pmul(phi[j-ll], gauge))
        Fs.append(Fj)
        assert all(a % 2 == 0 and b == 0 for a, b in Fj)
        expected = F((-1)**j, math.factorial(j)*4**j)
        assert Fj.get((2*j, 0), F(0)) == expected
        assert Fj.get((-2*j, 0), F(0)) == expected
    grid_cases = []
    for n in range(1, 6):
        qq = 2*n+1
        for j in range(n):
            assert all((a+sgn) % qq != 0 for a, b in Fs[j] for sgn in [-1, 1])
        assert all(degrees[j-1] < qq for j in range(1, n+1))
        coeff = Fs[n][(2*n, 0)]/2
        assert coeff == F((-1)**n, 2*math.factorial(n)*4**n)
        grid_cases.append({"q": qq, "order": n, "positive_q_coefficient_without_exp_i_alpha": str(coeff)})
    c, s, g = sp.symbols("c s g", real=True, nonzero=True)
    J = sp.Matrix([[1, 0], [c, s]])
    G = g*J.inv().T*sp.diag(2, 1)*J.inv()
    C = sp.Matrix([[2*c, -1], [1, 0]])
    rot = sp.Matrix([[c, -s], [s, c]])
    assert all(circle_reduce(v, c, s) for v in C*J-J*rot)
    assert eq(J.T*G*J, g*sp.diag(2, 1))
    assert eq(G.det(), 2*g*g/s**2)
    return {"route": "Full rational bivariate Fourier recursion for the normalized Perron eigenpair, followed by the actual Gaussian gauge and odd-grid averaging; independent of the author's highest-term-only script", "orders": [0, 5], "source_degrees": degrees, "eigenvalue_coefficients": list(map(str, eigen)), "odd_grid_leading_terms": grid_cases, "physical_metric_determinant": str(sp.factor(G.det())), "not_computationally_proved": ["all-order degree induction", "countable metric selection", "nested fixed Liouville system and fixed phase", "infinitely many entrance zeros", "any actual residual path outcome"]}


def joint_checks():
    # First verify the entire four-slot algebra with independent formal Gram entries.
    z = sp.symbols("z1:5", positive=True)
    delta = sp.symbols("d1:5", positive=True)
    off = sp.symbols("g12 g13 g14 g23 g24 g34", real=True)
    gram = sp.eye(4)
    pos = 0
    for i in range(4):
        for j in range(i+1, 4):
            gram[i, j] = gram[j, i] = off[pos]; pos += 1
    Q = sp.Matrix(4, 4, lambda i, j: gram[i, j] if j <= i else 0)
    A = sp.diag(*[1/x for x in z])*Q
    aa = [sum(delta[:j+1]) for j in range(4)]
    H = sp.diag(*[aa[j]/z[j] for j in range(4)])
    Ca = sp.Matrix(4, 4, lambda i, j: aa[min(i,j)]*gram[i,j]/(z[i]*z[j]))
    Ja = sp.diag(*[aa[j]/z[j]**2 for j in range(4)])
    assert eq(A*H+H*A.T, Ca+Ja)
    factors = sp.zeros(4)
    for k in range(4):
        mask = sp.diag(*[sp.Integer(j >= k)/z[j] for j in range(4)])
        factors += delta[k]*mask*gram*mask
    assert eq(Ca, factors)
    # A different actual physical test: a six-cycle, x=2 log 2, alpha=pi/3.
    ks = [sp.Integer(1), sp.Rational(1,2), sp.Rational(1,8), sp.Rational(1,16), sp.Rational(1,8), sp.Rational(1,2)]
    gp = sp.Matrix(4, 4, lambda i, j: ks[(i-j)%6])
    qp = sp.Matrix(4, 4, lambda i, j: gp[i,j] if j <= i else 0)
    zp = list(qp*sp.ones(4,1)); ap = sp.diag(*[1/t for t in zp])*qp
    lam = sp.symbols("lambda", positive=True)
    mhat = (lam*sp.eye(4)+ap).inv()[3,:]
    Khat = [sp.Matrix([mhat[k]/zp[k] if k >= j else 0 for k in range(4)]) for j in range(4)]
    for j in range(3):
        ej = sp.eye(4)[:,j]
        projected = (gp[j,:]*Khat[j+1])[0]*ej
        assert eq(Khat[j], Khat[j+1]-projected/(1+lam*zp[j]))
    assert eq(Khat[3], sp.eye(4)[:,3]/(1+lam*zp[3]))
    T = sp.symbols("T", integer=True, positive=True)
    riemann = (T+1)*(2*T+1)/(6*T*T)
    assert sp.limit(riemann, T, sp.oo) == sp.Rational(1,3)
    # Do not use any auxiliary vector as a replacement for the physical output.
    return {"route": "Formal four-slot Gram/denominator identity and increment factorization; exact Laplace terminal filter on a different legal six-cycle; exact Riemann normalization", "formal_Gram_parameters": 6, "formal_positive_denominators": 4, "legal_filter_prefix_length": 4, "legal_filter_system": "scalar alpha=pi/3 circle, radial energy 2 log 2", "riemann_limit": "1/3", "not_computationally_proved": ["uniform irrational suffix convergence", "all-n full-matrix obstruction", "original terminal covariance or physical joint convergence"]}


def physical_drive_checks():
    # Coherent tangent identities by differentiating the exact normalized
    # reproducing kernel, independent of the commutator derivation.
    w1, w2, v1, v2, a1, a2 = sp.symbols("w1 w2 v1 v2 a1 a2", real=True)
    kernel = sp.exp(-((w1-v1)**2+(w2-v2)**2)/2)
    tangent = a1*sp.diff(kernel, w1)+a2*sp.diff(kernel, w2)
    assert eq(tangent, (a1*(v1-w1)+a2*(v2-w2))*kernel)
    norm = a1*sp.diff(tangent, v1)+a2*sp.diff(tangent, v2)
    assert eq(norm.subs({v1:w1, v2:w2}, simultaneous=True), a1*a1+a2*a2)
    assert eq(tangent.subs({v1:w1, v2:w2}, simultaneous=True), 0)
    # A legal nonisometric three-cycle with unequal coherent gauges. All
    # physical/normalized kernel entries are rational because B/log(2) has
    # even integer diagonal. Use the true second output coordinate.
    B = sp.Matrix([[4,1,0],[1,6,2],[0,2,8]])
    assert all(B[:j,:j].det() > 0 for j in range(1,4))
    perm = sp.Matrix([[0,0,1],[1,0,0],[0,1,0]])
    embed = sp.eye(3).col_join(perm.T)
    metric = embed*B*embed.T/4+sp.eye(6)-embed*embed.T/2
    companion = sp.zeros(3).row_join(perm**2).col_join(sp.eye(3).row_join(sp.zeros(3)))
    assert eq(companion*embed, embed*perm)
    assert eq(embed.T*metric*embed, B)
    assert all(metric[:j,:j].det() > 0 for j in range(1,7))
    assert companion.T*metric*companion != metric
    size = 5
    rho = [sp.Integer(2)**(-B[j%3,j%3]/2) for j in range(size)]
    gram = sp.Matrix(size,size, lambda i,j: sp.Integer(2)**(B[i%3,j%3]-(B[i%3,i%3]+B[j%3,j%3])/2))
    qp = sp.Matrix(size,size, lambda i,j: gram[i,j]*rho[j]/rho[i] if j<=i else 0)
    Z = list(qp*sp.ones(size,1))
    qn = sp.Matrix(size,size, lambda i,j: gram[i,j] if j<=i else 0)
    A = sp.diag(*[1/z for z in Z])*qn
    y = [sp.Integer([1,0,0][j%3]) for j in range(size)]
    b = sp.Matrix([rho[j]*y[j] for j in range(size)])
    p = sp.symbols("p")
    # Solve the finite triangular resolvent directly; no creation-state update.
    direct = []
    for t in range(size):
        direct.append(sp.factor((b[t]-p*sum(A[t,j]*direct[j] for j in range(t)))/(1+p*A[t,t])))
        assert eq(sum(rho[j]*gram[j,t] for j in range(t+1)), Z[t]*rho[t])
        h0tt = rho[t]+sum(rho[j]*gram[j,t] for j in range(t))/(1+p)
        assert eq(h0tt, rho[t]*(Z[t]+p)/(1+p))
        forcing = 0
        for j in range(t):
            evaluations = [(y[k]-y[j])*gram[j,k] for k in range(size)]
            for ell in range(j+1,t):
                old = evaluations[ell]
                evaluations = [sp.factor(val-p*old*gram[ell,k]/(Z[ell]+p)) for k,val in enumerate(evaluations)]
            forcing += rho[j]*evaluations[t]
        predicted = b[t]+p*forcing/(Z[t]+p)
        assert eq(predicted, (1+p)*direct[t])
    return {"route": "Exact Gaussian kernel directional derivatives for P1/P5; direct symbolic triangular resolvent versus ordered P4 tangent products on a legal nonisometric unequal-gauge system", "symbolic_parameter": "p, every value off the declared poles", "physical_prefix_length": size, "actual_gauges": list(map(str,rho)), "physical_output": "true second coordinate of the three-cycle next state", "norm_identity": "||a||^2", "not_computationally_proved": ["uniform all-depth terminal bound", "original matched-row joint convergence", "a physical bad joint path"]}


CHECKS = {"cone_valley": cone_checks, "endpoint_pell": endpoint_checks, "fixed_prefix": fixed_checks, "source_mean": mean_checks, "source_zeros": zeros_checks, "joint_lyapunov": joint_checks, "physical_drive": physical_drive_checks}


def run_one(name):
    inventory = manifest_inventory(name)
    mf, proof, expected, author_script, certificate = PACKETS[name]
    result = CHECKS[name]()
    replay = {"applicable": author_script is not None}
    if author_script:
        folder = (CONT/proof).parent
        with tempfile.TemporaryDirectory(prefix="ckd_adv06_") as temp:
            copy = Path(temp)/"packet"
            shutil.copytree(folder, copy)
            completed = subprocess.run([sys.executable, "-B", str(copy/author_script)], cwd=copy, env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"}, capture_output=True, timeout=60)
            assert completed.returncode == 0, completed.stderr.decode()
            assert (copy/certificate).read_bytes() == (folder/certificate).read_bytes(), (name, "author replay bytes differ")
            replay.update({"returncode": completed.returncode, "certificate_byte_match": True, "temporary_copy_only": True, "stdout_sha256": hashlib.sha256(completed.stdout).hexdigest()})
    after = manifest_inventory(name)
    assert inventory == after
    output = {
        "reviewer": REVIEWER,
        "packet": name,
        "status": "PASS_INDEPENDENT_SYMBOLIC_AND_INTEGRITY_CHECKS",
        "proof_sha256": expected,
        "author_manifest_sha256": sha(CONT/mf),
        "checker_sha256": sha(__file__),
        "path_base": "work",
        "all_manifest_artifact_dependency_hashes_match": True,
        "author_and_dependency_bytes_preserved": True,
        "bound_author_and_dependency_files": inventory,
        "independent_check": result,
        "author_replay": replay,
        "scope_notice": "Computations have only the stated exact finite/symbolic scope. Analytic reviews separately assess every infinite quantifier. No original endpoint or parent is decided by a scan.",
    }
    out = HERE/f"adv_{name}_certificate_v01.json"
    out.write_text(json.dumps(output, indent=2, ensure_ascii=False)+"\n")
    print(json.dumps({"packet": name, "status": output["status"], "certificate": out.name, "certificate_sha256": sha(out), "author_replay": replay}, sort_keys=True), flush=True)


if __name__ == "__main__":
    names = sys.argv[1:] or list(PACKETS)
    for name in names:
        run_one(name)
