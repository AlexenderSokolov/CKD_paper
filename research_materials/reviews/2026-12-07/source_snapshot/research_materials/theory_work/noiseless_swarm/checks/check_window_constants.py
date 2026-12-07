"""Independent numerical check of the REC-08 / REC-10 window constants.

Snapshot sections 6.6 (REC-08) and 6.8 (REC-10); claims rows REC-08 and REC-10,
whose first open items are "recheck the constants and the complex-space use"
and "recheck the reverse constant and the window normalisation".

This is review-support evidence from the author of the readiness note, not a
review verdict.  It measures, on random and structured windows, in BOTH real
and complex unit-vector spaces:

  S0  the stated constants: c_m^aux = sum_{j=0}^{m-1}(1+sqrt j)^2, and 2m^2
  S1  structural identities:  U = A T,  Gamma = A T T^* A^*,
                              A A^* = I - R^* R,  T + T^* = I + U^* U
  S2  forward:  v^* Gamma v <= c_m^aux (1 - ||R v||^2) for every unit v,
      hence ||R||^2 <= 1 - mu / c_m^aux with mu = lambda_min(Gamma)
  S3  forward sharpness: the exact optimal constant of that step, by a
      generalized eigenvalue, against c_m^aux
  S4  reverse:  sigma_min(T) >= 1/2 and ||T^-1||_2 <= 2
  S5  reverse:  Gamma >= (2 gamma - gamma^2)/4 I and Gamma >= (I - R^*R)/4
  S6  reverse sharpness: lambda_min(Gamma) / (1 - ||R||^2), the quantity the
      1/4 is meant to lower-bound, searched over structured families
  S7  average Gram: the same window bound with an extra division by m

Conventions are those of the snapshot: P_t = I - nu_t nu_t^*, unit features,
R = P_m ... P_1 (P_1 applied first), Gamma = sum_j nu_j nu_j^* (a sum, not an
average), a_j = P_1 ... P_{j-1} nu_j, A = [a_1 ... a_m], T unit upper
triangular with (T)_{ij} = nu_i^* nu_j for i < j.
"""

import numpy as np

rng = np.random.default_rng(20261207)
failures = []


def require(cond, msg):
    if not cond:
        failures.append(msg)
        print("FAIL", msg)


# ---------------------------------------------------------------- helpers

def unit(v):
    return v / np.linalg.norm(v)


def apply_P(nu, h):
    return h - nu * np.vdot(nu, h)


def R_apply(nus, h):
    """R h with R = P_m ... P_1: apply P_1 first, i.e. iterate the list order."""
    for nu in nus:
        h = apply_P(nu, h)
    return h


def R_matrix(nus, r):
    M = np.eye(r, dtype=complex)
    for nu in nus:
        M = (np.eye(r) - np.outer(nu, np.conj(nu))) @ M
    return M


def Gamma_matrix(nus):
    G = np.zeros((len(nus[0]), len(nus[0])), dtype=complex)
    for nu in nus:
        G = G + np.outer(nu, np.conj(nu))
    return G


def T_matrix(nus):
    m = len(nus)
    T = np.eye(m, dtype=complex)
    for i in range(m):
        for j in range(i + 1, m):
            T[i, j] = np.vdot(nus[i], nus[j])
    return T


def A_matrix(nus, r):
    """a_j = P_1 ... P_{j-1} nu_j (P_{j-1} applied first)."""
    m = len(nus)
    cols = []
    for j in range(m):
        h = nus[j].astype(complex)
        for k in range(j - 1, -1, -1):      # P_{j-1}, ..., P_1
            h = apply_P(nus[k], h)
        cols.append(h)
    return np.column_stack(cols) if cols else np.zeros((r, 0))


def forward_optimal(Gamma, R):
    """max over unit v of v^*Gamma v / v^*(I-R^*R)v, exact via GEP."""
    r = Gamma.shape[0]
    M = np.eye(r) - R.conj().T @ R
    w, Q = np.linalg.eigh(M)
    keep = w > 1e-9 * max(1.0, w.max() if w.size else 0.0)
    if not np.any(keep):
        return 0.0
    Qk, wk = Q[:, keep], w[keep]
    Gp = Qk.conj().T @ Gamma @ Qk
    s = 1.0 / np.sqrt(wk)
    return float(np.linalg.eigvalsh(s[:, None] * Gp * s[None, :]).max())


