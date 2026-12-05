. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, json, os
census = cellxgene_census.open_soma(census_version="latest")
ds = census["census_info"]["datasets"].read().concat().to_pandas()
print("census datasets:", len(ds))
want = ["cdbff22b-a287-460d-afae-7b497e403491","9bfecd44-e6b5-4072-9b64-cb7f0a117f88","de2c780c-1747-40bd-9ccf-9588ec186cee","cd2f23c1-aef1-48ae-8eb4-0bcf124e567d"]
print("candidate membership:", ds[ds["dataset_id"].isin(want)][["dataset_id","dataset_total_cell_count"]].to_dict("records"))
kw = ds[ds["dataset_title"].str.contains("PBMC|peripheral blood|bone marrow", case=False, na=False)].copy()
kw = kw[(kw["dataset_total_cell_count"]>=8000) & (kw["dataset_total_cell_count"]<=80000)]
kw = kw.sort_values("dataset_total_cell_count")
out = kw[["dataset_id","collection_name","dataset_title","dataset_total_cell_count"]].head(40)
os.makedirs(os.path.expanduser("~/research/bplus/data"), exist_ok=True)
out.to_json(os.path.expanduser("~/research/bplus/data/census_kw.json"), orient="records", indent=1)
print("saved", len(out))
for _, r in out.iterrows():
    print(f'{r["dataset_total_cell_count"]:>7} | {str(r["dataset_id"])[:8]} | {str(r["collection_name"])[:34]:34s} | {str(r["dataset_title"])[:52]}')
PY
echo DONE