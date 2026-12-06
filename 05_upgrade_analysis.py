"""Rank-inversion audit using the tested core module (rankinversion.py).

Reported quantities:
  - exact critical weight per pair, direction from the leaders at w=0 and w=1
  - upper-envelope winner trajectory and the weights at which the winner set changes
  - first-place margin (None when the winner never changes) and full-ranking margin
  - Pareto set and the number of observable inversions
"""
import os, sys, json
import numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rankinversion import analyse_all, winner_at, winner_trajectory, winner_changes, margins

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
FIG = os.path.expanduser(os.environ.get("BPLUS_FIG", "~/research/bplus/figures"))
W_PRE = float(os.environ.get("BPLUS_WPRE", "0.4"))
os.makedirs(FIG, exist_ok=True)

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

df = pd.read_csv(f"{RES}/runs_normalised.csv")
g = df.groupby("method")[["batch_score", "bio_score"]].mean()
scores = {m: (float(g.loc[m, "batch_score"]), float(g.loc[m, "bio_score"])) for m in g.index}
methods = ["scanvi", "harmony", "scvi", "unintegrated", "combat"]
methods = [m for m in methods if m in scores]

pairs = analyse_all(scores)
segs = winner_trajectory(scores)
changes = winner_changes(scores)
mg = margins(scores, W_PRE)

pareto = []
for m in methods:
    dominated = any(
        scores[o][0] >= scores[m][0] and scores[o][1] >= scores[m][1] and
        (scores[o][0] > scores[m][0] or scores[o][1] > scores[m][1])
        for o in methods if o != m)
    pareto.append({"method": m, "batch": scores[m][0], "bio": scores[m][1],
                   "pareto_optimal": not dominated})
n_obs = sum(1 for p in pairs if p.observable)

out = {
    "w_pre": W_PRE,
    "winner_set_at_w_pre": mg["winner_set_at_w_pre"],
    "first_place_margin": mg["first_place_margin"],
    "full_ranking_margin": mg["full_ranking_margin"],
    "nearest_inverting_pair": mg["nearest_inverting_pair"],
    "winner_changes": changes,
    "segments": [{"w_lo": lo, "w_hi": hi, "winners": w} for lo, hi, w in segs],
    "pairs": [{"a": p.a, "b": p.b, "dB": p.dB, "dG": p.dG,
               "critical_w": p.critical_w, "observable": p.observable,
               "at_boundary": p.at_boundary, "exact_tie": p.exact_tie,
               "lead_below": p.lead_below, "lead_above": p.lead_above} for p in pairs],
    "pareto": pareto,
    "n_observable_inversions": n_obs,
    "n_pairs": len(pairs),
    "formula": "w* = dG / (dG - dB), dB = B_a - B_b, dG = G_a - G_b",
}
json.dump(out, open(f"{RES}/rank_inversion_audit.json", "w"), indent=1)

# ---------- Publication-grade Figure 5 ----------
plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.linewidth": 0.85,
    "xtick.major.width": 0.75,
    "ytick.major.width": 0.75,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

ws = np.linspace(0, 1, 2001)
fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.4), gridspec_kw={"wspace": 0.34})

ax = axes[0]
all_y = []
for m in methods:
    B, G = scores[m]
    ys = ws * B + (1 - ws) * G
    all_y.extend([B, G])
    ax.plot(ws, ys, lw=1.7, color=COLORS[m], label=METHOD_LABELS[m], zorder=3)

ymin = max(0.0, min(all_y) - 0.06)
ymax = min(1.06, max(all_y) + 0.11)
ax.set_ylim(ymin, ymax)

# Pre-registered weight line
ax.axvline(W_PRE, ls="--", lw=1.05, color="#B2182B", alpha=0.85, zorder=2)
# Check if any winner flip is very close to W_PRE (e.g., blood 0.4003)
close_to_wpre = any(abs(c["w"] - W_PRE) < 0.04 for c in changes)
if close_to_wpre:
    ax.text(W_PRE - 0.018, ymax - 0.015, f"$w_{{pre}}$={W_PRE:.1f}", fontsize=6.8,
            va="top", ha="right", color="#B2182B")
else:
    ax.text(W_PRE + 0.015, ymax - 0.015, f"$w_{{pre}}$={W_PRE:.1f}", fontsize=6.8,
            va="top", ha="left", color="#B2182B")

for c in changes:
    cw = c["w"]
    ax.axvline(cw, ls=":", lw=1.0, color="#333333", zorder=2)
    if abs(cw - W_PRE) < 0.04:
        ax.text(cw + 0.018, ymax - 0.015, f"$w^*$={cw:.4f}", fontsize=6.8,
                va="top", ha="left", color="#222222")
    else:
        ha_align = "right" if cw > 0.80 else "left"
        dx = -0.018 if cw > 0.80 else 0.018
        ax.text(cw + dx, ymax - 0.015, f"$w^*$={cw:.3f}", fontsize=6.8,
                va="top", ha=ha_align, color="#222222")

