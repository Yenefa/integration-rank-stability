. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
for c in "" _blood _kidney _brain; do
  if [ -z "$c" ]; then label="bone_marrow"; else label="results$c"; fi
  echo "########## $label ##########"
  BPLUS_RES=~/research/bplus/results$c BPLUS_FIG=~/research/bplus/figures$c python 05_upgrade_analysis.py 2>&1 | sed -n '/margins at w_pre/,/observable inversions/p'
done