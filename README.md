# Integration rank stability — pre-registered evaluation

Pre-registered study asking a narrow, falsifiable question: **does the ranking of single-cell batch-integration methods survive changes that ordinary analysts make without thinking twice** — a different random seed, a different cohort size, and a different evaluation metric?

## Design

- 5 methods: unintegrated PCA baseline, ComBat, Harmony, scVI, scANVI
- 5 metrics: iLISI, batch ASW, cLISI, cell-type ASW, ARI
- 30 runs per cohort: 5 methods × 3 seeds (0, 1, 2) × 2 cohort-size tiers
- Composite score: `0.4 × batch + 0.6 × biology`, weights fixed before any result was observed

## Cohorts

| Cohort | Datasets | Cells after QC | Genes | Donors | Cell types | Role |
|---|---|---|---|---|---|---|
| Bone marrow (targeted panel) | 2 | 15,671 | 458 | 21 | 18 | primary |
| Bone marrow, donor-batch axis | 1 | 7,679 | 458 | 15 | 16 | sensitivity |
| Blood (whole transcriptome) | 2 | 16,000 | 3,000 HVGs of 35,477 | 10 | 13 | gene-space comparison |

All data from CZ CELLxGENE Discover (census mirror 2025-11-17).

## Headline results

- Method identity explains 95.0–99.8% of variance in every metric; seed ≤ 0.1%, cohort size ≤ 3.5% (H3 refuted)
- Ranking by different single metrics inverts 30.0% of method pairs; Kendall's W = 0.360, 95% CI 0.264–0.840 (H2 supported)
- Harmony was the strongest batch mixer, not the deep generative models (H1 refuted)
- Removing both silhouette metrics leaves the composite ordering unchanged

## Files

- `PREREGISTRATION.md` — locked protocol, with deviations D1–D5 and D4b recorded
- `MANUSCRIPT_DRAFT.md` — abstract, introduction, methods
- `RESULTS_AND_DISCUSSION.md` — results, hypothesis verdicts, discussion, limitations
- `LITERATURE.md` — 24 references, each verified through ≥ 2 scholarly APIs
- `01_prep_local.py`, `02_integrate.py`, `03_analyze.py`, `04_exploratory.py` — pipeline
- `figures/` — publication figures (PNG + vector PDF) and result tables

## Reproducing

```bash
python 01_prep_local.py        # QC, sampling, HVG selection -> prep_t50/t100.h5ad
python 02_integrate.py         # 30 integration runs -> results/runs.csv
python 03_analyze.py           # normalisation, variance decomposition, Kendall's W, figures
python 04_exploratory.py       # hypothesis checks and registered exploratory analyses
```

Cohort selection is controlled by environment variables:

```bash
BPLUS_TAGS=5b25a46f,3241c34f BPLUS_SUFFIX=blood_ BPLUS_RES=~/research/bplus/results_blood python 01_prep_local.py
```

### Environment

Python 3.12, scanpy 1.12.6, anndata 0.13.5, scvi-tools 1.5.2, harmonypy, scib 1.1.7, PyTorch 2.4.0+cu121, CUDA 12.1, NVIDIA RTX 4060 Laptop GPU (8 GB), driver 531.97.

Note: the GPU driver caps the CUDA runtime at 12.1, so PyTorch must be a cu121 build.

## Data availability

Raw H5AD files are not committed (26–259 MB each). They are fetched from the CZ CELLxGENE census S3 mirror:

`https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads/<dataset_id>.h5ad`

Dataset IDs: `b3a5a10f-b1cb-4e8e-abce-bf345448625b`, `cd4c96bb-ad66-4e83-ba9e-a7df8790eb12`, `5b25a46f-f1cf-4caa-9e10-6ab81dfe9174`, `3241c34f-581a-4de3-81fe-28e3de182680`
