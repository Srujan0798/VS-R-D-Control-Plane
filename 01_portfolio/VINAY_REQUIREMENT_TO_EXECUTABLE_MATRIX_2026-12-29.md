# WE-03 Vinay / CEO Requirement-to-Executable Matrix (2026-12-29)

- **Generated:** `2026-12-29T15:33:50+05:30`
- **Rule:** `O-1253` — a file or report existing is not completion; missing measurements remain `NOT_MEASURED`.
- **Total requirements traced:** `22` (`all_cited_paths_exist: true`, `0` missing paths)
- **State distribution:** `{"BLOCKED": 1, "IMPLEMENTED": 2, "INDEPENDENTLY_VERIFIED": 4, "NOT_MEASURED": 5, "NOT_STARTED": 1, "SOURCE_RECONSTRUCTED": 1, "TESTED": 8}`
- **JSON artifact:** `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/VINAY_REQUIREMENT_TO_EXECUTABLE_MATRIX_2026-12-29.json`

| ID | Lane | Category | State | Metric / Reality | Open Blocker |
|---|---|---|---|---|---|
| `REQ-TB-01` | ZEE Theme B (WE-09) | Architecture | `TESTED` | Fixture pipeline 5/5 stages PASS; full-film Hindi TV NOT MEASURED | No authorized rights-cleared Hindi TV serial episodes or independent gold labels. |
| `REQ-TB-02` | ZEE Theme B (WE-09) | Ingestion & Timestamps | `TESTED` | 4 local MP4 fixtures verified (1/12288 and 1/15360 time bases); 4 VISUAL_CACHE_HIT | Broadcast MXF/MKV multi-language audio/subtitle streams not tested. |
| `REQ-TB-03` | ZEE Theme B (WE-09) | Taxonomy & Filter Semantics | `INDEPENDENTLY_VERIFIED` | 100 queries / 77 facets / 20 per class verified; legacy 60->77 crosswalk unapproved | No approved 60-to-77 semantic crosswalk for legacy media labels (finding G-1). |
| `REQ-TB-04` | ZEE Theme B (WE-09) | Label & Graph Store | `TESTED` | 3/3 unit tests reported PASS; multi-hop narrative graph queued in V3 | No populated Hindi serial cast/character entity annotations. |
| `REQ-TB-05` | ZEE Theme B (WE-09) | Retrieval Latency (p95 < 800 ms) | `TESTED` | Fixture latency p95 PASS (0.170 ms warm / 0.334 ms cold in run_bench; 3.68/3.76 ms in hybrid_retrieval); visual_vector & quality NOT MEASURED | Two parallel bench scripts exist in V2-hybrid-p95-bench; full-scale corpus latency and quality NOT MEASURED. |
| `REQ-TB-06` | ZEE Theme B (WE-09) | Synopsis & Citations | `TESTED` | Canonical CLI 3/3 PASS (base 168-195 cp); V3 unifies longer citation rule + EDL/OTIO export | Editor OTIO/EDL cut-list export not yet built (assigned to V3-synopsis-200-fix-and-otio). |
| `REQ-TB-07` | ZEE Theme B (WE-09) | Client Exit Metric: Recall@10 | `NOT_MEASURED` | NOT MEASURED (O-1253) | No rights-cleared Hindi TV corpus and no independent human gold relevance set. |
| `REQ-TB-08` | ZEE Theme B (WE-09) | Client Exit Metric: Temporal IoU >= 0.7 | `NOT_MEASURED` | NOT MEASURED (O-1253) | No human-annotated Hindi TV temporal boundary gold set. |
| `REQ-TB-09` | ZEE Theme B (WE-09) | Client Exit Metric: Emotion IAA | `NOT_MEASURED` | NOT MEASURED (O-1253) | No human emotion annotation panel or IAA baseline. |
| `REQ-TB-10` | ZEE Theme B (WE-09) | Client Exit Metric: Indexing Cost / Source-Hour | `NOT_MEASURED` | NOT MEASURED (O-1253) | Shared GPU box vaultstackai overloaded (~99% snapshotted 2026-12-28); no approved indexing budget. |
| `REQ-TB-11` | ZEE Theme B (WE-09) | Client Exit Metric: Editor Task Time & Language Quality | `NOT_MEASURED` | NOT MEASURED (O-1253) | No editor study conducted; no Hindi/Hinglish broadcast audio evaluated. |
| `REQ-TB-12` | ZEE Theme B (WE-09) | Competitor Boundary (SceneSeek) | `SOURCE_RECONSTRUCTED` | Observable topology documented; internal schemas/evals permission-gated | /home/harshil and /home/nilesh are mode 0700; requires repo/read grant from owner/team. |
| `REQ-TB-13` | ZEE Theme B (WE-09) | Rights & G-PHI Hard Gate | `INDEPENDENTLY_VERIFIED` | gphi_ok=true (0 unpacked RX files in ZEE); duplicate ZIP quarantined unopened; retrieval-level hard pre-rank gate open for V3 | Retrieval-level hard pre-rank block not yet enforced outside integration CLI. |
| `REQ-TB-14` | ZEE Theme B (WE-09) | V3 Multimodal Local Pilot | `NOT_STARTED` | V3 contract drafted and mirrored; awaiting L0-B v3 dispatch & 6 --keep-open workers | V2 independent re-verification + V3 worker launch pending. |
| `REQ-TA-01` | ZEE Theme A (WE-11) | Contract OCR & Provenance | `TESTED` | Live prod TA-V1.3 on vaultstackai:8766; TA-V1.4 local only; 12 unique PDFs (not 14) | TA-V1.3->V1.4 cut-over owner-gated; draft rows 85/139 unsupported span history. |
| `REQ-TA-02` | ZEE Theme A (WE-11) | Client Gold & Vocabulary | `BLOCKED` | Human gold 0/168 (NOT MEASURED); TA-C1A12E9C9D313DD1.export.csv is own engine output, not gold | BLOCKED_ON_VINAY for type_of_rights vocabulary and independent human gold worksheet. |
| `REQ-P05-01` | Media Second Brain P05 (WE-12) | Schema & Verifier Discipline | `TESTED` | VERIFIER_V2.VERIFY.py 13/13 PASS (2026-12-27); D4/D5 raw 0 pass without adapter, 39/39 pass with adapter | Canonicalizers not wired natively into ingestion; no client PDF/data received. |
| `REQ-MC-01` | MediaCell P04 (WE-14) | Closeout Integrity & Send Gate | `INDEPENDENTLY_VERIFIED` | MANIFEST.sha256 1,244/1,244 OK (2026-12-27); both ZIPs unzip -t clean | External send DO_NOT_SEND (owner only); 10/10 rights dimensions missing. |
| `REQ-VV-01` | South / Hack7 (WE-01 / WE-10) | Open-License OCR & Capability Registry | `IMPLEMENTED` | 38/38 capability paths verified (0 missing); 132 South w1-* recipes present; standalone gbrain NOT_FOUND_ON_DISK | South launcher still opencode-coupled; core.sha256 / tools/seal_core.py absent at top-level South path (needs L1-SOUTH verification). |
| `REQ-CP-01` | Control Plane (WE-02 / WE-03) | CEO Reporting Discipline & Jargon Separation | `IMPLEMENTED` | Automated Counterparty Jargon Lint enforced over stakeholder brief draft | Final owner approval required before any external send. |
| `REQ-CP-02` | Control Plane (WE-02 / WE-05) | Continuous Multi-Tier Fleet + Auto-Failover | `TESTED` | 20 visible tabs in ZEE; live codex->opencode failover executed; secret-safe JSON probe exit 0 | codex exhausted until 2027-01-27; nvapi prompt-history rotation parked per owner e48. |
| `REQ-CP-03` | Control Plane (WE-03 / WE-08) | 5-Tier Full-History Concern Audit | `INDEPENDENTLY_VERIFIED` | 1,254 O-* concerns, 14 Orca exports, 2,009 Paseo scopes, 132 Hermes files, 27 calls; 62 redactions, 0 secret hits | iCloud Drive top-level matched 0 VaultStack backup containers. |

