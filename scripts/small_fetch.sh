. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, numpy as np, os, time
OUT = os.path.expanduser("~/research/bplus/data")
cohort = pd.read_parquet(f"{OUT}/cohort_obs.parquet")
cohort["dataset_id"] = cohort["dataset_id"].astype(str)
g = cohort[cohort["dataset_id"].str.startswith("de2c780c")]
def open_census():
    for i in range(8):
        try:
            return cellxgene_census.open_soma(census_version="latest")
        except Exception as e:
            print("  open retry", i+1, type(e).__name__, flush=True); time.sleep(5*(i+1))
    raise RuntimeError("open failed")
census = open_census()
print("opened", flush=True)
for n in [50, 500, 2000]:
    for attempt in range(4):
        try:
            t0=time.time()
            a = cellxgene_census.get_anndata(
                census, organism="Homo sapiens",
                obs_coords=g["soma_joinid"].to_numpy()[:n],
                column_names=["soma_joinid","dataset_id","cell_type"],
            )
            print(f"n={n} shape={a.shape} {time.time()-t0:.1f}s", flush=True)
            break
        except Exception as e:
            print(f"  n={n} attempt {attempt+1}: {type(e).__name__}", flush=True)
            time.sleep(5*(attempt+1)); census = open_census()
print("SMALL_TEST_DONE")
PY