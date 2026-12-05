cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
for f in 5b25a46f-f1cf-4caa-9e10-6ab81dfe9174 3241c34f-581a-4de3-81fe-28e3de182680; do
  ( for i in $(seq 1 30); do
      curl -sL --retry 5 --retry-delay 5 -C - -o "$f.h5ad" "$BASE/$f.h5ad" && break
      sleep 5
    done
    echo "DONE $f $(stat -c%s $f.h5ad)" ) &
done
wait
echo BLOOD2_DONE