"""Full-text consistency audit: check that numbers quoted in PAPER.md match the result files."""
import os, re, json, pandas as pd

R = os.path.expanduser("~/research/bplus")
PAPER = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/PAPER.md"
text = open(PAPER, encoding="utf-8").read()

checks = []
def chk(name, ok, detail=""):
    checks.append({"check": name, "pass": bool(ok), "detail": detail})

# ---- margins ----
expected = {
    "results": (0.333217, 0.203823),
    "results_blood": (0.000284, 0.000284),
    "results_kidney": (0.287435, 0.054937),
    "results_brain": (None, 0.025484),
}
for d, (fp, fr) in expected.items():
    p = f"{R}/{d}/rank_inversion_audit.json"
    if not os.path.exists(p):
        chk(f"{d} margins file present", False, "missing"); continue
    j = json.load(open(p))
    ok_fp = (j["first_place_margin"] is None and fp is None) or (
        fp is not None and j["first_place_margin"] is not None and
        abs(j["first_place_margin"] - fp) < 5e-6)
    ok_fr = abs(j["full_ranking_margin"] - fr) < 5e-6
    chk(f"{d} first-place margin matches paper", ok_fp, str(j["first_place_margin"]))
    chk(f"{d} full-ranking margin matches paper", ok_fr, str(j["full_ranking_margin"]))

# ---- Kendall W ----
expected_w = {"results": 0.360, "results_blood": 0.344, "results_kidney": 0.082, "results_brain": 0.376}
for d, w in expected_w.items():
    p = f"{R}/{d}/kendall_audit.json"
    if not os.path.exists(p):
        chk(f"{d} kendall file present", False, "missing"); continue
    j = json.load(open(p))
    chk(f"{d} Kendall W matches paper", abs(j["kendall_W_point"] - w) < 5e-4, str(j["kendall_W_point"]))

# ---- run counts ----
total = 0
for d in ["results", "results_singlecohort", "results_blood", "results_kidney", "results_brain", "results_tonsil"]:
    p = f"{R}/{d}/runs.csv"
    if os.path.exists(p):
        n = len(pd.read_csv(p)); total += n
        chk(f"{d} has 30 runs", n == 30, str(n))
chk("total runs stated as 180", total == 180, f"actual total = {total}")

# ---- formula sign ----
chk("paper states w* = dG/(dG-dB)", "\\Delta G - \\Delta B" in text, "")
chk("paper does not contain the wrong-sign formula", "\\Delta B - \\Delta G" not in text, "")

# ---- stale run counts ----
for bad in ["120 integrations in total", "150 integrations in total", "four cohorts, 120"]:
    chk(f"no stale phrase: {bad}", bad not in text, "")

# ---- required sections ----
for sec in ["## Abstract", "## Introduction", "## Methods", "## Results", "## Discussion",
            "### Limitations", "### Scope of the claims", "## References"]:
    chk(f"section present: {sec}", sec in text, "")

# ---- fairness classification ----
chk("paper states iLISI is the only label-free metric",
    "only label-free metric" in text or "only label-free" in text, "")

out = pd.DataFrame(checks)
out.to_csv(os.path.expanduser("~/research/bplus/consistency_audit.csv"), index=False)
fails = out[~out["pass"]]
print(f"checks: {len(out)} | passed: {int(out['pass'].sum())} | failed: {len(fails)}")
if len(fails):
    print(fails.to_string(index=False))
else:
    print("ALL CONSISTENCY CHECKS PASSED")