. ~/research/venv/bin/activate
python - <<'PY'
import pandas as pd, os
d = pd.read_csv(os.path.expanduser("~/research/bplus/results_tonsil/runs.csv"))
print(d.groupby("method")[["iLISI","batch_ASW","cLISI","celltype_ASW","ARI"]].mean().round(3).to_string())
print("runs so far:", len(d))
PY