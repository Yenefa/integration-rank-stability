cd ~/research/bplus/data
for f in *.h5ad; do echo "$f $(du -h "$f"|cut -f1)"; done
echo "=== NCBI speed test ==="
curl -s -o /dev/null -w '%{http_code} %{speed_download} B/s\n' --max-time 30 -r 0-10000000 https://ftp.ncbi.nlm.nih.gov/geo/series/GSE139nnn/GSE139555/suppl/GSE139555_RAW.tar