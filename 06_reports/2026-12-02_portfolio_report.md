# Portfolio report — 2026-12-02 (bootstrap + call 2026-11-29)

Source: `02_memory/sources/Vinay_Gahlot_07976828201__20261129153435.json`, sha256 `5eddab67…cc05`. Event: `02_memory/events/2026-11-29_call_vinay_001.json` (30 items). The transcript has no speaker labels, so attributions are inferred.

## Routing
| Project | Result | Packet |
|---|---|---|
| RAG-RL | DISPATCH | RR-2026-12-02-002 (reproduce the intern's method; accuracy objective) + RR-001 audit (accepted) |
| Medical | DISPATCH | MD-2026-12-02-002 (main update: PII blanking; gates G-DL, real run) + MD-001 (VERIFIED) |
| Vault Vision | DISPATCH | VV-2026-12-02-002 (Bodhan licence, candidates, landscape) + VV-001 Phase 0 (accepted) |

## Decisions for Srujan
1. Priority: is RAG-RL accuracy P0, given banks and the 1-2 month sale forecast?
2. Medical G-DL: local offline ASR/VAD to find PII in audio (hosted ASR stays forbidden).
3. Medical: are the 4 raw files Vinay's samples? Data-owner authority and delivery terms?
4. Vault Vision: the Bodhan-replication licence decision after the analysis lands; where is Vinay's Bodhan/Qwen research?
5. South snapshot: an external drive for the untracked big binaries?
6. OCR pause: South has been paused by your order since 13 Nov. The 29 Nov call says the OCR work continues. Does that lift the pause? Until you say so, VV-002 stays research only.
7. South AGENTS.md "Vinay is a peer, not a boss" vs the call's working relationship: update or keep?

## Not routed / portfolio only
Vinay to create a group with three chats; Vinay owns commercial; 1-2 month build target, formalization unspecified (recorded, not interpreted); remote work confirmed; "bhasanit" unclear; dataset line may later go beyond medical (hypothesis).

## Update 2026-12-03 00:20 — South Phase 0 VERIFIED
Return `05_returns/vault_vision/VV-2026-12-02-001_return.md`; plan `South/harness/hack7_phase0_2026-12-02/PHASE1_PLAN.md` (AWAITING SRUJAN APPROVAL).
Key findings: A1-A7 not in South (only RWX 'reconstruction' archives, no one-to-one protocols); P01-P12 only in RWX; M1 GAP; M2/M5/M6/M7/F8/F9 PARTIAL; 30-plugin audit conflicts with the 29 Oct owner lock; 138 untracked binaries (16.1 GB) are hash-only.
Phase 1 decisions for Srujan: A1-A7 option (a/b/c); plugin lock vs audit; external drive; AGENTS.md conflicts; freeze lift for harness/hack7/ + one PASTES block; OCR pause stays.
