cd ~/research/bplus/data
for f in b3a5a10f*.h5ad cd4c96bb*.h5ad; do echo "$f $(stat -c%s "$f")"; done
sleep 45
echo "--- 45s later ---"
for f in b3a5a10f*.h5ad cd4c96bb*.h5ad; do echo "$f $(stat -c%s "$f")"; done