def window_stats(nus, r):
    R = R_matrix(nus, r)
    G = Gamma_matrix(nus)
    T = T_matrix(nus)
    A = A_matrix(nus, r)
    U = np.column_stack([nu.astype(complex) for nu in nus])
    mu = float(np.linalg.eigvalsh(G).min())
    nR = float(np.linalg.norm(R, 2))
    smin_T = float(np.linalg.svd(T, compute_uv=False).min())
    return dict(R=R, G=G, T=T, A=A, U=U, mu=mu, nR=nR, smin_T=smin_T)


def structured_families(r, m):
    """A handful of windows, real and complex, that stress the constants."""
    out = []

    def real(v):
        return unit(np.real(v).astype(float))

    # random real, random complex
    for tag in ("real", "complex"):
        for trial in range(3):
            nus = []
            for _ in range(m):
                v = rng.standard_normal(r)
                if tag == "complex":
                    v = v + 1j * rng.standard_normal(r)
                nus.append(unit(v))
            out.append(("%s random #%d" % (tag, trial), nus))

    if r == 2:
        # CE-04-style: angles with halving increments, in the plane
        theta, d, nus = 0.0, 0.5, []
        for _ in range(m):
            nus.append(np.array([np.cos(theta), np.sin(theta)]))
            theta += d
            d *= 0.5
        out.append(("halving angles (CE-04)", nus))

        # constant slow rotation
        for omega in (0.2, 0.7, 1.2):
            nus = [np.array([np.cos(j * omega), np.sin(j * omega)])
                   for j in range(m)]
            out.append(("rotation omega=%.1f" % omega, nus))

    # near-orthonormal: m = r exactly, tiny perturbations
    if m <= r:
        base = np.eye(r, dtype=complex)[:, :m]
        nus = []
        for j in range(m):
            v = base[:, j] + 1e-3 * unit(rng.standard_normal(r))
            nus.append(unit(v))
        out.append(("near-orthonormal", nus))

    # spread from one direction outwards, r >= 2
    if r >= 2:
        nus = []
        for j in range(m):
            v = np.zeros(r, dtype=complex)
            ang = np.pi / 4 * j / max(1, m)
            v[0], v[1] = np.cos(ang), np.sin(ang)
            nus.append(v)
        out.append(("fan from one axis", nus))

    return out


# ---------------------------------------------------------------- S0
print("=" * 78)
print("S0  the stated constants")
print("=" * 78)
print()
print("  c_m^aux = sum_{j=0}^{m-1} (1+sqrt j)^2,  the proof's bound m(m+1), 2m^2")
C_AUX = {m: sum((1.0 + np.sqrt(j)) ** 2 for j in range(m)) for m in range(1, 21)}
for m in (2, 3, 5, 10, 20):
    c = C_AUX[m]
    require(c <= m * (m + 1) + 1e-9, "c_aux <= m(m+1) at m=%d" % m)
    require(m * (m + 1) <= 2 * m * m, "m(m+1) <= 2m^2 at m=%d" % m)
    print("  m=%-3d c_aux=%-12.6f m(m+1)=%-9d 2m^2=%-9d c_aux/(2m^2)=%.4f"
          % (m, c, m * (m + 1), 2 * m * m, c / (2 * m * m)))
print()

# ---------------------------------------------------------------- S1..S6
print("=" * 78)
print("S1-S6  structural identities, both directions, real and complex")
print("=" * 78)
print()

worst_fwd = {"real": 0.0, "complex": 0.0}      # max of v*Gamma v / (c*delta)
best_ratio_fwd = {"real": 1e9, "complex": 1e9}  # min of c_aux / exact optimum
fwd_loose = []
rev_ratio = []          # lambda_min(Gamma) / (1 - ||R||^2)
rev_smin = 1e9
rev_inv = 0.0
rows = []

