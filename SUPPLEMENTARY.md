# Supplementary Material

**Manuscript:** _Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks_  
**Author:** Shuaichao An (ORCID: 0009-0002-0918-5761)  
**Affiliation:** School of Big Data and Artificial Intelligence, Zhengzhou University of Science and Technology, Zhengzhou, Henan, China  
**Target journal:** _Computational Biology and Chemistry_ (Elsevier)

All numerical values in Tables S1–S10 are derived directly from the committed cohort result files (`figures*/`, `downstream/downstream_supervision_split.csv`, `task_audit/task_readouts.csv`, `task_audit/task_weight_audit.csv`, `task_audit/task_T3_within_donor.csv`, and `VALIDATION_REPORT.md`); no value was altered post hoc.

---

## Table S1. Cohort run counts and analyzed cell totals

| Cohort                            |    Runs | Cells (`t100`, after QC) | Methods | Role                            | Result directory        |
| --------------------------------- | ------: | -----------------------: | ------: | ------------------------------- | ----------------------- |
| Bone marrow (primary)             |      30 |                   15,671 |       5 | Primary                         | `figures/`              |
| Bone marrow (donor batch)         |      30 |                   7,679* |       5 | Sensitivity                     | `figures_singlecohort/` |
| Blood (whole transcriptome)       |      30 |                   16,000 |       5 | Replication                     | `figures_blood/`        |
| Kidney (stress)                   |      30 |                   15,980 |       5 | Stress test                     | `figures_kidney/`       |
| Brain white matter (validation A) |      30 |                   17,648 |       5 | Independent validation A        | `figures_brain/`        |
| Tonsil (validation B, D9)         |      30 |                   16,000 |       5 | Supplementary validation B (D9) | `figures_tonsil/`       |
| **Total**                         | **180** |      **81,299 distinct** |   **5** | —                               | —                       |

_\*The bone-marrow donor-batch sensitivity cohort is an independent random sample from one of the two datasets in the primary bone-marrow cohort and is excluded from the distinct-cell total (81,299)._

---

## Table S2. Composite score by method and cohort (mean over 6 runs at $w = 0.40$)

| Method       | Bone marrow (primary) | Bone marrow (donor batch) |  Blood | Kidney (stress) | Brain (validation A) | Tonsil (validation B, D9) |
| ------------ | --------------------: | ------------------------: | -----: | --------------: | -------------------: | ------------------------: |
| ComBat       |                0.0654 |                    0.3541 | 0.4978 |          0.5694 |               0.2387 |                    0.4103 |
| Harmony      |                0.4821 |                    0.3066 | 0.7413 |          0.5206 |               0.9295 |                    0.4610 |
| scANVI       |                0.8437 |                    0.6705 | 0.7415 |          0.7897 |               0.7607 |                    0.7871 |
| scVI         |                0.3348 |                    0.3115 | 0.3993 |          0.4310 |               0.5342 |                    0.3469 |
| Unintegrated |                0.2418 |                    0.3235 | 0.6636 |          0.5337 |               0.5130 |                    0.1802 |

---

## Table S3. Weight stability margins at the pre-registered weight $w_{\text{pre}} = 0.40$

| Cohort                    | Winner at $w = 0.40$ |               First-place margin | Full-ranking margin | Nearest inverting pair ($w^{\ast}$) | Invertible pairs |
| ------------------------- | -------------------- | -------------------------------: | ------------------: | ----------------------------------- | ---------------: |
| Bone marrow (primary)     | scANVI               |                         0.333217 |            0.203823 | scVI vs. Unintegrated (0.196177)    |           4 / 10 |
| Bone marrow (donor batch) | scANVI               |                         0.264382 |            0.018725 | Harmony vs. scVI (0.381275)         |           9 / 10 |
| Blood                     | scANVI               |                         0.000284 |            0.000284 | Harmony vs. scANVI (0.400284)       |           6 / 10 |
| Kidney (stress)           | scANVI               |                         0.287435 |            0.054937 | Harmony vs. scVI (0.454937)         |          10 / 10 |
| Brain (validation A)      | Harmony              | Undefined (fixed across all $w$) |            0.025484 | scVI vs. Unintegrated (0.374516)    |           3 / 10 |
| Tonsil (validation B, D9) | scANVI               |                         0.358490 |            0.358490 | Harmony vs. scANVI (0.758490)       |           3 / 10 |

