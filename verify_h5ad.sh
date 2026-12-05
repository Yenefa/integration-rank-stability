. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, h5py, os
p = os.path.expanduser("~/research/bplus/data/b3a5a10f-b1cb-4e8e-abce-bf345448625b.h5ad")
print("size MB", round(os.path.getsize(p)/1048576,1))
with h5py.File(p, "r") as f:
    print("top keys:", list(f.keys())[:12])
a = ad.read_h5ad(p)
print(a)
print("obs cols:", list(a.obs.columns)[:20])
for c in ["cell_type","donor_id","assay","disease","sex"]:
    if c in a.obs.columns:
        print(c, "n=", a.obs[c].nunique(), "|", a.obs[c].astype(str).unique()[:4])
print("var cols:", list(a.var.columns)[:8])
print("X type:", type(a.X), "dtype:", a.X.dtype if hasattr(a.X,'dtype') else None)
print("layers:", list(a.layers.keys())[:5])
PY