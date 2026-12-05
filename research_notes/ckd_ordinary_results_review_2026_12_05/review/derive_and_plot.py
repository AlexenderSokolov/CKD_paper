"""Descriptive analysis of archived endpoints; no fitting or model inference."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties, fontManager

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
MATERIAL = ROOT / "extracted/research_materials/ckd_ordinary_local_20261205"
REPORTS = ROOT.parents[1] / "reports"
REPORTS.mkdir(exist_ok=True)
data = dict(np.load(MATERIAL / "endpoints.npz", allow_pickle=False))

def decompose(f):
    h = (f[..., 1, 0, :] - f[..., 0, 0, :] + f[..., 1, 1, :] - f[..., 0, 1, :]) / 2
    p = (f[..., 0, 1, :] - f[..., 0, 0, :] + f[..., 1, 1, :] - f[..., 1, 0, :]) / 2
    i = f[..., 1, 1, :] - f[..., 1, 0, :] - f[..., 0, 1, :] + f[..., 0, 0, :]
    return f.mean(axis=(-3, -2)), np.stack((h, p, i), axis=-2)

def energy(x):
    return float(np.square(x).sum())

weights = np.array([1., 1., .25])
result = {"scope": "post-hoc descriptive decomposition of the same frozen endpoints; no new confirmation test", "models": {}}
obs = data["observed"]
z_current, z_lag = obs[..., 1:, :], obs[..., :-1, :]
slot_energy = np.sum(z_current*z_current + z_lag*z_lag + .8*z_current*z_lag, axis=-1)
result["strict_history_energy_max_abs_from_one"] = float(np.max(np.abs(slot_energy[..., :-1]-1)))
result["legal_last_energy_max_abs_from_one"] = float(np.max(np.abs(slot_energy[:, :, np.arange(2), np.arange(2), -1]-1)))
for mi, model in enumerate(("raw", "pair")):
    n, c = data["N"][mi], data["fit"][mi]
    mn, xn = decompose(n)
    mc, xc = decompose(c)
    _, xl = decompose(np.broadcast_to(data["linear"], n.shape))
    en = np.array([energy(xn[..., j, :]) for j in range(3)]) * weights
    ee = np.array([energy(xc[..., j, :] - xn[..., j, :]) for j in range(3)]) * weights
    mean_error = 4 * energy(mc - mn)
    centered_n = n - mn[..., None, None, :]
    centered_c = c - mc[..., None, None, :]
    assert np.isclose(en.sum(), energy(centered_n), rtol=1e-12)
    assert np.isclose(ee.sum(), energy(centered_c - centered_n), rtol=1e-12)
    assert np.isclose(mean_error + ee.sum(), energy(c - n), rtol=1e-12)
    dh, dp = xn[..., 0, :] - xl[..., 0, :], xn[..., 1, :] - xl[..., 1, :]
    stats = dict(network_centered_shares=(en/en.sum()).tolist(),
                 centered_error_shares=(ee/ee.sum()).tolist(),
                 total_error_shares_mean_H_P_I=(np.r_[mean_error, ee]/(mean_error+ee.sum())).tolist(),
                 linear_deviation_H_P_cosine=float(np.sum(dh*dp)/np.sqrt(energy(dh)*energy(dp))),
                 linear_deviation_H_plus_P_energy_ratio=energy(dh+dp)/(energy(dh)+energy(dp)),
                 scale_only_floor={})
    for j, effect in enumerate(("H_bar", "P_bar", "I")):
        xx, yy = xc[..., j, :], xn[..., j, :]
        cosine = float(np.sum(xx*yy)/np.sqrt(energy(xx)*energy(yy)))
        gain = float(np.sqrt(energy(xx)/energy(yy)))
        alpha = float(np.sum(xx*yy)/energy(xx))
        floor = float(np.sqrt(energy(alpha*xx-yy)/energy(yy)))
        assert np.isclose(floor, np.sqrt(max(0, 1-cosine*cosine)), atol=1e-12)
        stats["scale_only_floor"][effect] = dict(cosine=cosine, gain=gain,
            original_R=float(np.sqrt(energy(xx-yy)/energy(yy))),
            optimal_scalar_for_descriptive_bound_only=alpha, minimum_R=floor)
    result["models"][model] = stats

(HERE / "additional_analysis.json").write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n")

font_path = "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc"
fontManager.addfont(font_path)
plt.rcParams.update({"font.family": FontProperties(fname=font_path).get_name(),
                    "axes.unicode_minus": False, "font.size": 11,
                    "axes.spines.top": False, "axes.spines.right": False})
summary = pd.read_csv(MATERIAL / "summary.csv")
fig, axes = plt.subplots(1, 2, figsize=(13.8, 6.6), gridspec_kw={"width_ratios": [1.15, 1]})
fig.subplots_adjust(left=.085, right=.965, top=.76, bottom=.27, wspace=.43)
fig.text(.06, .93, "CKD 抓住了部分历史响应，精确对应仍有差距", fontsize=21, weight="bold", color="#17334b")
fig.text(.06, .865, "普通 raw Transformer · 5 个冻结训练种子 · 32 个新系统 · 四步 CKD 沿用旧参数", fontsize=12, color="#526372")

ax = axes[0]
effects = ("H_bar", "P_bar", "I")
nice_effects = ("换历史", "换当前输入", "两者交互")
for offset, estimator, label, color, marker in [
    (-.14, "base", "原始 CKD", "#9ca3aa", "s"),
    (0, "fit", "旧参数 CKD", "#147a73", "o"),
    (.14, "linear", "已知真实系统的参照", "#b26d34", "D")]:
    for j, effect in enumerate(effects):
        row = summary[(summary.model=="raw") & (summary.effect==effect) & (summary.estimator==estimator)].iloc[0]
        r, lo, hi = row.R, row.R_lo, row.R_hi
        ax.errorbar(r, j+offset, xerr=np.maximum(0., [[r-lo], [hi-r]]), fmt=marker, color=color,
                    ms=6, capsize=3, label=label if j==0 else None)
        if estimator=="fit":
            ax.annotate(f"{r:.3f}", (r, j+offset), xytext=(3, -16), textcoords="offset points", fontsize=10, color=color)
ax.set_title("相对响应误差：越小越好", loc="left", fontsize=13, pad=17, weight="bold")
ax.set_yticks(range(3), nice_effects)
ax.set_ylim(2.45, -.55)
ax.set_xlim(0, 2.7)
ax.set_xticks([0, .5, 1, 1.5, 2, 2.5])
ax.set_xlabel("误差 / 网络实测响应大小")
ax.axvline(1, color="#ccd1d6", linestyle="--", lw=.8, zorder=0)
ax.grid(axis="x", alpha=.18)
ax.legend(loc="upper left", bbox_to_anchor=(-.09, -.23), ncol=3, frameon=False, fontsize=9.5, columnspacing=1.2, handletextpad=.5)

ax = axes[1]
r = result["models"]["raw"]
vals = np.array([r["network_centered_shares"], r["centered_error_shares"]])*100
colors = ["#2c668c", "#71b2ab", "#d69a4a"]
left = np.zeros(2)
for j, (name, color) in enumerate(zip(("历史", "当前输入", "交互"), colors)):
    ax.barh([0, 1], vals[:,j], left=left, height=.36, color=color, label=name)
    for k in range(2):
        if vals[k,j] > 8:
            ax.text(left[k]+vals[k,j]/2, k, f"{vals[k,j]:.1f}%", ha="center", va="center", color="white", fontsize=11, weight="bold")
    left += vals[:,j]
ax.annotate("交互 0.85%", xy=(99.57,0), xytext=(77,-.45),
            arrowprops=dict(arrowstyle="-", color="#8c6a3c", lw=.8), ha="center", fontsize=10, color="#8c6a3c")
ax.set_yticks([0,1], ["网络输出\n的变化", "CKD 对变化\n的预测误差"])
ax.set_ylim(1.7, -.7)
ax.set_xlim(0, 100)
ax.set_xticks([0, 25, 50, 75, 100], ["0%", "25%", "50%", "75%", "100%"])
ax.set_xlabel("四格去均值后的平方量占比")
ax.set_title("交互相对误差大，主效应仍占误差大头", loc="left", fontsize=13, pad=17, weight="bold")
ax.legend(loc="upper left", bbox_to_anchor=(-.05, -.23), ncol=3, frameon=False, fontsize=10)
ax.text(0, 1.54, "历史 + 当前输入：占变化预测误差的 85.6%", fontsize=10.5, color="#294d64")

fig.text(.06, .035, "左图：预定确认指标，误差棒为按系统与训练种子重抽的 95% 区间。\n右图：本次对已有端点的补充分解，交互平方项权重为 1/4；比例仅描述这组四格输入。", fontsize=10, color="#5b6772", linespacing=1.7)
target = REPORTS / "CKD_Ordinary_Results_Analysis_2026-12-05.png"
fig.savefig(target, dpi=180, facecolor="white")
fig.savefig(target.with_suffix(".pdf"), facecolor="white")
plt.close(fig)
print(json.dumps(result, ensure_ascii=False, indent=2))
print(str(target))
