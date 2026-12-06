import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/PAPER.md"
t = io.open(p, encoding="utf-8").read()
i = t.find("Two independent validation cohorts")
j = t.find("scANVI in tonsil.", i)
old = t[i:j+len("scANVI in tonsil.")]
print("OLD:", old[:80], "...", old[-60:])
new = ("An independent validation cohort from an unrelated study, selected by a rule locked "
       "before download, replicated all three structural criteria (method variance "
       "85.5\u201399.1%; W = 0.376; Harmony Pareto-dominates scVI) while producing a "
       "different winner \u2014 Harmony, which could not be displaced at any weight. A second, "
       "composition-balanced cohort added under deviation D8 also met all three criteria "
       "(79.1\u201399.8%; W = 0.328), but it contains 19,517 genes and therefore falls below the "
       "protocol threshold of 20,000, which was retained and not relaxed; it is reported as a "
       "supplementary validation carrying protocol deviation D9, not as a second fully "
       "compliant validation.")
t = t.replace(old, new)
io.open(p, "w", encoding="utf-8").write(t)
print("patched:", old != new)
