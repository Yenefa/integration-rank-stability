"""Generate SUPPLEMENTARY.md tables directly from result files (no manual transcription)."""
import os, json, pandas as pd

R = os.path.expanduser("~/research/bplus")
BT = chr(96)

def md_table(df):
    cols = [str(c) for c in df.columns]
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, row in df.iterrows():
        vals = []
        for v in row:
            if isinstance(v, float):
                vals.append("" if pd.isna(v) else f"{v:.4f}")
            else:
                vals.append(str(v))
        lines.append("| " + " | ".join(vals) + " |")
    return "\n".join(lines)

COHORTS = [
    ("Bone marrow (primary)", "results"),
    ("Bone marrow (donor batch)", "results_singlecohort"),
    ("Blood (whole transcriptome)", "results_blood"),
    ("Kidney (stress)", "results_kidney"),
    ("Brain (validation A)", "results_brain"),
    ("Tonsil (validation B)", "results_tonsil"),
]
present = [(n, d) for n, d in COHORTS if os.path.exists(f"{R}/{d}/runs.csv")]
out = ["# Supplementary Material", "",
       "Generated from result files by scripts/make_supplementary.py; no value is transcribed by hand.", ""]

out += ["## S1. Cohort run counts", "",
        "| Cohort | Runs | Cells (t100) | Methods | Result dir |", "|---|---|---|---|---|"]
for name, d in present:
    runs = pd.read_csv(f"{R}/{d}/runs.csv")
    t100 = runs[runs.tier == "t100"]
    ncell = int(t100.n_cells.iloc[0]) if len(t100) else -1
    out.append(f"| {name} | {len(runs)} | {ncell} | {runs.method.nunique()} | {BT}{d}{BT} |")

out += ["", "## S2. Composite score by method and cohort (mean over runs)", ""]
rows = []
for name, d in present:
    n = pd.read_csv(f"{R}/{d}/runs_normalised.csv")
    g = n.groupby("method")["overall"].mean()
    for m in g.index:
        rows.append({"cohort": name, "method": m, "mean": round(float(g[m]), 4)})
out.append(md_table(pd.DataFrame(rows).pivot_table(index="method", columns="cohort", values="mean").round(4).reset_index()))

out += ["", "## S3. Stability margins at the pre-registered weight w = 0.4", "",
        "| Cohort | Winner set | First-place margin | Full-ranking margin | Nearest inverting pair | Invertible pairs |",
        "|---|---|---|---|---|---|"]
for name, d in present:
    p = f"{R}/{d}/rank_inversion_audit.json"
    if not os.path.exists(p): continue
    j = json.load(open(p))
    fp = j["first_place_margin"]
    npair = j["nearest_inverting_pair"]
    fps = "none (winner fixed at every w)" if fp is None else format(fp, ".6f")
    nps = (str(npair["a"]) + " vs " + str(npair["b"]) + " @ " + format(npair["critical_w"], ".6f")) if npair else "-"
    ws = ", ".join(j["winner_set_at_w_pre"])
    fr = format(j["full_ranking_margin"], ".6f")
    inv = str(j["n_observable_inversions"]) + "/" + str(j["n_pairs"])
    out.append(f"| {name} | {ws} | {fps} | {fr} | {nps} | {inv} |")

out += ["", "## S4. Kendall W and the four uncertainty sources", "",
        "| Cohort | W (tie-corrected) | Metric-selection interval | Seed bootstrap (paired) | W by tier | Population CI |",
        "|---|---|---|---|---|---|"]
for name, d in present:
    p = f"{R}/{d}/kendall_audit.json"
    if not os.path.exists(p): continue
    j = json.load(open(p))
    m1 = j["source1_metric_selection"]["resample_interval95"]
    s2 = j["source2_algorithm_run"]["seed_bootstrap_interval95"]
    t3 = j["source3_sample_size"]["W_by_tier"]
    tiers = ", ".join(f"{k}={v:.3f}" for k, v in t3.items())
    w = format(j["kendall_W_point"], ".4f")
    out.append(f"| {name} | {w} | [{m1[0]:.3f}, {m1[1]:.3f}] | [{s2[0]:.3f}, {s2[1]:.3f}] | {tiers} | not estimable |")

out += ["", "## S5. Pareto sets", "", "| Cohort | Pareto-optimal | Dominated |", "|---|---|---|"]
for name, d in present:
    p = f"{R}/{d}/rank_inversion_audit.json"
    if not os.path.exists(p): continue
    j = json.load(open(p))
    po = [x["method"] for x in j["pareto"] if x["pareto_optimal"]]
    dom = [x["method"] for x in j["pareto"] if not x["pareto_optimal"]]
    out.append(f"| {name} | {', '.join(po) or '-'} | {', '.join(dom) or '-'} |")

out += ["", "## S6. scANVI label-use fairness", "",
        "Classification: label-free = iLISI; label-using batch = batch ASW; label-using biology = cLISI, cell-type ASW, ARI.", "",
        "| Cohort | scANVI iLISI | scVI iLISI | scANVI rank on iLISI | Ranking incl. scANVI | Ranking excl. scANVI |",
        "|---|---|---|---|---|---|"]
for name, d in present:
    p = f"{R}/{d}/scanvi_fairness.json"
    if not os.path.exists(p): continue
    j = json.load(open(p))
    pm = {x["method"]: x for x in j["per_method"]}
    inc = ", ".join(f"{k}={v}" for k, v in j["ranking_with_scanvi"].items())
    exc = ", ".join(f"{k}={v}" for k, v in j["ranking_without_scanvi"].items())
    sa, sc_, sr = pm["scanvi"]["iLISI"], pm["scvi"]["iLISI"], pm["scanvi"]["rank_iLISI_label_free"]
    out.append(f"| {name} | {sa} | {sc_} | {sr} | {inc} | {exc} |")

out += ["", "## S7. Cell-type-stratified iLISI diagnostic (kidney cohort)", ""]
p = f"{R}/results_kidney/cilisi_diagnostic.csv"
if os.path.exists(p):
    df = pd.read_csv(p)
    out += ["Global neighbourhood-size sensitivity (normalised iLISI):", ""]
    piv = df[df.scope == "global"].pivot_table(index="method", columns="k", values="iLISI_norm").round(4).reset_index()
    out.append(md_table(piv))
    out += ["", "Observed versus permutation nulls (k = 90):", ""]
    sub = df[df.scope.isin(["observed_global", "null_global_permutation", "null_within_cell_type_permutation"])]
    out.append(md_table(sub[["method", "scope", "iLISI", "iLISI_norm", "sd"]].reset_index(drop=True)))

out += ["", "## S8. Referenced files", "",
        "- Pre-registration and deviation log: PREREGISTRATION.md (D1-D8)",
        "- Independent validation protocol: VALIDATION_PROTOCOL.md",
        "- Code audit: CODE_AUDIT.md",
        "- Reproducibility guide: REPRODUCIBILITY.md",
        "- Reference verification: REFERENCES_AUDIT.md",
        "- Unit tests: tests/test_rank_inversion.py (11 tests)"]

open(os.path.expanduser("~/research/bplus/SUPPLEMENTARY.md"), "w").write("\n".join(out))
print("SUPPLEMENTARY.md written with", len(present), "cohorts")
print("cohorts:", [n for n, _ in present])