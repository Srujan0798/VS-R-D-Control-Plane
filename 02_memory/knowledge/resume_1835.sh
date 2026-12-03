#!/bin/bash
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K"
T=$(date -j -f '%Y-%m-%d %H:%M' '2026-12-03 18:35' +%s); N=$(date +%s); [ $T -gt $N ] && /bin/sleep $((T-N))
echo "$(date '+%F %T') RESUME after provider caps" >> logs/LANES.txt
G=zai-coding-plan/glm-5.4; X=minimax-coding-plan/MiniMax-M3.1-Flash
if ! pgrep -f '^/bin/bash ./lane.sh .* K3 K6$' >/dev/null && { [ ! -s raw/K3.jsonl ] || [ ! -s raw/K6.jsonl ]; }; then
  ./lane.sh "$G,$X" K3 K6 &
fi
/bin/sleep 5
if ! pgrep -f '^/bin/bash ./lane_c(_now)?.sh' >/dev/null; then
  ./lane_c.sh "$G,$X" call_2026-11-13_1615 call_2026-11-29_1534 call_2026-11-28_2305 call_2026-11-04_2208 call_2026-11-04_2107 &
  ./lane_c.sh "$X,$G" call_2026-11-14_1847 call_2026-11-17_0743 call_2026-11-17_0726 call_2026-11-11_2306 &
fi
wait
