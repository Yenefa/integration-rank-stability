. ~/research/venv/bin/activate
python - <<'PY'
import os, time, numpy as np, pandas as pd
import cellxgene_census, tiledbsoma as soma
OUT = os.path.expanduser("~/research/bplus/data")
cohort = pd.read_parquet(f"{OUT}/cohort_obs.parquet")
cohort["dataset_id"] = cohort["dataset_id"].astype(str)
g = cohort[cohort["dataset_id"].str.startswith("de2c780c")]
obs_ids = g["soma_joinid"].to_numpy()[:50]

for tag in ["v2025-01-30", "v2024-07-01", "v2023-12-15"]:
    uri = f"s3://cellxgene-census-public-us-west-2/cellxgene-census/{tag}/soma"
    try:
        t0 = time.time()
        census = cellxgene_census.open_soma(uri=uri)
        print(tag, "opened", f"{time.time()-t0:.1f}s", flush=True)
        exp = census["census_data"]["homo_sapiens"]
        var_df = exp.var.read(column_names=["soma_joinid","feature_id"]).concat().to_pandas()
        print("  var rows", len(var_df), f"{time.time()-t0:.1f}s", flush=True)
        with exp.axis_query(obs_query=soma.AxisQuery(coords=(obs_ids, var_df["soma_joinid"].to_numpy()[:200]))) as q:
            tbl = q.X("raw").tables().concat()
            print("  X read OK rows=", tbl.num_rows, f"{time.time()-t0:.1f}s", flush=True)
        print("SUCCESS_TAG", tag, flush=True)
        break
    except Exception as e:
        print(tag, "FAILED", type(e).__name__, str(e)[:120], flush=True)
print("URI_TEST_DONE")
PY