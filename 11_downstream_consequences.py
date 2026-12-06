"""Do changes in the composite champion accompany changes in biological conclusions?

Recomputes the five integrations at t100 / seed 0 ONLY to recover embeddings that were
not saved during the main experiment. Same design, same seed, same preprocessing: this is
recomputation, not a new experimental condition. Embeddings are written to disk so that no
further recomputation is needed.

Reaouts per (cohort, method):
  1. per-cell-type silhouette width          (separation of each type)
  2. per-cell-type kNN purity (k = 15)       (local neighbourhood identity)
  3. Leiden recovery of each type            (is the type recovered as its own cluster?)
  4. held-out label transfer                 (downstream annotation accuracy per type)
Rare types are those below 2% of the cohort.
"""
import os, sys, json, importlib.util, numpy as np, pandas as pd, scanpy as sc, anndata as ad
from sklearn.neighbors import NearestNeighbors, KNeighborsClassifier
from sklearn.metrics import silhouette_samples, f1_score, accuracy_score
from sklearn.model_selection import train_test_split

HERE = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("integrate_mod", os.path.join(HERE, "02_integrate.py"))
mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod)
integrate = mod.integrate

DATA = os.path.expanduser("~/research/bplus/data")
RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
SUFFIX = os.environ.get("BPLUS_SUFFIX", "")
SEED = 0
K = 15
os.makedirs(RES, exist_ok=True)

a = ad.read_h5ad(f"{DATA}/prep_{SUFFIX}t100.h5ad")
labels = a.obs["cell_type"].astype(str).to_numpy()
types = sorted(set(labels))
frac = pd.Series(labels).value_counts(normalize=True)
rare = [t for t in types if frac[t] < 0.02]
print("cohort:", a.shape, "| types:", len(types), "| rare(<2%):", len(rare), flush=True)

rows_type, rows_sum = [], []
for method in ["unintegrated", "combat", "harmony", "scvi", "scanvi"]:
    b = a.copy()
    if method in ("scvi", "scanvi"):
        import scvi
        scvi.model.SCVI.setup_anndata(b, layer="counts", batch_key="batch", labels_key="cell_type")
    rep = integrate(b, method, SEED)
    emb = np.asarray(b.obsm[rep], dtype=np.float32)
    np.save(f"{RES}/emb_{method}.npy", emb)

    # 1 per-type silhouette
    sil = silhouette_samples(emb, labels, metric="euclidean")
    # 2 kNN purity
    nn = NearestNeighbors(n_neighbors=K + 1).fit(emb)
    idx = nn.kneighbors(emb, return_distance=False)[:, 1:]
    purity = (labels[idx] == labels[:, None]).mean(axis=1)
    # 3 Leiden recovery
    b.obsm["X_emb"] = emb
    sc.pp.neighbors(b, use_rep="X_emb", n_neighbors=K)
    sc.tl.leiden(b, resolution=1.0, key_added="leiden", flavor="igraph", n_iterations=2, random_state=0)
    cl = b.obs["leiden"].astype(str).to_numpy()
    # 4 held-out label transfer
    tr, te = train_test_split(np.arange(len(labels)), test_size=0.5, random_state=0, stratify=labels)
    clf = KNeighborsClassifier(n_neighbors=K).fit(emb[tr], labels[tr])
    pred = clf.predict(emb[te])

    for t in types:
        m = labels == t
        # best cluster F1 for this type
        best_f1, best_cl = 0.0, None
        for c in set(cl):
            cm = cl == c
            tp = int((cm & m).sum())
            if tp == 0: continue
            prec = tp / cm.sum(); rec = tp / m.sum()
            f1 = 2 * prec * rec / (prec + rec) if (prec + rec) > 0 else 0.0
            if f1 > best_f1: best_f1, best_cl = f1, c
        te_mask = m[te]
        acc_t = float((pred[te_mask] == t).mean()) if te_mask.sum() else np.nan
        rows_type.append({"method": method, "cell_type": t, "n_cells": int(m.sum()),
                          "fraction": round(float(frac[t]), 5), "is_rare": bool(frac[t] < 0.02),
                          "silhouette": round(float(sil[m].mean()), 4),
                          "knn_purity": round(float(purity[m].mean()), 4),
                          "best_cluster_f1": round(best_f1, 4), "best_cluster": best_cl,
                          "transfer_accuracy": round(acc_t, 4) if acc_t == acc_t else None})
    macro_f1 = float(f1_score(labels[te], pred, average="macro"))
    rare_te = np.isin(labels[te], rare)
    rows_sum.append({"method": method,
                     "mean_silhouette": round(float(sil.mean()), 4),
                     "mean_knn_purity": round(float(purity.mean()), 4),
                     "n_clusters": int(len(set(cl))),
                     "types_recovered_f1_ge_0.5": int(sum(1 for r in rows_type
                         if r["method"] == method and r["best_cluster_f1"] >= 0.5)),
                     "rare_types_recovered": int(sum(1 for r in rows_type
                         if r["method"] == method and r["is_rare"] and r["best_cluster_f1"] >= 0.5)),
                     "n_rare_types": len(rare),
                     "transfer_macro_f1": round(macro_f1, 4),
                     "transfer_accuracy": round(float(accuracy_score(labels[te], pred)), 4),
                     "transfer_rare_macro_f1": round(float(f1_score(labels[te][rare_te], pred[rare_te],
                         average="macro")), 4) if rare_te.sum() else None})
    print("done", method, rows_sum[-1], flush=True)

pd.DataFrame(rows_type).to_csv(f"{RES}/downstream_by_type.csv", index=False)
pd.DataFrame(rows_sum).to_csv(f"{RES}/downstream_summary.csv", index=False)
json.dump({"cohort": os.path.basename(RES), "n_cells": int(a.n_obs), "types": types,
           "rare_types": rare, "summary": rows_sum},
          open(f"{RES}/downstream.json", "w"), indent=1, default=str)
print("DOWNSTREAM_DONE")