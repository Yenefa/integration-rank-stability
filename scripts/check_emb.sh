ls -la ~/research/bplus/data/*.h5ad | head -20
echo "=== any saved embeddings? ==="
find ~/research/bplus -name "*.npz" -o -name "*emb*" -o -name "*.npy" 2>/dev/null | head -20
echo "=== results dirs ==="
for d in ~/research/bplus/results*/; do echo "$d"; ls "$d" | head -12; done