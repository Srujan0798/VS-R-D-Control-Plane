#!/bin/bash
set -u
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K" || exit 1
LANE_PID=${1:?usage: finish_c.sh <existing-call-lane-pid>}
MODELS="nvidia/moonshotai/kimi-k3.1-pro,nvidia/nvidia/nemotron-3-ultra-550b-a55b,nvidia/mistralai/mistral-large-4-1t-a52b,zai-coding-plan/glm-5.4,minimax-coding-plan/MiniMax-M3.1-Flash"
CALLS=(call_2026-11-04_2107 call_2026-11-04_2208 call_2026-11-11_2306 call_2026-11-13_1615 call_2026-11-14_1847 call_2026-11-17_0726 call_2026-11-17_0743 call_2026-11-28_2305 call_2026-11-29_1534)
valid_call() {
  python3 -I -c 'import json,sys; data=json.load(open(sys.argv[1], encoding="utf-8")); assert isinstance(data, dict)' "calls/$1.json" >/dev/null 2>&1 && [ -s "calls/$1.md" ]
}
while kill -0 "$LANE_PID" 2>/dev/null; do /bin/sleep 60; done
for C in "${CALLS[@]}"; do
  if ! valid_call "$C"; then
    STAMP=$(date '+%Y%m%d_%H%M%S')
    [ ! -e "calls/$C.json" ] || mv "calls/$C.json" "calls/$C.${STAMP}_recovery_incomplete.json"
    [ ! -e "calls/$C.md" ] || mv "calls/$C.md" "calls/$C.${STAMP}_recovery_incomplete.md"
    ./lane_c_now.sh "$MODELS" "$C" || exit 1
  fi
  valid_call "$C" || { echo "$(date '+%F %T') C9 BLOCKED missing or invalid $C" >> logs/LANES_C.txt; exit 1; }
done
python3 -I qcheck_calls.py "${CALLS[@]}" > logs/C_QCHECK_FINAL.txt 2>&1 || exit 1
./run_c9.sh
