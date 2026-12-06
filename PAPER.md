# Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks

**Running title:** Task-aware audit of integration benchmarks

**Author:** Shuaichao An

**Affiliation:** School of Big Data and Artificial Intelligence, Zhengzhou University of Science and Technology, Zhengzhou, Henan, China

**Corresponding author:** Shuaichao An  
Email: sca331613@gmail.com  
ORCID: https://orcid.org/0009-0002-0918-5761

---

## Highlights

- Pre-registered 180-run audit of single-cell batch integration across six cohorts.
- Invertible method pairs equal Pareto-incomparable pairs, computable from scores.
- First-place and full-ranking weight margins diverge up to 5.2-fold per tissue.
- Maximally stable leaderboards can still fail to reach a task-optimal method.
- In brain and blood, no composite weight selects the top annotation method.

---

## Abstract

Single-cell batch-integration methods are routinely selected from benchmark leaderboards evaluated at one composite weighting, yet weighted rankings shift with criterion weights—governed by weight stability intervals in multi-criteria decision analysis. We audited what a benchmark can diagnose about both its own rank stability and its ability to serve downstream tasks. Across six public human cohorts spanning five tissues (81,299 distinct cells; 180 pre-registered runs), we evaluated five methods (unintegrated PCA, ComBat, Harmony, scVI, scANVI) across five metrics (iLISI, batch ASW, cLISI, cell-type ASW, ARI) under a fixed 0.4/0.6 batch/biology composite. Method identity explained 66.5–99.8% of variance, whereas seed variance was minimal (structurally zero for three deterministic methods). Cross-metric discordance was reproducible across non-stress tissues (tie-corrected Kendall's $W = 0.328\text{–}0.376$; $0.082$ in an unmixable kidney cohort) and matched Pareto-incomparable pairs exactly. First-place and full-ranking stability margins diverged up to 5.2-fold per tissue (14.1-fold under donor batches); $w = 0.40$ sat $0.333$ from a flip in bone marrow but $0.0003$ in blood ($w^{\ast} = 0.4003$). Brain validation met all three criteria (3/3) with a fixed Harmony winner; tonsil met 3/3 under deviation D9 (19,517 vs. $>20{,}000$ genes) as supplementary validation. A post hoc task-driven audit (D10) across four cohorts asked whether any composite weight selects the task-optimal method. For transductive author-resolution annotation, the reachable window was empty in blood (ComBat optimal, gap $0.100$) and the maximally stable brain leaderboard (unintegrated optimal, gap $0.074$). Benchmarks should audit Pareto sets, dual margins, and task-optimum reachability.

**Keywords:** Single-cell RNA sequencing; Batch integration; Benchmark stability; Task-optimum reachability; Multi-criteria decision analysis; Pareto optimality

---

## 1. Introduction

Batch integration removes technical variation across single-cell RNA-sequencing (scRNA-seq) datasets while preserving biological structure. Widely used algorithms span empirical Bayes adjustment (ComBat; Johnson et al., 2007), iterative clustering-guided linear correction (Harmony; Korsunsky et al., 2019), and deep generative models (scVI; Lopez et al., 2018; scANVI; Xu et al., 2021). Practitioners routinely select among these methods using benchmark leaderboards—most influentially the atlas-level scIB benchmark of Luecken et al. (2022), which evaluated 68 method–preprocessing combinations across 13 tasks using 14 metrics.

Earlier benchmarking studies already indicated that integration rankings are sensitive to evaluation design rather than invariant properties of the algorithms. Tran et al. (2020) recommended a partly different top method set than later atlas-scale evaluations, Büttner et al. (2019) highlighted discrepancies between visual inspection and quantitative local-neighborhood batch-mixing tests, Lütge et al. (2021) demonstrated that batch-mixing metrics differ in scalability, sensitivity, and handling of unequal cell-type composition, and Luo et al. (2025) documented metric sensitivities for subpopulation detection in single-cell and spatial omics data.

A mature body of work outside single-cell genomics formalizes the mathematical structure underlying benchmark aggregation. Combining multiple performance criteria into a single ranking is the central problem of multi-criteria decision analysis (MCDA). Mareschal (1988) introduced weight stability intervals—the range of criterion weights over which an ordering remains invariant—and O'Shea et al. (2026) derived exact analytical weight stability intervals for the weighted sum model using Pareto dominance. Marler and Arora (2010) and Emmerich and Deutz (2018) clarified that positive linear weighted sums can attain only supported (convex) Pareto-optimal solutions. Stochastic multicriteria acceptability analysis (SMAA; Lahdelma et al., 1998; Tervonen and Figueira, 2007; Tervonen and Lahdelma, 2007) formalized rank acceptability indices separating first-place stability from full-ranking stability, while robust ordinal regression distinguishes necessary preference relations holding across all compatible weight vectors from possible relations holding for at least one (Corrente et al., 2013), and Monte Carlo weight-space studies have directly posed the inverse question of which weights place a given alternative first (Mazurek and Strzałka, 2022). Rank reversal has been studied across MCDA frameworks since Belton and Gear (1983), spanning debates over its legitimacy (Saaty and Vargas, 1984), cross-method syntheses (Aires and Ferreira, 2018), and formal infeasibility conditions (Yan and Mao, 2025). Sensitivity analyses for composite indicators are well established (Saisana et al., 2005; Billaut et al., 2009). In machine learning, parallel work has documented the "benchmark lottery" (Dehghani et al., 2021), questioned mean-score aggregation (Rofin et al., 2023; Alzahrani et al., 2024; Huang, 2026; Gjorgjevikj et al., 2026), distinguished top-$k$ from global rank agreement (Oyarhoseini et al., 2026), and tested whether static leaderboards have predictive validity for downstream tasks (Gevers and Daelemans, 2026; Patel et al., 2026).

Two terminological distinctions frame this study. First, "rank reversal" in classical MCDA typically denotes order changes triggered by adding or removing an alternative (a violation of independence of irrelevant alternatives); here we examine rank inversions caused by perturbing criterion weights over a fixed method set. Second, the fact that Pareto-incomparable alternatives invert at an exact critical weight is an elementary corollary of the linear weighted sum model, not a new mathematical theorem.

Recent single-cell studies have sharpened benchmark sensitivity into a central methodological issue. Chen (2026) re-analyzed the public scIB benchmark across 1,001 batch-versus-biology weights (17 methods including the unintegrated baseline, 14 metrics), observing winner flips at $w = 0.641$ and $w = 0.645$ and a drop in Kendall's $\tau_b$ to $0.494$ with $25.2\%$ of method pairs inverted. Rautenstrauch and Ohler (2026) showed that silhouette-based metrics violate core geometric assumptions in batch-integration embeddings. Myradov et al. (2026) demonstrated ranking shifts under composition imbalance, partial cell-type overlap, heterogeneous density, and differing cluster geometries and proposed sBEE, while Yi et al. (2025) addressed $k$-nearest-neighbor (kNN) graph metric dependence via scIB-E. Beyond single-cell integration, Kendiukhov (2026) quantified protocol-axis ranking instability in gene regulatory network benchmarking. Concurrently, Jain (2026) documented seed-driven embedding variability (scVI stability $0.258\text{–}0.526$), Zagaria et al. (2026) found that $40.46\%$ of cells change Leiden cluster assignments across 100 seeds in Scanpy, Maan et al. (2024) showed across 2,600 integrations that dataset imbalance alters clustering, classification, differential expression, mapping, and trajectory inference, and Kassab et al. (2026) and Park and Hauschild (2024) quantified hyperparameter and data-transformation sensitivity.

These studies establish that integration rankings depend heavily on evaluation configuration, yet leave two practical questions unanswered for a practitioner consulting a leaderboard: (i) what can a benchmark diagnose about its own rank stability directly from its reported score table, and (ii) even when a composite leaderboard _is_ maximally stable, can any choice of composite weights actually select the method that performs best on a concrete downstream research task?

Here we address both questions through a pre-registered 180-run audit across six public human cohorts and a post hoc task-aware audit across four cohorts (Fig. 1). We state our contributions and boundaries explicitly. First, we apply the two-criterion weight-stability-interval framework (Mareschal, 1988) to single-cell integration score tables, showing empirically that invertible pairs equal Pareto-incomparable pairs and separating **first-place stability margin** from **full-ranking stability margin**, which diverge by up to 5.2-fold per tissue (14.1-fold under a donor-batch axis). Second, we audit six cohorts spanning five tissues—including an unmixable kidney stress cohort, a protocol-locked independent brain validation cohort, and a supplementary composition-balanced tonsil cohort—together with a label-use fairness audit of scANVI. Third, we introduce an operational **task-optimum reachability** audit using the exact upper envelope of the composite score, demonstrating that a maximally stable leaderboard can still be systematically unable to select the task-optimal method at _any_ weight $w \in [0, 1]$. We do not claim discovery of weight-driven rank flips (established on scIB by Chen, 2026), do not propose a new evaluation metric (addressed by Yi et al., 2025; Myradov et al., 2026), and do not claim priority over classical MCDA reachability concepts; rather, we evaluate their concrete application and operational failure modes in single-cell integration benchmarking.

### 1.1. Pre-registered hypotheses

Three falsifiable hypotheses, together with all preprocessing rules, metrics, composite weights, and decision criteria, were locked before any expression data were loaded (Supplementary File 1):

- **H1.** Deep generative models (scVI and scANVI) achieve higher batch-mixing scores than Harmony and ComBat.
- **H2.** Method rankings are sensitive to metric choice: Kendall's $W < 0.7$ across single-metric rankings.
- **H3.** Random seed and cohort-size variance are non-negligible relative to between-method variance: method main effect $< 50\%$ of total variance.

---

## 2. Materials and methods

### 2.1. Data acquisition and cohort structure

All datasets were retrieved from CZ CELLxGENE Discover (CZI Cell Science Program et al., 2025) using census mirror `2025-11-17`. Six cohorts spanning five human tissues were assembled from eight public primary datasets (Table 1). All cell-type annotations were generated by the original study authors and mapped to the Cell Ontology independently of the integration procedures evaluated here.

**Table 1.** Summary of the six human scRNA-seq cohorts evaluated across 180 integration runs.

| Cohort                    | Datasets | Tissue      | Sequencing platform       | Batch axis | Cells after QC | Genes (HVGs / total) | Donors | Cell types | Role                            |
| ------------------------- | -------: | ----------- | ------------------------- | ---------- | -------------: | -------------------- | -----: | ---------: | ------------------------------- |
| Bone marrow (primary)     |        2 | Bone marrow | BD Rhapsody Targeted mRNA | Dataset    |         15,671 | 458 / 458            |     21 |         18 | Primary                         |
| Bone marrow (donor batch) |        1 | Bone marrow | BD Rhapsody Targeted mRNA | Donor      |          7,679 | 458 / 458            |     15 |         16 | Sensitivity                     |
| Blood                     |        2 | Blood       | 10x 5' v1                 | Dataset    |         16,000 | 3,000 / 35,477       |     10 |         13 | Replication                     |
| Kidney                    |        2 | Kidney      | 10x 5' v1 / 3' v2         | Dataset    |         15,980 | 3,000 / 31,875       |     18 |          5 | Stress test                     |
| Brain white matter        |        1 | Brain       | 10x 3' v2 (snRNA-seq)     | Donor      |         17,648 | 3,000 / 20,110       |      9 |         10 | Independent validation A        |
| Tonsil                    |        1 | Tonsil      | 10x 3' v2 + 5' v1         | Donor      |         16,000 | 3,000 / 19,517       |      7 |         14 | Supplementary validation B (D9) |

**Cohort accounting.** The bone-marrow donor-batch sensitivity cohort re-analyzes the leukemic bone-marrow dataset alone (donor identifiers AML3, Q59, AML1, AML127, and others), which is one of the two datasets composing the primary bone-marrow cohort. Its 7,679 cells represent an independent random sample from the same 31,586-cell source dataset and may partially overlap with the primary cohort sample; accordingly, these cells are never double-counted in study totals. Distinct cells analyzed across the five tissues total $15{,}671 + 16{,}000 + 15{,}980 + 17{,}648 + 16{,}000 = 81{,}299$.

**Validation cohort selection and protocol deviations D8–D9.** The independent validation protocol was locked and committed prior to downloading any validation data (Supplementary File 2; commit `cf0f3d1`). Its mechanical selection rule specified: human primary data, 10x whole-transcriptome sequencing ($>20{,}000$ genes), $\ge 8$ donors, 10,000–40,000 cells, $\ge 10$ cell types, file size $\le 250$ MB, from a collection unused by any earlier cohort, selecting the first match lexicographically by `collection_id` with `donor_id` as the batch axis. This rule returned a single-nucleus brain white-matter dataset (17,648 cells after QC, 20,110 genes, 9 donors, 10 cell types; validation A).

Donor-composition auditing subsequently showed that brain white matter was only moderately composition-balanced (raw mean donor Jensen–Shannon divergence $\mathrm{JSD} = 0.143$, versus $0.006$ in blood). Under deviation D8 (registered prior to download), donor balance was operationalized directly from Census `obs` metadata, the donor floor was relaxed to $\ge 6$ (file cap $\le 300$ MB) to yield a non-empty candidate pool, and the candidate minimizing raw mean donor JSD was added without replacing brain: a human tonsil dataset (7 donors, 22 raw / 14 filtered cell types, raw mean $\mathrm{JSD} = 0.032$, sampled to 16,000 cells to match cohort scale; validation B).

After download, the tonsil H5AD file contained **19,517 genes**, falling below the protocol's self-imposed $>20{,}000$-gene inclusion threshold. That threshold was retained and not relaxed. Because whole-transcriptome versus targeted sequencing is defined by experimental chemistry (10x 3' v2 / 5' v1 versus the 458-gene BD Rhapsody panel in bone marrow) rather than a gene-count cutoff, the dataset remains valid whole-transcriptome data; however, it fails our pre-specified inclusion rule. Pre-download screening did not detect this shortfall because the `/curation/v1/datasets` metadata endpoint used during screening did not return a feature count, leaving 10x assay identity as an imperfect proxy, while intermittent SOMA access prevented reading the `var` metadata layer prior to download (recorded from our execution logs). The shortfall is registered as deviation **D9**: brain white matter (20,110 genes) stands as the sole independent validation cohort satisfying the original protocol in full, whereas tonsil is reported explicitly as a **supplementary validation carrying protocol deviation D9**. All 30 tonsil runs are retained and no replacement cohort was sought.

### 2.2. Preprocessing

Preprocessing rules were fixed before expression matrices were loaded (with feasibility-driven threshold scaling and capping registered prior to integration as deviations D4 and D4b; Supplementary File 1). Cell types were retained if present in $\ge 2$ datasets (for multi-dataset cohorts) and accounting for $\ge 1\%$ of the combined cohort. Up to 8,000 cells were sampled per dataset using a fixed seed (16,000 total for tonsil; all 17,648 retained for brain under D7), and two cohort-size tiers were drawn: 50% (`t50`) and 100% (`t100`). Cells were excluded if they expressed fewer than $\min(200, \max(50, 0.10 \times N_{\text{genes}}))$ genes—yielding 50 genes for the 458-gene targeted panel and 200 genes for all whole-transcriptome cohorts—or $>20\%$ mitochondrial counts. Genes were restricted to the intersection across datasets within each cohort; for whole-transcriptome cohorts, 3,000 highly variable genes (HVGs) were selected per tier with `batch_key` set to the cohort batch axis. Log-normalized counts were supplied to PCA, ComBat, and Harmony, while raw counts (`layers["counts"]`) were retained for scVI and scANVI.

### 2.3. Integration methods and experimental design

Five methods were evaluated in a fully crossed balanced design of 5 methods $\times$ 3 random seeds ($0, 1, 2$) $\times$ 2 cohort-size tiers (`t50`, `t100`) $= 30$ integrations per cohort, totaling 180 integrations across six cohorts (Fig. 1a):

1. **Unintegrated baseline:** 50-component PCA (`arpack` solver) on log-normalized expression without batch correction.
2. **ComBat** (Johnson et al., 2007): empirical Bayes batch adjustment (`scanpy.pp.combat`) followed by 50-component PCA.
3. **Harmony** (Korsunsky et al., 2019): iterative clustering-guided linear correction (`harmonypy.run_harmony`, `max_iter_harmony = 20`) on 50-component PCA.
4. **scVI** (Lopez et al., 2018): variational autoencoder (`n_layers = 2`, `n_latent = 30`, `n_hidden = 128`, `dropout_rate = 0.1`, learning rate $10^{-3}$, up to 400 epochs with early stopping).
5. **scANVI** (Xu et al., 2021): semi-supervised extension initialized from the trained scVI model and trained for 100 epochs using `cell_type` labels (`unlabeled_category = "unknown"`).

Downstream neighborhood graph construction and clustering were held identical across all methods (`n_neighbors = 15`; Leiden clustering with `resolution = 1.0`, `flavor = "igraph"`, `n_iterations = 2`, fixed `random_state = 0`).

**Implementation constraints affecting interpretation.** In this implementation, PCA (`arpack`), ComBat, and Harmony (`harmonypy.run_harmony` using its default fixed random state) are deterministic; consequently, their seed-to-seed variance is identically zero, and the seed factor carries information solely for scVI and scANVI. Fixing `random_state = 0` in Leiden clustering implies that ARI seed variance reflects integration-model stochasticity alone and constitutes a lower bound on total clustering variability.

### 2.4. Evaluation metrics and composite score

Following scIB conventions (Luecken et al., 2022) implemented in `scib` v1.1.7, five metrics were computed on each embedding: two batch-removal metrics—graph integration Local Inverse Simpson's Index (**iLISI**) and batch average silhouette width (**batch ASW**, `silhouette_batch`, which requires `label_key = "cell_type"`)—and three biological-conservation metrics—cell-type LISI (**cLISI**), cell-type average silhouette width (**cell-type ASW**), and Adjusted Rand Index (**ARI**) comparing Leiden clusters against author annotations. Training objectives (e.g., scVI ELBO) were never used as evaluation metrics.

Within each cohort, every metric was min–max normalized to $[0, 1]$ across all 30 runs. Batch-removal score $B$ was the arithmetic mean of normalized iLISI and batch ASW; biological-conservation score $G$ was the arithmetic mean of normalized cLISI, cell-type ASW, and ARI. The pre-registered composite score was fixed at

$$S(w) = w B + (1 - w) G, \qquad w_{\text{pre}} = 0.40.$$

### 2.5. Variance decomposition and rank concordance

For each normalized metric and composite score, total sum of squares was decomposed across the three orthogonal main effects of the balanced crossed design (method, seed, cohort-size tier), with $\text{residual} = 1 - (\text{SS}_{\text{method}} + \text{SS}_{\text{seed}} + \text{SS}_{\text{tier}})/\text{SS}_{\text{total}}$ capturing interactions and residual stochasticity.

Cross-metric ranking agreement was quantified by tie-corrected Kendall's coefficient of concordance ($W$) over the five method-mean metric rankings:

$$W = \frac{12 \sum_{i=1}^{n} (R_i - \bar{R})^2}{k^2 (n^3 - n) - k \sum_{j=1}^{k} \sum_{g} (t_{jg}^3 - t_{jg})},$$

where $n = 5$ methods, $k = 5$ metrics, $R_i$ is the sum of average ranks for method $i$, and $t_{jg}$ is the size of tied group $g$ in metric $j$. We explicitly separated four distinct sources of uncertainty (2,000 resamples each, `numpy.random.default_rng(0)`): (i) **metric-selection sensitivity** (resampling the five metrics with replacement and leave-one-metric-out); (ii) **algorithm-run uncertainty** (resampling seeds jointly across methods to preserve pairing, plus leave-one-seed-out); (iii) **sample-size sensitivity** ($W$ computed separately within `t50` and `t100`); and (iv) **biological population uncertainty**, which is **not estimable** here because runs within a cohort share cells, size tiers are nested rather than independent biological replicates, three methods are deterministic, and only three seeds were run. Accordingly, $W$ is reported descriptively with conditional intervals, without statistical significance claims or population confidence intervals.

### 2.6. Score-table rank-inversion analysis (post hoc, deviation D6)

For any pair of methods $a$ and $b$ with cohort-mean normalized scores $(B_a, G_a)$ and $(B_b, G_b)$, let $\Delta B = B_a - B_b$ and $\Delta G = G_a - G_b$. Their linear composite difference $S_a(w) - S_b(w) = w\,\Delta B + (1 - w)\,\Delta G$ vanishes at the critical weight

$$w^{\ast} = \frac{\Delta G}{\Delta G - \Delta B}.$$

This closed form is the two-alternative, two-criterion special case of the weight stability interval of Mareschal (1988) and defines the boundary between Pareto-incomparable points in the $(B, G)$ plane (Marler and Arora, 2010; Fig. 1b–c). An interior rank inversion is observable if and only if $0 < w^{\ast} < 1$ (equivalently, $\Delta B$ and $\Delta G$ have opposite signs, so neither method Pareto-dominates the other). Leaders on each side of $w^{\ast}$ are determined directly from endpoint scores ($G$ at $w = 0$; $B$ at $w = 1$) to remain exact for boundary ties and dominated pairs. All calculations operate on unrounded floating-point values and are verified by eleven unit tests (`tests/test_rank_inversion.py`).

From the exact upper envelope $\max_m S_m(w)$ and all interior pairwise crossings $\{w^{\ast}_{a,b} \in (0, 1)\}$, we computed two distinct stability margins relative to $w_{\text{pre}} = 0.40$ (Fig. 1c):

- **First-place margin:** $\min_{c \in \mathcal{C}_{\text{win}}} |c - w_{\text{pre}}|$, the distance to the nearest weight at which the winning method set changes (encoded as undefined/`None`, never zero, when one method wins across all $w \in [0, 1]$).
- **Full-ranking margin:** $\min_{(a,b):\, 0 < w^{\ast}_{a,b} < 1} |w^{\ast}_{a,b} - w_{\text{pre}}|$, the distance to the nearest weight at which _any_ pair of methods changes relative order.

### 2.7. Donor composition balance, stratified iLISI diagnostic, and label-use fairness

**Donor composition balance.** For single-dataset cohorts with donor batches, composition heterogeneity was quantified prior to expression download directly from the Census `obs` layer (`donor_id` $\times$ `cell_type` counts). For each donor $d$ with empirical cell-type probability vector $p_d$ and pooled cohort distribution $q$, we computed the base-2 Jensen–Shannon divergence (un-square-rooted, bounded in $[0, 1]$):

$$\mathrm{JSD}(p_d \parallel q) = \tfrac{1}{2} D_{\mathrm{KL}}\!\left(p_d \parallel m_d\right) + \tfrac{1}{2} D_{\mathrm{KL}}\!\left(q \parallel m_d\right), \qquad m_d = \tfrac{1}{2}(p_d + q),$$

reporting the unweighted arithmetic mean and maximum across donors.

**Cell-type-stratified batch mixing (CiLISI diagnostic).** To distinguish genuine cross-batch non-mixing from composition-induced iLISI collapse in the kidney cohort, we evaluated four complementary checks on unintegrated and Harmony embeddings using normalized median inverse Simpson index $(\mathrm{iLISI} - 1)/(n_{\text{batches}} - 1)$: (i) within-cell-type kNN graphs ($k = 90$) for every cell type with $\ge 100$ cells and $\ge 2$ batches; (ii) global neighborhood-size sensitivity at $k \in \{30, 60, 90, 150\}$; (iii) unconditional global batch-label permutation null (20 permutations, $k = 90$); and (iv) within-cell-type batch-label permutation null (20 permutations, $k = 90$), which preserves exact cell-type composition imbalance.

**Label-use fairness of scANVI.** Because scANVI trains with the same `cell_type` labels used by four of the five metrics, metrics were strictly partitioned into the **single label-free metric** (**iLISI**) versus the **four label-using metrics** (**batch ASW**, which calls `silhouette_batch` with `label_key = "cell_type"`, plus **cLISI**, **cell-type ASW**, and **ARI**). Methods were ranked separately on normalized iLISI and on the mean $z$-score across the four label-using metrics, and every cohort leaderboard is reported both with and without scANVI.

### 2.8. Downstream readouts and task-optimum reachability (post hoc, deviation D10)

Because embeddings were not saved during the main 180-run sweep, all five integrations were recomputed at identical preprocessing, tier, and seed (`t100`, seed 0) and persisted to disk: 15 recomputations across bone marrow primary, blood, and tonsil for the initial four-readout downstream supervision split, plus 5 recomputations in brain white matter for the four-cohort task-driven audit (20 embedding recomputations in total—existing design conditions rather than new experimental runs, leaving the 180 pre-registered integrations unchanged).

**Downstream supervision split.** On bone marrow, blood, and tonsil embeddings, we evaluated per-cell-type Euclidean silhouette width, per-cell-type kNN purity ($k = 15$), Leiden cluster recovery (maximum cluster-level $F_1$, recovery defined as $\ge 0.5$), and held-out kNN label transfer ($k = 15$, stratified 50/50 split; per-type accuracy, overall macro $F_1$, and rare-type macro $F_1$ for types $<2\%$ of the cohort), comparing the range across the four unsupervised methods against the supervision gap (scANVI minus unsupervised mean).

**Task readouts and task-optimum reachability.** Across all four cohorts with saved embeddings (bone marrow, blood, tonsil, and brain), we defined three operational downstream tasks:

- **T1 (Rare population identification):** mean best-cluster Leiden $F_1$ across cell types representing $<2\%$ of the cohort.
- **T2 (Author-resolution cell annotation, transductive):** held-out 50/50 kNN label transfer ($k = 15$, macro $F_1$) using the original authors' fine-grained labels (`Cell_label` in bone marrow, `seurat_clusters` in blood, `author_cell_type` in tonsil, `author_cell_types` in brain; classes with $<10$ cells excluded—2 classes / 8 cells in blood, 0 elsewhere), which represent a _different_ annotation resolution from the ontology `cell_type` labels used to train scANVI. **T1 and T2 are transductive evaluations:** embeddings were computed on the full cohort before splitting cells at random, so test cells were integrated alongside training cells. They measure representation separability of author labels and do _not_ estimate generalization to unseen donors.
- **T3 (Within-donor disease-state preservation, brain cohort only):** held-out 50/50 kNN recovery accuracy of multiple-sclerosis (MS) lesion state (A, CA, CI, NAWM, RM) stratified strictly _within_ each MS donor (`MS121`, `MS122`, `MS176`, `MS242`) and cell type (17 donor $\times$ cell-type strata with $\ge 60$ cells and $\ge 2$ lesion classes having $\ge 20$ cells; 9,840 cells total), removing donor batch effects completely. T3 could not be evaluated in the other cohorts because available condition variables were constant within donor. An earlier pooled split without donor stratification had appeared to place ComBat ahead of Harmony by 8 percentage points due to donor confounding and was replaced by this within-donor split.

Formally, let $\mathrm{champion}(w) = \arg\max_m S_m(w)$ be the exact winner set of the linear composite at weight $w \in [0, 1]$, and let $m^{\ast}$ be the method maximizing a given task readout. The task optimum is **reachable** if there exists $w \in [0, 1]$ such that $m^{\ast} \in \mathrm{champion}(w)$, and its **reachable window** is the union of exact upper-envelope weight segments where $m^{\ast} \in \mathrm{champion}(w)$ (computed analytically via `rankinversion.py`, avoiding grid-discretization errors; all nine cohort–task evaluations agreed identically with a 1,001-point sweep). When the reachable window is empty, no composite weighting can select the task-optimal method, and the **unreachable gap** quantifies the difference between the task-optimal score and the highest task score attainable by any composite champion across $w \in [0, 1]$.

### 2.9. Software environment

All analyses were executed in Python 3.12.3 with `scanpy` 1.12.6, `anndata` 0.13.5, `scvi-tools` 1.5.2, `harmonypy`, `scib` 1.1.7, `numpy` 2.5.5, `pandas` 2.3.3, `scikit-learn` 1.9.1, and `PyTorch` 2.4.0+cu121 (CUDA 12.1) on an NVIDIA RTX 4060 Laptop GPU (8 GB, driver 531.97).

---

## 3. Results

### 3.1. Primary bone-marrow cohort: two of three pre-registered hypotheses were refuted

All 30 pre-registered integrations completed cleanly (Figs. 2–4). At $w_{\text{pre}} = 0.40$, composite scores (mean $\pm$ SD across six runs per method) were scANVI $0.844 \pm 0.026$, Harmony $0.482 \pm 0.008$, scVI $0.335 \pm 0.017$, unintegrated $0.242 \pm 0.007$, and ComBat $0.065 \pm 0.006$ (Fig. 3).

**H1 was refuted.** Rather than deep generative models leading batch removal, Harmony achieved the highest batch mixing on both raw iLISI ($0.480 \pm 0.045$, versus scVI $0.380 \pm 0.058$ and scANVI $0.330 \pm 0.052$) and raw batch ASW ($0.953$, versus $0.934$ and $0.926$; Fig. 2). ComBat scored below the unintegrated baseline on raw iLISI ($0.036 \pm 0.005$ vs. $0.124 \pm 0.019$) and batch ASW ($0.855$ vs. $0.913$), degrading batch mixing on this cohort.

**H2 was supported descriptively.** Tie-corrected Kendall's $W$ across the five metrics was $0.360$ (well below the pre-registered $0.70$ threshold), with 15 of 50 method-pair $\times$ metric comparisons ($30.0\%$) inverting relative to the iLISI ranking (Fig. 4b). Decomposing the four uncertainty sources (Table 2) confirmed that algorithm-run uncertainty (paired seed-bootstrap interval $[0.312, 0.360]$) and tier variation (`t50` $0.360$, `t100` $0.440$) stayed far below $0.70$, whereas metric resampling spanned $[0.264, 0.840]$, reflecting genuine discordance between batch and biological metrics.

**Table 2.** Four-way uncertainty decomposition for tie-corrected Kendall's $W$ in the primary bone-marrow cohort (cross-cohort breakdown in Table S4).

| Uncertainty source    | Operational probe                                   | Bone-marrow result                                  |
| --------------------- | --------------------------------------------------- | --------------------------------------------------- |
| Metric selection      | 2,000 metric resamples; leave-one-metric-out        | Interval $[0.264, 0.840]$; LOO $0.168\text{–}0.304$ |
| Algorithm run         | 2,000 paired seed resamples; leave-one-seed-out     | Interval $[0.312, 0.360]$; LOO $0.320\text{–}0.360$ |
| Sample size (tier)    | $W$ computed within each tier                       | `t50` $= 0.360$, `t100` $= 0.440$                   |
| Biological population | Not estimable from single-cohort shared-cell design | Not estimable                                       |

**H3 was refuted.** Method identity accounted for $95.0\text{–}99.8\%$ of total variance across individual metrics and $99.7\%$ of composite variance (Fig. 4a), while seed accounted for $\le 0.1\%$ and cohort-size tier $\le 3.5\%$ (highest for iLISI; $0.1\%$ for ARI). Within the two stochastic methods, within-tier raw iLISI ranges across seeds were $0.037$ (`t100`) to $0.060$ (`t50`) for scVI and $0.019$ (`t50`) to $0.021$ (`t100`) for scANVI—measurable, but small relative to inter-method gaps.

### 3.2. Rank instability is exactly Pareto incompatibility

Sweeping batch weight $w$ continuously across $[0, 1]$ produced a single global winner switch in bone marrow at exact critical weight $w^{\ast} = 0.7332$ (scANVI $\to$ Harmony; Fig. 5a), leaving a first-place margin of $0.3332$ from $w_{\text{pre}} = 0.40$.

Pairwise critical thresholds were markedly heterogeneous (Table 3). Exactly 4 of the 10 method pairs inverted within $(0, 1)$, whereas the remaining 6 never inverted at any weight. Score-plane geometry explains this exactly (Fig. 5b): only Harmony ($B = 0.957$, $G = 0.166$) and scANVI ($B = 0.667$, $G = 0.961$) lay on the Pareto frontier, while scVI ($0.758, 0.052$), unintegrated ($0.392, 0.142$), and ComBat ($0.010, 0.102$) were strictly dominated. Notably, **Harmony strictly Pareto-dominated scVI** on both axes ($B$: $0.957$ vs. $0.758$; $G$: $0.166$ vs. $0.052$), so no non-negative weighting can rank scVI above Harmony. Excluding scANVI left Harmony as the winner across all $w \in [0, 1]$ with zero winner inversions.

**Table 3.** Exact pairwise critical-weight inversion thresholds ($w^{\ast}$) in the primary bone-marrow cohort (leaders verified at endpoints $w = 0$ and $w = 1$).

| Method pair           | Critical weight $w^{\ast}$ | Ordering across $w \in [0, 1]$                                                  |
| --------------------- | -------------------------: | ------------------------------------------------------------------------------- |
| ComBat vs. scVI       |                   $0.0626$ | ComBat $>$ scVI for $w < 0.0626$; scVI $>$ ComBat above                         |
| scVI vs. Unintegrated |                   $0.1962$ | Unintegrated $>$ scVI for $w < 0.1962$; scVI $>$ Unintegrated above             |
| Harmony vs. scANVI    |                   $0.7332$ | **scANVI $>$ Harmony for $w < 0.7332$; Harmony $>$ scANVI above** (winner flip) |
| scANVI vs. scVI       |                   $0.9089$ | scANVI $>$ scVI for $w < 0.9089$; scVI $>$ scANVI above                         |
| Remaining 6 pairs     |           None in $(0, 1)$ | Dominated pairs never invert                                                    |

Because the nearest pairwise inversion to $w_{\text{pre}} = 0.40$ was scVI versus unintegrated at $w^{\ast} = 0.1962$, the **full-ranking margin** ($0.2038$) was substantially narrower than the **first-place margin** ($0.3332$; Table 4). Removing both silhouette metrics in an exploratory sensitivity check (deviation D2, motivated by Rautenstrauch and Ohler, 2026) preserved the exact composite ordering (scANVI $0.819$, Harmony $0.514$, scVI $0.325$, unintegrated $0.188$, ComBat $0.092$), confirming that the leaderboard did not depend on silhouette assumptions.

**Table 4.** First-place and full-ranking weight stability margins relative to $w_{\text{pre}} = 0.40$ across all six cohorts.

| Cohort                      | Winner at $w = 0.40$ | First-place margin | Full-ranking margin | Nearest inverting pair ($w^{\ast}$) | Margin ratio (first / full) |
| --------------------------- | -------------------- | -----------------: | ------------------: | ----------------------------------- | --------------------------: |
| Bone marrow (primary)       | scANVI               |           $0.3332$ |            $0.2038$ | scVI vs. Unintegrated ($0.1962$)    |                 $1.6\times$ |
| Bone marrow (donor batch)   | scANVI               |           $0.2644$ |            $0.0187$ | Harmony vs. scVI ($0.3813$)         |                $14.1\times$ |
| Blood                       | scANVI               |           $0.0003$ |            $0.0003$ | Harmony vs. scANVI ($0.4003$)       |                 $1.0\times$ |
| Kidney (stress)             | scANVI               |           $0.2874$ |            $0.0549$ | Harmony vs. scVI ($0.4549$)         |                 $5.2\times$ |
| Brain white matter (val. A) | Harmony              |  Undefined (fixed) |            $0.0255$ | scVI vs. Unintegrated ($0.3745$)    |                           — |
| Tonsil (val. B, D9)         | scANVI               |           $0.3585$ |            $0.3585$ | Harmony vs. scANVI ($0.7585$)       |                 $1.0\times$ |

### 3.3. Whole-transcriptome replication: structural properties hold, winner margin collapses

In the whole-transcriptome blood cohort (16,000 cells, 3,000 HVGs of 35,477 genes), composite scores were scANVI $0.7415 \pm 0.0451$, Harmony $0.7413 \pm 0.0452$ (numerically tied at three decimal places), unintegrated $0.664 \pm 0.002$, ComBat $0.498 \pm 0.068$, and scVI $0.399 \pm 0.020$ (Fig. 6b; Table S2).

Three structural findings replicated directly: method identity dominated variance ($66.5\text{–}98.3\%$ across metrics; $92.6\%$ composite), metric discordance remained reproducible (tie-corrected $W = 0.344$, paired seed-bootstrap interval $[0.232, 0.344]$; metric-selection interval $[0.152, 0.968]$), and Harmony again strictly Pareto-dominated scVI ($B$: $0.846$ vs. $0.755$; $G$: $0.672$ vs. $0.162$).

Two critical features diverged from bone marrow. First, the global winner inversion occurred at exact critical weight $w^{\ast} = 0.4003$ ($0.400284$, scANVI $\to$ Harmony), placing $w_{\text{pre}} = 0.40$ on a knife-edge with both stability margins equal to **$0.0003$** (Table 4; Fig. 6c). Second, the unintegrated baseline moved onto the Pareto frontier alongside Harmony and scANVI (6/10 invertible pairs) and rose to third place, while cohort-size tier explained $29.8\%$ of ARI variance (versus $0.1\%$ in bone marrow).

### 3.4. Changing the batch axis alters method rankings and dominance

Re-executing the identical 30-run design on the single leukemic bone-marrow dataset with donor as the batch axis (15 donors, 7,679 cells) rearranged the composite leaderboard completely: scANVI $0.670$, ComBat $0.354$, unintegrated $0.323$, scVI $0.311$, and Harmony $0.307$ (Table S2). Tie-corrected Kendall's $W$ dropped to $0.144$ (paired seed-bootstrap interval $[0.104, 0.176]$; Table S4), 9 of 10 method pairs inverted across $w \in [0, 1]$, and Harmony moved from Pareto-optimal in cross-dataset bone marrow to Pareto-dominated and last overall (Table S5). Here the first-place margin ($0.2644$) exceeded the full-ranking margin ($0.0187$, Harmony vs. scVI at $w^{\ast} = 0.3813$) by 14.1-fold (Table 4). Because this sensitivity analysis alters both batch axis and cell subset, we report it as a sensitivity observation rather than a controlled contrast.

### 3.5. Kidney stress test: genuine non-mixing collapses the leaderboard

In the kidney cohort (15,980 cells, 2 datasets differing in laboratory and chemistry: 10x 5' v1 vs. 3' v2), composition was severely skewed: 7,640 of 8,000 sampled cells in `KIDNEY_B` were proximal-tubule epithelial cells, versus 3,136 in `KIDNEY_A`, whereas the four rarer surviving types were $95\text{–}98\%$ `KIDNEY_A`. Under this stress condition, both Harmony and the unintegrated baseline scored raw iLISI $= 0.000$ across all six runs, whereas ComBat reached $0.009 \pm 0.005$ ($0.004$ at `t100`, $0.013$ at `t50`), scANVI reached $0.403 \pm 0.059$ (range $0.330\text{–}0.481$), and scVI reached $0.580 \pm 0.036$ (range $0.525\text{–}0.625$).

Four targeted diagnostics tested whether Harmony's zero iLISI reflected a composition-confounding metric artifact or genuine non-mixing (Table S7):

1. **Within-cell-type neighborhoods:** Recomputing iLISI on graphs built strictly _within_ each of the five cell types yielded $1.000$ (normalized $0.000$) for both unintegrated and Harmony embeddings across all five types—contrasting with within-cell-type medians of $0.641$ in bone marrow and $0.939$ in blood.
2. **Neighborhood scale:** Global normalized iLISI remained $0.000$ across $k = 30, 60, 90,$ and $150$, ruling out a scale-specific artifact.
3. **Global permutation null:** Shuffling batch labels unconditionally yielded an expected iLISI of $1.991$ (normalized $0.991$).
4. **Within-cell-type permutation null:** Shuffling batch labels _within_ each cell type—preserving exact composition imbalance—yielded an expected iLISI of $1.628$ (normalized $0.628$, SD $0.014$ over 20 permutations), far above the observed $1.000$ ($0.000$).

Thus, composition imbalance alone does not explain the zero iLISI under this neighborhood definition and implementation; the two datasets genuinely fail to mix even within shared cell-type annotations. We refrain from asserting a single biological cause, as we did not test whether identically annotated "proximal tubule" cells represent distinct biological states across studies.

Crucially, this failure collapsed leaderboard agreement: composite scores were scANVI $0.790 \pm 0.018$, ComBat $0.569 \pm <0.001$, unintegrated $0.534 \pm 0.003$, Harmony $0.521 \pm 0.011$, and scVI $0.431 \pm 0.033$, with tie-corrected Kendall's $W = 0.082$ (paired seed-bootstrap interval $[0.057, 0.106]$). Method variance remained $94.6\text{–}99.5\%$ ($98.2\%$ composite), proving that the collapse was structural rather than stochastic noise: **all five methods lay on the Pareto frontier**, **all 10 of 10 method pairs inverted**, and two global winner changes occurred ($w^{\ast} = 0.1126$, unintegrated $\to$ scANVI; $w^{\ast} = 0.8621$, scANVI $\to$ scVI). Moreover, the first-place margin ($0.2874$) was 5.2 times larger than the full-ranking margin ($0.0549$, Harmony vs. scVI at $w^{\ast} = 0.4549$; Table 4; Fig. 6c).

### 3.6. Pareto incompatibility tracks cross-metric rank concordance

Across the six cohorts, the count of invertible method pairs—directly computable from the $(B, G)$ score table—tracked cross-metric rank concordance inversely (Table 5; Fig. 6a).

**Table 5.** Pareto frontier cardinality, invertible-pair counts, and tie-corrected Kendall's $W$ across cohorts.

| Cohort                      | Pareto-optimal methods (of 5) | Invertible pairs (of 10) | Tie-corrected Kendall's $W$ | Paired seed interval |
| --------------------------- | ----------------------------: | -----------------------: | --------------------------: | -------------------- |
| Tonsil (val. B, D9)         |                             2 |                        3 |                     $0.328$ | $[0.304, 0.328]$     |
| Brain white matter (val. A) |                             1 |                        3 |                     $0.376$ | $[0.376, 0.376]$     |
| Bone marrow (primary)       |                             2 |                        4 |                     $0.360$ | $[0.312, 0.360]$     |
| Blood                       |                             3 |                        6 |                     $0.344$ | $[0.232, 0.344]$     |
| Bone marrow (donor batch)   |                             4 |                        9 |                     $0.144$ | $[0.104, 0.176]$     |
| Kidney (stress)             |                             5 |                       10 |                     $0.082$ | $[0.057, 0.106]$     |

This relationship is an **empirical association observed across six cohorts, not a mathematical theorem**: Kendall's $W$ reflects five-metric rank correlations, whereas invertible-pair count depends only on $(B, G)$. Nevertheless, the boundary regimes behave exactly as geometry predicts: when a single method dominates all others (brain), only 3 pairs can invert and the winner cannot be displaced; when all five methods sit on the frontier (kidney), every pair inverts and concordance collapses ($W = 0.082$). Counting invertible pairs directly from the score table therefore provides a zero-cost fragility indicator.

### 3.7. scANVI and the cell-type labels used for evaluation

Because scANVI uses `cell_type` labels during training and four of the five evaluation metrics (batch ASW, cLISI, cell-type ASW, and ARI) also require `cell_type` labels, **iLISI is the sole label-free metric** in our suite. Separating iLISI from the four label-using metrics across all five distinct-tissue cohorts reveals a consistent comparability asymmetry (Table 6; full six-cohort breakdown in Table S6).

**Table 6.** Label-use fairness audit of scANVI versus scVI across the five distinct-tissue cohorts (normalized iLISI is the sole label-free metric; label-using rank summarizes mean $z$-scores across batch ASW, cLISI, cell-type ASW, and ARI).

| Cohort                      | scANVI iLISI | scVI iLISI | scANVI rank (iLISI) | scANVI rank (label-using) | scANVI ahead of scVI on iLISI? |
| --------------------------- | -----------: | ---------: | ------------------: | ------------------------: | ------------------------------ |
| Bone marrow (primary)       |      $0.610$ |    $0.713$ |                   3 |                         1 | No                             |
| Blood                       |      $0.954$ |    $0.946$ |                   1 |                         2 | Yes                            |
| Kidney (stress)             |      $0.644$ |    $0.929$ |                   2 |                         1 | No                             |
| Brain white matter (val. A) |      $0.769$ |    $0.786$ |                   3 |                         2 | No                             |
| Tonsil (val. B, D9)         |      $0.801$ |    $0.832$ |                   3 |                         1 | No                             |

In four of the five distinct-tissue cohorts (bone marrow, kidney, brain, and tonsil—as well as donor-batch bone marrow, Table S6), scANVI trailed scVI on label-free iLISI yet ranked higher on label-using metrics, with large normalized margins over scVI on label-using biology metrics (e.g., bone marrow: $+0.886$ cLISI, $+0.943$ cell-type ASW, $+0.898$ ARI vs. $-0.103$ iLISI). Blood provides an informative exception where scANVI slightly led scVI on iLISI ($0.954$ vs. $0.946$).

**Scope of inference.** These comparisons quantify a _potential evaluation bias_ and comparability limitation rather than proving causal label leakage, because no label-masking, held-out-label, or controlled ablation experiment was executed. scANVI is therefore reported separately as a semi-supervised reference point rather than ranked on equal terms with unsupervised methods. Excluding scANVI yields the unsupervised leaderboards: bone marrow (Harmony $>$ scVI $>$ unintegrated $>$ ComBat), blood (Harmony $>$ unintegrated $>$ ComBat $>$ scVI), kidney (ComBat $>$ unintegrated $>$ Harmony $>$ scVI), brain (Harmony $>$ scVI $>$ unintegrated $>$ ComBat), and tonsil (Harmony $>$ ComBat $>$ scVI $>$ unintegrated).

### 3.8. Independent validation (brain) and supplementary validation (tonsil, D9)

Under the locked validation protocol (Supplementary File 2), we evaluated three pre-specified structural replication criteria (C1–C3) on the mechanically selected brain white-matter cohort (validation A, fully compliant: 17,648 cells, 20,110 genes, 9 donors, 10 cell types) and on the composition-balanced tonsil cohort (supplementary validation B, carrying protocol deviation D9: 16,000 cells, 19,517 genes $< 20{,}000$ threshold, 7 donors, 14 cell types). Both cohorts satisfied all three criteria (3/3 each; Table 7).

**Table 7.** Replication outcomes for independent validation A (brain white matter, protocol-compliant) and supplementary validation B (tonsil, protocol deviation D9).

| Pre-specified criterion                                   | Brain white matter (validation A, compliant)                                                        | Tonsil (supplementary validation B, deviation D9)                                                   |
| --------------------------------------------------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| **C1:** Method variance $\ge 50\%$                        | **Pass:** $85.5\text{–}99.1\%$ across metrics (composite $99.1\%$)                                  | **Pass:** $79.1\text{–}99.8\%$ across metrics (composite $98.3\%$)                                  |
| **C2:** Kendall's $W < 0.7$ (seed interval upper $< 0.7$) | **Pass:** $W = 0.376$, paired seed interval $[0.376, 0.376]$; metric interval $[0.328, 0.968]$      | **Pass:** $W = 0.328$, paired seed interval $[0.304, 0.328]$; metric interval $[0.232, 0.808]$      |
| **C3:** Harmony Pareto-dominates scVI                     | **Pass:** $B = 0.929$ vs. $0.844$; $G = 0.930$ vs. $0.328$                                          | **Pass:** $B = 0.737$ vs. $0.594$; $G = 0.277$ vs. $0.182$                                          |
| **Composite ranking ($w = 0.40$)**                        | Harmony ($0.930$) $>$ scANVI ($0.761$) $>$ scVI ($0.534$) $>$ Unint. ($0.513$) $>$ ComBat ($0.239$) | scANVI ($0.787$) $>$ Harmony ($0.461$) $>$ ComBat ($0.410$) $>$ scVI ($0.347$) $>$ Unint. ($0.180$) |
| **Margins (first-place / full-ranking)**                  | Undefined (Harmony fixed) / $0.0255$                                                                | $0.3585$ / $0.3585$                                                                                 |
| **Pareto set / invertible pairs**                         | $\{\text{Harmony}\}$ / $3/10$                                                                       | $\{\text{Harmony}, \text{scANVI}\}$ / $3/10$                                                        |

Structural properties replicated while the winning method did not: in brain white matter, Harmony was the sole Pareto-optimal method and remained first at every $w \in [0, 1]$ (undefined first-place margin despite a narrow $0.0255$ full-ranking margin between scVI and unintegrated at $w^{\ast} = 0.3745$), whereas in tonsil, scANVI won at $w = 0.40$ with coinciding first-place and full-ranking margins of $0.3585$ (Harmony vs. scANVI at $w^{\ast} = 0.7585$). In brain white matter, scANVI again trailed scVI on label-free iLISI (rank 3 vs. 2) while outranking scVI on label-using metrics (rank 2 vs. 4; Table 6). Because tonsil falls 483 genes below the self-imposed 20,000-gene inclusion rule (D9), brain white matter stands as the sole fully compliant independent validation and tonsil serves as corroborating supplementary evidence subject to that qualification.

### 3.9. Post hoc downstream audit (D10): unsupervised rank flips rarely alter rare-type recovery

Weight-driven leaderboard instability matters operationally only if switching the winning method alters biological conclusions. Evaluating four downstream readouts across recomputed embeddings (`t100`, seed 0) in bone marrow, blood, and tonsil cleanly separated unsupervised rank variability from label supervision (Table 8; full readouts in Table S8).

**Table 8.** Downstream consequence audit (post hoc deviation D10): spread across the four unsupervised methods versus the supervision gap (scANVI minus unsupervised mean) on held-out label-transfer macro $F_1$.

| Cohort                | Downstream readout    | Unsupervised spread (max $-$ min) | scANVI $-$ unsupervised mean | Gap / spread ratio |
| --------------------- | --------------------- | --------------------------------: | ---------------------------: | -----------------: |
| Bone marrow (primary) | Transfer macro $F_1$  |                           $0.035$ |                     $+0.247$ |        $7.1\times$ |
| Bone marrow (primary) | Rare-type macro $F_1$ |                           $0.012$ |                     $+0.175$ |       $14.2\times$ |
| Blood                 | Transfer macro $F_1$  |                           $0.013$ |                     $+0.219$ |       $16.5\times$ |
| Blood                 | Rare-type macro $F_1$ |                           $0.014$ |                     $+0.213$ |       $15.7\times$ |
| Tonsil (val. B, D9)   | Transfer macro $F_1$  |                           $0.016$ |                     $+0.208$ |       $12.9\times$ |
| Tonsil (val. B, D9)   | Rare-type macro $F_1$ |                           $0.052$ |                     $+0.194$ |        $3.8\times$ |

**Among the four unsupervised methods, switching the champion scarcely altered downstream conclusions.** In bone marrow, the four unsupervised methods spanned only $0.035$ in overall transfer macro $F_1$ and $0.012$ in rare-type macro $F_1$. For the rarest population (gamma-delta T cells, $1.25\%$ of cells), all four unsupervised methods failed to resolve the cluster (best Leiden cluster $F_1 = 0.108\text{–}0.126$; transfer accuracy $0.122\text{–}0.235$), leaving the biological conclusion invariant regardless of which unsupervised method ranked first. Identical behavior held in blood (gamma-delta T cells: cluster $F_1 = 0.167\text{–}0.209$; transfer accuracy $0.035\text{–}0.266$) and tonsil (T follicular regulatory cells: cluster $F_1 = 0.148\text{–}0.201$; transfer accuracy $0.359\text{–}0.544$).

**By contrast, large downstream shifts tracked label supervision.** scANVI recovered 3/3, 4/4, and 4/4 rare cell types ($F_1 \ge 0.5$) in bone marrow, blood, and tonsil respectively, versus 1/3, 0–1/4, and 0/4 for unsupervised methods, achieving transfer macro $F_1 = 0.970\text{–}0.980$ versus $0.709\text{–}0.778$. Across cohorts, the scANVI-versus-unsupervised gap exceeded the entire unsupervised spread by $7.1\text{–}16.5\times$ on overall transfer macro $F_1$ and $3.8\text{–}15.7\times$ on rare-type macro $F_1$ (Table 8). Thus, when the bone-marrow composite winner flips from scANVI to Harmony at $w^{\ast} = 0.7332$, gamma-delta T-cell transfer accuracy drops 7.5-fold ($0.918$ to $0.122$)—a genuine analytical shift driven by semi-supervised label training rather than unsupervised weight instability. Conversely, in blood, scVI ranked last in both the composite ($0.399$) and downstream metrics (mean silhouette $0.012$, 7/13 types recovered, 0/4 rare types), confirming that composite scores remain sensitive to pronounced failures among unsupervised methods even when overshadowed by supervision.

### 3.10. Task-driven audit: a maximally stable leaderboard can still miss the task optimum

A leaderboard is ultimately consulted to select a method for a specific research task. Evaluating three concrete downstream tasks (T1 rare-population identification, T2 transductive author-resolution cell annotation, and T3 within-donor MS lesion-state preservation) against the exact upper-envelope winner trajectory across all four cohorts with saved embeddings revealed a deeper failure mode than rank instability alone (Table 9; Fig. 7; full per-method task readouts in Table S9).

**Table 9.** Task-driven weight audit and exact task-optimum reachability across all nine cohort–task evaluations (exact upper envelope from `rankinversion.py`; full per-method readouts in Table S9).

| Cohort         | Task (readout)                                    | Champion at $w = 0.40$ (score) | Task-optimal method (score) | Exact reachable window in $[0, 1]$ | Unreachable gap |
| -------------- | ------------------------------------------------- | ------------------------------ | --------------------------- | :--------------------------------- | --------------: |
| Bone marrow    | T1: Rare recovery ($F_1$)                         | scANVI ($0.958$)               | scANVI ($0.958$)            | $[0.000, 0.733]$                   |         $0.000$ |
| Bone marrow    | T2: Author annotation (macro $F_1$, transductive) | scANVI ($0.911$)               | scANVI ($0.911$)            | $[0.000, 0.733]$                   |         $0.000$ |
| Blood          | T1: Rare recovery ($F_1$)                         | scANVI ($0.889$)               | scANVI ($0.889$)            | $[0.000, 0.400]$                   |         $0.000$ |
| Blood          | T2: Author annotation (macro $F_1$, transductive) | scANVI ($0.546$)               | **ComBat ($0.667$)**        | **Empty (unreachable)**            |     **$0.100$** |
| Tonsil (D9)    | T1: Rare recovery ($F_1$)                         | scANVI ($0.972$)               | scANVI ($0.972$)            | $[0.000, 0.758]$                   |         $0.000$ |
| Tonsil (D9)    | T2: Author annotation (macro $F_1$, transductive) | scANVI ($0.922$)               | scANVI ($0.922$)            | $[0.000, 0.758]$                   |         $0.000$ |
| Brain (val. A) | T1: Rare recovery ($F_1$)                         | Harmony ($0.605$)              | **scANVI ($0.965$)**        | **Empty (unreachable)**            |     **$0.360$** |
| Brain (val. A) | T2: Author annotation (macro $F_1$, transductive) | Harmony ($0.666$)              | **Unintegrated ($0.739$)**  | **Empty (unreachable)**            |     **$0.074$** |
| Brain (val. A) | T3: Within-donor MS lesion (accuracy)             | Harmony ($0.594$)              | Harmony ($0.594$)           | $[0.000, 1.000]$                   |         $0.000$ |

**T1 and T3 show bounded discrimination.** On T1 (rare-population identification), scANVI dominated across all four cohorts ($0.889\text{–}0.972$ vs. $0.216\text{–}0.611$ for unsupervised methods) because scANVI was trained on the ontology `cell_type` labels defining the rare populations; in brain, Harmony's total composite dominance nonetheless rendered scANVI unreachable (gap $0.360$). On T3 (within-donor MS lesion-state preservation across 17 donor $\times$ cell-type strata, 9,840 cells), we observed **no clear performance difference** among the five methods: within-donor accuracy spanned only $0.582\text{–}0.594$ (Harmony $0.594$, unintegrated $0.594$, ComBat $0.589$, scANVI $0.588$, scVI $0.582$; spread $0.012$). This reflects an absence of an observed difference rather than proof of method equivalence.

**T2 (author-resolution annotation) exposes why stability alone is insufficient.** When transferring fine-grained author labels that differ from scANVI's coarse ontology training labels, the composite leaderboard failed to reach the task-optimal method in **two of the four cohorts** (Fig. 7a–b):

1. **Blood:** Even though the composite champion flips at $w^{\ast} = 0.4003$ (scANVI $0.546$ $\to$ Harmony $0.567$, loss from $w = 0.40$ equal to $0.020$), **neither champion is optimal for T2**. The task-optimal method is **ComBat** ($0.667$), which is strictly Pareto-dominated in $(B, G)$ space and therefore has an **empty reachable window**—no weight $w \in [0, 1]$ can select it, leaving an **unreachable gap of $0.100$** relative to the best reachable champion (Harmony).
2. **Brain white matter (maximally stable leaderboard):** Brain exhibited the highest composite stability in the entire study—Harmony was the sole Pareto-optimal method, only 3 of 10 pairs could invert, and Harmony could not be displaced at any weight $w \in [0, 1]$. Yet on T2 author-resolution annotation, **Harmony ranked second-lowest** of all five methods ($0.666$, ahead only of scVI at $0.657$), whereas the **unintegrated baseline ranked highest** ($0.739$, followed by scANVI $0.721$ and ComBat $0.690$). The exact Pareto dominance that made the brain leaderboard maximally stable is what locked the composite onto a suboptimal method across the entire weight interval (empty reachable window, **unreachable gap $= 0.074$**).

**Stability and task-optimality are therefore distinct properties.** A maximally stable leaderboard can be systematically misaligned with a downstream research task. Auditing **task-optimum reachability** directly—by computing the exact upper-envelope winner trajectory alongside a task readout—immediately reveals whether a composite weighting can serve the task or whether practitioners should select methods directly on task-specific criteria.

---

## 4. Discussion

### 4.1. Principal findings and practical recommendations

Four principal findings organize this study. First, rank instability in single-cell integration benchmarks is structural rather than stochastic noise: method identity dominated variance ($66.5\text{–}99.8\%$), metric discordance was reproducible across all four non-stress tissues ($W = 0.328\text{–}0.376$), and invertible method pairs equaled Pareto-incomparable pairs exactly. Second, stability margins are strongly cohort-dependent and must be reported at two distinct levels: $w_{\text{pre}} = 0.40$ provided a $0.3332$ first-place margin in bone marrow but a $0.0003$ knife-edge margin in blood, while first-place and full-ranking margins diverged by 5.2-fold in kidney and 14.1-fold in donor-batch bone marrow (Fig. 6c). Third, mixing semi-supervised (scANVI) and unsupervised methods on label-using composite metrics conflates minor unsupervised rank fluctuations with a much larger supervision effect ($4\text{–}18\times$ the unsupervised spread on rare-type transfer). Fourth—and most importantly for benchmark users—**composite stability does not guarantee task-optimality**: in two of four cohorts (blood and brain), no weighting $w \in [0, 1]$ of the batch/biology composite could select the best method for transductive author-resolution annotation, and in brain the very Pareto dominance that rendered the leaderboard maximally stable guaranteed an unreachable gap of $0.074$ (Fig. 7).

For benchmark practice, reporting a single composite leaderboard hides proximity to inversion boundaries, pairwise fragility, and task reachability. Computing the Pareto set, invertible-pair count, pairwise $w^{\ast}$ thresholds, and both stability margins requires only arithmetic on the already-reported $(B, G)$ score table—adding zero integration runtime. Where a downstream task readout is available, checking its exact reachable window costs only the task readout itself and immediately flags when the composite cannot select the best method at any weight.

### 4.2. Relation to prior work

Our refutation of H3 (method variance dominating seed variance) and confirmation of H2 (reproducible cross-metric discordance) agree with recent perturbation audits of single-cell integration (Chen, 2026) and gene regulatory network benchmarking (Kendiukhov, 2026), as well as subpopulation metric evaluations (Luo et al., 2025). Our kidney stress-test findings complement Myradov et al. (2026) by demonstrating via within-cell-type permutation nulls that zero iLISI in severely skewed multi-platform cohorts can reflect genuine non-mixing rather than a purely compositional artifact, while ComBat's low bone-marrow iLISI aligns with evidence that linear empirical Bayes adjustment can be poorly calibrated for scRNA-seq counts (Antonsson and Melsted, 2025).

We explicitly credit the mathematical and conceptual foundations to the MCDA and benchmark-validity literatures. Our closed-form $w^{\ast}$ is the two-alternative, two-criterion special case of Mareschal's (1988) weight stability intervals, recently generalized with exact Pareto algorithms for the weighted sum model by O'Shea et al. (2026); the inability of dominated pairs to invert parallels formal infeasibility conditions for rank reversal (Yan and Mao, 2025). Separating first-place from full-ranking stability mirrors SMAA rank acceptability indices (Lahdelma et al., 1998) and top-$k$ versus global leaderboard perturbation analysis (Oyarhoseini et al., 2026).

Similarly, **task-optimum reachability is not claimed as a new mathematical concept in MCDA**. Asking whether any weight vector ranks a given alternative first is identically the question addressed by zero rank acceptability in SMAA (Tervonen and Figueira, 2007; Tervonen and Lahdelma, 2007), the necessary-versus-possible preference distinction in robust ordinal regression (Corrente et al., 2013), inverse weight-space characterization (Mazurek and Strzałka, 2022), and the classical property that positive linear weighted sums reach only supported (convex) Pareto-optimal solutions (Marler and Arora, 2010; Emmerich and Deutz, 2018). What distinguishes our setting is the _target_: whereas SMAA and robust ordinal regression query an alternative defined within the same aggregated criteria, our audit asks whether the optimal method for an _external_ downstream biological task is reachable anywhere in the weight space of a single-cell integration composite.

We likewise state the boundaries of our contribution relative to recent benchmark-validity work. A full 1,001-weight sweep on the scIB composite (17 methods, 14 metrics) has already been published by Chen (2026), and broader machine-learning literature has established that static benchmark leaderboards often lack predictive validity for downstream tasks (Gevers and Daelemans, 2026; Patel et al., 2026), shift under task selection (Dehghani et al., 2021), and depend on implicit aggregation choices (Rofin et al., 2023; Alzahrani et al., 2024; Huang, 2026; Gjorgjevikj et al., 2026). Our specific contribution is combining an exact upper-envelope stability audit with external task-optimum reachability in single-cell integration benchmarking. Within the title-and-abstract searches performed for this study (which did not exhaustively index Semantic Scholar, Google Scholar, full-text ACL Anthology/SSRN, or Chinese-language repositories), we did not locate an identical formulation for single-cell integration benchmarks; however, given these search bounds, **we make no claim of priority**.

### 4.3. Scope of the claims

All mathematical conclusions apply strictly to fixed two-dimensional criterion scores $(B, G)$, non-negative linear composite weights $w \in [0, 1]$, and the explicit tie rules in Section 2.6. Within this scope, we explicitly do **not** claim:

1. priority in showing that composite weights alter single-cell benchmark rankings (established across 1,001 weights on scIB by Chen, 2026);
2. invention of weight stability intervals (Mareschal, 1988; O'Shea et al., 2026) or reachability/acceptability concepts in MCDA (Lahdelma et al., 1998; Tervonen and Figueira, 2007; Corrente et al., 2013);
3. novelty of the crossing equation $w^{\ast} = \Delta G / (\Delta G - \Delta B)$ or priority over benchmark-validity literature (Gevers and Daelemans, 2026; Patel et al., 2026; Dehghani et al., 2021);
4. universal superiority of Harmony over scVI—Harmony strictly Pareto-dominated scVI in four well-mixed cohorts (bone marrow primary, blood, brain, and tonsil), but did _not_ dominate scVI in the unmixable kidney stress cohort or the donor-batch bone-marrow sensitivity cohort;
5. seed insensitivity of integration algorithms generally—three of our five methods are deterministic in this implementation, restricting seed-variance inference to scVI and scANVI;
6. that Pareto optimality guarantees first place at every weight—Pareto-optimal methods can still overtake one another, motivating explicit dual-margin reporting;
7. that geometric weight stability margins are statistical confidence intervals—margins quantify weight-space distance, not sampling probability; or
8. a universal mathematical law linking invertible-pair count to Kendall's $W$—we report an empirical association across six cohorts.

### 4.4. Limitations

1. **Gene-space heterogeneity.** The primary cohort uses a 458-gene targeted panel; whole-transcriptome replication in blood preserved structural properties but altered method rankings, demonstrating that gene space influences method ordering.
2. **Dataset provenance.** Bone marrow primary and blood each draw their two datasets from single published collections (cross-cohort rather than independent-study integration), whereas brain white matter and tonsil are single datasets with donor-level batches.
3. **Semi-supervised evaluation confounding.** scANVI was trained on the ontology `cell_type` labels used by four of the five evaluation metrics and by T1; no label-masking or held-out-label ablation was performed, so scANVI is reported as a semi-supervised reference alongside unsupervised leaderboards.
4. **Deterministic implementations and fixed clustering seed.** PCA, ComBat, and Harmony (default random state) have structurally zero seed variance, leaving H3 uninformative for those three methods; fixing Leiden `random_state = 0` makes ARI seed variance a lower bound on total clustering variability.
5. **Limited cohort sizes and embedding proxies.** Only two size tiers (50% and 100%) were tested (with blood showing $29.8\%$ tier variance for ARI), and primary metrics evaluate embedding geometry rather than differential expression or trajectory inference.
6. **Kidney cohort as a stress test.** Because the two kidney datasets failed to mix even within individual cell types, this cohort illustrates metric and leaderboard collapse rather than typical generalization.
7. **Validation protocol compliance (D8–D9).** Only brain white matter satisfied the original validation protocol in full (20,110 genes $> 20{,}000$), with moderate donor imbalance (mean $\mathrm{JSD} = 0.143$). Tonsil was added under D8 for improved balance (raw mean $\mathrm{JSD} = 0.032$, 7 donors) but contains 19,517 genes (deviation D9) and serves solely as supplementary validation.
8. **Post hoc scope (D6 and D10).** The weight-sweep, Pareto, CiLISI, downstream supervision split, and task-driven reachability audits were specified after initial results were observed and are designated exploratory; embedding recomputations cover four of six cohorts at a single seed (`t100`, seed 0), and rare-type findings are cohort- and method-specific.
9. **Task-audit design bounds (T2 and T3).** T2 is a transductive evaluation using a single stratified 50/50 split at a fixed seed and does not measure generalization to unseen donors (though observed inter-method gaps exceeded preliminary split-to-split variation, full repeated-split evaluation was not performed). T3 could only be evaluated in brain white matter where lesion state varied within MS donors; the absence of an observed method difference on T3 is specific to this cohort and state variable.

---

## 5. Conclusions

A single-cell batch-integration leaderboard is a linear multi-criteria aggregation whose weight stability is directly computable from its score table—but stability alone does not ensure that a leaderboard serves the analyst's downstream task. Across six public human cohorts, five tissues, and 180 pre-registered integrations, invertible method pairs equaled Pareto-incomparable pairs exactly, first-place and full-ranking stability margins diverged by up to 5.2-fold per tissue (14.1-fold under donor batches), and structural properties (method-dominated variance and reproducible cross-metric discordance across all cohorts, plus Harmony dominance over scVI across the four well-mixed multi-study and validation cohorts) replicated consistently whereas winning methods and inversion boundaries shifted sharply across tissues. Post hoc downstream and task-driven auditing (D10) sharpened the practical boundary: rank switches among unsupervised methods scarcely changed rare-population recovery, major rare-type gains tracked scANVI supervision rather than unsupervised ranking, within-donor disease-state preservation showed no clear performance difference across methods, and—crucially—for transductive author-resolution annotation, the composite leaderboard could not select the best method at _any_ weight in two of four cohorts, including the maximally stable brain leaderboard (unreachable gap $0.074$) and blood (unreachable gap $0.100$). None of this renders leaderboards useless; rather, reporting the Pareto set, invertible-pair count, dual stability margins, and task-optimum reachability makes both the precision and the operational scope of any benchmark immediately legible at negligible added cost.

---

## Figure Captions

**Fig. 1.** Task-aware study design and geometric framework for score-table stability. **(a)** Four-stage audit workflow spanning six human cohorts across five tissues (81,299 distinct cells; 180 pre-registered integrations across 5 methods $\times$ 3 seeds $\times$ 2 size tiers), composite aggregation, exact score-table stability diagnostics, and downstream task-optimum reachability (T1–T3). **(b)** Geometry in the batch ($B$) versus biology ($G$) score plane (primary bone-marrow coordinates): Pareto-optimal methods (circles with dark outlines) form the candidate set of linear-composite winners, whereas strictly dominated methods (squares in shaded region) are unreachable as composite champions at any $w \in [0, 1]$. **(c)** Linear composite trajectories $S(w) = w B + (1 - w) G$ showing the upper envelope and the distinction between the first-place stability margin ($|w^{\ast}_{\text{win}} - w_{\text{pre}}|$) and the full-ranking stability margin ($\min |w^{\ast}_{\text{pair}} - w_{\text{pre}}|$).

**Fig. 2.** Normalized five-metric performance profile in the primary bone-marrow cohort. Bars show means and error bars show standard deviations across six runs per method (3 seeds $\times$ 2 cohort-size tiers) after cohort-wide min–max normalization to $[0, 1]$. Dashed divider separates batch-removal metrics (weight $0.4$) from biological-conservation metrics (weight $0.6$). Companion profiles for blood, kidney, brain, and tonsil are provided in the repository (`figures_*/fig2_metric_profile.*`).

**Fig. 3.** Composite score distributions at the pre-registered weighting ($w = 0.40$) across individual runs in the primary bone-marrow cohort. Points denote individual runs distinguished by cohort-size tier (circles: 50% tier; diamonds: 100% tier); horizontal black lines mark method means across all six runs.

**Fig. 4.** Variance decomposition and cross-metric rank concordance in the primary bone-marrow cohort. **(a)** Orthogonal sum-of-squares shares attributable to method identity, cohort-size tier, random seed, and residual interaction/noise across all five metrics and the composite score. **(b)** Method rank matrix across individual metrics ($1 =$ best, $5 =$ worst), illustrating pronounced discordance between batch-mixing and biological-conservation rankings (tie-corrected Kendall's $W = 0.360$; paired seed-bootstrap interval $0.312\text{–}0.360$).

**Fig. 5.** Continuous composite-score weight sweep and Pareto frontier in the primary bone-marrow cohort. **(a)** Linear composite trajectories $S(w) = w B + (1 - w) G$ across $w \in [0, 1]$, showing the pre-registered weight ($w_{\text{pre}} = 0.40$, red dashed line) and exact global winner inversion ($w^{\ast} = 0.733$, scANVI $\to$ Harmony, dotted line). **(b)** Method coordinates in the $(B, G)$ plane with the Pareto frontier connecting Harmony and scANVI (dashed line) and strict dominance of scVI by Harmony.

**Fig. 6.** Cross-cohort synthesis of rank instability, composite scores, and dual stability margins. **(a)** Empirical relationship between invertible method pairs (of 10) and tie-corrected Kendall's $W$ across the five distinct-tissue cohorts (solid circles; dashed line illustrative) and the bone-marrow donor-batch sensitivity cohort (hollow diamond). **(b)** Cohort-specific composite scores at $w = 0.40$ across the five distinct tissues, demonstrating that winning methods shift across cohorts (`Tonsil*` carries protocol deviation D9). **(c)** First-place versus full-ranking weight stability margins relative to $w_{\text{pre}} = 0.40$ across all six cohorts, illustrating divergence up to 5.2-fold in kidney and 14.1-fold in donor-batch bone marrow, an unassailable Harmony winner in brain white matter, and the knife-edge $0.0003$ margin in blood.

**Fig. 7.** Task-driven weight audit and exact task-optimum reachability (post hoc deviation D10). **(a)** Transductive cell annotation macro $F_1$ at author label resolution (T2) across all five methods in bone marrow, tonsil (`Tonsil*`, D9), blood, and brain white matter. Inverted black triangles mark the composite champion at $w = 0.40$; red stars mark unreachable task-optimal methods in blood (ComBat, unreachable gap $0.100$) and brain white matter (unintegrated, unreachable gap $0.074$, whereas composite champion Harmony is second-lowest). **(b)** Exact reachable weight windows in $w \in [0, 1]$ from the analytical upper envelope across all nine cohort–task evaluations (T1–T3). Blue bars indicate contiguous weight intervals selecting the task-optimal method; hatched red bars denote empty reachable windows with corresponding unreachable gaps.

---

## CRediT authorship contribution statement

**Shuaichao An:** Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Writing – original draft, Writing – review & editing, Visualization.

## Declaration of competing interest

The author declares that he has no known competing financial interests or personal relationships that could have appeared to influence the work reported in this paper.

## Funding

This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

## Acknowledgements

The author thanks the contributors and maintainers of the CZ CELLxGENE Discover platform and the authors of the publicly available single-cell datasets re-analyzed in this study.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work, the author used OpenAI Codex, DeepSeek Harness, and Google Antigravity in order to assist with code implementation, consistency verification, English language polishing, and manuscript formatting. After using these tools/services, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.

## Data and code availability

All analysis scripts, unit tests (`tests/test_rank_inversion.py`), pre-registration and deviation logs (`PREREGISTRATION.md`, `VALIDATION_PROTOCOL.md`), code and reference audit reports (`CODE_AUDIT.md`, `REFERENCES_AUDIT.md`), figures, and result tables (including `downstream/` and `task_audit/`) are archived at https://github.com/Yenefa/integration-rank-stability (repository currently private during preparation; to be made public or accompanied by a reviewer archive/Zenodo DOI upon submission). Raw H5AD expression matrices are publicly available from CZ CELLxGENE Discover (census mirror `2025-11-17`, prefix `https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads/<dataset_id>.h5ad`); all eight dataset identifiers and SHA-256 checksums are listed in Supplementary Table S10 and `REPRODUCIBILITY.md`.

## Appendix A. Supplementary data

Supplementary data associated with this article are provided in `SUPPLEMENTARY.md` (Tables S1–S10, covering per-cohort run counts, composite scores, dual stability margins, four-way Kendall's $W$ uncertainty decomposition, Pareto sets, scANVI label-use fairness, kidney CiLISI diagnostics, D10 downstream supervision split, D10 task-driven readouts and reachability, and dataset checksums) and accompanying protocol/audit files:

- **Supplementary File 1 (`PREREGISTRATION.md`):** Locked pre-registration protocol and full deviation log (D1–D6, D4b, and post hoc D10; D7–D9 logged in Supplementary File 2).
- **Supplementary File 2 (`VALIDATION_PROTOCOL.md` and `VALIDATION_REPORT.md`):** Locked independent validation selection protocol (commit `cf0f3d1`), exact JSD calculation specification, pre-/post-QC composition tables, D7–D9 records, and automated verdict output (`10_validation_verdict.py`).
- **Supplementary File 3 (`CODE_AUDIT.md`):** Thirteen-item code and statistical audit log documenting confirmed defects resolved prior to submission and implementation constraints affecting interpretation.

---

## References

Aires, R.F.F., Ferreira, L., 2018. The rank reversal problem in multi-criteria decision making: a literature review. _Pesquisa Operacional_ 38(2), 331–362. https://doi.org/10.1590/0101-7438.2018.038.02.0331

Alzahrani, N.A., Alyahya, H.A., Alnumay, Y., Alrashed, S., Alsubaie, S., Almushayqih, Y., et al., 2024. When benchmarks are targets: revealing the sensitivity of large language model leaderboards. In: _Proceedings of the 62nd Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)_, pp. 13787–13805. https://doi.org/10.18653/v1/2024.acl-long.744

Antonsson, S.E., Melsted, P., 2025. Batch correction methods used in single-cell RNA sequencing analyses are often poorly calibrated. _Genome Research_ 35(8), 1832–1841. https://doi.org/10.1101/gr.279886.124

Belton, V., Gear, T., 1983. On a short-coming of Saaty's method of analytic hierarchies. _Omega_ 11(3), 228–230. https://doi.org/10.1016/0305-0483(83)90047-6

Billaut, J.-C., Bouyssou, D., Vincke, P., 2009. Should you believe in the Shanghai ranking? An MCDM view. _Scientometrics_ 84(1), 237–263. https://doi.org/10.1007/s11192-009-0115-x

Büttner, M., Miao, Z., Wolf, F.A., Teichmann, S.A., Theis, F.J., 2019. A test metric for assessing single-cell RNA-seq batch correction. _Nature Methods_ 16(1), 43–49. https://doi.org/10.1038/s41592-018-0254-1

Chen, L., 2026. How much does a benchmark weight move a leaderboard? An empirical analysis of single-cell integration rankings. _Research Square_ (preprint). https://doi.org/10.21203/rs.3.rs-10462090/v1

Corrente, S., Greco, S., Kadziński, M., Słowiński, R., 2013. Robust ordinal regression in preference learning and ranking. _Machine Learning_ 93(2–3), 381–422. https://doi.org/10.1007/s10994-013-5365-4

CZI Cell Science Program, Abdulla, S., Aevermann, B., Assis, P., Badajoz, S., Bell, S.M., et al., 2025. CZ CELLxGENE Discover: a single-cell data platform for scalable exploration, analysis and modeling of aggregated data. _Nucleic Acids Research_ 53(D1), D886–D900. https://doi.org/10.1093/nar/gkae1142

Dehghani, M., Tay, Y., Gritsenko, A.A., Zhao, Z., Houlsby, N., Díaz, F., et al., 2021. The benchmark lottery. _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2107.07002

Emmerich, M.T.M., Deutz, A.H., 2018. A tutorial on multiobjective optimization: fundamentals and evolutionary methods. _Natural Computing_ 17(3), 585–609. https://doi.org/10.1007/s11047-018-9685-y

Gevers, I., Daelemans, W.M.P., 2026. Benchmarking the benchmarks: testing the predictive validity of commonsense benchmarks. _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2608.03340

Gjorgjevikj, A., Koroušić Seljak, B., Eftimov, T., 2026. On the robustness of multilingual text embedding rankings across learning tasks, languages, and benchmark datasets. _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2605.31142

Huang, W.-J., 2026. What does an LLM-agent leaderboard rank actually compare? _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2609.07785

Jain, A., 2026. Beyond accuracy: benchmarking the reproducibility and robustness of single-cell embeddings. _Research Square_ (preprint). https://doi.org/10.21203/rs.3.rs-11109782/v1

Johnson, W.E., Li, C., Rabinovic, A., 2007. Adjusting batch effects in microarray expression data using empirical Bayes methods. _Biostatistics_ 8(1), 118–127. https://doi.org/10.1093/biostatistics/kxj037

Kassab, M., Maniero, L.H.S., da Veiga Beltrame, E., 2026. A hyperparameter benchmark of VAE-based methods for scRNA-seq batch integration. _bioRxiv_ (preprint). https://doi.org/10.64898/2026.02.10.705093

Kendiukhov, I., 2026. Quantifying ranking instability across evaluation protocol axes in gene regulatory network benchmarking. _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2603.03493

Korsunsky, I., Millard, N., Fan, J., Slowikowski, K., Zhang, F., Wei, K., et al., 2019. Fast, sensitive and accurate integration of single-cell data with Harmony. _Nature Methods_ 16(12), 1289–1296. https://doi.org/10.1038/s41592-019-0619-0

Lahdelma, R., Hokkanen, J., Salminen, P., 1998. SMAA—Stochastic multiobjective acceptability analysis. _European Journal of Operational Research_ 106(1), 137–143. https://doi.org/10.1016/S0377-2217(97)00163-X

Lopez, R., Regier, J., Cole, M.B., Jordan, M.I., Yosef, N., 2018. Deep generative modeling for single-cell transcriptomics. _Nature Methods_ 15(12), 1053–1058. https://doi.org/10.1038/s41592-018-0229-2

Luecken, M.D., Büttner, M., Chaichoompu, K., Danese, A., Interlandi, M., Mueller, M.F., et al., 2022. Benchmarking atlas-level data integration in single-cell genomics. _Nature Methods_ 19(1), 41–50. https://doi.org/10.1038/s41592-021-01336-8

Luo, S., Germain, P.-L., von Meyenn, F., Robinson, M.D., 2025. On metrics for subpopulation detection in single-cell and spatial omics data. _Nucleic Acids Research_ 53(18), gkaf921. https://doi.org/10.1093/nar/gkaf921

Lütge, A., Zyprych-Walczak, J., Brykczynska Kunzmann, U., Crowell, H.L., Calini, D., Malhotra, D., et al., 2021. CellMixS: quantifying and visualizing batch effects in single-cell RNA-seq data. _Life Science Alliance_ 4(6), e202001004. https://doi.org/10.26508/lsa.202001004

Maan, H., Zhang, L., Yu, C., Geuenich, M.J., Campbell, K.R., Wang, B., 2024. Characterizing the impacts of dataset imbalance on single-cell data integration. _Nature Biotechnology_ 42(12), 1899–1908. https://doi.org/10.1038/s41587-023-02097-9

Mareschal, B., 1988. Weight stability intervals in multicriteria decision aid. _European Journal of Operational Research_ 33(1), 54–64. https://doi.org/10.1016/0377-2217(88)90254-8

Marler, R.T., Arora, J.S., 2010. The weighted sum method for multi-objective optimization: new insights. _Structural and Multidisciplinary Optimization_ 41(6), 853–862. https://doi.org/10.1007/s00158-009-0460-7

Mazurek, J., Strzałka, D., 2022. On the Monte Carlo weights in multiple criteria decision analysis. _PLoS ONE_ 17(10), e0268950. https://doi.org/10.1371/journal.pone.0268950

Myradov, M., Houdjedj, A., Taştan, Ö., Kazan, H., 2026. A systematic evaluation of single-cell batch integration metrics and sBEE, a new metric. _bioRxiv_ (preprint). https://doi.org/10.64898/2026.04.22.720135

O'Shea, R., Deeney, P., Triantaphyllou, E., Díaz-Balteiro, L., Tarim, Ş.A., 2026. Weight stability intervals for multi-criteria decision analysis using the weighted sum model. _Expert Systems with Applications_ 296, 128460. https://doi.org/10.1016/j.eswa.2025.128460

Oyarhoseini, H., Lin, J., Karimi, A.-H., 2026. A unified perturbation framework for analyzing leaderboard stability and manipulation. _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2605.15761

Park, Y., Hauschild, A.-C., 2024. The effect of data transformation on low-dimensional integration of single-cell RNA-seq. _BMC Bioinformatics_ 25(1), 171. https://doi.org/10.1186/s12859-024-05788-5

Patel, D., El Maghraoui, K., Lin, S., Li, Y., Feng, T., Tsai, C.-Y., et al., 2026. Beyond static leaderboards: predictive validity for the evaluation of LLM agents. _arXiv_ (preprint). https://doi.org/10.48550/arXiv.2606.19704

Rautenstrauch, P., Ohler, U., 2026. Shortcomings of silhouette in single-cell integration benchmarking. _Nature Biotechnology_ 44(6), 954–958. https://doi.org/10.1038/s41587-025-02743-4

Rofin, M., Mikhailov, V., Florinsky, M., Kravchenko, A., Shavrina, T., Tutubalina, E., et al., 2023. Vote'n'Rank: revision of benchmarking with social choice theory. In: _Proceedings of the 17th Conference of the European Chapter of the Association for Computational Linguistics_, pp. 670–686. https://doi.org/10.18653/v1/2023.eacl-main.48

Saaty, T.L., Vargas, L.G., 1984. The legitimacy of rank reversal. _Omega_ 12(5), 513–516. https://doi.org/10.1016/0305-0483(84)90052-5

Saisana, M., Saltelli, A., Tarantola, S., 2005. Uncertainty and sensitivity analysis techniques as tools for the quality assessment of composite indicators. _Journal of the Royal Statistical Society Series A_ 168(2), 307–323. https://doi.org/10.1111/j.1467-985X.2005.00350.x

Tervonen, T., Figueira, J.R., 2007. A survey on stochastic multicriteria acceptability analysis methods. _Journal of Multi-Criteria Decision Analysis_ 15(1–2), 1–14. https://doi.org/10.1002/mcda.407

Tervonen, T., Lahdelma, R., 2007. Implementing stochastic multicriteria acceptability analysis. _European Journal of Operational Research_ 178(2), 500–513. https://doi.org/10.1016/j.ejor.2005.12.037

Tran, H.T.N., Ang, K.S., Chevrier, M., Zhang, X., Lee, N.Y.S., Goh, M., Chen, J., 2020. A benchmark of batch-effect correction methods for single-cell RNA sequencing data. _Genome Biology_ 21(1), 12. https://doi.org/10.1186/s13059-019-1850-9

Xu, C., Lopez, R., Mehlman, E., Regier, J., Jordan, M.I., Yosef, N., 2021. Probabilistic harmonization and annotation of single-cell transcriptomics data with deep generative models. _Molecular Systems Biology_ 17(1), e9620. https://doi.org/10.15252/msb.20209620

Yan, J., Mao, C., 2025. An infeasibility condition for rank reversal in the analytic hierarchy process. _Axioms_ 14(12), 860. https://doi.org/10.3390/axioms14120860

Yi, C., Cheng, J., Chen, J., Liu, W., Liu, J., Li, Y., 2025. Benchmarking deep learning methods for biologically conserved single-cell integration. _Genome Biology_ 26(1), 398. https://doi.org/10.1186/s13059-025-03869-z

Zagaria, N., Tini, G., Bonetti, E., Mazzarella, L., 2026. Seed variation impacts clustering stability in single-cell RNA-seq and can be mitigated by StAbility-BasEd-Reassignment (SABER). _bioRxiv_ (preprint). https://doi.org/10.64898/2026.06.16.732539
