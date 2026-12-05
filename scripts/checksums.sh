cd ~/research/bplus/data
for f in b3a5a10f*.h5ad cd4c96bb*.h5ad 5b25a46f*.h5ad 3241c34f*.h5ad; do
  echo "$f | $(stat -c%s "$f") | $(sha256sum "$f" | cut -c1-16)"
done