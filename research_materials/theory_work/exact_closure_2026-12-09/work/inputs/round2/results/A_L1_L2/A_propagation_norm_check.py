"""Check B0/E03's sufficient propagation constant K = 2+e^x against the TRUE star-norm of I-A.

Facts being tested (B0, section E03):
  (B0.3)  ||I-A||_* <= sup_t [1 + sum_{j<=t} A_tj sqrt(t/j) - 2 A_tt] <= K := 2+e^x
and  F = ||U|| [ e^{2x} + e^x/(2 kappa_D) sum_{j!=0} |a_j| |j|^sigma ].

The star norm is ||u||_* = max_t sqrt(t) ||u_t||, so with S = diag(1,...,sqrt(T)),
   ||I-A||_* = || S (I-A) S^{-1} ||_2 ,
which is a genuine, independently computable spectral norm (NOT the row-wise expression).
Both are reported, so the gap between the row bound and the true norm is visible.

Deterministic; no randomness anywhere.
"""
import numpy as np
import mpmath as mp

mp.mp.dps = 40

ALPHAS = {
    "sqrt2-1 (all 2s)": np.sqrt(2.0) - 1.0,
    "1/phi   (all 1s)": 0.5 * (np.sqrt(5.0) - 1.0),
    "cbrt2-1": np.cbrt(2.0) - 1.0,
}


def build_A(x, alpha, T):
    i = np.arange(1, T + 1)
    th = 2.0 * np.pi * alpha * i
    K = np.exp(x * np.cos(np.subtract.outer(th, th)))  # K[s,t] index 0-based
    # row t (0-based) uses s <= t
    Kt = np.tril(K)  # keep s<=t
    D = Kt.sum(axis=1)
    return Kt / D[:, None]


def row_bound(A):
    """sup_t [1 + sum_{j<=t} A_tj sqrt(t/j) - 2 A_tt] -- B0's middle expression."""
    T = A.shape[0]
    i = np.arange(1, T + 1)
    srt = np.sqrt(i)
    vals = np.array([
        1.0 + np.sum(A[t, : t + 1] * srt[t] / srt[: t + 1]) - 2.0 * A[t, t]
        for t in range(T)
    ])
    return float(vals.max()), vals


def true_star_norm(A, power_iters=0):
    """||S(I-A)S^{-1}||_2 with S = diag(sqrt(1..T))."""
    T = A.shape[0]
    s = np.sqrt(np.arange(1, T + 1))
    B = (np.eye(T) - A) * s[:, None] / s[None, :]
    if power_iters:  # crude lower bound for big T
        rng = np.random.default_rng(0)
        v = rng.standard_normal(T) + 0j
        v /= np.linalg.norm(v)
        lam = 0.0
        for _ in range(power_iters):
            w = B @ v
            nw = np.linalg.norm(w)
            v, lam = w / nw, nw
        return float(lam)
    return float(np.linalg.svd(B, compute_uv=False)[0])


def fourier_tail(x, sigma, kappaD, J=600):
    X = mp.mpf(x)
    lam = mp.besseli(1, X) / mp.besseli(0, X)
    E = mp.e
    tot = mp.mpf(0)
    a_small, tail_terms = {}, []
    for j in range(-J, J + 1):
        if j == 0:
            a_small[j] = mp.besseli(1, X) - lam * mp.besseli(0, X)  # a_0 must vanish
            continue
        aj = mp.besseli(abs(j - 1), X) - lam * mp.besseli(abs(j), X)
        term = abs(aj) * mp.mpf(abs(j)) ** sigma
        tot += term
        if abs(j) <= 3:
            a_small[j] = aj
        if abs(j) >= J - 3:
            tail_terms.append(term)
    F = E ** (2 * X) + E ** X / (2 * mp.mpf(kappaD)) * tot
    return F, tot, lam, a_small, max(tail_terms)


def fmt_tab(header, rows):
    print(header)
    for r in rows:
        print(r)


