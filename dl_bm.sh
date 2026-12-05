cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
for f in b3a5a10f-b1cb-4e8e-abce-bf345448625b cd4c96bb-ad66-4e83-ba9e-a7df8790eb12; do
  ( for i in $(seq 1 20); do
      curl -sL --retry 5 --retry-delay 5 -C - -o "$f.h5ad" "$BASE/$f.h5ad" && break
      sleep 5
    done
    echo "DONE $f $(stat -c%s $f.h5ad)" ) &
done
wait
echo BM2_DONE