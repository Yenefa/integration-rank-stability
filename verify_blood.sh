. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os
for tag in ["5b25a46f", "3241c34f"]:
    p = os.path.expanduser(f"~/research/bplus/data/{tag}-")
    import glob
    f = glob.glob(os.path.expanduser(f"~/research/bplus/data/{tag}*.h5ad"))[0]
    a = ad.read_h5ad(f)
    print(tag, a.shape)
    print("  obs:", [c for c in a.obs.columns if c in ("donor_id","cell_type","assay","disease","sex","tissue","is_primary_data")])
    for c in ["donor_id","cell_type","assay","disease"]:
        if c in a.obs.columns:
            print(f"   {c}: n={a.obs[c].nunique()} -> {a.obs[c].astype(str).unique()[:4]}")
    print("  X dtype", a.X.dtype, "| var cols", [c for c in a.var.columns][:6])
PY