. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
BPLUS_SUFFIX=brain_ BPLUS_RES=~/research/bplus/results_brain python 11_downstream_consequences.py 2>&1 | grep -E "^(cohort|done|DOWNSTREAM)"