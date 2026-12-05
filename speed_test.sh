echo "=== speed test: CELLxGENE datasets CDN ==="
for url in \
  "https://datasets.cellxgene.cziscience.com/$(echo placeholder)" ; do :; done
curl -s -o /dev/null -w 'range-2MB: %{http_code} %{speed_download} B/s %{time_total}s\n' --max-time 40 -r 0-2000000 "https://datasets.cellxgene.cziscience.com/b6037d0f-c415-45f7-8d01-0e69407fba9c.h5ad"
echo "=== resolve a dataset asset url for COVID study ==="
curl -s --max-time 30 "https://api.cellxgene.cziscience.com/curation/v1/datasets" -H 'user-agent: probe' | head -c 200