BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
F="44882825-0da1-4547-b721-2c6105d4a9d1"
start=$(date +%s)
for i in 1 2 3 4; do
  s=$(( (i-1) * 5000000 ))
  e=$(( i*5000000 - 1 ))
  curl -sL --max-time 90 -r "$s-$e" -o /tmp/par_$i.bin "$BASE/$F.h5ad" &
done
wait
end=$(date +%s)
tot=0
for i in 1 2 3 4; do tot=$((tot + $(stat -c%s /tmp/par_$i.bin 2>/dev/null || echo 0))); done
echo "total=$tot seconds=$((end-start))"
if [ "$((end-start))" -gt 0 ]; then echo "KB/s=$((tot/1024/(end-start)))"; fi