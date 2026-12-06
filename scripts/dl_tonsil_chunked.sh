cd ~/research/bplus/data
BASE="https://cellxgene-census-public-us-west-2.s3.amazonaws.com/cell-census/2025-11-17/h5ads"
F="44882825-0da1-4547-b721-2c6105d4a9d1"
TOTAL=$(curl -sI "$BASE/$F.h5ad" | tr -d '\r' | awk 'tolower($1)=="content-length:"{print $2}')
echo "content-length: $TOTAL"
CHUNK=26214400
mkdir -p /tmp/tonsil_parts
n=0
start=0
while [ "$start" -lt "$TOTAL" ]; do
  end=$((start + CHUNK - 1))
  if [ "$end" -ge "$TOTAL" ]; then end=$((TOTAL - 1)); fi
  part="/tmp/tonsil_parts/part_$(printf %03d $n)"
  want=$((end - start + 1))
  for attempt in $(seq 1 12); do
    if [ -f "$part" ]; then
      sz=$(stat -c%s "$part")
      if [ "$sz" -eq "$want" ]; then break; fi
      rm -f "$part"
    fi
    curl -sL --max-time 900 -r "$start-$end" -o "$part" "$BASE/$F.h5ad"
    sz=$(stat -c%s "$part" 2>/dev/null || echo 0)
    if [ "$sz" -eq "$want" ]; then break; fi
    echo "  chunk $n retry $attempt (got $sz want $want)"
    sleep 4
  done
  echo "chunk $n done: $(stat -c%s $part 2>/dev/null || echo 0)"
  n=$((n + 1))
  start=$((end + 1))
done
cat /tmp/tonsil_parts/part_* > "$F.h5ad"
echo "final size: $(stat -c%s $F.h5ad)"
echo CHUNKED_DL_DONE