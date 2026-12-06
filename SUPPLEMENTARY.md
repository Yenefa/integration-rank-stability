# Supplementary Material

Generated from result files by scripts/make_supplementary.py; no value is transcribed by hand.

## S1. Cohort run counts

| Cohort | Runs | Cells (t100) | Methods | Result dir |
|---|---|---|---|---|
| Bone marrow (primary) | 30 | 15671 | 5 | `results` |
| Bone marrow (donor batch) | 30 | 7679 | 5 | `results_singlecohort` |
| Blood (whole transcriptome) | 30 | 16000 | 5 | `results_blood` |
| Kidney (stress) | 30 | 15980 | 5 | `results_kidney` |
| Brain (validation A) | 30 | 17648 | 5 | `results_brain` |
| Tonsil (validation B) | 30 | 16000 | 5 | `results_tonsil` |

## S2. Composite score by method and cohort (mean over runs)

| method | Blood (whole transcriptome) | Bone marrow (donor batch) | Bone marrow (primary) | Brain (validation A) | Kidney (stress) | Tonsil (validation B) |
|---|---|---|---|---|---|---|
| combat | 0.4978 | 0.3541 | 0.0654 | 0.2387 | 0.5694 | 0.4103 |
| harmony | 0.7413 | 0.3066 | 0.4821 | 0.9295 | 0.5206 | 0.4610 |
| scanvi | 0.7415 | 0.6705 | 0.8437 | 0.7607 | 0.7897 | 0.7871 |
| scvi | 0.3993 | 0.3115 | 0.3348 | 0.5342 | 0.4310 | 0.3469 |
| unintegrated | 0.6636 | 0.3235 | 0.2418 | 0.5130 | 0.5337 | 0.1802 |

## S3. Stability margins at the pre-registered weight w = 0.4

| Cohort | Winner set | First-place margin | Full-ranking margin | Nearest inverting pair | Invertible pairs |
|---|---|---|---|---|---|
| Bone marrow (primary) | scanvi | 0.333217 | 0.203823 | scvi vs unintegrated @ 0.196177 | 4/10 |
| Bone marrow (donor batch) | scanvi | 0.264382 | 0.018725 | harmony vs scvi @ 0.381275 | 9/10 |
| Blood (whole transcriptome) | scanvi | 0.000284 | 0.000284 | harmony vs scanvi @ 0.400284 | 6/10 |
| Kidney (stress) | scanvi | 0.287435 | 0.054937 | harmony vs scvi @ 0.454937 | 10/10 |
| Brain (validation A) | harmony | none (winner fixed at every w) | 0.025484 | scvi vs unintegrated @ 0.374516 | 3/10 |
| Tonsil (validation B) | scanvi | 0.358490 | 0.358490 | harmony vs scanvi @ 0.758490 | 3/10 |

## S4. Kendall W and the four uncertainty sources

| Cohort | W (tie-corrected) | Metric-selection interval | Seed bootstrap (paired) | W by tier | Population CI |
|---|---|---|---|---|---|
| Bone marrow (primary) | 0.3600 | [0.264, 0.840] | [0.312, 0.360] | t100=0.440, t50=0.360 | not estimable |
| Bone marrow (donor batch) | 0.1440 | [0.040, 0.808] | [0.104, 0.176] | t100=0.136, t50=0.104 | not estimable |
| Blood (whole transcriptome) | 0.3440 | [0.152, 0.968] | [0.232, 0.344] | t100=0.288, t50=0.328 | not estimable |
| Kidney (stress) | 0.0816 | [0.052, 0.762] | [0.057, 0.106] | t100=0.116, t50=0.082 | not estimable |
| Brain (validation A) | 0.3760 | [0.328, 0.968] | [0.376, 0.376] | t100=0.329, t50=0.424 | not estimable |
| Tonsil (validation B) | 0.3280 | [0.232, 0.808] | [0.304, 0.328] | t100=0.416, t50=0.304 | not estimable |

## S5. Pareto sets

