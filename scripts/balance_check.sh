. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, numpy as np, pandas as pd
p = os.path.expanduser("~/research/bplus/data/prep_brain_t100.h5ad")
a = ad.read_h5ad(p, backed="r")
ct = a.obs["cell_type"].astype(str)
dn = a.obs["batch"].astype(str)
tab = pd.crosstab(dn, ct)
prop = tab.div(tab.sum(axis=1), axis=0)
pooled = tab.sum(axis=0) / tab.values.sum()
print("donor sizes:", dict(tab.sum(axis=1)))
print("size ratio max/min: %.2f" % (tab.sum(axis=1).max() / tab.sum(axis=1).min()))
# Jensen-Shannon divergence of each donor from the pooled composition
def jsd(p, q):
    m = 0.5 * (p + q)
    kl = lambda a, b: np.nansum(np.where(a > 0, a * np.log2(a / np.where(b > 0, b, 1)), 0))
    return 0.5 * kl(p, m) + 0.5 * kl(q, m)
rows = []
for d in prop.index:
    rows.append((d, jsd(prop.loc[d].to_numpy(), pooled.to_numpy())))
for d, v in sorted(rows, key=lambda x: -x[1]):
    print("  %-10s JSD vs pooled = %.4f" % (d, v))
print("mean JSD = %.4f" % np.mean([v for _, v in rows]))
# same metric for the blood cohort, for comparison
p2 = os.path.expanduser("~/research/bplus/data/prep_blood_t100.h5ad")
b = ad.read_h5ad(p2, backed="r")
t2 = pd.crosstab(b.obs["batch"].astype(str), b.obs["cell_type"].astype(str))
pr2 = t2.div(t2.sum(axis=1), axis=0)
po2 = t2.sum(axis=0) / t2.values.sum()
j2 = [jsd(pr2.loc[d].to_numpy(), po2.to_numpy()) for d in pr2.index]
print("blood (2 datasets) mean JSD = %.4f" % np.mean(j2))
PY