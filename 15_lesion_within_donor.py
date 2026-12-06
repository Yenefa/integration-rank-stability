"""Within-donor lesion-type recovery (brain cohort).

The pooled T3 measurement splits cells at random, so donor-specific effects could
contribute to the accuracy. Here the split is performed strictly inside each donor and
cell type, which removes donor effects from the estimate entirely.
"""
import os, numpy as np, pandas as pd, anndata as ad
from sklearn.neighbors import KNeighborsClassifier
from sklearn.model_selection import train_test_split

R = os.path.expanduser("~/research/bplus")
DATA = os.path.expanduser("~/research/bplus/data")
a = ad.read_h5ad(f"{DATA}/prep_brain_t100.h5ad")
labels = a.obs["cell_type"].astype(str).to_numpy()
lesion = a.obs["Lesion"].astype(str).to_numpy()
donor = a.obs["donor"].astype(str).to_numpy()
ms = np.isin(donor, ["MS121", "MS122", "MS176", "MS242"])
rows = []
for m in ["unintegrated", "combat", "harmony", "scvi", "scanvi"]:
    emb = np.load(f"{R}/results_brain/emb_{m}.npy")
    accs, wts, detail = [], [], []
    for d in ["MS121", "MS122", "MS176", "MS242"]:
        for t in sorted(set(labels)):
            sel = (donor == d) & (labels == t) & ms
            if sel.sum() < 60: continue
            y = lesion[sel]
            vc = pd.Series(y).value_counts()
            keep = vc[vc >= 20].index.tolist()
            if len(keep) < 2: continue
            s2 = np.isin(y, keep)
            X = emb[sel][s2]; y = y[s2]
            try:
                tr, te = train_test_split(np.arange(len(y)), test_size=0.5, random_state=0, stratify=y)
            except ValueError:
                continue
            clf = KNeighborsClassifier(n_neighbors=min(15, len(tr) - 1)).fit(X[tr], y[tr])
            acc = float((clf.predict(X[te]) == y[te]).mean())
            accs.append(acc); wts.append(len(y)); detail.append((d, t, len(y), round(acc, 3)))
    rows.append({"method": m,
                 "T3_within_donor_accuracy": round(float(np.average(accs, weights=wts)), 4) if accs else None,
                 "n_strata": len(accs),
                 "n_cells": int(sum(wts))})
    print(rows[-1], flush=True)
df = pd.DataFrame(rows)
df.to_csv(f"{R}/task_T3_within_donor.csv", index=False)
print(df.to_string(index=False))
print("T3_WITHIN_DONOR_DONE")