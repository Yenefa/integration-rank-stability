cd ~/research/bplus/data
for f in *.h5ad; do echo "$f $(du -h "$f" | cut -f1)"; done