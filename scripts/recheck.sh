. ~/research/venv/bin/activate
python - <<'PY'
import pandas as pd, os
p = os.path.expanduser("~/research/bplus/data/cohort_obs.parquet")
df = pd.read_parquet(p)
print("rows:", len(df), "datasets:", df["dataset_id"].nunique())
print(df["dataset_id"].value_counts().head(10).to_string())
PY