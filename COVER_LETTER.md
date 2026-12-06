# Cover Letter

**To:** The Editors, _Computational Biology and Chemistry_

**Date:** December 7, 2026

**Manuscript title:** Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks

**Article type:** Full Length Research Article

---

Dear Editors,

I submit for your consideration an original research article entitled _"Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks"_ for publication in _Computational Biology and Chemistry_.

Single-cell batch-integration methods are routinely selected from benchmark leaderboards computed once, on one data configuration, under a single composite weighting. This study addresses two practical questions for computational biology benchmarking: first, what can a benchmark diagnose about the stability of its own ranking directly from the score table it already produces; and second, even when a leaderboard is maximally stable, can any choice of composite weights actually select the best-performing method for a concrete downstream biological task?

**Study design.** Five integration methods (unintegrated PCA baseline, ComBat, Harmony, scVI, and scANVI), five evaluation metrics (iLISI, batch ASW, cLISI, cell-type ASW, and ARI), a fixed 0.4/0.6 batch/biology composite weighting, and three falsifiable hypotheses were pre-registered before loading expression data. Thirty integrations per cohort (5 methods × 3 seeds × 2 cohort-size tiers) were executed across six public human cohorts spanning five tissues from CZ CELLxGENE Discover (bone marrow primary, bone marrow donor-batch sensitivity, blood, kidney stress test, brain white matter independent validation A, and tonsil supplementary validation B)—180 integrations and 81,299 distinct cells in total—followed by a post hoc downstream supervision split and a task-driven weight audit across four cohorts and three tasks (20 embedding recomputations at `t100`, seed 0; deviation D10).

**Principal findings.** Method identity dominated metric variance across every cohort (66.5–99.8%), whereas random seed contributed minimally (and was structurally zero for the three deterministic methods). Cross-metric discordance was reproducible across non-stress tissues (tie-corrected Kendall's $W = 0.328\text{–}0.376$; $0.082$ in the unmixable kidney stress cohort) and matched the set of Pareto-incomparable method pairs exactly. Separating the **first-place stability margin** from the **full-ranking stability margin** revealed divergences up to 5.2-fold within one tissue cohort (14.1-fold under donor batches); the identical pre-registered weight ($w = 0.40$) left a first-place margin of $0.3332$ in bone marrow but only $0.0003$ in blood ($w^{\ast} = 0.4003$). Most importantly, the task-driven audit using the exact upper envelope demonstrated that **ranking stability and task-optimality are distinct properties**: for transductive cell annotation at original author label resolution (T2), no weighting $w \in [0, 1]$ could select the task-optimal method in either blood (ComBat optimal; unreachable gap $0.100$) or the maximally stable brain leaderboard (unintegrated optimal; Harmony second-lowest; unreachable gap $0.074$), while within-donor multiple-sclerosis lesion-state preservation (T3) showed no clear performance difference across methods (0.582–0.594).

**Protocol transparency (deviation D9).** In the interest of full methodological transparency, I highlight one pre-specified inclusion deviation. The locked independent validation protocol specified $>20{,}000$ genes; the mechanically selected brain white-matter cohort (20,110 genes) satisfied this rule in full and replicated 3/3 structural criteria. A second, composition-balanced tonsil cohort added under deviation D8 also met 3/3 criteria, but after download was found to contain 19,517 genes. Rather than relaxing the threshold post hoc, the 20,000-gene rule was retained, the shortfall was logged as deviation D9, and tonsil is reported explicitly as supplementary validation rather than a second fully compliant validation.

**Fit with _Computational Biology and Chemistry_.** This manuscript is a quantitative methodological study in computational biology: it contributes a zero-cost score-table stability audit, formalizes task-optimum reachability on integration composites using the exact upper envelope, documents honestly where metrics and leaderboards fail (including an unmixable kidney cohort verified with within-cell-type permutation controls), and delimits its claims carefully. I explicitly credit the underlying mathematical foundations to multi-criteria decision analysis (Mareschal, 1988; Lahdelma et al., 1998; Corrente et al., 2013; O'Shea et al., 2026), credit the prior scIB full weight sweep to Chen (2026), and make no claim of priority over benchmark-validity concepts in machine learning.

**Reproducibility and submission materials.** All scripts, locked pre-registration and deviation logs (`D1–D10`), unit tests for the critical-weight mathematics (11/11 passing), result tables (`downstream/` and `task_audit/`), seven publication-grade figures (`Fig. 1–7`), Graphical Abstract, Highlights, and Supplementary Material (`Tables S1–S10`) are prepared in the submission package and accompanying repository (`https://github.com/Yenefa/integration-rank-stability`, to be made public or provided via Zenodo DOI/reviewer archive upon submission). Raw datasets are public CZ CELLxGENE H5AD files documented with dataset identifiers and SHA-256 checksums.

**Declarations.** This manuscript is original, has not been published previously, and is not under consideration elsewhere. The author approves the manuscript and submits it to _Computational Biology and Chemistry_ under the traditional subscription publication route. This research received no external funding, and the author declares no competing financial interests. In accordance with Elsevier's policy, a declaration regarding generative AI and AI-assisted technologies in manuscript preparation is included in the manuscript.

**Suggested independent reviewers:**

1. **Prof. Dr. Mark D. Robinson** — Department of Molecular Life Sciences & Swiss Institute of Bioinformatics, University of Zurich, Switzerland (`mark.robinson@mls.uzh.ch`). _Expertise:_ single-cell batch-mixing and subpopulation evaluation metrics (CellMixS; Luo et al., 2025).
2. **Dr. Malte D. Luecken** — Institute of Computational Biology / Institute of Lung Health and Immunity, Helmholtz Munich, Germany (`malte.luecken@helmholtz-munich.de`). _Expertise:_ atlas-level single-cell data integration benchmarking (scIB).
3. **Prof. Dr. Uwe Ohler** — Berlin Institute for Medical Systems Biology, Max Delbrück Center (MDC), Germany (`Uwe.Ohler@mdc-berlin.de`). _Expertise:_ critical assessment of single-cell integration metrics and silhouette limitations.
4. **Dr. Jinmiao Chen** — Bioinformatics Institute / Singapore Immunology Network (A*STAR) & Duke-NUS Medical School, Singapore (`chen_jinmiao@a-star.edu.sg`). _Expertise:_ single-cell batch-effect correction benchmarking.
5. **Dr. Richard O'Shea** — University College Cork, Ireland (`richard.oshea@ucc.ie`). _Expertise:_ exact weight stability intervals for multi-criteria decision analysis using the weighted sum model.

Thank you for your time and consideration.

Sincerely,

**Shuaichao An**  
School of Big Data and Artificial Intelligence  
Zhengzhou University of Science and Technology  
Zhengzhou, Henan, China  
Email: sca331613@gmail.com  
ORCID: https://orcid.org/0009-0002-0918-5761
