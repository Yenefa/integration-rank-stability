# Quantifying and predicting rank instability in single-cell batch-integration benchmarks

**Running title:** Predictable rank instability in integration benchmarks

---

## Abstract

Batch integration is a prerequisite for most multi-cohort single-cell analyses, and method choice is routinely justified by benchmark leaderboards that are computed once, on one data configuration, with one composite score. We asked not whether rankings differ — that has been shown — but whether the conditions under which they differ can be predicted. We pre-registered five methods (unintegrated baseline, ComBat, Harmony, scVI, scANVI), five metrics (iLISI, batch ASW, cLISI, cell-type ASW, ARI), a fixed composite weighting, and the statistical decision rules before any expression data were loaded, then ran 30 integrations per cohort (5 methods × 3 seeds × 2 cohort sizes) on three public human cohorts from CZ CELLxGENE: a bone-marrow targeted panel (15,671 cells, 458 genes, 21 donors), a blood whole-transcriptome cohort (16,000 cells, 3,000 highly variable genes of 35,477, 10 donors), and a kidney composition-imbalance stress cohort (15,980 cells, 5 cell types). Method identity dominated variance in every cohort (66.5–99.8%), while random seed contributed ≤ 0.2%. Metric discordance was reproducible (Kendall's W = 0.360 and 0.344) but was not a generic property of metrics: it was exactly the set of Pareto-incomparable method pairs. For any pair, the weight at which their order inverts has a closed form, $w^* = (G_a-G_b)/[(G_a-G_b)-(B_a-B_b)]$; dominated pairs never invert at any weight. Harmony strictly dominated scVI on both axes in both cohorts, so no weighting could rank scVI above Harmony. The winner, however, was cohort-dependent, and the distance from the pre-registered weight to the nearest inversion point ranged from 0.334 (bone marrow) to 0.001 (blood) — a directly interpretable measure of how much a conclusion can be trusted. We propose reporting this distance, the Pareto set, and the pairwise inversion thresholds alongside any integration leaderboard.

---

## Introduction

Batch integration removes technical variation between single-cell datasets while preserving biological structure. The methods in common use span empirical Bayes correction (ComBat; Johnson et al. 2007), clustering-guided linear correction (Harmony; Korsunsky et al. 2019), and deep generative models (scVI; Lopez et al. 2018; scANVI; Xu et al. 2021). Practitioners select among them using benchmark leaderboards, most influentially the atlas-level benchmark of Luecken et al. (2022), which evaluated 68 method–preprocessing combinations across 13 tasks with 14 metrics.

Two earlier observations already implied that such leaderboards are not stable properties of the methods. Tran et al. (2020) recommended a partly different method set than later benchmarks, and Lütge et al. (2021) showed that batch-mixing metrics are not interchangeable, differing in scalability, sensitivity and their handling of unequal cell-type composition.

Three recent lines of work sharpened this into a research problem. Chen (2026) re-analysed the public scIB benchmark and swept the batch-versus-biology weight across 1,001 values: the leading method changed at weight 0.641 and again at 0.645, and at the most discordant weights Kendall's τb fell to 0.494 with 25.2% of method pairs inverted. Rautenstrauch & Ohler (2026) demonstrated that silhouette-based metrics violate their own assumptions in the integration setting and cannot reliably assess either batch removal or biological conservation. Myradov et al. (2026) evaluated existing metrics under composition imbalance, partial cell-type overlap, heterogeneous density and differing cluster geometry, showed that rankings can change substantially with data characteristics, and proposed sBEE as a replacement. In parallel, Jain (2026) measured how much embeddings change under seed variation alone (scVI stability 0.258–0.526), Zagaria et al. (2026) found that 40.46% of cells change cluster assignment across 100 seeds in Scanpy, Maan et al. (2024) showed with 2,600 integrations that dataset imbalance alters clustering, classification, differential expression, mapping and trajectory inference, and Kassab et al. (2026) and Park & Hauschild (2024) added hyper-parameter and preprocessing sensitivity.

Taken together, these studies establish that integration rankings depend on evaluation configuration. They do not establish *which* configurational changes can flip *which* pairs, nor give a criterion that a practitioner can apply before running a benchmark. Each study characterises a different axis descriptively; none provides a predictive rule.

Here we ask whether the conditions for rank inversion can be predicted from quantities that a benchmark already reports. We make three contributions. First, we show that metric-driven rank instability is not a generic property of metrics but is exactly the set of Pareto-incomparable method pairs in the (batch-removal, biological-conservation) plane, and that the critical weight for any pair has a closed form. Second, we show across two independent tissues and two gene spaces that method identity dominates variance while seed contributes almost nothing, but that the identity of the winner and the location of the inversion point are cohort-dependent. Third, we propose a single scalar — the distance from the chosen weight to the nearest inversion point — as a measure of how much confidence a leaderboard warrants, and show that it ranges from 0.334 to 0.001 across our cohorts for the same pre-registered weight.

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
| Kidney, composition-imbalanced | 2 | kidney | 10x 5' v1 / 3' v2 | 15,980 | 3,000 / 31,875 | 18 | 5 | stress test |

### Pre-processing

Fixed before any expression data were read: cell types retained if present in ≥ 2 datasets and ≥ 1% of the combined cohort; at most 8,000 cells sampled per dataset with a fixed seed; two cohort-size tiers (50% and 100%); removal of cells with fewer than max(50, 10% of panel) genes — capped at 200 — or more than 20% mitochondrial counts; genes restricted to the intersection across datasets; 3,000 highly variable genes selected per tier with `batch_key = dataset_id`; log-normalisation for all methods, raw counts retained for scVI and scANVI.

### Methods compared

Unintegrated PCA baseline; ComBat; Harmony; scVI (n_layers = 2, n_latent = 30, n_hidden = 128, dropout 0.1, ≤ 400 epochs with early stopping); scANVI (initialised from the trained scVI model, 100 epochs, cell-type labels used for training only). Downstream parameters were identical across methods (n_neighbors = 15, Leiden resolution 1.0).

### Experimental design

5 methods × 3 seeds (0, 1, 2) × 2 cohort-size tiers = 30 integrations per cohort, four cohorts, 120 integrations in total.

### Metrics

Batch removal: iLISI and batch silhouette width. Biological conservation: cLISI, cell-type silhouette width, and ARI of Leiden clusters against author labels. Graph metrics were computed with scib 1.1.7; silhouette and ARI with the same package. Composite score: 0.4 × mean(batch metrics) + 0.6 × mean(biological metrics) on min–max normalised values across all runs of a cohort.

### Statistical analysis

Variance decomposition of each metric and of the composite into method, seed and cohort-size components. Kendall's W of method rankings across the five metrics with a 1,000-resample bootstrap interval. Effect sizes reported as mean differences; p-values not used as sole evidence. Training objectives were never used as evaluation metrics.

### Rank-inversion analysis (post hoc, registered as deviation D6)

For methods a and b with batch-removal scores $B$ and biological-conservation scores $G$, the composite is $S_w = wB + (1-w)G$. The order inverts where $S_w(a) = S_w(b)$, giving

$$w^* = \frac{G_a - G_b}{(G_a - G_b) - (B_a - B_b)}$$

An inversion is observable only if $0 < w^* < 1$. A method that is at least as good on both axes (Pareto dominance) can never be overtaken. We therefore computed, per cohort, the Pareto set and all pairwise $w^*$.

### Software

Python 3.12, scanpy 1.12.6, anndata 0.13.5, scvi-tools 1.5.2, harmonypy, scib 1.1.7, PyTorch 2.4.0+cu121 on an NVIDIA RTX 4060 Laptop GPU (8 GB), CUDA 12.1, driver 531.97.

---

## Results

### Primary cohort: two of three pre-registered hypotheses were refuted

All 30 runs completed. Composite scores (mean ± SD over six runs per method) were scANVI 0.844 ± 0.026, Harmony 0.482 ± 0.008, scVI 0.335 ± 0.017, unintegrated 0.242 ± 0.007, ComBat 0.065 ± 0.006.

**H1 was refuted.** Harmony achieved the highest batch mixing (iLISI 0.480 ± 0.045), above scVI (0.380 ± 0.058) and scANVI (0.330 ± 0.052). On batch ASW Harmony also led (0.953 vs 0.934 and 0.926). ComBat scored below the unintegrated baseline on iLISI (0.036 vs 0.124), that is, on this cohort it degraded batch mixing.

**H2 was supported.** Kendall's W across the five metrics was 0.360 (95% CI 0.264–0.840), below the pre-registered 0.7 threshold, and 15 of 50 method-pair × metric comparisons (30.0%) inverted relative to an iLISI baseline.

**H3 was refuted.** The method factor accounted for 95.0–99.8% of variance in every metric and in the composite; seed ≤ 0.1%, cohort-size tier ≤ 3.5%. Within the stochastic methods the seed spread of iLISI was 0.037–0.060 for scVI and 0.019–0.021 for scANVI — real but small relative to between-method gaps.

### Rank instability is exactly Pareto incompatibility

Sweeping the batch weight from 0 to 1 revealed a single winner change, at $w^* = 0.734$ (scANVI → Harmony). The pre-registered weight of 0.4 lies 0.334 away from it.

Pairwise thresholds were heterogeneous (Table 2). Four of ten pairs invert somewhere in the unit interval; the remaining six never do. The reason is visible in the two-dimensional score plane: only Harmony (batch 0.957, biology 0.166) and scANVI (0.667, 0.961) are Pareto-optimal; scVI, ComBat and the unintegrated baseline are dominated.

**Table 2. Pairwise inversion thresholds, bone-marrow cohort.**

| Pair | Inversion weight $w^*$ | Interpretation |
|---|---|---|
| ComBat vs scVI | 0.063 | ComBat better only at very low batch weight |
| scVI vs unintegrated | 0.196 | scVI better only when batch weight > 0.196 |
| Harmony vs scANVI | 0.733 | the global winner flip |
| scANVI vs scVI | 0.909 | inverts only at extreme batch weighting |
| other 6 pairs | none in (0,1) | dominated pairs never invert |

The strongest single result is that **Harmony strictly dominates scVI** (batch 0.957 vs 0.758; biology 0.166 vs 0.052). No weighting of the composite can rank scVI above Harmony. Excluding scANVI — the only method trained with the evaluation labels — left Harmony as the winner at every weight, with no inversion at all.

Removing both silhouette metrics, whose assumptions are known to be violated (Rautenstrauch & Ohler 2026), preserved the ordering (scANVI 0.819, Harmony 0.514, scVI 0.325, unintegrated 0.188, ComBat 0.092), so the composite conclusion does not depend on them.

### Replication in a whole-transcriptome cohort: structure conserved, winner not

The blood cohort reproduced the structural findings but not the specific ranking. Composite scores were scANVI 0.741 ± 0.045 and Harmony 0.741 ± 0.045 (statistically indistinguishable), unintegrated 0.664 ± 0.002, ComBat 0.498 ± 0.068, scVI 0.399 ± 0.020. Kendall's W was 0.344 (95% CI 0.152–0.968); method variance was 66.5–98.3%.

Three features replicated: metric discordance (W ≈ 0.34–0.36 in both cohorts), method-dominated variance, and strict dominance of scVI by Harmony (batch 0.846 vs 0.755; biology 0.672 vs 0.162).

Two features did not. First, the winner flip occurred at $w^* = 0.401$, only 0.001 from the pre-registered weight of 0.4; the same weighting that was safely inside the scANVI region in bone marrow sits exactly on the boundary in blood. Second, the unintegrated baseline became Pareto-optimal and ranked third (0.664), whereas in bone marrow it was dominated and fourth. Cohort-size tier also mattered more in blood, contributing 29.8% of ARI variance versus 0.1% in bone marrow.

### Changing the batch axis changes the leaderboard

Re-running the same design on a single bone-marrow cohort with donor as the batch axis (15 donors, 7,679 cells) produced a different order: scANVI 0.670, ComBat 0.354, unintegrated 0.323, scVI 0.311, Harmony 0.307, with Kendall's W = 0.144 (95% CI 0.040–0.808). Harmony moved from first on batch mixing to last on the composite; ComBat moved from last to second. Because this comparison also changes the cell set, we report it as a sensitivity observation rather than a controlled contrast.

### Stress test: when the metric assumptions fail

The kidney cohort was intended as external validation but its two datasets are severely composition-imbalanced: 7,640 of 8,000 sampled cells in the second dataset are proximal-tubule epithelial cells, and only 5 cell types survive the pre-registered filter. Under this condition the batch-mixing metric degenerated — Harmony, the strongest mixer in both other cohorts, obtained iLISI = 0.000, because mixing the batches would require destroying the cell-type structure that distinguishes them. This is a concrete demonstration of the failure mode described by Myradov et al. (2026): when composition is confounded with batch, a metric based on local neighbourhood composition becomes uninformative, and a method can be penalised precisely for preserving biology.

The leaderboard collapsed. Composite scores were scANVI 0.790 ± 0.018, ComBat 0.569 ± 0.001, unintegrated 0.534 ± 0.003, Harmony 0.521 ± 0.011, scVI 0.431 ± 0.033, with Kendall's W = 0.080 (95% CI 0.050–0.754) — an order of magnitude below the other cohorts. Two winner flips occurred across the weight range (w = 0.113, unintegrated → scANVI; w = 0.863, scANVI → scVI), and **all ten method pairs inverted at some weight**, with **all five methods Pareto-optimal**. Method variance remained high (94.6–99.5%), so the collapse was not noise: the ranking became genuinely undetermined because every method occupied a different point on a trade-off frontier.

### Pareto incompatibility predicts rank concordance

Because an inversion exists exactly when two methods are Pareto-incomparable, the number of invertible pairs is countable from the score table. Across cohorts that count tracks the concordance of metric rankings:

| Cohort | Pareto-optimal methods | Invertible pairs (of 10) | Kendall's W |
|---|---|---|---|
| Bone marrow | 2 of 5 | 4 | 0.360 |
| Blood | 3 of 5 | 6 | 0.344 |
| Kidney (stress) | 5 of 5 | 10 | 0.080 |

The relationship is not strictly monotone between the first two cohorts, but the extreme case is unambiguous: when composition imbalance pushes every method onto the frontier, no weighting can order them, and metric concordance collapses. In other words, **rank instability is a property of the cohort's Pareto structure, not of the metrics themselves** — a benchmark can therefore predict its own instability from its score table before any weighting is chosen.

### What the three cohorts imply for practice

Across cohorts, the quantity that determined whether a conclusion was safe was not the method's rank but the distance from the chosen weight to the nearest inversion point: 0.334 in bone marrow, 0.001 in blood, and 0.287 in the kidney stress cohort — where the nearest boundary lay below rather than above the chosen weight, so the ranking was safe at 0.4 but the region of stability was narrow on both sides. A benchmark that reports only a composite at a single weight therefore reports neither how close it sits to a boundary nor which pairs are at risk. Reporting the Pareto set, the count of invertible pairs and the pairwise $w^*$ supplies both, at negligible cost, since all three are computable from the same score table that produced the composite.

---

## Discussion

### Principal findings

Three results organise the paper. First, rank instability in integration benchmarks is not an artefact of metrics being noisy: metric discordance is real and reproducible (W ≈ 0.35 in two independent tissues), but it is fully explained by Pareto incompatibility between methods. Second, the conditions for inversion are computable in closed form from scores a benchmark already produces, so a practitioner can ask before running anything whether a given pair can flip. Third, the stability of a leaderboard is cohort-dependent even when its structure is not: the same pre-registered weighting was safe by 0.334 in one tissue and unsafe by 0.001 in another.

### Relation to prior work

Our H3 result agrees with Chen (2026) that method identity is the dominant source of variation, and our H2 result extends the same line by showing that discordance arises from metric choice alone, without changing weights. The closed-form relation between weights and inversions is, to our knowledge within the searches performed on 2026-12-06, not stated in the single-cell integration literature; Chen (2026) reports flip points empirically but does not derive them or relate them to Pareto structure. Kendiukhov (2026) quantifies ranking instability across evaluation-protocol axes in gene regulatory network benchmarking, which is the closest methodological neighbour; our contribution is to bring that question into single-cell integration and to give a predictive rule rather than descriptive statistics. The metric-failure behaviour we observe in the kidney cohort is consistent with Myradov et al. (2026), and the ComBat degradation is consistent with the artefact findings of Antonsson & Melsted (2025).

### Limitations

1. **Gene space.** The primary cohort is a 458-gene targeted panel. The whole-transcriptome cohort replicates the structural findings but not the ranking, which is itself evidence that gene space matters; conclusions about specific methods should not be extrapolated from the panel.
2. **Cohort provenance.** Each cohort draws its two datasets from a single publication collection. The comparisons are cross-cohort, not independent-study, replications.
3. **Supervised advantage.** scANVI used the evaluation labels during training. Its biological-conservation scores are inflated by construction and are not comparable to unsupervised methods on those metrics; we therefore report the scANVI-excluded analysis alongside every ranking.
4. **Proxy metrics.** All five metrics describe embeddings, not downstream analytical validity. A method that scores well may still distort differential expression or trajectory inference; this was not tested.
5. **Only two cohort sizes.** The tiers were 50% and 100% of an 8,000-per-dataset sample; larger cohorts may behave differently, and the blood cohort already showed that size can matter for ARI.
6. **Stress cohort not validation.** The kidney cohort is composition-imbalanced and cannot serve as external validation; a balanced independent cohort remains outstanding.
7. **Post hoc analyses.** The weight sweep, inversion thresholds and Pareto analysis were specified after the primary results were known (deviation D6) and are labelled exploratory. They are internally validated by replication across cohorts, but they were not pre-registered.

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

---

## Supplementary File 1 — Pre-registration and deviations

The locked protocol and the full deviation log (D1–D6, including D4b) are provided as `PREREGISTRATION.md`. Deviations were: two data-source substitutions driven by bandwidth and dataset availability (D1, D3), a QC threshold scaled to panel size (D4) and capped (D4b), an adaptive batch-axis rule (D5), and the post hoc rank-inversion analyses (D6). No pre-registered hypothesis, metric, weight or decision rule was altered after results were seen.
