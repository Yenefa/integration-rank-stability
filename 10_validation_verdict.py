"""Verdict for the locked independent validation protocol (VALIDATION_PROTOCOL.md).

Evaluates the three pre-registered replication criteria C1-C3 without any
post-hoc discretion: each is a boolean computed from the cohort's own outputs.
"""
import os, json, pandas as pd

RES = os.path.expanduser(os.environ.get("BPLUS_RES", "~/research/bplus/results_brain"))
var = pd.read_csv(f"{RES}/variance_decomposition.csv", index_col=0)
runs = pd.read_csv(f"{RES}/runs.csv")
norm = pd.read_csv(f"{RES}/runs_normalised.csv")
ka = json.load(open(f"{RES}/kendall_audit.json"))
ri = json.load(open(f"{RES}/rank_inversion_audit.json"))

# C1: method main effect explains >= 50% of variance
method_share = var["method"].to_dict()
c1 = {m: bool(v >= 0.50) for m, v in method_share.items()}
c1_pass = all(c1.values())

# C2: W < 0.7 AND run-level bootstrap upper bound < 0.7
w_point = ka.get("kendall_W_point", ka.get("kendall_W"))
seed_ci = (ka.get("source2_algorithm_run", {}).get("seed_bootstrap_interval95")
           or ka.get("run_bootstrap_ci95"))
c2_point = w_point < 0.7
c2_ci = seed_ci[1] < 0.7
c2_pass = bool(c2_point and c2_ci)

# C3: Harmony at least as good as scVI on BOTH axes
g = norm.groupby("method")[["batch_score", "bio_score"]].mean()
if "harmony" in g.index and "scvi" in g.index:
    c3_pass = bool((g.loc["harmony", "batch_score"] >= g.loc["scvi", "batch_score"]) and
                    (g.loc["harmony", "bio_score"] >= g.loc["scvi", "bio_score"]))
    c3_detail = {"harmony_batch": float(g.loc["harmony", "batch_score"]),
                 "scvi_batch": float(g.loc["scvi", "batch_score"]),
                 "harmony_bio": float(g.loc["harmony", "bio_score"]),
                 "scvi_bio": float(g.loc["scvi", "bio_score"])}
else:
    c3_pass, c3_detail = False, {}

out = {"cohort": os.path.basename(RES),
       "n_runs": int(len(runs)),
       "C1_method_variance_ge_50pct": {"pass": c1_pass, "per_metric": c1},
       "C2_kendall_W_below_0.7": {"pass": c2_pass,
                                  "W": w_point,
                                  "seed_bootstrap_interval95": seed_ci},
       "C3_harmony_dominates_scvi": {"pass": c3_pass, "detail": c3_detail},
       "replicated": int(c1_pass) + int(c2_pass) + int(c3_pass),
       "stability_margins": {"first_place_margin": ri["first_place_margin"],
                             "full_ranking_margin": ri["full_ranking_margin"],
                             "winner_set_at_w_pre": ri.get("winner_set_at_w_pre",
                                                           ri.get("winner_at_w_pre"))},
       "n_observable_inversions": ri.get("n_observable_inversions", ri.get("n_invertible_pairs")),
       "pareto_optimal": [p["method"] for p in ri["pareto"] if p["pareto_optimal"]],
       "overall_by_method": norm.groupby("method")["overall"].mean().round(4).to_dict()}
json.dump(out, open(f"{RES}/validation_verdict.json", "w"), indent=1)

print("cohort:", out["cohort"], "| runs:", out["n_runs"])
print("C1 method variance >= 50%:", c1_pass, {k: round(v, 3) for k, v in method_share.items()})
print("C2 W < 0.7 (point and seed-CI):", c2_pass, "W=%.3f" % w_point, seed_ci)
print("C3 Harmony dominates scVI:", c3_pass, {k: round(v, 4) for k, v in c3_detail.items()})
print("replicated:", out["replicated"], "/ 3")
print("overall by method:", out["overall_by_method"])
fp = ri["first_place_margin"]
print("margins: first=%s full=%.4f winner=%s" % (
    "none (winner stable at every weight)" if fp is None else "%.4f" % fp,
    ri["full_ranking_margin"], ri.get("winner_set_at_w_pre", ri.get("winner_at_w_pre"))))
print("observable inversions:", out["n_observable_inversions"], "| pareto:", out["pareto_optimal"])
print("VERDICT_DONE")
