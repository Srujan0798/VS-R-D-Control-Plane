#!/bin/bash
# usage: run_k.sh <WORKER> <model> "<file list>"
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"
W=$1; M=$2; FILES=$3
P="You are worker $W. Read PROTOCOL_EXTRACTION.md in this folder and follow it exactly. Your inputs (read ALL of them fully, every line): $FILES. Write raw/$W.jsonl and raw/${W}_digest.md. Work in chunks if a file is long; append to the JSONL as you go. Do not read other inputs, do not edit any other file, do not browse the web. Finish by printing DONE $W objects=<n>."
cd "$K" && timeout 5400 opencode run -m "$M" --dir "$K" "$P" > "logs/$W.log" 2>&1; echo "$(date '+%F %T') $W rc=$? lines=$(wc -l < raw/$W.jsonl 2>/dev/null)" >> logs/LEDGER.txt
