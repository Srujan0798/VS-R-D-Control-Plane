#!/bin/bash
# usage: run_k.sh <WORKER> <model> "<file list>"
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"
W=$1; M=$2; FILES=$3
P="You are worker $W. Read PROTOCOL_EXTRACTION.md in this folder and follow it exactly. Your inputs (read ALL of them fully, every line): $FILES. Write raw/$W.jsonl and raw/${W}_digest.md. IMPORTANT, OUTPUT SIZE: never write the whole JSONL in one tool call. Process the input in chunks of about 80 lines; after each chunk, APPEND at most 15 objects to raw/$W.jsonl with a bash heredoc (cat >> raw/$W.jsonl <<'EOJ' ... EOJ), one JSON object per line, then continue with the next chunk. Keep each object short. Write the digest last, also under 600 words. Use only unquoted relative paths in bash append commands. If Write or Edit is denied, do not retry it: use the allowed cat heredoc append form. Do not read other inputs, do not edit any other file, do not browse the web. Finish by printing DONE $W objects=<n>."
cd "$K" && timeout 5400 opencode run -m "$M" --dir "$K" "$P" > "logs/$W.log" 2>&1; echo "$(date '+%F %T') $W rc=$? lines=$(wc -l < raw/$W.jsonl 2>/dev/null)" >> logs/LEDGER.txt
