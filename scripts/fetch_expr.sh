. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, numpy as np, os, time, gc
OUT = os.path.expanduser("~/research/bplus/data")
cohort = pd.read_parquet(f"{OUT}/cohort_obs.parquet")
ids = cohort["soma_joinid"].to_numpy()
print("fetching", len(ids), "cells")
census = cellxgene_census.open_soma(census_version="latest")
t0=time.time()
adata = cellxgene_census.get_anndata(
    census, organism="Homo sapiens",
    obs_coords=ids,
    column_names=["soma_joinid","dataset_id","donor_id","cell_type","assay","disease","sex","tissue_general","is_primary_data"],
)
print("fetched %.1fs" % (time.time()-t0))
print(adata)
adata.write_h5ad(f"{OUT}/cohort_raw.h5ad")
print("saved cohort_raw.h5ad")
import subprocess
print(subprocess.run(["ls","-lh",f"{OUT}/cohort_raw.h5ad"],capture_output=True,text=True).stdout)
PY
echo FETCH_DONE