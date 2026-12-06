a=$(du -sb /tmp/tonsil_parts | cut -f1)
sleep 60
b=$(du -sb /tmp/tonsil_parts | cut -f1)
echo "before=$a after=$b delta=$((b-a))"
echo "KB/s=$(( (b-a)/1024/60 ))"