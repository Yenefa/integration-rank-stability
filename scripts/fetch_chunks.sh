. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, numpy as np, os, time, random
OUT = os.path.expanduser("~/research/bplus/data")
cohort = pd.read_parquet(f"{OUT}/cohort_obs.parquet")
cohort["dataset_id"] = cohort["dataset_id"].astype(str)
groups = {k: v for k, v in cohort.groupby("dataset_id") if len(v) > 0}
print("studies:", list(groups.keys()), flush=True)

def open_census(retries=6):
    for i in range(retries):
        try:
            return cellxgene_census.open_soma(census_version="latest")
        except Exception as e:
            print(f"  open_soma attempt {i+1} failed: {type(e).__name__}", flush=True)
            time.sleep(10 * (i + 1))
    raise RuntimeError("cannot open census")

census = open_census()
for did, g in groups.items():
    out = f"{OUT}/chunk_{did[:8]}.h5ad"
    if os.path.exists(out):
        print("skip", did[:8], flush=True); continue
    for attempt in range(5):
        try:
            t0 = time.time()
            a = cellxgene_census.get_anndata(
                census, organism="Homo sapiens",
                obs_coords=g["soma_joinid"].to_numpy(),
                column_names=["soma_joinid","dataset_id","donor_id","cell_type","assay","disease","sex","tissue_general","is_primary_data"],
            )
            if a.n_obs == 0:
                raise RuntimeError("empty result")
            a.write_h5ad(out)
            print(f"CHUNK {did[:8]} cells={a.n_obs} genes={a.n_vars} {time.time()-t0:.0f}s", flush=True)
            break
        except Exception as e:
            print(f"  {did[:8]} attempt {attempt+1}: {type(e).__name__} {str(e)[:90]}", flush=True)
            time.sleep(15 * (attempt + 1))
            census = open_census()
print("CHUNKS_DONE")
PY
echo CHUNK3_DONE