---

## Table S4. Tie-corrected Kendall's $W$ and four-way uncertainty decomposition

| Cohort                    | $W$ (tie-corrected) | Metric-selection interval | Paired seed-bootstrap interval | $W$ by cohort-size tier       | Population CI |
| ------------------------- | ------------------: | ------------------------- | ------------------------------ | ----------------------------- | ------------- |
| Bone marrow (primary)     |              0.3600 | [0.264, 0.840]            | [0.312, 0.360]                 | `t100` = 0.440, `t50` = 0.360 | Not estimable |
| Bone marrow (donor batch) |              0.1440 | [0.040, 0.808]            | [0.104, 0.176]                 | `t100` = 0.136, `t50` = 0.104 | Not estimable |
| Blood                     |              0.3440 | [0.152, 0.968]            | [0.232, 0.344]                 | `t100` = 0.288, `t50` = 0.328 | Not estimable |
| Kidney (stress)           |              0.0816 | [0.052, 0.762]            | [0.057, 0.106]                 | `t100` = 0.116, `t50` = 0.082 | Not estimable |
| Brain (validation A)      |              0.3760 | [0.328, 0.968]            | [0.376, 0.376]                 | `t100` = 0.329, `t50` = 0.424 | Not estimable |
| Tonsil (validation B, D9) |              0.3280 | [0.232, 0.808]            | [0.304, 0.328]                 | `t100` = 0.416, `t50` = 0.304 | Not estimable |

---

## Table S5. Pareto-optimal and strictly dominated method sets in $(B, G)$ space

| Cohort                    | Pareto-optimal methods                      | Strictly dominated methods         |
| ------------------------- | ------------------------------------------- | ---------------------------------- |
| Bone marrow (primary)     | Harmony, scANVI                             | ComBat, scVI, Unintegrated         |
| Bone marrow (donor batch) | ComBat, scANVI, scVI, Unintegrated          | Harmony                            |
| Blood                     | Harmony, scANVI, Unintegrated               | ComBat, scVI                       |
| Kidney (stress)           | ComBat, Harmony, scANVI, scVI, Unintegrated | None                               |
| Brain (validation A)      | Harmony                                     | ComBat, scANVI, scVI, Unintegrated |
| Tonsil (validation B, D9) | Harmony, scANVI                             | ComBat, scVI, Unintegrated         |

---

## Table S6. scANVI label-use fairness audit across all six cohorts

Metric classification: **label-free** = iLISI; **label-using batch** = batch ASW (`silhouette_batch` takes `label_key = "cell_type"`); **label-using biology** = cLISI, cell-type ASW, ARI.

