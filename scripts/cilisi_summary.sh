. ~/research/venv/bin/activate
cd ~/research/bplus
python - <<'PY'
import pandas as pd, os
for c in ["results", "results_blood", "results_kidney"]:
    p = os.path.expanduser(f"~/research/bplus/{c}/cilisi_diagnostic.csv")
    if not os.path.exists(p):
        print("missing", c); continue
    d = pd.read_csv(p)
    print("===", c, "===")
    print(d[d.scope == "global"][["method", "iLISI", "iLISI_norm"]].to_string(index=False))
    w = d[d.scope == "within_cell_type"]
    print(w.groupby("method")["iLISI_norm"].agg(["median", "min", "max"]).round(3).to_string())
PY