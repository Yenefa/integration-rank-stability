cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
f="44882825-0da1-4547-b721-2c6105d4a9d1"
for i in $(seq 1 60); do
  curl -sL --retry 8 --retry-delay 5 --max-time 1800 -C - -o "$f.h5ad" "$BASE/$f.h5ad"
  sz=$(stat -c%s "$f.h5ad")
  if [ "$sz" -gt 250000000 ]; then break; fi
  sleep 5
done
echo "final size: $(stat -c%s $f.h5ad)"
echo TONSIL_DL_DONE