| Cohort                    | scANVI iLISI | scVI iLISI | scANVI iLISI rank | Composite ranking (incl. scANVI)                                                         | Composite ranking (excl. scANVI)                                        |
| ------------------------- | -----------: | ---------: | ----------------: | ---------------------------------------------------------------------------------------- | ----------------------------------------------------------------------- |
| Bone marrow (primary)     |       0.6096 |     0.7127 |                 3 | scANVI (0.8437), Harmony (0.4821), scVI (0.3348), Unintegrated (0.2418), ComBat (0.0654) | Harmony (0.4821), scVI (0.3348), Unintegrated (0.2418), ComBat (0.0654) |
| Bone marrow (donor batch) |       0.5709 |     0.8708 |                 3 | scANVI (0.6705), ComBat (0.3541), Unintegrated (0.3235), scVI (0.3115), Harmony (0.3066) | ComBat (0.3541), Unintegrated (0.3235), scVI (0.3115), Harmony (0.3066) |
| Blood                     |       0.9537 |     0.9455 |                 1 | scANVI (0.7415), Harmony (0.7413), Unintegrated (0.6636), ComBat (0.4978), scVI (0.3993) | Harmony (0.7413), Unintegrated (0.6636), ComBat (0.4978), scVI (0.3993) |
| Kidney (stress)           |       0.6443 |     0.9287 |                 2 | scANVI (0.7897), ComBat (0.5694), Unintegrated (0.5337), Harmony (0.5206), scVI (0.4310) | ComBat (0.5694), Unintegrated (0.5337), Harmony (0.5206), scVI (0.4310) |
| Brain (validation A)      |       0.7685 |     0.7863 |                 3 | Harmony (0.9295), scANVI (0.7607), scVI (0.5342), Unintegrated (0.5130), ComBat (0.2387) | Harmony (0.9295), scVI (0.5342), Unintegrated (0.5130), ComBat (0.2387) |
| Tonsil (validation B, D9) |       0.8012 |     0.8316 |                 3 | scANVI (0.7871), Harmony (0.4610), ComBat (0.4103), scVI (0.3469), Unintegrated (0.1802) | Harmony (0.4610), ComBat (0.4103), scVI (0.3469), Unintegrated (0.1802) |

---

## Table S7. Cell-type-stratified iLISI diagnostic in the kidney stress cohort

### S7a. Global neighborhood-size sensitivity (normalized iLISI)

| Method       | $k = 30$ | $k = 60$ | $k = 90$ | $k = 150$ |
| ------------ | -------: | -------: | -------: | --------: |
| Harmony      |   0.0000 |   0.0000 |   0.0000 |    0.0000 |
| Unintegrated |   0.0000 |   0.0000 |   0.0000 |    0.0000 |

### S7b. Observed global iLISI versus permutation nulls ($k = 90$, 20 permutations)

| Method       | Scope                             | Raw iLISI | Normalized iLISI | SD (permutations) |
| ------------ | --------------------------------- | --------: | ---------------: | ----------------: |
| Unintegrated | Global permutation null           |    1.9912 |           0.9912 |            0.0000 |
| Unintegrated | Within-cell-type permutation null |    1.6283 |           0.6283 |            0.0141 |
| Unintegrated | Observed global                   |    1.0000 |           0.0000 |                 — |
| Harmony      | Global permutation null           |    1.9912 |           0.9912 |            0.0000 |
| Harmony      | Within-cell-type permutation null |    1.6283 |           0.6283 |            0.0141 |
| Harmony      | Observed global                   |    1.0000 |           0.0000 |                 — |

---

## Table S8. Post hoc downstream supervision split (deviation D10; `t100`, seed 0)

Derived directly from `downstream/downstream_supervision_split.csv`. Rare cell types are defined as $<2\%$ of the cohort (bone marrow: 3 rare types; blood: 4 rare types; tonsil: 4 rare types).

