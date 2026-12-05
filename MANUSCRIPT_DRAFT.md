# Rank stability of single-cell batch integration methods under pre-registered criteria

**Working title.** How stable is the leaderboard? Pre-registered evaluation of batch-integration method rankings across random seeds, cohort size and metric composition.

**Status:** draft — Results pending computation. All numerical claims in Results/Abstract are placeholders until the analysis run completes.

---

## Abstract

Batch integration is a prerequisite for almost every multi-cohort single-cell analysis, and method choice is routinely justified by benchmark leaderboards. Those leaderboards are usually computed once, on one data configuration, with one composite score. Here we ask a narrower, falsifiable question: does the ranking of integration methods survive changes that ordinary analysts make without thinking twice — a different random seed, a different cohort size, and a different metric? We pre-registered the question, the five competing strategies, the five evaluation metrics, the weighting and the statistical decision rules before any expression data were loaded. Across 30 integration runs on a cross-cohort human bone-marrow dataset (15,671 cells, 21 donors, 18 cell types, 458 genes), method identity accounted for 95.0–99.8% of the variance in every metric, while random seed (≤ 0.1%) and cohort size (≤ 3.5%) were negligible. Ranking by different single metrics, however, gave discordant orderings in 30.0% of method-pair comparisons, with Kendall's W = 0.360 (95% CI 0.264–0.840). Harmony was the strongest batch mixer (iLISI 0.480) and scANVI the strongest biology preserver (ARI 0.785), so no method dominated; ComBat scored below the unintegrated baseline on batch mixing (iLISI 0.036 vs 0.124). Two of the three pre-registered hypotheses were refuted, and we report the refutations as findings.

---

## Introduction

### The practical problem

When two single-cell datasets are combined, technical variation between them can be larger than the biological variation the study is trying to measure. A family of integration methods has been developed to remove that technical variation while preserving cell-type structure: empirical Bayes correction (ComBat; Johnson et al. 2007, DOI 10.1093/biostatistics/kxj037), clustering-guided linear correction (Harmony; Korsunsky et al. 2019, DOI 10.1038/s41592-019-0619-0), and deep generative models (scVI; Lopez et al. 2018, DOI 10.1038/s41592-018-0229-2; scANVI; Xu et al. 2021, DOI 10.15252/msb.20209620).

Practitioners choose among these using benchmark leaderboards, of which the most influential is the atlas-level benchmark of Luecken et al. (2022, DOI 10.1038/s41592-021-01336-8), which evaluated 68 method–preprocessing combinations across 13 tasks with 14 metrics. An earlier benchmark by Tran et al. (2020, DOI 10.1186/s13059-019-1850-9) recommended a partly different set of methods, which is the first hint that recommendations depend on the evaluation configuration rather than on the methods alone.

### What is already known about leaderboard fragility

Three lines of evidence converge on the conclusion that integration rankings are not properties of methods alone.

**Metric choice changes the ranking.** Lütge et al. (2021, DOI 10.26508/lsa.202001004) showed that batch-mixing metrics differ in scalability, sensitivity and their ability to handle unequal cell-type composition, so that metrics are not interchangeable. Rautenstrauch & Ohler (2026, DOI 10.1038/s41587-025-02743-4) showed more sharply that silhouette-based metrics violate their own assumptions in the integration setting and cannot be relied on to assess either batch removal or biological conservation. Myradov et al. (2026, bioRxiv preprint, DOI 10.64898/2026.04.22.720135) report that existing metrics are evaluated under assumptions — balanced composition, simple cluster geometry, homogeneous density — that are routinely violated in practice, and that rankings differ between benchmarks. Yi et al. (2025, DOI 10.1186/s13059-025-03869-z) note that iLISI, cLISI and kBET are all computed on a kNN graph built over all cells, which makes them sensitive to cohort size.

**Metric weighting changes the winner.** Chen (2026, Research Square preprint, DOI 10.21203/rs.3.rs-10462090/v1) re-analysed the public scIB benchmark and swept the batch-versus-biology weight from 0 to 1 in 1001 steps. The winner changed from scANVI to Scanorama at weight 0.641 and to Harmony at 0.645, and at the most discordant weights Kendall's τb fell to 0.494 with 25.2% of method pairs inverted. This is the closest existing work to the present study.

**Stochasticity and composition change results.** Jain (2026, Research Square preprint, DOI 10.21203/rs.3.rs-11109782/v1) quantified how much embeddings change when only the random seed is altered, finding a stability of 0.258–0.526 for scVI. Zagaria et al. (2026, bioRxiv preprint, DOI 10.64898/2026.06.16.732539) found that 40.46% of cells (Scanpy) change cluster assignment across 100 seeds, which matters because ARI-type metrics depend on clustering. Maan et al. (2024, DOI 10.1038/s41587-023-02097-9) showed with 2,600 integration experiments that dataset imbalance changes clustering, classification, differential expression, mapping and trajectory inference. Park & Hauschild (2024, DOI 10.1186/s12859-024-05788-5) and Kassab et al. (2026, bioRxiv preprint, DOI 10.64898/2026.02.10.705093) add preprocessing and hyper-parameter sensitivity as further axes. Antonsson & Melsted (2025, DOI 10.1101/gr.279886.124) found that correction procedures themselves introduce measurable artefacts, with Harmony the only method stable across all their tests.

### What is not yet established

Within the searches performed on 2026-12-05 (Section S1), we did not find a study that simultaneously treats **random seed**, **cohort size** and **metric composition** as experimental factors under a pre-registered evaluation protocol, and that reports ranking stability as a quantity with an uncertainty interval. Chen (2026) covers metric weighting; Jain (2026) and Zagaria et al. (2026) cover seed effects on representations and clustering but not on integration-metric rankings; Maan et al. (2024) cover composition imbalance rather than cohort size.

