import os, json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from itertools import combinations

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
FIG = os.path.expanduser(os.environ.get("BPLUS_FIG", "~/research/bplus/figures"))
os.makedirs(FIG, exist_ok=True)
df = pd.read_csv(f"{RES}/runs.csv")

BATCH_M = ["iLISI", "batch_ASW"]
BIO_M = ["cLISI", "celltype_ASW", "ARI"]
ALL_M = BATCH_M + BIO_M

# pre-registered min-max normalisation across all runs
norm = df.copy()
for m in ALL_M:
    lo, hi = df[m].min(), df[m].max()
    norm[m] = (df[m] - lo) / (hi - lo) if hi > lo else 0.5
norm["batch_score"] = norm[BATCH_M].mean(axis=1)
norm["bio_score"] = norm[BIO_M].mean(axis=1)
norm["overall"] = 0.4 * norm["batch_score"] + 0.6 * norm["bio_score"]
norm.to_csv(f"{RES}/runs_normalised.csv", index=False)

# --- variance decomposition (method / seed / tier) ---
def ss_share(y, X):
    y = np.asarray(y, float); y = y - y.mean()
    tot = (y**2).sum()
    if tot == 0: return {k: 0.0 for k in X}
    out = {}
    for k, d in X.items():
        g = pd.Series(y).groupby(np.asarray(d)).transform("mean").to_numpy()
        out[k] = float((g**2).sum() / tot)
    return out

res_var = {}
for metric in ALL_M + ["overall"]:
    shares = ss_share(norm[metric], {
        "method": norm["method"], "seed": norm["seed"], "tier": norm["tier"]})
    # the design is fully crossed and balanced, so the three main-effect sums of
    # squares are orthogonal; whatever is left is interaction plus residual noise
    shares["residual"] = max(0.0, 1.0 - sum(shares.values()))
    res_var[metric] = shares
var_df = pd.DataFrame(res_var).T
var_df.to_csv(f"{RES}/variance_decomposition.csv")

# --- Kendall's W of method ranking across metrics ---
avg = norm.groupby("method")[ALL_M].mean()
ranks = avg.rank(ascending=False)          # 1 = best
k, n = ranks.shape[1], ranks.shape[0]
R = ranks.sum(axis=1)
S = ((R - R.mean())**2).sum()
W = 12 * S / (k**2 * (n**3 - n))
rng = np.random.default_rng(0)
boot = []
for _ in range(1000):
    cols = rng.choice(ALL_M, size=k, replace=True)
    rr = avg[cols].rank(ascending=False).sum(axis=1)
    boot.append(12 * ((rr - rr.mean())**2).sum() / (k**2 * (n**3 - n)))
ci = np.percentile(boot, [2.5, 97.5])
summary = {"kendall_W": float(W),
           # NOTE: this interval resamples METRICS; it measures sensitivity to metric
           # selection and is not a confidence interval over data. The run-level
           # bootstrap CI is produced by 07_kendall_audit.py.
           "metric_resample_interval95": [float(ci[0]), float(ci[1])],
           "method_means_overall": norm.groupby("method")["overall"].mean().to_dict(),
           "method_sd_overall": norm.groupby("method")["overall"].std().to_dict()}
json.dump(summary, open(f"{RES}/summary.json", "w"), indent=1)
ranks.to_csv(f"{RES}/method_ranks_by_metric.csv")

# --- Figure 2: metric profile per method ---
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8,
                     "axes.linewidth": 0.8, "xtick.major.width": 0.7, "ytick.major.width": 0.7})
order = norm.groupby("method")["overall"].mean().sort_values(ascending=False).index.tolist()
colors = {"unintegrated": "#8C8C8C", "combat": "#E08214", "harmony": "#7B3294",
          "scvi": "#2166AC", "scanvi": "#B2182B"}

