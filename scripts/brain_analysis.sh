. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
export BPLUS_RES=~/research/bplus/results_brain
export BPLUS_FIG=~/research/bplus/figures_brain
python 03_analyze.py 2>&1 | tail -14
echo "===== rank inversion ====="
python 05_upgrade_analysis.py 2>&1 | tail -22
echo "===== kendall ====="
python 07_kendall_audit.py 2>&1 | tail -8
echo "===== fairness ====="
python 09_scanvi_fairness.py 2>&1 | tail -12
echo "===== verdict ====="
python 10_validation_verdict.py 2>&1 | tail -12