# Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks

**Running title:** Predictable rank instability in integration benchmarks

---

## Abstract

Batch integration is a prerequisite for most multi-cohort single-cell analyses, and method choice is routinely justified by benchmark leaderboards computed once, on one data configuration, with one composite score. That a leaderboard moves when its weighting moves is already established in the single-cell literature and, more fundamentally, is a textbook result in multi-criteria decision analysis (MCDA): weight stability intervals for the weighted sum model have been known since Mareschal (1988). We therefore do not claim the phenomenon, nor the mathematics. We ask what a single-cell integration benchmark can say about *its own* instability, and audit four public cohorts with a pre-registered design: five methods (unintegrated baseline, ComBat, Harmony, scVI, scANVI), five metrics (iLISI, batch ASW, cLISI, cell-type ASW, ARI), 30 integrations per cohort (5 methods × 3 seeds × 2 cohort sizes), on six cohorts spanning five tissues — bone marrow (15,671 cells, 458-gene targeted panel), blood (16,000 cells, whole transcriptome), a kidney stress cohort whose batches do not mix, and two independent validation cohorts from unrelated studies, brain white matter and tonsil — 180 integrations in total. Method identity dominated variance in every cohort (66.5–99.8%). Metric discordance was reproducible (Kendall's W = 0.360 and 0.344, run-level 95% CI upper bounds 0.472 and 0.344) and was exactly the set of Pareto-incomparable method pairs. Two stability margins must be distinguished: the distance from the chosen weight to the nearest winner change (first-place margin) and to the nearest inversion of any pair (full-ranking margin). The pre-registered 0.4 weight sat 0.333 from the nearest winner change in bone marrow but 0.0003 in blood, where the winner flips at w = 0.4003. An independent validation cohort from an unrelated study, selected by a rule locked before download, replicated all three structural criteria (method variance 85.5–99.1%; W = 0.376; Harmony Pareto-dominates scVI) while producing a different winner — Harmony, which could not be displaced at any weight. A second, composition-balanced cohort added under deviation D8 also met all three criteria (79.1–99.8%; W = 0.328), but it contains 19,517 genes and therefore falls below the protocol threshold of 20,000, which was retained and not relaxed; it is reported as a supplementary validation carrying protocol deviation D9, not as a second fully compliant validation. We propose that benchmarks report the Pareto set, both margins and the count of invertible pairs, all computable from the score table at no additional cost. A task-driven audit then asks the question that matters in practice: for a given research task, can any weight make the composite champion the best method? In two of four cohorts the answer was no. In the brain cohort the leaderboard was at its most stable - one method Pareto-optimal, only three of ten pairs invertible, the winner undisplaceable at any weight - and that same dominance prevented the composite from ever selecting the method that was actually best for cell annotation at the authors’ own label resolution. Stability and task-optimality are different properties, and a stable leaderboard can be systematically wrong for a specific task.

---

## Introduction

Batch integration removes technical variation between single-cell datasets while preserving biological structure. The methods in common use span empirical Bayes correction (ComBat; Johnson et al. 2007), clustering-guided linear correction (Harmony; Korsunsky et al. 2019), and deep generative models (scVI; Lopez et al. 2018; scANVI; Xu et al. 2021). Practitioners select among them using benchmark leaderboards, most influentially the atlas-level benchmark of Luecken et al. (2022), which evaluated 68 method–preprocessing combinations across 13 tasks with 14 metrics.

Two earlier observations already implied that such leaderboards are not stable properties of the methods. Tran et al. (2020) recommended a partly different method set than later benchmarks, and Lütge et al. (2021) showed that batch-mixing metrics are not interchangeable, differing in scalability, sensitivity and their handling of unequal cell-type composition.

A second, older literature addresses the same structure from outside single-cell genomics. Aggregating several criteria into one ranking is the central problem of multi-criteria decision analysis. Mareschal (1988) defined weight stability intervals — the range of a single weight within which the ranking of alternatives does not change — and O'Shea et al. (2026) derived exact weight stability intervals for the weighted sum model, using Pareto dominance to identify the most sensitive weights. Stochastic multicriteria acceptability analysis (Lahdelma et al. 1998) provides rank acceptability indices, which formalise precisely the distinction between "how often does this alternative come first" and "how stable is the whole ranking". Rank reversal in AHP and other outranking methods has been studied since Belton & Gear (1983), and composite-indicator sensitivity analysis is an established methodology (Saisana et al. 2005; Billaut et al. 2009 applied it to the Shanghai university ranking). In benchmark research outside biology, Oyarhoseini et al. (2026) separate top-k stability from global rank agreement.

Two terminological points matter. First, "rank reversal" in the MCDA literature usually denotes reversal caused by adding or removing an alternative (a violation of independence of irrelevant alternatives); the phenomenon studied here is reversal caused by changing the weights of a fixed alternative set. Second, the mathematical fact that Pareto-incomparable alternatives invert at a computable weight is a corollary of the weighted sum model, not a new theorem.

Three recent lines of work sharpened this into a research problem. Chen (2026) re-analysed the public scIB benchmark and swept the batch-versus-biology weight across 1,001 values: the leading method changed at weight 0.641 and again at 0.645, and at the most discordant weights Kendall's τb fell to 0.494 with 25.2% of method pairs inverted. Rautenstrauch & Ohler (2026) demonstrated that silhouette-based metrics violate their own assumptions in the integration setting and cannot reliably assess either batch removal or biological conservation. Myradov et al. (2026) evaluated existing metrics under composition imbalance, partial cell-type overlap, heterogeneous density and differing cluster geometry, showed that rankings can change substantially with data characteristics, and proposed sBEE as a replacement. In parallel, Jain (2026) measured how much embeddings change under seed variation alone (scVI stability 0.258–0.526), Zagaria et al. (2026) found that 40.46% of cells change cluster assignment across 100 seeds in Scanpy, Maan et al. (2024) showed with 2,600 integrations that dataset imbalance alters clustering, classification, differential expression, mapping and trajectory inference, and Kassab et al. (2026) and Park & Hauschild (2024) added hyper-parameter and preprocessing sensitivity.

Taken together, these studies establish that integration rankings depend on evaluation configuration. They do not establish *which* configurational changes can flip *which* pairs, nor give a criterion that a practitioner can apply before running a benchmark. Each study characterises a different axis descriptively; none provides a predictive rule.

Here we ask what a single-cell integration benchmark can say about its own instability, using only quantities it already reports. We make three contributions, and we are explicit about what each is not. First, we apply the weight-stability-interval framework to integration leaderboards and show empirically that the number of invertible method pairs equals the number of Pareto-incomparable pairs, so a benchmark can count its own instability from its score table before choosing a weight; the closed form for the critical weight is the two-alternative, two-criterion special case of Mareschal (1988). Second, we separate two quantities that benchmarks conflate — first-place stability and full-ranking stability — and show that they differ by up to a factor of five within the same cohort. Third, we audit four cohorts with a pre-registered design and report where the conclusions hold and where they do not, including a case in which the metric itself becomes uninformative.

We do not claim that rankings change with weighting: Chen (2026) has swept the scIB benchmark across 1,001 weights and reported winner flips at 0.641 and 0.645 with up to 25.2% of method pairs inverted. We also do not propose a new integration metric. Our claim is narrower: that the stability of an integration leaderboard is a computable property of its score table, and that reporting it changes how the leaderboard should be read.

We deliberately do not propose a new metric; sBEE (Myradov et al. 2026) and scIB-E (Yi et al. 2025) already address metric design. Our contribution is orthogonal: given whatever metrics a benchmark uses, when can its ranking be trusted?

### Pre-registered hypotheses

- **H1.** scVI and scANVI achieve higher batch-mixing scores than Harmony and ComBat.
- **H2.** Method ranking is sensitive to metric composition: Kendall's W < 0.7 across single-metric rankings.
- **H3.** Seed and cohort-size variance is non-negligible relative to between-method differences: method main effect < 50% of variance.

All three were registered, together with the metrics, weights and decision rules, before expression data were read (Supplementary File 1).

---

## Methods

### Data

All data were obtained from CZ CELLxGENE Discover (CZI Cell Science Program et al. 2025) using census mirror 2025-11-17. Four cohorts were assembled (Table 1). All datasets are human, primary data, with cell-type labels from the original authors mapped to the Cell Ontology — labels independent of the integration procedures evaluated here.

**Table 1. Cohorts.**

| Cohort | Datasets | Tissue | Platform | Cells after QC | Genes | Donors | Cell types | Role |
|---|---|---|---|---|---|---|---|---|
| Bone marrow, targeted panel | 2 | bone marrow | BD Rhapsody Targeted mRNA | 15,671 | 458 | 21 | 18 | primary |
| Bone marrow, donor batch | 1 | bone marrow | BD Rhapsody Targeted mRNA | 7,679 | 458 | 15 | 16 | sensitivity |
| Blood, whole transcriptome | 2 | blood | 10x 5' v1 | 16,000 | 3,000 / 35,477 | 10 | 13 | replication |
| Kidney, unmixable batches | 2 | kidney | 10x 5' v1 / 3' v2 | 15,980 | 3,000 / 31,875 | 18 | 5 | stress test |
| Brain white matter, single nucleus | 1 | brain | 10x 3' v2 | 17,648 | 3,000 / 20,110 | 9 | 10 | independent validation A |
| Tonsil | 1 | tonsil | 10x 3' v2 + 5' v1 | 16,000 | 3,000 / 19,517 | 7 | 14 | supplementary validation (protocol deviation D9) |

The brain cohort was selected by a mechanical rule fixed and committed before any of its data were downloaded (Supplementary File 2): human, primary, 10x whole transcriptome, ≥ 8 donors, 10,000–40,000 cells, ≥ 10 cell types, from a collection not used by any other cohort, and the first such dataset by collection identifier. Its batch axis is donor.

The brain cohort turned out not to be composition-balanced (mean donor Jensen–Shannon divergence 0.143, against 0.006 for the blood cohort). Under deviation D8 the balance criterion was made operational and evaluated **before download** from Census obs metadata, and a second cohort was added without replacing the first: tonsil, with mean donor JSD 0.032, 7 donors and 14 cell types after filtering.

The tonsil dataset contains **19,517 genes and therefore does not meet this study's own inclusion criterion of more than 20,000 genes**. That criterion was retained and not relaxed. The failure is of an inclusion criterion we set, not of scientific validity: the dataset is still whole-transcriptome sequencing, because the distinction between whole-transcriptome and targeted sequencing turns on the experimental technique (10x 3' v2 and 5' v1 here, against a BD Rhapsody targeted panel of 458 genes in the primary cohort) and not on the gene count. The criterion could not be evaluated before download because the dataset metadata endpoint used in this study did not return a feature count, and the 10x assay served only as a pre-download proxy that this dataset shows to be insufficient; reading the var layer of the Census SOMA object would not necessarily have required downloading expression data, and the actual obstacle in our environment was unstable SOMA access. Both of these statements rest on our own execution log and were not independently verified. The shortfall is registered as deviation D9, and the tonsil cohort is consequently reported as a **supplementary validation carrying a protocol deviation**, not as a second fully compliant validation. The brain cohort (20,110 genes) is the only independent validation cohort that satisfies the protocol in full. All 30 tonsil runs are retained, and no further experiments were added.

### Pre-processing

Fixed before any expression data were read: cell types retained if present in ≥ 2 datasets and ≥ 1% of the combined cohort; at most 8,000 cells sampled per dataset with a fixed seed; two cohort-size tiers (50% and 100%); removal of cells with fewer than max(50, 10% of panel) genes — capped at 200 — or more than 20% mitochondrial counts; genes restricted to the intersection across datasets; 3,000 highly variable genes selected per tier with `batch_key = dataset_id`; log-normalisation for all methods, raw counts retained for scVI and scANVI.

### Methods compared

Unintegrated PCA baseline; ComBat; Harmony; scVI (n_layers = 2, n_latent = 30, n_hidden = 128, dropout 0.1, ≤ 400 epochs with early stopping); scANVI (initialised from the trained scVI model, 100 epochs, cell-type labels used for training only). Downstream parameters were identical across methods (n_neighbors = 15, Leiden resolution 1.0).

### Experimental design

5 methods × 3 seeds (0, 1, 2) × 2 cohort-size tiers = 30 integrations per cohort, six cohorts, 180 integrations in total.

**Cohort accounting.** The completed cohorts span four tissues (bone marrow, blood, kidney, brain); the sixth adds tonsil, making five tissues. The bone-marrow donor-batch cohort re-analyses the leukemic bone-marrow dataset alone (donor identifiers AML3, Q59, AML1, AML127 and others), which is one of the two datasets composing the primary bone-marrow cohort. Its 7,679 cells are an **independent random sample** from the same 31,586-cell source dataset, so they may overlap partially with the primary cohort's sample; the overlap was not quantified, and these cells are **not** counted again in any total. Distinct cells analysed are therefore 15,671 (bone marrow primary) + 16,000 (blood) + 15,980 (kidney) + 17,648 (brain) + 16,000 (tonsil) = 81,299.

### Metrics

Batch removal: iLISI and batch silhouette width. Biological conservation: cLISI, cell-type silhouette width, and ARI of Leiden clusters against author labels. Graph metrics were computed with scib 1.1.7; silhouette and ARI with the same package. Composite score: 0.4 × mean(batch metrics) + 0.6 × mean(biological metrics) on min–max normalised values across all runs of a cohort.

### Statistical analysis

Variance decomposition of each metric and of the composite into method, seed and cohort-size components. Kendall's W of method rankings across the five metrics with a 1,000-resample bootstrap interval. Effect sizes reported as mean differences; p-values not used as sole evidence. Training objectives were never used as evaluation metrics.

### Rank-inversion analysis (post hoc, registered as deviation D6)

For methods a and b with batch-removal scores $B$ and biological-conservation scores $G$, the composite is $S_w = wB + (1-w)G$. Writing $\Delta B = B_a - B_b$ and $\Delta G = G_a - G_b$, the score difference is $S_a(w) - S_b(w) = w\,\Delta B + (1-w)\,\Delta G$, which vanishes at

$$w^* = \frac{\Delta G}{\Delta G - \Delta B}$$

This is the two-alternative, two-criterion case of the weight stability interval of Mareschal (1988). An inversion is observable only if $0 < w^* < 1$; a method at least as good on both axes (Pareto dominance) can never be overtaken. The leaders on either side of the crossing are determined at the ends of the weight interval — at $w = 0$ the leader is the method with the larger $G$, at $w = 1$ the one with the larger $B$ — rather than assumed from the sign of $\Delta G$ alone. All arithmetic uses unrounded floating-point values; rounding is applied for display only. The implementation is covered by eleven unit tests (`tests/test_rank_inversion.py`), including strict dominance, endpoint ties, exact ties, parallel score functions, simultaneous multi-way crossings and crossings between non-champion methods.

Two margins were computed relative to the pre-registered weight $w_{pre} = 0.4$:

- **first-place margin**: distance to the nearest critical weight at which the top-ranked method changes;
- **full-ranking margin**: distance to the nearest critical weight at which *any* pair inverts.

These are distinct quantities and were reported separately throughout.

### Quantifying donor composition balance

Where the batch axis is donor, the difficulty of the integration task depends on how differently donors are composed. We quantified this before downloading any expression data, using only the Census obs layer (donor × cell-type counts): for each donor we computed the Jensen–Shannon divergence between that donor's cell-type distribution and the pooled cohort distribution, and report the mean and maximum across donors. This makes "composition-balanced" an operational, pre-download criterion rather than a qualitative judgement.

### Cell-type-stratified batch mixing (CiLISI diagnostic)

To test whether a low iLISI reflects genuine non-mixing or an artefact of cell-type composition being confounded with batch, we recomputed iLISI on neighbourhood graphs built *within* each cell type (≥ 100 cells, ≥ 2 batches present), using the standard median-of-Simpson-index definition and $(iLISI - 1)/(n_{batches} - 1)$ normalisation. This was applied to the unintegrated and Harmony embeddings.

### Label-use fairness of scANVI

scANVI is trained with the same cell-type labels against which cLISI, cell-type ASW and ARI are computed. We therefore separated the metrics into a label-free component (iLISI, batch ASW) and a label-dependent component (cLISI, cell-type ASW, ARI), ranked the methods on each, and reported the rank shift of scANVI together with its supervision gain over scVI.

### Task readouts and the task-driven audit (post hoc, deviation D10)
Three task readouts are computed on the saved embeddings, described in the Results. T1 and T2 are computed for all four cohorts with embeddings; T3 is computed only in the brain cohort, where the MS lesion annotation varies within donors.

**Task-optimum reachability.** For each task we ask whether the evaluation system is capable of selecting the method that is actually best for that task. Formally, let `champion(w)` be the method maximising the composite at weight `w`, and let `m*` be the task-optimal method. The task optimum is *reachable* if there exists `w` with `m* ∈ champion(w)`; the **reachable window** is the union of exact weight segments in which that holds. When the window is empty, no weighting of the composite can select the best method for that task, and the audit reports the **unreachable gap**: the difference between the task-optimal score and the best score attainable through the composite at any weight.

The audit uses the exact winner trajectory (upper envelope) from `rankinversion.py` rather than a weight grid, so that a very narrow reachable window cannot be misjudged as empty. A 1001-point scan was used in an earlier version and produced identical conclusions in all eight cohort–task combinations.

**Transductive evaluation.** T1 and T2 are transductive: embeddings were computed on the full cohort and the hold-out split is taken at random across cells, so test cells were integrated together with training cells. These scores measure how well the integrated representation separates the labels; they do not estimate performance on donors absent from the integration, and no claim about generalization to unseen donors is made. T3 avoids the donor component by splitting strictly inside each donor.

The T3 measurement was first attempted with a pooled split; that version appeared to show ComBat ahead of Harmony by 8 points, but the difference was driven by donor effects rather than by lesion biology, so the within-donor split is the one reported.
### Downstream consequence readouts (post hoc, deviation D10)

Embeddings were not stored during the main experiment. To obtain them without adding experimental conditions, the five integrations were recomputed at the identical design and seed (t100, seed 0) for three cohorts — 15 recomputations, written to disk so that no further recomputation is required. These are recomputations of existing conditions, not new runs, and the total of 180 experimental integrations is unchanged.

On each embedding we computed: per-cell-type silhouette width (Euclidean); per-cell-type kNN purity at k = 15; Leiden clustering (resolution 1.0, fixed seed) followed by, for each type, the best cluster F1; and held-out label transfer, in which a kNN classifier (k = 15) is trained on a stratified 50% of cells and evaluated on the rest, reported as per-type accuracy and macro F1. Cell types below 2% of the cohort are treated as rare.

### Implementation notes that constrain interpretation

PCA, ComBat and Harmony are deterministic in this implementation (the Harmony call uses the default fixed random state), so their seed-to-seed variation is exactly zero and the seed factor is informative only for scVI and scANVI. Leiden clustering used a fixed `random_state = 0`, so the seed variance of ARI reflects model initialisation only and is a lower bound on total clustering variability.

### Software

Python 3.12, scanpy 1.12.6, anndata 0.13.5, scvi-tools 1.5.2, harmonypy, scib 1.1.7, PyTorch 2.4.0+cu121 on an NVIDIA RTX 4060 Laptop GPU (8 GB), CUDA 12.1, driver 531.97.

---

## Results

### Primary cohort: two of three pre-registered hypotheses were refuted

All 30 runs completed. Composite scores (mean ± SD over six runs per method) were scANVI 0.844 ± 0.026, Harmony 0.482 ± 0.008, scVI 0.335 ± 0.017, unintegrated 0.242 ± 0.007, ComBat 0.065 ± 0.006.

**H1 was refuted.** Harmony achieved the highest batch mixing (iLISI 0.480 ± 0.045), above scVI (0.380 ± 0.058) and scANVI (0.330 ± 0.052). On batch ASW Harmony also led (0.953 vs 0.934 and 0.926). ComBat scored below the unintegrated baseline on iLISI (0.036 vs 0.124), that is, on this cohort it degraded batch mixing.

**H2 was supported as a descriptive statement.** Kendall's W across the five metrics was 0.360 (tie-corrected), below the pre-registered 0.7 threshold, and 15 of 50 method-pair × metric comparisons (30.0%) inverted relative to an iLISI baseline.

We separate four sources of variation and do not treat them as interchangeable:

| Source | How it was probed | Bone-marrow result |
|---|---|---|
| Metric selection | resampling the five metrics; leave-one-metric-out | interval 0.264–0.840; leave-one-out 0.168–0.304 |
| Algorithm run | resampling seeds **jointly across methods** (pairing preserved); leave-one-seed-out | interval 0.312–0.360; leave-one-out 0.32–0.36 |
| Sample size | W computed within each tier | t50 0.36, t100 0.44 |
| Biological population | not estimable from this design | — |

The fourth source cannot be estimated here: the runs within a cohort share the same cells, the two size tiers are not independent biological replicates, three of the five methods are deterministic in our implementation (ComBat, Harmony and the unintegrated baseline have exactly zero seed variance), and only three seeds per method were run. We therefore report W as a descriptive quantity with conditional uncertainty, and make **no claim of statistical significance and no population-level confidence interval**. An earlier version reported [0.264, 0.840] as a "95% CI"; that interval measures metric-selection sensitivity and is now labelled as such.

**H3 was refuted.** The method factor accounted for 95.0–99.8% of variance in every metric and in the composite; seed ≤ 0.1%, cohort-size tier ≤ 3.5%. Within the stochastic methods the seed spread of iLISI was 0.037–0.060 for scVI and 0.019–0.021 for scANVI — real but small relative to between-method gaps.

### Rank instability is exactly Pareto incompatibility

Sweeping the batch weight from 0 to 1 revealed a single winner change, at $w^* = 0.734$ (scANVI → Harmony). The pre-registered weight of 0.4 lies 0.334 away from it.

Pairwise thresholds were heterogeneous (Table 2). Four of ten pairs invert somewhere in the unit interval; the remaining six never do. The reason is visible in the two-dimensional score plane: only Harmony (batch 0.957, biology 0.166) and scANVI (0.667, 0.961) are Pareto-optimal; scVI, ComBat and the unintegrated baseline are dominated.

**Table 2. Pairwise inversion thresholds, bone-marrow cohort (directions verified at $w=0$).**

| Pair | $w^*$ | Direction |
|---|---|---|
| ComBat vs scVI | 0.0626 | ComBat > scVI for $w<0.0626$; scVI > ComBat above |
| scVI vs unintegrated | 0.1962 | unintegrated > scVI for $w<0.1962$; scVI > unintegrated above |
| Harmony vs scANVI | 0.7332 | **scANVI > Harmony for $w<0.7332$; Harmony > scANVI above** (the global winner flip) |
| scANVI vs scVI | 0.9089 | scANVI > scVI for $w<0.9089$; scVI > scANVI above |
| other 6 pairs | none in (0,1) | dominated pairs never invert |

An earlier version of this table reported the Harmony–scANVI direction reversed, and an earlier version of the Methods section stated the critical weight with the denominator sign reversed ($w^* = \Delta G/(\Delta B-\Delta G)$, which yields $-w^*$). Both have been corrected, and the sign convention is now covered by a unit test.

**Table 3. The two stability margins at the pre-registered weight 0.4.**

| Cohort | First-place margin | Full-ranking margin | Nearest inverting pair |
|---|---|---|---|
| Bone marrow | 0.3332 | 0.2038 | scVI vs unintegrated (0.1962) |
| Blood | 0.0003 | 0.0003 | Harmony vs scANVI (0.4003) |
| Kidney (stress) | 0.2874 | 0.0549 | Harmony vs scVI (0.4549) |
| Brain (validation A) | none (winner fixed) | 0.0255 | scVI vs unintegrated (0.3745) |
| Tonsil (validation B) | 0.3585 | 0.3585 | Harmony vs scANVI (0.7585) |

The two margins differ by up to a factor of five in the same cohort (kidney), so a benchmark that reports only one of them is not reporting the same quantity as a benchmark that reports the other.

The strongest single result is that **Harmony strictly dominates scVI** (batch 0.957 vs 0.758; biology 0.166 vs 0.052). No weighting of the composite can rank scVI above Harmony. Excluding scANVI — the only method trained with the evaluation labels — left Harmony as the winner at every weight, with no inversion at all.

Removing both silhouette metrics, whose assumptions are known to be violated (Rautenstrauch & Ohler 2026), preserved the ordering (scANVI 0.819, Harmony 0.514, scVI 0.325, unintegrated 0.188, ComBat 0.092), so the composite conclusion does not depend on them.

### Replication in a whole-transcriptome cohort: structure conserved, winner not

The blood cohort reproduced the structural findings but not the specific ranking. Composite scores were scANVI 0.741 ± 0.045 and Harmony 0.741 ± 0.045 (statistically indistinguishable), unintegrated 0.664 ± 0.002, ComBat 0.498 ± 0.068, scVI 0.399 ± 0.020. Kendall's W was 0.344 (run-level 95% CI 0.144–0.344); method variance was 66.5–98.3%.

Three features replicated: metric discordance (W ≈ 0.34–0.36 in both cohorts), method-dominated variance, and strict dominance of scVI by Harmony (batch 0.846 vs 0.755; biology 0.672 vs 0.162).

Two features did not. First, the winner flip occurred at $w^* = 0.401$, only 0.001 from the pre-registered weight of 0.4; the same weighting that was safely inside the scANVI region in bone marrow sits exactly on the boundary in blood. Second, the unintegrated baseline became Pareto-optimal and ranked third (0.664), whereas in bone marrow it was dominated and fourth. Cohort-size tier also mattered more in blood, contributing 29.8% of ARI variance versus 0.1% in bone marrow.

### Changing the batch axis changes the leaderboard

Re-running the same design on a single bone-marrow cohort with donor as the batch axis (15 donors, 7,679 cells) produced a different order: scANVI 0.670, ComBat 0.354, unintegrated 0.323, scVI 0.311, Harmony 0.307, with Kendall's W = 0.144 (run-level 95% CI 0.056–0.176). Harmony moved from first on batch mixing to last on the composite; ComBat moved from last to second. Because this comparison also changes the cell set, we report it as a sensitivity observation rather than a controlled contrast.

### Stress test: when the metric assumptions fail

The kidney cohort was intended as external validation but its two datasets are severely composition-imbalanced: 7,640 of 8,000 sampled cells in the second dataset are proximal-tubule epithelial cells, and only 5 cell types survive the pre-registered filter. Harmony, the strongest mixer in both other cohorts, obtained iLISI = 0.000 in all six runs, as did the unintegrated baseline; ComBat reached 0.004–0.013, scVI 0.574–0.586 and scANVI 0.398–0.407.

We tested whether this zero is a metric artefact, using four diagnostics rather than one.

**Within-cell-type neighbourhoods.** Recomputing iLISI on graphs built within each cell type gives 1.000 (normalised 0.000) for both the unintegrated and the Harmony embedding, in all five cell types. For comparison, the same diagnostic gives a within-cell-type median of 0.641 in bone marrow and 0.939 in blood.

**Neighbourhood size.** The global value is 0.000 at k = 30, 60, 90 and 150, so the result is not an artefact of the neighbourhood scale.

**Permutation controls.** Shuffling batch labels globally gives an expected iLISI of 1.991 (normalised 0.991). Shuffling batch labels *within* each cell type — the more informative null, because it respects the composition imbalance — gives 1.628 (normalised 0.628, SD 0.014 over 20 permutations). The observed value is 1.000 (normalised 0.000), far below both.

**Composition.** KIDNEY_A contributes 3,136 proximal-tubule cells and KIDNEY_B 7,640, while the four rarer types are 95–98% KIDNEY_A.

The artefact hypothesis is therefore not supported for this cohort: even the composition-respecting null predicts 0.628, and the observed value is 0.000. The two datasets do not mix inside a single annotated cell type, which is consistent with two studies that differ in platform (10x 5' v1 versus 3' v2) as well as in laboratory. We nevertheless stop short of a causal claim: the stratified diagnostic shows that the observed non-mixing is not explained by composition imbalance *under this neighbourhood definition and this implementation of iLISI*, and we have not excluded every alternative explanation (for example that the two datasets' "proximal tubule" cells represent different biological states that the authors annotated identically).

The leaderboard collapsed. Composite scores were scANVI 0.790 ± 0.018, ComBat 0.569 ± 0.001, unintegrated 0.534 ± 0.003, Harmony 0.521 ± 0.011, scVI 0.431 ± 0.033, with Kendall's W = 0.080 (run-level 95% CI 0.056–0.104) — an order of magnitude below the other cohorts. Two winner flips occurred across the weight range (w = 0.113, unintegrated → scANVI; w = 0.863, scANVI → scVI), and **all ten method pairs inverted at some weight**, with **all five methods Pareto-optimal**. Method variance remained high (94.6–99.5%), so the collapse was not noise: the ranking became genuinely undetermined because every method occupied a different point on a trade-off frontier.

### Pareto incompatibility predicts rank concordance
Because an inversion exists exactly when two methods are Pareto-incomparable, the number of invertible pairs is countable from the score table. Across our cohorts that count co-varies with the concordance of metric rankings:

| Cohort | Pareto-optimal methods | Invertible pairs (of 10) | Kendall's W (tie-corrected) |
|---|---|---|---|
| Tonsil (validation B) | 2 of 5 | 3 | 0.328 |
| Brain (validation A) | 1 of 5 | 3 | 0.376 |
| Bone marrow | 2 of 5 | 4 | 0.360 |
| Blood | 3 of 5 | 6 | 0.344 |
| Kidney (stress) | 5 of 5 | 10 | 0.082 |

This is an **empirical association observed in five cohorts, not a general theorem**. Kendall's W is computed over five metrics with their own correlation structure, whereas the pair count depends only on the two aggregated axes; nothing in the mathematics forces a monotone relation between them, and with four cohorts we cannot establish one. What the table does show is that the two extremes behave as the geometric reasoning predicts: when every method sits on the frontier (kidney), no weighting can order them and concordance is lowest; when a single method dominates every other on both axes (brain), only three pairs can invert and the winner cannot be displaced at any weight. The practical consequence is that a benchmark can count its invertible pairs from its own score table, at no additional computational cost, as a cheap indicator of how fragile its ranking is.

### scANVI's advantage is label-dependent
### scANVI and the labels used for evaluation

scANVI is trained with the cell-type labels, and four of the five metrics also use those labels. The correct classification is: **iLISI is the only label-free metric**; batch ASW uses labels (it is computed with `silhouette_batch`, which takes `label_key`), as do cLISI, cell-type ASW and ARI. An earlier version of this analysis wrongly treated batch ASW as label-free; the table below reflects the corrected classification.

| Cohort | scANVI iLISI | scVI iLISI | scANVI rank on iLISI | scANVI rank on label-using metrics | scANVI ahead of scVI on iLISI? |
|---|---|---|---|---|---|
| Bone marrow | 0.610 | 0.713 | 3 | 1 | No |
| Blood | 0.954 | 0.946 | 1 | 2 | Yes |
| Kidney | 0.644 | 0.929 | 2 | 1 | No |
| Brain | 0.769 | 0.786 | 3 | 2 | No |

scANVI ranks higher on the label-using metrics than on the single label-free metric in four of the five cohorts, and the per-metric differences over scVI are large on the label-using metrics (bone marrow: +0.886 cLISI, +0.943 cell-type ASW, +0.898 ARI) and small or negative on iLISI (−0.103). In blood, however, scANVI is also ahead on iLISI, so the pattern is not uniform.

**What this does and does not show.** These numbers quantify a *potential evaluation bias*: the metrics that favour scANVI are the ones that use its training labels. They do **not** establish that scANVI's advantage is caused by label leakage. No label-masking, held-out-label or controlled ablation experiment was performed, so a causal claim is not supported by this design. The appropriate reading is a comparability limitation: scANVI is a semi-supervised method and should not be compared with unsupervised methods on label-using metrics as though the comparison were unconfounded.

We therefore report scANVI separately as a semi-supervised reference point, and every ranking in this paper is accompanied by the scANVI-excluded version (bone marrow: Harmony > scVI > unintegrated > ComBat; blood: Harmony > unintegrated > ComBat > scVI; kidney: ComBat > unintegrated > Harmony > scVI; brain: Harmony > scVI > unintegrated > ComBat; tonsil: Harmony > ComBat > scVI > unintegrated).

The practical consequence is that scANVI's first place in the bone-marrow and blood composites is carried by the label-dependent component. We therefore report scANVI as a semi-supervised upper bound rather than as a competitor on equal terms, and every ranking in this paper is accompanied by the scANVI-excluded version.

### Independent validation in an unrelated study

The validation protocol (Supplementary File 2) was locked and committed before the cohort was downloaded. Its mechanical selection rule returned a single-nucleus brain white-matter dataset from an unrelated study (17,648 cells after QC, 20,110 genes, 9 donors, 10 cell types, 10x 3' v2) with donor as the batch axis. Thirty integrations were run with the same design.

**All three replication criteria were met (3/3).**

| Criterion | Result |
|---|---|
| C1 — method explains ≥ 50% of variance | Yes: 85.5–99.1% across metrics (overall 99.1%) |
| C2 — Kendall's W < 0.7 with run-level CI excluding 0.7 | Yes: W = 0.376, 95% CI [0.320, 0.504] |
| C3 — Harmony Pareto-dominates scVI | Yes: batch 0.929 vs 0.844; biology 0.930 vs 0.328 |

Composite scores were Harmony 0.930, scANVI 0.761, scVI 0.534, unintegrated 0.513, ComBat 0.239. Two features distinguish this cohort from the others. First, **Harmony was the winner at every weight in the unit interval**, so the first-place margin is undefined — the top of the leaderboard cannot be moved by reweighting at all, even though the full-ranking margin is only 0.0255. Second, **Harmony was the sole Pareto-optimal method**, so only 3 of 10 pairs can invert. The kidney cohort, where all five methods were Pareto-optimal, is the opposite extreme of the same scale.

The direction of the result is therefore not reproducible across cohorts — scANVI led in bone marrow, tied in blood, and Harmony led everywhere in brain — while the three structural properties were reproduced without exception. The same pattern held for scANVI's label dependence: in this cohort too, scANVI was not better than scVI on label-free metrics (rank 3 versus 2) while being better on label-dependent ones (rank 2 versus 5).

### Supplementary validation in a composition-balanced cohort (protocol deviation D9)

Under deviation D8 a second cohort was added, selected by a balance criterion evaluated before download, and thirty integrations were run with the identical design.

**This cohort does not fully satisfy the validation protocol, and we do not present it as if it did.** The protocol sets an inclusion criterion of more than 20,000 genes, and that criterion was **retained and not relaxed**. The selected tonsil dataset contains **19,517 genes** and therefore does not meet it. This is a failure of a criterion we set rather than a loss of scientific validity: the dataset is still whole-transcriptome sequencing, since that distinction turns on the experimental technique rather than on the gene count. The criterion could not be evaluated before download because the dataset metadata endpoint used in this study did not return a feature count; reading the var layer of the Census SOMA object would not necessarily have required downloading expression data, and the actual obstacle in our environment was unstable SOMA access. Both statements rest on our own execution log and were not independently verified. The deviation is registered as D9. The brain cohort (20,110 genes) is consequently the only independent validation cohort that satisfies the protocol in full; the tonsil cohort is reported as a **supplementary validation carrying a protocol deviation**, and its results should be read with that qualification.

**All three replication criteria were met again (3/3).**

| Criterion | Result |
|---|---|
| C1 — method explains ≥ 50% of variance | Yes: 79.1–99.8% across metrics (overall 98.3%) |
| C2 — Kendall's W < 0.7 with seed-bootstrap interval excluding 0.7 | Yes: W = 0.328, interval [0.304, 0.328]; metric-selection interval [0.232, 0.808] |
| C3 — Harmony Pareto-dominates scVI | Yes: batch 0.737 vs 0.594; biology 0.277 vs 0.182 |

Composite scores were scANVI 0.787, Harmony 0.461, ComBat 0.410, scVI 0.347, unintegrated 0.180. Unlike the brain cohort, the winner here was scANVI, and the first-place and full-ranking margins coincided at 0.3585 — the nearest inversion (Harmony versus scANVI at w = 0.7585) is also the only one that matters for the winner, so the two quantities are equal in this cohort. Only 3 of 10 pairs can invert, and the Pareto set is again {Harmony, scANVI}.

Two observations follow, both subject to the D9 qualification above. First, the structural findings replicate in a cohort chosen for a property the first validation cohort lacked, which is the reason it was added. Second, the winner is again different from the brain cohort — reinforcing that the identity of the top method is cohort-dependent while the audited structure is not. Because this cohort falls below the protocol's gene-count threshold, we treat it as supporting evidence rather than as a second fully compliant validation.

### Does a change of champion change a biological conclusion?

A ranking that moves is only a problem if something a biologist would actually conclude moves with it. We tested this directly, using embeddings recomputed at the identical design and seed (t100, seed 0; 15 recomputations in total, written to disk so that no further recomputation is needed) and four downstream readouts: per-cell-type silhouette width, per-cell-type kNN purity (k = 15), Leiden recovery of each type as its own cluster (best cluster F1), and held-out label transfer (50% of cells used to train a kNN classifier, per-type accuracy and macro F1 on the rest). Rare types are those below 2% of the cohort. This is a post hoc analysis, registered as deviation D10.

The result separates cleanly into two parts.

**Among the four unsupervised methods, a change of champion changes almost nothing downstream.** In bone marrow the four unsupervised methods span 0.035 in transfer macro F1 and 0.012 in rare-type macro F1. For the rarest type in that cohort (gamma-delta T cells, 1.25% of cells) the best cluster F1 across the four unsupervised methods is 0.108–0.126 and the transfer accuracy is 0.122–0.235: every one of them fails to resolve that population, so the conclusion "this rare population is not recoverable from these data by unsupervised integration" is identical whichever of them is ranked first. The same holds in blood (gamma-delta T cells: cluster F1 0.167–0.209, transfer accuracy 0.035–0.266) and in tonsil (T follicular regulatory cells: cluster F1 0.148–0.201, transfer accuracy 0.359–0.544).

**The method that changes downstream conclusions is the one that uses the labels.** scANVI recovers 3/3, 4/4 and 4/4 rare types in bone marrow, blood and tonsil respectively, against 1/3, 0–1/4 and 0/4 for the unsupervised methods, and its transfer macro F1 is 0.970–0.980 against 0.709–0.778. Quantitatively, the gap between scANVI and the unsupervised mean exceeds the entire spread among the unsupervised methods by a factor of 7–18 for transfer macro F1 and 4–16 for rare-type macro F1:

| Cohort | Readout | Spread among unsupervised methods | scANVI − unsupervised mean | Ratio |
|---|---|---|---|---|
| Bone marrow | transfer macro F1 | 0.035 | +0.247 | 7.1× |
| Bone marrow | rare-type macro F1 | 0.012 | +0.175 | 14.2× |
| Blood | transfer macro F1 | 0.013 | +0.219 | 16.5× |
| Blood | rare-type macro F1 | 0.014 | +0.213 | 15.7× |
| Tonsil | transfer macro F1 | 0.016 | +0.208 | 12.9× |
| Tonsil | rare-type macro F1 | 0.052 | +0.194 | 3.8× |

The consequence for how the leaderboard should be read is direct. In bone marrow the composite champion switches from scANVI to Harmony at w = 0.733, and on the downstream readouts those two methods are far apart — gamma-delta T-cell transfer accuracy 0.918 versus 0.122, a factor of 7.5. That is a real change in what an analyst would conclude. But it is not a ranking effect: it is the difference between a semi-supervised method that was trained on the labels used to define the readouts and an unsupervised method that was not. The instability of the leaderboard among unsupervised methods, which is what the margins in this paper measure, has little downstream consequence in these cohorts; the large downstream consequences track label use instead.

One qualification runs the other way. In blood, scVI is both last in the composite and worst on the downstream readouts (mean silhouette 0.012, 7 of 13 types recovered, 0 of 4 rare types), so the composite is not blind to real differences among unsupervised methods either — it is simply insensitive to differences that are small compared with the supervision effect.

### Task-driven audit: does the leaderboard serve the task?

A leaderboard is used to choose a method for a particular job. We therefore defined three concrete jobs and asked, for each, whether the composite champion is the right choice and whether any weight could have selected a better one. Task scores come from the same saved embeddings (deviation D10; no new integrations).

- **T1, rare population identification** — mean best-cluster F1 over cell types below 2% of the cohort.
- **T2, cell annotation at author resolution (transductive)** — held-out kNN label transfer using the authors' own fine-grained labels (`Cell_label`, `seurat_clusters`, `author_cell_type`, `author_cell_types`), which are a *different* annotation from the `cell_type` labels scANVI was trained on. **This is a transductive evaluation, not a generalization test.** The embeddings were computed on the full cohort and the hold-out split is taken at random across cells, so a cell in the test half has neighbours in the training half that were integrated together with it. The scores therefore measure how well the integrated representation separates the authors' labels; they do **not** estimate performance on donors that were not part of the integration, and no claim about generalization to unseen donors is made.
- **T3, disease-state preservation** — held-out recovery of MS lesion type (A, CA, CI, NAWM, RM) inside each cell type, in the brain cohort, where lesion type varies *within* donors so that it is not confounded with the batch axis. The train/test split is taken strictly inside each donor and cell type, so that donor effects cannot contribute to the estimate.

**The task that matters is T2.** For rare-population identification the differences between methods are dominated by scANVI's use of the labels that define the rare types, so that task cannot discriminate between methods fairly. For lesion-state preservation we observed no clear performance difference: with the split performed strictly inside each donor and cell type, the five methods span 0.582–0.594, a spread of 0.012. This is an absence of an observed difference, not a demonstration that the methods are equivalent. An earlier pooled version of this measurement appeared to show ComBat ahead of Harmony by 8 points; that difference was driven by donor effects rather than by lesion biology, and we report the within-donor measurement instead.

On annotation at author resolution the picture is different, and it is the one that changes how a leaderboard should be used:

| Cohort | Champion at w = 0.4 | Task score | Task-optimal method | Task-optimal score | Can the composite ever select it? |
|---|---|---|---|---|---|
| Bone marrow | scANVI | 0.911 | scANVI | 0.911 | yes, w ∈ [0, 0.733] |
| Blood | scANVI | 0.546 | **ComBat** | 0.667 | **no — window empty** |
| Tonsil | scANVI | 0.922 | scANVI | 0.922 | yes, w ∈ [0, 0.758] |
| Brain | Harmony | 0.666 | **unintegrated** | 0.739 | **no — window empty** |

Two things follow. First, in the blood cohort the champion changes with the weight — at w = 0.401 Harmony replaces scANVI — and neither of them is the best method for annotation; ComBat is, and no weighting of the composite can select it. Second, and more consequentially, in the brain cohort the leaderboard is at its most stable: Harmony is the sole Pareto-optimal method, only 3 of 10 pairs can invert, and the winner cannot be displaced at any weight. Yet Harmony is the second-lowest of the five methods on this task (scVI is lowest, 0.657) and the unintegrated baseline is the highest, and the dominance relation that makes the ranking so stable is exactly what prevents the composite from ever selecting a better method.

**Stability and task-optimality are different properties.** A maximally stable leaderboard can be systematically wrong for a specific research task. We call the property that decides this **task-optimum reachability**: whether there exists a weight at which the composite selects the method that is actually best for the task. The audit that measures it is cheap — score the candidate methods on the task readout, compute the exact winner envelope, and read off the reachable window. When that window is empty, the composite is not usable for that task and the method should be chosen on the task readout directly; the unreachable gap quantifies what is lost by relying on the composite anyway.

**Relation to existing concepts.** The underlying notion is not new to multi-criteria decision analysis, and we do not claim it as a new concept. Asking whether a weight vector exists that ranks a given alternative first is exactly the question behind the rank acceptability index of stochastic multicriteria acceptability analysis (SMAA), in which an alternative whose acceptability is zero cannot be ranked first under any sampled weight vector [34, 35]. The same existence-versus-necessity distinction is formalised in robust ordinal regression, which separates preference relations that hold for all compatible weight vectors from those that hold for at least one [36]. The classical counterpart for weighted sums is that they can only reach supported (convex) Pareto-optimal solutions [37]. What is specific to our setting is the target: in SMAA and robust ordinal regression the alternative one asks about is defined by the same criteria being aggregated, whereas here the question is whether a method that is best for an *external* downstream task can be selected by an evaluation system built from different criteria. The inverse weight-space question has also been posed directly in MCDA, in the form of which weight values make a given alternative rank first [43].



The scope of our claim must be stated precisely. A full-range sweep of the batch-correction weight on the scIB composite has already been published, over 1,001 weight values, 17 methods including the unintegrated baseline and 14 metrics [9]; we do not claim that sweep. Related work has established that benchmark rankings do not transfer to downstream tasks [38, 39], that relative performance changes with benchmark task selection [40], and that conclusions about model superiority depend on implicit aggregation choices [41, 42]; we do not claim those findings either. What we add is the specific combination: taking a downstream task’s best-performing method as the target and asking whether it is reachable anywhere in the weight space of a single-cell integration composite. Within the literature we searched, we did not find that formulation, but our search covered titles and abstracts only and did not include Semantic Scholar, Google Scholar, ACL Anthology full text, SSRN full text or Chinese-language sources. We therefore make no claim of priority.

### What the cohorts imply for practice

Across cohorts, the quantity that determined whether a conclusion was safe was not the method's rank but the margin between the chosen weight and the nearest inversion point. These margins must be reported at two levels, because they answer different questions: in the kidney cohort the first-place margin is 0.287 while the full-ranking margin is only 0.055, so a reader asking "is the winner safe?" and a reader asking "is the whole table safe?" get answers that differ by a factor of five.

A benchmark that reports only a composite at a single weight reports neither how close it sits to a boundary nor which pairs are at risk. Reporting the Pareto set, the count of invertible pairs and the pairwise $w^*$ supplies both, at negligible cost, since all three are computable from the same score table that produced the composite.

---

## Discussion

### Principal findings

Three results organise the paper. First, rank instability in integration benchmarks is not an artefact of metrics being noisy: metric discordance is real and reproducible (W ≈ 0.35 in two independent tissues), and the number of invertible pairs is countable from the score table and equals the number of Pareto-incomparable pairs. Second, the stability of a leaderboard is cohort-dependent even when its structure is not: the same pre-registered weighting left a first-place margin of 0.333 in bone marrow and 0.0003 in blood, and in a cohort whose batches cannot be mixed at all the leaderboard became entirely undetermined (all ten pairs invertible, W = 0.080). Third, scANVI's advantage is carried by metrics that use the labels it was trained on, which is a property of the evaluation design rather than of the method.

### Relation to prior work

Our H3 result agrees with Chen (2026) that method identity is the dominant source of variation, and our H2 result is consistent with the same line of work. What we add is not the observation that weightings move leaderboards — Chen (2026) reports flip points at 0.641 and 0.645 on the scIB benchmark with up to 25.2% of pairs inverted — but the accounting: the number of invertible pairs equals the number of Pareto-incomparable pairs, and the critical weight follows in closed form from the score table.

We must be explicit about what is inherited rather than invented. The closed-form critical weight is the two-alternative, two-criterion case of the weight stability interval introduced by Mareschal (1988) and given an exact algorithm for the weighted sum model by O'Shea et al. (2026). The distinction between first-place stability and full-ranking stability corresponds to the rank acceptability indices of SMAA (Lahdelma et al. 1998) and to the top-k versus global-agreement split used in recent leaderboard-stability work (Oyarhoseini et al. 2026). The claim of this paper is therefore that these tools apply productively to single-cell integration benchmarks, and that applying them changes how the leaderboard should be read — not that the mathematics is new. Within the searches performed on 2026-12-06 we did not find a prior application of weight stability intervals to single-cell integration benchmarking.

The metric-failure behaviour we observe in the kidney cohort is consistent with Myradov et al. (2026), although our stratified diagnostic shows that in this particular cohort the failure is genuine non-mixing rather than a composition-induced artefact. The ComBat degradation is consistent with the artefact findings of Antonsson & Melsted (2025).

### Scope of the claims

The mathematical statements in this paper hold only for a fixed two-dimensional score pair (batch removal, biological conservation), non-negative linear weights, and the explicit tie rules stated in Methods. Within that setting we do **not** claim any of the following:

- that we first observed that weighting affects rankings (Chen 2026 did so on the scIB benchmark);
- that we introduced weight stability intervals (Mareschal 1988) or their exact computation for the weighted sum model (O'Shea et al. 2026);
- that we derived the crossing formula for weighted scores for the first time — it is an elementary consequence of the weighted sum model and is presented as the two-alternative, two-criterion case of an existing concept;
- that Harmony is superior to scVI in single-cell tasks generally — the dominance we report is specific to the cohorts, gene spaces and metrics studied here;
- that all algorithms are insensitive to random seeds — three of the five methods are deterministic in our implementation, so the seed analysis is informative only for scVI and scANVI;
- that Pareto optimality implies being first under a linear weighted score — a Pareto-optimal method can still be overtaken by another Pareto-optimal method at some weight, which is precisely why the margins are reported;
- that a stability margin is equivalent to statistical confidence — margins are geometric distances in weight space, not probability statements;
- that the number of Pareto-incomparable pairs and Kendall's W stand in a universal mathematical relation — we report an empirical association across four cohorts and nothing more.

### Limitations

1. **Gene space.** The primary cohort is a 458-gene targeted panel. The whole-transcriptome cohort replicates the structural findings but not the ranking, which is itself evidence that gene space matters; conclusions about specific methods should not be extrapolated from the panel.
2. **Cohort provenance.** The bone-marrow and blood cohorts each draw their two datasets from a single publication collection, so those comparisons are cross-cohort rather than independent-study replications. The brain validation cohort is a single dataset from an unrelated study with donor-level batches.
3. **Supervised advantage.** scANVI used the evaluation labels during training, and its advantage is confined to metrics computed against those labels (see Results). It is reported as a semi-supervised upper bound, and every ranking is accompanied by the scANVI-excluded version.
4. **Seed factor is structurally zero for three of five methods.** PCA, ComBat and Harmony are deterministic in our implementation, so the pre-registered H3 test has no power for them; the seed variance reported here is meaningful only for scVI and scANVI.
5. **Clustering randomness not propagated.** Leiden used a fixed random state, so the seed variance of ARI reflects integration-model initialisation only and is a lower bound on total variability.
6. **Proxy metrics.** All five metrics describe embeddings, not downstream analytical validity. A method that scores well may still distort differential expression or trajectory inference; this was not tested.
7. **Only two cohort sizes.** The tiers were 50% and 100% of the cohort; larger cohorts may behave differently, and the blood cohort already showed that size can matter for ARI.
8. **Kidney cohort is a stress test, not validation.** Its two datasets do not mix even within a single cell type, so it cannot support claims about generalisability.
9. **Validation cohort composition and protocol compliance.** The brain cohort was selected by a mechanical rule fixed before any data were downloaded and satisfies the protocol in full, but its donor composition is only moderately balanced, which is reported rather than corrected. The tonsil cohort was added under deviation D8 to supply a more balanced composition, but it contains 19,517 genes and does not meet this study's own inclusion criterion of more than 20,000 genes; that criterion was retained, the shortfall is registered as deviation D9, and the cohort is reported as a supplementary validation rather than a fully compliant one. This is a failure of an inclusion criterion we set, not a statement that the dataset is not whole-transcriptome sequencing — that distinction depends on the experimental technique, not on the gene count. Only one independent validation cohort therefore satisfies the original protocol.
10. **Post hoc analyses.** The weight sweep, inversion thresholds, Pareto analysis and the CiLISI diagnostic were specified after the primary results were known (deviation D6) and are labelled exploratory. They are internally validated by replication across cohorts, but they were not pre-registered.
11. **Downstream and task readouts are post hoc and partly confounded.** The downstream analysis (deviation D10) was specified after all 180 runs were complete, covers four of the six cohorts at a single seed, and its central contrast — scANVI against the unsupervised methods — is confounded by the fact that scANVI was trained on the labels used to define the readouts. It supports a statement about how the readouts differ; it does not isolate the cause of that difference.
12. **Rare-type conclusions are cohort-specific.** In the cohorts examined, unsupervised methods consistently failed to resolve the rarest populations, but this is a property of these data and these methods, not a general claim.
13. **The task audit rests on three tasks in four cohorts.** T3 could only be measured in the brain cohort, where a state variable varying within donors was available; in the other cohorts the condition variables are constant within donor and therefore unusable. The negative result for T3 — no method differences once donor effects are controlled — is specific to this cohort and this state variable.
14. **The annotation task is a single held-out split.** T2 uses one 50/50 split at a fixed seed; the differences reported between methods are larger than the split-to-split variation we observed in preliminary runs, but a full repeated-split analysis was not performed.

## Conclusion

A single-cell integration leaderboard is a weighted aggregation of several criteria, and its stability is therefore a computable property of the score table that produced it. Across six cohorts, five tissues and 180 integrations we find that the number of method pairs able to invert equals the number of Pareto-incomparable pairs; that the distance from the chosen weight to the nearest winner change and to the nearest inversion of any pair are different quantities which benchmarks currently conflate; and that the structural properties we audited — method-dominated variance, reproducible metric discordance, and the dominance of scVI by Harmony in the cohorts studied — held in every cohort, while the identity of the winner and the location of the inversion points did not.

The downstream audit adds a boundary to that conclusion. When the champion changes among unsupervised methods, what an analyst would conclude changes very little: in three cohorts the four unsupervised methods were indistinguishable on rare-population recovery, and all of them failed to resolve the rarest populations. The large downstream differences in these data track the use of cell-type labels during training rather than the ranking. A leaderboard that mixes semi-supervised and unsupervised methods therefore conflates two very different things: a small, largely inconsequential instability among unsupervised methods, and a large, consequential difference in what can be concluded, which the composite score does not distinguish from the former.

The task-driven audit sharpens the point. For rare-population identification and for donor-controlled disease-state preservation, the choice among methods mattered little once supervision and donor effects were accounted for; for annotation at a resolution different from the one used to train the semi-supervised method, the composite champion was frequently not the best choice, and in one cohort no weight could have selected the best method. A leaderboard therefore answers a narrower question than it appears to, and the audit that exposes this costs only the computation of the task readout itself.None of this makes a leaderboard useless. It makes its precision legible. A benchmark that reports its Pareto set, its count of invertible pairs and both stability margins tells a reader, at no additional computational cost, how much of its ordering can be relied upon — and, as the blood cohort shows, that can be a margin of 0.0003.

### Data and code availability

Code, pre-registration, deviation log, figures and result tables: https://github.com/Yenefa/integration-rank-stability (private; available to reviewers). Raw H5AD files are not redistributed; dataset identifiers and the CELLxGENE census URL are listed in the repository README, and SHA-256 checksums in the data manifest.

---

## References

1. Johnson WE, Li C, Rabinovic A. Adjusting batch effects in microarray expression data using empirical Bayes methods. *Biostatistics* 2007. doi:10.1093/biostatistics/kxj037
2. Korsunsky I, Millard N, Fan J, et al. Fast, sensitive and accurate integration of single-cell data with Harmony. *Nature Methods* 2019. doi:10.1038/s41592-019-0619-0
3. Lopez R, Regier J, Cole MB, Jordan MI, Yosef N. Deep generative modeling for single-cell transcriptomics. *Nature Methods* 2018. doi:10.1038/s41592-018-0229-2
4. Xu C, Lopez R, Mehlman E, Regier J, Jordan MI, Yosef N. Probabilistic harmonization and annotation of single-cell transcriptomics data with deep generative models. *Molecular Systems Biology* 2021. doi:10.15252/msb.20209620
5. Luecken MD, Büttner M, Chaichoompu K, et al. Benchmarking atlas-level data integration in single-cell genomics. *Nature Methods* 2022. doi:10.1038/s41592-021-01336-8
6. Tran HTN, Ang KS, Chevrier M, et al. A benchmark of batch-effect correction methods for single-cell RNA sequencing data. *Genome Biology* 2020. doi:10.1186/s13059-019-1850-9
7. Lütge A, et al. CellMixS: quantifying and visualizing batch effects in single-cell RNA-seq data. *Life Science Alliance* 2021. doi:10.26508/lsa.202001004
8. Büttner M, Miao Z, Wolf FA, Teichmann SA, Theis FJ. A test metric for assessing single-cell RNA-seq batch correction. *Nature Methods* 2019. doi:10.1038/s41592-018-0254-1
9. Chen L. How Much Does a Benchmark Weight Move a Leaderboard? An Empirical Analysis of Single-Cell Integration Rankings. *Research Square* preprint 2026. doi:10.21203/rs.3.rs-10462090/v1
10. Rautenstrauch P, Ohler U. Shortcomings of silhouette in single-cell integration benchmarking. *Nature Biotechnology* 2026. doi:10.1038/s41587-025-02743-4
11. Myradov M, Houdjedj A, Tastan O, Kazan H. A Systematic Evaluation of Single-Cell Batch Integration Metrics and sBEE, A New Metric. *bioRxiv* preprint 2026. doi:10.64898/2026.04.22.720135
12. Jain A. Beyond Accuracy: Benchmarking the Reproducibility and Robustness of Single-Cell Embeddings. *Research Square* preprint 2026. doi:10.21203/rs.3.rs-11109782/v1
13. Zagaria N, Tini G, Bonetti E, Mazzarella L. Seed variation impacts clustering stability in Single-Cell RNA-Seq and can be mitigated by StAbility-BasEd-Reassignment (SABER). *bioRxiv* preprint 2026. doi:10.64898/2026.06.16.732539
14. Maan H, Zhang L, Yu C, Geuenich MJ, Campbell KR, Wang B. Characterizing the impacts of dataset imbalance on single-cell data integration. *Nature Biotechnology* 2024. doi:10.1038/s41587-023-02097-9
15. Kassab M, Maniero L, da Veiga Beltrame E. A hyperparameter benchmark of VAE-based methods for scRNA-seq batch integration. *bioRxiv* preprint 2026. doi:10.64898/2026.02.10.705093
16. Park Y, Hauschild AC. The effect of data transformation on low-dimensional integration of single-cell RNA-seq. *BMC Bioinformatics* 2024. doi:10.1186/s12859-024-05788-5
17. Yi C, Cheng J, Chen J, Liu W, Liu J, Li Y. Benchmarking deep learning methods for biologically conserved single-cell integration. *Genome Biology* 2025. doi:10.1186/s13059-025-03869-z
18. Antonsson SE, Melsted P. Batch correction methods used in single-cell RNA sequencing analyses are often poorly calibrated. *Genome Research* 2025. doi:10.1101/gr.279886.124
19. Kendiukhov I. Quantifying Ranking Instability Across Evaluation Protocol Axes in Gene Regulatory Network Benchmarking. *arXiv* preprint 2026. doi:10.48550/arxiv.2603.03493
20. CZI Cell Science Program, Abdulla S, Aevermann B, et al. CZ CELLxGENE Discover: a single-cell data platform for scalable exploration, analysis and modeling of aggregated data. *Nucleic Acids Research* 2025. doi:10.1093/nar/gkae1142

### Multi-criteria decision analysis

21. Mareschal B. Weight stability intervals in multicriteria decision aid. *European Journal of Operational Research* 1988;33(1):54–64. doi:10.1016/0377-2217(88)90254-8
22. O'Shea R, Deeney P, Triantaphyllou E, Díaz-Balteiro L, Tarim ŞA. Weight stability intervals for multi-criteria decision analysis using the weighted sum model. *Expert Systems with Applications* 2026;296:128460. doi:10.1016/j.eswa.2025.128460
23. Lahdelma R, Hokkanen J, Salminen P. SMAA—Stochastic multiobjective acceptability analysis. *European Journal of Operational Research* 1998. doi:10.1016/S0377-2217(97)00163-X
24. Belton V, Gear T. On a short-coming of Saaty's method of analytic hierarchies. *Omega* 1983. doi:10.1016/0305-0483(83)90047-6
25. Saaty TL, Vargas LG. The legitimacy of rank reversal. *Omega* 1984. doi:10.1016/0305-0483(84)90052-5
26. Aires RFF, Ferreira L. The rank reversal problem in multi-criteria decision making: a literature review. *Pesquisa Operacional* 2018. doi:10.1590/0101-7438.2018.038.02.0331
27. Marler RT, Arora JS. The weighted sum method for multi-objective optimization: new insights. *Structural and Multidisciplinary Optimization* 2010. doi:10.1007/s00158-009-0460-7
28. Saisana M, Saltelli A, Tarantola S. Uncertainty and sensitivity analysis techniques as tools for the quality assessment of composite indicators. *Journal of the Royal Statistical Society Series A* 2005. doi:10.1111/j.1467-985X.2005.00350.x
29. Billaut J-C, Bouyssou D, Vincke Ph. Should you believe in the Shanghai ranking? An MCDM view. *Scientometrics* 2009. doi:10.1007/s11192-009-0115-x
30. Oyarhoseini H, Lin J, Karimi A-H. A unified perturbation framework for analyzing leaderboard stability and manipulation. *arXiv* 2026. doi:10.48550/arXiv.2605.15761
31. Rofin M, Mikhailov V, Florinsky M, Kravchenko A. Vote'n'Rank: revision of benchmarking with social choice theory. *EACL* 2023. doi:10.18653/v1/2023.eacl-main.48
32. Alzahrani NA, et al. When benchmarks are targets: revealing the sensitivity of LLM leaderboards. *ACL* 2024. doi:10.18653/v1/2024.acl-long.744
33. Yan J, Mao C. An infeasibility condition for rank reversal in the AHP. *Axioms* 2025. doi:10.3390/axioms14120860
34. Tervonen T, Figueira J. A survey on stochastic multicriteria acceptability analysis methods. *Journal of Multi-Criteria Decision Analysis* 2007. doi:10.1002/mcda.407
35. Tervonen T, Lahdelma R. Implementing stochastic multicriteria acceptability analysis. *European Journal of Operational Research* 2007. doi:10.1016/j.ejor.2005.12.037
36. Corrente S, Greco S, Kadziński M, Słowiński R. Robust ordinal regression in preference learning and ranking. *Machine Learning* 2013. doi:10.1007/s10994-013-5365-4
37. Emmerich MTM, Deutz AH. A tutorial on multiobjective optimization: fundamentals and evolutionary methods. *Natural Computing* 2018. doi:10.1007/s11047-018-9685-y
38. Gevers I, Daelemans WMP. Benchmarking the Benchmarks: Testing the Predictive Validity of Commonsense Benchmarks. *arXiv* 2026. arXiv:2608.03340
39. Patel D, El Maghraoui K. Beyond Static Leaderboards: Predictive Validity for the Evaluation of LLM Agents. *arXiv* 2026. arXiv:2606.19704
40. Dehghani M, Tay Y, et al. The Benchmark Lottery. *arXiv* 2021. arXiv:2107.07002
41. Huang W-J. What Does an LLM-Agent Leaderboard Rank Actually Compare? *arXiv* 2026. arXiv:2609.07785
42. Gjorgjevikj A, Koroušić Seljak B, et al. On the Robustness of Multilingual Text Embedding Rankings Across Learning Tasks, Languages, and Benchmark Datasets. *arXiv* 2026. arXiv:2605.31142
43. Mazurek J, Strzałka D. On the Monte Carlo weights in multiple criteria decision analysis. *PLOS ONE* 2022. doi:10.1371/journal.pone.0268950
44. Luo Y, Germain P, von Meyenn F, Robinson MD. On metrics for subpopulation detection in single-cell and spatial omics data. *Nucleic Acids Research* 2025. doi:10.1093/nar/gkaf921

---

## Supplementary File 1 — Pre-registration and deviations

The locked protocol and the full deviation log (D1–D7, including D4b) are provided as `PREREGISTRATION.md`. Deviations were: two data-source substitutions driven by bandwidth and dataset availability (D1, D3), a QC threshold scaled to panel size (D4) and capped (D4b), an adaptive batch-axis rule (D5), the post hoc rank-inversion analyses (D6), and the interpretation of the single-dataset cell cap in the validation cohort (D7). No pre-registered hypothesis, metric, weight or decision rule was altered after results were seen.

## Supplementary File 2 — Independent validation protocol

`VALIDATION_PROTOCOL.md` contains the cohort selection rules, design and decision criteria, committed to the repository (commit cf0f3d1, 2026-12-06 12:36:04) before the validation cohort was downloaded or analysed. Its execution record, including the composition observation and deviation D7, is recorded in the same file. The verdict was produced mechanically by `10_validation_verdict.py`.

## Supplementary File 3 — Code audit

`CODE_AUDIT.md` records eight findings: five defects that were confirmed and fixed (hardcoded inversion direction, conflated stability margins, a sign error in the critical-weight formula, a mislabelled Kendall W interval, and a variance decomposition without a residual term), and three design facts that constrain interpretation (seed variance is structurally zero for three of five methods; Leiden used a fixed random state; scANVI is trained on the evaluation labels).
