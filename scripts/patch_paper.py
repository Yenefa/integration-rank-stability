import io, re, sys
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/PAPER.md"
t = io.open(p, encoding="utf-8").read()
orig = t

old1 = "An independent validation cohort from an unrelated study, selected by a rule locked before download, replicated all three structural criteria (method variance 85.5\u201399.1%; W = 0.376, run-level 95% CI [0.320, 0.504]; Harmony Pareto-dominates scVI) while producing a different winner \u2014 Harmony, which could not be displaced at any weight."
new1 = "Two independent validation cohorts from unrelated studies, both selected by rules locked before download, replicated all three structural criteria (method variance 85.5\u201399.1% and 79.1\u201399.8%; W = 0.376 and 0.328 with seed-bootstrap intervals excluding 0.7; Harmony Pareto-dominates scVI in both) while producing different winners \u2014 Harmony, which could not be displaced at any weight, in brain; scANVI in tonsil."
t = t.replace(old1, new1)

old2 = "on bone marrow (15,671 cells, 458-gene targeted panel), blood (16,000 cells, whole transcriptome), a kidney composition-imbalance stress cohort, and a brain white-matter single-nucleus cohort from an unrelated study."
new2 = "on six cohorts spanning five tissues \u2014 bone marrow (15,671 cells, 458-gene targeted panel), blood (16,000 cells, whole transcriptome), a kidney stress cohort whose batches do not mix, and two independent validation cohorts from unrelated studies, brain white matter and tonsil \u2014 180 integrations in total."
t = t.replace(old2, new2)

old3 = "5 methods \u00d7 3 seeds (0, 1, 2) \u00d7 2 cohort-size tiers = 30 integrations per cohort. Five cohorts have been completed (150 integrations); a sixth cohort (tonsil) was added under deviation D8 and is reported separately, giving 180 integrations in total."
new3 = "5 methods \u00d7 3 seeds (0, 1, 2) \u00d7 2 cohort-size tiers = 30 integrations per cohort, six cohorts, 180 integrations in total."
t = t.replace(old3, new3)

old4 = "Distinct cells analysed are therefore 15,671 (bone marrow primary) + 16,000 (blood) + 15,980 (kidney) + 17,648 (brain) = 65,299, plus 16,000 for the tonsil cohort."
new4 = "Distinct cells analysed are therefore 15,671 (bone marrow primary) + 16,000 (blood) + 15,980 (kidney) + 17,648 (brain) + 16,000 (tonsil) = 81,299."
t = t.replace(old4, new4)

io.open(p, "w", encoding="utf-8").write(t)
print("changed:", t != orig)
print("len before/after:", len(orig), len(t))