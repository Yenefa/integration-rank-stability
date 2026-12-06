. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
for c in "" _blood _kidney _brain; do
  if [ -z "$c" ]; then label="bone_marrow"; else label="results$c"; fi
  echo "########## $label ##########"
  BPLUS_RES=~/research/bplus/results$c python 09_scanvi_fairness.py 2>&1 | tail -16
done