| Cohort | Pareto-optimal | Dominated |
|---|---|---|
| Bone marrow (primary) | harmony, scanvi | combat, scvi, unintegrated |
| Bone marrow (donor batch) | combat, scanvi, scvi, unintegrated | harmony |
| Blood (whole transcriptome) | harmony, scanvi, unintegrated | combat, scvi |
| Kidney (stress) | combat, harmony, scanvi, scvi, unintegrated | - |
| Brain (validation A) | harmony | combat, scanvi, scvi, unintegrated |
| Tonsil (validation B) | harmony, scanvi | combat, scvi, unintegrated |

## S6. scANVI label-use fairness

Classification: label-free = iLISI; label-using batch = batch ASW; label-using biology = cLISI, cell-type ASW, ARI.

| Cohort | scANVI iLISI | scVI iLISI | scANVI rank on iLISI | Ranking incl. scANVI | Ranking excl. scANVI |
|---|---|---|---|---|---|
| Bone marrow (primary) | 0.6096 | 0.7127 | 3 | scanvi=0.8437, harmony=0.4821, scvi=0.3348, unintegrated=0.2418, combat=0.0654 | harmony=0.4821, scvi=0.3348, unintegrated=0.2418, combat=0.0654 |
| Bone marrow (donor batch) | 0.5709 | 0.8708 | 3 | scanvi=0.6705, combat=0.3541, unintegrated=0.3235, scvi=0.3115, harmony=0.3066 | combat=0.3541, unintegrated=0.3235, scvi=0.3115, harmony=0.3066 |
| Blood (whole transcriptome) | 0.9537 | 0.9455 | 1 | scanvi=0.7415, harmony=0.7413, unintegrated=0.6636, combat=0.4978, scvi=0.3993 | harmony=0.7413, unintegrated=0.6636, combat=0.4978, scvi=0.3993 |
| Kidney (stress) | 0.6443 | 0.9287 | 2 | scanvi=0.7897, combat=0.5694, unintegrated=0.5337, harmony=0.5206, scvi=0.431 | combat=0.5694, unintegrated=0.5337, harmony=0.5206, scvi=0.431 |
| Brain (validation A) | 0.7685 | 0.7863 | 3 | harmony=0.9295, scanvi=0.7607, scvi=0.5342, unintegrated=0.513, combat=0.2387 | harmony=0.9295, scvi=0.5342, unintegrated=0.513, combat=0.2387 |
| Tonsil (validation B) | 0.8012 | 0.8316 | 3 | scanvi=0.7871, harmony=0.461, combat=0.4103, scvi=0.3469, unintegrated=0.1802 | harmony=0.461, combat=0.4103, scvi=0.3469, unintegrated=0.1802 |

## S7. Cell-type-stratified iLISI diagnostic (kidney cohort)

Global neighbourhood-size sensitivity (normalised iLISI):

| method | 30 | 60 | 90 | 150 |
|---|---|---|---|---|
| harmony | 0.0000 | 0.0000 | 0.0000 | 0.0000 |
| unintegrated | 0.0000 | 0.0000 | 0.0000 | 0.0000 |

Observed versus permutation nulls (k = 90):

| method | scope | iLISI | iLISI_norm | sd |
|---|---|---|---|---|
| unintegrated | null_global_permutation | 1.9912 | 0.9912 | 0.0000 |
| unintegrated | null_within_cell_type_permutation | 1.6283 | 0.6283 | 0.0141 |
| unintegrated | observed_global | 1.0000 | 0.0000 |  |
| harmony | null_global_permutation | 1.9912 | 0.9912 | 0.0000 |
| harmony | null_within_cell_type_permutation | 1.6283 | 0.6283 | 0.0141 |
| harmony | observed_global | 1.0000 | 0.0000 |  |

## S8. Referenced files

- Pre-registration and deviation log: PREREGISTRATION.md (D1-D8)
- Independent validation protocol: VALIDATION_PROTOCOL.md
- Code audit: CODE_AUDIT.md
- Reproducibility guide: REPRODUCIBILITY.md
- Reference verification: REFERENCES_AUDIT.md
- Unit tests: tests/test_rank_inversion.py (11 tests)