import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"

# ---------- title ----------
for fn in ["PAPER.md", "COVER_LETTER.md", "README.md", "SUBMISSION_CHECKLIST.md", "FINAL_AUDIT_REPORT.md"]:
    p = base + fn
    t = io.open(p, encoding="utf-8").read()
    before = t
    t = t.replace("# Quantifying and predicting rank instability in single-cell batch-integration benchmarks",
                  "# Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks")
    t = t.replace("**Manuscript title:** Quantifying and predicting rank instability in single-cell batch-integration benchmarks",
                  "**Manuscript title:** Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks")
    t = t.replace("We submit for your consideration an original research article entitled \"Quantifying and predicting rank instability in single-cell batch-integration benchmarks\".",
                  "We submit for your consideration an original research article entitled \"Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks\".")
    t = t.replace("# Integration rank stability — pre-registered evaluation",
                  "# Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks")
    if t != before:
        io.open(p, "w", encoding="utf-8").write(t)
        print("title updated in", fn)

# ---------- PAPER.md corrections ----------
p = base + "PAPER.md"
t = io.open(p, encoding="utf-8").read()
orig = t

old1 = "For lesion-state preservation the result is null: with the split performed strictly inside each donor and cell type, all five methods are indistinguishable (0.582\u20130.594, spread 0.012)."
new1 = ("For lesion-state preservation we observed no clear performance difference: with the split performed strictly inside each donor and cell type, the five methods span 0.582\u20130.594, a spread of 0.012. "
        "This is an absence of an observed difference, not a demonstration that the methods are equivalent.")
n1 = t.count(old1); t = t.replace(old1, new1)

old2 = "Yet Harmony is the *worst* of the five methods for annotation at author resolution, the unintegrated baseline is the best, and the dominance relation that makes the ranking so stable is exactly what prevents the composite from ever selecting the better method."
new2 = ("Yet Harmony is the second-lowest of the five methods on this task (scVI is lowest, 0.657) and the unintegrated baseline is the highest, and the dominance relation that makes the ranking so stable is exactly what prevents the composite from ever selecting a better method.")
n2 = t.count(old2); t = t.replace(old2, new2)

old3 = "- **T2, cell annotation at author resolution** — held-out kNN label transfer using the authors\u2019 own fine-grained labels"
new3 = ("- **T2, cell annotation at author resolution (transductive)** — held-out kNN label transfer using the authors\u2019 own fine-grained labels")
n3 = t.count(old3); t = t.replace(old3, new3)

io.open(p, "w", encoding="utf-8").write(t)
print("paper corrections:", n1, n2, n3)