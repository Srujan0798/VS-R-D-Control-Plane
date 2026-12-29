#!/usr/bin/env python3
"""Build WE-03 Vinay/CEO Requirement-to-Executable Matrix (deterministic, stdlib-only).

Verifies every cited file path exists on disk and computes its SHA-256.
Exits non-zero if any required source or evidence path is missing.
Never reads credential files or unpacks restricted archives (G-PHI).
"""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone, timedelta
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
ZEE = Path("/Users/srujansai/Desktop/ZEE")
SOUTH = Path("/Users/srujansai/Desktop/South")
P05 = Path("/Users/srujansai/Desktop/Media Second Brain")
MC = Path("/Users/srujansai/Desktop/mediaCell")
OUT_JSON = CP / "01_portfolio" / "VINAY_REQUIREMENT_TO_EXECUTABLE_MATRIX_2026-12-29.json"
OUT_MD = CP / "01_portfolio" / "VINAY_REQUIREMENT_TO_EXECUTABLE_MATRIX_2026-12-29.md"

IST = timezone(timedelta(hours=5, minutes=30))

# Strict completion vocabulary per ROLE_CHARTERS / O-1253
ALLOWED_STATES = {
    "NOT_STARTED",
    "SOURCE_RECONSTRUCTED",
    "IMPLEMENTED",
    "TESTED",
    "INDEPENDENTLY_VERIFIED",
    "NOT_MEASURED",
    "BLOCKED",
    "OWNER_GATED",
}


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def verify_path(path_str: str) -> dict:
    p = Path(path_str)
    if not p.exists():
        return {"path": path_str, "exists": False, "size_bytes": None, "sha256": None, "is_dir": None}
    if p.is_dir():
        return {"path": path_str, "exists": True, "size_bytes": None, "sha256": None, "is_dir": True}
    return {
        "path": path_str,
        "exists": True,
        "size_bytes": p.stat().st_size,
        "sha256": sha256_file(p),
        "is_dir": False,
    }


