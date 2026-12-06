"""Generate Figure 7: Task-driven audit & task-optimum reachability (deviation D10).

Stacked 2-row publication layout (zero label collisions):
  Panel a: T2 transductive cell annotation (author fine-grained labels, macro F1) across
           all five methods in Bone marrow, Tonsil*, Blood, and Brain — highlighting
           the w = 0.40 composite champion vs. unreachable task-optimal methods.
  Panel b: Exact reachable weight windows in w in [0, 1] from the upper envelope across
           all nine cohort-task combinations, showing empty windows and exact unreachable gaps.
"""
import os, re
import numpy as np
import pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "figures")
os.makedirs(OUT_DIR, exist_ok=True)

tr = pd.read_csv(os.path.join(ROOT, "task_audit", "task_readouts.csv"))
tw = pd.read_csv(os.path.join(ROOT, "task_audit", "task_weight_audit.csv"))

METHOD_ORDER = ["scanvi", "harmony", "scvi", "unintegrated", "combat"]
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

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.2,
    "axes.linewidth": 0.85,
    "xtick.major.width": 0.75,
    "ytick.major.width": 0.75,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

fig = plt.figure(figsize=(7.6, 6.2))
gs = fig.add_gridspec(2, 1, height_ratios=[1.0, 1.25], hspace=0.42)

# =========================================================================
# Panel a: T2 author-resolution annotation macro F1 across 4 cohorts
# =========================================================================
ax = fig.add_subplot(gs[0, 0])
cohorts_a = ["Bone marrow", "Tonsil", "Blood", "Brain"]
x_labels = ["Bone marrow (primary)", "Tonsil* (val. B, D9)", "Blood (whole-tx)", "Brain (val. A)"]
x = np.arange(len(cohorts_a))
bar_w = 0.145

for m_idx, meth in enumerate(METHOD_ORDER):
    vals = [
        float(tr.loc[(tr["cohort"] == c) & (tr["method"] == meth), "T2_annotation_macro_f1"].values[0])
        for c in cohorts_a
    ]
    ax.bar(
        x + (m_idx - 2) * bar_w, vals, bar_w,
        color=COLORS[meth], edgecolor="white", linewidth=0.5,
        label=METHOD_LABELS[meth], zorder=3,
    )

champ_map = {"Bone marrow": "scanvi", "Tonsil": "scanvi", "Blood": "scanvi", "Brain": "harmony"}
opt_map = {"Bone marrow": "scanvi", "Tonsil": "scanvi", "Blood": "combat", "Brain": "unintegrated"}

for ci, c in enumerate(cohorts_a):
    ch = champ_map[c]
    op = opt_map[c]
    ch_i = METHOD_ORDER.index(ch)
    op_i = METHOD_ORDER.index(op)
    ch_v = float(tr.loc[(tr["cohort"] == c) & (tr["method"] == ch), "T2_annotation_macro_f1"].values[0])
    op_v = float(tr.loc[(tr["cohort"] == c) & (tr["method"] == op), "T2_annotation_macro_f1"].values[0])
    cx = ci + (ch_i - 2) * bar_w
    ox = ci + (op_i - 2) * bar_w
    ax.scatter([cx], [ch_v + 0.028], marker="v", s=28, color="#111111", zorder=5,
               label="$w = 0.40$ champion" if ci == 0 else None)
    if ch != op:
        ax.scatter([ox], [op_v + 0.032], marker="*", s=64, color="#B2182B", edgecolor="#111111",
                   linewidth=0.45, zorder=6, label="Unreachable task optimum" if c == "Blood" else None)
        gap = float(tw.loc[(tw["cohort"] == c) & (tw["readout"] == "T2_annotation_macro_f1"), "unreachable_gap"].values[0])
        gap_str = f"{gap:.4f}" if abs(gap * 1000 - round(gap * 1000)) > 1e-4 else f"{gap:.3f}"
        ax.text(ci + 0.06, op_v + 0.085, f"Task opt. unreachable (gap = {gap_str})",
                ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#991B1B")

ax.set_xticks(x)
ax.set_xticklabels(x_labels, fontsize=8.0)
ax.set_ylabel("T2 annotation macro $F_1$\n(transductive)", fontsize=8.3)
ax.set_ylim(0.0, 1.08)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.45, color="#E0E0E0", zorder=0)
ax.legend(frameon=False, fontsize=7.2, loc="upper center", bbox_to_anchor=(0.50, 1.24),
          ncol=4, handletextpad=0.35, columnspacing=1.0)
