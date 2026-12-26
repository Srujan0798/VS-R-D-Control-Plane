#!/bin/bash
# L1-B INDEPENDENT VERIFICATION — THEME B (Video RAG / Video Finder) demo path
# Written by THEME-B-L1 on 2026-12-21/22 IST. Independent of L0-B's own capture.
# Every line of output below is evidence for one claim in
#   05_returns/zee/L1_THEME_B_CONTROL_COMPLETION_2026-12-21.json
# NOT a project-code script. It only reads state and runs read-only probes.
set -u

PUB="${TB_PUBLIC_URL:-https://5e34-2401-4900-88e1-8a8a-994e-4f1e-40c5-f34c.ngrok-free.app}"
OUT="${TB_EVIDENCE_DIR:-/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/evidence_l1_theme_b_2026-12-21}"
SOCK="/tmp/zee-tunnel-18102.sock"
SSH="ssh -S $SOCK -o BatchMode=yes srujan@100.105.243.101"

mkdir -p "$OUT"
LOG="$OUT/l1_verify_output.txt"
: > "$LOG"

say(){ echo "$@" | tee -a "$LOG"; }
stamp(){ date "+%Y-%m-%dT%H:%M:%S%z"; }

say "=== L1-B INDEPENDENT VERIFICATION $(stamp) ==="
say "public_url=$PUB"
say ""

say "--- C1 ngrok process ---"
pgrep -fl ngrok | tee -a "$LOG"
say ""
say "--- C2 ngrok api tunnel state ---"
curl -s http://127.0.0.1:4040/api/tunnels \
 | python3 -c "import sys,json;d=json.load(sys.stdin);[print(t.get('name'),t.get('public_url'),t.get('proto'),t.get('config',{}).get('addr')) for t in d.get('tunnels',[])]" \
 | tee -a "$LOG"
say ""
say "--- C3 ssh tunnel process (local 18102 -> PC 8102) ---"
ps aux | grep -E "ssh .*18102|ssh .*8102" | grep -v grep | tee -a "$LOG"
say ""
say "--- C4 local listener 18102 ---"
lsof -nP -iTCP:18102 -sTCP:LISTEN | tee -a "$LOG"
say ""
say "--- C5 public root HTTP ---"
curl -s -o "$OUT/pub_root.html" -w "http_code=%{http_code} bytes=%{size_download} time=%{time_total}\n" "$PUB/" | tee -a "$LOG"
say ""
say "--- C6 public /api/health ---"
curl -s -o "$OUT/pub_api_health.json" -w "http_code=%{http_code} bytes=%{size_download} time=%{time_total}\n" "$PUB/api/health" | tee -a "$LOG"
say ""
say "--- C7 public /healthz ---"
curl -s -o "$OUT/pub_healthz.json" -w "http_code=%{http_code}\n" "$PUB/healthz" | tee -a "$LOG"
cat "$OUT/pub_healthz.json" | tee -a "$LOG"; say ""

say "--- C8 public frontend assets ---"
for a in /assets/index-DG4JCJGK.js /assets/index-6ZqGqeVy.css; do
  curl -s -o "$OUT/$(basename "$a")" -w "$a http_code=%{http_code} bytes=%{size_download} type=%{content_type}\n" "$PUB$a" | tee -a "$LOG"
done
say ""

say "--- C9 end-to-end queries THROUGH THE PUBLIC URL (>=3, distinct) ---"
i=0
for q in "girl with sword fighting dragon" "sad robot in the rain" "bunny eating a carrot" "a person walking in a forest" "tears of steel robot"; do
  i=$((i+1))
  curl -s -G --data-urlencode "q=$q" -o "$OUT/pub_query_${i}.json" \
       -w "q$i [$q] http_code=%{http_code} time=%{time_total}\n" "$PUB/api/search" | tee -a "$LOG"
done
say ""

say "--- C10 query result digest (rank / video / timestamp / fused score) ---"
for j in "$OUT"/pub_query_*.json; do
python3 - "$j" <<'PY' | tee -a "$LOG"
import json,sys
f=sys.argv[1]
d=json.load(open(f))
print(f"  [{f.split('/')[-1]}] query={d.get('query')!r} route={d.get('route',{}).get('router_label')} count={d.get('result_count')}")
for r in d.get('results',[])[:5]:
    loc=r.get('locator',{}) or {}
    print(f"     rank{r.get('rank')} {r.get('id')} t={r.get('start')}-{r.get('end')} play={r.get('play_start')}-{r.get('play_end')} "
          f"fused={r.get('scores',{}).get('fused')} clip={r.get('clip_url')} evid={r.get('evidence')}")
PY
done
say ""

say "--- C11 error / failure paths on the PUBLIC url ---"
curl -s -w " http_code=%{http_code}\n" "$PUB/api/search" | tee -a "$LOG"
curl -s -w " http_code=%{http_code}\n" "$PUB/api/does_not_exist" | tee -a "$LOG"
curl -s -o /dev/null -w "bad_frame http_code=%{http_code}\n" "$PUB/api/frame/nope:000001.jpg" | tee -a "$LOG"
curl -s -G --data-urlencode "q=zzzqqqxyzzy nothing here at all" -o "$OUT/pub_query_gibberish.json" \
     -w "gibberish http_code=%{http_code}\n" "$PUB/api/search" | tee -a "$LOG"
python3 -c "
import json;d=json.load(open('$OUT/pub_query_gibberish.json'))
print('  gibberish result_count =',d.get('result_count'),' (top1:',(d.get('results') or [{}])[0].get('id'),')')" | tee -a "$LOG"
say ""

say "--- C12 media assets through the PUBLIC url ---"
curl -s -o "$OUT/pub_frame_sintel_000028.jpg" -w "frame http_code=%{http_code} bytes=%{size_download} type=%{content_type}\n" "$PUB/api/frame/sintel:000028.jpg" | tee -a "$LOG"
curl -s -r 0-2047 -o "$OUT/pub_clip_range.bin" -w "clip_range http_code=%{http_code} bytes=%{size_download} type=%{content_type}\n" "$PUB/api/video/sintel.mp4" | tee -a "$LOG"
curl -s -o "$OUT/pub_video_sintel.mp4" -w "clip_full http_code=%{http_code} bytes=%{size_download} type=%{content_type}\n" "$PUB/api/video/sintel.mp4" | tee -a "$LOG"
say ""

say "--- C13 PC service state (ssh via control socket) ---"
$SSH "ps -p 3239419 -o pid,etime,command" 2>&1 | tee -a "$LOG"
$SSH "ss -lntp 2>/dev/null | grep 8102" 2>&1 | tee -a "$LOG"
say ""
say "--- C14 PC code sha256 (sealed build id) ---"
$SSH "cd /home/srujan/zee-video-finder/app/video_finder && sha256sum backend/hosting_app.py backend/hosting_ranker.py backend/hosting_app_check.py" 2>&1 | tee -a "$LOG"
say ""
say "--- C15 PC index db sha256 (accepted index) ---"
$SSH "sha256sum /home/srujan/zee-video-finder/data/video_index.sqlite3" 2>&1 | tee -a "$LOG"
say ""
say "--- C16 LOCAL baseline artefacts (must be unchanged) ---"
for f in \
  "/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b_hosting/baseline/BASELINE_PIN.json" \
  "/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b_hosting/evidence/wave3/ranking_regression_deployed_bcb21a57_vs_baseline.json" ; do
  [ -f "$f" ] && sha256sum "$f" | tee -a "$LOG"
done
say ""
say "=== END L1-B VERIFICATION $(stamp) ==="
