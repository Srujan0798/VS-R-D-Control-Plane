# LEDGER_STATUS — Medical Dataset (rows MD-L01..L03)

VS-MEDICAL-DATA-LEAD, 2026-12-03 (packet MD-2026-12-03-005). Paths are relative to `/Users/srujansai/Desktop/Med Dataset` unless absolute. Statuses are measured on disk; aggregates only, no patient content.

| row | Vinay item | status | evidence (path) | gap / next |
|---|---|---|---|---|
| MD-L01 | 29 Oct: air-gapped model deployment on CPU for healthcare | IN-PROGRESS (as a design constraint) | `harness/DEID_DESIGN.md` §6: offline, pinned, CPU-friendly (WAV/FLAC 16 kHz, no GPU step). Worker sandbox has no network (`harness/safe_run.sh`) | GAP: target model type unknown (open question in the update draft). No deployment work assigned; G-TRAIN closed |
| MD-L02 | 29 Nov: remove PII by blanking before fine-tuning; datasets for frontier companies; CPU fine-tune idea | IN-PROGRESS | Design: `harness/DEID_DESIGN.md` §1–5. Audio blanking `work/scripts/blank.py` + L1 synthetic test `work/scripts/test_l1.py`: VERIFIED by W4 and by an independent boss check (PII core zero 36/36, non-span bit-identical 12/12, 3 runs identical; `harness/STATUS.log`, 2026-12-03) | Next (W3.2): rule-based transcript redaction + L2 synthetic text test; ffmpeg timestamp blanking cross-checked against blank.py. Real-file run is gated (G-DL + Srujan). CPU fine-tune idea: NOT-STARTED (G-TRAIN closed) |
| MD-L03 | 1 Dec: make the Drive samples ready for model training; check the pre-processing | IN-PROGRESS | Drive vs disk 4/4 name+size MATCH, metadata only (`harness/evidence/MD-2026-12-03-004/drive_match.csv`). QC `work/qc/qc.csv` and 16 kHz mono conversion `work/manifests/wav16k_manifest.csv`: W1.1 VERIFIED (boss + W4). Pre-processing spec: `harness/DEID_DESIGN.md` §6 | Next (W1.2): manifest + splits implementation on synthetic data. GAP: segmentation and speaker labels need local VAD/diarization (G-DL) |

Gates: G-DL, G-PHI, G-TRAIN CLOSED. Backlog: `harness/BACKLOG.md`.
