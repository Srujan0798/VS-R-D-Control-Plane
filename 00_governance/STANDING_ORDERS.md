# STANDING ORDERS: everything Srujan has told L1, consolidated
Version 1, 3 Dec 2026 13:40 IST. Read this first in every L1 session; it is my working input. Update it, don't rewrite it, whenever Srujan adds or corrects something. Sources: the L1 conversation of 2–3 Dec and the files cited here.

## A. Who and what
- **L1 (me), VS-PORTFOLIO-ORCHESTRATOR.** This control plane. I steer three Level-0 Claude project leads. My session name changes on restart; it is now `vs-r-d-cp-66`.
- **L0 sessions.** Their names change on restart, so find them with ListAgents by prefix:

  | Prefix | Project | Path | Was |
  |---|---|---|---|
  | `south-*` | Vault Vision / South / Vajrastra, Indic OCR (VV) | ~/Desktop/South | south-3d, now south-db |
  | `ragrl-*` | RAG-RL, financial due diligence (RR) | ~/Desktop/RAGRL | ragrl-7d, now ragrl-41 |
  | `med-dataset-*` | Medical Dataset, Bengali medical audio (MD) | ~/Desktop/Med Dataset | med-dataset-d4, now med-dataset-c3 |

- **L-1 OpenCode workers.** They do all the labour.
- **Authoritative build order:** `08_prompts/FINAL_VS_RDCP_HANDOFF.md`. South builds Hack7 first (M1–M7, F8–F9, dual layer, A1–A7, P01–P12, keeping the 30 plugins). Only after L1 verifies South's gate do RAG-RL and Medical adopt the core.
- **Vinay** (Vinay Gahlot) leads business at Vault Stack. Srujan is the technical lead on all three projects.

## B. Srujan's orders (do these without asking again)
1. **Continuous, automated, never idle.** All three projects keep working. L1 never sits waiting.
   - After a usage-limit pause, resume every project at once.
   - The fallback cron resumes any project with no STATUS line for 90 minutes.
   - Every L0 arms its own self-wake.
   - Every worker chain retries with backoff and model fallback, so one 429 never ends a chain. *(2 Dec; 3 Dec 03:45: "don't stop"; 3 Dec 11:00: "don't hang or don't lag")*
2. **Claude only plans, writes protocols, checks and monitors. OpenCode workers do the labour.** This applies to L1 and every L0. Claude's own reads stay small: tails, greps, hashes. *(3 Dec 11:00. The Claude sessions have stopped 3 times on the usage limit.)*
3. **Providers** (on 3 Dec 15:15 the coding plans were capped and NVIDIA was timing out; free fallbacks that worked: opencode deepseek-v4.1-flash-free, mimo-v2.6-flash-free, hy4-flash-free, openrouter nemotron-3-ultra:free; never for patient data):
   - MiniMax coding plan (limited).
   - NVIDIA free models, about 7–8 parallel in total, split South 3 / RAG-RL 2 / Medical 2.
   - GLM z.ai coding plan (`glm-5.4`) for reasoning and review.
   - Never more than 1–2 parallel runs per provider from L1, because 5 parallel GLM runs hit the rate limit.
4. **Ingest everything and turn it into work.** That means the WhatsApp export, every call recording (transcribed, all stored), the pasted chats, every link, every document and every access Vinay gave. Each Vinay ask, concern, suggestion and resource becomes a ledger row and a packet. *(3 Dec 03:10, 03:45, 11:00)*
5. **Extract once, finalised.** Turn the originals into ordered decision memory (decisions, relations, next steps per project and across projects), so nobody has to go back to the originals. This is Protocol K, `02_memory/knowledge/`. *(3 Dec 11:00)*
6. **Act like Srujan.** Reply and decide the way he would.
   - Vinay wants short, plain updates in Srujan's own words ("we/our"). Srujan reads every one before it is sent.
   - The `minus1rc-uni` agent writes in his register.