fig, ax = plt.subplots(figsize=(6.6, 3.2))
x = np.arange(len(ALL_M)); w = 0.15
for i, meth in enumerate(order):
    sub = norm[norm["method"] == meth]
    mu = sub[ALL_M].mean(); sd = sub[ALL_M].std()
    ax.bar(x + (i - 2) * w, mu, w, yerr=sd, capsize=2, label=meth,
           color=colors[meth], edgecolor="white", linewidth=0.6, error_kw={"lw": 0.7})
ax.set_xticks(x); ax.set_xticklabels(ALL_M, rotation=0)
ax.set_ylabel("Normalised score (min-max)", fontsize=8)
ax.set_ylim(0, 1.15)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax.legend(frameon=False, fontsize=7, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.16))
fig.savefig(f"{FIG}/fig2_metric_profile.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig2_metric_profile.pdf", bbox_inches="tight", facecolor="white")

# --- Figure 3: overall score, individual runs ---
fig, ax = plt.subplots(figsize=(4.6, 3.0))
rng2 = np.random.default_rng(1)
for i, meth in enumerate(order):
    sub = norm[norm["method"] == meth]
    jitter = rng2.uniform(-0.12, 0.12, size=len(sub))
    ax.scatter(np.full(len(sub), i) + jitter, sub["overall"], s=14,
               color=colors[meth], alpha=0.75, edgecolor="white", linewidth=0.4, zorder=3)
    mu = sub["overall"].mean()
    ax.hlines(mu, i - 0.28, i + 0.28, color="black", lw=1.3, zorder=4)
ax.set_xticks(range(len(order))); ax.set_xticklabels(order, rotation=20, ha="right")
ax.set_ylabel("Overall score", fontsize=8)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
fig.savefig(f"{FIG}/fig3_overall.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig3_overall.pdf", bbox_inches="tight", facecolor="white")

# --- Figure 4: variance shares + rank agreement ---
fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.0), gridspec_kw={"wspace": 0.38})
ax = axes[0]
metrics_show = ALL_M + ["overall"]
bottom = np.zeros(len(metrics_show))
for fac, col in [("method", "#2166AC"), ("seed", "#E08214"), ("tier", "#7B3294")]:
    vals = var_df.loc[metrics_show, fac].to_numpy()
    ax.bar(range(len(metrics_show)), vals, 0.62, bottom=bottom, label=fac, color=col,
           edgecolor="white", linewidth=0.5)
    bottom += vals
ax.set_xticks(range(len(metrics_show))); ax.set_xticklabels(metrics_show, rotation=30, ha="right")
ax.set_ylabel("Share of variance", fontsize=8); ax.set_ylim(0, 1.0)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.legend(frameon=False, fontsize=7, loc="upper center", ncol=3, bbox_to_anchor=(0.5, 1.16))
ax.text(-0.16, 1.04, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

ax2 = axes[1]
im = ax2.imshow(ranks.T.to_numpy(), cmap="RdYlGn_r", aspect="auto", vmin=1, vmax=n)
ax2.set_xticks(range(len(ranks.index))); ax2.set_xticklabels(ranks.index, rotation=30, ha="right")
ax2.set_yticks(range(len(ALL_M))); ax2.set_yticklabels(ALL_M)
for i in range(len(ALL_M)):
    for j in range(len(ranks.index)):
        ax2.text(j, i, int(ranks.iloc[j, i]), ha="center", va="center", fontsize=7)
ax2.set_title(f"Kendall's W = {W:.2f}  (metric-resample interval {ci[0]:.2f}-{ci[1]:.2f})", fontsize=8)
ax2.text(-0.18, 1.04, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")
fig.savefig(f"{FIG}/fig4_variance_rank.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig4_variance_rank.pdf", bbox_inches="tight", facecolor="white")

print("runs:", len(df))
print("overall by method:\n", norm.groupby("method")["overall"].agg(["mean", "std"]).sort_values("mean", ascending=False).to_string())
print("\nvariance shares:\n", var_df.round(3).to_string())
print("\nKendall W = %.3f  metric-resample interval = [%.3f, %.3f]" % (W, ci[0], ci[1]))
print("ANALYZE_DONE")