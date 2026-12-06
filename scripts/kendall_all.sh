. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
for c in "" _blood _kidney _singlecohort; do
  if [ -z "$c" ]; then label="bone_marrow"; else label="results$c"; fi
  echo "########## cohort: $label ##########"
  BPLUS_RES=~/research/bplus/results$c python 07_kendall_audit.py 2>&1 | head -8
done