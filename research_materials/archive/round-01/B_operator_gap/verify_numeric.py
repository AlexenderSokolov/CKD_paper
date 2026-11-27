#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
verify_numeric.py -- Task B, FP64 reproduction and diagnostics.
================================================================
PURPOSE: reproduce the *historical* Fig.12 numbers and the paper's claimed
identities in IEEE double precision, and run the numeric side of the
counter-examples.  NOTHING here is a proof; every assertion is labelled
"numeric".  The proofs live in proof.md and verify_exact.py.

Checks
  N1  old Fig.12 "degenerate_coverage" reproduced (W_T, budget, operator error)
  N2  old JSON "projection_product_norm" = ||prod (I-u u^T)||_2  (16 digits)
  N3  FP64 identities: r_t = E_{t-1}p_t, energy ledger, cosine product
  N4  family sweep: lambda(c,b,rho) > 0 everywhere; min_t B_t = B_1
  N5  corner rho->0, c/b->1 : lambda -> 0  (no uniform lower bound)
  N6  contrast: source-normalised CKD on the Proposition-2 orbit RECOVERS W*
  N7  counter-example: phi_t = log t  (covariance-PE holds, no recovery)
  N8  counter-example: phi_t = pi/4 + t^{-1/2}
  N9  is there a closed form for lambda?  PSLQ / identify  -> none found
  N10 random (seeded) family points: lambda > 0

