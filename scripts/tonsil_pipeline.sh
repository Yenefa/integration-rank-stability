cd ~/research/bplus/data
F="44882825-0da1-4547-b721-2c6105d4a9d1.h5ad"
echo "waiting for download..."
for i in $(seq 1 240); do
  sz=$(stat -c%s "$F" 2>/dev/null || echo 0)
  if [ "$sz" -gt 250000000 ]; then echo "download complete: $sz"; break; fi
  sleep 30
done
. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
echo "=== prep ==="
BPLUS_TAGS=44882825 BPLUS_SUFFIX=tonsil_ BPLUS_MAX_PER_DS=16000 BPLUS_RES=~/research/bplus/results_tonsil python 01_prep_local.py 2>&1 | tail -14
echo "=== integrate (30 runs) ==="
BPLUS_SUFFIX=tonsil_ BPLUS_RES=~/research/bplus/results_tonsil python 02_integrate.py 2>&1 | grep -E "^(DONE|ALL_RUNS|Traceback|[A-Za-z]*Error)"
echo "=== analyse ==="
export BPLUS_RES=~/research/bplus/results_tonsil
export BPLUS_FIG=~/research/bplus/figures_tonsil
python 03_analyze.py 2>&1 | tail -12
python 05_upgrade_analysis.py 2>&1 | tail -18
python 07_kendall_audit.py 2>&1 | tail -7
python 09_scanvi_fairness.py 2>&1 | tail -10
python 10_validation_verdict.py 2>&1 | tail -10
echo TONSIL_PIPELINE_DONE