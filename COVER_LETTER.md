# Cover Letter

**To:** The Editors, *Computational Biology and Chemistry*

**Date:** [to be completed by the corresponding author]

**Manuscript title:** Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks

---

Dear Editors,

We submit for your consideration an original research article entitled "Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks".

Batch-integration methods are routinely selected on the basis of benchmark leaderboards that are computed once, on one data configuration, with one composite score. Our study asks a narrower and, we believe, practically useful question: what can a benchmark say about the stability of its own ranking, using only quantities it already reports?

**What the study does.** We pre-registered five methods (unintegrated baseline, ComBat, Harmony, scVI, scANVI), five metrics (iLISI, batch ASW, cLISI, cell-type ASW, ARI), a fixed 0.4/0.6 composite weighting and the statistical decision rules before any expression data were loaded. We then ran 30 integrations per cohort (5 methods × 3 seeds × 2 cohort sizes) on public CZ CELLxGENE data from bone marrow, blood, kidney, brain and tonsil — 180 integrations in total — and audited the resulting leaderboards.

**What it finds.** Method identity dominates variance in every cohort (66.5–99.1%), while random seed contributes almost nothing for the three deterministic methods. Metric discordance is reproducible (Kendall's W = 0.36 and 0.34 in the two primary cohorts) but is not a generic property of metrics: the number of method pairs that can invert equals the number of Pareto-incomparable pairs, and is countable from the score table. We separate two quantities that benchmarks conflate — the distance from the chosen weight to the nearest *winner* change, and to the nearest inversion of *any* pair — and show that they differ by up to a factor of five within a single cohort. The same pre-registered weight left a first-place margin of 0.333 in bone marrow but 0.0003 in blood.

**Why it fits the journal.** The paper is a methodological evaluation in computational biology: it contributes an audit procedure, an explicit statement of the conditions under which a leaderboard can be trusted, and an honest account of where those conditions fail (including a cohort in which the batch-mixing metric becomes uninformative). We are explicit that the underlying mathematics — weight stability intervals for the weighted sum model — is established in the multi-criteria decision analysis literature (Mareschal 1988; O'Shea et al. 2026), and that our contribution is its systematic application to single-cell integration benchmarking together with the two-level stability distinction and the multi-cohort empirical audit.

**Reproducibility.** All code, the pre-registration with its full deviation log, the locked independent-validation protocol, unit tests for the mathematics, result tables and figures are available in a public repository. Raw data are public CZ CELLxGENE datasets, listed with identifiers and checksums.

**Declarations.** This manuscript is original, has not been published elsewhere, and is not under consideration at another journal. All authors have approved the submission. The authors declare no competing financial interests.

**Generative AI disclosure.** In accordance with Elsevier's policy, a declaration of any use of generative AI in manuscript preparation is included in the manuscript. [The corresponding author should confirm and complete this statement.]

We suggest the following reviewers with relevant expertise: [to be completed by the corresponding author].

We thank you for your consideration.

Yours sincerely,

[Corresponding author name]
[Affiliation]
[Email]
[ORCID]

---

### Notes for the corresponding author (delete before submission)

1. Author names, affiliations, ORCIDs, funding information and acknowledgements are **intentionally left blank**; they must be supplied by the authors. No author, advisor, funding body or institution has been added by the analysis pipeline.
2. The AI disclosure statement must follow Elsevier's template exactly (see `SUBMISSION_CHECKLIST.md`).
3. Reviewer suggestions are optional but recommended.
4. The manuscript is written for the subscription (non-open-access) route; see `SUBMISSION_CHECKLIST.md` for the verified fee position.
