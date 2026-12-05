. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
python - <<'PY'
import warnings, numpy as np, scanpy as sc, anndata as ad
warnings.filterwarnings("ignore")
import harmonypy as hm
a = sc.datasets.pbmc3k()
a.var["symbol"] = a.var_names.astype(str)
sc.pp.filter_cells(a, min_genes=200)
sc.pp.normalize_total(a, target_sum=1e4); sc.pp.log1p(a)
sc.pp.highly_variable_genes(a, n_top_genes=800)
a = a[:, a.var["highly_variable"]].copy()
a.obs["batch"] = np.random.default_rng(0).choice(["b1","b2","b3"], size=a.n_obs)
sc.tl.pca(a, n_comps=50)
ho = hm.run_harmony(a.obsm["X_pca"], a.obs, "batch", max_iter_harmony=5, verbose=False)
print("type", type(ho))
print("attrs", [x for x in dir(ho) if not x.startswith("_")][:20])
Z = ho.Z_corr
print("Z_corr type", type(Z), "shape", np.asarray(Z).shape, "n_obs", a.n_obs, "n_pcs", a.obsm["X_pca"].shape)
PY