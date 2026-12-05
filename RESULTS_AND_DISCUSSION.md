## Results

### Cohort and run completion

All 30 pre-registered runs completed (5 methods × 3 seeds × 2 cohort-size tiers). The cross-cohort dataset comprised 15,671 cells after quality control (16,000 sampled), 458 genes shared between the two cohorts, 21 donors and 18 cell types. Tiers contained 7,835 (50%) and 15,671 (100%) cells.

### H1 — batch mixing: refuted

Harmony achieved the highest batch mixing, not the deep generative models (mean over 6 runs each):

| Method | iLISI | batch ASW |
|---|---|---|
| Harmony | 0.480 ± 0.045 | 0.953 |
| scVI | 0.380 ± 0.058 | 0.934 |
| scANVI | 0.330 ± 0.052 | 0.926 |
| Unintegrated | 0.124 ± 0.019 | 0.913 |
| ComBat | 0.036 ± 0.005 | 0.855 |

**H1 is refuted**: scVI and scANVI did not outperform Harmony on either batch-mixing metric. ComBat scored below the unintegrated baseline on iLISI (0.036 vs 0.124), i.e. on this cohort it made batch mixing worse rather than better.

### H2 — ranking sensitivity to metric composition: supported

Kendall's W of method rankings across the five metrics was **0.360 (95% CI 0.264–0.840)**, well below the pre-registered 0.7 threshold. **H2 is supported.** Ranking by different single metrics produced different orderings in **15 of 50 method-pair × metric comparisons (30.0%)** relative to an iLISI baseline. The discordance is structural rather than noise: scANVI ranks first on cLISI (0.998), cell-type ASW (0.598) and ARI (0.785) while ranking third on iLISI; Harmony ranks first on iLISI and batch ASW but only third on ARI (0.560).

### H3 — variance attributable to method: refuted

Variance decomposition gave the method factor 95.0–99.8% of the variance in every metric and in the composite score, while seed contributed ≤ 0.1% and cohort-size tier ≤ 3.5%. **H3 is refuted**: the leaderboard is dominated by genuine between-method differences, not by evaluation noise.

This does not mean stochasticity is irrelevant in practice. Within the stochastic methods, the seed spread of iLISI was 0.037–0.060 for scVI (roughly 10–15% of the method mean) and 0.019–0.021 for scANVI. The spread is small relative to between-method gaps, but it is not zero, and for a single run it can move a method past a neighbour.

### Composite score and robustness to the silhouette critique

| Method | Composite (pre-registered) | Composite without silhouette metrics (exploratory) |
|---|---|---|
| scANVI | 0.844 ± 0.026 | 0.819 |
| Harmony | 0.482 ± 0.008 | 0.514 |
| scVI | 0.335 ± 0.017 | 0.325 |
| Unintegrated | 0.242 ± 0.007 | 0.188 |
| ComBat | 0.065 ± 0.006 | 0.092 |

Removing both silhouette metrics — motivated by the documented assumption violations (Rautenstrauch & Ohler 2026) — left the ordering unchanged, so the composite conclusion does not depend on those metrics.

### The leaderboard depends on what is called a batch

A sensitivity analysis on a single cohort with donor as the batch axis (15 donors, 7,679 cells, same 30-run design) produced a different leaderboard: scANVI 0.670, ComBat 0.354, unintegrated 0.323, scVI 0.311, Harmony 0.307, with Kendall's W = 0.144 (95% CI 0.040–0.808). Harmony moves from first place on batch mixing in the cross-cohort setting to last on the composite in the donor-batch setting, and ComBat moves from last to second. Because this comparison changes two things at once (batch axis and cohort composition), it is reported as a sensitivity observation rather than as a controlled result.

---

## Discussion

### What the results do and do not establish

The central finding is a separation of two claims that are usually conflated. **Method identity dominates the variation in integration metrics** — seed and cohort size together account for at most 3.5% of variance — so a leaderboard computed from a single run with a single seed is not merely a lucky draw. But **which method wins depends on which metric is consulted**, and the concordance between metrics is low (W = 0.360). A single composite score therefore conceals a genuine trade-off rather than resolving it.

Concretely: Harmony is the strongest batch mixer on this cohort and a middling biology preserver; scANVI is by far the strongest biology preserver and a weaker batch mixer. Neither dominates. Reporting only a composite would have ranked scANVI first by a wide margin (0.844 vs 0.482) and hidden the fact that it achieves this mainly through metrics that reward label consistency — and scANVI is the one method in the comparison that was trained with access to the cell-type labels used for evaluation. Its biological-conservation advantage is therefore partly definitional, and should not be read as evidence of superior unsupervised integration.

### Why this matters for practice

The practical implication is not "stop using benchmarks" but "state which axis you optimised". Our results suggest three concrete habits: report batch-removal and biological-conservation metrics separately rather than only a composite; report the seed spread for stochastic methods; and state explicitly what the batch key was, since changing it from study cohort to donor moved Harmony from first to last on the composite.

### Relation to prior work

Our H3 result is consistent with the direction of Chen (2026), who found that the leaderboard is highly sensitive to metric weighting but that method identity remains the dominant source of variation. Our H2 result extends the same line by showing that discordance exists even without changing weights, simply by consulting different metrics. The seed-spread values we report are of the same order as the representation-stability values reported by Jain (2026), translated here into metric space. Our ComBat result — worse batch mixing than no integration at all — is consistent with the artefact findings of Antonsson & Melsted (2025), who reported that correction procedures can introduce detectable artefacts, although they found ComBat stable on their test suite, which differs from ours in platform and gene space.

### Limitations

1. **Gene space.** The cohorts are BD Rhapsody targeted panels sharing only 458 genes. Integration behaves differently on whole-transcriptome data, and our conclusions should not be extrapolated to 10x whole-transcriptome cohorts without replication.
2. **Two cohorts, one publication collection.** The cross-cohort contrast is between a leukemic and a healthy bone-marrow cohort from the same publication. This is a real cohort difference but not an independent-study replication.
3. **Supervised advantage.** scANVI used the evaluation labels during training; its biological-conservation metrics are inflated by construction and are not comparable to the unsupervised methods on those metrics.
4. **Proxy metrics.** iLISI, cLISI, ASW and ARI measure properties of an embedding, not the validity of downstream biology. A method that scores well may still distort differential expression or trajectory inference; this was not tested here.
5. **Metric assumptions.** Two of the five metrics are silhouette-based and have documented assumption violations; we therefore repeated the composite without them, and the ordering was unchanged.
6. **Cohort size range.** Only two tiers were tested (7,835 and 15,671 cells); larger cohorts may behave differently.
