. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
for c in "" _singlecohort _blood _kidney _brain; do
  if [ -z "$c" ]; then label="bone_marrow"; else label="results$c"; fi
  echo "### $label"
  BPLUS_RES=~/research/bplus/results$c BPLUS_FIG=~/research/bplus/figures$c python 05_upgrade_analysis.py 2>&1 | grep -E "first_place_margin|full_ranking_margin|observable inversions" || true
  BPLUS_RES=~/research/bplus/results$c python 07_kendall_audit.py 2>&1 | grep -E "W point estimate|H2" || true
  BPLUS_RES=~/research/bplus/results$c python 09_scanvi_fairness.py 2>&1 | grep -E "scANVI beats|ranking with" || true
done
echo REFRESH_DONE