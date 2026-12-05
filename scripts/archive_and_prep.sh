. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
mkdir -p ~/research/bplus/results_singlecohort
cp ~/research/bplus/results/runs.csv ~/research/bplus/results_singlecohort/runs.csv
cp ~/research/bplus/results/prep_meta.json ~/research/bplus/results_singlecohort/prep_meta.json
rm -f ~/research/bplus/results/runs.csv
echo "archived single-cohort results"
python 01_prep_local.py