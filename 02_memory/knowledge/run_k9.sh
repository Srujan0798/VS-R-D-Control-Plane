#!/bin/bash
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K" || exit 1
MODELS=(opencode/deepseek-v4.1-flash-free nvidia/mistralai/mistral-large-4-1t-a52b nvidia/moonshotai/kimi-k3.1-pro nvidia/nvidia/nemotron-3-ultra-550b-a55b nvidia/mistralai/mistral-large-4-1t-a52b zai-coding-plan/glm-5.4 minimax-coding-plan/MiniMax-M3.1-Flash)
OUTS=(DECISIONS.md COMMITMENTS.md REQUESTS_AND_CONCERNS.md RESOURCES.md PEOPLE_AND_RELATIONS.md VINAY_WORKING_STYLE.md TIMELINE.md PROJECT_VV.md PROJECT_RR.md PROJECT_MD.md CROSS_PROJECT.md OPEN_QUESTIONS.md 00_INDEX.md)
P="You are worker K9. Read PROTOCOL_EXTRACTION.md, especially the merge step and safety rules. Read raw/K1.jsonl through raw/K8.jsonl and raw/K10.jsonl if it exists, plus raw/QUOTE_CHECK.txt. Produce every merge output named in the protocol in this folder. Drop every object whose quote failed or whose drop row says PHONE; never reproduce a phone number or credential. Include the supplemental phone-export attachment events and new 3 Dec messages from K10. Deduplicate repeated extraction objects conservatively without losing distinct evidence. Keep superseded decisions visible as required. Write each output in small append chunks, never one oversized tool call. Do not edit inputs, raw JSONL, protocols, calls, scripts or other files. No web. Finish with DONE K9 files=13."
for attempt in 1 2 3 4 5 6; do
  missing=0; for F in "${OUTS[@]}"; do [ -s "$F" ] || missing=1; done; [ "$missing" -eq 0 ] && break
  M=${MODELS[$(( (attempt-1) % ${#MODELS[@]} ))]}
  echo "$(date '+%F %T') K9 attempt $attempt model $M" >> logs/LANES.txt
  timeout 5400 opencode run -m "$M" --dir "$K" "$P" > logs/K9.log 2>&1
  missing=0; for F in "${OUTS[@]}"; do [ -s "$F" ] || missing=1; done
  [ "$missing" -eq 0 ] || /bin/sleep $((attempt*90))
done
missing=0; for F in "${OUTS[@]}"; do [ -s "$F" ] || { echo "missing $F"; missing=1; }; done
[ "$missing" -eq 0 ] && echo "$(date '+%F %T') K9 FINAL files=13" >> logs/LANES.txt
exit "$missing"