ax.set_xlabel("Batch-removal weight, $w$", fontsize=8.5)
ax.set_ylabel("Composite score, $S(w)$", fontsize=8.5)
ax.set_xlim(0, 1)
for s in ("top", "right"):
    ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax.text(-0.17, 1.07, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

# Panel b: Pareto plane with collision-free annotations
ax2 = axes[1]
xs = [p["batch"] for p in pareto]
ys = [p["bio"] for p in pareto]
xr = max(xs) - min(xs)
yr = max(ys) - min(ys)
xlo = max(-0.04, min(xs) - max(0.08, 0.14 * xr))
xhi = min(1.12, max(xs) + max(0.14, 0.24 * xr))
ylo = max(-0.04, min(ys) - max(0.08, 0.14 * yr))
yhi = min(1.08, max(ys) + max(0.10, 0.16 * yr))
ax2.set_xlim(xlo, xhi)
ax2.set_ylim(ylo, yhi)

front = sorted([p for p in pareto if p["pareto_optimal"]], key=lambda p: p["batch"])
if len(front) > 1:
    ax2.plot([p["batch"] for p in front], [p["bio"] for p in front], "--", lw=1.2,
             color="#444444", zorder=2, label="Pareto frontier")

# Compute smart non-overlapping label offsets
placed = []
for p in sorted(pareto, key=lambda q: (-q["bio"], q["batch"])):
    bx, by = p["batch"], p["bio"]
    mk = "o" if p["pareto_optimal"] else "s"
    sz = 56 if p["pareto_optimal"] else 42
    ax2.scatter(bx, by, s=sz, marker=mk, color=COLORS[p["method"]],
                edgecolor="#111111" if p["pareto_optimal"] else "white",
                linewidth=0.9 if p["pareto_optimal"] else 0.6, zorder=4)
    # Candidate offset directions (dx_pts, dy_pts, ha, va)
    candidates = [
        (0, 9, "center", "bottom"),
        (7, 5, "left", "bottom"),
        (-7, 5, "right", "bottom"),
        (7, -6, "left", "top"),
        (-7, -6, "right", "top"),
        (0, -10, "center", "top"),
    ]
    # Prefer right-aligned if near right edge; prefer left-aligned if near left edge
    if bx > xlo + 0.78 * (xhi - xlo):
        candidates = [(-7, 5, "right", "bottom"), (-7, -6, "right", "top"), (0, -10, "center", "top"), (7, 5, "left", "bottom")]
    elif bx < xlo + 0.22 * (xhi - xlo):
        candidates = [(8, -5, "left", "top"), (8, 5, "left", "bottom"), (8, 0, "left", "center")]
    elif by > ylo + 0.85 * (yhi - ylo):
        candidates = [(7, -4, "left", "top"), (-7, -4, "right", "top"), (7, 3, "left", "bottom"), (-7, 3, "right", "bottom")]
    best_cand = candidates[0]
    best_score = -1e9
    for dx, dy, ha, va in candidates:
        # approximate label anchor in normalized axes coords
        nx = (bx - xlo) / (xhi - xlo) + (0.08 if ha == "left" else (-0.08 if ha == "right" else 0.0))
        ny = (by - ylo) / (yhi - ylo) + (0.05 if va == "bottom" else -0.05)
        penalty = 0.0
        if nx < 0.05 or nx > 0.94 or ny < 0.05 or ny > 0.96:
            penalty -= 10.0
        for px, py in placed:
            dist = ((nx - px) ** 2 + (ny - py) ** 2) ** 0.5
            if dist < 0.24:
                penalty -= (0.24 - dist) * 60.0
        # also avoid other points
        for q in pareto:
            if q["method"] == p["method"]:
                continue
            qx = (q["batch"] - xlo) / (xhi - xlo)
            qy = (q["bio"] - ylo) / (yhi - ylo)
            dist = ((nx - qx) ** 2 + (ny - qy) ** 2) ** 0.5
            if dist < 0.16:
                penalty -= (0.16 - dist) * 40.0
        if penalty > best_score:
            best_score = penalty
            best_cand = (dx, dy, ha, va)
    dx, dy, ha, va = best_cand
    nx = (bx - xlo) / (xhi - xlo) + (0.08 if ha == "left" else (-0.08 if ha == "right" else 0.0))
    ny = (by - ylo) / (yhi - ylo) + (0.05 if va == "bottom" else -0.05)
    placed.append((nx, ny))
    ax2.annotate(
        METHOD_LABELS[p["method"]], (bx, by),
        textcoords="offset points", xytext=(dx, dy),
        ha=ha, va=va, fontsize=7.6, fontweight="bold" if p["pareto_optimal"] else "normal",
        color=COLORS[p["method"]], zorder=5,
    )

ax2.set_xlabel("Batch-removal score, $B$", fontsize=8.5)
ax2.set_ylabel("Biological-conservation score, $G$", fontsize=8.5)
for s in ("top", "right"):
    ax2.spines[s].set_visible(False)
ax2.grid(ls=(0, (2, 2)), lw=0.5, color="#E0E0E0", zorder=0)
ax2.text(-0.17, 1.07, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")

# Shared horizontal legend cleanly above both panels (zero collision with curves!)
handles, labels = ax.get_legend_handles_labels()
fig.legend(handles, labels, frameon=False, fontsize=8, ncol=5,
           loc="upper center", bbox_to_anchor=(0.5, 1.06), columnspacing=1.3)

fig.savefig(f"{FIG}/fig5_weight_pareto.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig5_weight_pareto.pdf", bbox_inches="tight", facecolor="white")
plt.close(fig)
print("AUDIT_DONE")