7. **Don't re-ask what is decided.** All of these are already yes:
   - "Everything is yes" and "download everything what all we could" *(3 Dec ~04:00)*.
   - The OCR pause is lifted *(03:45; done 11:06)*.
   - Shared-password rotation is not to be worried about.
   - Medical W3.5/W4 have their go *(11:05)*.
   - Hugging Face downloads for Hack7 and development are approved, as long as each goes into a manifest and unneeded ones are removed afterwards *(11:00)*.
   - G-DL is OPEN *(~04:00)*.
8. **A durable, self-improving harness** that is not bound to a session, aims for world-class level, and that future projects inherit (VV-006: rules become core code, a task suite measuring pass^k, cost and interventions, intake of outside ideas).
9. **Keep things in order.** The root folder holds only the handoff, the control plane and `_originals_received_2026-12-03/`. Everything sits in a clear order.
10. **Vinay update this evening (3 Dec).** Drafts only. Srujan reads them and sends them himself. *(Srujan: "today evening ... 12 to 16 hours".)*
11. **Use everything available:** the charts/chats, links, Drive, calls. Do not skip sources. *(11:00: "there are many sources ... not just to skip all".)*

## C. Hard limits (they stay even under "everything is yes")
- **Patient audio and text never leave this Mac (G-PHI CLOSED).** No patient-level data enters the control plane; returns carry aggregates and hashes only.
- **Agents never message Vinay.** Anything for him is a draft for Srujan.
- **Confidentiality** (Vinay, 28 Nov): nothing from Vault Stack is used outside Vault Stack (Machina included).
- **Credentials are never copied anywhere, and never sent to workers.** The chat given to workers is redacted (32 lines withheld).
- **No git push. No rm** (move aside instead). Do not delete chats, models, datasets or the OpenCode database. Disk cleanup is not this session's job.
- **No permission laundering.** If a peer's permission system needs Srujan in its own window, tell Srujan the exact words to type. If my own tool is denied, stop and tell Srujan; don't route around it.
- **Never present unverified work as done.** rc=0 with an empty file is not done. Verify by re-running commands, not by reading logs.

## D. Status at 13:40, 3 Dec
**Done and verified**
- Control-plane bootstrap; sources kept read-only with hashes.
- 9 calls transcribed locally (mlx-whisper), plus 3 provided transcripts.
- WhatsApp history ingested into `VINAY_LEDGER.md` (37 project rows and 8 portfolio rows); `LINKS_REGISTER.csv` (34 links).
- South's Hack7 gate: 16/16, VERIFIED (`06_reports/2026-12-03_hack7_gate_verification.md`).
  - Core 0.1.0 (TREE bc927b68), then core 0.1.1 (TREE da6b0749, tarball sha 3369c53e, seal included), both verified.
  - The A1–A7 archives were restored from GitHub into `02_memory/sources/rwx_a1a7` (7/7 sha256 match).
- Adoption packets RR-003 and MD-003 sent once each and acknowledged.
- The machine-wide heavy-job rule (`~/.vs-rdcp/heavy.lock`, free memory ≥ 25%, ≤ 4 threads).
- Bodhan made dev-only (VV-L14). The OCR pause file moved aside.
- RR-002 return VERIFIED against its criteria: not reproduced, 0.409 vs 0.96. RR-001, RR-004, MD-001, VV-001 and VV-002 completed.
- Vinay's LinkedIn short links resolved (`02_memory/LINKS_RESOLVED.csv`).
- All three Vinay drafts are in `05_returns/*/UPDATE_FOR_VINAY_2026-12-03.md`.

**In progress (workers)**
- Protocol K: K8 done (198/198 quotes verbatim). K1–K7 are rerunning in two lanes with the patched append-in-batches prompt. Next: K9 merge, then the L1 quote check.
- South: E1 (VV-L27 test fixes), H1 (akshara experiment, VV-L07), F1 (guarded downloader); core 0.1.2 with Medical's two core bugs fixed (`{ROOT}` quoting, the `two_key` shell=True).
- RAG-RL: RR-003 adapter (A3); F1b3; RR-005.
- Medical: W3.5 (redaction fix), W4 (reviewer), W1 (MD-003 adapter).

