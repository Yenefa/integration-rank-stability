import os, json, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
FIG = os.path.expanduser(os.environ.get("BPLUS_FIG", "~/research/bplus/figures"))
os.makedirs(FIG, exist_ok=True)
df = pd.read_csv(f"{RES}/runs.csv")

BATCH_M = ["iLISI", "batch_ASW"]
BIO_M = ["cLISI", "celltype_ASW", "ARI"]
ALL_M = BATCH_M + BIO_M

METHOD_LABELS = {
    "scanvi": "scANVI",
    "harmony": "Harmony",
    "scvi": "scVI",
    "unintegrated": "Unintegrated",
    "combat": "ComBat",
}
METRIC_LABELS = {
    "iLISI": "iLISI",
    "batch_ASW": "Batch ASW",
    "cLISI": "cLISI",
    "celltype_ASW": "Cell-type ASW",
    "ARI": "ARI",
    "overall": "Composite",
}
COLORS = {
    "unintegrated": "#7F7F7F",
    "combat": "#D97706",
    "harmony": "#7B3294",
    "scvi": "#1D6996",
    "scanvi": "#B2182B",
}

# Pre-registered min-max normalization across all runs
norm = df.copy()
for m in ALL_M:
    lo, hi = df[m].min(), df[m].max()
    norm[m] = (df[m] - lo) / (hi - lo) if hi > lo else 0.5
norm["batch_score"] = norm[BATCH_M].mean(axis=1)
norm["bio_score"] = norm[BIO_M].mean(axis=1)
norm["overall"] = 0.4 * norm["batch_score"] + 0.6 * norm["bio_score"]
norm.to_csv(f"{RES}/runs_normalised.csv", index=False)

# --- Variance decomposition (method / seed / tier / residual) ---
def ss_share(y, X):
    y = np.asarray(y, float)
    y = y - y.mean()
    tot = (y ** 2).sum()
    if tot == 0:
        return {k: 0.0 for k in X}
    out = {}
    for k, d in X.items():
        g = pd.Series(y).groupby(np.asarray(d)).transform("mean").to_numpy()
        out[k] = float((g ** 2).sum() / tot)
    return out

res_var = {}
for metric in ALL_M + ["overall"]:
    shares = ss_share(norm[metric], {
        "method": norm["method"], "seed": norm["seed"], "tier": norm["tier"]})
    shares["residual"] = max(0.0, 1.0 - sum(shares.values()))
    res_var[metric] = shares
var_df = pd.DataFrame(res_var).T
var_df.to_csv(f"{RES}/variance_decomposition.csv")

# --- Tie-corrected Kendall's W ---
def kendall_w_tie_corrected(rank_matrix: np.ndarray) -> float:
    n_m, k_m = rank_matrix.shape
    R = rank_matrix.sum(axis=1)
    S = ((R - R.mean()) ** 2).sum()
    tie_term = 0.0
    for j in range(k_m):
        _, counts = np.unique(rank_matrix[:, j], return_counts=True)
        tie_term += sum(c ** 3 - c for c in counts if c > 1)
    denom = k_m ** 2 * (n_m ** 3 - n_m) - k_m * tie_term
    return float(12 * S / denom) if denom > 0 else float("nan")

def w_from_means(means_df: pd.DataFrame) -> float:
    rk = means_df.rank(ascending=False, method="average")
    return kendall_w_tie_corrected(rk.to_numpy())

raw_avg = df.groupby("method")[ALL_M].mean()
avg = norm.groupby("method")[ALL_M].mean()
ranks = raw_avg.rank(ascending=False, method="average")  # 1 = best
k, n = ranks.shape[1], ranks.shape[0]
W = w_from_means(raw_avg)

rng = np.random.default_rng(0)
boot_metric = []
for _ in range(2000):
    cols = rng.choice(ALL_M, size=k, replace=True)
    boot_metric.append(w_from_means(raw_avg[cols]))
ci_metric = np.percentile(boot_metric, [2.5, 97.5])

