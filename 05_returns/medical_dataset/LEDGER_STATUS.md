# LEDGER_STATUS — Medical Dataset (rows MD-L01..L03)

VS-MEDICAL-DATA-LEAD, refreshed 2026-12-03 10:4x. Paths are relative to `/Users/srujansai/Desktop/Med Dataset` unless absolute. Statuses are measured on disk; aggregates only, no patient content.

| row | Vinay item | status | evidence (path) | gap / next |
|---|---|---|---|---|
| MD-L01 | 29 Oct: air-gapped model deployment on CPU for healthcare | IN-PROGRESS (as a design constraint) | `harness/DEID_DESIGN.md` §6: offline, pinned, CPU-friendly. Model and VAD run in a network-denied sandbox (`harness/safe_run.sh`); faster-whisper-large-v3 pinned + hashed (`harness/evidence/G-DL/`) | GAP: target model type unknown (question in the update draft). G-TRAIN closed |
| MD-L02 | 29 Nov: remove PII by blanking before fine-tuning; datasets for frontier companies; CPU fine-tune idea | IN-PROGRESS | Audio blanking (`blank.py`, L1) VERIFIED; ffmpeg cross-check VERIFIED; text redaction (`redact_text.py`, L2) CONDITIONAL: own sets recall 1.0, held-out v1 (36 lines) ID 0.905, LOC 0/1, 2 leaks | Next: W3.5 rule fix + leak-gated test (board ACTIVE, runner waits for Srujan's go), then W4.3 fresh held-out v2 gate (≥100 lines), then W3.3 L3 speech test (heavy, under lock), then W3.4 real run + human review. CPU fine-tune: NOT-STARTED (G-TRAIN) |
| MD-L03 | 1 Dec: make the Drive samples ready for model training; check the pre-processing | IN-PROGRESS | Drive vs disk 4/4 MATCH (`harness/evidence/MD-2026-12-03-004/drive_match.csv`); QC + 16 kHz conversion VERIFIED; manifest + splits on synthetic VERIFIED (8/8 defects rejected, 0 recordings across splits, FLAC lossless 54/54) | Next: VAD segmentation on real files comes with W3.3/W3.4. Speaker labels need gated pyannote (B18, owner decision) |

Gates: G-DL OPEN (Srujan 3 Dec ~04:00). G-PHI CLOSED. G-TRAIN CLOSED. Nothing counts as de-identified until held-out v2 passes (recall ≥ 0.98 PHONE/ID/CONTACT, 0 leaks) and a human check is signed. Backlog: `harness/BACKLOG.md`.
