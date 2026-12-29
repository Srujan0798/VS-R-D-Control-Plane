# L2 Message-History Backfill Index — Z Team 2 / ZEE Theme B / Video RAG
**L2 backfill for owner concern O-1254 (raw.md:93265)** — `VS-L2-ORCHESTRATOR`, read-only.
**Date written:** 2026-12-29. **Purpose:** record which backup tiers were actually read, how many messages/records each held, the earliest and latest dated owner message about Z Team 2 / ZEE Theme B found in each tier, file sizes and sha256 for cited sources, and every gap stated as NOT_FOUND or NOT_READ.

**Source of truth for counts/hashes:** each figure below comes from a command run in this session (`wc -c`, `sha256sum`, `grep`, directory listings). Nothing is projected.

---

## 1. Tiers actually read (content-level or grepped) — with counts

| # | Tier | Source | Read mode | Messages/records held | Earliest dated owner message about Z Team 2 | Latest dated owner message about Z Team 2 | Size / sha256 |
|---|---|---|---|---|---|---|---|
| 1 | Tier 1 | `raw.md` | content-level (owner-input extraction + grep) | 1254 O-* concerns total; 16 verified concern IDs about this subject (+ duplicate-text groups) | O-0568, 2026-12-11 12:45:56 IST | O-1254, 2026-12-29 ~14:00 IST | 7,814,623 B / `01716feb4ed2f74fa7bb254aa68b60d0a33936e492397096dd48b1c0e04d5c89` |
| 2 | Tier 1 | `raw_refined.md` | index cross-check | 568 owner inputs indexed once (no new owner wording) | — | — | 360,867 B / `1a44bb814d988852eb6b8dcd80396612e15983fef3574a9b9ef04566ce5c2016` |
| 3 | Tier 1 | `raw_v1_backup_2026-12-10.md` | full grep | 28,509 lines; 0 "zee" matches; 17 "video" matches (all Vault Vision/mediaCell licensing — NOT ZEE Theme B) | NOT_FOUND | NOT_FOUND | 1,837,562 B / `4bc93ef650ab836748cecdc9775b0b581b3d678f953e0257d089079ddcc11112` |
| 4 | Tier 1 | `00_SOURCE_VAULT/OWNER_CONCERNS_RAW_APPEND_2026-12-27.md` | full read | 145 lines; Video Finder P0 / ZEE OCR P1 + Video Finder Production Contract (27 Dec) | 2026-12-27 | 2026-12-27 | 28,480 B / `3473992187b1ec9691cbf5d35ff1e93902b8b209832337cdb59b0c3ab2746c6f` |
| 5 | Tier 1 | `attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt` | full read | today's task verbatim | 2026-12-29 ~14:00 IST | 2026-12-29 ~14:00 IST | 13,161 B / `d224d3729f799aadba47cd71d07b792a4d66697cb925346b9c1eff84f89eaf9b` |
| 6 | Tier 1 | `attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-27_O-1250.txt` | full read | Theme A & Theme B confirmation | 2026-12-27 14:26:54 IST | 2026-12-27 14:26:54 IST | 3,273 B / `2becc5952aff8f1192997fb5f655c448c81acceefb4f8348bf26d745126b20c6` |
| 7 | Tier 1 | `OWNER_CONCERN_INDEX_2026-12-17.jsonl` | structured index read | 1,040 lines; 45 zee/video/theme-b/nilesh index hits (cross-referenced by ID only) | — | — | 1,487,364 B / `f77c7676a8c85ccc33c4c0ad9135cafa3acb603081d6df89d86569061787e68d` |
| 8 | Tier 1 | `attachments/00_ATTACHMENTS_INDEX.md` | index read | attachment inventory; no new owner wording | — | — | 5,444 B / `1440e17864166cebdb13f2af7e11c3c9ffed3976af213e2fb1748bf29012ad61` |
| 9 | Tier 2 | `orca_export_2026-12-27` | grep only (file-name + hit-count scan) | 14 MD exports, 17,745,171 B total; 13 exports matched zee/theme-b/video-finder/video-rag/nilesh (e.g. `3379bd1b-a508-453d-9b53-693557dd4e03.md` = 1503 hits; `c5b9ae67...` = 217; `fd4a865a...` = 201; `70995e6a...` = 209; `fb29f8d6...` = 176; `006baeee...` = 75; `8b26229a...` = 52; `e4f3e3e4...` = 19; `41b13239...` = 19; `3559511a...` = 17; `a2bf2e93...` = 6) | NOT_MEASURED (grep did not extract dated owner messages) | NOT_MEASURED | 17,745,171 B (14 exports) |
| 10 | Tier 3 | `paseo_export_2026-12-27` | grep only (transcript + scope index scan) | 2,009 scopes / 1,661 agents / 110 non-PHI transcripts / 49,947,117 B; multiple vs-l2-orchestrator transcripts and paseo-scope-675 (ZEE-THEME-B-L0 — Video Finder) matched | NOT_MEASURED (grep did not extract dated owner messages) | NOT_MEASURED | 49,947,117 B |
| 11 | Tier 5 | `chats/2026-12-23_vinay-gahlot-1to1/CHAT_HYBRID.md` | content read (relevant window) | 1,297 primary messages from 2026-09-08 (per audit); subject-relevant lines 1507–1687 (Vinay 14/12/26 5:34 pm; owner 14/12/26 10:52–10:55 pm; 23/12/26 2:17–2:21 pm) | 2026-12-14 5:34 pm (Vinay: "And have you connected with Nilesh?") | 2026-12-23 2:21 pm ("VINAY_TEST_GUIDE.md ... 12 verified queries") | 160,075 B / `adaedd8012cb76ba71bdbc0cec20ba9d920f35862df9d9f7edad666f452c6985` |
| 12 | Tier 5 | `chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md` | manifest/index read only | 163 messages (primary export); 5 Nilesh WhatsApp exports listed in `CHAT_VAULT_MANIFEST.json`; content NOT re-read for this subject in this pass | NOT_MEASURED | NOT_MEASURED | primary export 17,431 B / sha `c44f9020…` (per manifest) |
| 13 | Tier 5 | `calls/20_2026-12-14_1252_nilesh/CALL_HYBRID.md` | content read (Record 20) | 1 call record (Nilesh, 2026-12-14 12:52 IST); transcript 7,995 bytes; Nilesh scopes Contract OCR + Video RAG pipeline | 2026-12-14 12:52 IST | 2026-12-14 12:52 IST | 17,303 B / `8389a618d2487124ec6c0176865cf3e593d2b2f79735f7b46ae8c11c7ccd064f` |
| 14 | Tier 5 | `00_SOURCE_VAULT/calls/` (all 26 records) | grep for subject | 26 call records total; only Record 20 (Nilesh 2026-12-14) is about this subject | NOT_MEASURED | NOT_MEASURED | 4,501 lines / 27 record headers (per audit) |