ax.text(-0.11, 1.15, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

# =========================================================================
# Panel b: Exact reachable weight windows across all 9 cohort-task pairs
# =========================================================================
ax2 = fig.add_subplot(gs[1, 0])
short_task = {
    "T1_rare_recovery_f1": "T1: Rare recovery",
    "T2_annotation_macro_f1": "T2: Author annotation",
    "T3_within_donor_accuracy": "T3: MS lesion (within-donor)",
}
row_order = [
    ("Bone marrow", "T1_rare_recovery_f1"),
    ("Bone marrow", "T2_annotation_macro_f1"),
    ("Tonsil", "T1_rare_recovery_f1"),
    ("Tonsil", "T2_annotation_macro_f1"),
    ("Blood", "T1_rare_recovery_f1"),
    ("Blood", "T2_annotation_macro_f1"),
    ("Brain", "T1_rare_recovery_f1"),
    ("Brain", "T2_annotation_macro_f1"),
    ("Brain", "T3_within_donor_accuracy"),
]

yticks, ylabels = [], []
for idx, (c, rd) in enumerate(row_order):
    r = tw.loc[(tw["cohort"] == c) & (tw["readout"] == rd)].iloc[0]
    yticks.append(idx)
    cname = "Tonsil*" if c == "Tonsil" else c
    ylabels.append(f"{cname} — {short_task[rd]}")
    reach = bool(r["task_optimum_reachable"])
    opt_m = METHOD_LABELS[r["task_optimal_method"]]
    if reach:
        segs = [(float(a), float(b)) for a, b in re.findall(r"\[([0-9.]+),\s*([0-9.]+)\]", str(r["reachable_window"]))]
        lo = min(a for a, _ in segs)
        hi = max(b for _, b in segs)
        ax2.barh(idx, hi - lo, left=lo, height=0.58, color="#1D6996", alpha=0.88,
                 edgecolor="white", linewidth=0.6, zorder=3)
        if hi < 0.85:
            ax2.text(hi + 0.015, idx, f"{opt_m}: $w \\in [{lo:.3f}, {hi:.3f}]$",
                     va="center", ha="left", fontsize=7.0, color="#111111", zorder=5)
        else:
            ax2.text(0.50, idx, f"{opt_m}: $w \\in [{lo:.3f}, {hi:.3f}]$",
                     va="center", ha="center", fontsize=7.0, fontweight="bold", color="white", zorder=5)
    else:
        gap = float(r["unreachable_gap"])
        gap_str = f"{gap:.4f}" if abs(gap * 1000 - round(gap * 1000)) > 1e-4 else f"{gap:.3f}"
        ax2.barh(idx, 1.0, left=0.0, height=0.58, color="#FCE8E8", edgecolor="#E2A4A4",
                 linewidth=0.7, hatch="///", zorder=2)
        ax2.text(0.50, idx, f"Empty window — {opt_m} unreachable (gap = {gap_str})",
                 va="center", ha="center", fontsize=7.0, fontweight="bold", color="#991B1B",
                 bbox=dict(boxstyle="round,pad=0.16", fc="white", ec="none", alpha=0.90), zorder=5)

ax2.axvline(0.40, ls="--", lw=1.1, color="#B2182B", zorder=4)
ax2.text(0.40, -0.78, "$w_{pre} = 0.40$", ha="center", va="bottom", fontsize=7.2, color="#B2182B", fontweight="bold")
ax2.set_yticks(yticks)
ax2.set_yticklabels(ylabels, fontsize=7.6)
ax2.invert_yaxis()
ax2.set_xlim(0.0, 1.04)
ax2.set_xlabel("Exact reachable weight window in $w \\in [0, 1]$ (upper envelope)", fontsize=8.3)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(axis="x", ls=(0, (2, 2)), lw=0.45, color="#E0E0E0", zorder=0)

leg_handles = [
    Patch(facecolor="#1D6996", edgecolor="white", label="Reachable task optimum"),
    Patch(facecolor="#FCE8E8", edgecolor="#E2A4A4", hatch="///", label="Unreachable (empty window)"),
]
ax2.legend(handles=leg_handles, frameon=False, fontsize=7.3, loc="upper right",
           bbox_to_anchor=(1.0, 1.15), ncol=2, columnspacing=1.0)
ax2.text(-0.34, 1.12, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")

fig.savefig(os.path.join(OUT_DIR, "fig7_task_reachability.png"), dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(os.path.join(OUT_DIR, "fig7_task_reachability.pdf"), bbox_inches="tight", facecolor="white")
plt.close(fig)
print("FIG7_STACKED_DONE")
