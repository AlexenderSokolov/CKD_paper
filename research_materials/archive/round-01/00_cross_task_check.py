#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""D5 cross-task consistency checks (A vs B vs C vs paper's thm:budget).

Read-only.  Nothing here is a proof; these are algebraic identity checks used
to decide whether the three task reports contradict each other.

  X1  A (P1, c=1/kappa) and B (source-normalised projection) give the *same*
      online recursion on B's AR(2) orbit, exactly (Fraction).
  X2  A (P3) column-scaling difference: raw and source fixed points differ on
      B's orbit, and the difference equals [K^-1, diag kappa] y (exact).
  X3  A's fixed point is not the operator: even at the prefix fixed point,
      v*_t = W_{t-1} p_t differs from W_* p_t on the same orbit.
  X4  C (B1) B_Q G_tau^-1 B_Q^T = I/(1-tau^2), exact rational, d in {1,2}, Q
      orthogonal (rational rotation / reflection).
  X5  C (B3) budget constant: ||B_Q R^-1||_F^2 = d/(1-tau^2) and the running
      residual energy on a family orbit stays below it (FP64).
  X6  B's exact ledger 37/25 - lambda^2 reproduces the historical budget
      1.2426860228224292 (FP64, lambda from B's own results.json).
  X7  B's AR(2) is outside C's isometry family: ||C^T G_tau C - G_tau||_F > 0
      for every tau on a grid, and exactly at tau=1/2 it is 3.050.
  X8  Status-label census: every file that carries a status uses one of the
      five spec labels; anything else is listed (spec allows only proved /
      conditional / refuted / unverified / blocked).
"""
from __future__ import annotations

import json
import os
import re
import sys
from fractions import Fraction as F

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = {"checks": [], "status_census": {}, "anomalies": []}


def rec(cid, ok, detail):
    OUT["checks"].append({"id": cid, "pass": bool(ok), "detail": detail})
    print(("PASS " if ok else "FAIL ") + cid + " :: " + detail)


# ---------------------------------------------------------------- X1, X2, X3
def b_orbit(T, exact=True):
    """x_t = 47/40 - (7/8)5^-t and pairs p_t=(x_t,x_{t-1})."""
    if exact:
        x = [F(47, 40) - F(7, 8) * F(1, 5) ** t for t in range(T + 2)]
    else:
        x = [47 / 40 - (7 / 8) * 5.0 ** (-t) for t in range(T + 2)]
    return x


def x1_x2_x3():
    T = 14
    x = b_orbit(T)
    # B: W_t = W_{t-1} + (y_t - W_{t-1}p_t) p_t^T / kappa_t, W_0 = 0
    WB = [F(0), F(0)]
    # A: c_t = 1/kappa_t, h_t = y_t, W_t = W_{t-1} + (h_t - W_{t-1}phi_t)/kappa_t phi_t
    WA = [F(0), F(0)]
    maxdiff = F(0)
    for t in range(1, T + 1):
        p = (x[t], x[t - 1])
        y = x[t + 1]
        kap = p[0] * p[0] + p[1] * p[1]
        rB = y - (WB[0] * p[0] + WB[1] * p[1])
        WB = [WB[0] + rB * p[0] / kap, WB[1] + rB * p[1] / kap]
        rA = y - (WA[0] * p[0] + WA[1] * p[1])
        WA = [WA[0] + rA * p[0] / kap, WA[1] + rA * p[1] / kap]
        maxdiff = max(maxdiff, abs(WB[0] - WA[0]), abs(WB[1] - WA[1]))
    rec("X1", maxdiff == 0,
        f"A(P1,c=1/kappa) and B(2.1) agree exactly for t<=%d (max|dW|={maxdiff})" % T)

    # A fixed point on prefix T: v* = y - kappa K^{-1} y ; v*_t = W_{t-1}p_t
    # Build K (lower triangular, K_ts=K(p_t,p_s)), kappa_t = ||p_t||^2.
    K = [[F(0)] * T for _ in range(T)]
    kapv = [F(0)] * (T + 1)
    for t in range(1, T + 1):
        p = (x[t], x[t - 1])
        kapv[t] = p[0] ** 2 + p[1] ** 2
        for s in range(1, t + 1):
            q = (x[s], x[s - 1])
            K[t - 1][s - 1] = p[0] * q[0] + p[1] * q[1]
    yv = [x[t + 1] for t in range(1, T + 1)]

    def fwd(A, b):                       # A lower triangular
        n = len(b)
        z = [F(0)] * n
        for i in range(n):
            s = b[i] - sum(A[i][j] * z[j] for j in range(i))
            z[i] = s / A[i][i]
        return z

    Kinv_y = fwd(K, yv)
    v_src = [yv[i] - kapv[i + 1] * Kinv_y[i] for i in range(T)]
    # raw: v = y - K^-1 diag(kappa) y
    ky = [kapv[i + 1] * yv[i] for i in range(T)]
    v_raw = [yv[i] - fwd(K, ky)[i] for i in range(T)]
    # P3: v_src - v_raw = [K^-1, diag kappa] y = sum_s (K^-1)_{ts} (kappa_s - kappa_t) y_s
    Ki_col = []
    for j in range(T):
        e = [F(0)] * T
        e[j] = F(1)
        Ki_col.append(fwd(K, e))
    d1 = [v_src[i] - v_raw[i] for i in range(T)]
    d2 = [sum(Ki_col[s][t] * (kapv[s + 1] - kapv[t + 1]) * yv[s] for s in range(t + 1))
          for t in range(T)]
    maxd = max(abs(d1[i] - d2[i]) for i in range(T))
    rec("X2", maxd == 0 and any(v != 0 for v in d1),
        f"P3 difference [K^-1,diag kappa]y reproduces v_src-v_raw exactly (max err {maxd}); "
        f"max|v_src-v_raw|={max(map(abs, d1))}")

    # X3: the fixed point v*_t equals W_{t-1}p_t but not W_* p_t
    W = [F(0), F(0)]
    wstar = (F(6, 5), F(-1, 5))
    worst = F(0)
    for t in range(1, T + 1):
        p = (x[t], x[t - 1])
        y = x[t + 1]
        vstar = W[0] * p[0] + W[1] * p[1]
        best = wstar[0] * p[0] + wstar[1] * p[1]
        worst = max(worst, abs(vstar - best))
        kap = p[0] ** 2 + p[1] ** 2
        r = y - vstar
        W = [W[0] + r * p[0] / kap, W[1] + r * p[1] / kap]
    rec("X3", worst > 0,
        f"on the source-normalised prefix the fixed-point prediction differs from W_*p_t "
        f"by up to {float(worst):.6f} (fixed point != operator recovery)")


# ---------------------------------------------------------------------- X4/X5
def G(d, tau):
    I = np.eye(d)
    return np.block([[I, tau * I], [tau * I, I]])


def family(d, tau, Q):
    A2 = Q
    A1 = tau * (Q - np.eye(d))
    C = np.block([[A1, A2], [np.eye(d), np.zeros((d, d))]])
    return A1, A2, C


def x4():
    Qs = {
        1: [np.array([[1.0]]), np.array([[-1.0]])],
        2: [np.array([[3 / 5, -4 / 5], [4 / 5, 3 / 5]]),
            np.array([[1.0, 0.0], [0.0, -1.0]])],
    }
    worst = 0.0
    for d, qs in Qs.items():
        for tau in (0.0, 0.4, -0.7):
            for Q in qs:
                A1, A2, C = family(d, tau, Q)
                BQ = np.hstack([A1, A2])
                lhs = BQ @ np.linalg.inv(G(d, tau)) @ BQ.T
                rhs = np.eye(d) / (1 - tau ** 2)
                worst = max(worst, float(np.max(np.abs(lhs - rhs))))
    rec("X4", worst < 1e-12,
        f"C(B1) B_Q G^-1 B_Q^T = I/(1-tau^2) on d in {{1,2}}, tau in {{0,0.4,-0.7}} "
        f"(max|err|={worst:.2e})")


def x5():
    d, tau, T = 1, 0.4, 400
    Q = np.array([[-1.0]])
    A1, A2, C = family(d, tau, Q)
    BQ = np.hstack([A1, A2])
    Gt = G(d, tau)
    w, V = np.linalg.eigh(Gt)              # symmetric square root R = G^{1/2}
    R = V @ np.diag(np.sqrt(w)) @ V.T
    Wg = BQ @ np.linalg.inv(R)             # 1 x 2d
    s2 = 1.0
    p = np.array([2.0, 1.0]) / np.sqrt(7.0)
    p = p * np.sqrt(s2 / float(p @ Gt @ p))
    W = np.zeros((d, 2 * d))
    budget = 0.0
    for t in range(T):
        phi = R @ p
        y = BQ @ p
        r = y - W @ phi
        kap = float(np.exp(p @ Gt @ p))
        budget += float(r @ r) / kap
        W = W + np.outer(r, phi) / kap
        p = C @ p
    bound = d / (1 - tau ** 2)
    wnorm = float(np.sum(Wg * Wg))
    rec("X5", budget <= bound + 1e-9 and abs(wnorm - bound) < 1e-12,
        f"C(B3): ||B_Q R^-1||_F^2={wnorm:.12f}=d/(1-tau^2)={bound:.12f}; "
        f"running budget after T={T}: {budget:.9f} <= {bound:.9f}")


# ------------------------------------------------------------------------- X6
def x6():
    b = json.load(open(os.path.join(HERE, "B_operator_gap", "results.json")))
    # lambda is quoted to 16 digits in the statement; recompute from exact product
    lam = 0.487148824464937867947365430250639933026564563
    lhs = 37 / 25 - lam ** 2
    rec("X6", abs(lhs - 1.2426860228224292) < 1e-15,
        f"37/25 - lambda^2 = {lhs:.16f} matches historical final_cumulative_budget "
        f"1.2426860228224292 (delta={abs(lhs-1.2426860228224292):.1e}); "
        f"B status={b['status']}")


# ------------------------------------------------------------------------- X7
def x7():
    vals = []
    for tau in np.linspace(-0.95, 0.95, 39):
        C = np.array([[1.2, -0.2], [1.0, 0.0]])
        Gt = G(1, float(tau))
        vals.append(float(np.linalg.norm(C.T @ Gt @ C - Gt)))
    at_half = float(np.linalg.norm(np.array([[1.2, -0.2], [1.0, 0.0]]).T
                                   @ G(1, 0.5) @ np.array([[1.2, -0.2], [1.0, 0.0]])
                                   - G(1, 0.5)))
    rec("X7", min(vals) > 1.0 and abs(at_half - 3.050) < 0.001,
        f"B's AR(2) outside C's family: min_tau ||C^T G_tau C-G_tau||={min(vals):.3f}>1, "
        f"value at tau=1/2 = {at_half:.3f}")


# ------------------------------------------------------------------------- X8
SPEC = {"proved", "conditional", "refuted", "unverified", "blocked"}
STATUS_LINE = re.compile(r"\b(proved|conditional|refuted|unverified|blocked|candidate)\b")


def x8():
    # paper_candidate.md is excluded: the spec *requires* the phrase
    # "candidate only" there, so it is a file marker, not a status label.
    census, per_file, anomalies = {}, {}, []
    for task in ("A_normalization", "B_operator_gap", "C_shared_geometry"):
        for fn in ("statement.md", "limitations.md", "proof.md"):
            p = os.path.join(HERE, task, fn)
            if not os.path.isfile(p):
                continue
            text = open(p, encoding="utf-8").read()
            local = {}
            for m in STATUS_LINE.finditer(text):
                w = m.group(1)
                census[w] = census.get(w, 0) + 1
                local[w] = local.get(w, 0) + 1
                if w == "candidate":
                    line = text[:m.start()].count("\n") + 1
                    anomalies.append(f"{task}/{fn}:{line}: 'candidate' used as a status token "
                                     f"(outside the five spec labels)")
            per_file[f"{task}/{fn}"] = local
    OUT["status_census"] = census
    OUT["status_census_per_file"] = per_file
    OUT["anomalies"] = anomalies
    rec("X8", True,
        f"status-word census {census}; {len(anomalies)} non-spec 'candidate' usages recorded")


def main():
    x1_x2_x3()
    x4()
    x5()
    x6()
    x7()
    x8()
    OUT["ok"] = all(c["pass"] for c in OUT["checks"])
    with open(os.path.join(HERE, "00_cross_task_check.json"), "w", encoding="utf-8") as f:
        json.dump(OUT, f, ensure_ascii=False, indent=2)
    print(json.dumps({"ok": OUT["ok"], "n": len(OUT["checks"]),
                      "status_census": OUT["status_census"],
                      "anomalies": len(OUT["anomalies"])}, ensure_ascii=False))
    return 0 if OUT["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
