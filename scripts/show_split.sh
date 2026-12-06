. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
python - <<'PY'
import pandas as pd, os
R = os.path.expanduser("~/research/bplus")
d = pd.read_csv(f"{R}/downstream_supervision_split.csv")
pd.set_option("display.width", 200)
print(d[d.readout.isin(["mean_silhouette","transfer_macro_f1","transfer_rare_macro_f1","rare_types_recovered","types_recovered_f1_ge_0.5"])].to_string(index=False))
PY