"""Generate publication-grade Figure 1 (task-aware framework & study design) and
Elsevier-compliant Graphical Abstract (3000 x 1200 px, 300 DPI, 200:500 aspect ratio)
matching the sealed task-aware audit (cfd3833).
"""
import os
import numpy as np
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(ROOT, "figures")
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.0,
    "axes.linewidth": 0.85,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

# =========================================================================
# FIGURE 1: Task-aware study design & score-table stability geometry
# =========================================================================
fig = plt.figure(figsize=(8.6, 3.25))
gs = fig.add_gridspec(1, 3, width_ratios=[1.50, 1.0, 1.08], wspace=0.38)

# --- Panel a: Pre-registered + task-aware audit pipeline ---
ax = fig.add_subplot(gs[0, 0])
ax.set_xlim(0, 10)
ax.set_ylim(0, 10.2)
ax.axis("off")

boxes = [
    (0.15, 7.8, 9.7, 2.05, "#EDF4FA", "#1D6996",
     "1. Six Cohorts (5 Tissues, 180 Runs)",
     "81,299 distinct cells (CELLxGENE)\n5 methods x 3 seeds x 2 size tiers"),
    (0.15, 5.25, 9.7, 2.05, "#F5EFF8", "#7B3294",
     "2. Pre-registered Composite (w = 0.4)",
     "Batch (B): iLISI, batch ASW (0.4)\nBio (G): cLISI, cell-type ASW, ARI (0.6)"),
    (0.15, 2.7, 9.7, 2.05, "#FEF6EB", "#D97706",
     "3. Exact Score-Table Stability Audit",
     "Pareto set, invertible pairs, Kendall's W,\nfirst-place vs. full-ranking margins"),
    (0.15, 0.15, 9.7, 2.05, "#FCEEEF", "#B2182B",
     "4. Task-Optimum Reachability (T1–T3)",
     "Exact upper envelope vs. task optimum:\nreachable window & unreachable gap"),
]

for x0, y0, w0, h0, fc, ec, title, body in boxes:
    p = FancyBboxPatch((x0, y0), w0, h0, boxstyle="round,pad=0.12,rounding_size=0.28",
                       facecolor=fc, edgecolor=ec, linewidth=1.1, zorder=2)
    ax.add_patch(p)
    ax.text(x0 + 0.32, y0 + h0 - 0.28, title, fontsize=7.0, fontweight="bold",
            color=ec, va="top", ha="left", zorder=3)
    ax.text(x0 + 0.32, y0 + 0.22, body, fontsize=6.15, color="#222222",
            va="bottom", ha="left", linespacing=1.28, zorder=3)

for y_top, y_bot in [(7.70, 7.38), (5.15, 4.83), (2.60, 2.28)]:
    ax.annotate("", xy=(5.0, y_bot), xytext=(5.0, y_top),
                arrowprops=dict(arrowstyle="-|>", color="#555555", lw=1.0, mutation_scale=8))