---

## 2. Tiers NOT read for this subject (stated explicitly)

| Tier | Source | Reason NOT_READ | Size known? |
|---|---|---|---|
| Tier 4 | `02_memory/hermes_export_2026-12-27` | Not opened in this pass (132 files / 122 rules) | 132 files |
| Tier 4 | `/Users/srujansai/.local/share/opencode` | Binary `opencode.db` (2,156,503,040 B) + git pack objects; no plain-text owner messages extractable in this read-only text pass | 2.1 GB (binary) |
| Tier 4 | `/Users/srujansai/.claude/projects` | No ZEE project directory present; stores found (South, Media Second Brain, Med Dataset) concern other lanes | 356 files |
| Tier 4 | `/Users/srujansai/.gemini/antigravity-cli/brain` | 242 per-session JSON/message stores; no single ZEE-indexed owner text; not opened for this subject | 3 files / 842 subdirs |
| Tier 5 | `/Users/srujansai/Library/Mobile Documents` (iCloud Drive) | Top-level listed only; no Orca/Paseo/raw backup containers found (only unrelated `raw_generations.numbers`); audit: containers=34, matching=[] | 34 containers |

**Note on "messages/records held":** Tier 2 (orca_export) and Tier 3 (paseo_export) were grepped for subject keywords but dated owner messages were not extracted, so earliest/latest owner message is NOT_MEASURED for those tiers. Tier 5 Nilesh chat and iCloud are NOT_READ/NOT_MEASURED for the subject as noted.

---

## 3. Gaps

| Gap | Disposition |
|---|---|
| Harshal — no owner mention anywhere in Tier 1 (raw.md, raw_refined.md, raw_v1_backup, index jsonl) | NOT_FOUND |
| SceneSeek — no owner mention anywhere in Tier 1 | NOT_FOUND |
| `raw_v1_backup_2026-12-10.md` — ZEE Theme B video RAG content | NOT_FOUND (only generic "video" in Vault Vision/mediaCell context) |
| Tier 2/Tier 3 dated owner messages (earliest/latest) | NOT_MEASURED (grep-only; not extracted) |
| iCloud Orca/Paseo/raw backups | NOT_FOUND (none at top level) |
| Hermes export, opencode.db, claude projects (subject), antigravity brain (subject) | NOT_READ |
| MED-RX-05 prescription images inside WhatsApp ZIPs | deliberately NOT opened (G-PHI) |

---

## 4. Method note
- Every byte count and sha256 above was produced by `wc -c` / `sha256sum` in this session.
- Line numbers cited for `raw.md` are exact (owner-input blocks verified against `## O-xxxx` headers and `typed owner input.` / `~~~~text` delimiters).
- Duplicates sharing an identical `text sha256` are treated as one owner intent and cited once canonically.
- No credential-shaped strings or patient content are reproduced anywhere in this report.

---

## Pass 2 — Additional source-tier reads (content-level), 2026-12-29

Per the owner's follow-up, Tiers 2, 3, 4 (opencode.db), Tier 5 Nilesh 1:1, and Tier 4 hermes/antigravity were read content-level. Corrected entries below supersede the Pass 1 NOT_READ/NOT_MEASURED markings for these tiers. Existing Pass 1 tier rows are left unchanged; this section is the authoritative update.