def main():
    print("=" * 100)
    print("(1) star norm of I-A: true spectral norm  vs  B0's row expression  vs  K = 2+e^x")
    print("=" * 100)
    for x in (0.1, 1.0, 3.0):
        Kb = 2.0 + np.exp(x)
        wider = 1.0 + 2.0 * np.exp(2.0 * x)
        print(f"\n--- x = {x}   K=2+e^x = {Kb:.10f}   wider 1+2e^(2x) = {wider:.10f} ---")
        print(f"{'alpha':18s} {'T':>6s} {'true||I-A||_*':>15s} {'row_expr':>13s} "
              f"{'true/K':>9s} {'row/K':>9s} {'max A_tt':>10s}")
        for name, a in ALPHAS.items():
            for T in (200, 500, 1000):
                A = build_A(x, a, T)
                rb, _ = row_bound(A)
                tn = true_star_norm(A)
                print(f"{name:18s} {T:6d} {tn:15.9f} {rb:13.9f} "
                      f"{tn/Kb:9.5f} {rb/Kb:9.5f} {A.diagonal().max():10.7f}")
        # one large-T run with power iteration
        T = 4000
        A = build_A(x, ALPHAS["sqrt2-1 (all 2s)"], T)
        rb, _ = row_bound(A)
        tn = true_star_norm(A, power_iters=300)
        print(f"{'sqrt2-1 (all 2s)':18s} {T:6d} {tn:15.9f}*{rb:13.9f} {tn/Kb:9.5f} {rb/Kb:9.5f}"
              f"   (*power iteration lower bound)")

    print("\n" + "=" * 100)
    print("(2) how strong is the row bound: max_t { 1 - A_tt + sum_{j<t} A_tj sqrt(t/j) }")
    print("    (K subtracts 2A_tt; A_tt >= e^{-2x}/t decays, so the loss is O(1/t))")
    print("=" * 100)
    for x in (0.1, 1.0, 3.0):
        A = build_A(x, ALPHAS["sqrt2-1 (all 2s)"], 3000)
        rb, vals = row_bound(A)
        arg = int(vals.argmax())
        print(f"  x={x}: row_expr_max={rb:.9f} at t={arg + 1}; "
              f"K-C = {2.0 + np.exp(x) - rb:.3e};  A_tt(t*max)={A[arg, arg]:.3e}")

    print("\n" + "=" * 100)
    print("(3) two-sided Fourier tail F/||U|| (a_j = I_{|j-1|} - lam I_{|j|})")
    print("=" * 100)
    cases = [
        ("A1 witness: 2D quadratic field, kappa=7^-3, sigma=3", 3, mp.mpf(7) ** -3),
        ("golden ratio 1D, kappa=1/sqrt5, sigma=1", 1, 1 / mp.sqrt(5)),
        ("golden ratio 1D, kappa=1/sqrt5, sigma=2", 2, 1 / mp.sqrt(5)),
        ("golden ratio 1D, kappa=1/sqrt5, sigma=4", 4, 1 / mp.sqrt(5)),
    ]
    for x in (0.1, 1.0, 5.0):
        print(f"\n--- x = {x} ---")
        for name, sg, kp in cases:
            F, tot, lam, a_small, tail = fourier_tail(x, sg, kp)
            print(f"  {name}")
            print(f"    lam = {mp.nstr(lam, 15)}   a_0 = {mp.nstr(a_small[0], 5)} (must be 0)")
            print(f"    sum|a_j||j|^{sg} = {mp.nstr(tot, 12)}   tail term ~ {mp.nstr(tail, 4)}")
            print(f"    F/||U|| = {mp.nstr(F, 15)}")
        F, tot, lam, a_small, tail = fourier_tail(x, 3, mp.mpf(7) ** -3)
        print("    a_j for |j|<=3: " + ", ".join(
            f"a[{j}]={mp.nstr(v, 8)}" for j, v in sorted(a_small.items())))

    print("\n" + "=" * 100)
    print("(4) sanity: 1+2e^{2x} at x=0.1 (B0 quotes 3.4428055163)")
    print("=" * 100)
    print(f"  1+2e^0.2 = {mp.nstr(1 + 2 * mp.e ** mp.mpf('0.2'), 15)}")


if __name__ == "__main__":
    main()