ax.text(-0.04, 1.04, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

# --- Panel b: Pareto dominance vs. incomparability in (B, G) space ---
ax2 = fig.add_subplot(gs[0, 1])
pts = {
    "scANVI": (0.667, 0.961, "#B2182B", True),
    "Harmony": (0.957, 0.166, "#7B3294", True),
    "scVI": (0.758, 0.052, "#1D6996", False),
    "Unint.": (0.392, 0.142, "#7F7F7F", False),
    "ComBat": (0.010, 0.102, "#D97706", False),
}
dom_x = [0.0, 0.0, 0.667, 0.667, 0.957, 0.957]
dom_y = [0.0, 0.961, 0.961, 0.166, 0.166, 0.0]
ax2.fill(dom_x, dom_y, color="#F3F4F6", edgecolor="none", zorder=1)
ax2.plot([0.667, 0.957], [0.961, 0.166], "--", color="#333333", lw=1.2, zorder=2)

offsets_b = {
    "scANVI": (-6, -11, "right", "top"),
    "Harmony": (-7, 6, "right", "bottom"),
    "scVI": (0, 7, "center", "bottom"),
    "Unint.": (0, 7, "center", "bottom"),
    "ComBat": (6, 4, "left", "bottom"),
}
for name, (bx, by, col, par) in pts.items():
    ax2.scatter(bx, by, s=48 if par else 34, marker="o" if par else "s",
                color=col, edgecolor="#111111" if par else "white",
                linewidth=0.9 if par else 0.5, zorder=4)
    dx, dy, ha, va = offsets_b[name]
    ax2.annotate(name, (bx, by), textcoords="offset points", xytext=(dx, dy),
                 ha=ha, va=va, fontsize=6.8, fontweight="bold" if par else "normal", color=col)

ax2.text(0.32, 0.56, "Dominated region\n(unreachable at any w)", fontsize=6.3, color="#666666",
         ha="center", va="center", style="italic")
ax2.text(0.84, 0.62, "Pareto\nfrontier", fontsize=6.7, color="#222222",
         ha="center", va="center", fontweight="bold")
ax2.set_xlim(-0.05, 1.06)
ax2.set_ylim(-0.04, 1.06)
ax2.set_xlabel("Batch score, $B$", fontsize=8.0)
ax2.set_ylabel("Biology score, $G$", fontsize=8.0)
ax2.set_title("Geometry in $(B, G)$ plane", fontsize=8.2, pad=6)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(ls=(0, (2, 2)), lw=0.45, color="#E2E2E2", zorder=0)
ax2.text(-0.22, 1.07, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")

# --- Panel c: Two distinct stability margins ---
ax3 = fig.add_subplot(gs[0, 2])
ws = np.linspace(0, 1, 500)
for name, (bx, by, col, par) in pts.items():
    ax3.plot(ws, ws * bx + (1 - ws) * by, lw=1.4 if par else 1.0,
             alpha=1.0 if par else 0.72, color=col, zorder=3)

env = np.maximum(ws * 0.667 + (1 - ws) * 0.961, ws * 0.957 + (1 - ws) * 0.166)
ax3.plot(ws, env, lw=2.8, color="#111111", alpha=0.16, zorder=2)

w_pre, w_win, w_pair = 0.40, 0.7332, 0.1962
ax3.axvline(w_pre, ls="--", lw=1.1, color="#B2182B", zorder=2)
ax3.axvline(w_win, ls=":", lw=1.0, color="#111111", zorder=2)
ax3.axvline(w_pair, ls=":", lw=0.9, color="#D97706", zorder=2)

ax3.annotate("", xy=(w_win, 0.90), xytext=(w_pre, 0.90),
             arrowprops=dict(arrowstyle="<->", color="#1D6996", lw=1.1))
ax3.text((w_pre + w_win) / 2, 0.925, "First-place\nmargin", fontsize=6.5,
         color="#1D6996", ha="center", va="bottom", fontweight="bold")

ax3.annotate("", xy=(w_pair, 0.56), xytext=(w_pre, 0.56),
             arrowprops=dict(arrowstyle="<->", color="#D97706", lw=1.1))
ax3.text((w_pre + w_pair) / 2, 0.585, "Full-ranking\nmargin", fontsize=6.5,
         color="#B45309", ha="center", va="bottom", fontweight="bold")

ax3.text(w_pre, 0.03, "$w_{pre}$", fontsize=6.8, color="#B2182B", ha="center", va="bottom",
         bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.88))
ax3.text(w_win, 0.03, "$w^*_{win}$", fontsize=6.8, color="#222222", ha="center", va="bottom",
         bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.88))
ax3.text(w_pair, 0.03, "$w^*_{pair}$", fontsize=6.8, color="#B45309", ha="center", va="bottom",
         bbox=dict(boxstyle="round,pad=0.12", fc="white", ec="none", alpha=0.88))

ax3.set_xlim(0, 1)
ax3.set_ylim(0, 1.08)
ax3.set_xlabel("Batch-removal weight, $w$", fontsize=8.0)
ax3.set_ylabel("Composite score, $S(w)$", fontsize=8.0)
ax3.set_title("Upper envelope & two margins", fontsize=8.2, pad=6)
for s in ("top", "right"):
    ax3.spines[s].set_visible(False)
