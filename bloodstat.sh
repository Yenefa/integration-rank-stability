cd ~/research/bplus/data
for f in 5b25a46f*.h5ad 3241c34f*.h5ad; do echo "$f $(stat -c%s $f)"; done