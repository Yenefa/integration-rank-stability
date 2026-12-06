"""Cell-type-stratified iLISI diagnostic.

Question: does iLISI = 0 in the kidney cohort indicate a failure of the metric
(batch is confounded with cell-type composition) or a genuine absence of batch mixing?

For each cell type we recompute iLISI on a neighbourhood graph built WITHIN that cell type.
If within-cell-type iLISI is high while global iLISI is ~0, the global value is an artefact
of composition imbalance rather than evidence that the method failed to mix the batches.
"""
import os, json, numpy as np, pandas as pd, scanpy as sc, anndata as ad
from sklearn.neighbors import NearestNeighbors

DATA = os.path.expanduser("~/research/bplus/data")
RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
SUFFIX = os.environ.get("BPLUS_SUFFIX", "")
K = 90

def lisi_scores(emb, labels, k=K):
    n = len(labels)
    k_eff = min(k, n - 1)
    if k_eff < 1:
        return np.array([])
    nn = NearestNeighbors(n_neighbors=k_eff + 1).fit(emb)
    idx = nn.kneighbors(emb, return_distance=False)[:, 1:]
    cats = pd.Categorical(labels)
    codes = cats.codes
    ncat = len(cats.categories)
    out = np.empty(n)
    for i in range(n):
        counts = np.bincount(codes[idx[i]], minlength=ncat)
        p = counts / counts.sum()
        s = (p ** 2).sum()
        out[i] = 1.0 / s if s > 0 else np.nan
    return out

def ilisi(emb, labels):
    s = lisi_scores(emb, labels)
    if len(s) == 0:
        return np.nan
    return float(np.nanmedian(s))

def normalised(ilisi_val, n_batches):
    return float((ilisi_val - 1) / (n_batches - 1)) if n_batches > 1 else np.nan

a = ad.read_h5ad(f"{DATA}/prep_{SUFFIX}t100.h5ad")
print("cohort:", a.shape, "batches:", a.obs["batch"].nunique(), flush=True)

methods = {}
sc.tl.pca(a, n_comps=50, svd_solver="arpack")
methods["unintegrated"] = a.obsm["X_pca"].copy()
import harmonypy as hm
ho = hm.run_harmony(a.obsm["X_pca"], a.obs, "batch", max_iter_harmony=20, verbose=False)
Z = np.asarray(ho.Z_corr)
if Z.shape[0] != a.n_obs: Z = Z.T
methods["harmony"] = Z

rows = []
n_batches = a.obs["batch"].nunique()
for name, emb in methods.items():
    g = ilisi(emb, a.obs["batch"].astype(str).to_numpy())
    rows.append({"method": name, "scope": "global", "cell_type": "(all)",
                 "n_cells": int(a.n_obs), "iLISI": round(g, 4),
                 "iLISI_norm": round(normalised(g, n_batches), 4)})
    for ct, sub in a.obs.groupby("cell_type", observed=True):
        mask = (a.obs["cell_type"] == ct).to_numpy()
        if mask.sum() < 100: continue
        batches_here = a.obs.loc[mask, "batch"].astype(str)
        if batches_here.nunique() < 2: continue
        v = ilisi(emb[mask], batches_here.to_numpy())
        rows.append({"method": name, "scope": "within_cell_type", "cell_type": str(ct),
                     "n_cells": int(mask.sum()), "iLISI": round(v, 4),
                     "iLISI_norm": round(normalised(v, n_batches), 4),
                     "batch_counts": batches_here.value_counts().to_dict()})

res = pd.DataFrame(rows)
res.to_csv(f"{RES}/cilisi_diagnostic.csv", index=False)
print(res.to_string(index=False))

print("\n=== composition of batches across cell types ===")
print(pd.crosstab(a.obs["batch"], a.obs["cell_type"]).to_string())

summary = {"global": res[res.scope == "global"].to_dict("records"),
           "within_cell_type": res[res.scope == "within_cell_type"].to_dict("records")}
json.dump(summary, open(f"{RES}/cilisi_diagnostic.json", "w"), indent=1, default=str)
print("\nCILISI_DONE")
