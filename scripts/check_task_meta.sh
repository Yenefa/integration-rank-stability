. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, pandas as pd
base = os.path.expanduser("~/research/bplus/data")
for name, f in [("BM", "prep_t100.h5ad"), ("blood", "prep_blood_t100.h5ad"),
                ("tonsil", "prep_tonsil_t100.h5ad"), ("brain", "prep_brain_t100.h5ad")]:
    p = f"{base}/{f}"
    if not os.path.exists(p): print(name, "missing"); continue
    a = ad.read_h5ad(p, backed="r")
    cols = list(a.obs.columns)
    print(f"=== {name} === n={a.n_obs}")
    print("cols:", cols)
    for c in ["disease", "condition", "donor", "batch", "sex", "age", "development_stage", "tissue"]:
        if c in cols:
            vc = a.obs[c].astype(str).value_counts()
            print(f"  {c}: {len(vc)} levels -> {dict(vc.head(8))}")
PY