. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, os
census = cellxgene_census.open_soma(census_version="latest")
ids = ["fa8605cf","19e46756","ae5341b8","055ca631","4c4cd77c","59b69042","d7d7e89c","de2c780c"]
full = {
 "fa8605cf":"fa8605cf-1c6b-4b0d-9b0e-3a5b8e6f6a10",
}
# resolve full ids from datasets table
ds = census["census_info"]["datasets"].read().concat().to_pandas()
sel = ds[ds["dataset_id"].str.startswith(tuple(ids))]
print("resolved:", len(sel))
rows=[]
for _, r in sel.iterrows():
    did = r["dataset_id"]
    try:
        obs = cellxgene_census.get_obs(census, "Homo sapiens",
            value_filter=f"dataset_id == '{did}' and is_primary_data == True",
            column_names=["soma_joinid","donor_id","cell_type","assay","disease","sex","tissue_general","development_stage"])
    except Exception as e:
        print("ERR", did[:8], e); continue
    rows.append(dict(
        dataset_id=did[:8], title=str(r["dataset_title"])[:40], n=int(len(obs)),
        donors=int(obs["donor_id"].nunique()),
        assay="|".join(sorted(obs["assay"].unique().tolist())[:4]),
        tissue="|".join(sorted(obs["tissue_general"].unique().tolist())[:3]),
        disease="|".join(sorted(obs["disease"].unique().tolist())[:4]),
        celltypes=int(obs["cell_type"].nunique()),
    ))
    print(f'{did[:8]} n={len(obs):>6} donors={obs["donor_id"].nunique():>3} ct={obs["cell_type"].nunique():>3} assay={rows[-1]["assay"][:34]:34s} tissue={rows[-1]["tissue"][:22]}')
import json
open(os.path.expanduser("~/research/bplus/data/dataset_probe.json"),"w").write(json.dumps(rows, indent=1))
PY
echo PROBE_DONE