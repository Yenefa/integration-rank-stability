cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
echo "=== speed test 20MB range ==="
curl -s -o /dev/null -w '%{http_code} %{speed_download} B/s %{time_total}s\n' --max-time 60 -r 0-20000000 "$BASE/de2c780c-1747-40bd-9ccf-9588ec186cee.h5ad"