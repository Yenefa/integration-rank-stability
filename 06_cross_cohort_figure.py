import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, numpy as np, json, os, pandas as pd
R = os.path.expanduser("~/research/bplus")
names = ["Tonsil\n(validation B)", "Brain\n(validation A)", "Bone marrow\n(458 genes)",
         "Blood\n(whole transcriptome)", "Kidney\n(stress)"]
short = ["Tonsil", "Brain", "Bone marrow", "Blood", "Kidney"]
res = [R + "/results_tonsil", R + "/results_brain", R + "/results", R + "/results_blood", R + "/results_kidney"]
inv, Ws = [], []
for p in res:
    ri = json.load(open(p + "/rank_inversion_audit.json"))
    ka = json.load(open(p + "/kendall_audit.json"))
    inv.append(ri.get("n_observable_inversions", ri.get("n_invertible_pairs")))
    Ws.append(ka.get("kendall_W_point", ka.get("kendall_W")))
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.8})
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0), gridspec_kw={"wspace": 0.36})
ax = axes[0]
ax.plot(inv, Ws, "-o", color="#2166AC", ms=5, lw=1.4, mfc="white", mew=1.2)
offsets = [(8, 8), (-8, 10), (8, -14), (8, -4), (-10, 8)]
align = ["left", "right", "left", "left", "right"]
for i, n in enumerate(names):
    ax.annotate(n.replace("\n", " "), (inv[i], Ws[i]), textcoords="offset points",
                xytext=offsets[i], fontsize=6.2, ha=align[i])
ax.set_xlabel("Invertible method pairs (of 10)", fontsize=8)
ax.set_ylabel("Kendall W across metrics", fontsize=8)
ax.set_ylim(0, 0.5); ax.set_xlim(2, 11)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax.text(-0.16, 1.04, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")
ax2 = axes[1]
colors = {"unintegrated": "#8C8C8C", "combat": "#E08214", "harmony": "#7B3294",
          "scvi": "#2166AC", "scanvi": "#B2182B"}
for i, p in enumerate(res):
    d = pd.read_csv(p + "/runs_normalised.csv")
    m = d.groupby("method")["overall"].mean()
    for meth in m.index:
        ax2.scatter(i, m[meth], s=28, color=colors[meth], edgecolor="white", linewidth=0.5,
                    zorder=3, label=meth if i == 0 else None)
ax2.set_xticks(range(len(names))); ax2.set_xticklabels(short, fontsize=7)
ax2.set_ylabel("Composite score", fontsize=8)
ax2.set_ylim(0, 1.0)
for s in ("top", "right"): ax2.spines[s].set_visible(False)
ax2.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax2.legend(frameon=False, fontsize=6.6, loc="lower left", ncol=2, handletextpad=0.3, columnspacing=0.8)
ax2.text(-0.16, 1.04, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")
fig.savefig(R + "/figures/fig6_cross_cohort.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(R + "/figures/fig6_cross_cohort.pdf", bbox_inches="tight", facecolor="white")
print("FIG6_DONE", inv, [round(w, 3) for w in Ws])