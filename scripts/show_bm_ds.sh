. ~/research/venv/bin/activate
python - <<'PY'
import pandas as pd, os
R = os.path.expanduser("~/research/bplus/results")
s = pd.read_csv(f"{R}/downstream_summary.csv")
print(s.to_string(index=False))
t = pd.read_csv(f"{R}/downstream_by_type.csv")
print("\nrare types in bone marrow:")
print(t[t.is_rare][["method","cell_type","fraction","silhouette","knn_purity","best_cluster_f1","transfer_accuracy"]].to_string(index=False))
PY