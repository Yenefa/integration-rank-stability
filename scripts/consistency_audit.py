"""Comprehensive portable submission audit for Computational Biology and Chemistry (cfd3833 sealed).

Checks:
  1. Exact numerical match across all 5 CSV cohorts + task_audit/task_weight_audit.csv
  2. Elsevier journal constraints (Abstract 150-250 words, Highlights 3-5 bullets <= 85 chars)
  3. Complete author metadata (Shuaichao An, ORCID 0009-0002-0918-5761, affiliation, email, CRediT, Funding)
  4. Citation integrity (all 44 alphabetical Elsevier-Harvard references cited in body; zero orphan DOIs/brackets)
  5. Sequential figure (Fig. 1-7) and table (Table 1-9) references and file presence
  6. Graphical Abstract Elsevier pixel/aspect-ratio specification (>= 1328x531 px)
  7. Zero stale draft phrases, superseded numbers, or DOCX LaTeX/markdown leaks
"""
import os, re, json, struct
import pandas as pd
import docx

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(ROOT, "PAPER.md")
COVER = os.path.join(ROOT, "COVER_LETTER.md")
SUPP = os.path.join(ROOT, "SUPPLEMENTARY.md")

paper_text = open(PAPER, encoding="utf-8").read()
cover_text = open(COVER, encoding="utf-8").read()
supp_text = open(SUPP, encoding="utf-8").read()

checks = []
def chk(name, ok, detail=""):
    checks.append({"check": name, "pass": bool(ok), "detail": str(detail)})

# 1. Margins & Kendall W against committed JSONs across all 5 CSV cohorts
cohort_expected = {
    "figures":        (0.333217, 0.203823, 0.3600, 4),
    "figures_blood":  (0.000284, 0.000284, 0.3440, 6),
    "figures_kidney": (0.287435, 0.054937, 0.0816, 10),
    "figures_brain":  (None,     0.025484, 0.3760, 3),
    "figures_tonsil": (0.358490, 0.358490, 0.3280, 3),
}
for d, (fp, fr, w_exp, inv_exp) in cohort_expected.items():
    ri = json.load(open(os.path.join(ROOT, d, "rank_inversion_audit.json"), encoding="utf-8"))
    ka = json.load(open(os.path.join(ROOT, d, "kendall_audit.json"), encoding="utf-8"))
    n_runs = len(pd.read_csv(os.path.join(ROOT, d, "runs.csv")))
    chk(f"{d}: 30 runs", n_runs == 30, n_runs)
    ok_fp = (ri["first_place_margin"] is None and fp is None) or (
        fp is not None and ri["first_place_margin"] is not None and abs(ri["first_place_margin"] - fp) < 5e-6
    )
    chk(f"{d}: first-place margin", ok_fp, ri["first_place_margin"])
    chk(f"{d}: full-ranking margin", abs(ri["full_ranking_margin"] - fr) < 5e-6, ri["full_ranking_margin"])
    chk(f"{d}: invertible pairs = {inv_exp}", ri["n_observable_inversions"] == inv_exp, ri["n_observable_inversions"])
    chk(f"{d}: tie-corrected Kendall W", abs(ka["kendall_W_point"] - w_exp) < 5e-4, ka["kendall_W_point"])

# 1b. Task-driven audit CSV verification
tw = pd.read_csv(os.path.join(ROOT, "task_audit", "task_weight_audit.csv"))
chk("task_weight_audit has 9 cohort-task rows", len(tw) == 9, len(tw))
chk("Blood T2 unreachable gap == 0.100", abs(float(tw.loc[(tw.cohort == "Blood") & (tw.readout == "T2_annotation_macro_f1"), "unreachable_gap"].iloc[0]) - 0.100) < 1e-4, "")
chk("Brain T2 unreachable gap == 0.0735", abs(float(tw.loc[(tw.cohort == "Brain") & (tw.readout == "T2_annotation_macro_f1"), "unreachable_gap"].iloc[0]) - 0.0735) < 1e-4, "")

