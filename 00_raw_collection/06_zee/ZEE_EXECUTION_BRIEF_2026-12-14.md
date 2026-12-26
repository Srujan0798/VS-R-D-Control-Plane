# ZEE EXECUTION BRIEF — VERIFIED GROUND TRUTH (2026-12-14, L2)

**Supersedes the "DECLARED GAPS" section of `00_raw_collection/06_zee/raw.md` for items 3, 4, 5.**
Those three gaps were false blockers. They were measured against `localhost` on the Mac, not VaultStack.
Every fact below was verified by L2 with a live command on 2026-12-14. Do not re-assert the old blockers.

---

## 1. VAULTSTACK GPU — VERIFIED WORKING (was falsely declared blocked)

**Access (verified, working):**
```
ssh -i ~/.ssh/vinay_ocr_rsa -o StrictHostKeyChecking=no srujan@100.105.243.101
```
- Hostname: `vaultstackai` · Tailscale IP `100.105.243.101` · tailnet `tailscalevaultstackai@`
- **User is `srujan`, NOT `srujansai`.** `srujansai@` fails with `Permission denied (publickey)`.
- Ping verified: 2/2 packets, 0% loss, ~229 ms avg.

**Hardware (verified):**
| Item | Value |
|---|---|
| GPU | NVIDIA GeForce RTX 5090 Laptop GPU |
| VRAM | 24,463 MiB (~24 GB) |
| Driver | 595.112.07 — **the 2026-12-08 driver/library mismatch is RESOLVED** |
| Kernel | 7.0.0-34-generic |
| Disk `/` | 1.2T total, 1007G used, **74G free** (was 23G on 2026-12-08 — improved) |
| Python | 3.12.3 · torch 2.14.1+cu130 · `torch.cuda.is_available() == True` |

**Ollama (verified, serving):**
- Binary `/usr/local/bin/ollama`; `http://localhost:11434/api/tags` responds.
- **`qwen2.5vl:7b` IS PULLED** (6.0 GB, digest `5ced39dfa4ba`). The "no models pulled" gap is FALSE.
- Also present: qwen3:8b, qwen2.5:14b, qwen3.6-27b-64k, gpt-oss:20b, gemma2:9b, bge-m3, nemotron-nano/mini, llama3.2, qwen2.5-coder:7b.

**GPU is SHARED with Nilesh (live, verified):**
```
1247765  3748 MiB  /home/nilesh/embed-venv/bin/python
1247768  1870 MiB  /home/nilesh/asr-venv/bin/python
```
~5.6 GB of 24 GB is in use by Nilesh's embed + ASR processes. **~18 GB is free.**
Do not kill his processes. Budget VRAM accordingly; `OLLAMA_MAX_LOADED_MODELS=1` is set.

**Missing Python libs on VaultStack (must be installed in a ZEE venv):**
`fitz` (PyMuPDF), `paddleocr`, `docling`, `open_clip`, `whisper`, `transformers`, `faiss` — all **absent**.
`torch` is present. Create a dedicated venv, e.g. `~/zee-venv`. Do not pollute Nilesh's venvs.

---

## 2. THEME B IS NOT BLOCKED ON NILESH'S REPO (was falsely declared blocked)

**Nilesh, verbatim, 2026-12-14 12:52 call:**
> "you can build it in particularly for now separately only. ... **You have to make it a separate project now.**"

> "I am more focusing on the right part of the video part which I am."
> "I will be doing, I won't be doing just in a narrow part. I will be doing in a wider range."
> Nilesh: **"You can do whatever you want."**

**Owner directive (Srujan, 2026-12-14):** Nilesh said build it **separately**. We build our own complete
pipeline first. Only after our side is done do we ask for his repo to merge. **Do not request his repo as a
prerequisite. Do not block on it.**

