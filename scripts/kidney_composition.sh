. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, pandas as pd
p = os.path.expanduser("~/research/bplus/data/prep_kidney_t100.h5ad")
a = ad.read_h5ad(p, backed="r")
vc = a.obs["cell_type"].value_counts()
print("kidney cell types:", len(vc))
print(vc.to_string())
print("batch x cell type:")
print(pd.crosstab(a.obs["batch"], a.obs["cell_type"]).to_string())
PY