REQUIREMENTS = [
    # --- ZEE Theme B (WE-09) ---
    {
        "req_id": "REQ-TB-01",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Architecture",
        "owner_or_ceo_source": "Vinay Content Intelligence doc + O-1252",
        "requirement": "Shared media evidence infrastructure serving 5 surfaces: Shot Search, Character Intelligence, Story Intelligence, Emotion/Narrative, Synopsis.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt"),
            str(CP / "00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-28_O-1252.txt"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L1-B-RETURN-V1-2026-12-29.md"),
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-integration-cli/V2_PACKAGE_REPORT.json"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-integration-cli/integration_cli.py' --run all",
        "completion_state": "TESTED",
        "metric_status": "Fixture pipeline 5/5 stages PASS; full-film Hindi TV NOT MEASURED",
        "blocker": "No authorized rights-cleared Hindi TV serial episodes or independent gold labels.",
    },
    {
        "req_id": "REQ-TB-02",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Ingestion & Timestamps",
        "owner_or_ceo_source": "Vinay Content Intelligence doc §3 + O-1254",
        "requirement": "Versioned media identity with SHA-256 hash, ffprobe stream metadata, and PTS-safe timestamps (never frame index / nominal FPS).",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt"),
            str(CP / "00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-manifest-probe/manifest/assets.jsonl"),
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-shot-index/shot_index.py"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-shot-index/shot_index.py' --stage all",
        "completion_state": "TESTED",
        "metric_status": "4 local MP4 fixtures verified (1/12288 and 1/15360 time bases); 4 VISUAL_CACHE_HIT",
        "blocker": "Broadcast MXF/MKV multi-language audio/subtitle streams not tested.",
    },
    {
        "req_id": "REQ-TB-03",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Taxonomy & Filter Semantics",
        "owner_or_ceo_source": "Brainstorming & serial intelligence docs + Call 28",
        "requirement": "100-query / 77-facet / 5-class taxonomy with deterministic three-valued Kleene filter logic preserving UNKNOWN without silent coercion.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/Brainstorming_before_final_architecture.txt"),
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/serial_intelligence_and_search_architecture_-_implementation_plan.txt"),
            str(CP / "00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/CALL_HYBRID.md"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-query-compiler-filter/validate.py"),
            str(ZEE / "outputs/l1b/v1_2026-12-29/V1_PACKAGE.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-query-compiler-filter/validate.py'",
        "completion_state": "INDEPENDENTLY_VERIFIED",
        "metric_status": "100 queries / 77 facets / 20 per class verified; legacy 60->77 crosswalk unapproved",
        "blocker": "No approved 60-to-77 semantic crosswalk for legacy media labels (finding G-1).",
    },
    {
        "req_id": "REQ-TB-04",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Label & Graph Store",
        "owner_or_ceo_source": "Serial intelligence implementation plan",
        "requirement": "SQLite evidence graph where identity corrections deterministically invalidate dependent labels, edges, filters, synopsis claims, and emotion timelines.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/serial_intelligence_and_search_architecture_-_implementation_plan.txt"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-label-graph-store/store.py"),
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-label-graph-store/test_store.py"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-label-graph-store/test_store.py'",
        "completion_state": "TESTED",
        "metric_status": "3/3 unit tests reported PASS; multi-hop narrative graph queued in V3",
        "blocker": "No populated Hindi serial cast/character entity annotations.",
    },
    {
        "req_id": "REQ-TB-05",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Retrieval Latency (p95 < 800 ms)",
        "owner_or_ceo_source": "Vinay Content Intelligence doc + L1-B Contract V1/V2",
        "requirement": "Hybrid lexical + graph/label retrieval meeting <800 ms p95 latency with abstention on missing evidence.",
        "source_paths": [
            str(CP / "04_dispatch/outbox/L1-B-CONTRACT-V1-2026-12-29.md"),
            str(CP / "04_dispatch/outbox/L0-B-CONTRACT-V2-2026-12-29.md"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/benchmark_results.json"),
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/hybrid_retrieval.py"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-hybrid-p95-bench/test_bench.py'",
        "completion_state": "TESTED",
        "metric_status": "Fixture latency p95 PASS (0.170 ms warm / 0.334 ms cold in run_bench; 3.68/3.76 ms in hybrid_retrieval); visual_vector & quality NOT MEASURED",
        "blocker": "Two parallel bench scripts exist in V2-hybrid-p95-bench; full-scale corpus latency and quality NOT MEASURED.",
    },
    {
        "req_id": "REQ-TB-06",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Synopsis & Citations",
        "owner_or_ceo_source": "Vinay Content Intelligence doc §05 + Call 28",
        "requirement": "Exact 200 / 400 / 500 Unicode code-point cited synopsis outputs with explicit abstention on unsupported claims.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt"),
            str(CP / "00_SOURCE_VAULT/calls/28_2026-12-28_1328_vinay-gahlot/CALL_HYBRID.md"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-synopsis-cli/synopsis_cli.py"),
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-synopsis-cli/test_synopsis_cli.py"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v2_2026-12-29/V2-synopsis-cli/test_synopsis_cli.py'",
        "completion_state": "TESTED",
        "metric_status": "Canonical CLI 3/3 PASS (base 168-195 cp); V3 unifies longer citation rule + EDL/OTIO export",
        "blocker": "Editor OTIO/EDL cut-list export not yet built (assigned to V3-synopsis-200-fix-and-otio).",
    },
    {
        "req_id": "REQ-TB-07",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Client Exit Metric: Recall@10",
        "owner_or_ceo_source": "Vinay docs + L1-B Contract V1 §12",
        "requirement": "Full-film Hindi serial retrieval Recall@10 measured on an independent unseen gold holdout.",
        "source_paths": [
            str(CP / "04_dispatch/outbox/L1-B-CONTRACT-V1-2026-12-29.md"),
            str(CP / "05_returns/zee/L1-B-RETURN-V1-2026-12-29.md"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v1_2026-12-29/V1_PACKAGE.md"),
            str(CP / "05_returns/zee/L1-B-RETURN-V2-2026-12-29.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/eval/score_eval.py'",
        "completion_state": "NOT_MEASURED",
        "metric_status": "NOT MEASURED (O-1253)",
        "blocker": "No rights-cleared Hindi TV corpus and no independent human gold relevance set.",
    },
    {
        "req_id": "REQ-TB-08",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Client Exit Metric: Temporal IoU >= 0.7",
        "owner_or_ceo_source": "Vinay docs + L1-B Contract V1 §12",
        "requirement": "Shot/scene boundary localization temporal IoU >= 0.7 against human-annotated cuts.",
        "source_paths": [
            str(CP / "04_dispatch/outbox/L1-B-CONTRACT-V1-2026-12-29.md"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L1-B-RETURN-V1-2026-12-29.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/eval/score_eval.py'",
        "completion_state": "NOT_MEASURED",
        "metric_status": "NOT MEASURED (O-1253)",
        "blocker": "No human-annotated Hindi TV temporal boundary gold set.",
    },
    {
        "req_id": "REQ-TB-09",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Client Exit Metric: Emotion IAA",
        "owner_or_ceo_source": "Vinay Content Intelligence doc §04 + Call 28",
        "requirement": "Emotion and narrative agreement measured against human inter-annotator agreement (IAA).",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L1-B-RETURN-V2-2026-12-29.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/eval/score_eval.py'",
        "completion_state": "NOT_MEASURED",
        "metric_status": "NOT MEASURED (O-1253)",
        "blocker": "No human emotion annotation panel or IAA baseline.",
    },
    {
        "req_id": "REQ-TB-10",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Client Exit Metric: Indexing Cost / Source-Hour",
        "owner_or_ceo_source": "O-1254 + L1-B Contract V1 §12",
        "requirement": "Measured GPU/CPU wall-time and rupee/dollar indexing cost per source video-hour.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L1-B-RETURN-V2-2026-12-29.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/VS R&D CP/scripts/probe_model_routes_and_unit_economics_safe.py'",
        "completion_state": "NOT_MEASURED",
        "metric_status": "NOT MEASURED (O-1253)",
        "blocker": "Shared GPU box vaultstackai overloaded (~99% snapshotted 2026-12-28); no approved indexing budget.",
    },
    {
        "req_id": "REQ-TB-11",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Client Exit Metric: Editor Task Time & Language Quality",
        "owner_or_ceo_source": "Vinay Content Intelligence doc + L1-B Contract V1 §12",
        "requirement": "Editor time-to-find reduction and Hindi/Hinglish/English language quality on real editorial tasks.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/vinay_2026-12-28/Content_Intelligence_.txt"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L1-B-RETURN-V2-2026-12-29.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/eval/score_eval.py'",
        "completion_state": "NOT_MEASURED",
        "metric_status": "NOT MEASURED (O-1253)",
        "blocker": "No editor study conducted; no Hindi/Hinglish broadcast audio evaluated.",
    },
    {
        "req_id": "REQ-TB-12",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Competitor Boundary (SceneSeek)",
        "owner_or_ceo_source": "O-1253 + O-1254 (Harshil/Nilesh product comparison)",
        "requirement": "Benchmark observable sceneseek service decomposition without unauthorized access to private directories.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt"),
            str(CP / "02_memory/events/2026-12-28_1105_gpu_box_inventory_sceneseek_benchmark_boundary_and_production_host_correction.json"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v1_2026-12-29/teardown"),
        ],
        "verification_command": "ls -la '/Users/srujansai/Desktop/ZEE/outputs/l1b/v1_2026-12-29/teardown'",
        "completion_state": "SOURCE_RECONSTRUCTED",
        "metric_status": "Observable topology documented; internal schemas/evals permission-gated",
        "blocker": "/home/harshil and /home/nilesh are mode 0700; requires repo/read grant from owner/team.",
    },
    {
        "req_id": "REQ-TB-13",
        "lane": "ZEE Theme B (WE-09)",
        "category": "Rights & G-PHI Hard Gate",
        "owner_or_ceo_source": "G-PHI standing rule + L1-B Contract V2/V3",
        "requirement": "Block unverified assets before ranking; quarantine restricted WhatsApp ZIP containing 5 MED-RX-05 images unopened.",
        "source_paths": [
            str(CP / "00_governance/CURRENT_PROTOCOLS_2026-12-23/22_WORKSPACE_ELITE_PROTOCOL_2026-12-29.md"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "outputs/l1b/v2_2026-12-29/V2-integration-cli/V2_PACKAGE_REPORT.json"),
            str(CP / "06_reports/WEP_CONTROL_PLANE_PROBE_LATEST.json"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/VS R&D CP/scripts/wep_control_plane_probe.py'",
        "completion_state": "INDEPENDENTLY_VERIFIED",
        "metric_status": "gphi_ok=true (0 unpacked RX files in ZEE); duplicate ZIP quarantined unopened; retrieval-level hard pre-rank gate open for V3",
        "blocker": "Retrieval-level hard pre-rank block not yet enforced outside integration CLI.",
    },
    {
        "req_id": "REQ-TB-14",
        "lane": "ZEE Theme B (WE-09)",
        "category": "V3 Multimodal Local Pilot",
        "owner_or_ceo_source": "O-1254 recursive V1->V2->V3 ladder",
        "requirement": "Local audio VAD/segmentation, OpenCV visual cues, multi-hop graph, 200-cp unified synopsis + OTIO/EDL, unified CLI + pytest, adversarial red-team on 4 local MP4s.",
        "source_paths": [
            str(CP / "04_dispatch/outbox/L0-B-CONTRACT-V3-2026-12-29.md"),
        ],
        "executable_evidence_paths": [
            str(ZEE / "04_dispatch/v3_2026-12-29"),
        ],
        "verification_command": "test -f '/Users/srujansai/Desktop/VS R&D CP/04_dispatch/outbox/L0-B-CONTRACT-V3-2026-12-29.md'",
        "completion_state": "NOT_STARTED",
        "metric_status": "V3 contract drafted and mirrored; awaiting L0-B v3 dispatch & 6 --keep-open workers",
        "blocker": "V2 independent re-verification + V3 worker launch pending.",
    },
    # --- ZEE Theme A (WE-11) ---
    {
        "req_id": "REQ-TA-01",
        "lane": "ZEE Theme A (WE-11)",
        "category": "Contract OCR & Provenance",
        "owner_or_ceo_source": "Call 27 + O-1252 + COMMERCIAL_EVOLUTION_MAP Path 1",
        "requirement": "Extract 14 legal attributes across 12 unique contracts with exact page/box provenance; never force OPEN/NOT_PRESENT.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/calls/27_2026-12-25_1605_vinay-gahlot/CALL_HYBRID.md"),
            str(CP / "01_portfolio/COMMERCIAL_EVOLUTION_MAP.md"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md"),
        ],
        "verification_command": "test -f '/Users/srujansai/Desktop/VS R&D CP/05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md'",
        "completion_state": "TESTED",
        "metric_status": "Live prod TA-V1.3 on vaultstackai:8766; TA-V1.4 local only; 12 unique PDFs (not 14)",
        "blocker": "TA-V1.3->V1.4 cut-over owner-gated; draft rows 85/139 unsupported span history.",
    },
    {
        "req_id": "REQ-TA-02",
        "lane": "ZEE Theme A (WE-11)",
        "category": "Client Gold & Vocabulary",
        "owner_or_ceo_source": "COMMERCIAL_READINESS_GAP_LEDGER + Call 27",
        "requirement": "Human gold accuracy evaluation (168 cells) and Vinay-approved type_of_rights controlled vocabulary.",
        "source_paths": [
            str(CP / "06_reports/2026-12-27_COMMERCIAL_READINESS_GAP_LEDGER.md"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/zee/L0-A-TA-V1.5-COMPLETION-2026-12-27.md"),
        ],
        "verification_command": "test -f '/Users/srujansai/Desktop/VS R&D CP/06_reports/2026-12-27_COMMERCIAL_READINESS_GAP_LEDGER.md'",
        "completion_state": "BLOCKED",
        "metric_status": "Human gold 0/168 (NOT MEASURED); TA-C1A12E9C9D313DD1.export.csv is own engine output, not gold",
        "blocker": "BLOCKED_ON_VINAY for type_of_rights vocabulary and independent human gold worksheet.",
    },
    # --- P05 Media Second Brain (WE-12) ---
    {
        "req_id": "REQ-P05-01",
        "lane": "Media Second Brain P05 (WE-12)",
        "category": "Schema & Verifier Discipline",
        "owner_or_ceo_source": "COMMERCIAL_EVOLUTION_MAP Path 2 + P05-VC2",
        "requirement": "Native D4/D5 schema conformance + clean verifier + senior-ready proposal before external send.",
        "source_paths": [
            str(CP / "01_portfolio/COMMERCIAL_EVOLUTION_MAP.md"),
            str(CP / "05_returns/p05_media_second_brain/P05_VC2_RETURN_2026-12-27.md"),
        ],
        "executable_evidence_paths": [
            str(P05 / "10_DELIVERABLES_AND_HANDOFF/VERIFIER_V2.VERIFY.py"),
            str(P05 / "05_ARCHITECTURE/domain_contract_v1.0/p05-schema-v1.0.json"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/Media Second Brain/10_DELIVERABLES_AND_HANDOFF/VERIFIER_V2.VERIFY.py'",
        "completion_state": "TESTED",
        "metric_status": "VERIFIER_V2.VERIFY.py 13/13 PASS (2026-12-27); D4/D5 raw 0 pass without adapter, 39/39 pass with adapter",
        "blocker": "Canonicalizers not wired natively into ingestion; no client PDF/data received.",
    },
    # --- MediaCell P04 (WE-14) ---
    {
        "req_id": "REQ-MC-01",
        "lane": "MediaCell P04 (WE-14)",
        "category": "Closeout Integrity & Send Gate",
        "owner_or_ceo_source": "COMMERCIAL_EVOLUTION_MAP Path 4 + Vinay 08 Dec",
        "requirement": "Verified deliverable manifest and ZIP integrity for model-lab outreach list; strictly DO_NOT_SEND until owner approves.",
        "source_paths": [
            str(CP / "01_portfolio/COMMERCIAL_EVOLUTION_MAP.md"),
        ],
        "executable_evidence_paths": [
            str(CP / "05_returns/mediacell/L1-MC-RETURN-2026-12-27.md"),
            str(MC / "MANIFEST.sha256"),
        ],
        "verification_command": "test -f '/Users/srujansai/Desktop/mediaCell/MANIFEST.sha256'",
        "completion_state": "INDEPENDENTLY_VERIFIED",
        "metric_status": "MANIFEST.sha256 1,244/1,244 OK (2026-12-27); both ZIPs unzip -t clean",
        "blocker": "External send DO_NOT_SEND (owner only); 10/10 rights dimensions missing.",
    },
    # --- South / Vault Vision / Hack7 (WE-01 & WE-10) ---
    {
        "req_id": "REQ-VV-01",
        "lane": "South / Hack7 (WE-01 / WE-10)",
        "category": "Open-License OCR & Capability Registry",
        "owner_or_ceo_source": "Vinay Call 3 (11 Nov) + O-1254 ('Hack 1?' -> Hack7)",
        "requirement": "Fully open-source commercializable OCR IP (no Bodhan lock-in) plus unified capability/skill registry (ECC, Agent-Reach, last30days, Karpathy, gstack).",
        "source_paths": [
            str(CP / "01_portfolio/VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK.md"),
            str(CP / "00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt"),
        ],
        "executable_evidence_paths": [
            str(CP / "01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json"),
            str(CP / "05_returns/vault_vision/L0-SOUTH-ORCA-READINESS-2026-12-27.md"),
            str(SOUTH / "harness/kb/recipes"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/VS R&D CP/scripts/verify_skill_capability_registry.py'",
        "completion_state": "IMPLEMENTED",
        "metric_status": "38/38 capability paths verified (0 missing); 132 South w1-* recipes present; standalone gbrain NOT_FOUND_ON_DISK",
        "blocker": "South launcher still opencode-coupled; core.sha256 / tools/seal_core.py absent at top-level South path (needs L1-SOUTH verification).",
    },
    # --- Control-Plane Governance & Stakeholder Separation (WE-02, WE-03, WE-08) ---
    {
        "req_id": "REQ-CP-01",
        "lane": "Control Plane (WE-02 / WE-03)",
        "category": "CEO Reporting Discipline & Jargon Separation",
        "owner_or_ceo_source": "VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK §1 + Call 4 & 11",
        "requirement": "Separate owner technical report from plain-English CEO brief; zero internal harness/protocol jargon in Vinay-facing text.",
        "source_paths": [
            str(CP / "01_portfolio/VINAY_CEO_INTENT_AND_OWNERSHIP_PLAYBOOK.md"),
        ],
        "executable_evidence_paths": [
            str(CP / "scripts/verify_commercial_and_production_gates.py"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/VS R&D CP/scripts/verify_commercial_and_production_gates.py'",
        "completion_state": "IMPLEMENTED",
        "metric_status": "Automated Counterparty Jargon Lint enforced over stakeholder brief draft",
        "blocker": "Final owner approval required before any external send.",
    },
    {
        "req_id": "REQ-CP-02",
        "lane": "Control Plane (WE-02 / WE-05)",
        "category": "Continuous Multi-Tier Fleet + Auto-Failover",
        "owner_or_ceo_source": "O-1254 + Item 7 owner answer e48",
        "requirement": "Visible --keep-open L2->L1->L0->5-10 workers hierarchy with automatic provider failover and zero credential leakage.",
        "source_paths": [
            str(CP / "00_governance/CURRENT_PROTOCOLS_2026-12-23/22_WORKSPACE_ELITE_PROTOCOL_2026-12-29.md"),
        ],
        "executable_evidence_paths": [
            str(CP / "scripts/wep_control_plane_probe.py"),
            str(CP / "06_reports/WEP_CONTROL_PLANE_PROBE_LATEST.json"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/VS R&D CP/scripts/wep_control_plane_probe.py'",
        "completion_state": "TESTED",
        "metric_status": "20 visible tabs in ZEE; live codex->opencode failover executed; secret-safe JSON probe exit 0",
        "blocker": "codex exhausted until 2027-01-27; nvapi prompt-history rotation parked per owner e48.",
    },
    {
        "req_id": "REQ-CP-03",
        "lane": "Control Plane (WE-03 / WE-08)",
        "category": "5-Tier Full-History Concern Audit",
        "owner_or_ceo_source": "O-1254 ('go 1,000 to 1,500 messages back')",
        "requirement": "Secret-safe deterministic audit across raw.md, Orca exports, Paseo exports, Hermes rules, and call vault.",
        "source_paths": [
            str(CP / "00_SOURCE_VAULT/attachments/SOURCE_OWNER_RAW_CONCERN_2026-12-29_O-1254.txt"),
        ],
        "executable_evidence_paths": [
            str(CP / "scripts/wep_corpus_and_backup_miner_2026-12-29.py"),
            str(CP / "06_reports/2026-12-29_L2_FULL_HISTORY_CONCERN_AND_BACKUP_AUDIT.md"),
        ],
        "verification_command": "python3 '/Users/srujansai/Desktop/VS R&D CP/scripts/wep_corpus_and_backup_miner_2026-12-29.py'",
        "completion_state": "INDEPENDENTLY_VERIFIED",
        "metric_status": "1,254 O-* concerns, 14 Orca exports, 2,009 Paseo scopes, 132 Hermes files, 27 calls; 62 redactions, 0 secret hits",
        "blocker": "iCloud Drive top-level matched 0 VaultStack backup containers.",
    },
]


def main() -> int:
    missing: list[str] = []
    entries = []
    state_counts: dict[str, int] = {}

    for req in REQUIREMENTS:
        assert req["completion_state"] in ALLOWED_STATES, f"Invalid state: {req['completion_state']}"
        src_checks = [verify_path(p) for p in req["source_paths"]]
        ev_checks = [verify_path(p) for p in req["executable_evidence_paths"]]
        for chk in src_checks + ev_checks:
            if not chk["exists"]:
                missing.append(f"{req['req_id']}: {chk['path']}")
        state_counts[req["completion_state"]] = state_counts.get(req["completion_state"], 0) + 1
        entries.append({
            **req,
            "source_checks": src_checks,
            "evidence_checks": ev_checks,
        })

    if missing:
        print("ERROR: Missing cited paths:", file=sys.stderr)
        for m in missing:
            print(f"  - {m}", file=sys.stderr)
        return 1

    now = datetime.now(IST).isoformat(timespec="seconds")
    payload = {
        "schema_version": "we-03-requirement-matrix-v1",
        "generated_at": now,
        "standing_rule": "O-1253 (no completion/healthy claims without reproducible evidence; missing metrics stay NOT_MEASURED)",
        "total_requirements": len(entries),
        "all_cited_paths_exist": True,
        "missing_paths": [],
        "state_counts": state_counts,
        "requirements": entries,
    }
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    lines = [
        "# WE-03 Vinay / CEO Requirement-to-Executable Matrix (2026-12-29)",
        "",
        f"- **Generated:** `{now}`",
        "- **Rule:** `O-1253` — a file or report existing is not completion; missing measurements remain `NOT_MEASURED`.",
        f"- **Total requirements traced:** `{len(entries)}` (`all_cited_paths_exist: true`, `0` missing paths)",
        f"- **State distribution:** `{json.dumps(state_counts, sort_keys=True)}`",
        f"- **JSON artifact:** `{OUT_JSON}`",
        "",
        "| ID | Lane | Category | State | Metric / Reality | Open Blocker |",
        "|---|---|---|---|---|---|",
    ]
    for e in entries:
        lines.append(
            f"| `{e['req_id']}` | {e['lane']} | {e['category']} | `{e['completion_state']}` | "
            f"{e['metric_status'].replace('|', '/')} | {e['blocker'].replace('|', '/')} |"
        )

    lines.extend([
        "",
        "## Verified Path Hashes (SHA-256, first 12 hex)",
        "",
        "| Req ID | Role | Path | Bytes | SHA-256 (12) |",
        "|---|---|---|---:|---|",
    ])
    for e in entries:
        for role, checks in [("source", e["source_checks"]), ("evidence", e["evidence_checks"])]:
            for c in checks:
                sz = str(c["size_bytes"]) if c["size_bytes"] is not None else "dir"
                h = c["sha256"][:12] if c["sha256"] else "dir"
                lines.append(f"| `{e['req_id']}` | {role} | `{c['path']}` | {sz} | `{h}` |")

    OUT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(json.dumps({
        "ok": True,
        "total_requirements": len(entries),
        "state_counts": state_counts,
        "out_json": str(OUT_JSON),
        "out_json_sha256": sha256_file(OUT_JSON),
        "out_md": str(OUT_MD),
        "out_md_sha256": sha256_file(OUT_MD),
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
