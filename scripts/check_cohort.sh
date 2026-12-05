. ~/research/venv/bin/activate
python - <<'PY'
import pandas as pd, os
p = os.path.expanduser("~/research/bplus/data/cohort_obs.parquet")
df = pd.read_parquet(p)
print("rows:", len(df), "| cols:", list(df.columns))
print("n datasets:", df["dataset_id"].nunique())
vc = df["dataset_id"].value_counts()
print("nonzero datasets:", (vc>0).sum())
print(vc[vc>0].to_string())
print("cell types:", df["cell_type"].nunique())
PY