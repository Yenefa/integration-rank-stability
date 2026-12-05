. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, glob, os
for tag in ["9df60c57", "9ea768a2"]:
    f = glob.glob(os.path.expanduser(f"~/research/bplus/data/{tag}*.h5ad"))[0]
    a = ad.read_h5ad(f)
    print(tag, a.shape)
    for c in ["donor_id","cell_type","assay","disease","tissue"]:
        if c in a.obs.columns:
            print(f"   {c}: n={a.obs[c].nunique()} -> {a.obs[c].astype(str).unique()[:3]}")
    print("   var has feature_name:", "feature_name" in a.var.columns)
PY