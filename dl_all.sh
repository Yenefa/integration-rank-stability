cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
for f in de2c780c-1747-40bd-9ccf-9588ec186cee 19e46756-9100-4e01-8b0e-23b557558a4c 59b69042-47c2-47fd-ad03-d21beb99818f fa8605cf-f27e-44af-ac2a-476bee4410d3 d7d7e89c-c93a-422d-8958-9b4a90b69558; do
  ( for i in 1 2 3 4 5 6 7 8 9 10; do
      curl -sL --retry 5 --retry-delay 5 -C - -o "$f.h5ad" "$BASE/$f.h5ad" && break
      sleep 5
    done
    echo "DONE $f $(du -h $f.h5ad | cut -f1)" ) &
done
wait
echo ALL_DOWNLOADS_DONE
ls -lh *.h5ad