# 2. Abstract word count (Elsevier CBAC: 150-250 words)
m_abs = re.search(r"## Abstract\s+(.*?)\s+\*\*Keywords:", paper_text, re.S)
abs_words = len(m_abs.group(1).split()) if m_abs else 0
chk("Abstract word count in [150, 250]", 150 <= abs_words <= 250, f"{abs_words} words")

# 3. Highlights (3-5 bullets, strictly <= 85 chars including spaces)
m_hl = re.search(r"## Highlights\s+(.*?)\s+---", paper_text, re.S)
hl_lines = [ln.strip()[2:].strip() for ln in (m_hl.group(1).splitlines() if m_hl else []) if ln.strip().startswith("- ")]
chk("Highlights count in [3, 5]", 3 <= len(hl_lines) <= 5, f"{len(hl_lines)} bullets")
for idx, h in enumerate(hl_lines, 1):
    chk(f"Highlight {idx} <= 85 chars", len(h) <= 85, f"{len(h)} chars: {h}")

# 4. Complete author metadata in PAPER.md and COVER_LETTER.md
for label, txt in [("PAPER.md", paper_text), ("COVER_LETTER.md", cover_text)]:
    chk(f"{label}: author Shuaichao An", "Shuaichao An" in txt, "")
    chk(f"{label}: ORCID 0009-0002-0918-5761", "0009-0002-0918-5761" in txt, "")
    chk(f"{label}: email sca331613@gmail.com", "sca331613@gmail.com" in txt, "")
    chk(f"{label}: Zhengzhou University of Science and Technology", "Zhengzhou University of Science and Technology" in txt, "")
    chk(f"{label}: title updated to Beyond Ranking Stability", "Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks" in txt, "")
chk("PAPER.md: no blank author/funding/AI placeholders", "[To be completed by the authors]" not in paper_text and "[NAME OF TOOL" not in paper_text, "")
chk("COVER_LETTER.md: has 5 suggested reviewers", "mark.robinson@mls.uzh.ch" in cover_text and "richard.oshea@ucc.ie" in cover_text, "")

# 5. References: 44 entries, alphabetical, all cited in body, all DOIs present, zero raw [34] brackets
body, refs_sec = paper_text.split("## References", 1)
ref_lines = [ln.strip() for ln in refs_sec.strip().splitlines() if ln.strip()]
chk("Reference count == 44", len(ref_lines) == 44, len(ref_lines))
surnames = [ln.split(",")[0].lower() for ln in ref_lines]
chk("References strictly alphabetical", surnames == sorted(surnames), "order verified")
uncited = []
for ln in ref_lines:
    surname = ln.split(",")[0].strip()
    ym = re.search(r",\s*(\d{4})\.", ln)
    yr = ym.group(1) if ym else ""
    if not (re.search(re.escape(surname), body) and yr in body):
        uncited.append(f"{surname} ({yr})")
chk("All 44 references cited in body", len(uncited) == 0, f"uncited={uncited}")
chk("All 44 references include https://doi.org/", all("https://doi.org/" in ln for ln in ref_lines), "")
chk("Zero stray numeric [34]/[38] citation brackets in body", not re.search(r"\[(?:9|3[4-9]|4[0-4])(?:,\s*\d+)?\]", body), "")

# 6. Figures 1-7 & Graphical Abstract & Tables 1-9
for fnum, fname in [
    (1, "fig1_framework.png"), (2, "fig2_metric_profile.png"), (3, "fig3_overall.png"),
    (4, "fig4_variance_rank.png"), (5, "fig5_weight_pareto.png"), (6, "fig6_cross_cohort.png"),
    (7, "fig7_task_reachability.png"),
]:
    fp = os.path.join(ROOT, "figures", fname)
    chk(f"Figure {fnum} file exists", os.path.exists(fp), fname)
    chk(f"Figure {fnum} cited in body", bool(re.search(rf"Figs?\.\s*[^)]*\b{fnum}\b", body)), "")
    chk(f"Figure {fnum} caption present", f"**Fig. {fnum}.**" in paper_text, "")

