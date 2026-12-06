cd ~/research/bplus/data
for f in b3a5a10f*.h5ad cd4c96bb*.h5ad 5b25a46f*.h5ad 3241c34f*.h5ad 9df60c57*.h5ad 9ea768a2*.h5ad dc30c3ec*.h5ad; do
  [ -f "$f" ] && echo "$f $(stat -c%s "$f") $(sha256sum "$f" | cut -c1-16)"
done
echo "--- versions ---"
. ~/research/venv/bin/activate
python - <<'PY'
import scanpy, anndata, scvi, scipy, pandas, numpy, sklearn, torch, sys
print("python", sys.version.split()[0])
print("scanpy", scanpy.__version__)
print("anndata", anndata.__version__)
print("scvi-tools", scvi.__version__)
print("numpy", numpy.__version__)
print("pandas", pandas.__version__)
print("scipy", scipy.__version__)
print("sklearn", sklearn.__version__)
print("torch", torch.__version__, "cuda", torch.version.cuda, "avail", torch.cuda.is_available())
import scib, harmonypy
print("scib", scib.__version__)
PY