"""scANVI label-use fairness analysis.

scANVI is trained with the same cell-type labels that the biological-conservation
metrics (cLISI, cell-type ASW, ARI) are computed against. Its biological score is
therefore partly definitional. We separate the ranking into:
  - label-FREE component: iLISI and batch ASW (never use cell-type labels)
  - label-DEPENDENT component: cLISI, cell-type ASW, ARI (use the training labels)
and report where scANVI sits in each, plus the supervision gain over scVI.
"""
import os, json, numpy as np, pandas as pd

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
LABEL_FREE = ["iLISI", "batch_ASW"]
LABEL_DEP = ["cLISI", "celltype_ASW", "ARI"]
df = pd.read_csv(f"{RES}/runs_normalised.csv")

def norm(s):
    lo, hi = s.min(), s.max()
    return s if hi - lo < 1e-12 else (s - lo) / (hi - lo)

means = df.groupby("method")[LABEL_FREE + LABEL_DEP].mean()
lf = means[LABEL_FREE].apply(norm).mean(axis=1)
ld = means[LABEL_DEP].apply(norm).mean(axis=1)

out = pd.DataFrame({"label_free_score": lf.round(4), "label_dependent_score": ld.round(4)})
out["rank_label_free"] = out["label_free_score"].rank(ascending=False).astype(int)
out["rank_label_dependent"] = out["label_dependent_score"].rank(ascending=False).astype(int)
out["rank_shift"] = out["rank_label_free"] - out["rank_label_dependent"]

res = {"per_method": out.reset_index().to_dict("records")}
if "scanvi" in means.index and "scvi" in means.index:
    res["supervision_gain"] = {
        "bio_metrics": {m: round(float(means.loc["scanvi", m] - means.loc["scvi", m]), 4)
                        for m in LABEL_DEP},
        "batch_metrics": {m: round(float(means.loc["scanvi", m] - means.loc["scvi", m]), 4)
                          for m in LABEL_FREE},
    }
    res["scanvi_better_on_label_free"] = bool(lf["scanvi"] > lf["scvi"])
    res["scanvi_better_on_label_dependent"] = bool(ld["scanvi"] > ld["scvi"])

json.dump(res, open(f"{RES}/scanvi_fairness.json", "w"), indent=1)
print(out.to_string())
if "supervision_gain" in res:
    print("\nsupervision gain (scANVI - scVI):")
    print("  bio metrics  :", res["supervision_gain"]["bio_metrics"])
    print("  batch metrics:", res["supervision_gain"]["batch_metrics"])
    print("  scANVI better on label-free     :", res["scanvi_better_on_label_free"])
    print("  scANVI better on label-dependent:", res["scanvi_better_on_label_dependent"])
print("FAIRNESS_DONE")
