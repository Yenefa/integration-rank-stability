import os, sys, json, time, warnings, numpy as np, pandas as pd, scanpy as sc, anndata as ad, torch
warnings.filterwarnings("ignore")
import scvi, harmonypy as hm
from scib import metrics as sm

OUT = os.path.expanduser("~/research/bplus/data")
RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
SUFFIX = os.environ.get("BPLUS_SUFFIX", "")
CSV = f"{RES}/runs.csv"
os.makedirs(RES, exist_ok=True)

METHODS = ["unintegrated", "combat", "harmony", "scvi", "scanvi"]
SEEDS = [0, 1, 2]
TIERS = ["t50", "t100"]

def log(*a): print(*a, flush=True)

def integrate(a, method, seed):
    sc.settings.seed = seed
    scvi.settings.seed = seed
    if method == "unintegrated":
        sc.tl.pca(a, n_comps=50, svd_solver="arpack")
        return "X_pca"
    if method == "combat":
        b = a.copy()
        sc.pp.combat(b, key="batch")
        sc.tl.pca(b, n_comps=50, svd_solver="arpack")
        a.obsm["X_emb"] = b.obsm["X_pca"]
        return "X_emb"
    if method == "harmony":
        sc.tl.pca(a, n_comps=50, svd_solver="arpack")
        ho = hm.run_harmony(a.obsm["X_pca"], a.obs, "batch", max_iter_harmony=20, verbose=False)
        Z = np.asarray(ho.Z_corr)
        if Z.shape[0] != a.n_obs:          # harmonypy returns (cells, pcs); transpose only if needed
            Z = Z.T
        assert Z.shape[0] == a.n_obs, f"harmony shape mismatch {Z.shape} vs {a.n_obs}"
        a.obsm["X_emb"] = Z
        return "X_emb"
    if method in ("scvi", "scanvi"):
        m = scvi.model.SCVI(a, n_layers=2, n_latent=30, n_hidden=128, dropout_rate=0.1)
        m.train(max_epochs=400, early_stopping=True, accelerator="gpu" if torch.cuda.is_available() else "cpu",
                enable_progress_bar=False, plan_kwargs={"lr": 1e-3})
        if method == "scanvi":
            sm_ = scvi.model.SCANVI.from_scvi_model(m, unlabeled_category="unknown", labels_key="cell_type")
            sm_.train(max_epochs=100, accelerator="gpu" if torch.cuda.is_available() else "cpu",
                      enable_progress_bar=False)
            a.obsm["X_emb"] = sm_.get_latent_representation()
        else:
            a.obsm["X_emb"] = m.get_latent_representation()
        return "X_emb"
    raise ValueError(method)

def evaluate(a, rep):
    sc.pp.neighbors(a, use_rep=rep, n_neighbors=15)
    sc.tl.leiden(a, resolution=1.0, key_added="leiden", flavor="igraph", n_iterations=2, random_state=0)
    res = {}
    res["iLISI"] = float(sm.ilisi_graph(a, batch_key="batch", type_="embed", use_rep=rep, verbose=False))
    res["cLISI"] = float(sm.clisi_graph(a, label_key="cell_type", type_="embed", use_rep=rep, batch_key="batch", verbose=False))
    res["batch_ASW"] = float(sm.silhouette_batch(a, batch_key="batch", label_key="cell_type", embed=rep, verbose=False))
    res["celltype_ASW"] = float(sm.silhouette(a, label_key="cell_type", embed=rep))
    res["ARI"] = float(sm.ari(a, cluster_key="leiden", label_key="cell_type"))
    return res

def main():
    rows = []
    if os.path.exists(CSV):
        rows = pd.read_csv(CSV).to_dict("records")
    done = {(r["tier"], r["method"], r["seed"]) for r in rows}

    for tier in TIERS:
        for method in METHODS:
            for seed in SEEDS:
                key = (tier, method, seed)
                if key in done:
                    log("skip (done)", key); continue
                t0 = time.time()
                a = ad.read_h5ad(f"{OUT}/prep_{SUFFIX}{tier}.h5ad")
                # X stays log-normalised (ComBat/Harmony/PCA); scVI reads raw counts from layers["counts"]
                if method in ("scvi", "scanvi"):
                    scvi.model.SCVI.setup_anndata(a, layer="counts", batch_key="batch", labels_key="cell_type")
                rep = integrate(a, method, seed)
                met = evaluate(a, rep)
                row = dict(tier=tier, method=method, seed=seed, n_cells=int(a.n_obs),
                           seconds=round(time.time() - t0, 1), **met)
                rows.append(row)
                pd.DataFrame(rows).to_csv(CSV, index=False)
                log("DONE", tier, method, seed, {k: round(v, 3) for k, v in met.items()}, f"{row['seconds']}s")
                del a
                import gc; gc.collect()

    log("ALL_RUNS_DONE", len(rows))

if __name__ == "__main__":
    main()