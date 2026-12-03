#!/bin/bash
# lane_c.sh "<model1,model2>" call1 call2 ...  -- waits for K lanes to finish, then runs Protocol C one call at a time with retry + model rotation
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K"
while pgrep -f 'lane.sh' >/dev/null; do /bin/sleep 120; done
IFS=',' read -ra MODELS <<< "$1"; shift
for C in "$@"; do
  for attempt in 1 2 3 4 5 6; do
    python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" "calls/$C.json" 2>/dev/null && [ -s "calls/$C.md" ] && break
    M=${MODELS[$(( (attempt-1) % ${#MODELS[@]} ))]}
    echo "$(date '+%F %T') C $C attempt $attempt model $M" >> logs/LANES_C.txt
    P="You are worker C for call $C. Read PROTOCOL_CALLS.md and follow it exactly. Input: inputs/calls_ts/$C.ts.txt (read every line). Write calls/$C.json and calls/$C.md. OUTPUT SIZE: never emit the whole JSON in one tool call; write it in several appends of at most ~40 lines each (bash heredoc cat >> calls/$C.json), then validate with: python3 -I validate_json.py calls/$C.json and fix if invalid. Use only unquoted relative paths in bash append commands. If Write or Edit is denied, do not retry it: use the allowed cat heredoc append form. Do not edit other files, no web. Finish with DONE C $C items=<n>."
    timeout 3600 opencode run -m "$M" --dir "$K" "$P" > "logs/C_$C.log" 2>&1
    python3 -I -c "import json,sys;json.load(open(sys.argv[1]))" "calls/$C.json" 2>/dev/null || /bin/sleep $((attempt*90))
  done
  echo "$(date '+%F %T') C $C FINAL json=$(python3 -I -c "import json,sys;print('ok')" 2>/dev/null; python3 -I -c "import json,sys;json.load(open(sys.argv[1]));print('valid')" "calls/$C.json" 2>/dev/null || echo invalid)" >> logs/LANES_C.txt
done