seeds = sorted(df["seed"].unique())
by_seed = {s: df[df["seed"] == s].groupby("method")[ALL_M].mean() for s in seeds}
boot_seed = []
for _ in range(2000):
    pick = rng.choice(seeds, size=len(seeds), replace=True)
    sub_m = sum(by_seed[s] for s in pick) / len(seeds)
    boot_seed.append(w_from_means(sub_m))
ci_seed = np.percentile(boot_seed, [2.5, 97.5])

summary = {
    "kendall_W": float(W),
    "metric_resample_interval95": [float(ci_metric[0]), float(ci_metric[1])],
    "seed_bootstrap_interval95": [float(ci_seed[0]), float(ci_seed[1])],
    "method_means_overall": norm.groupby("method")["overall"].mean().to_dict(),
    "method_sd_overall": norm.groupby("method")["overall"].std().to_dict(),
}
json.dump(summary, open(f"{RES}/summary.json", "w"), indent=1)
ranks.to_csv(f"{RES}/method_ranks_by_metric.csv")

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.linewidth": 0.85,
    "xtick.major.width": 0.75,
    "ytick.major.width": 0.75,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

order = norm.groupby("method")["overall"].mean().sort_values(ascending=False).index.tolist()

# --- Figure 2: Metric profile per method ---
fig, ax = plt.subplots(figsize=(6.8, 3.3))
x = np.arange(len(ALL_M))
bar_w = 0.155
for i, meth in enumerate(order):
    sub = norm[norm["method"] == meth]
    mu = sub[ALL_M].mean()
    sd = sub[ALL_M].std()
    ax.bar(
        x + (i - 2) * bar_w, mu, bar_w, yerr=sd, capsize=2.2,
        label=METHOD_LABELS[meth], color=COLORS[meth],
        edgecolor="white", linewidth=0.6, error_kw={"lw": 0.8, "ecolor": "#222222"}, zorder=3,
    )
ax.axvline(1.5, ls="--", lw=0.8, color="#BBBBBB", zorder=1)
ax.text(0.5, 1.07, "Batch removal (0.4)", ha="center", va="bottom", fontsize=7.5, color="#555555", style="italic")
ax.text(3.0, 1.07, "Biological conservation (0.6)", ha="center", va="bottom", fontsize=7.5, color="#555555", style="italic")
ax.set_xticks(x)
ax.set_xticklabels([METRIC_LABELS[m] for m in ALL_M], fontsize=8.5)
ax.set_ylabel("Normalized score (min–max)", fontsize=8.5)
ax.set_ylim(0, 1.16)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax.legend(frameon=False, fontsize=7.8, ncol=5, loc="upper center", bbox_to_anchor=(0.5, 1.15), columnspacing=1.2)
fig.savefig(f"{FIG}/fig2_metric_profile.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig2_metric_profile.pdf", bbox_inches="tight", facecolor="white")
plt.close(fig)

# --- Figure 3: Composite score across individual runs ---
fig, ax = plt.subplots(figsize=(4.9, 3.2))
rng2 = np.random.default_rng(1)
tier_markers = {"t50": ("o", "50% tier"), "t100": ("D", "100% tier")}
for t_idx, (tier_val, (mk, t_lbl)) in enumerate(tier_markers.items()):
    ax.scatter([], [], s=24, marker=mk, color="#444444", edgecolor="white", linewidth=0.5, label=t_lbl)
for i, meth in enumerate(order):
    sub = norm[norm["method"] == meth]
    for tier_val, (mk, _) in tier_markers.items():
        st = sub[sub["tier"] == tier_val]
        offset = -0.07 if tier_val == "t50" else 0.07
        jitter = rng2.uniform(-0.045, 0.045, size=len(st))
        ax.scatter(
            np.full(len(st), i) + offset + jitter, st["overall"],
            s=26, marker=mk, color=COLORS[meth], alpha=0.85,
            edgecolor="white", linewidth=0.5, zorder=3,
        )
    mu = sub["overall"].mean()
    ax.hlines(mu, i - 0.28, i + 0.28, color="#111111", lw=1.5, zorder=4)
