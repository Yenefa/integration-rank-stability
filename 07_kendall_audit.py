"""Kendall's W audit with tie correction and a four-way uncertainty decomposition.

Uncertainty sources are kept strictly separate and are NOT interchangeable:

  1. metric-selection sensitivity   - varies WHICH metrics enter the ranking
  2. algorithm run uncertainty      - varies the random seed, pairing preserved
  3. sample-size sensitivity        - varies the cohort-size tier
  4. biological population uncertainty - NOT estimable from this design

Source 4 cannot be obtained here: the runs within a cohort share the same cells, the two
size tiers are not independent biological replicates, three of the five methods are
deterministic, and only three seeds per method were run. Any interval reported below is
conditional on the cohort's cells and describes sources 1-3 only. No significance claim
is made.
"""
import os, json, itertools, numpy as np, pandas as pd

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results"))
M = ["iLISI", "batch_ASW", "cLISI", "celltype_ASW", "ARI"]
df = pd.read_csv(f"{RES}/runs.csv")
methods = sorted(df["method"].unique())
n, k = len(methods), len(M)


def kendall_w_tie_corrected(rank_matrix: np.ndarray) -> float:
    """Kendall's W with the standard correction for tied ranks.

    W = 12 S / (k^2 (n^3 - n) - k * sum_j sum_g (t_jg^3 - t_jg))
    """
    R = rank_matrix.sum(axis=1)
    S = ((R - R.mean()) ** 2).sum()
    tie_term = 0.0
    for j in range(rank_matrix.shape[1]):
        _, counts = np.unique(rank_matrix[:, j], return_counts=True)
        tie_term += sum(c ** 3 - c for c in counts if c > 1)
    denom = k ** 2 * (n ** 3 - n) - k * tie_term
    return float(12 * S / denom) if denom > 0 else float("nan")


def w_from_means(means: pd.DataFrame) -> float:
    ranks = means.rank(ascending=False, method="average")
    return kendall_w_tie_corrected(ranks.to_numpy())


means = df.groupby("method")[M].mean()
W_point = w_from_means(means)

# ---- 1. metric-selection sensitivity -------------------------------------
rng = np.random.default_rng(0)
boot_metric = []
for _ in range(2000):
    cols = rng.choice(M, size=k, replace=True)
    boot_metric.append(w_from_means(means[cols]))
lo_metric = [float(np.percentile(boot_metric, 2.5)), float(np.percentile(boot_metric, 97.5))]
loo_metric = {m: float(w_from_means(means.drop(columns=[m]))) for m in M}

# ---- 2. algorithm run uncertainty, pairing preserved ----------------------
seeds = sorted(df["seed"].unique())
boot_seed = []
for _ in range(2000):
    pick = rng.choice(seeds, size=len(seeds), replace=True)
    parts = [df[df["seed"] == s] for s in pick]
    sub = pd.concat(parts)
    boot_seed.append(w_from_means(sub.groupby("method")[M].mean()))
lo_seed = [float(np.percentile(boot_seed, 2.5)), float(np.percentile(boot_seed, 97.5))]
loo_seed = {int(s): float(w_from_means(df[df["seed"] != s].groupby("method")[M].mean()))
            for s in seeds}

# ---- 3. sample-size sensitivity -------------------------------------------
tier_w = {t: float(w_from_means(sub.groupby("method")[M].mean())) for t, sub in df.groupby("tier")}

# ---- 4. population uncertainty: not estimable ------------------------------
deterministic = []
for m in methods:
    sub = df[df["method"] == m]
    seed_sd = sub.groupby("tier")[M].std().mean().mean()
    if seed_sd < 1e-9:
        deterministic.append(m)

out = {
    "kendall_W_point": W_point,
    "tie_correction": "standard correction applied; ties handled by average ranks",
    "n_methods": n, "n_metrics": k, "n_runs": int(len(df)),
    "source1_metric_selection": {"resample_interval95": lo_metric,
                                 "leave_one_metric_out": loo_metric},
    "source2_algorithm_run": {"seed_bootstrap_interval95": lo_seed,
                              "leave_one_seed_out": loo_seed,
                              "pairing": "seeds resampled jointly across methods"},
    "source3_sample_size": {"W_by_tier": tier_w},
    "source4_population": {"estimable": False,
                           "reason": ("runs share the same cells; the two size tiers are not "
                                      "independent biological replicates; three methods are "
                                      "deterministic; only three seeds per method")},
    "deterministic_methods": deterministic,
    "H2_threshold": 0.7,
    "H2_point_estimate_below_threshold": bool(W_point < 0.7),
    "claim_scope": ("All intervals are conditional on this cohort's cells and describe "
                    "sources 1-3. No population-level confidence interval and no "
                    "statistical significance claim is made."),
}
json.dump(out, open(f"{RES}/kendall_audit.json", "w"), indent=1)

print("W point estimate (tie-corrected):", round(W_point, 4))
print("deterministic methods          :", deterministic)
print("\n[1] metric-selection sensitivity")
print("    resample interval          : [%.4f, %.4f]" % tuple(lo_metric))
print("    leave-one-metric-out       :", {k2: round(v, 4) for k2, v in loo_metric.items()})
print("\n[2] algorithm run uncertainty (paired by seed)")
print("    seed bootstrap interval    : [%.4f, %.4f]" % tuple(lo_seed))
print("    leave-one-seed-out         :", {k2: round(v, 4) for k2, v in loo_seed.items()})
print("\n[3] sample-size sensitivity")
print("    W by tier                  :", {k2: round(v, 4) for k2, v in tier_w.items()})
print("\n[4] population uncertainty    : NOT estimable from this design")
print("H2 (W < 0.7) by point estimate :", out["H2_point_estimate_below_threshold"])
print("KENDALL_AUDIT_DONE")
