echo "=== mirrors.json ==="
curl -s -o /dev/null -w '%{http_code} %{time_total}s\n' --max-time 25 https://census.cellxgene.cziscience.com/cellxgene-census/v1/mirrors.json || echo FAIL
echo "=== S3 census bucket ==="
curl -s -o /dev/null -w '%{http_code} %{time_total}s %{speed_download}B/s\n' --max-time 25 https://cellxgene-census-public-us-west-2.s3.amazonaws.com/?list-type=2\&prefix=cellxgene-census/\&max-keys=5 || echo FAIL
echo "=== generic https ==="
curl -s -o /dev/null -w '%{http_code} %{time_total}s\n' --max-time 20 https://pypi.tuna.tsinghua.edu.cn/simple/ || echo FAIL