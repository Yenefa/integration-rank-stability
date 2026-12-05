import sys, warnings, numpy as np, scanpy as sc, anndata as ad, torch
warnings.filterwarnings("ignore")
sys.path.insert(0, "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus")
import importlib.util
spec = importlib.util.spec_from_file_location("integ", "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/02_integrate.py")
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
import scvi

a = sc.datasets.pbmc3k()
a.var["symbol"] = a.var_names.astype(str)
sc.pp.pca(a, n_comps=30); sc.pp.neighbors(a); sc.tl.leiden(a, resolution=0.5, key_added="cell_type")
a.obs["cell_type"] = a.obs["cell_type"].astype(str)
a.obs["batch"] = np.random.default_rng(0).choice(["b1","b2","b3"], size=a.n_obs)
a.layers["counts"] = a.X.copy()
sc.pp.filter_cells(a, min_genes=200)
sc.pp.normalize_total(a, target_sum=1e4); sc.pp.log1p(a)
sc.pp.highly_variable_genes(a, n_top_genes=800, batch_key="batch")
a = a[:, a.var["highly_variable"]].copy()
a.X = a.layers["counts"].copy()
print("smoke data", a.shape, "batches", a.obs["batch"].nunique())

for method in ["unintegrated","combat","harmony","scvi","scanvi"]:
    b = a.copy()
    if method in ("scvi","scanvi"):
        scvi.model.SCVI.setup_anndata(b, layer="counts", batch_key="batch", labels_key="cell_type")
    try:
        rep = mod.integrate(b, method, 0)
        met = mod.evaluate(b, rep)
        print("OK", method, {k: round(v,3) for k,v in met.items()})
    except Exception as e:
        import traceback; traceback.print_exc()
        print("FAIL", method, type(e).__name__, e)
print("SMOKE_DONE")