ax3.grid(axis="y", ls=(0, (2, 2)), lw=0.45, color="#E2E2E2", zorder=0)
ax3.text(-0.22, 1.07, "c", transform=ax3.transAxes, fontsize=11, fontweight="bold")

fig.savefig(os.path.join(OUT_DIR, "fig1_framework.png"), dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(os.path.join(OUT_DIR, "fig1_framework.pdf"), bbox_inches="tight", facecolor="white")
plt.close(fig)

# =========================================================================
# GRAPHICAL ABSTRACT (Elsevier spec: 200:500 aspect ratio, 3000 x 1200 px @ 300 DPI)
# Showcases: 1) 6-Cohort Audit -> 2) Score-Table Stability -> 3) Stability != Task Optimality!
# =========================================================================
fig = plt.figure(figsize=(10.0, 4.0), dpi=300)
fig.patch.set_facecolor("white")

gs_ga = fig.add_gridspec(1, 3, width_ratios=[1.05, 1.12, 1.12],
                         left=0.02, right=0.965, top=0.87, bottom=0.25, wspace=0.42)

# Column 1: Pre-registered 6-cohort audit card
ax_g1 = fig.add_subplot(gs_ga[0, 0])
ax_g1.set_xlim(0, 10)
ax_g1.set_ylim(0, 10)
ax_g1.axis("off")

card1 = FancyBboxPatch((0.15, 0.25), 9.7, 9.5, boxstyle="round,pad=0.18,rounding_size=0.4",
                       facecolor="#F4F8FB", edgecolor="#1D6996", linewidth=1.5)
ax_g1.add_patch(card1)
ax_g1.text(5.0, 9.25, "Task-Aware 6-Cohort Audit", ha="center", va="top",
           fontsize=9.3, fontweight="bold", color="#1D6996")
ax_g1.text(5.0, 7.85, "5 tissues  |  81,299 cells  |  180 runs", ha="center", va="center",
           fontsize=7.6, fontweight="bold", color="#333333")

pills = [
    (0.55, 5.75, 8.9, 1.4, "#FFFFFF", "#1D6996", "5 Methods x 5 Metrics\nExact w* = dG / (dG - dB)"),
    (0.55, 3.95, 8.9, 1.4, "#FFFFFF", "#7B3294", "Two Stability Margins\nFirst-place vs. Full-ranking (5.2x)"),
    (0.55, 2.15, 8.9, 1.4, "#FFFFFF", "#B2182B", "Task-Optimum Reachability\nT1 Rare | T2 Annotation | T3 Lesion"),
]
for px, py, pw, ph, pfc, pec, ptxt in pills:
    ax_g1.add_patch(FancyBboxPatch((px, py), pw, ph, boxstyle="round,pad=0.08,rounding_size=0.22",
                                   facecolor=pfc, edgecolor=pec, linewidth=1.0))
    ax_g1.text(px + pw / 2, py + ph / 2, ptxt, ha="center", va="center",
               fontsize=7.1, color="#222222", linespacing=1.22)

ax_g1.text(5.0, 1.12, "Does a stable benchmark select\nthe best method for the task?",
           ha="center", va="center", fontsize=7.6, style="italic", fontweight="bold", color="#1D6996")

# Column 2: Brain cohort — Maximally Stable Leaderboard (Harmony wins at ALL w!)
ax_g2 = fig.add_subplot(gs_ga[0, 1])
ws = np.linspace(0, 1, 400)
brain_scores = {
    "Harmony": (0.9292, 0.9296, "#7B3294"),
    "scANVI": (0.7518, 0.7666, "#B2182B"),
    "scVI": (0.8437, 0.3278, "#1D6996"),
    "Unintegrated": (0.3244, 0.6388, "#7F7F7F"),
    "ComBat": (0.0889, 0.3385, "#D97706"),
}
for nm, (b_v, g_v, col) in brain_scores.items():
    ax_g2.plot(ws, ws * b_v + (1 - ws) * g_v, lw=2.2 if nm == "Harmony" else 1.5, color=col, label=nm)
ax_g2.axvline(0.40, ls="--", lw=1.1, color="#B2182B", alpha=0.75)
ax_g2.text(0.50, 0.965, "Harmony wins at EVERY $w \\in [0, 1]$\n(maximally stable leaderboard)",
           ha="center", va="bottom", fontsize=7.0, fontweight="bold", color="#7B3294")
ax_g2.set_title("1. Composite Stability (Brain Cohort)", fontsize=8.6, fontweight="bold", color="#222222", pad=16)
ax_g2.set_xlabel("Batch weight, $w$", fontsize=8.0)
ax_g2.set_ylabel("Composite score, $S(w)$", fontsize=8.0)
ax_g2.set_xlim(0, 1)
ax_g2.set_ylim(-0.02, 1.07)
for s in ("top", "right"):
    ax_g2.spines[s].set_visible(False)
ax_g2.grid(axis="y", ls=(0, (2, 2)), lw=0.45, color="#E0E0E0")
ax_g2.legend(frameon=False, fontsize=6.2, loc="lower left", ncol=2, handlelength=1.1, columnspacing=0.6)

# Column 3: Yet on T2 Annotation, Best Method Is UNREACHABLE!
ax_g3 = fig.add_subplot(gs_ga[0, 2])
methods_b = ["Unintegrated", "scANVI", "ComBat", "Harmony", "scVI"]
t2_vals = [0.7393, 0.7205, 0.6897, 0.6658, 0.6571]
bar_cols = ["#7F7F7F", "#B2182B", "#D97706", "#7B3294", "#1D6996"]
yp = np.arange(len(methods_b))
ax_g3.barh(yp, t2_vals, height=0.58, color=bar_cols, edgecolor="white", linewidth=0.6, zorder=3)
ax_g3.axvline(0.6658, ls=":", lw=1.0, color="#7B3294", zorder=2)
ax_g3.text(0.745, 0, "0.739 (Best —\nUNREACHABLE)", va="center", ha="left", fontsize=6.6, fontweight="bold", color="#B2182B")
ax_g3.text(0.672, 3, "0.666 (Composite\nchampion)", va="center", ha="left", fontsize=6.6, fontweight="bold", color="#7B3294")
for idx_v in [1, 2, 4]:
    ax_g3.text(t2_vals[idx_v] + 0.008, idx_v, f"{t2_vals[idx_v]:.3f}", va="center", ha="left", fontsize=6.6, color="#333333")
ax_g3.set_yticks(yp)
ax_g3.set_yticklabels(methods_b, fontsize=7.6)
ax_g3.invert_yaxis()
ax_g3.set_xlim(0.55, 0.91)
ax_g3.set_xlabel("T2 Annotation Macro $F_1$ (Brain)", fontsize=8.0)
ax_g3.set_title("2. T2 Annotation (Gap = 0.0735)", fontsize=8.6, fontweight="bold", color="#B2182B", pad=16)
for s in ("top", "right"):
    ax_g3.spines[s].set_visible(False)
ax_g3.grid(axis="x", ls=(0, (2, 2)), lw=0.45, color="#E0E0E0", zorder=0)

# Bottom takeaway ribbon
fig.text(0.50, 0.045,
         "Stability ≠ Task Optimality  |  Report Pareto sets, dual margins & task-optimum reachability (Blood gap 0.100; Brain gap 0.0735)",
         ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#222222",
         bbox=dict(boxstyle="round,pad=0.38", facecolor="#F8F9FA", edgecolor="#BBBBBB", linewidth=0.9))

fig.savefig(os.path.join(OUT_DIR, "graphical_abstract.png"), dpi=300, facecolor="white")
fig.savefig(os.path.join(OUT_DIR, "graphical_abstract.pdf"), facecolor="white")
plt.close(fig)
print("FIG1_AND_GA_TASK_AWARE_DONE")
