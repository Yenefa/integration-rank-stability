"""Task-specific readouts on saved embeddings (no new integration runs).

Three research tasks, each scored per method:
  T1  rare population identification   - mean best-cluster F1 over cell types below 2%
  T2  cell annotation at author resolution - held-out kNN label transfer using the
      author fine-grained labels (Cell_label / author_cell_type / author_cell_types /
      seurat_clusters), macro F1
  T3  disease-state preservation (brain only) - within MS donors, held-out recovery of
      lesion type (A / CA / CI / NAWM / RM) inside each cell type

T3 is measured only where the state variable varies WITHIN donors, so that it is not
confounded with the batch axis. In tonsil and in the bone-marrow and blood cohorts the
available condition variables are constant within donor and are therefore unusable here.
"""
import os, json, numpy as np, pandas as pd, anndata as ad
from sklearn.neighbors import NearestNeighbors, KNeighborsClassifier
from sklearn.metrics import f1_score
from sklearn.model_selection import train_test_split

R = os.path.expanduser("~/research/bplus")
DATA = os.path.expanduser("~/research/bplus/data")
K = 15
COHORTS = {
    "Bone marrow": ("results", "prep_t100.h5ad", "Cell_label"),
    "Blood": ("results_blood", "prep_blood_t100.h5ad", "seurat_clusters"),
    "Tonsil": ("results_tonsil", "prep_tonsil_t100.h5ad", "author_cell_type"),
    "Brain": ("results_brain", "prep_brain_t100.h5ad", "author_cell_types"),
}
METHODS = ["unintegrated", "combat", "harmony", "scvi", "scanvi"]

rows = []
for cohort, (rdir, h5, fine_col) in COHORTS.items():
    emb_dir = f"{R}/{rdir}"
    if not os.path.exists(f"{emb_dir}/emb_scanvi.npy"):
        print("skip", cohort, "(embeddings missing)"); continue
    a = ad.read_h5ad(f"{DATA}/{h5}")
    labels = a.obs["cell_type"].astype(str).to_numpy()
    frac = pd.Series(labels).value_counts(normalize=True)
    rare = [t for t in frac.index if frac[t] < 0.02]
    fine = a.obs[fine_col].astype(str).to_numpy() if fine_col in a.obs.columns else None
    print(f"\n=== {cohort} === cells={a.n_obs} types={len(frac)} rare={len(rare)} fine={fine_col}", flush=True)

    for m in METHODS:
        emb = np.load(f"{emb_dir}/emb_{m}.npy")
        rec = {"cohort": cohort, "method": m}

        # ---- T1 rare population identification ----
        from sklearn.metrics import silhouette_samples  # noqa
        nn = NearestNeighbors(n_neighbors=K + 1).fit(emb)
        idx = nn.kneighbors(emb, return_distance=False)[:, 1:]
        # Leiden recovery per type (recomputed here to avoid depending on earlier outputs)
        import scanpy as sc
        b = ad.AnnData(np.zeros((a.n_obs, 1)))
        b.obsm["X_emb"] = emb
        b.obs["cell_type"] = labels
        sc.pp.neighbors(b, use_rep="X_emb", n_neighbors=K)
        sc.tl.leiden(b, resolution=1.0, key_added="leiden", flavor="igraph", n_iterations=2, random_state=0)
        cl = b.obs["leiden"].astype(str).to_numpy()
        f1s = []
        for t in rare:
            mt = labels == t
            best = 0.0
            for c in set(cl):
                cm = cl == c
                tp = int((cm & mt).sum())
                if tp == 0: continue
                pr, rc = tp / cm.sum(), tp / mt.sum()
                f1 = 2 * pr * rc / (pr + rc) if (pr + rc) > 0 else 0.0
                best = max(best, f1)
            f1s.append(best)
        rec["T1_rare_recovery_f1"] = round(float(np.mean(f1s)), 4) if f1s else None

        # ---- T2 annotation at author resolution ----
        if fine is not None:
            # author labels can contain classes with a single cell, which stratified
            # splitting cannot handle; such classes are excluded and counted
            vc = pd.Series(fine).value_counts()
            keep = vc[vc >= 10].index.to_numpy()
            sel = np.isin(fine, keep)
            rec["T2_classes_excluded"] = int(len(vc) - len(keep))
            rec["T2_cells_excluded"] = int((~sel).sum())
            f2 = fine[sel]; e2 = emb[sel]
            tr, te = train_test_split(np.arange(len(f2)), test_size=0.5, random_state=0, stratify=f2)
            clf = KNeighborsClassifier(n_neighbors=K).fit(e2[tr], f2[tr])
            pred = clf.predict(e2[te])
            rec["T2_annotation_macro_f1"] = round(float(f1_score(f2[te], pred, average="macro")), 4)
        else:
            rec["T2_annotation_macro_f1"] = None

        # ---- T3 disease-state preservation (brain only) ----
        if cohort == "Brain" and "Lesion" in a.obs.columns:
            lesion = a.obs["Lesion"].astype(str).to_numpy()
            donor = a.obs["donor"].astype(str).to_numpy()
            ms = np.isin(donor, ["MS121", "MS122", "MS176", "MS242"])
            accs, wts = [], []
            for t in sorted(set(labels)):
                mt = (labels == t) & ms
                if mt.sum() < 100: continue
                lv = lesion[mt]
                vc = pd.Series(lv).value_counts()
                keep = vc[vc >= 30].index.tolist()
                if len(keep) < 2: continue
                sel = np.isin(lv, keep)
                X = emb[mt][sel]; y = lv[sel]
                try:
                    tr, te = train_test_split(np.arange(len(y)), test_size=0.5, random_state=0, stratify=y)
                except ValueError:
                    continue
                clf = KNeighborsClassifier(n_neighbors=min(K, len(tr) - 1)).fit(X[tr], y[tr])
                accs.append(float((clf.predict(X[te]) == y[te]).mean()))
                wts.append(len(y))
            rec["T3_lesion_accuracy"] = round(float(np.average(accs, weights=wts)), 4) if accs else None
            rec["T3_n_cell_types"] = len(accs)
        else:
            rec["T3_lesion_accuracy"] = None
            rec["T3_n_cell_types"] = 0

        rows.append(rec)
        print("  ", rec, flush=True)

df = pd.DataFrame(rows)
df.to_csv(f"{R}/task_readouts.csv", index=False)
print("\nTASK_READOUTS_DONE")