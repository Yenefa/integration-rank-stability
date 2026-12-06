cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
f="dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503"
for i in $(seq 1 20); do
  curl -sL --retry 5 --retry-delay 3 -C - -o "$f.h5ad" "$BASE/$f.h5ad" && break
  sleep 3
done
echo "size: $(stat -c%s $f.h5ad)"
. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, pandas as pd
f = os.path.expanduser("~/research/bplus/data/dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503.h5ad")
a = ad.read_h5ad(f)
print("shape:", a.shape)
print("genes > 20000:", a.n_vars > 20000)
for c in ["donor_id","cell_type","assay","disease","tissue"]:
    if c in a.obs.columns:
        print(f"{c}: n={a.obs[c].nunique()}")
print("\ncell types:")
print(a.obs["cell_type"].value_counts().to_string())
print("\ndonor x cell type (top):")
print(pd.crosstab(a.obs["donor_id"], a.obs["cell_type"]).to_string())
PY
echo VALIDATION_DL_DONE