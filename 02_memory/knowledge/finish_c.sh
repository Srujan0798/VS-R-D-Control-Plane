#!/bin/bash
set -u
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K" || exit 1
LANE_PID=${1:?usage: finish_c.sh <existing-call-lane-pid>}
CALLS=(call_2026-11-04_2107 call_2026-11-04_2208 call_2026-11-11_2306 call_2026-11-13_1615 call_2026-11-14_1847 call_2026-11-17_0726 call_2026-11-17_0743 call_2026-11-28_2305 call_2026-11-29_1534)
while kill -0 "$LANE_PID" 2>/dev/null; do /bin/sleep 60; done
for C in "${CALLS[@]}"; do
  python3 -I validate_json.py "calls/$C.json" >/dev/null 2>&1 && [ -s "calls/$C.md" ] || { echo "$(date '+%F %T') C9 BLOCKED missing or invalid $C" >> logs/LANES_C.txt; exit 1; }
done
python3 -I qcheck_calls.py "${CALLS[@]}" > logs/C_QCHECK_FINAL.txt 2>&1 || exit 1
./run_c9.sh
