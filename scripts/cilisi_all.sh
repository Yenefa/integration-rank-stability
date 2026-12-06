. ~/research/venv/bin/activate
cd /mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus
echo "########## bone marrow ##########"
BPLUS_SUFFIX= BPLUS_RES=~/research/bplus/results python 08_cilisi_diagnostic.py 2>&1 | tail -25
echo "########## blood ##########"
BPLUS_SUFFIX=blood_ BPLUS_RES=~/research/bplus/results_blood python 08_cilisi_diagnostic.py 2>&1 | tail -25