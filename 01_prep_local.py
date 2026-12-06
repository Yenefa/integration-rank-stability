import os, json, glob, numpy as np, pandas as pd, scanpy as sc, anndata as ad

DATA = os.path.expanduser("~/research/bplus/data")
RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
SUFFIX = os.environ.get("BPLUS_SUFFIX", "")
os.makedirs(RES, exist_ok=True)
sc.settings.verbosity = 0

ALL_TAGS = {"b3a5a10f": "BM_leukemic", "cd4c96bb": "BM_healthy",
            "5b25a46f": "PBMC_longitudinal", "3241c34f": "PBMC_crosssectional",
            "9df60c57": "KIDNEY_A", "9ea768a2": "KIDNEY_B",
            "dc30c3ec": "BRAIN_WM", "44882825": "TONSIL"}
_only = os.environ.get("BPLUS_TAGS")
TAGS = {k: v for k, v in ALL_TAGS.items() if (_only is None or k in _only.split(","))}
print("using datasets:", list(TAGS.values()), flush=True)

files = [f for f in sorted(glob.glob(f"{DATA}/*.h5ad")) if any(t in os.path.basename(f) for t in TAGS)]
print("files:", [os.path.basename(f) for f in files], flush=True)

parts = []
for f in files:
    tag = [t for t in TAGS if t in os.path.basename(f)][0]
    try:
        a = ad.read_h5ad(f)
    except Exception as err:
        print(f"  SKIP {TAGS[tag]}: unreadable ({type(err).__name__})", flush=True)
        continue
    a.obs["dataset"] = TAGS[tag]
    a.obs["donor"] = a.obs["donor_id"].astype(str) if "donor_id" in a.obs else "unknown"
    a.obs["cell_type"] = a.obs["cell_type"].astype(str)
    a.obs["assay"] = a.obs["assay"].astype(str) if "assay" in a.obs else "unknown"
    if "feature_name" in a.var.columns:
        a.var_names = a.var["feature_name"].astype(str).values
    a.var_names_make_unique()
    parts.append(a)
    print(f"  {TAGS[tag]}: {a.shape}", flush=True)

n_ds = len(parts)
# batch axis: dataset when >=2 datasets are available, otherwise donor.
# BPLUS_BATCH_AXIS=donor forces the donor axis on the same cells (batch-definition experiment).
batch_col = os.environ.get("BPLUS_BATCH_AXIS") or ("dataset" if n_ds >= 2 else "donor")
# per-dataset cell cap; the locked validation protocol allows a single-dataset cohort
# to keep all cells (BPLUS_MAX_PER_DS=0 means "no cap")
MAX_PER_DS = int(os.environ.get("BPLUS_MAX_PER_DS", "8000")) or 10 ** 9
print("batch axis:", batch_col, flush=True)

# cell-type filter: >=2 datasets if cross-cohort, otherwise >=1% of cohort
obs = pd.concat([p.obs[["dataset", "cell_type"]] for p in parts], ignore_index=True)
ct_ds = obs.groupby("cell_type")["dataset"].nunique()
ct_share = obs["cell_type"].value_counts(normalize=True)
if n_ds >= 2:
    keep_ct = set(ct for ct in ct_share.index if ct_ds[ct] >= 2 and ct_share[ct] >= 0.01)
else:
    keep_ct = set(ct for ct in ct_share.index if ct_share[ct] >= 0.01)
print("cell types kept:", len(keep_ct), "/", len(ct_share), flush=True)
parts = [p[p.obs["cell_type"].isin(keep_ct)].copy() for p in parts]

common = set(parts[0].var_names)
for p in parts[1:]:
    common &= set(p.var_names)
common = sorted(common)
print("common genes:", len(common), flush=True)
parts = [p[:, common].copy() for p in parts]

rng = np.random.default_rng(0)
sampled = []
for p in parts:
    n = min(MAX_PER_DS, p.n_obs)
    idx = np.sort(rng.choice(p.n_obs, size=n, replace=False))
    sampled.append(p[idx].copy())
adata = ad.concat(sampled, join="inner", label=None)
adata.obs_names_make_unique()
adata.obs["batch"] = adata.obs[batch_col].astype(str)
print("cohort:", adata.shape, flush=True)
print(adata.obs["batch"].value_counts().to_string(), flush=True)

adata.var["mt"] = adata.var_names.str.upper().str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True, percent_top=None, log1p=False)
# QC thresholds scale with panel size (deviation D4): a fixed 200-gene floor removes
# almost every cell on a 458-gene targeted panel. Floor = max(50, 10% of panel genes).
min_genes = min(200, max(50, int(0.10 * adata.n_vars)))
print("QC floor: n_genes >=", min_genes, flush=True)
keep = (adata.obs["n_genes_by_counts"] >= min_genes) & (adata.obs["pct_counts_mt"] <= 20.0)
print("QC keep %d / %d" % (keep.sum(), adata.n_obs), flush=True)
adata = adata[keep].copy()
adata.layers["counts"] = adata.X.copy()

n = adata.n_obs
idx50 = np.sort(np.random.default_rng(0).choice(n, size=int(n * 0.5), replace=False))
tiers = {"t50": idx50, "t100": np.arange(n)}
n_hvg = min(3000, adata.n_vars)
meta = {"batch_axis": batch_col, "n_datasets": n_ds, "n_cells_after_qc": int(n),
        "n_genes_total": int(adata.n_vars), "n_hvg": int(n_hvg),
        "batches": adata.obs["batch"].value_counts().to_dict(), "tiers": {}}
for name, idx in tiers.items():
    a = adata[idx].copy()
    sc.pp.normalize_total(a, target_sum=1e4)
    sc.pp.log1p(a)
    if n_hvg < a.n_vars:
        sc.pp.highly_variable_genes(a, n_top_genes=n_hvg, batch_key="batch")
        a = a[:, a.var["highly_variable"]].copy()
    a.write_h5ad(f"{DATA}/prep_{SUFFIX}{name}.h5ad")
    meta["tiers"][name] = {"n_cells": int(a.n_obs), "n_genes": int(a.n_vars),
                           "batches": a.obs["batch"].value_counts().to_dict(),
                           "donors": int(a.obs["donor"].nunique()),
                           "cell_types": int(a.obs["cell_type"].nunique())}
    print(name, a.shape, "batches", a.obs["batch"].nunique(),
          "donors", a.obs["donor"].nunique(), "ct", a.obs["cell_type"].nunique(), flush=True)

json.dump(meta, open(f"{RES}/prep_meta.json", "w"), indent=1, default=str)
print("PREP_DONE")
