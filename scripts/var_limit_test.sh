. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, numpy as np, os, time
OUT = os.path.expanduser("~/research/bplus/data")
cohort = pd.read_parquet(f"{OUT}/cohort_obs.parquet")
cohort["dataset_id"] = cohort["dataset_id"].astype(str)
g = cohort[cohort["dataset_id"].str.startswith("de2c780c")]
census = cellxgene_census.open_soma(census_version="latest")
print("opened", flush=True)
exp = census["census_data"]["homo_sapiens"]
# direct SOMA read: tiny obs x tiny var
import tiledbsoma as soma
t0=time.time()
var_df = exp.var.read(column_names=["soma_joinid","feature_id"]).concat().to_pandas()
print("var rows", len(var_df), f"{time.time()-t0:.1f}s", flush=True)
t0=time.time()
small_var = var_df["soma_joinid"].to_numpy()[:200]
with exp.axis_query(
    obs_query=soma.AxisQuery(coords=(g["soma_joinid"].to_numpy()[:50], small_var)),
) as q:
    tbl = q.X("raw").tables().concat()
    print("X read ok", tbl.num_rows, f"{time.time()-t0:.1f}s", flush=True)
print("VAR_LIMIT_TEST_DONE")
PY