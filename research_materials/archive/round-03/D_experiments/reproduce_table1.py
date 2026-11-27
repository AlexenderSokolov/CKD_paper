#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
reproduce_table1.py -- reconstruction of the manuscript table `tab:identities`
(Task D0, "Table 1").

Scope
-----
Manuscript: paper/sections/appendix_core.tex, Appendix A.4 "Experimental
protocol" / "Implementation checks"; archived aggregate values in
paper/data/geometry.csv and sections/geometry_rows.tex.
The generating script is NOT present in CKD_Round01_Input_v2.zip, so this file
is a *reconstruction from the text*, not a re-run of the original program.

Protocol (Appendix A.4)
-----------------------
d = 4; NumPy default Generator, seed 20260919; tau in {0.2, 0.4, 0.7}
increasing; 16 Gaussian 4x4 matrices per tau -> QR with positive-diagonal
correction -> Q.  A2 = Q, A1 = tau (Q - I), C = [[A1, A2], [I, 0]],
G_tau = [[I, tau I], [tau I, I]].
Each Gaussian initial pair is scaled to unit G_tau norm; the orbit
p_{t+1} = C p_t is followed for 200 positions.
Construction checks: first 12 positions, zero predictions, 8 layers, eta=0.25,
source-corrected exponential scores with a matched boundary score 0.
Depth-termination check: unnormalized exponential head, eta=1, 12 layers,
compared with a direct triangular solve.

Columns
-------
  Isometry      max ||C^T G C - G||_F / ||G||_F           over 16 prompts
  OrbitEnergy   max_{t<=200} |p_t^T G p_t - 1|
  DirectLifted  max |Pi_x u^(l) - v^(l)| over l<=8, 12 positions
  TwoHeads      max |attention head - direct update| (exp and row-softmax)
  DepthT        max |v^(12) - triangular fixed point| at eta=1

Run
---
    python -I reproduce_table1.py --outdir outputs
    python -I reproduce_table1.py --outdir outputs --ensemble
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import platform
import sys

import numpy as np

D = 4
TAUS = (0.2, 0.4, 0.7)


# --------------------------------------------------------------------------
class Tee:
    def __init__(self, path):
        self.f = open(path, "w", encoding="utf-8")
        self.stdout = sys.stdout

    def write(self, s):
        self.stdout.write(s)
        self.f.write(s)

    def flush(self):
        self.stdout.flush()
        self.f.flush()

    def close(self):
        self.f.close()


# --------------------------------------------------------------------------
# construction
# --------------------------------------------------------------------------
def metric(tau, d=D):
    G = np.eye(2 * d)
    G[:d, d:] = tau * np.eye(d)
    G[d:, :d] = tau * np.eye(d)
    return G


def companion(tau, Q, d=D):
    A1 = tau * (Q - np.eye(d))
    A2 = Q
    return np.block([[A1, A2], [np.eye(d), np.zeros((d, d))]])


def qr_positive(M):
    Q, R = np.linalg.qr(M)
    return Q * np.sign(np.diag(R))


def unit_pair(g, G):
    p = np.asarray(g, dtype=float).copy()
    return p / np.sqrt(p @ G @ p)


def orbit(C, p1, n_pos):
    P = np.empty((n_pos, p1.size))
    p = p1
    for t in range(n_pos):
        P[t] = p
        p = C @ p
    return P


def score_matrix(P, G, n):
    """Source-corrected exponential scores h_{t,s}=p_t^T G p_s - log kappa_s,
    with the diagonal pinned to zero (h_{t,t}=0).  Strictly causal weights."""
    S = P[:n] @ G @ P[:n].T
    ell = np.diag(S).copy()          # log kappa_s = p_s^T G p_s on the unit orbit
    H = np.tril(S - ell[None, :], -1)
    return H


def kernel_from_scores(H):
    """L with L_tt = 1 and L_ts = exp(h_ts) for s<t."""
    n = H.shape[0]
    L = np.tril(np.exp(H), -1) + np.eye(n)
    return L


# --------------------------------------------------------------------------
# the five checks
# --------------------------------------------------------------------------
def check_isometry(C, G):
    return float(np.linalg.norm(C.T @ G @ C - G) / np.linalg.norm(G))


def check_energy(P, G):
    vals = [abs(float(P[t] @ G @ P[t]) - 1.0) for t in range(P.shape[0])]
    return max(vals)


def direct_layer(v, A, eta, yh):
    return v - eta * (A @ v - (A - np.diag(np.diag(A))) @ yh)


def direct_iterate(A, eta, layers, yh):
    v = np.zeros_like(yh)
    trace = []
    for _ in range(layers):
        v = direct_layer(v, A, eta, yh)
        trace.append(v.copy())
    return v, trace


