cd ~/research/bplus/data
echo "now: $(date +%T)"
for f in b3a5a10f*.h5ad cd4c96bb*.h5ad; do echo "$f size=$(stat -c%s $f) mtime=$(stat -c%y $f | cut -d' ' -f2)"; done
echo "--- curl procs ---"
pgrep -c curl || echo "no curl"