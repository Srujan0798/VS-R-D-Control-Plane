#!/bin/bash
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K"
W=$1; IFS=',' read -ra MODELS <<< "$2"; OUT=$3; IN=$4
for a in 1 2 3 4 5 6; do
  [ -s "$OUT" ] && [ $(wc -w < "$OUT") -gt 300 ] && break
  M=${MODELS[$(( (a-1) % ${#MODELS[@]} ))]}; echo "$(date '+%F %T') PACK $W attempt $a $M" >> logs/LANES.txt
  timeout 2400 opencode run -m "$M" --dir "$K" "You are pack worker $W. Read packs/PACK_CONTRACT.md and write PACK $W exactly as specified to $OUT. Inputs (read fully): $IN. Use cat >> $OUT heredoc appends of at most ~60 lines each. Do not edit other files. No web." > logs/PACK_$W.log 2>&1
  [ -s "$OUT" ] || /bin/sleep 60
done; echo "$(date '+%F %T') PACK $W FINAL words=$(wc -w < "$OUT" 2>/dev/null)" >> logs/LANES.txt