| Cohort      | Downstream readout              | Unsup. min | Unsup. max | Unsup. spread | scANVI | scANVI $-$ unsup. mean | Gap / spread |
| ----------- | ------------------------------- | ---------: | ---------: | ------------: | -----: | ---------------------: | -----------: |
| Bone marrow | Mean silhouette                 |     0.0534 |     0.0613 |        0.0079 | 0.1948 |                +0.1386 |       17.55× |
| Bone marrow | Mean kNN purity ($k=15$)        |     0.7181 |     0.7321 |        0.0140 | 0.9520 |                +0.2270 |       16.21× |
| Bone marrow | Types recovered ($F_1 \ge 0.5$) |        9.0 |       10.0 |           1.0 |   18.0 |                  +8.75 |        8.75× |
| Bone marrow | Rare types recovered            |        1.0 |        1.0 |           0.0 |    3.0 |                  +2.00 |            — |
| Bone marrow | Transfer macro $F_1$            |     0.7086 |     0.7436 |        0.0350 | 0.9696 |                +0.2467 |        7.05× |
| Bone marrow | Transfer accuracy               |     0.8012 |     0.8161 |        0.0149 | 0.9769 |                +0.1680 |       11.28× |
| Bone marrow | Rare-type transfer macro $F_1$  |     0.1105 |     0.1228 |        0.0123 | 0.2905 |                +0.1750 |       14.23× |
| Blood       | Mean silhouette                 |     0.0116 |     0.0534 |        0.0418 | 0.1062 |                +0.0640 |        1.53× |
| Blood       | Mean kNN purity ($k=15$)        |     0.8184 |     0.8575 |        0.0391 | 0.9629 |                +0.1166 |        2.98× |
| Blood       | Types recovered ($F_1 \ge 0.5$) |        7.0 |       10.0 |           3.0 |   13.0 |                  +4.00 |        1.33× |
| Blood       | Rare types recovered            |        0.0 |        1.0 |           1.0 |    4.0 |                  +3.25 |        3.25× |
| Blood       | Transfer macro $F_1$            |     0.7454 |     0.7587 |        0.0133 | 0.9694 |                +0.2194 |       16.50× |
| Blood       | Transfer accuracy               |     0.8925 |     0.8996 |        0.0071 | 0.9834 |                +0.0865 |       12.19× |
| Blood       | Rare-type transfer macro $F_1$  |     0.1613 |     0.1748 |        0.0135 | 0.3779 |                +0.2125 |       15.74× |
| Tonsil (D9) | Mean silhouette                 |     0.0359 |     0.0430 |        0.0071 | 0.1212 |                +0.0819 |       11.53× |
| Tonsil (D9) | Mean kNN purity ($k=15$)        |     0.7497 |     0.7867 |        0.0370 | 0.9576 |                +0.1853 |        5.01× |
| Tonsil (D9) | Types recovered ($F_1 \ge 0.5$) |        2.0 |        7.0 |           5.0 |   14.0 |                  +8.25 |        1.65× |
| Tonsil (D9) | Rare types recovered            |        0.0 |        0.0 |           0.0 |    4.0 |                  +4.00 |            — |
| Tonsil (D9) | Transfer macro $F_1$            |     0.7622 |     0.7783 |        0.0161 | 0.9796 |                +0.2075 |       12.89× |
| Tonsil (D9) | Transfer accuracy               |     0.8480 |     0.8585 |        0.0105 | 0.9851 |                +0.1314 |       12.51× |
| Tonsil (D9) | Rare-type transfer macro $F_1$  |     0.2157 |     0.2673 |        0.0516 | 0.4349 |                +0.1937 |        3.75× |

---

## Table S9. Per-method task readouts for the task-driven weight audit (deviation D10; `t100`, seed 0)

Derived directly from `task_audit/task_readouts.csv` and `task_audit/task_T3_within_donor.csv`. T1: mean best-cluster Leiden $F_1$ over rare types ($<2\%$); T2: transductive 50/50 kNN label-transfer macro $F_1$ on original author fine-grained labels (`Cell_label` in bone marrow, `seurat_clusters` in blood [2 classes / 8 cells $< 10$ excluded], `author_cell_type` in tonsil, `author_cell_types` in brain); T3: within-donor, within-cell-type MS lesion recovery accuracy in brain (17 donor $\times$ cell-type strata, 9,840 cells).

