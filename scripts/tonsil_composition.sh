. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, numpy as np, pandas as pd
raw = os.path.expanduser("~/research/bplus/data/44882825-0da1-4547-b721-2c6105d4a9d1.h5ad")
a = ad.read_h5ad(raw)
print("RAW shape:", a.shape, "| genes:", a.n_vars)
print("RAW donors:", a.obs["donor_id"].nunique(), "| cell types:", a.obs["cell_type"].nunique())
print("RAW assay:", list(a.obs["assay"].astype(str).unique())[:3])
def jsd(p, q):
    m = 0.5 * (p + q)
    with np.errstate(divide="ignore", invalid="ignore"):
        kl = lambda x, y: np.nansum(np.where((x > 0) & (y > 0), x * np.log2(x / y), 0))
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
def cohort_jsd(obs):
    t = pd.crosstab(obs["donor_id"].astype(str), obs["cell_type"].astype(str))
    prop = t.div(t.sum(axis=1), axis=0)
    pooled = t.sum(axis=0) / t.values.sum()
    vals = [jsd(prop.loc[d].to_numpy(), pooled.to_numpy()) for d in prop.index]
    return float(np.mean(vals)), float(np.max(vals)), t
m1, x1, t1 = cohort_jsd(a.obs)
print("JSD raw   : mean=%.4f max=%.4f donors=%d ct=%d" % (m1, x1, t1.shape[0], t1.shape[1]))
prep = os.path.expanduser("~/research/bplus/data/prep_tonsil_t100.h5ad")
b = ad.read_h5ad(prep, backed="r")
obs2 = b.obs.copy()
obs2["donor_id"] = obs2["batch"]
m2, x2, t2 = cohort_jsd(obs2)
print("JSD after : mean=%.4f max=%.4f donors=%d ct=%d" % (m2, x2, t2.shape[0], t2.shape[1]))
print("cells after prep:", b.shape[0], "| genes after prep:", b.shape[1])
print("donor sizes before:", dict(t1.sum(axis=1)))
print("donor sizes after :", dict(t2.sum(axis=1)))
dropped = set(t1.columns) - set(t2.columns)
print("cell types removed by the >=1% filter:", sorted(dropped))
PY