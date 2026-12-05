cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
for f in 9df60c57-fdf3-4e93-828e-fe9303f20438 9ea768a2-87ab-46b6-a73d-c4e915f25af3; do
  ( for i in $(seq 1 30); do
      curl -sL --retry 5 --retry-delay 5 -C - -o "$f.h5ad" "$BASE/$f.h5ad" && break
      sleep 5
    done
    echo "DONE $f $(stat -c%s $f.h5ad)" ) &
done
wait
echo KIDNEY_DONE