### Corrected tier readings

| Tier | Source | Read mode | Owner subject messages | Count | Earliest dated owner message | Latest dated owner message | Size / sha256 |
|---|---|---|---|---|---|---|---|
| Tier 4 (corrected) | `/Users/srujansai/.local/share/opencode/opencode.db` | sqlite3 -readonly; message/part/session tables only (env_secret, credential, control_account, account NOT queried) | ZEE Theme B / video RAG | 0 | NOT_FOUND | NOT_FOUND | 2,156,503,040 B (binary); schema: message 14,757 / part 59,281 / session 202 |
| Tier 2 | `orca_export_2026-12-27` | 14 MD exports, full text | ZEE Theme B / video RAG (owner `[user]` blocks) | 0 | NOT_FOUND | NOT_MEASURED (timestamps stripped in lossy extraction) | 17,745,171 B |
| Tier 3 | `paseo_export_2026-12-27` | 110 non-PHI transcripts, full text | ZEE Theme B / video RAG (owner `### USER` blocks) | 0 | NOT_FOUND | NOT_FOUND | 49,947,117 B |
| Tier 4 | `hermes_export_2026-12-27` | 132 files (122 rules), scanned | ZEE Theme B / video RAG | 0 | NOT_FOUND | NOT_FOUND | 132 files |
| Tier 4 | `~/.gemini/antigravity-cli/brain` | 242 per-session JSON dirs, targeted scan | ZEE Theme B / video RAG (owner messages) | 0 | NOT_FOUND | NOT_FOUND | 242 session dirs |
| Tier 5 | `chats/2026-12-23_nilesh-1to1/CHAT_HYBRID.md` | primary export, content-level | ZEE Theme B / video RAG (owner "no need") | 22 | 2026-12-14 12:49 IST — "Vinay told me about these 2 new themes Ocr n' video part" (chat:48-49) | 2026-12-23 2:31 IST — both themes live on VaultStack PC (chat:204-212) | 17,431 B / `c44f9020…` |

### Notes on corrected tiers
- **opencode.db:** Pass 1 marked it NOT_READ (binary). It IS queryable read-only. Subject-term owner messages: zee=0, theme b=0, video finder=0, video rag=0, harshal=0, sceneseek=0, nilesh=1 (not subject-relevant), vinay=129 (tailscale/medical/South, NOT ZEE Theme B). Credential-shaped strings in message text (tailscale password, email, SSH public key) were redacted as [REDACTED] and not reproduced. `env_secret`, `credential`, `control_account`, `account` tables not queried.
- **orca_export:** 12 owner `[user]` blocks total across 14 files; 0 mention subject terms. Subject content present only in agent/tool bodies and raw.md embedded in the L2 session export (resolves to Tier 1 citations). Per-message timestamps stripped by lossy text-run extraction → earliest/latest NOT_MEASURED from Tier 2.
- **paseo_export:** 888 owner `### USER` blocks total across 110 transcripts; 0 mention subject terms. Subject content present only in agent/tool bodies. Earliest/latest = NOT_FOUND.
- **hermes_export:** scanned (MEMORY.md, USER.md, SOUL.md, AGENTS.md, 122 rules). MEMORY.md mentions Vinay (medical buyer) only; no ZEE Theme B/video RAG content. Corrected NOT_READ → READ (scan; 0 subject messages).
- **antigravity brain:** targeted scan. Session `c9cff15b-...` (2026-12-22) holds a harness SYSTEM_MESSAGE for "Worker C ... Theme B TB-V1.2 (§6, W3, W4)" referencing ZEE eval artifacts (`tb_v1.2_frozen_query_set.json`, `tb_v1.2_judged_labels.json`, `raw_sealed_pc_8102.json`) under `/Users/srujansai/Desktop/ZEE/outputs/l1b/tb_v1.2/eval/`. Session `3b780bff-...` (2026-12-09) is a RAG-RL/Vinay packet, not ZEE Theme B. These are agent/system content, NOT owner-authored messages. Format: per-session `.system_generated/logs/transcript.jsonl` (JSONL) + `.system_generated/steps/*/output.txt`. Owner subject messages: 0.

### Updated NOT_READ table
| Tier | Source | Reason NOT_READ |
|---|---|---|
| Tier 5 | iCloud `/Users/srujansai/Library/Mobile Documents` | Top-level listed only; no Orca/Paseo/raw backup containers found (only `raw_generations.numbers`, unrelated); 34 containers, 0 matching |

opencode.db, hermes_export, and antigravity brain are no longer NOT_READ (scanned/read above).

**No new distinct owner concern was found in Pass 2 outside Tier 1 raw.md.** All Pass 2 owner messages (Nilesh chat) echo concerns already logged in the ledger (O-0822/0826/0828, O-0846/0854/0882). Harshal and SceneSeek remain NOT_FOUND across all tiers read.

**Verbatim quote discipline:** all quoted fragments reproduced exactly as transcribed. No credentials or patient content reproduced.

