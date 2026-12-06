. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
echo "=== blood ==="
BPLUS_SUFFIX=blood_ BPLUS_RES=~/research/bplus/results_blood python 11_downstream_consequences.py 2>&1 | grep -E "^(cohort|done|DOWNSTREAM)"
echo "=== tonsil ==="
BPLUS_SUFFIX=tonsil_ BPLUS_RES=~/research/bplus/results_tonsil python 11_downstream_consequences.py 2>&1 | grep -E "^(cohort|done|DOWNSTREAM)"