**What Srujan owns on Theme B (Vinay's ask, verbatim):**
> "we will put up a emotion level tagging of all those things. Yeah. And whatever like work that not work we
> will tag them as well."

> "So, we need to find, extract all things possible from the video. Create their embeddings, create their
> tagging. And index them."

**So Theme B scope = our own end-to-end video finder + a WIDER MODEL SWEEP for accuracy + emotion-level
tagging as a first-class index field.** Nilesh's architecture is the reference to match, not a dependency:

| Stage | Nilesh's approach (reference) |
|---|---|
| Frames | split video into frames |
| Caption | Qwen 2.5 VL describes each frame → text |
| Text embed | text model embeds the caption |
| Visual embed | SigLIP2 embeds the frame |
| Dialogue | Whisper ASR |
| Fusion | RRF over streams → final clips |
| Retrieval | **< 1 second** (already achieved by Nilesh) |

Our job is to beat his accuracy on a wider model range while keeping retrieval sub-second, and to add
emotion tagging. Retrieval target stays `< 1s`.

---

## 3. THEME A — CURRENT MEASURED STATE (do not overclaim)

Built at `/Users/srujansai/Desktop/ZEE/contract_ocr/backend/`. Mac-local run, 12 unique contracts.

**Direct-text (9 samples): 77/112 = 68.8% FOUND · 35 NOT_PRESENT · 0 UNCERTAIN · 0 hallucinations**

| Attribute | Found | Rate |
|---|---|---|
| term_of_agreement, territory, permitted_languages, license_fees_payment_tranches, exclusivity, kind_of_licensed_rights | 8/8 | **100%** |
| dubbing_rights, subtitling_rights | 7/8 | 88% |
| excluded_territory, specific_restrictions | 5/8 | 62% |
| name_of_sub_licensee | 4/8 | 50% |
| yt_channels | 1/8 | 12% |
| **holdback, excluded_rights** | **0/8** | **0%** |

**Scanned (3 samples):** Qwen VL works but ~2–3 min/page on the Mac. A 22-page scan = 45+ min.
**This is the reason to move to VaultStack.** Re-run scanned extraction on the 5090.

**Priority for Theme A (highest value first):**
1. `holdback` and `excluded_rights` at **0%** — these are named in Nilesh's own quote ("what is the holdback amount").
2. `yt_channels` at 12%.
3. Scanned-path throughput on GPU.
4. Exact page + bbox location for every value (Nilesh: "not only just the PDF but it should go to the exact page or location").

**UI is explicitly DEFERRED.** Nilesh WhatsApp 13:04: "dont focus on ui part because we will do it later."
Extraction accuracy + exact source location FIRST.

---

## 4. STACK CONSTRAINTS (Nilesh — NON-NEGOTIABLE)

| Constraint | Source |
|---|---|
| Frontend React + TypeScript only | "so that on merging we will not have any conflicts" |
| Backend Python only | same quote |
| Separate project — no Second Brain merge | "You have to make it a separate project now" |
| Must run on VaultStack (demo happens there) | "Because we have to show to the client on this Valtstack PC" |
| Must fit current VaultStack VRAM | "we can't exceed that" |

## 5. HARD GATES

| Gate | Enforcement |
|---|---|
| Never invent an attribute value | `NOT_PRESENT` with evidence is the correct answer |
| Every value carries page + bbox + confidence + method | Legal team verifies manually |
| No agent → Vinay, no agent → Zee/Nilesh contact | L2 routes all external comms |
| G-PHI closed | No patient data in ZEE or the control plane |
| Do not kill Nilesh's GPU processes | Shared box |

---

## 6. WHAT SRUJAN OWES VINAY (from the 11:47 call — NOT ZEE work, tracked separately)

1. **Medical audio variant 2** — variant 1 sent 2026-12-07; Vinay confirmed non-receipt of the voice samples.
2. **mediaCell company list (CSV)** — Vinay: "you share me those samples and the list of companies that you
   have already filled out ... That are medical and media stuff."

Both are real deliverables, not summary documents. Vinay is the CEO — he needs the actual files.

---

## 7. CORRECTED GAP LIST

| Old gap | Status |
|---|---|
| ~~Nilesh's repo blocks Theme B~~ | **FALSE** — build separately; merge later |
| ~~VaultStack GPU not provisioned~~ | **FALSE** — RTX 5090 online, SSH verified |
| ~~Ollama models not pulled~~ | **FALSE** — qwen2.5vl:7b live |
| Zee's actual video library not provided | **TRUE** — use public source videos for now |
| Missing Python libs on VaultStack | **TRUE** — build a ZEE venv |
| Media selling company list | **TRUE** — Srujan owes Vinay |
| Medical audio variant 2 | **TRUE** — Srujan owes Vinay |
