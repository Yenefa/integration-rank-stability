import os, json, itertools, numpy as np, pandas as pd
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
FIG = os.path.expanduser(os.environ.get("BPLUS_FIG", "~/research/bplus/figures"))
os.makedirs(FIG, exist_ok=True)
df = pd.read_csv(f"{RES}/runs_normalised.csv")

BATCH_M = ["iLISI", "batch_ASW"]; BIO_M = ["cLISI", "celltype_ASW", "ARI"]
g = df.groupby("method")[["batch_score", "bio_score"]].mean()
print("=== method means ===")
print(g.round(3).to_string())

out = {}

# ---------- P0-1 continuous weight sweep ----------
ws = np.linspace(0, 1, 1001)
comp = {m: ws * g.loc[m, "batch_score"] + (1 - ws) * g.loc[m, "bio_score"] for m in g.index}
winners = np.array([max(comp, key=lambda m: comp[m][i]) for i in range(len(ws))])
flips = [(float(ws[i]), str(winners[i-1]), str(winners[i])) for i in range(1, len(ws)) if winners[i] != winners[i-1]]
out["weight_sweep"] = {"flip_points": flips,
                       "winner_at": {f"{w:.2f}": str(max(comp, key=lambda m: comp[m][int(round(w*1000))])) for w in [0, .2, .4, .5, .6, .8, 1.0]}}
print("\n=== P0-1 weight sweep: winner flips ===")
for w, a, b in flips: print(f"  w_batch = {w:.3f}: {a} -> {b}")
if not flips: print("  no winner change across the whole range")

# ---------- P0-2 pairwise inversion thresholds ----------
pairs = []
for a, b in itertools.combinations(g.index, 2):
    da = g.loc[a, "batch_score"] - g.loc[b, "batch_score"]
    db = g.loc[a, "bio_score"] - g.loc[b, "bio_score"]
    # a > b  <=>  w*da + (1-w)*db > 0  =>  w*(da-db) > -db
    if abs(da - db) < 1e-12:
        crit = None
    else:
        crit = float(-db / (da - db))
    if crit is None or not (0 < crit < 1):
        pairs.append({"a": a, "b": b, "critical_w": None,
                      "order": f"{a}>{b}" if (da + db) > 0 else f"{b}>{a}"})
    else:
        pairs.append({"a": a, "b": b, "critical_w": round(crit, 4),
                      "order": f"{a}>{b} for w<{crit:.3f}, {b}>{a} for w>{crit:.3f}"})
out["pairwise_thresholds"] = pairs
print("\n=== P0-2 pairwise inversion thresholds (w_batch) ===")
for p in pairs:
    print(f"  {p['a']:>13} vs {p['b']:<13}: {p['order']}")

# ---------- P0-3 exclude scANVI ----------
sub = g.drop(index=[m for m in g.index if m == "scanvi"])
ws2 = np.linspace(0, 1, 1001)
comp2 = {m: ws2 * sub.loc[m, "batch_score"] + (1 - ws2) * sub.loc[m, "bio_score"] for m in sub.index}
win2 = np.array([max(comp2, key=lambda m: comp2[m][i]) for i in range(len(ws2))])
flips2 = [(float(ws2[i]), str(win2[i-1]), str(win2[i])) for i in range(1, len(ws2)) if win2[i] != win2[i-1]]
out["exclude_scanvi"] = {"flip_points": flips2,
                         "rank_at_w04": sorted(sub.index, key=lambda m: -comp2[m][400])}
print("\n=== P0-3 excluding scANVI ===")
print("  ranking at w_batch=0.4:", out["exclude_scanvi"]["rank_at_w04"])
for w, a, b in flips2: print(f"  w={w:.3f}: {a} -> {b}")
if not flips2: print("  no winner change")

# ---------- P0-4 Pareto front ----------
pareto = []
for m in g.index:
    dominated = any((g.loc[o, "batch_score"] >= g.loc[m, "batch_score"] and
                     g.loc[o, "bio_score"] >= g.loc[m, "bio_score"] and
                     (g.loc[o, "batch_score"] > g.loc[m, "batch_score"] or g.loc[o, "bio_score"] > g.loc[m, "bio_score"]))
                    for o in g.index if o != m)
    pareto.append({"method": m, "batch": round(float(g.loc[m, "batch_score"]), 3),
                   "bio": round(float(g.loc[m, "bio_score"]), 3), "pareto_optimal": not dominated})
out["pareto"] = pareto
print("\n=== P0-4 Pareto front (batch vs biology) ===")
for p in pareto: print(f"  {p['method']:>13}: batch={p['batch']:.3f} bio={p['bio']:.3f} {'PARETO' if p['pareto_optimal'] else 'dominated'}")

json.dump(out, open(f"{RES}/upgrade_analysis.json", "w"), indent=1)

# ---------- figure ----------
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 8, "axes.linewidth": 0.8,
                     "xtick.major.width": 0.7, "ytick.major.width": 0.7})
colors = {"unintegrated": "#8C8C8C", "combat": "#E08214", "harmony": "#7B3294",
          "scvi": "#2166AC", "scanvi": "#B2182B"}
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.1), gridspec_kw={"wspace": 0.32})

ax = axes[0]
for m in g.index:
    ax.plot(ws, comp[m], lw=1.5, color=colors[m], label=m)
for w, a, b in flips:
    ax.axvline(w, ls=":", lw=0.8, color="#444444")
    ax.text(w, 0.02, f"{w:.2f}", rotation=90, fontsize=6, va="bottom", ha="right", color="#444444")
ax.set_xlabel("Weight on batch removal  $w$", fontsize=8)
ax.set_ylabel("Composite score", fontsize=8)
ax.set_xlim(0, 1)
for s in ("top", "right"): ax.spines[s].set_visible(False)
ax.grid(axis="y", ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax.legend(frameon=False, fontsize=7, loc="lower left")
ax.text(-0.16, 1.04, "a", transform=ax.transAxes, fontsize=11, fontweight="bold")

ax2 = axes[1]
for m in g.index:
    ax2.scatter(g.loc[m, "batch_score"], g.loc[m, "bio_score"], s=42, color=colors[m],
                edgecolor="white", linewidth=0.6, zorder=3)
    ax2.annotate(m, (g.loc[m, "batch_score"], g.loc[m, "bio_score"]),
                 textcoords="offset points", xytext=(6, 4), fontsize=7, color=colors[m])
front = sorted([p for p in pareto if p["pareto_optimal"]], key=lambda p: p["batch"])
if len(front) > 1:
    ax2.plot([p["batch"] for p in front], [p["bio"] for p in front], "--", lw=1.1, color="#444444", zorder=2)
ax2.set_xlabel("Batch-removal score", fontsize=8)
ax2.set_ylabel("Biological-conservation score", fontsize=8)
for s in ("top", "right"): ax2.spines[s].set_visible(False)
ax2.grid(ls=(0, (2, 2)), lw=0.5, color="#DCDCDC", zorder=0)
ax2.text(-0.16, 1.04, "b", transform=ax2.transAxes, fontsize=11, fontweight="bold")

fig.savefig(f"{FIG}/fig5_weight_pareto.png", dpi=300, bbox_inches="tight", facecolor="white")
fig.savefig(f"{FIG}/fig5_weight_pareto.pdf", bbox_inches="tight", facecolor="white")
print("\nUPGRADE_ANALYSIS_DONE")
