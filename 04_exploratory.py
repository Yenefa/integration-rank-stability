import os, json, itertools, numpy as np, pandas as pd
RES = os.path.expanduser("~/research/bplus/results")
df = pd.read_csv(f"{RES}/runs_normalised.csv")
raw = pd.read_csv(f"{RES}/runs.csv")
M = ["iLISI","batch_ASW","cLISI","celltype_ASW","ARI"]

print("=== raw metric means by method (mean +/- sd over 6 runs) ===")
print(raw.groupby("method")[M].agg(["mean","std"]).round(3).to_string())

print("\n=== H1 check: batch mixing (iLISI, batch_ASW) ===")
print(raw.groupby("method")[["iLISI","batch_ASW"]].mean().round(3).sort_values("iLISI", ascending=False).to_string())

# --- D2 exploratory 1: composite without the two silhouette metrics ---
n = df.copy()
keep_b = ["iLISI"]; keep_bio = ["cLISI","ARI"]
n["batch_noasw"] = n[keep_b].mean(axis=1)
n["bio_noasw"] = n[keep_bio].mean(axis=1)
n["overall_noasw"] = 0.4*n["batch_noasw"] + 0.6*n["bio_noasw"]
print("\n=== D2-1: composite WITHOUT silhouette metrics ===")
print(n.groupby("method")["overall_noasw"].agg(["mean","std"]).sort_values("mean", ascending=False).round(3).to_string())

# --- D2 exploratory 2: pairwise rank inversions across metrics ---
avg = raw.groupby("method")[M].mean()
ranks = avg.rank(ascending=False)
pairs = list(itertools.combinations(avg.index, 2))
inv = 0; total = 0; detail = []
for a, b in pairs:
    for m in M:
        total += 1
        if (ranks.loc[a, m] - ranks.loc[b, m]) * (ranks.loc[a, M[0]] - ranks.loc[b, M[0]]) < 0:
            inv += 1
            detail.append((a, b, m))
print("\n=== D2-2: pairwise order inversions ===")
print("pairs x metrics =", total, "| inversions vs iLISI baseline:", inv, "| rate %.1f%%" % (100*inv/total))
print("examples:", detail[:8])

# seed spread for stochastic methods
print("\n=== seed spread (max-min across seeds, per tier) ===")
for meth in ["scvi","scanvi"]:
    for tier in ["t50","t100"]:
        s = raw[(raw["method"]==meth) & (raw["tier"]==tier)]["iLISI"]
        print(f"  {meth} {tier}: iLISI range {s.min():.3f}-{s.max():.3f} (spread {s.max()-s.min():.3f})")