| Cohort         | Method       | T1: Rare recovery ($F_1$) | T2: Author annotation (macro $F_1$) | T3: Within-donor MS lesion (accuracy) |
| -------------- | ------------ | ------------------------: | ----------------------------------: | ------------------------------------: |
| Bone marrow    | Unintegrated |                    0.4081 |                              0.6844 |                                     — |
| Bone marrow    | ComBat       |                    0.3985 |                              0.6771 |                                     — |
| Bone marrow    | Harmony      |                    0.3944 |                              0.6787 |                                     — |
| Bone marrow    | scVI         |                    0.4160 |                              0.7035 |                                     — |
| Bone marrow    | scANVI       |                    0.9581 |                              0.9108 |                                     — |
| Blood          | Unintegrated |                    0.3057 |                              0.5454 |                                     — |
| Blood          | ComBat       |                    0.3082 |                              0.6668 |                                     — |
| Blood          | Harmony      |                    0.3085 |                              0.5668 |                                     — |
| Blood          | scVI         |                    0.2433 |                              0.5299 |                                     — |
| Blood          | scANVI       |                    0.8894 |                              0.5464 |                                     — |
| Tonsil (D9)    | Unintegrated |                    0.2163 |                              0.6998 |                                     — |
| Tonsil (D9)    | ComBat       |                    0.2189 |                              0.7007 |                                     — |
| Tonsil (D9)    | Harmony      |                    0.2285 |                              0.7431 |                                     — |
| Tonsil (D9)    | scVI         |                    0.2309 |                              0.7396 |                                     — |
| Tonsil (D9)    | scANVI       |                    0.9716 |                              0.9217 |                                     — |
| Brain (val. A) | Unintegrated |                    0.6076 |                              0.7393 |                                0.5937 |
| Brain (val. A) | ComBat       |                    0.6105 |                              0.6897 |                                0.5888 |
| Brain (val. A) | Harmony      |                    0.6051 |                              0.6658 |                                0.5939 |
| Brain (val. A) | scVI         |                    0.5792 |                              0.6571 |                                0.5821 |
| Brain (val. A) | scANVI       |                    0.9651 |                              0.7205 |                                0.5882 |

---

## Table S10. CZ CELLxGENE dataset identifiers and checksums

Mirror prefix: `https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads/<dataset_id>.h5ad`

| Dataset ID                             | Cohort                                        | File size (bytes) | SHA-256 prefix (16 hex chars) |
| -------------------------------------- | --------------------------------------------- | ----------------: | ----------------------------- |
| `b3a5a10f-b1cb-4e8e-abce-bf345448625b` | Bone marrow (leukemic; primary & donor-batch) |        27,467,534 | `cd6e5e5a988b769d`            |
| `cd4c96bb-ad66-4e83-ba9e-a7df8790eb12` | Bone marrow (healthy; primary)                |        59,445,406 | `e8d71bb6bec9276d`            |
| `5b25a46f-f1cf-4caa-9e10-6ab81dfe9174` | Blood (longitudinal)                          |       110,976,580 | `3de93aeca208b0a3`            |
| `3241c34f-581a-4de3-81fe-28e3de182680` | Blood (cross-sectional)                       |       150,017,321 | `c103d029a06ed352`            |
| `9df60c57-fdf3-4e93-828e-fe9303f20438` | Kidney A                                      |       161,053,171 | `09b6a2fbeb4d8904`            |
| `9ea768a2-87ab-46b6-a73d-c4e915f25af3` | Kidney B                                      |       191,551,038 | `101871e864820e10`            |
| `dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503` | Brain white matter (validation A)             |        45,331,995 | `ce63028ca3670868`            |
| `44882825-0da1-4547-b721-2c6105d4a9d1` | Tonsil (validation B, D9)                     |       259,095,940 | See `DATA_MANIFEST`           |

---

## S11. Accompanying protocol and audit files

- **Supplementary File 1 (`PREREGISTRATION.md`):** Locked pre-registration protocol and deviation log (D1–D6, D4b, D10).
- **Supplementary File 2 (`VALIDATION_PROTOCOL.md`, `VALIDATION_REPORT.md`):** Locked independent validation protocol (commit `cf0f3d1`), exact JSD specification, pre-/post-QC cell composition tables, and deviations D7–D9.
- **Supplementary File 3 (`CODE_AUDIT.md`):** Thirteen-item code and statistical audit record.
- **Reproducibility & reference verification:** `REPRODUCIBILITY.md`, `REFERENCES_AUDIT.md` (44/44 verified), `tests/test_rank_inversion.py` (11 unit tests).
