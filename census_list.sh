. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd
census = cellxgene_census.open_soma(census_version="latest")
ds = census["census_info"]["datasets"].read().concat().to_pandas()
print("census datasets:", len(ds))
print("cols:", list(ds.columns))
want = {
 "cdbff22b-a287-460d-afae-7b497e403491":"Bone Marrow Reference (new)",
 "9bfecd44-e6b5-4072-9b64-cb7f0a117f88":"IBD colon 46.7k",
 "de2c780c-1747-40bd-9ccf-9588ec186cee":"COVID/influenza PBMC 59.5k",
 "cd2f23c1-aef1-48ae-8eb4-0bcf124e567d":"Balanced BM 263k",
}
sub = ds[ds["dataset_id"].isin(want.keys())]
print(sub[["dataset_id","dataset_title","dataset_total_cell_count"]].to_string() if len(sub) else "none of the candidates in census")
# search for bone marrow / PBMC datasets in census
kw = ds[ds["dataset_title"].str.contains("bone marrow|PBMC|peripheral blood", case=False, na=False)]
print("\nkeyword matches:", len(kw))
print(kw[["dataset_id","dataset_title","dataset_total_cell_count"]].sort_values("dataset_total_cell_count").head(25).to_string())
PY
echo DONE