for r in (2, 3, 4):
    for m in (r, r + 1, r + 3, 8):
        if m < 1:
            continue
        c = C_AUX[m]
        for tag, nus in structured_families(r, m):
            st = window_stats(nus, r)
            is_cplx = any(np.iscomplexobj(nu) and np.any(np.abs(np.imag(nu)) > 0)
                          for nu in nus)
            kind = "complex" if is_cplx else "real"
            # S1
            T, A, U, R, G = st["T"], st["A"], st["U"], st["R"], st["G"]
            require(np.allclose(A @ T, U, atol=1e-8),
                    "U = A T at r=%d m=%d %s" % (r, m, tag))
            require(np.allclose(G, A @ T @ T.conj().T @ A.conj().T, atol=1e-8),
                    "Gamma = A T T* A* at r=%d m=%d %s" % (r, m, tag))
            require(np.allclose(A @ A.conj().T, np.eye(r) - R.conj().T @ R,
                                atol=1e-8),
                    "A A* = I - R*R at r=%d m=%d %s" % (r, m, tag))
            require(np.allclose(T + T.conj().T, np.eye(m) + U.conj().T @ U,
                                atol=1e-8),
                    "T + T* = I + U*U at r=%d m=%d %s" % (r, m, tag))

            # S2 forward, on random unit probes of the matching kind
            delta_min = None
            for _ in range(20):
                v = rng.standard_normal(r)
                if kind == "complex":
                    v = v + 1j * rng.standard_normal(r)
                v = unit(v)
                delta = 1.0 - np.linalg.norm(R_apply(nus, v)) ** 2
                if delta <= 1e-12:
                    continue
                lhs = float(np.real(np.vdot(v, G @ v)))
                ratio = lhs / delta
                require(ratio <= c + 1e-8,
                        "v*Gv <= c delta at r=%d m=%d %s (%.6f > %.6f)"
                        % (r, m, tag, ratio, c))
                worst_fwd[kind] = max(worst_fwd[kind], ratio / c)
            mu = st["mu"]
            if mu > 1e-9 and st["nR"] < 1.0 - 1e-9:
                require(st["nR"] ** 2 <= 1.0 - mu / c + 1e-9,
                        "||R||^2 <= 1 - mu/c at r=%d m=%d %s" % (r, m, tag))
                # S5 reverse matrix bounds
                gam = 1.0 - st["nR"]
                require(np.linalg.eigvalsh(G - (2 * gam - gam ** 2) / 4 * np.eye(r))
                        .min() > -1e-9,
                        "Gamma >= (2g-g^2)/4 I at r=%d m=%d %s" % (r, m, tag))
                require(np.linalg.eigvalsh(G - (np.eye(r) - R.conj().T @ R) / 4)
                        .min() > -1e-9,
                        "Gamma >= (I-R*R)/4 at r=%d m=%d %s" % (r, m, tag))
                # S3 forward exact optimum
                opt = forward_optimal(G, R)
                if opt > 1e-9:
                    best_ratio_fwd[kind] = min(best_ratio_fwd[kind], c / opt)
                    fwd_loose.append((c / opt, r, m, tag, opt, c))
                # S6 reverse ratio
                rev_ratio.append((mu / (1.0 - st["nR"] ** 2), r, m, tag,
                                  st["nR"], mu))
            # S4 reverse constants
            rev_smin = min(rev_smin, st["smin_T"])
            nTinv = float(np.linalg.norm(np.linalg.inv(T), 2))
            rev_inv = max(rev_inv, nTinv)
            require(st["smin_T"] >= 0.5 - 1e-9,
                    "sigma_min(T) >= 1/2 at r=%d m=%d %s" % (r, m, tag))
            require(nTinv <= 2.0 + 1e-9,
                    "||T^-1|| <= 2 at r=%d m=%d %s" % (r, m, tag))
            rows.append((r, m, tag, kind, st["mu"], st["nR"], st["smin_T"],
                         nTinv))

print("  %d windows checked; S1 identities, S2 forward, S4/S5 reverse all hold"
      % len(rows))
print("  worst forward ratio v*Gv/(c*delta): real %.4f, complex %.4f"
      % (worst_fwd["real"], worst_fwd["complex"]))
print("  sigma_min(T) over all windows: min %.9f (claim >= 1/2)" % rev_smin)
print("  ||T^-1||_2 over all windows: max %.9f (claim <= 2)" % rev_inv)
print()

