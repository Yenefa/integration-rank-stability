cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
F="44882825-0da1-4547-b721-2c6105d4a9d1"
TOTAL=259095940
CHUNK=16777216
mkdir -p /tmp/tonsil_parts
: > /tmp/chunks.txt
n=0
start=0
while [ "$start" -lt "$TOTAL" ]; do
  end=$((start + CHUNK - 1))
  if [ "$end" -ge "$TOTAL" ]; then end=$((TOTAL - 1)); fi
  echo "$n $start $end" >> /tmp/chunks.txt
  n=$((n + 1))
  start=$((end + 1))
done
echo "chunks: $n"
cat > /tmp/fetch_chunk.sh <<'EOS'
n=$1; s=$2; e=$3
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
F="44882825-0da1-4547-b721-2c6105d4a9d1"
part="/tmp/tonsil_parts/part_$(printf %03d $n)"
want=$((e - s + 1))
for attempt in $(seq 1 25); do
  if [ -f "$part" ]; then
    sz=$(stat -c%s "$part")
    if [ "$sz" -eq "$want" ]; then exit 0; fi
    if [ "$sz" -gt "$want" ]; then rm -f "$part"; sz=0; fi
  else
    sz=0
  fi
  from=$((s + sz))
  curl -sL --max-time 1200 -r "$from-$e" >> "$part" "$BASE/$F.h5ad"
  sz2=$(stat -c%s "$part" 2>/dev/null || echo 0)
  if [ "$sz2" -eq "$want" ]; then echo "chunk $n ok"; exit 0; fi
  sleep 2
done
echo "chunk $n FAILED"
EOS
chmod +x /tmp/fetch_chunk.sh
xargs -P 8 -L 1 bash /tmp/fetch_chunk.sh < /tmp/chunks.txt
cat /tmp/tonsil_parts/part_* > "$F.h5ad"
echo "final size: $(stat -c%s $F.h5ad) (expected $TOTAL)"
echo PARALLEL_DL_DONE