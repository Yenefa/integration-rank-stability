"""Cross-cohort synthesis figure (Figure 6):
  a) Invertible pairs vs. tie-corrected Kendall's W across cohorts
  b) Composite scores at w = 0.40 across cohorts
  c) First-place vs. full-ranking stability margins across all six cohorts
"""
import os, json
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "figures")

METHOD_LABELS = {
    "scanvi": "scANVI",
    "harmony": "Harmony",
    "scvi": "scVI",
    "unintegrated": "Unintegrated",
    "combat": "ComBat",
}
COLORS = {
    "unintegrated": "#7F7F7F",
    "combat": "#D97706",
    "harmony": "#7B3294",
    "scvi": "#1D6996",
    "scanvi": "#B2182B",
}

# Five distinct-tissue cohorts (from committed CSV/JSON results)
cohorts_5 = [
    ("Tonsil\n(val. B, D9)", "Tonsil*", os.path.join(ROOT, "figures_tonsil")),
    ("Brain\n(val. A)", "Brain", os.path.join(ROOT, "figures_brain")),
    ("Bone marrow\n(primary)", "Bone\nmarrow", os.path.join(ROOT, "figures")),
    ("Blood\n(whole-tx)", "Blood", os.path.join(ROOT, "figures_blood")),
    ("Kidney\n(stress)", "Kidney", os.path.join(ROOT, "figures_kidney")),
]

inv, Ws = [], []
for _, _, pdir in cohorts_5:
    ri = json.load(open(os.path.join(pdir, "rank_inversion_audit.json")))
    ka = json.load(open(os.path.join(pdir, "kendall_audit.json")))
    inv.append(ri["n_observable_inversions"])
    Ws.append(ka["kendall_W_point"])

# Stability margins across all six cohorts (verified in Table S3 / rank_inversion_audit.json)
margin_rows = [
    ("Tonsil (val. B, D9)", 0.3585, 0.3585, False),
    ("Bone marrow (primary)", 0.3332, 0.2038, False),
    ("Kidney (stress)", 0.2874, 0.0549, False),
    ("Bone marrow (donor)", 0.2644, 0.0187, False),
    ("Blood (whole-tx)", 0.0003, 0.0003, False),
    ("Brain (val. A)", None, 0.0255, True),
]

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.0,
    "axes.linewidth": 0.85,
    "xtick.major.width": 0.75,
    "ytick.major.width": 0.75,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig = plt.figure(figsize=(7.6, 5.6))
gs = fig.add_gridspec(2, 2, height_ratios=[1.05, 1.0], hspace=0.46, wspace=0.34)

# --- Panel a: Invertible pairs vs Kendall's W ---
ax = fig.add_subplot(gs[0, 0])
# Subtle OLS reference line (clearly illustrative, not a theorem)
slope, intercept = np.polyfit(inv, Ws, 1)
xline = np.linspace(2.6, 10.4, 50)
ax.plot(xline, slope * xline + intercept, "--", color="#B0C4DE", lw=1.1, zorder=1)

# Also plot Bone marrow donor-batch sensitivity cohort (9/10 invertible, W=0.144) as hollow diamond
ax.scatter([9], [0.144], s=42, marker="D", facecolor="white", edgecolor="#666666", linewidth=1.2, zorder=3)
ax.annotate("Bone marrow\n(donor batch)", (9, 0.144), textcoords="offset points", xytext=(-8, 8),
            ha="right", va="bottom", fontsize=6.5, color="#555555", style="italic")

ax.scatter(inv, Ws, s=52, facecolor="#1D6996", edgecolor="white", linewidth=0.9, zorder=4)

# Collision-free custom offsets for all 5 main cohorts
label_cfg = [
    ("Tonsil (val. B, D9)", (8, -12), "left", "top"),
    ("Brain (val. A)", (-14, 15), "left", "bottom"),
    ("Bone marrow\n(primary)", (14, 1), "left", "bottom"),
    ("Blood (whole-tx)", (8, 3), "left", "bottom"),
    ("Kidney (stress)", (-8, 2), "right", "center"),
]
for i, (txt, oxy, ha, va) in enumerate(label_cfg):
    ax.annotate(txt, (inv[i], Ws[i]), textcoords="offset points", xytext=oxy,
                ha=ha, va=va, fontsize=6.7, color="#111111")

