. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, pandas as pd
base = os.path.expanduser("~/research/bplus/data")
prim = ad.read_h5ad(f"{base}/prep_t100.h5ad", backed="r")
sing = ad.read_h5ad(f"{base}/prep_singlecohort_t100.h5ad", backed="r")
print("primary:", prim.shape, "| batches:", list(prim.obs['batch'].astype(str).unique()))
print("single :", sing.shape, "| batches:", list(sing.obs['batch'].astype(str).unique()))
print("primary donor count:", prim.obs['donor'].nunique() if 'donor' in prim.obs else '-')
print("single  donor count:", sing.obs['donor'].nunique() if 'donor' in sing.obs else '-')
print("single obs cols:", [c for c in sing.obs.columns][:12])
PY