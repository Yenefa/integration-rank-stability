"""Downstream consequences: champion switch versus label use.

For each cohort we separate two quantities that are easily conflated:
  (a) the spread among the four UNSUPERVISED methods (no label leakage possible),
  (b) the gap between scANVI and the unsupervised methods.
The first is what a champion switch among unsupervised methods can change;
the second is driven by supervision and is not a ranking effect.
"""
import os, json, pandas as pd, numpy as np

R = os.path.expanduser("~/research/bplus")
COHORTS = [("Bone marrow", "results"), ("Blood", "results_blood"), ("Tonsil", "results_tonsil")]
UNSUP = ["unintegrated", "combat", "harmony", "scvi"]
COLS = ["mean_silhouette", "mean_knn_purity", "types_recovered_f1_ge_0.5",
        "rare_types_recovered", "transfer_macro_f1", "transfer_accuracy", "transfer_rare_macro_f1"]
rows = []
for name, d in COHORTS:
    p = f"{R}/{d}/downstream_summary.csv"
    if not os.path.exists(p):
        print("skip", name); continue
    s = pd.read_csv(p).set_index("method")
    ri = json.load(open(f"{R}/{d}/rank_inversion_audit.json"))
    print(f"\n=== {name} ===")
    print("champion at w=0.4:", ri["winner_set_at_w_pre"], "| winner changes:", ri["winner_changes"])
    print(s[COLS].to_string())
    for c in COLS:
        u = s.loc[[m for m in UNSUP if m in s.index], c].astype(float)
        sup = float(s.loc["scanvi", c]) if "scanvi" in s.index else np.nan
        rows.append({"cohort": name, "readout": c,
                     "unsup_min": round(float(u.min()), 4), "unsup_max": round(float(u.max()), 4),
                     "unsup_spread": round(float(u.max() - u.min()), 4),
                     "scanvi": round(sup, 4),
                     "scanvi_minus_unsup_mean": round(float(sup - u.mean()), 4),
                     "gap_over_spread": round(float((sup - u.mean()) / (u.max() - u.min())), 2)
                                    if (u.max() - u.min()) > 0 else None})

dd = pd.DataFrame(rows)
dd.to_csv(f"{R}/downstream_supervision_split.csv", index=False)
print("\n=== unsupervised spread vs supervision gap ===")
print(dd.to_string(index=False))

# per-type detail for rare types
for name, d in COHORTS:
    p = f"{R}/{d}/downstream_by_type.csv"
    if not os.path.exists(p): continue
    t = pd.read_csv(p)
    rare = t[t.is_rare]
    if not len(rare): continue
    print(f"\n--- {name}: rare types ---")
    piv = rare.pivot_table(index="cell_type", columns="method",
                           values=["silhouette", "knn_purity", "best_cluster_f1", "transfer_accuracy"])
    print(piv.round(3).to_string())
print("\nSPLIT_DONE")