cd /tmp
URL="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads/d7d7e89c-c93a-422d-8958-9b4a90b69558.h5ad"
rm -f part_*
start=$(date +%s)
for i in 0 1 2 3 4 5 6 7; do
  s=$((i*10000000)); e=$((s+9999999))
  curl -s -r $s-$e -o part_$i "$URL" &
done
wait
end=$(date +%s)
total=$(du -cb part_* | tail -1 | cut -f1)
echo "8 parallel ranges: $((total/1000000)) MB in $((end-start))s => $((total/(end-start)/1024)) KB/s"