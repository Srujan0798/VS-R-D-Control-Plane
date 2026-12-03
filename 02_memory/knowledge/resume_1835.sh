#!/bin/bash
K="/Users/srujansai/Desktop/VS R&D CP/VaultStack-RD-Control-Plane/02_memory/knowledge"; cd "$K"
T=$(date -j -f '%Y-%m-%d %H:%M' '2026-12-03 18:35' +%s); N=$(date +%s); [ $T -gt $N ] && /bin/sleep $((T-N))
echo "$(date '+%F %T') RESUME after provider caps" >> logs/LANES.txt
G=zai-coding-plan/glm-5.4; X=minimax-coding-plan/MiniMax-M3.1-Flash
./lane.sh "$G,$X" K3 K6 &
/bin/sleep 5
./lane_c.sh "$G,$X" Vinay_Gahlot_07976828201__20261113161500 Vinay_Gahlot_07976828201__20261129153435 Vinay_Gahlot_00917976828201__20261128230507 Vinay_Gahlot_00917976828201__20261104220816 Vinay_Gahlot_00917976828201__20261104210731 &
./lane_c.sh "$X,$G" Vinay_Gahlot_07976828201__20261114184726 17-11-2026_07.43 17-11-2026_07.26 Vinay_Gahlot_07976828201__20261111230655 &
wait
