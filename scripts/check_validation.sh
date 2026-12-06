. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os
f = os.path.expanduser("~/research/bplus/data/dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503.h5ad")
a = ad.read_h5ad(f)
print("shape:", a.shape, "| whole transcriptome (>20k genes):", a.n_vars > 20000)
print("donors:", a.obs["donor_id"].nunique(), "| cell types:", a.obs["cell_type"].nunique())
print("assay:", list(a.obs["assay"].astype(str).unique())[:2])
print("disease:", list(a.obs["disease"].astype(str).unique())[:6])
PY