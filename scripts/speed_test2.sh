cd /tmp
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
f="44882825-0da1-4547-b721-2c6105d4a9d1"
start=$(date +%s)
curl -sL --max-time 60 -r 0-20000000 -o /tmp/range_test.bin "$BASE/$f.h5ad"
end=$(date +%s)
sz=$(stat -c%s /tmp/range_test.bin 2>/dev/null || echo 0)
echo "bytes=$sz seconds=$((end-start))"
if [ "$((end-start))" -gt 0 ]; then echo "KB/s=$((sz/1024/(end-start)))"; fi