**Waiting on Srujan (only he can do these)**
- ~~Type `yes, download the 12 P3a issuers` in the `ragrl-*` window.~~ DONE by Srujan 13:38; P3a running.
- Re-export the WhatsApp chat with "Attach Media", to bring the 11 documents that are not on this Mac.
- Open the 5 restricted Drive items in the account Vinay shared them to: the 9 Sep slides, the 1 Oct, 15 Oct and 12 Nov docs, and the 16 Oct file.
- Read and send the Vinay update this evening.

- South VV-L27: 2 remaining test fixes need (a) the missing level2/training_assets/v3 folder and (b) where the Laya ECE 0.3250 number came from. Also L09 (methodology doc) and L13 (slide-rule deck) need files that are not on this Mac.
- DECIDE: whether free hosted models (OpenCode Zen *-free, OpenRouter :free) may read Vinay/Vault Stack material (they may log or train on it; Vinay's 28 Nov rule is that nothing leaves Vault Stack). Until Srujan decides, South uses them only for generic code and public research. L1 moved its extraction lanes off free hosted models at 15:17; NVIDIA is the approved confidential-extraction route, with coding-plan providers subject to their caps.

**Open portfolio items, raised but not blocking**
- The offer-letter status.
- A weekly 30-minute sync with Vinay.
- RAG-RL C1–C3 approvals at Phase 3.
- Vinay's two extra issuer folders.
- The GitHub repo `RWX-Blast-Radius-` is public.

## E. What I got wrong, so I don't repeat it
1. I explained context instead of turning Vinay items into work.
2. I re-asked things Srujan had already decided.
3. I did labour on Claude: manual reading, big Drive-connector searches, long scripts. Workers should have done it.
4. I launched 5 GLM workers in parallel and hit the rate limit. I counted rc=0 as done when the files were empty.
5. I missed project stalls for hours (03:42–08:11, and 11:00–13:12), because I waited for notices instead of checking.
6. I guessed times instead of running `date`.
7. After the restart I messaged sessions by their old names.

## F. My loop, every turn
1. Run `date`. Read this file's sections B–D.
2. Check the STATUS tails of all three projects, plus the K lanes. Resume anything idle for 90 minutes or more.
3. Verify new returns against their criteria with cheap commands. Log each in `delivery_log.jsonl` and commit locally.
4. Turn new Srujan input into orders here (section B), and turn new Vinay material into ledger rows and packets.
5. Give labour to workers through contracts. Never sit waiting.
6. Report to Srujan briefly: what changed, what needs him (exact words to type), what's next.

## G. Access Srujan has given
- **Providers:** MiniMax CP, NVIDIA free key, GLM z.ai CP (OpenCode).
- **Hugging Face downloads** (with a manifest).
- **`gh`** for his own GitHub repos.
- **Local whisper.** The Google Drive connector, which sees his Gmail account only. Chrome, whose signed-in accounts are all denied Vinay's restricted items.
- **Cross-session messaging** to the L0 leads.
- **The run_in_background self-wake and the session cron** (job f62515fd, every 2 hours at :17).

## H. Added 3 Dec ~13:50 (Srujan)
12. **The control plane does not store project files.** Files Vinay shared (Drive downloads, WhatsApp media) go into the relevant project folder (South / RAGRL / Med Dataset), in an `_inbox_from_L1/` folder with a note to that lead. The control plane keeps hashes and an index only.
13. **The Downloads round-trip.** Srujan downloads Vinay's links into ~/Downloads. L1 hash-compares each file against the project folders:
    - If an identical copy already exists in a project, move the Downloads copy to Trash. Srujan approved this; use Trash, not rm.
    - If it is new, move it into the relevant project's `_inbox_from_L1/` and tell that lead.
14. **A new WhatsApp export from his phone, with media, is coming to ~/Downloads.** It replaces the laptop export, which lacked media. Process the new messages from Vinay and every attachment.
15. **Calls are the richest source.** Each call becomes a JSON file of actionable findings, add-ons, checks, friction and relationship signals (Protocol C, `02_memory/knowledge/calls/`). Learn from them how Vinay works: he is not technical and does not want automated result dumps.

## I. Added 3 Dec 16:19 (L1 recovery)
- The phone WhatsApp export arrived at 13:47 and is now processed. Original ZIP sha `367c5d6c` is preserved in `_originals_received_2026-12-03/`; chat sha `88295c21` is immutable in `02_memory/sources/whatsapp/`. Four duplicate attachments were skipped, five new RAG-RL files went to `RAGRL/_inbox_from_L1/`, and two personal/PF images stayed only in the archive. New rows: RR-L13, RR-L14, PF-L09. RR-006 is written but not notified: this L1 toolset has no cross-session messaging.
- K3 and C29 first stalled on the OpenCode deny glob `* /*`, which also matched allowed relative append commands. That rule was removed; a second denial showed that quoted relative append paths and absolute-path Write/Edit also needed explicit narrow allows. Those allows are now limited to `raw/` and `calls/`; external-directory and traversal denies remain. Unquoted relative C29 appends are verified working. K3's 16-line fragment contains invalid JSON and duplicates, is preserved as `raw/K3.20261203_1622_partial.jsonl`, and is not a completed extraction. Stalled outputs are preserved with suffix `20261203_1600_stalled`; the earlier delivery-log claim that C29 was done was false and has an append-only correction.
- `finish_k.sh` is armed with parse-and-dictionary validation: after the existing K3/K6 lane it recovers any missing or invalid K3/K6 output, runs K10, rewrites the final quote+phone+credential drop list, and only then runs K9. `finish_c.sh` similarly recovers incomplete call JSON/Markdown pairs before creating checked JSON and running C9. `qcheck_calls.py` strips transcript timestamp markers before matching and reproduces C13's known 80/84 quote result (80/82 dict items plus 2 participants) with the stricter safety filter.
- K9 must drop any object with a failed quote or a phone/credential anywhere in its fields. Do not merge unchecked call JSON or stalled/test files.

## I. Added 3 Dec 18:1x (Srujan)
16. **Never ask Srujan for permission or decisions he already gave.** Every model and provider is approved, free tiers included ("Use whatever their access, use them to the end"). Answer open questions from his earlier messages, the chats and the calls. The hard limits in section C still hold. Nothing illegal, ever: his words "hack someone's accounts" are frustration, not an order.
17. **Focus today (3 Dec evening): RAG-RL only.** South and Medical are paused.
18. **Data packs, sent once.** Each project gets, IN its own folder (`<project>/_L1_PACK/`), a complete pack: every Vinay decision, request, resource and commitment with sources; results so far; next actions; and the Vinay reporting guide. After that, L1 sends only decisions and next-best actions, never data again. L0s must never need to come back to L1 for data.
19. **Reports go Vinay's way.** Vinay receives Word (.docx) and Excel (.xlsx), never markdown. Results come as real examples from his own checklist, with the filing page and the exact sentence. He is a non-technical founder/CEO with an MBA. Updates are plain, short, measured, and in his format (VINAY_REPORTING_GUIDE.md). No raw AI-generated protocol output reaches him.
20. **Kimi made things worse and is out.** Claude L0 sessions lead. RR-007's line naming Kimi as lead is void. When another tool (Kimi, Grok, a Codex-like interim L1) acted while L1 was stopped, absorb its record and correct it; do not repeat its work.

## J. Added 3 Dec 22:47 (Srujan)
21. **Resume and complete all three projects.** This supersedes item 17's RAG-RL-only pause. South and Medical may resume. New Kimi sessions may serve as project leads and assign OpenCode workers; do not displace a healthy existing lead merely to change tools. RAG-RL's Kimi lead exited on quota, and its live Claude lead already holds the board, so no second RAG-RL boss is launched.
22. **No additional source/data access is needed.** Each project's sources and instructions are already in its own local folder. Shared filesystem delivery is sufficient; no git push or access grant is required.
23. **Free hosted models are approved for confidential Vault Stack material.** This closes the old provider decision in section D. Patient audio, patient text and real derived patient outputs still never leave this Mac.
24. **Session interruption is permitted when needed to continue stalled work.** Inspect live state first and avoid duplicate bosses/workers. Earlier session-approval and acknowledgement blockers are resolved.
25. **The remaining human-only reporting step is unchanged:** Srujan personally reads and sends `06_reports/2026-12-03_evening_update_draft.md` and any project files he chooses. Agents do not message Vinay.
