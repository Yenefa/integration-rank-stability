cd ~/research/bplus/data
rm -f de2c780c*.h5ad 19e46756*.h5ad 59b69042*.h5ad fa8605cf*.h5ad d7d7e89c*.h5ad bone_marrow_ref.h5ad
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
for f in b3a5a10f-b1cb-4e8e-abce-bf345448625b cd4c96bb-ad66-4e83-ba9e-a7df8790eb12 5b25a46f-f1cf-4caa-9e10-6ab81dfe9174 3241c34f-581a-4de3-81fe-28e3de182680; do
  ( for i in 1 2 3 4 5 6 7 8; do
      curl -sL --retry 5 --retry-delay 5 -C - -o "$f.h5ad" "$BASE/$f.h5ad" && break
      sleep 5
    done
    echo "DONE $f $(du -h $f.h5ad|cut -f1)" ) &
done
wait
echo ALL4_DONE
ls -lh *.h5ad