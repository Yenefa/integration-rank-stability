. ~/research/venv/bin/activate
python - <<'PY'
import cellxgene_census, pandas as pd, numpy as np, os, time
rng = np.random.default_rng(0)
OUT = os.path.expanduser("~/research/bplus/data")
census = cellxgene_census.open_soma(census_version="latest")
ids = ["de2c780c-1747-40bd-9ccf-9588ec186cee","19e46756-4c0f-4b0d-8f0e-000000000000"]
ds = census["census_info"]["datasets"].read().concat().to_pandas()
prefixes = ["de2c780c","19e46756","59b69042","fa8605cf","d7d7e89c"]
sel = ds[ds["dataset_id"].str.startswith(tuple(prefixes))]
full_ids = sel["dataset_id"].tolist()
print("full ids:", [i[:8] for i in full_ids])

frames=[]
for did in full_ids:
    t0=time.time()
    obs = cellxgene_census.get_obs(census, "Homo sapiens",
        value_filter=f"dataset_id == '{did}' and is_primary_data == True",
        column_names=["soma_joinid","dataset_id","donor_id","cell_type","assay","disease","sex","tissue_general"])
    print(f"  {did[:8]} rows={len(obs)} {time.time()-t0:.1f}s")
    frames.append(obs)
obs_all = pd.concat(frames, ignore_index=True)
print("total primary blood cells:", len(obs_all))
print(obs_all.groupby("dataset_id").size().to_string())

# cell type filter: present in >=2 studies AND >=1% of cohort
ct_studies = obs_all.groupby("cell_type")["dataset_id"].nunique()
ct_share = obs_all["cell_type"].value_counts(normalize=True)
keep_ct = [ct for ct in ct_share.index if ct_studies[ct] >= 2 and ct_share[ct] >= 0.01]
print("cell types kept:", len(keep_ct), "of", obs_all["cell_type"].nunique())
obs_f = obs_all[obs_all["cell_type"].isin(keep_ct)].copy()
print("cells after ct filter:", len(obs_f))

# sample up to 8000 per study
parts=[]
for did, g in obs_f.groupby("dataset_id"):
    n = min(8000, len(g))
    idx = rng.choice(len(g), size=n, replace=False)
    parts.append(g.iloc[np.sort(idx)])
cohort = pd.concat(parts, ignore_index=True)
print("cohort size:", len(cohort))
print(cohort.groupby("dataset_id").size().to_string())
cohort.to_parquet(f"{OUT}/cohort_obs.parquet")
print("saved cohort_obs.parquet")
PY
echo COHORT_DONE