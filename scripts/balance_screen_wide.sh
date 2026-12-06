. ~/research/venv/bin/activate
python - <<'PY'
import time, json, numpy as np, pandas as pd
cands = json.load(open("/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/balance_candidates.json"))
print("candidates:", len(cands), flush=True)
import cellxgene_census
census = None
for a in range(8):
    try:
        census = cellxgene_census.open_soma(census_version="latest"); break
    except Exception as e:
        print("open retry", a, flush=True); time.sleep(6)
if census is None:
    raise SystemExit("cannot open census")
print("census opened", flush=True)
obs = census["census_data"]["homo_sapiens"].obs
def jsd(p, q):
    m = 0.5 * (p + q)
    with np.errstate(divide="ignore", invalid="ignore"):
        kl = lambda a, b: np.nansum(np.where((a > 0) & (b > 0), a * np.log2(a / b), 0))
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
rows = []
for c in cands:
    t = None
    for a in range(4):
        try:
            t = obs.read(value_filter=f'dataset_id == "{c["id"]}"',
                         column_names=["donor_id", "cell_type"]).concat().to_pandas(); break
        except Exception as e:
            time.sleep(3)
    if t is None or len(t) == 0:
        print(c["id"][:8], "no obs", flush=True); continue
    t["donor_id"] = t["donor_id"].astype(str); t["cell_type"] = t["cell_type"].astype(str)
    tab = pd.crosstab(t["donor_id"], t["cell_type"])
    if tab.shape[0] < 2 or tab.shape[1] < 2:
        print(c["id"][:8], "degenerate", flush=True); continue
    prop = tab.div(tab.sum(axis=1), axis=0)
    pooled = tab.sum(axis=0) / tab.values.sum()
    vals = [jsd(prop.loc[d].to_numpy(), pooled.to_numpy()) for d in prop.index]
    c2 = dict(c); c2["obs_donors"] = int(tab.shape[0])
    c2["mean_jsd"] = round(float(np.mean(vals)), 4)
    c2["max_jsd"] = round(float(np.max(vals)), 4)
    c2["size_ratio"] = round(float(tab.sum(axis=1).max() / tab.sum(axis=1).min()), 2)
    rows.append(c2)
    print(c2["id"][:8], "meanJSD=%.4f" % c2["mean_jsd"], "max=%.4f" % c2["max_jsd"],
          "donors=%d" % c2["obs_donors"], "ct=%d" % c2["ct"], "%dMB" % c2["sizeMB"], flush=True)
rows.sort(key=lambda r: r["mean_jsd"])
json.dump(rows, open("/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/balance_screen.json", "w"), indent=1)
print("\nTOP 6 most balanced:", flush=True)
for r in rows[:6]:
    print(" ", r["id"][:8], "meanJSD=%.4f" % r["mean_jsd"], "donors=%d" % r["obs_donors"],
          "ct=%d" % r["ct"], "%dMB" % r["sizeMB"], r["title"], flush=True)
print("SCREEN_DONE")
PY