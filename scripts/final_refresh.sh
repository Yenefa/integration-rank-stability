. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
python scripts/make_supplementary.py
python 06_cross_cohort_figure.py
python scripts/consistency_audit.py 2>&1 | tail -12