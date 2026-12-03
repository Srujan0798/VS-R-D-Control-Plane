#!/bin/bash
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K" || exit 1
MODELS=(nvidia/moonshotai/kimi-k3.1-pro nvidia/nvidia/nemotron-3-ultra-550b-a55b nvidia/mistralai/mistral-large-4-1t-a52b zai-coding-plan/glm-5.4 minimax-coding-plan/MiniMax-M3.1-Flash)
P="You are worker C9. Read PROTOCOL_CALLS.md synthesis section and safety rules. Read only these checked inputs: calls/call_2026-11-04_2107.checked.json, calls/call_2026-11-04_2208.checked.json, calls/call_2026-11-11_2306.checked.json, calls/call_2026-11-13_1615.checked.json, calls/call_2026-11-14_1847.checked.json, calls/call_2026-11-17_0726.checked.json, calls/call_2026-11-17_0743.checked.json, calls/call_2026-11-28_2305.checked.json, calls/call_2026-11-29_1534.checked.json. Also read calls/CALLS_QUOTE_CHECK.json for drop counts. Write calls/CALLS_SYNTHESIS.md exactly as the protocol requires: how Vinay works and decides, recurring requests, recurring friction and what to do differently, what he values in an update, and one consolidated ordered action list per project and portfolio with call_id and ts citations. Do not use unchecked or stalled JSON, test files, or old incomplete outputs. Deduplicate conservatively and distinguish measured status from requests. Write in small append chunks. Do not edit any other file. No web. Finish with DONE C9."
for attempt in 1 2 3 4 5 6; do
  [ -s calls/CALLS_SYNTHESIS.md ] && break
  M=${MODELS[$(( (attempt-1) % ${#MODELS[@]} ))]}
  echo "$(date '+%F %T') C9 attempt $attempt model $M" >> logs/LANES_C.txt
  timeout 5400 opencode run -m "$M" --dir "$K" "$P" > logs/C9.log 2>&1
  [ -s calls/CALLS_SYNTHESIS.md ] || /bin/sleep $((attempt*90))
done
[ -s calls/CALLS_SYNTHESIS.md ] && echo "$(date '+%F %T') C9 FINAL synthesis=present" >> logs/LANES_C.txt
[ -s calls/CALLS_SYNTHESIS.md ]
