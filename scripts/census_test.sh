. ~/research/venv/bin/activate
echo "=== pip install scib ==="
pip install --no-cache-dir scib 2>&1 | tail -8
python - <<'PY'
try:
    import scib
    from importlib.metadata import version
    print("scib", version("scib"))
except Exception as e:
    print("SCIB_ERR", type(e).__name__, e)
PY
echo "=== census speed test ==="
python - <<'PY'
import time, cellxgene_census
t0=time.time()
census = cellxgene_census.open_soma(census_version="latest")
print("open soma %.1fs" % (time.time()-t0))
print("census", census.get_census_version_description().get("release_date", "?"))
import pandas as pd
t0=time.time()
obs = cellxgene_census.get_obs(
    census, "Homo sapiens",
    value_filter="dataset_id == 'cdbff22b-a287-460d-afae-7b497e403491'",
    column_names=["soma_joinid","donor_id","cell_type","assay","disease","sex","tissue_general","is_primary_data"],
)
print("get_obs %.1fs rows=%d" % (time.time()-t0, len(obs)))
print(obs.head(3).to_string())
print("donors", obs["donor_id"].nunique(), "cell_types", obs["cell_type"].nunique(), "assay", obs["assay"].unique().tolist())
obs.to_parquet("~/research/bplus/data/obs_bm.parquet")
PY
echo CENSUS_TEST_DONE