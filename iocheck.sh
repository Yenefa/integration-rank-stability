for P in $(pgrep -f "^python -$"); do
  echo "pid $P"
  cat /proc/$P/io 2>/dev/null | head -4
  sleep 20
  echo "--- 20s later ---"
  cat /proc/$P/io 2>/dev/null | head -4
done