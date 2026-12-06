. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os
base = os.path.expanduser("~/research/bplus/data")
a = ad.read_h5ad(f"{base}/prep_t100.h5ad", backed="r")
print("prep_t100:", a.shape)
print("batches:", list(a.obs["batch"].astype(str).unique()))
print("donors:", a.obs["donor"].nunique() if "donor" in a.obs else "-")
print("cell types:", a.obs["cell_type"].nunique())
import pandas as pd
print(pd.crosstab(a.obs["batch"], a.obs["cell_type"]).sum(axis=1).to_string())
PY