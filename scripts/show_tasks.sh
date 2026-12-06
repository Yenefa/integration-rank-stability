. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
python - <<'PY'
import pandas as pd, os
R = os.path.expanduser("~/research/bplus")
d = pd.read_csv(f"{R}/task_readouts.csv")
pd.set_option("display.width", 220)
for c in ["Bone marrow", "Blood", "Tonsil", "Brain"]:
    sub = d[d.cohort == c]
    print(f"=== {c} ===")
    print(sub[["method", "T1_rare_recovery_f1", "T2_annotation_macro_f1", "T3_lesion_accuracy"]].to_string(index=False))
    print()
PY