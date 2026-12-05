. ~/research/venv/bin/activate
python - <<'PY'
import time, cellxgene_census
census = cellxgene_census.open_soma(census_version="latest")
t0=time.time()
obs = cellxgene_census.get_obs(
    census, "Homo sapiens",
    value_filter="dataset_id == 'cdbff22b-a287-460d-afae-7b497e403491'",
    column_names=["soma_joinid","donor_id","cell_type","assay","disease","sex","tissue_general","is_primary_data"],
)
print("get_obs %.1fs rows=%d" % (time.time()-t0, len(obs)))
print(obs.head(3).to_string())
print("donors", obs["donor_id"].nunique(), "| cell_types", obs["cell_type"].nunique(), "| assay", obs["assay"].unique().tolist())
print(obs["cell_type"].value_counts().to_string())
import os
os.makedirs(os.path.expanduser("~/research/bplus/data"), exist_ok=True)
obs.to_parquet(os.path.expanduser("~/research/bplus/data/obs_bm.parquet"))
print("saved obs")
PY
echo CENSUS_OBS_DONE