The contribution of the present study is therefore narrow and specific: a pre-registered quantification of how much of the observed ranking is attributable to method, and how much to the evaluation configuration, on a cross-cohort human cohort with nested batch structure.

### Pre-registered hypotheses

- **H1.** scVI and scANVI achieve higher batch-mixing scores than Harmony and ComBat.
- **H2.** Method ranking is sensitive to metric composition: Kendall's coefficient of concordance W < 0.7 when methods are ranked by different single metrics.
- **H3.** Variance contributed by seed and cohort size is not negligible relative to between-method differences: method main effect accounts for < 50% of variance in the composite score.

Each hypothesis is falsifiable, and a negative result will be reported as such.

---

## Methods

### Data

Four public human single-cell datasets were obtained from CZ CELLxGENE Discover (CZI Cell Science Program et al. 2025, DOI 10.1093/nar/gkae1142), version 2025-11-17 of the census mirror:

| Dataset | Tissue | Platform | Donors | Cells | Cell types |
|---|---|---|---|---|---|
| b3a5a10f | bone marrow | BD Rhapsody Targeted mRNA | 15 | 31,586 | 38 |
| cd4c96bb | bone marrow | BD Rhapsody Targeted mRNA | 6 | 49,057 | 39 |
| 5b25a46f | blood | 10x 5' v1 | 4 | 12,822 | 28 |
| 3241c34f | blood | 10x 5' v1 | 10 | 17,308 | 29 |

Batch is defined as the dataset identifier, with donor identifier as a nested sub-batch and sequencing platform as a cross-dataset technical axis. Cell-type labels are the original authors' annotations mapped to the Cell Ontology by CZ CELLxGENE; they are independent of the integration procedures evaluated here.

### Pre-processing

Fixed before any expression data were read, and recorded in the pre-registration document (Supplementary File 1):

1. Cell types retained if present in ≥ 2 datasets and ≥ 1% of the combined cohort.
2. Per-dataset sampling of at most 8,000 cells with a fixed seed.
3. Two cohort-size tiers: 50% and 100% of the sampled cohort, drawn independently.
4. Removal of cells with < 200 detected genes or > 20% mitochondrial counts.
5. Genes restricted to the intersection across all datasets; 3,000 highly variable genes selected per tier with `batch_key = dataset_id`.
6. Log-normalisation for all methods; raw counts retained for scVI/scANVI.

### Methods compared

Unintegrated PCA baseline; ComBat; Harmony; scVI (n_layers = 2, n_latent = 30, n_hidden = 128, dropout 0.1, max 400 epochs, early stopping); scANVI (initialised from the trained scVI model, 100 epochs, cell-type labels used for training only). Downstream analysis uses identical parameters across methods (n_neighbors = 15, Leiden resolution 1.0) so that differences are attributable to integration.

### Experimental design

5 methods × 3 random seeds (0, 1, 2) × 2 cohort-size tiers = **30 integration runs**.

### Evaluation metrics

Batch removal: iLISI and batch silhouette width. Biological conservation: cLISI, cell-type silhouette width, and ARI of Leiden clusters against author cell-type labels. Graph-based metrics computed with scib 1.1.7 (`ilisi_graph`, `clisi_graph`), silhouette metrics with `silhouette` and `silhouette_batch`, ARI with `ari`.

Composite score: `overall = 0.4 × mean(batch metrics) + 0.6 × mean(biological metrics)`, computed on min–max normalised metric values across all 30 runs. Weights were fixed before any result was observed.

### Statistical analysis

- Variance decomposition of each metric and of the composite score into method, seed and cohort-size components.
- Kendall's W of method rankings across the five metrics, with a 1,000-resample bootstrap 95% interval.
- Effect sizes reported as mean differences with 95% confidence intervals; p-values are not used as the sole evidence.
- Training objectives (e.g. the scVI ELBO) are never used as evaluation metrics; proxy metrics are not treated as equivalent to downstream analytical validity.

### Exploratory analyses (registered as deviation D2)

Because silhouette-based metrics have documented assumption violations (Rautenstrauch & Ohler 2026), we additionally recompute the composite score without the two silhouette metrics, and report the proportion of method pairs whose relative order inverts when ranking by different single metrics. These analyses are labelled exploratory and are not mixed with the primary result.

### Software

Python 3.12, scanpy 1.12.6, anndata 0.13.5, scvi-tools 1.5.2, harmonypy, scib 1.1.7, PyTorch 2.4.0+cu121 on an NVIDIA RTX 4060 Laptop GPU (8 GB), CUDA 12.1, driver 531.97. Environment files and run scripts are provided with the submission.

---

## Results and Discussion

See `RESULTS_AND_DISCUSSION.md` (completed). Figures: `figures/fig2_metric_profile`, `figures/fig3_overall`, `figures/fig4_variance_rank`. Data tables: `figures/runs.csv`, `figures/runs_normalised.csv`, `figures/variance_decomposition.csv`, `figures/method_ranks_by_metric.csv`, `figures/summary.json`.

---

## Supplementary S1 — Literature search strategy

Searches performed 2026-12-05 against OpenAlex, Crossref, PubMed E-utilities, Europe PMC and NCBI BioC. Twenty-four references were retained, each verified to have a resolvable DOI or PMID through at least two of these sources. Two items could not be verified and were excluded: the attribution of iLISI/cLISI to Korsunsky et al. (2019), which could not be confirmed from the abstract or accessible full text, and Luecken et al. (2025), for which no abstract could be retrieved. Preprints are marked as such and their claims are treated at preprint strength.

