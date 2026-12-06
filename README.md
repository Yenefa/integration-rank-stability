# Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks

Pre-registered study asking a narrow, falsifiable question: **how much of a single-cell batch-integration leaderboard can be relied upon, and can that be computed from the score table the benchmark already produces?**

The underlying mathematics — weight stability intervals for the weighted sum model — is established in multi-criteria decision analysis (Mareschal 1988; O'Shea et al. 2026). This repository applies it to single-cell integration benchmarking, separates first-place stability from full-ranking stability, and audits six cohorts.

## Design

- 5 methods: unintegrated PCA baseline, ComBat, Harmony, scVI, scANVI
- 5 metrics: iLISI, batch ASW, cLISI, cell-type ASW, ARI
- 30 runs per cohort: 5 methods × 3 seeds (0, 1, 2) × 2 cohort-size tiers
- Composite score: `0.4 × batch + 0.6 × biology`, weights fixed before any result was observed
- 6 cohorts, 5 tissues, 180 integrations

## Cohorts

| Cohort                        | Datasets | Cells after QC | Genes                | Donors | Cell types | Role                     |
| ----------------------------- | -------- | -------------- | -------------------- | ------ | ---------- | ------------------------ |
| Bone marrow (targeted panel)  | 2        | 15,671         | 458                  | 21     | 18         | primary                  |
| Bone marrow, donor-batch axis | 1        | 7,679          | 458                  | 15     | 16         | sensitivity              |
| Blood (whole transcriptome)   | 2        | 16,000         | 3,000 HVGs of 35,477 | 10     | 13         | gene-space comparison    |
| Kidney (unmixable batches)    | 2        | 15,980         | 3,000 HVGs of 31,875 | 18     | 5          | stress test              |
| Brain white matter            | 1        | 17,648         | 3,000 HVGs of 20,110 | 9      | 10         | independent validation A |
| Tonsil                        | 1        | 16,000         | 3,000 HVGs of 19,517 | 7      | 14         | independent validation B |

The bone-marrow donor-batch cohort is an independent sample from the same source dataset as one of the two datasets in the primary cohort; its cells are not counted again in any total.

All data from CZ CELLxGENE Discover (census mirror 2025-11-17).

## Headline results

- Method identity explains 66.5–99.8% of variance in every metric; random seed contributes nothing for the three deterministic methods (H3 refuted)
- Metric discordance is reproducible across non-stress cohorts: tie-corrected Kendall's W = 0.360 (bone marrow), 0.344 (blood), 0.376 (brain), 0.328 (tonsil), and 0.082 (kidney stress test)
- The number of method pairs that can invert equals the number of Pareto-incomparable pairs and is countable from the score table
- First-place and full-ranking margins differ by up to 5.2-fold within one tissue cohort (kidney; 14.1-fold under a donor-batch axis); the pre-registered weight 0.4 sat 0.3332 from the nearest winner change in bone marrow but 0.0003 in blood
- Harmony strictly Pareto-dominated scVI in all four well-mixed multi-study and validation cohorts (bone marrow primary, blood, brain, and tonsil), while breaking down in the unmixable kidney stress cohort and donor-batch bone-marrow sensitivity cohort; the winner itself was cohort-dependent
- Task-driven audit (D10): stability does not guarantee task-optimality — for transductive author-resolution annotation (T2), no composite weight w ∈ [0, 1] can select the task-optimal method in either blood (ComBat, unreachable gap 0.100) or the maximally stable brain leaderboard (unintegrated, unreachable gap 0.074)

## Files

### Manuscript and submission materials

- `PAPER.md` — full English manuscript
- `SUPPLEMENTARY.md` — supplementary tables, generated from result files
- `COVER_LETTER.md` — cover letter (author details intentionally blank)
- `VALIDATION_REPORT.md` — independent validation, including the exact JSD definition and composition before/after QC
- `SUBMISSION_CHECKLIST.md` — pre-submission checklist with PASS/FAIL/BLOCKED status
- `REFERENCES_AUDIT.md` — verification record for all 33 DOIs
- `CODE_AUDIT.md` — code and statistics audit (13 findings)
- `REPRODUCIBILITY.md` — full reproduction guide

### Protocol and literature

- `PREREGISTRATION.md` — locked protocol with deviations D1–D8
- `VALIDATION_PROTOCOL.md` — independent validation protocol, locked before data download
- `LITERATURE.md` — references with verified DOIs, including the MCDA literature

### Code

- `rankinversion.py` — tested core mathematics (`w* = dG/(dG-dB)`)
- `tests/test_rank_inversion.py` — 11 unit tests
- `01_prep_local.py`, `02_integrate.py`, `03_analyze.py`, `05_upgrade_analysis.py`,
  `07_kendall_audit.py`, `08_cilisi_diagnostic.py`, `09_scanvi_fairness.py`,
  `10_validation_verdict.py`, `06_cross_cohort_figure.py`
- `scripts/` — download, screening and audit helpers

### Results and figures

- `figures/`, `figures_blood/`, `figures_kidney/`, `figures_brain/`, `figures_tonsil/`

## Reproducing

```bash
python tests/test_rank_inversion.py      # 11 tests, all must pass
python 01_prep_local.py                  # QC, sampling, HVG selection
python 02_integrate.py                   # 30 integration runs -> results/runs.csv
python 03_analyze.py                     # normalisation, variance decomposition, figures
python 05_upgrade_analysis.py            # critical weights, both margins, Pareto set
python 07_kendall_audit.py               # Kendall W, four uncertainty sources
python 08_cilisi_diagnostic.py           # stratified iLISI, permutation nulls
python 09_scanvi_fairness.py             # label-use fairness
python 10_validation_verdict.py          # C1/C2/C3 verdict
```

See `REPRODUCIBILITY.md` for environment variables, per-cohort commands, runtimes and checksums.

### Environment

Python 3.12, scanpy 1.12.6, anndata 0.13.5, scvi-tools 1.5.2, harmonypy, scib 1.1.7, PyTorch 2.4.0+cu121, CUDA 12.1, NVIDIA RTX 4060 Laptop GPU (8 GB), driver 531.97.

Note: the GPU driver caps the CUDA runtime at 12.1, so PyTorch must be a cu121 build.

## Data availability

Raw H5AD files are not committed (26–259 MB each). They are fetched from the CZ CELLxGENE census S3 mirror:

`https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads/<dataset_id>.h5ad`

Dataset IDs: `b3a5a10f-b1cb-4e8e-abce-bf345448625b`, `cd4c96bb-ad66-4e83-ba9e-a7df8790eb12`, `5b25a46f-f1cf-4caa-9e10-6ab81dfe9174`, `3241c34f-581a-4de3-81fe-28e3de182680`, `9df60c57-fdf3-4e93-828e-fe9303f20438`, `9ea768a2-87ab-46b6-a73d-c4e915f25af3`, `dc30c3ec-46d6-4cd8-8ec1-b544a3d0f503`, `44882825-0da1-4547-b721-2c6105d4a9d1`
