# VS-RDCP execution status — 8 December 2026

## Bottom line

**Not everything is complete.** The external email package is verified and ready for Srujan's review, but RAG-RL production coverage is limited, Medical is not a completed/released dataset, and Vault Vision has no real trained/evaluated checkpoint. No agent sends anything.

| Workstream | What is actually complete | What is not complete / current gate |
|---|---|---|
| RAG-RL | Sealed RR-024 evidence pack and working Reliance demonstration; engine 9/9 and keys 12/12 preserved; 42/260 independently measured in a sidecar | Production coverage remains **22/260**. **42/260 is unadopted sidecar evidence**, not production completion. Srujan must decide whether to adopt it. The 60+ target is not achieved. |
| Medical Dataset | Four current staged samples have zero measured residual; MD-024 silence measurements, current DOCX/register and C1b/C2 checks verified | **Not a completed/released dataset.** Independent virgin detector gate FAILED: 6/206 gold spans leaked. Human ear-check, corrected-replacement decision and full-dataset consent remain open. Original pre-packet DOCX is not preserved; MD-D remains blocked. |
| Vault Vision | Clean 300/300/21 SOP, worked samples, process video, 44/44 replay and CPU checkpoint sidecar tests; archived RSA identity now authenticates over SSH | No real training or evaluated checkpoint. GPU remains unusable because of NVIDIA kernel/user-space driver mismatch; root disk is 98% full (~23 GB free). Admin repair plus fresh preflight is required. |
| External package | `VINAY_EMAIL_PACKAGE_2026-12-07.zip`: 11,773,347 B, sha `f6228e1b…`; CRC clean, manifest 11/11, all content checks pass | Owner review/send still required. The package is not proof that all projects are complete. |

## GPU access — fresh check at 2026-12-08 14:37 IST

- `tailscale status`: `vaultstackai` at `100.105.243.101` is active. The preserved WhatsApp access instructions identify the intended RSA 4096 credential; using `~/.ssh/vinay_ocr_rsa` now succeeds as user `srujan`. The earlier `Permission denied (publickey)` check used the wrong default identity.
- Authentication is fixed, but the GPU is **not usable**: loaded kernel module `595.99.02` versus installed module/user-space library `595.112.07` / `595.112` causes `Failed to initialize NVML: Driver/library version mismatch`.
- Root filesystem `/dev/nvme0n1p7` is **98% full**, about **23 GB free**. RAM is 62 GiB total/54 GiB available; this does not clear the GPU/storage gates.
- Checked Python 3.12.3 has `torch`, but `transformers`, `datasets`, `accelerate`, `trl`, `peft` and `flash_attn` are absent in that interpreter. `nvtop` and `git` exist; `uv` was not found.
- Required action: a server admin must resolve the driver mismatch (driver reload/reboot after update at admin discretion) and free/allocate sufficient storage, requested as at least 80 GB. Then rerun read-only `nvidia-smi`, storage and dependency preflight. No install, process kill, reboot, cleanup, download or training was performed.

## Canonical package structure

- External payload folder: `VINAY_EMAIL_PACKAGE/`
- External ZIP for Srujan: `VINAY_EMAIL_PACKAGE_2026-12-07.zip`
- Owner-review staging and include/hold checklist: `SEND_TO_VINAY/`
- Historical internal archive, not for Vinay: `_staging_2026-12-07/internal_archive_pre_md024.zip`
- Superseded external ZIP: `_staging_2026-12-07/VINAY_EMAIL_PACKAGE_2026-12-07.pre_md024.zip`

Two stale control-plane artefacts were corrected: the owner-review email text now matches canonical `aae72559…`, and the RAG-RL manifest now matches final RR-024 `231b0ba8…`. Root `MANIFEST.sha256` was regenerated and passes 41/41.

## Variant cleanup in progress

- `RR-2026-12-08-025`: **COMPLETE.** 38 variants inventoried; one current set established from sealed RR-024; three generated DOCX files quarantined reversibly with matching hashes; RR-D phase 1 8/8 and phase 2 12/12 + 3/3 moves verified; freeze 9/9 + 12/12 unchanged. Production remains 22/260, sidecar 42/260 unadopted.
- `MD-2026-12-08-025`: **COMPLETE with carried release blockers.** 124 items inventoried, one current staged set verified (four WAVs, build-4 DOCX, register, sidecar); three generated reports quarantined reversibly with matching hashes. Medical remains NOT COMPLETE: detector gate failed and human review/full-dataset consent remain open.
- `VV-2026-12-08-032`: **COMPLETE with GPU/model-base blockers.** 181 variants inventoried; one current local-demo set verified; four generated superseded variants quarantined reversibly with matching hashes; VV-D 11/11 checks pass. No training/checkpoint claim; Qwen3-VL-4B smoke versus 2B pilot base remains UNRESOLVED. SSH now authenticates with the archived RSA key, but NVIDIA driver mismatch and storage still block GPU use.

Every lane must inventory before moving, establish one current set from sealed evidence, quarantine only generated superseded variants with before/after hashes, and preserve all raw sources, experiments, audio, models and returns. No evidence deletion, new experiments, training, external messages or coverage adoption is authorized by cleanup.

## Next actions in order

1. Ask the server admin to resolve the NVIDIA `595.99.02` kernel versus `595.112` user-space mismatch and free/allocate at least 80 GB; then rerun read-only remote preflight. SSH authentication itself is now working. No training claim until all gates pass.
2. Decide whether RAG-RL's 42/260 sidecar result may be adopted. Until then report 22/260 in force and 42/260 sidecar separately.
3. Complete Medical human review, decide on corrected replacements and full-dataset consent, and address the independent detector gate before any broader dataset claim.
4. Review `VINAY_EMAIL_PACKAGE_2026-12-07.zip`; Srujan alone decides whether to send it.
5. All three consolidation returns are independently verified. A shared L1 packet-authoring defect (one missing `fanout_required` brace in RR-025/MD-025/VV-032) was repaired without changing task content; all three returns were re-issued with corrected packet hashes and re-seal history. No further consolidation is pending.
