"""Rank-inversion audit (corrected).

Fixes vs the earlier version:
1. Pairwise inversion DIRECTION is derived from the sign of the score difference at w=0,
   instead of being hard-coded as "a>b for w<w*, b>a for w>w*".
2. Critical weights are computed in closed form (exact), not read off a 1001-point grid.
3. Two distinct safety margins are reported relative to the pre-registered weight:
   - first_place_margin: distance to the nearest weight where the TOP method changes
   - full_ranking_margin: distance to the nearest weight where ANY method pair inverts
"""
import os, json, itertools, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
FIG = os.path.expanduser(os.environ.get("BPLUS_FIG", "~/research/bplus/figures"))
W_PRE = float(os.environ.get("BPLUS_WPRE", "0.4"))
os.makedirs(FIG, exist_ok=True)

df = pd.read_csv(f"{RES}/runs_normalised.csv")
BATCH_M = ["iLISI", "batch_ASW"]; BIO_M = ["cLISI", "celltype_ASW", "ARI"]
g = df.groupby("method")[["batch_score", "bio_score"]].mean()
methods = list(g.index)
print("=== method means ===")
print(g.round(4).to_string())

def composite(m, w):
    return w * g.loc[m, "batch_score"] + (1 - w) * g.loc[m, "bio_score"]

# ---------- exact pairwise critical weights, direction from sign at w=0 ----------
pairs = []
for a, b in itertools.combinations(methods, 2):
    dB = g.loc[a, "batch_score"] - g.loc[b, "batch_score"]
    dG = g.loc[a, "bio_score"] - g.loc[b, "bio_score"]
    # S_a(w) - S_b(w) = w*dB + (1-w)*dG = 0  ->  w = -dG / (dB - dG)
    denom = dB - dG
    crit = None if abs(denom) < 1e-12 else float(-dG / denom)
    # direction: at w=0 the method with the larger biological score leads
    lead_at_zero = a if dG > 0 else b
    trail_at_zero = b if dG > 0 else a
    invertible = crit is not None and 0.0 < crit < 1.0
    pairs.append({
        "a": a, "b": b,
        "critical_w": None if crit is None else round(crit, 6),
        "invertible": bool(invertible),
        "direction": (f"{lead_at_zero}>{trail_at_zero} for w<{crit:.4f}; "
                      f"{trail_at_zero}>{lead_at_zero} for w>{crit:.4f}") if invertible
                     else (f"{lead_at_zero}>{trail_at_zero} at every w"),
        "dB": round(float(dB), 6), "dG": round(float(dG), 6),
    })

# ---------- exact winner trajectory ----------
crits = sorted({p["critical_w"] for p in pairs if p["invertible"]})
edges = [0.0] + crits + [1.0]
segments, flips = [], []
for lo, hi in zip(edges[:-1], edges[1:]):
    mid = (lo + hi) / 2
    winner = max(methods, key=lambda m: composite(m, mid))
    segments.append({"w_lo": round(lo, 6), "w_hi": round(hi, 6), "winner": winner})
for s0, s1 in zip(segments[:-1], segments[1:]):
    if s0["winner"] != s1["winner"]:
        flips.append({"w": s1["w_lo"], "from": s0["winner"], "to": s1["winner"]})

# ---------- safety margins ----------
winner_at_pre = max(methods, key=lambda m: composite(m, W_PRE))
first_place_margin = min((abs(p["critical_w"] - W_PRE) for p in pairs
                          if p["invertible"] and winner_at_pre in (p["a"], p["b"])), default=None)
full_ranking_margin = min((abs(p["critical_w"] - W_PRE) for p in pairs if p["invertible"]), default=None)
nearest_pair = min((p for p in pairs if p["invertible"]),
                   key=lambda p: abs(p["critical_w"] - W_PRE), default=None)

# ---------- Pareto ----------
pareto = []
for m in methods:
    dominated = any(
        g.loc[o, "batch_score"] >= g.loc[m, "batch_score"] and
        g.loc[o, "bio_score"] >= g.loc[m, "bio_score"] and
        (g.loc[o, "batch_score"] > g.loc[m, "batch_score"] or g.loc[o, "bio_score"] > g.loc[m, "bio_score"])
        for o in methods if o != m)
    pareto.append({"method": m, "batch": round(float(g.loc[m, "batch_score"]), 4),
                   "bio": round(float(g.loc[m, "bio_score"]), 4), "pareto_optimal": not dominated})
n_incomparable = sum(1 for p in pairs if p["invertible"])

out = {"w_pre": W_PRE, "winner_at_w_pre": winner_at_pre,
       "first_place_margin": None if first_place_margin is None else round(first_place_margin, 6),
       "full_ranking_margin": None if full_ranking_margin is None else round(full_ranking_margin, 6),
       "nearest_inverting_pair": nearest_pair,
       "winner_flips": flips, "segments": segments,
       "pairs": pairs, "pareto": pareto,
       "n_invertible_pairs": n_incomparable,
       "n_pairs": len(pairs)}
json.dump(out, open(f"{RES}/rank_inversion_audit.json", "w"), indent=1)

print("\n=== pairwise critical weights (exact, direction checked) ===")
for p in pairs:
    print(f"  {p['a']:>13} vs {p['b']:<13}: {p['direction']}")
print("\n=== winner trajectory ===")
for s in segments:
    print(f"  w in [{s['w_lo']:.4f}, {s['w_hi']:.4f}] -> {s['winner']}")
print("\n=== safety margins at w_pre = %.2f ===" % W_PRE)
print("  winner at w_pre      :", winner_at_pre)
print("  first_place_margin   :", out["first_place_margin"])
print("  full_ranking_margin  :", out["full_ranking_margin"])
print("  nearest inverting pair:", nearest_pair["a"], "vs", nearest_pair["b"],
      "at w =", nearest_pair["critical_w"])
print("\n=== Pareto ===")
for p in pareto:
    print(f"  {p['method']:>13}: batch={p['batch']:.4f} bio={p['bio']:.4f} "
          f"{'PARETO' if p['pareto_optimal'] else 'dominated'}")
print("  invertible pairs:", n_incomparable, "/", len(pairs))

# ---------- figure ----------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.8,
                     "xtick.major.width": 0.7, "ytick.major.width": 0.7})
colors = {"unintegrated": "#8C8C8C", "combat": "#E08214", "harmony": "#7B3294",
          "scvi": "#2166AC", "scanvi": "#B2182B"}
ws = np.linspace(0, 1, 2001)
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={"wspace": 0.32})

ax = axes[0]
for m in methods:
    ax.plot(ws, [composite(m, w) for w in ws], lw=1.5, color=colors[m], label=m)
for f in flips:
    ax.axvline(f["w"], ls=":", lw=0.8, color="#444444")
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
