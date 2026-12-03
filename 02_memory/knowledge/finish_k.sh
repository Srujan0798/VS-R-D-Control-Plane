#!/bin/bash
set -u
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K" || exit 1
LANE_PID=${1:?usage: finish_k.sh <existing-K3-K6-lane-pid>}
MODELS="nvidia/moonshotai/kimi-k3.1-pro,nvidia/nvidia/nemotron-3-ultra-550b-a55b,nvidia/mistralai/mistral-large-4-1t-a52b,zai-coding-plan/glm-5.4,minimax-coding-plan/MiniMax-M3.1-Flash"
valid_jsonl() {
  [ -s "raw/$1.jsonl" ] && python3 -I -c 'import json,sys; rows=[json.loads(line) for line in open(sys.argv[1], encoding="utf-8") if line.strip()]; assert rows and all(isinstance(row, dict) for row in rows)' "raw/$1.jsonl" >/dev/null 2>&1
}
while kill -0 "$LANE_PID" 2>/dev/null; do /bin/sleep 60; done
for W in K3 K6 K10; do
  if [ -e "raw/$W.jsonl" ] && ! valid_jsonl "$W"; then
    mv "raw/$W.jsonl" "raw/$W.$(date '+%Y%m%d_%H%M%S')_invalid.jsonl"
  fi
  valid_jsonl "$W" || ./lane.sh "$MODELS" "$W" || exit 1
  valid_jsonl "$W" || { echo "$(date '+%F %T') K9 BLOCKED invalid raw/$W.jsonl" >> logs/LANES.txt; exit 1; }
done
for W in K1 K2 K3 K4 K5 K6 K7 K8 K10; do
  valid_jsonl "$W" || { echo "$(date '+%F %T') K9 BLOCKED invalid raw/$W.jsonl" >> logs/LANES.txt; exit 1; }
done
python3 -I qcheck.py raw/K1.jsonl raw/K2.jsonl raw/K3.jsonl raw/K4.jsonl raw/K5.jsonl raw/K6.jsonl raw/K7.jsonl raw/K8.jsonl raw/K10.jsonl > logs/QCHECK_FINAL.txt 2>&1 || exit 1
./run_k9.sh
