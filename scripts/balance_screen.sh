. ~/research/venv/bin/activate
python - <<'PY'
import time, json, numpy as np, pandas as pd
import cellxgene_census
census = None
for attempt in range(6):
    try:
        census = cellxgene_census.open_soma(census_version="latest"); break
    except Exception as e:
        print("open retry", attempt, str(e)[:60], flush=True); time.sleep(5)
if census is None:
    raise SystemExit("cannot open census")
print("census opened", flush=True)
obs = census["census_data"]["homo_sapiens"].obs
sel = json.load(open("/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/validation_cohort_selection.json"))
ids = [c["id"] for c in sel["all_candidates"]]
def jsd(p, q):
    m = 0.5 * (p + q)
    with np.errstate(divide="ignore", invalid="ignore"):
        kl = lambda a, b: np.nansum(np.where((a > 0) & (b > 0), a * np.log2(a / b), 0))
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
rows = []
for did in ids:
    for attempt in range(4):
        try:
            t = obs.read(value_filter=f'dataset_id == "{did}"',
                         column_names=["donor_id", "cell_type"]).concat().to_pandas(); break
        except Exception as e:
            print("  read retry", did[:8], str(e)[:50], flush=True); time.sleep(4)
    else:
        print(did[:8], "FAILED"); continue
    t["donor_id"] = t["donor_id"].astype(str); t["cell_type"] = t["cell_type"].astype(str)
    tab = pd.crosstab(t["donor_id"], t["cell_type"])
    prop = tab.div(tab.sum(axis=1), axis=0)
    pooled = tab.sum(axis=0) / tab.values.sum()
    vals = [jsd(prop.loc[d].to_numpy(), pooled.to_numpy()) for d in prop.index]
    r = {"id": did[:8], "cells": int(tab.values.sum()), "donors": int(len(tab)),
         "ct": int(tab.shape[1]), "mean_jsd": round(float(np.mean(vals)), 4),
         "max_jsd": round(float(np.max(vals)), 4),
         "size_ratio": round(float(tab.sum(axis=1).max() / tab.sum(axis=1).min()), 2)}
    rows.append(r); print(r, flush=True)
json.dump(rows, open("/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/balance_screen.json", "w"), indent=1)
print("BALANCE_SCREEN_DONE")
PY