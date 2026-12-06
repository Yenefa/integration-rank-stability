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

df = pd.read_csv(f"{RES}/runs_normalised.csv")
g = df.groupby("method")[["batch_score", "bio_score"]].mean()
scores = {m: (float(g.loc[m, "batch_score"]), float(g.loc[m, "bio_score"])) for m in g.index}
methods = list(scores)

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

print("=== method means ===")
print(g.round(4).to_string())
print("\n=== pairwise critical weights (unrounded in JSON) ===")
for p in pairs:
    if p.observable:
        print(f"  {p.a:>13} vs {p.b:<13}: w*={p.critical_w:.6f}  "
              f"{p.lead_below} > {p.lead_above if p.lead_above != p.lead_below else p.a} below, reversed above")
    elif p.exact_tie:
        print(f"  {p.a:>13} vs {p.b:<13}: exact tie at every w")
    elif p.at_boundary:
        print(f"  {p.a:>13} vs {p.b:<13}: tie at endpoint w*={p.critical_w:.6f} (not an observable inversion)")
    elif p.critical_w is None:
        print(f"  {p.a:>13} vs {p.b:<13}: parallel score functions")
    else:
        print(f"  {p.a:>13} vs {p.b:<13}: w*={p.critical_w:.6f} outside (0,1); {p.lead_below} leads throughout")

print("\n=== winner trajectory (upper envelope) ===")
for lo, hi, w in segs:
    print(f"  w in [{lo:.6f}, {hi:.6f}] -> {', '.join(w)}")

print("\n=== margins at w_pre = %.2f ===" % W_PRE)
print("  winner set at w_pre   :", mg["winner_set_at_w_pre"])
print("  first_place_margin    :", mg["first_place_margin"],
      "(None = winner set never changes in (0,1))")
print("  full_ranking_margin   :", mg["full_ranking_margin"])
print("  nearest inverting pair:", mg["nearest_inverting_pair"])
print("\n=== Pareto ===")
for p in pareto:
    print(f"  {p['method']:>13}: batch={p['batch']:.4f} bio={p['bio']:.4f} "
          f"{'PARETO' if p['pareto_optimal'] else 'dominated'}")
print("  observable inversions:", n_obs, "/", len(pairs))

# ---------- figure ----------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.8,
                     "xtick.major.width": 0.7, "ytick.major.width": 0.7})
colors = {"unintegrated": "#8C8C8C", "combat": "#E08214", "harmony": "#7B3294",
          "scvi": "#2166AC", "scanvi": "#B2182B"}
ws = np.linspace(0, 1, 2001)
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={"wspace": 0.32})

ax = axes[0]
for m in methods:
    B, G = scores[m]
    ax.plot(ws, ws * B + (1 - ws) * G, lw=1.5, color=colors[m], label=m)
for c in changes:
    ax.axvline(c["w"], ls=":", lw=0.8, color="#444444")
ax.axvline(W_PRE, ls="--", lw=1.0, color="#B2182B", alpha=0.7)
ax.text(W_PRE, 0.02, f"w={W_PRE}", rotation=90, fontsize=6.5, va="bottom", ha="right", color="#B2182B")
ax.set_xlabel("Weight on batch removal  $w$", fontsize=8)
ax.set_ylabel("Composite score", fontsize=8)
ax.set_xlim(0, 1)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax.legend(frameon=False, fontsize=7, loc="lower left")
ax.text(-0.16, 1.04, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

ax2 = axes[1]
for p in pareto:
    ax2.scatter(p["batch"], p["bio"], s=42, color=colors[p["method"]],
                edgecolor="white", linewidth=0.6, zorder=3)
    ax2.annotate(p["method"], (p["batch"], p["bio"]), textcoords="offset points",
                 xytext=(6, 4), fontsize=7, color=colors[p["method"]])
front = sorted([p for p in pareto if p["pareto_optimal"]], key=lambda p: p["batch"])
if len(front) > 1:
    ax2.plot([p["batch"] for p in front], [p["bio"] for p in front], "--", lw=1.1,
             color="#444444", zorder=2)
ax2.set_xlabel("Batch-removal score", fontsize=8)
ax2.set_ylabel("Biological-conservation score", fontsize=8)
for s in ("top", "right"): ax2.spines[s].set_visible(False)
ax2.grid(ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax2.text(-0.16, 1.04, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")

fig.savefig(f"{FIG}/fig5_weight_pareto.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig5_weight_pareto.pdf", bbox_inches="tight", facecolor="white")
print("\nAUDIT_DONE")