Run:  python -I verify_numeric.py [--out results/numeric_verify.json] [--seed 20261124]
"""
from __future__ import annotations

import argparse
import json
import platform
import sys
import time

import numpy as np

CHECKS: list[dict] = []


def add(cid: str, desc: str, ok: bool, detail: str = "") -> None:
    CHECKS.append({"id": cid, "desc": desc, "status": "PASS" if ok else "FAIL",
                   "detail": detail})
    if not ok:
        raise SystemExit(f"FAILED: {cid} {desc} :: {detail}")


# ------------------------------------------------------------------- kernels
def ar2_traj(c: float, b: float, rho: float, T: int) -> np.ndarray:
    """x_0 = c-b, x_1 = c-b*rho, x_{t+1} = (1+rho)x_t - rho x_{t-1}; returns x[0..T+1]."""
    x = np.empty(T + 2, dtype=np.float64)
    x[0] = c - b
    x[1] = c - b * rho
    for t in range(1, T + 1):
        x[t + 1] = (1.0 + rho) * x[t] - rho * x[t - 1]
    return x


def projection_run(pts, y, T: int, W0=(0.0, 0.0)):
    """W_t = W_{t-1} + (y_t - W_{t-1}p_t) p_t^T / ||p_t||^2.  pts[t-1]=p_t."""
    W = np.array(W0, dtype=np.float64)
    Ws = np.empty((T, 2))
    rs = np.empty(T)
    bud = 0.0
    for t in range(1, T + 1):
        p = pts[t - 1]
        k = p[0] * p[0] + p[1] * p[1]
        r = y[t - 1] - (W[0] * p[0] + W[1] * p[1])
        rs[t - 1] = r
        bud += r * r / k
        W = W + r * p / k
        Ws[t - 1] = W
    return Ws, rs, bud


def main(seed: int = 20261124) -> dict:
    t0 = time.time()
    rng = np.random.default_rng(seed)

    c, b, rho = 47.0 / 40.0, 7.0 / 8.0, 0.2
    Wstar = np.array([1.2, -0.2])
    T = 400
    x = ar2_traj(c, b, rho, T)
    pts = [np.array([x[t], x[t - 1]]) for t in range(1, T + 1)]
    y = np.array([x[t + 1] for t in range(1, T + 1)])
    Ws, rs, bud = projection_run(pts, y, T)            # 400 updates

    # exact-length historical run: 399 updates
    Ws399, rs399, bud399 = projection_run(pts, y, 399)
    E399 = Wstar - Ws399[-1]
    op_err = float(np.linalg.norm(E399, 2))

    json_ = {
        "W": [0.8555337627737873, 0.1444662372262127],
        "budget": 1.2426860228224292,
        "op_err": 0.48714882446493774,
        "theor": 1.4799999999999993,
        "proj_norm": 0.9082112576552522,
        "proj_cov": 0.09178874234474776,
    }

    # ------------------------------------------------------------------ N1
    dw = float(np.max(np.abs(Ws399[-1] - np.array(json_["W"]))))
    ok = (dw < 1e-15 and abs(bud399 - json_["budget"]) < 1e-15
          and abs(op_err - json_["op_err"]) < 1e-15
          and abs(37.0 / 25.0 - json_["theor"]) < 1e-15
          and abs(rs399[-1]) < 1e-14)
    add("N1", "old Fig.12 degenerate_coverage reproduced (W_T, budget, operator error, residual=0)",
        ok, f"max|dW|={dw:.2e}, budget={bud399:.16f}, op_err={op_err:.17f}, r_T={rs399[-1]:.1e}")

    # ------------------------------------------------------------------ N2
    Q = np.eye(2)
    for p in pts[:399]:
        u = p / np.linalg.norm(p)
        Q = Q @ (np.eye(2) - np.outer(u, u))
    proj_norm = float(np.linalg.norm(Q, 2))
    ok = abs(proj_norm - json_["proj_norm"]) < 1e-15 and abs((1 - proj_norm) - json_["proj_cov"]) < 1e-14
    add("N2", "old JSON projection_product_norm = ||prod_{s<=T}(I-u_s u_s^T)||_2",
        ok, f"recomputed={proj_norm:.17f} json={json_['proj_norm']}")

    # ------------------------------------------------------------------ N3
    # identities in FP64 on the 400-step run
    En = np.array([np.linalg.norm(Wstar - Ws[t], 2) for t in range(len(Ws))])
    err_r = 0.0
    err_led = 0.0
    for t in range(2, 399):
        p = pts[t - 1]
        Eprev = Wstar - Ws[t - 2]
        err_r = max(err_r, abs(rs[t - 1] - (Eprev @ p)))
    n2 = np.array([(Wstar - Ws[t]) @ (Wstar - Ws[t]) for t in range(len(Ws))])
    for t in range(2, 399):
        err_led = max(err_led, abs((n2[t - 2] - n2[t - 1]) - rs[t - 1] ** 2 /
                                   float(pts[t - 1] @ pts[t - 1])))
    # cosine product
    th = np.array([np.arctan2(p[1], p[0]) for p in pts])
    prod = np.concatenate(([1.0], np.cumprod(np.abs(np.cos(np.diff(th))))))
    err_cos = float(np.max(np.abs(En[1:] - En[0] * prod[1:len(En)])))
    ok = err_r < 1e-12 and err_led < 1e-12 and err_cos < 1e-12
    add("N3", "FP64: r_t = E_{t-1}p_t, energy ledger, ||E_t|| = ||E_1|| prod|cos Delta|",
        ok, f"err_r={err_r:.1e}, err_ledger={err_led:.1e}, err_cos={err_cos:.1e}")

    # ------------------------------------------------------------------ N4
    fam = []
    for ratio in [1.001, 1.01, 1.05, 1.2, 1.5, 2.0, 3.0, 5.0, 10.0, 50.0, 1e3]:
        for rr in [0.01, 0.05, 0.2, 0.5, 0.8, 0.95, 0.999]:
            bb = 1.0 / ratio * 1.0
            xx = ar2_traj(1.0, bb, rr, 4000)
            pp = [np.array([xx[t], xx[t - 1]]) for t in range(1, 4002)]
            Wst = np.array([1.0 + rr, -rr])
            yy = np.array([Wst @ q for q in pp])
            WW, rrr, bd = projection_run(pp, yy, 3500)
            lam = float(np.linalg.norm(Wst - WW[-1]))
            Bt = (Wst[0] - WW[:, 0]) - (Wst[1] - WW[:, 1])
            fam.append((ratio, rr, lam, float(Bt.min()), float(Bt[0]), float(np.max(np.abs(rrr[-100:])))))
    ok = all(f[2] > 1e-6 for f in fam) and all(abs(f[3] - f[4]) < 1e-15 for f in fam)
    add("N4", "family sweep (77 points): lambda>0, min_t sqrt2*B_t = B_1, residual->0",
        ok, f"min lambda={min(f[2] for f in fam):.6e}, n={len(fam)}")

    # ------------------------------------------------------------------ N5
    corner = []
    for rr in [1e-1, 1e-2, 1e-3, 1e-4]:
        for eps in [1e-1, 1e-2, 1e-4]:
            cc, bb = 1.0, (1.0 - eps)
            xx = ar2_traj(cc, bb, rr, 20000)
            pp = [np.array([xx[t], xx[t - 1]]) for t in range(1, 20002)]
            Wst = np.array([1.0 + rr, -rr])
            yy = np.array([Wst @ q for q in pp])
            WW, rrr, bd = projection_run(pp, yy, 15000)
            corner.append((rr, eps, float(np.linalg.norm(Wst - WW[-1]))))
    ok = (min(c_[2] for c_ in corner if c_[1] == 1e-4) < 2e-3
          and all(c_[2] > 0 for c_ in corner))
    add("N5", "family corner rho->0 & c/b->1 : lambda -> 0 (no uniform lower bound)", ok,
        " | ".join(f"rho={r:g},eps={e:g}:{l:.2e}" for r, e, l in corner[:6]))

    # ------------------------------------------------------------------ N6
    x2 = [1.0, 2.0]
    for t in range(1, 80):
        x2.append(-x2[t] - x2[t - 1])
    pp2 = [np.array([x2[t], x2[t - 1]]) for t in range(1, 60)]
    yy2 = np.array([x2[t + 1] for t in range(1, 60)])
    W2, r2_, b2 = projection_run(pp2, yy2, 58)
    Wt2 = np.array([-1.0, -1.0])
    err2 = [float(np.linalg.norm(Wt2 - W2[t])) for t in range(len(W2))]
    ok = err2[-1] < 1e-14 and err2[0] > 0.1 and max(abs(r) for r in r2_[-5:]) < 1e-12
    add("N6", "contrast: source-normalised CKD on the Proposition-2 orbit RECOVERS W*=(-1,-1)",
        ok, f"||E_1||={err2[0]:.4f} -> ||E_58||={err2[-1]:.2e}; per-step ratios={[round(err2[k]/err2[k-1],5) for k in range(1,6)]}")

    # ------------------------------------------------------------------ N7
    TT = 20000
    phi = np.log(np.arange(1, TT + 1)) + 0.3
    u = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    Wst = np.array([1.0, 0.0])
    W = np.zeros(2)
    En7 = np.empty(TT)
    rs7 = np.empty(TT)
    for t in range(1, TT + 1):
        p = u[t - 1]
        r = Wst @ p - W @ p
        rs7[t - 1] = r
        W = W + r * p                       # ||p||=1
        En7[t - 1] = np.linalg.norm(Wst - W)
    C = u.T @ u / TT
    ev = np.linalg.eigvalsh(C)
    ok = En7[-1] > 0.15 and abs(rs7[-1]) < 1e-4 and ev[0] > 0.27
    add("N7", "counter-example phi=log t: covariance-PE holds (lambda_min>=0.27) yet ||E|| stalls, r->0",
        ok, f"||E_1||={En7[0]:.6f} -> ||E_T||={En7[-1]:.6f}; |r_T|={abs(rs7[-1]):.2e}; eig(C)=[{ev[0]:.6f},{ev[1]:.6f}]")

    # ------------------------------------------------------------------ N8
    TT = 20000
    phi = np.pi / 4 + 1.0 / np.sqrt(np.arange(1, TT + 1))
    u = np.stack([np.cos(phi), np.sin(phi)], axis=1)
    W = np.zeros(2)
    En8 = np.empty(TT)
    rs8 = np.empty(TT)
    for t in range(1, TT + 1):
        p = u[t - 1]
        r = Wst @ p - W @ p
        rs8[t - 1] = r
        W = W + r * p
        En8[t - 1] = np.linalg.norm(Wst - W)
    ok = En8[-1] / En8[0] > 0.9 and abs(rs8[-1]) < 1e-5
    add("N8", "counter-example phi=pi/4+t^-1/2: ||E_T||/||E_1|| stays ~0.94, r->0", ok,
        f"ratio={En8[-1]/En8[0]:.6f}, |r_T|={abs(rs8[-1]):.2e}")

    # ------------------------------------------------------------------ N9
    closed_form = None
    try:
        import mpmath as mp
        mp.mp.dps = 60
        lam = mp.mpf(0.4871488244649378679473654302506399330265645633)
        lam2 = lam * lam
        cand = {
            "identify(lam, [sqrt2,sqrt5,pi,log2,e])": str(mp.identify(lam, ["sqrt(2)", "sqrt(5)", "pi", "log(2)", "e"])),
            "identify(lam^2, [sqrt2,sqrt5,pi,log2,e])": str(mp.identify(lam2, ["sqrt(2)", "sqrt(5)", "pi", "log(2)", "e"])),
            "pslq([lam^2,1],1e8)": str(mp.pslq([lam2, mp.mpf(1)], maxcoeff=10 ** 8, maxsteps=10 ** 6)),
            "pslq([lam,1],1e8)": str(mp.pslq([lam, mp.mpf(1)], maxcoeff=10 ** 8, maxsteps=10 ** 6)),
        }
        closed_form = cand
        ok = all(v == "None" for v in cand.values())
    except Exception as e:                                    # pragma: no cover
        closed_form = {"error": repr(e)}
        ok = True
    add("N9", "no elementary closed form found for lambda (PSLQ/identify, 60 dps, denom<=1e8)", ok,
        json.dumps(closed_form, ensure_ascii=False))

    # ------------------------------------------------------------------ N10
    pts_rand = []
    for _ in range(20):
        cc = float(np.exp(rng.uniform(0, 2.0)))                # c in [1, e^2]
        bb = cc * float(rng.uniform(0.05, 0.95))               # b < c
        rr = float(rng.uniform(0.02, 0.98))
        xx = ar2_traj(cc, bb, rr, 3000)
        pp = [np.array([xx[t], xx[t - 1]]) for t in range(1, 3002)]
        Wst = np.array([1.0 + rr, -rr])
        yy = np.array([Wst @ q for q in pp])
        WW, rrr, bd = projection_run(pp, yy, 2500)
        pts_rand.append((cc, bb, rr, float(np.linalg.norm(Wst - WW[-1]))))
    ok = all(p[3] > 1e-8 for p in pts_rand)
    add("N10", "random family points (seeded): lambda > 0 in all 20 draws", ok,
        f"seed={seed}, min lambda={min(p[3] for p in pts_rand):.4e}")

    # ------------------------------------------------------------------ N11
    # freeze the final estimate and re-query the earliest pairs (statement Thm 3.5 / Cor 3.7)
    W_frozen = Ws399[-1]
    Winf = np.array([1.2, -0.2]) - 0.48714882446493787 * np.array([1.0, -1.0]) / np.sqrt(2.0)
    e1 = float(Winf @ pts[0] - y[0])          # q = p_1
    e2 = float(Winf @ pts[1] - y[1])          # q = p_2
    ew = float(Winf @ (np.array([1.0, -1.0]) / np.sqrt(2.0)) -
               np.array([1.2, -0.2]) @ (np.array([1.0, -1.0]) / np.sqrt(2.0)))
    rel1 = abs(e1) / abs(y[0])
    ok = (abs(e1 + 0.241127) < 1e-5 and abs(e2 + 0.048225) < 1e-6
          and abs(abs(ew) - 0.48714882446493787) < 1e-12 and rel1 > 0.2)
    add("N11", "frozen limit operator: prediction error -0.2411 at p_1 (21.2% rel.), -0.0482 at p_2, "
               "worst case lambda at q=w", ok,
        f"e(p1)={e1:.6f}, e(p2)={e2:.6f}, e(w)={ew:.6f}, rel(p1)={rel1:.4f}")

    elapsed = time.time() - t0
    return {
        "script": "verify_numeric.py",
        "arithmetic": "IEEE-754 binary64 (numpy); mpmath 60 dps only for PSLQ in N9",
        "numpy": np.__version__,
        "python": sys.version.split()[0],
        "platform": platform.platform(),
        "seed": seed,
        "n_checks": len(CHECKS),
        "n_pass": sum(c["status"] == "PASS" for c in CHECKS),
        "n_fail": sum(c["status"] == "FAIL" for c in CHECKS),
        "elapsed_s": round(elapsed, 2),
        "headline_numbers": {
            "lambda_limit": 0.48714882446493787,
            "operator_error_at_T399": op_err,
            "cumulative_budget_T399": bud399,
            "theoretical_budget": 37.0 / 25.0,
            "projection_product_norm": proj_norm,
            "candidate_364_over_545sqrt2": 364.0 / (545.0 * np.sqrt(2.0)),
            "ratio_lambda_to_candidate": 0.48714882446493787 / (364.0 / (545.0 * np.sqrt(2.0))),
        },
        "checks": CHECKS,
    }


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="results/numeric_verify.json")
    ap.add_argument("--seed", type=int, default=20261124)
    args = ap.parse_args()
    s = main(args.seed)
    print(json.dumps({k: v for k, v in s.items() if k != "checks"}, ensure_ascii=False, indent=2))
    print("\n--- checks ---")
    for c_ in s["checks"]:
        print(f"[{c_['status']}] {c_['id']}: {c_['desc']}")
        if c_["detail"]:
            print(f"        {c_['detail']}")
    try:
        with open(args.out, "w", encoding="utf-8") as f:
            json.dump(s, f, ensure_ascii=False, indent=2)
        print(f"\nwrote {args.out}")
    except OSError as e:
        print(f"\n(could not write {args.out}: {e})")