ax.set_xticks(range(len(order)))
ax.set_xticklabels([METHOD_LABELS[m] for m in order], rotation=18, ha="right", fontsize=8.5)
ax.set_ylabel("Composite score ($w = 0.40$)", fontsize=8.5)
ax.set_ylim(0, max(1.0, norm["overall"].max() + 0.08))
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax.legend(frameon=False, fontsize=7.5, loc="upper right", handletextpad=0.3)
fig.savefig(f"{FIG}/fig3_overall.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig3_overall.pdf", bbox_inches="tight", facecolor="white")
plt.close(fig)

# --- Figure 4: Variance decomposition + rank agreement ---
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.3), gridspec_kw={"wspace": 0.42, "width_ratios": [1.05, 1.0]})
ax = axes[0]
metrics_show = ALL_M + ["overall"]
bottom = np.zeros(len(metrics_show))
factor_specs = [
    ("method", "Method", "#1D6996"),
    ("tier", "Cohort size", "#7B3294"),
    ("seed", "Seed", "#D97706"),
    ("residual", "Residual", "#D8D8D8"),
]
for fac, lbl, col in factor_specs:
    vals = var_df.loc[metrics_show, fac].to_numpy()
    ax.bar(
        range(len(metrics_show)), vals, 0.62, bottom=bottom, label=lbl,
        color=col, edgecolor="white", linewidth=0.5, zorder=3,
    )
    bottom += vals
ax.set_xticks(range(len(metrics_show)))
ax.set_xticklabels([METRIC_LABELS[m] for m in metrics_show], rotation=28, ha="right", fontsize=8)
ax.set_ylabel("Share of total variance", fontsize=8.5)
ax.set_ylim(0, 1.02)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax.legend(frameon=False, fontsize=7.2, loc="upper center", ncol=2, bbox_to_anchor=(0.5, 1.24), columnspacing=1.0, handletextpad=0.4)
ax.text(-0.18, 1.12, "a", transform=ax.transAxes, fontsize=11, fontweight="bold", va="top")

ax2 = axes[1]
method_order_hm = ["combat", "harmony", "scanvi", "scvi", "unintegrated"]
ranks_ordered = ranks.loc[method_order_hm, ALL_M]
im = ax2.imshow(ranks_ordered.T.to_numpy(), cmap="RdYlGn_r", aspect="auto", vmin=1, vmax=n)
ax2.set_xticks(range(len(method_order_hm)))
ax2.set_xticklabels([METHOD_LABELS[m] for m in method_order_hm], rotation=28, ha="right", fontsize=8)
ax2.set_yticks(range(len(ALL_M)))
ax2.set_yticklabels([METRIC_LABELS[m] for m in ALL_M], fontsize=8)
for i in range(len(ALL_M)):
    for j in range(len(method_order_hm)):
        val = ranks_ordered.iloc[j, i]
        txt = f"{int(val)}" if abs(val - round(val)) < 1e-6 else f"{val:.1f}"
        txt_col = "white" if (val <= 1.2 or val >= 4.8) else "#111111"
        ax2.text(j, i, txt, ha="center", va="center", fontsize=8, fontweight="bold", color=txt_col)
ax2.set_title(
    f"Kendall's $W$ = {W:.3f}\n(paired seed interval {ci_seed[0]:.3f}–{ci_seed[1]:.3f})",
    fontsize=7.8, pad=8,
)
ax2.text(-0.28, 1.12, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold", va="top")

fig.savefig(f"{FIG}/fig4_variance_rank.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig4_variance_rank.pdf", bbox_inches="tight", facecolor="white")
plt.close(fig)

print("runs:", len(df))
print("Kendall W = %.4f | seed interval = [%.3f, %.3f] | metric interval = [%.3f, %.3f]" % (
    W, ci_seed[0], ci_seed[1], ci_metric[0], ci_metric[1]))
print("ANALYZE_DONE")
