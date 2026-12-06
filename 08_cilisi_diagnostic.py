"""Cell-type-stratified iLISI diagnostic with null controls and neighbourhood sensitivity.

Purpose: distinguish genuine non-mixing from an evaluation artefact in the kidney cohort.

Diagnostics added (2026-12-06):
  1. per-cell-type batch composition
  2. iLISI recomputed on neighbourhood graphs built WITHIN each cell type
  3. neighbourhood-size sensitivity (k = 30, 60, 90, 150)
  4. permutation control: batch labels shuffled WITHIN each cell type, giving the
     iLISI expected if the batches mixed as well as the cell-type composition allows
  5. unconditional permutation: batch labels shuffled globally

If the observed value is far below the within-cell-type permutation null, the batches are
genuinely separated in the embedding. If it is close to the null, the metric is saturated
by composition. The two are reported separately; no causal claim is made.
"""
import os, json, numpy as np, pandas as pd, scanpy as sc, anndata as ad
from sklearn.neighbors import NearestNeighbors

DATA = os.path.expanduser("~/research/bplus/data")
RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
SUFFIX = os.environ.get("BPLUS_SUFFIX", "")
KS = [30, 60, 90, 150]
N_PERM = 20
rng = np.random.default_rng(0)


def lisi_scores(emb, labels, k):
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


def ilisi(emb, labels, k=90):
    s = lisi_scores(emb, labels, k)
    return float(np.nanmedian(s)) if len(s) else np.nan


def norm(v, nb):
    return float((v - 1) / (nb - 1)) if nb > 1 else np.nan


a = ad.read_h5ad(f"{DATA}/prep_{SUFFIX}t100.h5ad")
nb = a.obs["batch"].nunique()
batch = a.obs["batch"].astype(str).to_numpy()
ctype = a.obs["cell_type"].astype(str).to_numpy()
print("cohort:", a.shape, "| batches:", nb, "| cell types:", len(set(ctype)), flush=True)

sc.tl.pca(a, n_comps=50, svd_solver="arpack")
embs = {"unintegrated": a.obsm["X_pca"].copy()}
import harmonypy as hm
ho = hm.run_harmony(a.obsm["X_pca"], a.obs, "batch", max_iter_harmony=20, verbose=False)
Z = np.asarray(ho.Z_corr)
if Z.shape[0] != a.n_obs:
    Z = Z.T
embs["harmony"] = Z

rows = []
for name, emb in embs.items():
    # global, across neighbourhood sizes
    for k in KS:
        v = ilisi(emb, batch, k)
        rows.append({"method": name, "scope": "global", "cell_type": "(all)",
                     "k": k, "iLISI": round(v, 4), "iLISI_norm": round(norm(v, nb), 4)})
    # within cell type
    for ct in sorted(set(ctype)):
        mask = ctype == ct
        if mask.sum() < 100:
            continue
        b_here = batch[mask]
        if len(set(b_here)) < 2:
            continue
        v = ilisi(emb[mask], b_here, 90)
        rows.append({"method": name, "scope": "within_cell_type", "cell_type": ct,
                     "k": 90, "iLISI": round(v, 4), "iLISI_norm": round(norm(v, nb), 4),
                     "batch_counts": str(pd.Series(b_here).value_counts().to_dict())})
    # permutation controls at k = 90
    obs_global = ilisi(emb, batch, 90)
    perm_global = []
    perm_within = []
    for _ in range(N_PERM):
        perm_global.append(ilisi(emb, rng.permutation(batch), 90))
        shuffled = batch.copy()
        for ct in set(ctype):
            m = np.where(ctype == ct)[0]
            shuffled[m] = rng.permutation(shuffled[m])
        perm_within.append(ilisi(emb, shuffled, 90))
    rows.append({"method": name, "scope": "null_global_permutation", "cell_type": "(all)",
                 "k": 90, "iLISI": round(float(np.mean(perm_global)), 4),
                 "iLISI_norm": round(norm(float(np.mean(perm_global)), nb), 4),
                 "sd": round(float(np.std(perm_global)), 4)})
    rows.append({"method": name, "scope": "null_within_cell_type_permutation", "cell_type": "(all)",
                 "k": 90, "iLISI": round(float(np.mean(perm_within)), 4),
                 "iLISI_norm": round(norm(float(np.mean(perm_within)), nb), 4),
                 "sd": round(float(np.std(perm_within)), 4)})
    rows.append({"method": name, "scope": "observed_global", "cell_type": "(all)",
                 "k": 90, "iLISI": round(obs_global, 4),
                 "iLISI_norm": round(norm(obs_global, nb), 4)})

res = pd.DataFrame(rows)
res.to_csv(f"{RES}/cilisi_diagnostic.csv", index=False)

print("\n=== neighbourhood-size sensitivity (global) ===")
print(res[res.scope == "global"].pivot_table(index="method", columns="k",
                                             values="iLISI_norm").round(4).to_string())
print("\n=== within cell type (k=90) ===")
print(res[res.scope == "within_cell_type"][["method", "cell_type", "iLISI", "iLISI_norm"]].to_string(index=False))
print("\n=== observed vs permutation nulls (k=90) ===")
print(res[res.scope.isin(["observed_global", "null_global_permutation",
                          "null_within_cell_type_permutation"])][
    ["method", "scope", "iLISI", "iLISI_norm", "sd"]].to_string(index=False))
print("\n=== batch composition per cell type ===")
print(pd.crosstab(a.obs["batch"], a.obs["cell_type"]).to_string())

json.dump({"rows": res.to_dict("records"),
           "batch_composition": pd.crosstab(a.obs["batch"], a.obs["cell_type"]).to_dict()},
          open(f"{RES}/cilisi_diagnostic.json", "w"), indent=1, default=str)
print("\nCILISI_DONE")
