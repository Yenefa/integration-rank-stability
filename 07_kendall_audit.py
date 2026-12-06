"""Kendall's W audit: correct uncertainty quantification.

The earlier implementation resampled the five METRICS, which measures sensitivity to
metric selection but is not a sampling distribution over data. Here we add a run-level
bootstrap: within each method, the six runs (3 seeds x 2 cohort-size tiers) are resampled
with replacement, method means are recomputed, rankings are recomputed and W is recomputed.
The metric-resampling interval is retained and explicitly labelled as a metric-selection
sensitivity interval, not a confidence interval over data.
"""
import os, json, numpy as np, pandas as pd

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
M = ["iLISI", "batch_ASW", "cLISI", "celltype_ASW", "ARI"]
df = pd.read_csv(f"{RES}/runs.csv")
methods = sorted(df["method"].unique())

def kendall_w(rank_matrix):
    k, n = rank_matrix.shape[1], rank_matrix.shape[0]
    R = rank_matrix.sum(axis=1)
    S = ((R - R.mean()) ** 2).sum()
    return float(12 * S / (k ** 2 * (n ** 3 - n)))

def w_from_means(means):
    ranks = means.rank(ascending=False)
    return kendall_w(ranks.to_numpy())

means = df.groupby("method")[M].mean()
W_point = w_from_means(means)

rng = np.random.default_rng(0)
runs_by_method = {m: df[df["method"] == m][M].to_numpy() for m in methods}

boot_run = []
for _ in range(2000):
    means_b = pd.DataFrame(
        {m: runs_by_method[m][rng.integers(0, len(runs_by_method[m]), len(runs_by_method[m]))].mean(axis=0)
         for m in methods}, index=M).T
    boot_run.append(w_from_means(means_b))
ci_run = np.percentile(boot_run, [2.5, 97.5])

boot_met = []
for _ in range(2000):
    cols = rng.choice(M, size=len(M), replace=True)
    boot_met.append(w_from_means(means[cols]))
ci_met = np.percentile(boot_met, [2.5, 97.5])

tier_w = {}
for t, sub in df.groupby("tier"):
    tier_w[t] = w_from_means(sub.groupby("method")[M].mean())

out = {"kendall_W": W_point,
       "run_bootstrap_ci95": [float(ci_run[0]), float(ci_run[1])],
       "metric_resample_interval95": [float(ci_met[0]), float(ci_met[1])],
       "W_by_tier": {k: float(v) for k, v in tier_w.items()},
       "n_methods": len(methods), "n_metrics": len(M), "n_runs": int(len(df)),
       "H2_threshold": 0.7,
       "H2_supported_point_estimate": bool(W_point < 0.7),
       "H2_run_ci_excludes_0.7": bool(ci_run[1] < 0.7),
       "note": ("run_bootstrap_ci95 resamples runs within method and is the sampling "
                "uncertainty within this cohort; metric_resample_interval95 measures "
                "sensitivity to metric selection and is NOT a confidence interval over data. "
                "Cross-cohort generalisation is evidenced by the per-cohort W values, not by either interval.")}
json.dump(out, open(f"{RES}/kendall_audit.json", "w"), indent=1)

print("W point estimate          :", round(W_point, 4))
print("run-level bootstrap 95 pct CI : [%.4f, %.4f]" % (ci_run[0], ci_run[1]))
print("metric-resample interval   : [%.4f, %.4f]  (metric-selection sensitivity)" % (ci_met[0], ci_met[1]))
print("W by cohort-size tier      :", {k: round(v, 4) for k, v in tier_w.items()})
print("H2 (W < 0.7) by point est. :", out["H2_supported_point_estimate"])
print("run-level CI excludes 0.7  :", out["H2_run_ci_excludes_0.7"])
print("KENDALL_AUDIT_DONE")
