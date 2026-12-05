cd ~/research/bplus/data
for f in 9df60c57*.h5ad 9ea768a2*.h5ad; do [ -f "$f" ] && echo "$f $(stat -c%s "$f")"; done
echo "--- blood ---"
wc -l < ~/research/bplus/results_blood/runs.csv
tail -1 ~/research/bplus/results_blood/runs.csv