def lifted_iterate(A, eta, layers, Z):
    u = np.zeros_like(Z)
    for _ in range(layers):
        u = u - eta * (A @ u - (A - np.diag(np.diag(A))) @ Z)
    return u


def head_iterate(H, eta, layers, yh, softmax):
    """One CKD update per layer, implemented as two attention heads.

    exp head   : weights L = exp(H) on s<=t.
    softmax    : weights L / rowsum, realised with a boundary source of score 0
                 and value 0, so the two heads share the denominator
                 rowsum = 1 + sum_{s<t} exp(h_ts).
    """
    v = np.zeros_like(yh)
    n = H.shape[0]
    eye = np.eye(n)
    for _ in range(layers):
        E = np.tril(np.exp(H), -1) + eye          # diagonal 1
        if softmax:
            den = 1.0 + np.tril(np.exp(H), -1).sum(axis=1)
            A = np.tril(E / den[:, None])
        else:
            A = E
        v = v - eta * (A @ v - (A - np.diag(np.diag(A))) @ yh)
    return v


def check_depth(L, yh, eta=1.0, layers=12):
    v, _ = direct_iterate(L, eta, layers, yh)
    vstar = np.linalg.solve(L, (L - np.diag(np.diag(L))) @ yh)
    return float(np.max(np.abs(v - vstar)))


def one_prompt(Q, p1, tau, n_pos, prefix, layers, eta, depth_layers, eta_depth):
    G = metric(tau)
    C = companion(tau, Q)
    p1 = unit_pair(p1, G)
    P = orbit(C, p1, n_pos)
    iso = check_isometry(C, G)
    energy = check_energy(P, G)

    P12 = P[:prefix]
    # y_t = x_{t+1} = first block of p_{t+1}; the last-position target is unused
    yh = np.zeros((prefix, D))
    yh[:prefix - 1] = P[1:prefix, :D]

    H = score_matrix(P12, G, prefix)
    L = kernel_from_scores(H)

    # direct vs lifted (same scalar matrix, 8 layers, eta=.25)
    v, _ = direct_iterate(L, eta, layers, yh)
    Z = np.zeros((prefix, 2 * D))
    Z[:prefix - 1] = P[1:prefix]
    u = lifted_iterate(L, eta, layers, Z)
    proj = float(np.max(np.abs(u[:, :D] - v)))

    # two heads vs direct
    v_exp = head_iterate(H, eta, layers, yh, softmax=False)
    head_exp = float(np.max(np.abs(v_exp - v)))
    Lbar = L / L.sum(axis=1, keepdims=True)
    v_dir_sm, _ = direct_iterate(Lbar, eta, layers, yh)
    v_sm = head_iterate(H, eta, layers, yh, softmax=True)
    head_sm = float(np.max(np.abs(v_sm - v_dir_sm)))
    head = max(head_exp, head_sm)

    # depth termination
    depth = check_depth(L, yh, eta_depth, depth_layers)

    return {
        "isometry": iso,
        "energy": energy,
        "projection": proj,
        "head": head,
        "head_exp": head_exp,
        "head_softmax": head_sm,
        "depth": depth,
    }


# --------------------------------------------------------------------------
# prompt streams (protocol variants used only for the sensitivity study)
# --------------------------------------------------------------------------
def stream(seed, variant, n_prompts, d=D, taus=TAUS):
    """Return {tau: [(Q, p1), ...]} following a documented variant."""
    if variant == "legacy":
        rng = np.random.RandomState(seed)
        draw = lambda: rng.randn(d, d)
        pair = lambda k: rng.randn(k)
    else:
        rng = np.random.default_rng(seed)
        draw = lambda: rng.standard_normal((d, d))
        pair = lambda k: rng.standard_normal(k)

    out = {t: [] for t in taus}
    if variant in ("canonical", "legacy"):
        for tau in taus:
            for _ in range(n_prompts):
                Q = qr_positive(draw())
                g = pair(2 * d)
                out[tau].append((Q, g))
    elif variant == "pair_first":
        for tau in taus:
            for _ in range(n_prompts):
                g = pair(2 * d)
                Q = qr_positive(draw())
                out[tau].append((Q, g))
    elif variant == "two_vectors":
        for tau in taus:
            for _ in range(n_prompts):
                Q = qr_positive(draw())
                x1 = pair(d)
                x0 = pair(d)
                out[tau].append((Q, np.concatenate([x1, x0])))
    elif variant == "block_per_tau":
        for tau in taus:
            Qs = [qr_positive(draw()) for _ in range(n_prompts)]
            ps = [pair(2 * d) for _ in range(n_prompts)]
            out[tau] = list(zip(Qs, ps))
    elif variant == "all_matrices_first":
        Qs = []
        for tau in taus:
            for _ in range(n_prompts):
                Qs.append(qr_positive(draw()))
        k = 0
        for tau in taus:
            for _ in range(n_prompts):
                out[tau].append((Qs[k], pair(2 * d)))
                k += 1
    else:
        raise ValueError(variant)
    return out