## Verified Path Hashes (SHA-256, first 12 hex)

| Req ID | Role | Path | Bytes | SHA-256 (12) |
|---|---|---|---:|---|
| `REQ-TB-01` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt` | 120485 | `01efe5f4cbf9` |
| `REQ-TB-01` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt` | 40279 | `08ad72128ae0` |
| `REQ-TB-01` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V1-2026-12-29.md` | 6305 | `faa96e1872d0` |
| `REQ-TB-01` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-integration-cli/V2_PACKAGE_REPORT.json` | 4971 | `b94d2af38751` |
| `REQ-TB-02` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt` | 120485 | `01efe5f4cbf9` |
| `REQ-TB-02` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt` | 13161 | `d224d3729f79` |
| `REQ-TB-02` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-manifest-probe/manifest/assets.jsonl` | 15564 | `9835a1d0f7d0` |
| `REQ-TB-02` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-shot-index/shot_index.py` | 8660 | `f72235af2145` |
| `REQ-TB-03` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/Brainstorming_before_final_architecture.txt` | 67007 | `8f49a79ccd78` |
| `REQ-TB-03` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/serial_intelligence_and_search_architecture_-_implementation_plan.txt` | 71141 | `cc70279a8344` |
| `REQ-TB-03` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/CALL_HYBRID.md` | 6355 | `52aedc65cb59` |
| `REQ-TB-03` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-query-compiler-filter/validate.py` | 6753 | `d5b5fe35d611` |
| `REQ-TB-03` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/V1_PACKAGE.md` | 10531 | `cc01bd562738` |
| `REQ-TB-04` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/serial_intelligence_and_search_architecture_-_implementation_plan.txt` | 71141 | `cc70279a8344` |
| `REQ-TB-04` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-label-graph-store/store.py` | 6757 | `0c20a89d9a96` |
| `REQ-TB-04` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-label-graph-store/test_store.py` | 2779 | `3f613d2dd4af` |
| `REQ-TB-05` | source | `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-B-CONTRACT-V1-2026-12-29.md` | 24591 | `2ad5458a6435` |
| `REQ-TB-05` | source | `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L0-B-CONTRACT-V2-2026-12-29.md` | 15012 | `fc1f628edba5` |
| `REQ-TB-05` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/benchmark_results.json` | 55515 | `cfac9b6928bc` |
| `REQ-TB-05` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/hybrid_retrieval.py` | 9745 | `eae8a908be79` |
| `REQ-TB-06` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt` | 120485 | `01efe5f4cbf9` |
| `REQ-TB-06` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/CALL_HYBRID.md` | 6355 | `52aedc65cb59` |
| `REQ-TB-06` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-synopsis-cli/synopsis_cli.py` | 3127 | `61338dc4fcda` |
| `REQ-TB-06` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-synopsis-cli/test_synopsis_cli.py` | 1320 | `c15ef3e500bc` |
| `REQ-TB-07` | source | `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-B-CONTRACT-V1-2026-12-29.md` | 24591 | `2ad5458a6435` |
| `REQ-TB-07` | source | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V1-2026-12-29.md` | 6305 | `faa96e1872d0` |
| `REQ-TB-07` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/V1_PACKAGE.md` | 10531 | `cc01bd562738` |
| `REQ-TB-07` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V2-2026-12-29.md` | 7696 | `344cb1742815` |
| `REQ-TB-08` | source | `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L1-B-CONTRACT-V1-2026-12-29.md` | 24591 | `2ad5458a6435` |
| `REQ-TB-08` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V1-2026-12-29.md` | 6305 | `faa96e1872d0` |
| `REQ-TB-09` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt` | 120485 | `01efe5f4cbf9` |
| `REQ-TB-09` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V2-2026-12-29.md` | 7696 | `344cb1742815` |
| `REQ-TB-10` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt` | 13161 | `d224d3729f79` |
| `REQ-TB-10` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V2-2026-12-29.md` | 7696 | `344cb1742815` |
| `REQ-TB-11` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt` | 120485 | `01efe5f4cbf9` |
| `REQ-TB-11` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L1-B-RETURN-V2-2026-12-29.md` | 7696 | `344cb1742815` |
| `REQ-TB-12` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt` | 13161 | `d224d3729f79` |
| `REQ-TB-12` | source | `/Users/srujansai/Desktop/VS R&D CP/02_memory/events/2026-12-28_1105_gpu_box_inventory_sceneseek_benchmark_boundary_and_production_host_correction.json` | 11213 | `d1a7721c6567` |
| `REQ-TB-12` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/teardown` | dir | `dir` |
| `REQ-TB-13` | source | `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/22_WORKSPACE_ELITE_PROTOCOL_2026-12-29.md` | 8834 | `07dfe11685f1` |
| `REQ-TB-13` | evidence | `/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-integration-cli/V2_PACKAGE_REPORT.json` | 4971 | `b94d2af38751` |
| `REQ-TB-13` | evidence | `/Users/srujansai/Desktop/VS R&D CP/06_reports/WEP_CONTROL_PLANE_PROBE_LATEST.json` | 41957 | `6e7003b364f3` |
| `REQ-TB-14` | source | `/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L0-B-CONTRACT-V3-2026-12-29.md` | 7126 | `ec636b5a198e` |
| `REQ-TB-14` | evidence | `/Users/srujansai/Desktop/ZEE/04_dispatch/v3_2026-12-29` | dir | `dir` |
| `REQ-TA-01` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/calls/27_2026-12-25_1605_vinay-gahlot/CALL_HYBRID.md` | 4729 | `00f156f93c2e` |
| `REQ-TA-01` | source | `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/COMMERCIAL_EVOLUTION_MAP.md` | 7250 | `223557427f4d` |
| `REQ-TA-01` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md` | 17051 | `cad6f04669a3` |
| `REQ-TA-02` | source | `/Users/srujansai/Desktop/VS R&D CP/06_reports/2026-12-27_COMMERCIAL_READINESS_GAP_LEDGER.md` | 12053 | `b64a8448fbdf` |
| `REQ-TA-02` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md` | 17051 | `cad6f04669a3` |
| `REQ-P05-01` | source | `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/COMMERCIAL_EVOLUTION_MAP.md` | 7250 | `223557427f4d` |
| `REQ-P05-01` | source | `/Users/srujansai/Desktop/VS R&D CP/05_returns/p05_media_second_brain/P05_VC2_RETURN_2026-12-27.md` | 17187 | `686cbf0b6a72` |
| `REQ-P05-01` | evidence | `/Users/srujansai/Desktop/Media Second Brain/10_DELIVERABLES_AND_HANDOFF/VERIFIER_V2.VERIFY.py` | 11734 | `b97878bfb189` |
| `REQ-P05-01` | evidence | `/Users/srujansai/Desktop/Media Second Brain/05_ARCHITECTURE/domain_contract_v1.0/p05-schema-v1.0.json` | 10837 | `333dd6425b42` |
| `REQ-MC-01` | source | `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/COMMERCIAL_EVOLUTION_MAP.md` | 7250 | `223557427f4d` |
| `REQ-MC-01` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/mediacell/L1-MC-RETURN-2026-12-27.md` | 2705 | `c5f3d18ee123` |
| `REQ-MC-01` | evidence | `/Users/srujansai/Desktop/mediaCell/MANIFEST.sha256` | 167259 | `df9271ed94fd` |
| `REQ-VV-01` | source | `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK.md` | 16658 | `51d8e0c3035f` |
| `REQ-VV-01` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt` | 13161 | `d224d3729f79` |
| `REQ-VV-01` | evidence | `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json` | 23751 | `d981063bd559` |
| `REQ-VV-01` | evidence | `/Users/srujansai/Desktop/VS R&D CP/05_returns/vault_vision/L0-SOUTH-ORCA-READINESS-2026-12-27.md` | 7147 | `5fe018a35ee7` |
| `REQ-VV-01` | evidence | `/Users/srujansai/Desktop/South/harness/kb/recipes` | dir | `dir` |
| `REQ-CP-01` | source | `/Users/srujansai/Desktop/VS R&D CP/01_portfolio/VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK.md` | 16658 | `51d8e0c3035f` |
| `REQ-CP-01` | evidence | `/Users/srujansai/Desktop/VS R&D CP/scripts/verify_commercial_and_production_gates.py` | 18151 | `2886727fa239` |
| `REQ-CP-02` | source | `/Users/srujansai/Desktop/VS R&D CP/00_governance/CURRENT_PROTOCOLS_2026-12-23/22_WORKSPACE_ELITE_PROTOCOL_2026-12-29.md` | 8834 | `07dfe11685f1` |
| `REQ-CP-02` | evidence | `/Users/srujansai/Desktop/VS R&D CP/scripts/wep_control_plane_probe.py` | 13755 | `0dab14c84c41` |
| `REQ-CP-02` | evidence | `/Users/srujansai/Desktop/VS R&D CP/06_reports/WEP_CONTROL_PLANE_PROBE_LATEST.json` | 41957 | `6e7003b364f3` |
| `REQ-CP-03` | source | `/Users/srujansai/Desktop/VS R&D CP/00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt` | 13161 | `d224d3729f79` |
| `REQ-CP-03` | evidence | `/Users/srujansai/Desktop/VS R&D CP/scripts/wep_corpus_and_backup_miner_2026-12-29.py` | 29447 | `a855755ecc81` |
| `REQ-CP-03` | evidence | `/Users/srujansai/Desktop/VS R&D CP/06_reports/2026-12-29_L2_FULL_HISTORY_CONCERN_AND_BACKUP_AUDIT.md` | 22444 | `a12eab2d9b8e` |
