#!/bin/bash
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K"
./lane.sh "opencode/deepseek-v4.1-flash-free,zai-coding-plan/glm-5.4,nvidia/mistralai/mistral-large-4-1t-a52b,opencode/mimo-v2.6-flash-free" K6
n=$(python3 -I qcheck.py raw/K6.jsonl | grep -oE '[0-9]+ / [0-9]+'); echo "$(date '+%F %T') K6 redo qcheck $n" >> logs/LANES.txt
./run_k9.sh
