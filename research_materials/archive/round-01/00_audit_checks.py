#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 01 审计侧数值核对（D1 附属脚本）。

用途：复算 results/00_WORK_MAP.md §8 中的可复现性数字。
性质：**只做输入一致性核对，不证明任何 Task A/B/C 命题**。
只读输入包；不写回 paper/ tasks/ evidence/。

用法：
    python -I results/00_audit_checks.py <package_root>

<package_root> 为解压后的包目录（含 README_START_HERE.md、paper/、evidence/）。
输出：stdout 上的 JSON。

实现说明：400 步的精确有理数 Kaczmarz 会让分母按 5^(2t) 复合增长（不可行），
因此完整 400 步用 FP64；另用 Fraction 跑前 N_EXACT 步，验证递推在有理数域上
逐步一致（排除"浮点巧合"）。
"""
import csv
import hashlib
import json
import os
import sys
from fractions import Fraction as F

N_EXACT = 24
OUT = {}


def sha256(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def check_manifest(root):
    man = json.load(open(os.path.join(root, "input_manifest.sha256.json"), encoding="utf-8"))
    res = {"listed": len(man["sha256"]), "matched": 0, "mismatched": [], "missing": []}
    for rel, exp in man["sha256"].items():
        p = os.path.join(root, rel)
        if not os.path.isfile(p):
            res["missing"].append(rel)
        elif sha256(p) != exp:
            res["mismatched"].append(rel)
        else:
            res["matched"] += 1
    res["declared_source_zip_sha256"] = man.get("source_zip_sha256")
    res["note"] = "容器哈希与上传 zip 不同属正常（重新打包）；只认 18 个文件的内容哈希"
    OUT["manifest"] = res


def ar2_3cycle(n):
    x = [1.0, 2.0]
    for _ in range(n):
        x.append(-x[-1] - x[-2])
    return x


def ar2_3cycle_exact(n):
    x = [F(1), F(2)]
    for _ in range(n):
        x.append(-x[-1] - x[-2])
    return x


def ar2_decay(n):
    x = [0.3, 1.0]
    for _ in range(n):
        x.append(1.2 * x[-1] - 0.2 * x[-2])
    return x


def ar2_decay_exact(n):
    x = [F(3, 10), F(1)]
    for _ in range(n):
        x.append(F(6, 5) * x[-1] - F(1, 5) * x[-2])
    return x


def kacz_sq(x, T, mode="source", R=None, T0=1):
    """平方坐标下的 Kaczmarz。

    mode='source': v = W.p,     W += r p / |p|^2   （源归一化）
    mode='raw'   : v = W.p/|p|^2, W += r p          （未归一化）
    R 非空时先做 u = R p（度量控制），并在 u 上用 raw 规则。
    返回 (residuals, cumulative_budget, W)
    """
    W = [0.0, 0.0]
    res, budget = [], 0.0
    for t in range(T0, T + 1):
        p0, p1 = x[t], x[t - 1]
        y = x[t + 1]
        if R is not None:
            u0 = R[0][0] * p0 + R[0][1] * p1
            u1 = R[1][0] * p0 + R[1][1] * p1
            k = u0 * u0 + u1 * u1
            v = (W[0] * u0 + W[1] * u1) / k
            r = y - v
            W = [W[0] + r * u0, W[1] + r * u1]
        else:
            k = p0 * p0 + p1 * p1
            dot = W[0] * p0 + W[1] * p1
            v = dot if mode == "source" else dot / k
            r = y - v
            if mode == "source":
                W = [W[0] + r * p0 / k, W[1] + r * p1 / k]
            else:
                W = [W[0] + r * p0, W[1] + r * p1]
        res.append(r)
        budget += r * r / k
    return res, budget, W


def kacz_exact(x, T, mode="source"):
    W = [F(0), F(0)]
    res = []
    for t in range(1, T + 1):
        p0, p1 = x[t], x[t - 1]
        y = x[t + 1]
        k = p0 * p0 + p1 * p1
        dot = W[0] * p0 + W[1] * p1
        v = dot if mode == "source" else dot / k
        r = y - v
        if mode == "source":
            W = [W[0] + r * p0 / k, W[1] + r * p1 / k]
        else:
            W = [W[0] + r * p0, W[1] + r * p1]
        res.append(r)
    return res


def check_normalization_csv(root):
    rows = list(csv.DictReader(open(os.path.join(root, "paper/data/normalization.csv"), encoding="utf-8")))
    T = len(rows)
    x = ar2_3cycle(T + 5)
    out = {"rows": T, "t_range": [rows[0]["t"], rows[-1]["t"]], "note": "FP64 重建，逐行比对"}

    raw, _, _ = kacz_sq(x, T, "raw")
    src, _, _ = kacz_sq(x, T, "source")

    import numpy as np
    G = np.array([[1.0, 0.5], [0.5, 1.0]])
    w, V = np.linalg.eigh(G)
    Rm = V @ np.diag(np.sqrt(w)) @ V.T
    Rm = Rm.tolist()
    met, _, _ = kacz_sq(x, T, "raw", R=Rm)

    def maxdiff(col, seq):
        return max(abs(seq[i] - float(rows[i][col])) for i in range(T))

    out["max_abs_diff"] = {
        "raw_residual": maxdiff("raw_residual", raw),
        "source_residual": maxdiff("source_residual", src),
        "metric_residual": maxdiff("metric_residual", met),
    }
    out["raw_limit_tail"] = raw[-1]
    out["max_abs_raw_minus_9_7_tail"] = max(abs(v - 9 / 7) for v in raw[99:])
    out["max_abs_4r2_plus_10r3_minus_18"] = max(
        abs(4 * raw[3 * m + 1] + 10 * raw[3 * m + 2] - 18) for m in range((T - 3) // 3 + 1)
    )
    out["source_tail_max_abs_t_ge_100"] = max(abs(v) for v in src[99:])

    # 精确有理数校验（前 N_EXACT 步）：确认递推不是"浮点巧合"
    xe = ar2_3cycle_exact(N_EXACT + 5)
    re_raw = kacz_exact(xe, N_EXACT, "raw")
    re_src = kacz_exact(xe, N_EXACT, "source")
    out["exact_first_steps"] = {
        "n": N_EXACT,
        "raw_r1_r2_r3": [str(v) for v in re_raw[:3]],
        "max_abs_diff_vs_fp64": {
            "raw": max(abs(float(re_raw[i]) - raw[i]) for i in range(N_EXACT)),
            "source": max(abs(float(re_src[i]) - src[i]) for i in range(N_EXACT)),
        },
    }
    OUT["normalization_csv"] = out


def check_fig12(root):
    j = json.load(open(os.path.join(root, "evidence/fig12_residual_operator_summary.json"), encoding="utf-8"))
    T = j["config"]["T"]
    out = {"config": j["config"]}

    x = ar2_decay(T + 5)
    res, budget, W = kacz_sq(x, T, "source")
    Wstar = [1.2, -0.2]
    err = ((Wstar[0] - W[0]) ** 2 + (Wstar[1] - W[1]) ** 2) ** 0.5

    # 逐步 ||E_t||
    W2 = [0.0, 0.0]
    norms = []
    x2 = ar2_decay(T + 5)
    for t in range(1, T + 1):
        p0, p1 = x2[t], x2[t - 1]
        k = p0 * p0 + p1 * p1
        r = x2[t + 1] - (W2[0] * p0 + W2[1] * p1)
        W2 = [W2[0] + r * p0 / k, W2[1] + r * p1 / k]
        norms.append(((Wstar[0] - W2[0]) ** 2 + (Wstar[1] - W2[1]) ** 2) ** 0.5)

    dx = j["cases"]["degenerate_coverage"]
    out["degenerate_rebuild"] = {
        "final_cumulative_budget": budget,
        "json_final_cumulative_budget": dx["final_cumulative_budget"],
        "final_operator_error": err,
        "json_final_operator_error": dx["final_operator_error"],
        "final_residual": res[-1],
        "theoretical_budget": 1.48,
        "json_theoretical_budget": dx["theoretical_budget"],
        "x0": x[0], "x1": x[1], "x_T": x[T],
        "W_at_T": W,
    }
    cand = 364 / (545 * 2 ** 0.5)
    out["degenerate_operator_norm_2"] = {
        "min_over_t": min(norms), "argmin_t": norms.index(min(norms)) + 1, "value_at_T": norms[-1],
    }
    out["candidate_constant_364_over_545sqrt2"] = cand
    out["candidate_vs_observed_min"] = {
        "candidate": cand, "observed_min": min(norms), "gap": min(norms) - cand,
        "note": "只记录关系；既非证明也非否证（工作表 §8.4）",
    }

    # 精确前 N_EXACT 步 + 能量账本
    xe = ar2_decay_exact(N_EXACT + 3)
    W3 = [F(0), F(0)]
    led = []
    for t in range(1, N_EXACT + 1):
        p0, p1 = xe[t], xe[t - 1]
        k = p0 * p0 + p1 * p1
        r = xe[t + 1] - (W3[0] * p0 + W3[1] * p1)
        e_before = (F(6, 5) - W3[0]) ** 2 + (F(-1, 5) - W3[1]) ** 2
        W3 = [W3[0] + r * p0 / k, W3[1] + r * p1 / k]
        e_after = (F(6, 5) - W3[0]) ** 2 + (F(-1, 5) - W3[1]) ** 2
        led.append((e_before - e_after) - r * r / k)
    out["exact_energy_ledger_first_steps"] = {
        "n": N_EXACT, "max_abs_residual_of_identity": str(max(abs(v) for v in led)),
        "r1_r2": [str(v) for v in [xe[2] - (xe[2])]],  # placeholder replaced below
    }
    # 真实 r1,r2
    W4 = [F(0), F(0)]
    rr = []
    for t in range(1, 3):
        p0, p1 = xe[t], xe[t - 1]
        k = p0 * p0 + p1 * p1
        r = xe[t + 1] - (W4[0] * p0 + W4[1] * p1)
        W4 = [W4[0] + r * p0 / k, W4[1] + r * p1 / k]
        rr.append(r)
    out["exact_energy_ledger_first_steps"]["r1_r2"] = [str(v) for v in rr]

    # persistent：反推递推
    xp = [0.3, 1.0]
    for _ in range(T + 5):
        xp.append(xp[-1] - xp[-2])
    resp, bp, Wp = kacz_sq(xp, T, "source")
    px = j["cases"]["persistent_coverage"]
    out["persistent_guess"] = {
        "assumed_recurrence": "x_{t+1}=x_t-x_{t-1}",
        "assumed_init": "x_0=0.3, x_1=1",
        "final_cumulative_budget": bp,
        "json_final_cumulative_budget": px["final_cumulative_budget"],
        "final_W": Wp,
        "json_operator_estimate": px["final_operator_estimate"],
        "status": "guessed_recurrence_not_recorded_in_json",
    }
    OUT["fig12"] = out


def check_algebra():
    import numpy as np
    a = np.array([2.0, 1.0]); b = np.array([-3.0, 2.0]); c = np.array([1.0, -3.0])
    P = lambda p: np.eye(2) - np.outer(p, p) / (p @ p)
    G = np.array([[1, 0.5], [0.5, 1]])
    OUT["algebra"] = {
        "norm_P2P1_2": float(np.linalg.norm(P(b) @ P(a), 2)),
        "claimed_4_over_sqrt65": 4 / np.sqrt(65),
        "norm_P3P2P1_2": float(np.linalg.norm(P(c) @ P(b) @ P(a), 2)),
        "G_half_selfkernel_three_pairs": [float(np.array(p) @ G @ np.array(p)) for p in [(2, 1), (-3, 2), (1, -3)]],
    }


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    root = sys.argv[1]
    check_manifest(root)
    check_normalization_csv(root)
    check_fig12(root)
    check_algebra()
    print(json.dumps(OUT, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