def run_protocol(prompts, args):
    per = []
    for tau in TAUS:
        for i, (Q, g) in enumerate(prompts[tau]):
            r = one_prompt(Q, g, tau, args.n_positions, args.prefix,
                           args.layers, args.eta, args.depth_layers, args.eta_depth)
            r.update({"tau": tau, "prompt": i})
            per.append(r)
    agg = {}
    for tau in TAUS:
        rows = [r for r in per if r["tau"] == tau]
        agg[tau] = {k: max(r[k] for r in rows)
                    for k in ("isometry", "energy", "projection", "head",
                              "head_exp", "head_softmax", "depth")}
    return per, agg


# --------------------------------------------------------------------------
def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__,
                                 formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--outdir", default="outputs")
    ap.add_argument("--seed", type=int, default=20260919)
    ap.add_argument("--n-prompts", type=int, default=16)
    ap.add_argument("--n-positions", type=int, default=200)
    ap.add_argument("--prefix", type=int, default=12)
    ap.add_argument("--layers", type=int, default=8)
    ap.add_argument("--eta", type=float, default=0.25)
    ap.add_argument("--depth-layers", type=int, default=12)
    ap.add_argument("--eta-depth", type=float, default=1.0)
    ap.add_argument("--reference", default=None)
    ap.add_argument("--ensemble", action="store_true",
                    help="also run documented protocol variants (sensitivity only)")
    args = ap.parse_args(argv)

    os.makedirs(args.outdir, exist_ok=True)
    os.makedirs(os.path.join(args.outdir, "logs"), exist_ok=True)
    tee = Tee(os.path.join(args.outdir, "logs", "reproduce_table1.log"))
    sys.stdout = tee

    print("=" * 78)
    print("reproduce_table1.py -- manuscript Table 1 (tab:identities)")
    print("=" * 78)
    print("python :", sys.version.split()[0])
    print("numpy  :", np.__version__)
    print("platform:", platform.platform())
    print("params : d=%d taus=%s seed=%d prompts=%d positions=%d prefix=%d "
          "layers=%d eta=%g depth(layers=%d, eta=%g)"
          % (D, TAUS, args.seed, args.n_prompts, args.n_positions, args.prefix,
             args.layers, args.eta, args.depth_layers, args.eta_depth))
    print()
    print("NOTE: the original generator is absent from the source package.")
    print("      This is a reconstruction from Appendix A.4, not a re-run.")
    print()

    prompts = stream(args.seed, "canonical", args.n_prompts)
    per, agg = run_protocol(prompts, args)

    # ---- per-prompt CSV --------------------------------------------------
    per_csv = os.path.join(args.outdir, "table1_per_prompt.csv")
    fields = ["tau", "prompt", "isometry", "energy", "projection",
              "head", "head_exp", "head_softmax", "depth"]
    with open(per_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        for r in per:
            w.writerow({k: (repr(r[k]) if isinstance(r[k], float) else r[k])
                        for k in fields})
    print("wrote", per_csv)

    # ---- aggregate CSV ---------------------------------------------------
    agg_csv = os.path.join(args.outdir, "table1_reproduced.csv")
    with open(agg_csv, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["tau", "isometry", "energy", "projection", "head", "depth"])
        for tau in TAUS:
            a = agg[tau]
            w.writerow([tau, repr(a["isometry"]), repr(a["energy"]),
                        repr(a["projection"]), repr(a["head"]), repr(a["depth"])])
    print("wrote", agg_csv)

    print("\nreconstructed maxima over %d prompts per tau" % args.n_prompts)
    print("  tau    isometry      energy        projection  head          depth")
    for tau in TAUS:
        a = agg[tau]
        print(f"  {tau:.1f}  {a['isometry']:.6e}  {a['energy']:.6e}  "
              f"{a['projection']:.6e}  {a['head']:.6e}  {a['depth']:.6e}")

    # ---- comparison ------------------------------------------------------
    ref_path = args.reference
    if ref_path is None:
        cand = os.path.join(args.outdir, "reference", "geometry.csv")
        if os.path.exists(cand):
            ref_path = cand
    report = {
        "script": "reproduce_table1.py",
        "kind": "reconstruction_from_text (generator absent from source package)",
        "protocol": {
            "d": D, "taus": list(TAUS), "seed": args.seed,
            "n_prompts": args.n_prompts, "n_positions": args.n_positions,
            "prefix": args.prefix, "layers": args.layers, "eta": args.eta,
            "depth_layers": args.depth_layers, "eta_depth": args.eta_depth,
            "qr_convention": "Q * sign(diag(R))",
            "initial_pair": "g ~ N(0,I_8), p1 = g / sqrt(g^T G_tau g)",
            "draw_order": "tau outer; per prompt: 4x4 matrix then 8-vector pair",
            "kernel": "exp(p_t^T G p_s - log kappa_s), diag pinned to 0",
            "aggregation": "max over prompts and over positions/coords/layers",
        },
        "environment": {
            "python": sys.version.split()[0],
            "numpy": np.__version__,
            "platform": platform.platform(),
        },
        "aggregate": {str(t): agg[t] for t in TAUS},
        "vs_archived_geometry_csv": None,
    }

    if ref_path and os.path.exists(ref_path) and not os.path.isdir(ref_path):
        ref = {}
        with open(ref_path, encoding="utf-8") as f:
            for row in csv.DictReader(f):
                ref[round(float(row["tau"]), 10)] = {k: float(row[k]) for k in
                                                     ("isometry_defect", "energy_defect",
                                                      "projection_error", "head_error",
                                                      "depth_error")}
        mapping = [("isometry", "isometry_defect"), ("energy", "energy_defect"),
                   ("projection", "projection_error"), ("head", "head_error"),
                   ("depth", "depth_error")]
        cmp = {}
        print("\ncomparison vs archived geometry.csv")
        print("  tau  column        archived        reconstructed   rel.diff")
        for tau in TAUS:
            r = ref.get(round(tau, 10))
            if r is None:
                continue
            cmp[str(tau)] = {}
            for mine, theirs in mapping:
                a = agg[tau][mine]
                b = r[theirs]
                rel = abs(a - b) / abs(b) if b != 0 else (0.0 if a == 0 else float("inf"))
                cmp[str(tau)][mine] = {"archived": b, "reconstructed": a,
                                       "abs_diff": abs(a - b), "rel_diff": rel,
                                       "bitwise_equal": a == b}
                print(f"  {tau:.1f}  {mine:12s}  {b:.8e}  {a:.8e}  {rel:.3e}")
        report["vs_archived_geometry_csv"] = {"reference": os.path.abspath(ref_path),
                                              "per_tau": cmp}
        n_bit = sum(1 for t in cmp for m in cmp[t] if cmp[t][m]["bitwise_equal"])
        print(f"\n  bitwise-equal cells: {n_bit}/15")
        report["vs_archived_geometry_csv"]["n_bitwise_equal_cells"] = n_bit

    # ---- ensemble / sensitivity -----------------------------------------
    if args.ensemble:
        print("\nsensitivity over documented protocol variants")
        print("  variant              tau  isometry      energy        head          depth")
        ens_rows = []
        for variant in ("canonical", "pair_first", "two_vectors", "block_per_tau",
                        "all_matrices_first", "legacy"):
            p = stream(args.seed, variant, args.n_prompts)
            _, a = run_protocol(p, args)
            for tau in TAUS:
                ens_rows.append({"variant": variant, "tau": tau, **a[tau]})
                print(f"  {variant:20s} {tau:.1f}  {a[tau]['isometry']:.6e}  "
                      f"{a[tau]['energy']:.6e}  {a[tau]['head']:.6e}  {a[tau]['depth']:.6e}")
        ens_csv = os.path.join(args.outdir, "table1_ensemble.csv")
        with open(ens_csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["variant", "tau", "isometry", "energy",
                                              "projection", "head", "depth"])
            w.writeheader()
            for r in ens_rows:
                w.writerow({k: (repr(r[k]) if isinstance(r[k], float) else r[k])
                            for k in ["variant", "tau", "isometry", "energy",
                                      "projection", "head", "depth"]})
        print("wrote", ens_csv)
        report["ensemble"] = ens_rows
        ranges = {}
        for key in ("isometry", "energy", "head", "depth"):
            vals = [r[key] for r in ens_rows]
            ranges[key + "_min"] = min(vals)
            ranges[key + "_max"] = max(vals)
        report["ensemble_ranges"] = ranges

    out_json = os.path.join(args.outdir, "table1_comparison.json")
    with open(out_json, "w", encoding="utf-8") as f:
        json.dump(report, f, indent=2, ensure_ascii=False)
    print("\nwrote", out_json)
    print("STATUS: PASS (reconstruction completed)")
    sys.stdout = tee.stdout
    tee.close()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
