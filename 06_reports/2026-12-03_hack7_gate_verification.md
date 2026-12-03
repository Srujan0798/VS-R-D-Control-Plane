# Hack7 South gate — L1 verification (VV-2026-12-03-003), 3 Dec 2026 ~10:55 IST

**Verdict: PASS, 16 of 16.** South's Hack7 build is accepted. Its core, version 0.1.0, goes to RAG-RL and Medical.

## What L1 re-ran itself
- **The full gate.** I ran `run_gate.py`, with its output going to the L1 scratchpad, not the South repo. 15 checks passed and 1 failed (G05). This matches South's return exactly.
- **The core tarball.** The command `shasum -a 256 -c hack7-core-0.1.0.tar.gz.sha256` returned OK, with sha256 `0e0b34387b1b7f9dc2f458562725756452f015a392eaf540e3ae103844ac2b56`.
- **The seal.** `seal_core.py core --verify` reported OK for 49 files. VERSION is 0.1.0 and the TREE hash is `bc927b68a695b6e3dbfb4969a60746ac5acf9c519bbb5f3ef1147aba40bdc8a1`.
- **The adapter tree.** Its hash is `aa0cf1bb159d38889f308cbd870b1e36b6ecc3c1176c59675f81ff6eb033bb11`, as South reported.
- **The tarball contents, unpacked and compared with the core folder.** The 49 files are identical. The only difference is that `core.sha256` (the seal file) is missing from the tarball. With it copied in, the purity check passes and the seal verifies. The adoption packets now say to copy the seal in.

## G05: the A1–A7 archives
- **Why it failed:** `~/Desktop/RWX - Blast Radius/` was removed around 04:18 on 3 Dec. Before that it had been backed up to `github.com/Srujan0798/RWX-Blast-Radius-` (last push 2026-12-02 22:48Z) and the sessions exported to `~/Documents/RWX-Session-Archive` (04:14–04:17). Neither South nor L1 removed it.
- **What L1 restored:** L1 downloaded all seven `research/extracted/BUILDATHON_PHASE1_SUBMISSION/AGENT_A{1..7}_PHASE1_FINAL.zip` from that repo into `02_memory/sources/rwx_a1a7/`, read-only, with `SHA256SUMS.txt`.
- **Result:** the sha256 and byte size match the values recorded in Phase 0 (`a1a7_reference.json`) for all seven. So G05's intent, that the archives match their recorded hashes, is met, and no check was weakened.
- **Follow-up (South):** have `check_a1a7.py` accept the restored location as an alternate path, keeping the recorded hashes unchanged, so the gate runner shows 16 of 16.

## Notes passed on, not blocking
- Ship `core.sha256` inside the next core tarball.
- The Vinay draft calls Qwen3-VL "free for us to sell". The 4B repo has no LICENSE file (Apache-2.0 appears in the metadata only), so soften that line.
- `harness/pre_lv5/program/state/OCR_PAUSED` still exists even though VV-005 lifted the pause.
- Six repo test failures predate this work. Their fixes are waiting for approval (VV-L27).
- AGENTS.md conflicts with the packets in three places (Vinay reporting, `-m`, PASTES). They are listed only, not edited.

## Dispatched
- `04_dispatch/outbox/RR-2026-12-03-003.json` → `ragrl-7d`.
- `04_dispatch/outbox/MD-2026-12-03-003.json` → `med-dataset-d4`.

Both carry the verified pin. Adoption runs alongside each project's backlog, which keeps going.
