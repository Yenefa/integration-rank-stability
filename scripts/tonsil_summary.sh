. ~/research/venv/bin/activate
python - <<'PY'
import json, os
R = os.path.expanduser("~/research/bplus/results_tonsil")
k = json.load(open(f"{R}/kendall_audit.json"))
print("W:", k["kendall_W_point"])
print("metric interval:", k["source1_metric_selection"]["resample_interval95"])
print("seed interval:", k["source2_algorithm_run"]["seed_bootstrap_interval95"])
print("tiers:", k["source3_sample_size"]["W_by_tier"])
print("deterministic:", k["deterministic_methods"])
v = json.load(open(f"{R}/validation_verdict.json"))
print("verdict:", v["C1_method_variance_ge_50pct"]["pass"], v["C2_kendall_W_below_0.7"]["pass"], v["C3_harmony_dominates_scvi"]["pass"])
PY