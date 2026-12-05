import os, sys, json, numpy as np, pandas as pd, scanpy as sc, anndata as ad
from scipy import sparse

OUT = os.path.expanduser("~/research/bplus/data")
RES = os.path.expanduser("~/research/bplus/results")
os.makedirs(RES, exist_ok=True)
sc.settings.verbosity = 0

adata = ad.read_h5ad(f"{OUT}/cohort_raw.h5ad")
print("loaded", adata.shape)

# --- harmonise metadata ---
adata.obs["batch"] = adata.obs["dataset_id"].astype(str)
adata.obs["donor"] = adata.obs["donor_id"].astype(str)
adata.obs["cell_type"] = adata.obs["cell_type"].astype(str)
adata.obs["assay"] = adata.obs["assay"].astype(str)
adata.obs["platform"] = adata.obs["assay"].str.contains("5'").map({True: "10x_5v1", False: "10x_3v3"})

# gene symbols for mitochondrial QC
if "feature_name" in adata.var.columns:
    adata.var["symbol"] = adata.var["feature_name"].astype(str)
else:
    adata.var["symbol"] = adata.var_names.astype(str)
adata.var["mt"] = adata.var["symbol"].str.upper().str.startswith("MT-")
print("mt genes:", int(adata.var["mt"].sum()))

# --- QC (pre-registered thresholds) ---
adata.var["mt"] = adata.var["symbol"].str.upper().str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True, percent_top=None, log1p=False)
keep = (adata.obs["n_genes_by_counts"] >= 200) & (adata.obs["pct_counts_mt"] <= 20.0)
print("QC keep %d / %d" % (keep.sum(), adata.n_obs))
adata = adata[keep].copy()
adata.layers["counts"] = adata.X.copy()

# --- two subsample tiers (pre-registered: 50% and 100%) ---
rng = np.random.default_rng(0)
n = adata.n_obs
idx50 = np.sort(rng.choice(n, size=int(n * 0.5), replace=False))
tiers = {"t50": idx50, "t100": np.arange(n)}

meta = {"n_cells_after_qc": int(n), "tiers": {}}
for name, idx in tiers.items():
    a = adata[idx].copy()
    sc.pp.normalize_total(a, target_sum=1e4)
    sc.pp.log1p(a)
    sc.pp.highly_variable_genes(a, n_top_genes=3000, batch_key="batch")
    a = a[:, a.var["highly_variable"]].copy()
    a.write_h5ad(f"{OUT}/prep_{name}.h5ad")
    meta["tiers"][name] = {"n_cells": int(a.n_obs), "n_genes": int(a.n_vars),
                           "batches": a.obs["batch"].value_counts().to_dict()}
    print(name, a.shape, "batches", a.obs["batch"].nunique(), "celltypes", a.obs["cell_type"].nunique())

json.dump(meta, open(f"{RES}/prep_meta.json", "w"), indent=1, default=str)
print("PREP_DONE")
