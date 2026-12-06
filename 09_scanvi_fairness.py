"""scANVI label-use fairness, with the metric classification corrected.

Metric classification (corrected 2026-12-06):
  LABEL-FREE            : iLISI
  LABEL-USING, BATCH    : batch_ASW   (scib silhouette_batch takes label_key=cell_type)
  LABEL-USING, BIOLOGY  : cLISI, celltype_ASW, ARI

The earlier version wrongly treated batch_ASW as label-free. Because only one metric is
label-free, there is no label-free composite; we report the iLISI-only ranking instead.

IMPORTANT: this analysis quantifies a *potential evaluation bias* arising from the fact
that scANVI is trained on the same labels used by four of the five metrics. It does not
establish that scANVI's advantage is caused by label leakage: no label-masking, held-out
label or controlled ablation experiment was run, so a causal claim is not supported.
"""
import os, json, numpy as np, pandas as pd

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
df = pd.read_csv(f"{RES}/runs_normalised.csv")
LABEL_FREE = ["iLISI"]
LABEL_USING_BATCH = ["batch_ASW"]
LABEL_USING_BIO = ["cLISI", "celltype_ASW", "ARI"]
ALL_M = LABEL_FREE + LABEL_USING_BATCH + LABEL_USING_BIO

means = df.groupby("method")[ALL_M].mean()


def zscore(s):
    sd = s.std(ddof=0)
    return (s - s.mean()) / sd if sd > 0 else s * 0


def rank_of(s):
    return s.rank(ascending=False).astype(int)


ilisi_rank = rank_of(means["iLISI"])
label_using_score = means[LABEL_USING_BATCH + LABEL_USING_BIO].apply(zscore).mean(axis=1)
label_using_rank = rank_of(label_using_score)

out = pd.DataFrame({
    "iLISI": means["iLISI"].round(4),
    "rank_iLISI_label_free": ilisi_rank,
    "label_using_score_z": label_using_score.round(4),
    "rank_label_using": label_using_rank,
    "rank_shift": ilisi_rank - label_using_rank,
})

res = {"classification": {"label_free": LABEL_FREE,
                          "label_using_batch": LABEL_USING_BATCH,
                          "label_using_biology": LABEL_USING_BIO},
       "per_method": out.reset_index().to_dict("records"),
       "causal_claim_supported": False,
       "interpretation_limit": ("No label-masking, held-out-label or controlled ablation "
                               "experiment was performed. These numbers quantify a potential "
                               "evaluation bias and a comparability limitation; they do not "
                               "establish that scANVI's advantage is caused by label leakage.")}

# rankings with and without scANVI
comp = pd.read_csv(f"{RES}/runs_normalised.csv")
overall = comp.groupby("method")["overall"].mean()
res["ranking_with_scanvi"] = overall.sort_values(ascending=False).round(4).to_dict()
res["ranking_without_scanvi"] = overall.drop(labels=[m for m in overall.index if m == "scanvi"],
                                             errors="ignore").sort_values(ascending=False).round(4).to_dict()

if "scanvi" in means.index and "scvi" in means.index:
    res["scanvi_minus_scvi"] = {m: round(float(means.loc["scanvi", m] - means.loc["scvi", m]), 4)
                                for m in ALL_M}
    res["scanvi_beats_scvi_on_label_free"] = bool(means.loc["scanvi", "iLISI"] > means.loc["scvi", "iLISI"])

json.dump(res, open(f"{RES}/scanvi_fairness.json", "w"), indent=1)
print("metric classification:", res["classification"])
print(out.to_string())
print("\nscANVI - scVI per metric:", res.get("scanvi_minus_scvi"))
print("scANVI beats scVI on the only label-free metric (iLISI):",
      res.get("scanvi_beats_scvi_on_label_free"))
print("\nranking with scANVI   :", res["ranking_with_scanvi"])
print("ranking without scANVI:", res["ranking_without_scanvi"])
print("FAIRNESS_DONE")