ax.set_xlabel("Invertible method pairs (of 10)", fontsize=8.3)
ax.set_ylabel("Kendall's $W$ (tie-corrected)", fontsize=8.3)
ax.set_xlim(1.9, 10.9)
ax.set_ylim(0.0, 0.49)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax.text(-0.18, 1.07, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

# --- Panel b: Composite scores at w=0.40 across cohorts ---
ax2 = fig.add_subplot(gs[0, 1])
method_order = ["scanvi", "harmony", "scvi", "unintegrated", "combat"]
for i, (_, _, pdir) in enumerate(cohorts_5):
    d = pd.read_csv(os.path.join(pdir, "runs_normalised.csv"))
    m = d.groupby("method")["overall"].mean()
    # Small horizontal jitter only for near-tied values (e.g., Blood scANVI vs Harmony, Kidney Harmony vs Unintegrated)
    vals = [(meth, float(m[meth])) for meth in method_order]
    offsets_x = {meth: 0.0 for meth in method_order}
    for idx1 in range(len(vals)):
        for idx2 in range(idx1 + 1, len(vals)):
            if abs(vals[idx1][1] - vals[idx2][1]) < 0.03:
                offsets_x[vals[idx1][0]] = -0.10
                offsets_x[vals[idx2][0]] = 0.10
    for meth in method_order:
        ax2.scatter(
            i + offsets_x[meth], m[meth], s=38, color=COLORS[meth],
            edgecolor="white", linewidth=0.6, zorder=3,
            label=METHOD_LABELS[meth] if i == 0 else None,
        )

ax2.set_xticks(range(len(cohorts_5)))
ax2.set_xticklabels([c[1] for c in cohorts_5], fontsize=7.5)
ax2.set_ylabel("Composite score ($w = 0.40$)", fontsize=8.3)
ax2.set_ylim(0.0, 1.02)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax2.legend(frameon=False, fontsize=7.0, loc="upper center", bbox_to_anchor=(0.48, 1.24),
           ncol=3, handletextpad=0.3, columnspacing=0.8)
ax2.text(-0.18, 1.07, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")

# --- Panel c: First-place vs. full-ranking stability margins across all 6 cohorts ---
ax3 = fig.add_subplot(gs[1, :])
y_pos = np.arange(len(margin_rows))
bar_h = 0.34

fp_vals = [0.0 if r[1] is None else r[1] for r in margin_rows]
fr_vals = [r[2] for r in margin_rows]

bars1 = ax3.barh(y_pos - bar_h / 2, fp_vals, height=bar_h, color="#1D6996",
                 edgecolor="white", linewidth=0.5, label="First-place margin", zorder=3)
bars2 = ax3.barh(y_pos + bar_h / 2, fr_vals, height=bar_h, color="#D97706",
                 edgecolor="white", linewidth=0.5, label="Full-ranking margin", zorder=3)

for idx, (cname, fp, fr, is_fixed) in enumerate(margin_rows):
    if is_fixed:
        ax3.text(0.008, idx - bar_h / 2, "Undefined (winner fixed across all $w \\in [0, 1]$)",
                 va="center", ha="left", fontsize=7.2, style="italic", color="#1D6996")
    else:
        ax3.text(fp + 0.006, idx - bar_h / 2, f"{fp:.4f}", va="center", ha="left", fontsize=7.1, color="#111111")
    ax3.text(fr + 0.006, idx + bar_h / 2, f"{fr:.4f}", va="center", ha="left", fontsize=7.1, color="#111111")

ax3.set_yticks(y_pos)
ax3.set_yticklabels([r[0] for r in margin_rows], fontsize=7.8)
ax3.invert_yaxis()
ax3.set_xlabel("Stability margin from pre-registered weight $w_{pre} = 0.40$ ($|w^* - w_{pre}|$)", fontsize=8.3)
ax3.set_xlim(0.0, 0.44)
for s in ("top", "right"):
    ax3.spines[s].set_visible(False)
ax3.grid(axis="x", ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax3.legend(frameon=False, fontsize=7.8, loc="lower right")
ax3.text(-0.08, 1.08, "c", transform=ax3.transAxes, fontsize=11, fontweight="bold")

fig.savefig(os.path.join(OUT_DIR, "fig6_cross_cohort.png"), dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(os.path.join(OUT_DIR, "fig6_cross_cohort.pdf"), bbox_inches="tight", facecolor="white")
plt.close(fig)
print("FIG6_DONE", inv, [round(w, 3) for w in Ws])
