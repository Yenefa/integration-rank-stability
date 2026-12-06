. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
for c in blood kidney; do
  echo "########## $c ##########"
  BPLUS_RES=~/research/bplus/results_$c BPLUS_FIG=~/research/bplus/figures_$c python 05_upgrade_analysis.py 2>&1 | grep -A6 "safety margins"
  BPLUS_RES=~/research/bplus/results_$c BPLUS_FIG=~/research/bplus/figures_$c python 05_upgrade_analysis.py 2>&1 | grep "invertible pairs"
done