ga_path = os.path.join(ROOT, "figures", "graphical_abstract.png")
with open(ga_path, "rb") as fh:
    hdr = fh.read(24)
w_px, h_px = struct.unpack(">II", hdr[16:24])
chk("Graphical Abstract >= 1328x531 px", w_px >= 1328 and h_px >= 531, f"{w_px}x{h_px} px")

for tnum in range(1, 10):
    chk(f"Table {tnum} captioned in PAPER.md", f"**Table {tnum}.**" in paper_text, "")
    chk(f"Table {tnum} cited in prose", len(re.findall(rf"\bTable {tnum}\b", body)) >= 2, "")

# 7. Zero stale phrases / numbers
forbidden = [
    "120 integrations in total", "150 integrations in total",
    "four cohorts with a pre-registered", "Four cohorts were assembled",
    "with four cohorts we cannot", "empirical association across four cohorts",
    "run-level 95% CI", "An earlier version",
    "label-free component (iLISI, batch ASW)",
    "w^* = 0.734", "w^* = 0.401", "at w = 0.401", "W = 0.080",
    "0.472 and 0.344", "95% CI [0.320, 0.504]",
    "### Multi-criteria decision analysis", "66.5–99.1%",
    "itself.None of this",
]
for bad in forbidden:
    found_in = [nm for nm, t in [("PAPER.md", paper_text), ("COVER_LETTER.md", cover_text)] if bad in t]
    chk(f"No stale string: {bad}", len(found_in) == 0, f"found in {found_in}")

# 8. Word deliverables exist & zero DOCX formatting / stray-asterisk leaks across all 4 files
leak_tokens = [chr(96), r"\%", r"\min", r"\max", r"\arg", r"\text", r"\mathrm", r"\mathcal", "margin*", "0.0003*", "(b)*"]
valid_asterisk_re = re.compile(r"(?:w\*|m\*|Tonsil\*|A\*STAR|7,679\*|figures_\*|figures\*/|\.\*|\*The bone-marrow)")
for fn in ["Manuscript_CBAC.docx", "Highlights_CBAC.docx", "Cover_Letter_CBAC.docx", "Supplementary_Material_CBAC.docx"]:
    p = os.path.join(ROOT, "submission", fn)
    chk(f"Submission DOCX exists: {fn}", os.path.exists(p) and os.path.getsize(p) > 5000, os.path.getsize(p) if os.path.exists(p) else 0)
    if os.path.exists(p):
        d_obj = docx.Document(p)
        d_txt = "\n".join([par.text for par in d_obj.paragraphs] + [c.text for t in d_obj.tables for r in t.rows for c in r.cells])
        found_leaks = [(b, d_txt.count(b)) for b in leak_tokens if d_txt.count(b) > 0]
        chk(f"Zero LaTeX/backtick leaks in {fn}", len(found_leaks) == 0, found_leaks)
        cleaned = valid_asterisk_re.sub("", d_txt)
        stray_lines = [ln.strip()[:90] for ln in cleaned.splitlines() if "*" in ln]
        chk(f"Zero stray markdown asterisks in {fn}", len(stray_lines) == 0, stray_lines[:5])
        stray_under = [ln.strip()[:90] for ln in d_txt.splitlines() if re.search(r"(?:^|\s)_[^\s]|[^\s]_(?:\s|[.,;:)]|$)", ln)]
        chk(f"Zero stray markdown underscores in {fn}", len(stray_under) == 0, stray_under[:5])

df_out = pd.DataFrame(checks)
fails = df_out[~df_out["pass"]]
print(f"AUDIT SUMMARY: {len(df_out)} checks | {int(df_out['pass'].sum())} passed | {len(fails)} failed")
if len(fails):
    print("\nFAILED CHECKS:")
    print(fails.to_string(index=False))
    raise SystemExit(1)
else:
    print("ALL SUBMISSION CONSISTENCY CHECKS PASSED")
    for _, r in df_out[df_out["check"].str.contains("Abstract|Highlight|Graphical|Reference count|task_weight")].iterrows():
        print(f"  [PASS] {r['check']}: {r['detail']}")
