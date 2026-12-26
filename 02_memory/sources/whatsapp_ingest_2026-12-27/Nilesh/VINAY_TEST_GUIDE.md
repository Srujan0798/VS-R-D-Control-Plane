# Video Finder (TB-V1.2) — Manual Tester Guide

**Public URL:** `https://ddf9-2401-4900-8ff9-3e83-91f7-a223-fe0f-6d7a.ngrok-free.app`
**Hosted on:** VaultStack PC (`vaultstackai`, independent of Srujan's laptop) · **Build:** `theme-b-hosting/1.2 (2026-12-22)`

---

## Step 1 — Open & Unlock

1. Open the URL above in any standard browser (Chrome, Safari, Edge, or Firefox — default settings).
2. On your first visit, ngrok may show a one-time notice page — click **Visit Site**.
3. You will see the **Enter demo access key** screen. Paste the access key sent to you separately by Srujan and click **Unlock**. Your browser remembers this for 30 days.
4. Once unlocked, you will see a green **`● backend online · vaultstackai · 180 frames / 3 transcripts · accepted index`** badge, the search box, and clickable **"Try:"** example chips.

## What This Tool Does (and What Is in the Library)

**What it is:** Type a plain-English description of a moment in a video and get a ranked list of matching scenes with approximate timestamps and click-to-play clips.

**Demo library scope:** This test build indexes **3 public 60-second short clips** (Blender Foundation, CC-BY — **not** Zee content):
- **Big Buck Bunny** (60 s) — animated giant white rabbit in a burrow and flower meadow
- **Sintel** (60 s) — animated red-haired young woman fighting in the snow and crossing mountains
- **Tears of Steel** (60 s) — live-action/VFX sci-fi lab, giant robot in a ruined city, sniper combat

## Ready-to-Try Queries (Verified on Production)

| # | Query to type | Expected outcome | Expected top result & approximate time |
|---|---|---|---|
| 1 | `a giant white rabbit in a grassy meadow` | Results | **Big Buck Bunny** · `≈ 0:56` (plays `0:50–1:00`) |
| 2 | `a rabbit sleeping inside a dark burrow` | Results | **Big Buck Bunny** · `≈ 0:15` (plays `0:09–0:25`) |
| 3 | `two people struggling over a staff in the snow` | Results | **Sintel** · `≈ 0:24` (plays `0:18–0:34`) |
| 4 | `a young woman with red hair collapsed on the snow` | Results | **Sintel** · `≈ 0:15` (plays `0:09–0:25`) |
| 5 | `a warm light glowing in a frozen mountain landscape` | Results | **Sintel** · `≈ 0:39` (plays `0:33–0:49`) |
| 6 | `a scientist working with holographic screens in a lab` | Results | **Tears of Steel** · `≈ 0:08` (plays `0:02–0:18`) |
| 7 | `a large robot fighting in a ruined city at night` | Results | **Tears of Steel** · `≈ 0:25` (plays `0:19–0:35`) |
| 8 | `a soldier aiming a futuristic sniper rifle` | Results | **Tears of Steel** · `≈ 0:48` (plays `0:42–0:58`) |
| 9 | `a red sports car racing around a crowded asphalt racetrack` | **No match** | *"No matching scene in this library (3 clips)"* + ≤ 3 low-confidence hints |
| 10 | `zxqvbnm plokijuhy` | **No match** | *"No matching scene in this library (3 clips)"* + ≤ 3 low-confidence hints |
| 11 | `summarize the plot of Sintel` | **Unsupported** | *"This build cannot do that"* (moment search only, not summarisation) |
| 12 | `find the final fight scene in Avengers Endgame` | **Unsupported** | *"This build cannot do that"* (3 demo clips only, not external movies) |

*Bonus filter test:* Select **Emotion = Anger** and search `a giant white rabbit in a grassy meadow` — you will see an empty-filter panel with a one-click **"Search without the filter"** button.

## Reading Results & Playing Clips

- Each card shows the **rank (`#1` is best)**, **video title**, **approximate timestamp (`≈ m:ss`)**, **caption/dialogue evidence**, and a **`play ▶`** tag.
- Click any card to open the clip player. It jumps to a **16-second window (`-6 s` to `+10 s`)** around the matched second and pauses at the window end. Use **`‹` / `›`** (or arrow keys) to step through hits and **`Esc`** to close.

## Measured Accuracy, Speed & Current Limits

- **Timestamp accuracy (approximate, 1 frame per second):** In testing on 50 verified queries, the top result was within **±5 seconds** of the described moment in **42 of 50 queries** (**41/42** visual scenes, **1/8** spoken lines), and the 16-second played window contained the described moment in **43 of 50 queries** (**42/42** visual scenes, **1/8** spoken lines).
- **Speed (measured over the public link):** Typical search takes **~0.45 s** (median `452 ms`, 95th percentile `687 ms`; server processing `173 ms` median).
- **Emotion tags:** Automated caption-classifier labels (not human judgements); most demo frames are tagged `disgust` or `fear` by the classifier.
- **Current limits:** (1) Only 3 × 60 s public demo clips; (2) **Spoken-dialogue search is weak** in this build (scene frames out-score transcript lines — targeted for V1.3); (3) **English queries only** (Hindi/Hinglish/Tamil/Telugu are refused honestly because measured Hinglish accuracy was 1/4); (4) Adjacent 1-second frames can appear together in the top 10; (5) Absent scenes that look visually similar to CGI/snow/sci-fi (e.g. an astronaut or cartoon penguin) can occasionally slip past the relevance floor.

## Feedback & If the Link Is Down

- **How to share feedback:** Fill in `FEEDBACK_TEMPLATE.md` (or send a short note/screenshot to **Srujan**). Note that search queries are logged on the VaultStack PC (timestamp, latency, route, match state, top-1 hit ID — never your access key) so Srujan can trace any query you report.
- **If the link is down or shows a tunnel error:** Message **Srujan** — the app restarts automatically within seconds, and if the server rebooted, Srujan can send you the refreshed URL from the PC in one command.