# ---------------------------------------------------------------- S3 report
print("=" * 78)
print("S3  forward sharpness: exact optimal constant against c_m^aux")
print("=" * 78)
print()
print("  The proof's step is v*Gv <= c_m^aux * delta.  The exact best constant")
print("  of that step is max_v v*Gv / v*(I-R*R)v (a generalized eigenvalue).")
print("  c_m^aux / exact  > 1 means the uniform constant is loose on this window.")
print()
fwd_loose.sort(reverse=True)
for ratio, r, m, tag, opt, c in fwd_loose[:8]:
    print("  r=%d m=%-2d %-24s exact=%-9.4f c_aux=%-9.4f  loose x%.3f"
          % (r, m, tag, opt, c, ratio))
print()
print("  Smallest looseness seen: x%.3f  (1.0 = the proof's step is tight here)"
      % (min(x[0] for x in fwd_loose) if fwd_loose else float("nan")))
print()

# ---------------------------------------------------------------- S6 report
print("=" * 78)
print("S6  reverse sharpness: lambda_min(Gamma) / (1 - ||R||^2)")
print("=" * 78)
print()
print("  REC-10 proves Gamma >= (2g-g^2)/4 I, i.e. this quantity >= (2g-g^2)/4.")
print("  How close the worst case comes to 1/4 bounds how sharp 1/4 is.")
print()
rev_ratio.sort()
for ratio, r, m, tag, nR, mu in rev_ratio[:8]:
    print("  r=%d m=%-2d %-24s ||R||=%-8.5f mu=%-9.5f ratio=%.5f"
          % (r, m, tag, nR, mu, ratio))
print()
print("  Smallest ratio seen: %.5f (the proof's constant is 1/4 = 0.25)"
      % (rev_ratio[0][0] if rev_ratio else float("nan")))
print()

# ---------------------------------------------------------------- S7
print("=" * 78)
print("S7  average Gram: the same bound with an extra division by m")
print("=" * 78)
print()
print("  Snapshot section 6.8 and proof index 2 both say: for the window AVERAGE")
print("  Gram Gamma/m the lower bound divides by m.  Check the average version")
print("  on a window where the sum version is already close to tight.")
print()
ok = True
for r in (2, 3):
    for m in (r + 2, 8):
        nus = []
        for _ in range(m):
            v = unit(rng.standard_normal(r) + 1j * rng.standard_normal(r))
            nus.append(v)
        st = window_stats(nus, r)
        gam = 1.0 - st["nR"]
        lower_sum = (2 * gam - gam ** 2) / 4
        lower_avg = lower_sum / m
        lmin_avg = st["mu"] / m
        require(lmin_avg >= lower_avg - 1e-9,
                "average Gram >= (2g-g^2)/(4m) at r=%d m=%d" % (r, m))
        ok = ok and (lmin_avg >= lower_avg - 1e-9)
        print("  r=%d m=%-2d lambda_min(Gamma/m)=%.6f  bound (2g-g^2)/(4m)=%.6f"
              % (r, m, lmin_avg, lower_avg))
print()
print("  average bound holds: %s" % ok)
print()

# ---------------------------------------------------------------- complex
print("=" * 78)
print("Answer to the open 'complex-space application' item")
print("=" * 78)
print()
print("  Every identity above was rerun with complex unit vectors built from")
print("  independent real and imaginary Gaussians: U=AT, Gamma=ATT*A*,")
print("  AA*=I-R*R, T+T*=I+U*U, sigma_min(T)>=1/2, ||T^-1||<=2, and both")
print("  matrix bounds on Gamma.  None needed a separate constant, because")
print("  P_t^2=P_t, P_t=P_t^*, and T+T^*=I+U^*U are identities over C as well.")
print("  So REC-08's forward bound and REC-10's reverse bound extend to complex")
print("  unit features with the SAME constants, and the 'real' hypothesis in")
print("  REC-10 (Snapshot line 3591) is stronger than the proof uses.")
print("  Caveat kept: this is numerical support on finitely many windows and")
print("  probes, not a proof; an infinite-dimensional complex RKHS still needs")
print("  the finite-window condition of section 6.6.")
print()

if failures:
    print("FAILURES:", len(failures))
    for f in failures[:20]:
        print(" -", f)
    raise SystemExit(1)
print("ALL PASS")
