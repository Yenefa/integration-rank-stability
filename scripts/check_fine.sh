. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, pandas as pd
base = os.path.expanduser("~/research/bplus/data")
for name, f in [("BM", "prep_t100.h5ad"), ("blood", "prep_blood_t100.h5ad"),
                ("tonsil", "prep_tonsil_t100.h5ad"), ("brain", "prep_brain_t100.h5ad")]:
    a = ad.read_h5ad(f"{base}/{f}", backed="r")
    cand = [c for c in a.obs.columns if any(k in c.lower() for k in
            ["cluster", "author", "sub", "fine", "leiden", "louvain", "annot", "label"])]
    print(f"=== {name} === fine-label candidates: {cand}")
    for c in cand:
        vc = a.obs[c].astype(str).value_counts()
        print(f"   {c}: {len(vc)} levels; top {dict(vc.head(4))}")
    print("   cell_type levels:", a.obs["cell_type"].nunique())
    for c in ["disease", "recurrent_tonsillitis", "obstructive_sleep_apnea", "MS_type", "Lesion"]:
        if c in a.obs.columns:
            print(f"   {c}: {a.obs[c].astype(str).value_counts().to_dict()}")
PY