#!/bin/bash
# lane.sh "<model1,model2,...>" W1 W2 ...  -- runs workers one at a time; retries with backoff and model fallback until raw/W.jsonl is non-empty
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K"
IFS=',' read -ra MODELS <<< "$1"; shift
for W in "$@"; do
  FILES=$(grep "^$W|" tasks.txt | cut -d'|' -f2-)
  for attempt in 1 2 3 4 5 6; do
    [ -s raw/$W.jsonl ] && break
    M=${MODELS[$(( (attempt-1) % ${#MODELS[@]} ))]}
    echo "$(date '+%F %T') $W attempt $attempt model $M" >> logs/LANES.txt
    ./run_k.sh "$W" "$M" "$FILES"
    [ -s raw/$W.jsonl ] || /bin/sleep $((attempt*90))
  done
  echo "$(date '+%F %T') $W FINAL lines=$(wc -l < raw/$W.jsonl 2>/dev/null || echo 0)" >> logs/LANES.txt
done
