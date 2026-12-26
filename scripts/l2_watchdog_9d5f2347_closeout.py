#!/usr/bin/env python3
"""Close out L2 watchdog run 9d5f2347 (18-19 Dec 2026).

Order of operations (mandatory):
  1. refresh live runtime registry + health dashboard (project files only, read-only elsewhere)
  2. enrich the cycle evidence artifact with the narrative, recovery actions and boundaries
  3. append EXACTLY ONE strict JSONL event to 04_dispatch/delivery_log.jsonl (append-only)
  4. append ONE additive section to 01_portfolio/CURRENT_LIVE_STATE.md
  5. write the post-append hashes back into the evidence artifact and re-verify every invariant
"""
from __future__ import annotations

import datetime as dt
import hashlib
import json
import os
import subprocess
import sys
from pathlib import Path

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
EVIDENCE = CP / "02_memory/events/2026-12-18_l2_watchdog_9d5f2347_evidence.json"
LOG = CP / "04_dispatch/delivery_log.jsonl"
STATE = CP / "01_portfolio/CURRENT_LIVE_STATE.md"
REGISTRY = CP / "04_dispatch/AGENT_RUNTIME_REGISTRY.json"
HEALTH = CP / "04_dispatch/RUNTIME_HEALTH_DASHBOARD.json"
PASEO_BIN = "/Applications/Paseo.app/Contents/Resources/bin"

SCHEDULE_ID = "31f1c2d9"
RUN_ID = "9d5f2347-b874-469b-8df8-feb866a8e45b"
WATCHDOG_AGENT_ID = "52b34697-e0fc-4a45-b581-a08b1e008648"
WATCHDOG_WORKSPACE_ID = "wks_338fa838814e0b50"
WATCHDOG_ROUTE = "nvidia-nim/nvidia/minimaxai/minimax-m3.1-flash"
INTERACTIVE_L2 = "2a3aa31c-bfa3-4bac-8c7e-f7277890d696"
EVENT_NAME = "L2_SCHEDULED_CYCLE_SWEEP_18DEC_9D5F2347"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def log_stats() -> dict:
    b = LOG.read_bytes()
    lines = b.splitlines()
    bad = []
    for i, l in enumerate(lines, 1):
        try:
            json.loads(l)
        except Exception as exc:
            bad.append({"line": i, "error": str(exc)})
    last = json.loads(lines[-1]) if lines else None
    return {
        "bytes": len(b),
        "sha256": hashlib.sha256(b).hexdigest(),
        "physical_lines": len(lines),
        "strict_json_lines": len(lines) - len(bad),
        "invalid_lines": bad,
        "trailing_newline": b.endswith(b"\n"),
        "last_event": (last or {}).get("event"),
    }


def refresh_runtime() -> dict:
    env = dict(os.environ)
    env["PATH"] = PASEO_BIN + os.pathsep + env.get("PATH", "")
    subprocess.run([sys.executable, str(CP / "scripts/refresh_agent_runtime_registry.py")], cwd=CP, env=env, capture_output=True, text=True, check=True)
    subprocess.run([sys.executable, str(CP / "scripts/runtime_health_check.py")], cwd=CP, env=env, capture_output=True, text=True, check=True)
    reg = json.loads(REGISTRY.read_text())
    health = json.loads(HEALTH.read_text())
    raw = subprocess.run(
        [f"{PASEO_BIN}/paseo", "agent", "ls", "--all", "--global", "--background", "--json"],
        capture_output=True,
        text=True,
        check=True,
    )
    agents = json.loads(raw.stdout)
    from collections import Counter

    census_all = dict(Counter(a.get("status") for a in agents))
    census_live = dict(Counter(a.get("status") for a in agents if not a.get("archivedAt")))
    banned_prefixes = ["c6d01e6a", "6d695b4e", "7b09fe95", "668388cd", "b94f240a", "44396a3e", "7e182d41"]
    banned = {
        p: [
            {"agent_id": a.get("id"), "status": a.get("status"), "archived_at": a.get("archivedAt"), "running": a.get("status") == "running"}
            for a in agents
            if a.get("id", "").startswith(p)
        ]
        for p in banned_prefixes
    }
    return {
        "registry": {
            "path": str(REGISTRY),
            "bytes": REGISTRY.stat().st_size,
            "sha256": sha256(REGISTRY),
            "generated_at": reg.get("generated_at"),
            "summary": reg.get("summary"),
        },
        "health": {
            "path": str(HEALTH),
            "bytes": HEALTH.stat().st_size,
            "sha256": sha256(HEALTH),
            "checked_at": health.get("checked_at"),
            "state": health.get("runtime_state"),
            "circuit_breaker": (health.get("circuit_breaker") or {}).get("state"),
        },
        "paseo_census_all_records": census_all,
        "paseo_census_nonarchived": census_live,
        "banned_archived_ids": banned,
    }


RECOVERY_ACTIONS = [
    {"agent_id": "9fc31aaa-64dc-4f6e-a477-c5bfa899f34e", "role": "Theme B L1", "message_id": "3e16a12a-2e30-404e-86d6-6213d17b6982", "purpose": "execution-only F3/SSH/label directive into outputs/l2_1423/theme_b_execution/; rejected roots untouched"},
    {"agent_id": "418daf49-2f5a-4ef2-b1e6-2a4dc5ec0389", "role": "Theme A L1", "message_id": "86cf2046-93f6-4489-8aed-4443567f1fc5", "purpose": "terminal manifest ordering after independent V2-manifest mismatch finding"},
    {"agent_id": "9f684fb8-8aeb-43cb-925b-6c1e77bde16f", "role": "Medical Cell L1", "message_id": "526e9ce3-697c-48fe-8554-0f5ebe34ff13", "purpose": "smallest correction addendum + terminal L1 return bound to current bytes"},
    {"agent_id": "0bc0718c-da76-46f7-ace5-249dc48a0534", "role": "mediaCell L1", "message_id": "99a28ad7-9b0e-4d02-bd73-84a738fd399f", "purpose": "attempt-3 finalization, no external delivery, rights gates stay open"},
    {"agent_id": "0bc0718c-da76-46f7-ace5-249dc48a0534", "role": "mediaCell L1", "message_id": "954522bd-efff-4a26-bf08-02417d0fbaca", "purpose": "second bounded correction (manifest ordering / stale manifest binding)"},
    {"agent_id": "036e0754-06ab-4bfb-b652-68a9591c4b58", "role": "Medical RX L1", "message_id": "c717c1d7-785e-406e-9481-e1fdd585d598", "purpose": "corrected output evidence + owner-review package, no send, no hosted PHI"},
    {"agent_id": "313395ca-6082-4c17-98b3-55b4fe10afbc", "role": "Second Brain L1", "message_id": "d759cec6-d707-4a8f-8a46-ca9264dacd74", "purpose": "W2 smallest integration correction, then W3/W4/W5 chain"},
    {"agent_id": "313395ca-6082-4c17-98b3-55b4fe10afbc", "role": "Second Brain L1", "message_id": "c061948c-17bd-4777-ae71-567e4bb01fae", "purpose": "exact W3 fixture / W4 runner-path / W4 manifest defects for the same L1+L0"},
    {"agent_id": "9f684fb8-8aeb-43cb-925b-6c1e77bde16f", "role": "Medical Cell L1", "message_id": "fd974048-c6f4-4c8f-9b53-0fa6747cee29", "purpose": "fix roster data for the 6 verifier failures, not the verifier"},
    {"agent_id": "9fc31aaa-64dc-4f6e-a477-c5bfa899f34e", "role": "Theme B L1", "message_id": "19726b9b-66ef-438d-9709-b25565f42999", "purpose": "route-death evidence (Gemini 500/day) + one fresh non-Gemini probe before any per-role failover"},
    {"agent_id": "418daf49-2f5a-4ef2-b1e6-2a4dc5ec0389", "role": "Theme A L1", "message_id": "b002e5aa-dca8-41ad-80b9-04c9b10e026e", "purpose": "route-death evidence + probed perplexity route for the two scoped workers"},
    {"agent_id": "0bc0718c-da76-46f7-ace5-249dc48a0534", "role": "mediaCell L1", "message_id": "d3eaf85c-9988-467e-b17f-86cde31597b2", "purpose": "exact JSON trailing-comma parse defect + manifest-last regeneration"},
    {"agent_id": "9f684fb8-8aeb-43cb-925b-6c1e77bde16f", "role": "Medical Cell L1", "message_id": "856bad6f-537c-496f-b2b1-a0cae1a897b8", "purpose": "restore the original 17:11 verifier contract, repair roster data, preserve the relaxed checker as history"},
    {"agent_id": "9fc31aaa-64dc-4f6e-a477-c5bfa899f34e", "role": "Theme B L1", "message_id": "22ecf7d9-ab27-4d96-bfe6-4148125eeda4", "purpose": "independently recovered probe result (exact ROUTE_PROBE_OK) + in-place L0 route failover + the three substance artifacts under a NEW attempt-unique theme_b_execution subdirectory"},
    {"agent_id": "9f684fb8-8aeb-43cb-925b-6c1e77bde16f", "role": "Medical Cell L1", "message_id": "232d06d5-07f1-4caa-8b78-a84716b82888", "purpose": "regenerate the hash ledger as the LAST write, self-entry excluded by design, stale ledger preserved"},
    {"agent_id": "9f684fb8-8aeb-43cb-925b-6c1e77bde16f", "role": "Medical Cell L1", "message_id": "5b9bbc85-f3ac-4753-86db-e024a6ca9bc5", "purpose": "repeat of the ledger order issued on a pre-fix snapshot (no-op; the fix had already landed at 23:59:35 IST)"},
]

WATCHDOG_NON_PROMPT_ACTIONS = [
    {
        "action": "probe_result_recovery",
        "scope": "read-only recovery of the single authorized Theme B route probe",
        "sources": [
            "/Users/srujansai/.local/share/opencode/shell/5dd5641b78bddd56b348f87abcdb12df6f41a413/sh_28a3229ad001cuCzuXDPowbkqY.out (1,394 B, sha256 870be0e604bb6402b9603e483dfa79c355c4ab4668297485175cc9eb67b04e6e)",
            "opencode session ses_d75cdd5e6ffeeU3X3m9pogCo23 / message msg_28a322d0700125BzxnEuY8Op7J (provider pplx-orch-a, model perplexity/glm-5.3-flash)",
        ],
        "result": "exact text ROUTE_PROBE_OK; one provider.rate-limit retry (HTTP 429, retryAfterMs 609000) before success; step_finish reason=stop; session outcome=succeeded; NO numeric shell exit code was persisted by the background wrapper (stated, not inferred)",
        "new_route_probes_by_watchdog": 0,
        "probe_re_run": 0,
    },
    {
        "action": "existing_l1_runtime_route_update",
        "agent_id": "9fc31aaa-64dc-4f6e-a477-c5bfa899f34e",
        "from_model": "google/gemini-3.5-flash-lite (429 / 500 requests per day)",
        "to_model": "pplx-orch-a/perplexity/glm-5.3-flash",
        "authorization": "the exact route string whose single authorized probe returned an exact ROUTE_PROBE_OK; no new role, no new agent, no provider or config file edit",
        "note": "the lane L1 then failed over the SAME existing L0 1e91e3c2-4230-4212-9bdc-e8ff0f7cb3ac to that same route in place",
    },
]


def lane_summary() -> dict:
    return {
        "theme_a": {
            "verdict": "IN_FLIGHT_NOT_ACCEPTED",
            "terminal_manifest_present": False,
            "l1_return_present": False,
            "terminal_artifact_check_at": "2026-12-19T00:24 IST",
            "manifest_v2_sha256": "f417caa540b78ff66d482c0042dc441ddc1c8d9035af4285ba879e032d983ca6",
            "manifest_v2_declared": 67,
            "manifest_v2_hash_mismatches": [
                "L0_ARTIFACT_MANIFEST_V2.json",
                "L1_VERIFICATION_LEDGER.json",
                "roster/L1_FAILOVER_RECORD.json",
            ],
            "manifest_v2_unlisted_at_close": [
                "L0_ROSTER_V3.json",
                "W4_DIRECT_CANDIDATE/build_candidate_evidence_v3.py",
                "W4_DIRECT_CANDIDATE/candidate_evaluator_v3.py",
                "W4_DIRECT_CANDIDATE/candidate_evidence_v3.json",
                "W4_DIRECT_CANDIDATE/test_candidate_evaluator_v3.py",
                "W5_SCANNED_QA/SCANNED_PROV_VALIDATION.json",
                "checkpoints/CP_TA-W4B-R2.json",
                "checkpoints/CP_TA-W4B-R3.json",
                "checkpoints/CP_TA-W5A2-R3.json",
                "roster/L1_FAILOVER_RECORD_INVALID_superseded.json",
            ],
            "route_recovery": "probe E f124f5a4 returned PROBE_OK on pplx-orch-a/perplexity/glm-5.3-flash; the L1 staffed TA-W4B-R3 bf41318e and TA-W5A2-R3 87ecc8d7 itself (documented L0 incapacity) and the terminal manifest must be generated LAST",
            "workers_at_close": "TA-W4B-R3 and TA-W5A2-R3 still running on the pplx route and still writing (last activity 00:10 IST); no terminal manifest, no L1 return",
            "frozen_baselines_untouched": True,
        },
        "theme_b": {
            "verdict": "IN_FLIGHT_EMPIRICAL_ACCEPTANCE_BLOCKED_ROUTE_RECOVERED",
            "accepted_root": "/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b",
            "accepted_l1_return_sha256": "364c6109569f5d9da107ea3615698bb2b0753d131273e291f2905046bf9ec447",
            "accepted_suite_reverified": "/usr/local/bin/python3.12 -m pytest -q -p no:cacheprovider -> 30 passed, exit 0; lane tree digest unchanged d4d2975e32e06b827ccbfa6224d1bde1fd3ed823effbcd09454d66656a30f66c (72 files / 529,705 B)",
            "accepted_manifest": "L1_ARTIFACT_MANIFEST.json 57 declared, 56 hash-match, 1 disclosed drift (_inbox_from_L1/2026-12-18_1423/L2-ROUTE-ADDENDUM-2026-12-18-1423.md expected 3cd647a1... actual 3f03cff6...)",
            "rejected_roots": ["theme_b_next", "theme_b_followup"],
            "accepted_bounded_evidence": "theme_b_recovery only",
            "execution_root": "/Users/srujansai/Desktop/ZEE/outputs/l2_1423/theme_b_execution — still ABSENT at close (0 files)",
            "route_state": "the single authorized probe SUCCEEDED (exact ROUTE_PROBE_OK on pplx-orch-a/perplexity/glm-5.3-flash after one 429 retry; no numeric shell exit code persisted). The watchdog moved the L1 off the 429-dead Gemini route onto that same already-probed route; the L1 then failed over the SAME existing L0 1e91e3c2 to the same route in place (new turn started 00:10:31 IST). No new L0, L1, worker or role.",
            "empirical_acceptance_blockers": ["remote unreachability", "no independent dev labels", "no dev/holdout manifests"],
            "accepted_this_cycle": 0,
        },
        "second_brain": {
            "verdict": "W2_W3_W4_GREEN_LANE_NOT_ACCEPTED",
            "package_snapshot_at_00_15": "147 files / 646,675 B / tree digest 778b62682693515d2b4742386865e98199b8cd4f41c5ed885df34ab5eda52559",
            "W2": "python3 W2_DOMAIN_CONTRACT/test_domain_contract.py -> exit 0, TOTAL 12/12 passed, 0/12 failed",
            "W3": "python3 W3_THEME_A_COMPAT/test_compatibility.py -> exit 0 (4 positive, 5 negative, W2 compatibility, collision/absence invariants)",
            "W4": "sh W4_THEME_B_BOUNDARY/run_boundary_test.sh -> exit 0 (run1 exit 0, run2 exit 0, determinism exit 0); python3 W4_THEME_B_BOUNDARY/verify_manifest.py -> VERIFY_MANIFEST PASS, 59 files checked, 0 failures (watchdog re-ran both after an earlier check raced a manifest regeneration and saw 2 stale summary.json entries)",
            "canonical_schema_sha256": "e7e39b33e99976a0b7ee17f8c83b67dc7a7922cd3255df65078dcf2c67fcbd8b",
            "stage_result_sha256": "a1154f4e6fd90ba34c3173f12fa7714c3cf1be6d25a2d2ca249560663aa543d8",
            "final_logs": "TEST_LOGS/W2_L1_FINAL_PACKAGE_ROOT_2026-12-18.* and TEST_LOGS/W3_L1_FINAL_PACKAGE_ROOT_2026-12-18.*",
            "history_preserved": "pre-correction bytes under superseded/; the invalid fixture copy is unchanged and is not counted as live evidence",
            "missing": ["W1 exhaustive pass", "freeze", "post-freeze independent W5", "terminal roster", "bounded terminal L1 return"],
            "hierarchy": "the L1 cancelled the stalled replacement-L0 turn (51a7f0f7) and took the W4 adapter repair in-house; no new role was created",
        },
        "medical_rx": {
            "verdict": "OWNER_REJECTED_IMAGES_LABEL_RECONCILED_CORRECTED_PASS_IN_FLIGHT",
            "return": "L1_RETURN.json regenerated 2026-12-18T23:59:00 IST — 190,734 B, sha256 081d22f818511ba9b32c114fc8aecc1f1a0eec41f71eefead3b4faf524ad527e",
            "acceptance_state_now": "CURRENT_CANDIDATES_REJECTED_OWNER_EVIDENCE_SUPERSEDES_MECHANICAL_RESULT (the stale COMPLETED_VERIFIED label is gone; image_disposition REJECTED_NOT_FOR_SEND)",
            "release_status": "BLOCKED_PENDING_OWNER_VISUAL_AESTHETIC_PRIVACY_CLINICAL_REVIEW_AND_HUMAN_GOLD",
            "mechanical": {
                "post_correction_gate": "PASS (L1_POST_CORRECTION_GATE.json)",
                "w5_attempt4": "PASS 36/36 (L1_W5_ATTEMPT4_VERIFICATION.json)",
                "integration_finality": "PASS (L1_INTEGRATION_FINALITY.json)",
                "return_self_consistency": "PASS 7/7",
                "owner_package_manifest": "18/18 records present with matching bytes and SHA-256",
            },
            "owner_rejection": "glaring/artificial effect, gender is still visible, pages look like disasters — the images are REJECTED and the candidate is NOT FOR SEND",
            "corrected_pass": "RX-W3 attempt 2b (a126e4bd) errored; attempt 2c (2a8b1a29) running under L0 1f3bdebd / L1 036e0754; LOCAL_ONLY/W3_IMAGES_ATTEMPT2/ was still empty at close",
            "package": {
                "zip_bytes": 11281081,
                "zip_sha256": "7eb2f4d1d71d3c2958484c6de6b17153558e9bcd0abe0961e812bf20c7996a88",
                "send_status": "NOT SENT by the watchdog; no agent may send it",
                "quarantined_copy": "02_memory/sources/downloads_migration_quarantine/2026-12-18_2311/OWNER_REVIEW_CANDIDATE_NOT_FOR_SEND_2026-12-18.zip — byte-identical, moved (not copied) out of Downloads",
            },
            "privacy": "metadata/schema/hash-only inspection in this hosted context; no prescription text, OCR/JSON patient content, transcript or audio opened",
        },
        "medical_cell": {
            "verdict": "BOUNDED_ARTIFACT_SET_VERIFIED_TRUTHFUL_LEDGER_OWNER_GATES_OPEN",
            "checker": "L1_verify.py restored to the original 17:11 contract (9,761 B, sha256 64acbf6933fcb505043500cdd66cd5ba5b13b7a63c1a679af9543b02c0b486ae); the 22:54 relaxed checker preserved as L1_verify_superseded_2026-12-18_2254IST.py (9,760 B, sha256 96982c5d77704d8a4078497d6125511aa3dc27e2217b09d41ac20ec510457115)",
            "roster": "roster/L0_ROSTER_v4.json (10,389 B, sha256 916284eb038f986c0283faeb538db968718dad442676c389ae1538107c6cb7e3) with top-level l0_agent_id=9dfadb19-482a-40d6-964e-ea8da8ef7926 and 5 workers MC-W1..MC-W5 with real provider_model values",
            "verifiers": "L1_verify.py exit 0 'RESULT PASS failures=0 notes=4'; L0_VERIFY_W1_W4.py exit 0 'FAILS=0 []' — both re-run by the watchdog on the final bytes",
            "terminal_return": "L1_RETURN.json 15,060 B sha256 9732ec996efd8d6ae91a54d920cc0ff80486a8557e8b436264aea6f6213d47b9 + L1_RETURN.md 5,690 B sha256 29aa1b2ea96e85dfc826c76016442864917899279996a04f8e6555954dce1833; acceptance_state 'ACCEPTED_WITH_DEFECTS (bounded scope)'; release_blocked=true; COMPLETED_VERIFIED NOT claimed; 23 of 24 embedded hashes resolve in-lane (1 external pointer to MEDICAL_FINAL_CLOSED_2026-12-17/PROTOCOL_AND_CLOSURE_REPORT.md)",
            "ledger_repair": "L1_HASH_LEDGER.txt regenerated as the LAST write: 4,866 B, sha256 7a44e93ebbf44cf043a058e486aa20a11a2f7d2ff1bfa4eb4e0fe085fbdbffac, 44 entries + header, self-entry excluded by design (self-reference paradox), 44/44 recomputed OK; stale ledger preserved as L1_HASH_LEDGER_superseded_2026-12-18_2353IST.txt (4,169 B, sha256 28b30392d063857b1193503c1a3cab62e3d3b79a02c668406d7c3a644b1468d2); L1_RUN_LEDGER.md frozen (14,373 B, sha256 74ec51f0ee34f362c15ba20c5e727ca47166d1a01931800b5b706d92aa22cd8b)",
            "continuation": "L0-R4 217e3264-18d1-4a73-8777-5cbcb1499be1 (minimax M3 thinking, probes B+C PROBE_OK) running the MC2-W1'/W2'/W4' continuation under work/l2_1423/medical_cell_next/; the accepted medical_cell tree stays read-only for that chain",
            "owner_gates": ["human ear-check on the cleaned audio", "visual/privacy/clinical review", "independent human gold designation", "external delivery and release blocked"],
        },
        "medical_audio": {
            "verdict": "PARTIAL_TRUTHFUL_BOUNDED_NOT_ACCEPTED",
            "terminal_v2": "L1_RETURN_terminal_v2.json 13,701 B sha256 791bd3eb8d8b843e658bbc2addc0affb50df7c8f887d0ae632371843a8e00662 (Markdown 12,411 B sha256 3a9fdffb62ed1cfc4f09a9f04c2137f76196276a8806625e598a9cf36bf5f50a)",
            "state": "status TERMINAL_V2_CORRECTED, overall PARTIAL, release_blocked true, owner_gates_open true; technical processing unauthorized",
            "w4": "W4 package QA remains 5/7 with G5 and G7 failed",
            "changed_this_cycle": False,
        },
        "mediacell": {
            "verdict": "BOUNDED_ATTEMPT3_INTERNAL_VALIDITY_VERIFIED_OWNER_GATES_OPEN",
            "l1_return_json": "20,471 B sha256 7f3ac200cd9e8ce758ce4e863a6635dbaf7077d8eb9e785a6796cd465010273e — json.loads exit 0",
            "manifest": "MANIFEST.sha256 1,737 B sha256 ee20d6c97bbea65246c726d3862b6543bfad08f648be9d362575318ce1fd8936 — verified 19/19 OK, exit 0, twice",
            "scope": "attempt-3 internal packet validity only; no canonical CSV/ZIP rebuild, no project or commercial completion",
            "owner_gates": ["rights asset missing 10/10", "external delivery BLOCKED_OWNER_ASSET_AND_OWNER_SEND / DO NOT SEND"],
            "changed_this_cycle": False,
        },
    }


def main() -> None:
    now = dt.datetime.now().astimezone()
    runtime = refresh_runtime()
    before = log_stats()
    state_before = {"bytes": STATE.stat().st_size, "sha256": sha256(STATE), "lines": len(STATE.read_text(errors="replace").splitlines())}

    evidence = json.loads(EVIDENCE.read_text())
    evidence["runtime_final"] = runtime
    evidence["recovery_actions"] = RECOVERY_ACTIONS
    evidence["watchdog_non_prompt_actions"] = WATCHDOG_NON_PROMPT_ACTIONS
    evidence["lane_conclusions"] = lane_summary()
    evidence["boundaries_observed"] = {
        "external_send_by_watchdog": 0,
        "external_contact_by_watchdog": 0,
        "git_push": 0,
        "destructive_deletion": 0,
        "provider_or_config_file_edits": 0,
        "runtime_route_updates_on_existing_agents_by_watchdog": 1,
        "runtime_route_update_detail": "Theme B L1 9fc31aaa moved to pplx-orch-a/perplexity/glm-5.3-flash — the exact route whose single authorized probe returned an exact ROUTE_PROBE_OK; no new role, no new agent, no config file edit",
        "new_route_probes_by_watchdog": 0,
        "probe_re_runs_by_watchdog": 0,
        "credential_actions": 0,
        "training": 0,
        "new_model_or_weight_downloads": 0,
        "hosted_model_patient_content_transfer": 0,
        "patient_content_opened_by_watchdog": False,
        "prior_log_bytes_rewritten": 0,
        "agents_created_by_this_watchdog": 0,
        "agents_archived_cancelled_or_killed": 0,
        "direct_l0_or_worker_assignments": 0,
        "prompts_sent_to_existing_l1s_only": len(RECOVERY_ACTIONS),
        "frozen_method_reruns": 0,
        "package_rebuilds": 0,
    }
    evidence["owner_gates_open"] = [
        "Medical RX-05: owner rejected the W3 images (glare/artificial reconstruction, gender still visible, 'pages look like disasters'); a corrected W3/W4/W5 pass must pass before any owner review, then owner visual/aesthetic/privacy/clinical review and independent human gold; release blocked",
        "Medical Cell: human ear-check on the cleaned audio, visual/privacy/clinical review, independent human gold designation, external delivery/release blocked",
        "Medical Audio: owner ear-check + dispatch approval; W4 package QA 5/7 (G5, G7 failed); release blocked",
        "mediaCell: rights asset missing 10/10 and explicit owner send approval; external delivery blocked",
        "Theme B: remote service reachability, independent dev labels, dev/holdout manifests",
        "Theme A: terminal manifest + honest L1 return after W4 D1..D5 and scanned-provenance validation",
        "Second Brain: W1 exhaustive pass, freeze, post-freeze independent W5, terminal roster, bounded terminal L1 return",
    ]
    evidence["owner_decision_required"] = [
        "The Medical RX owner-review candidate (zip sha256 7eb2f4d1...) is owner-rejected and quarantined in 02_memory/sources/downloads_migration_quarantine/2026-12-18_2311/; it must not be shared. The local draft 06_reports/2026-12-18_VINAY_DRAFT_RX_BLOCKERS.txt is not send-ready.",
        "The RX L1_RETURN.json acceptance label is now reconciled (CURRENT_CANDIDATES_REJECTED_OWNER_EVIDENCE_SUPERSEDES_MECHANICAL_RESULT); only the corrected image pass can re-open that question.",
        "mediaCell rights assets (10/10) and send approval remain yours; the package is DO NOT SEND.",
        "Medical RX/Cell/Audio owner visual, clinical, ear-check and human-gold reviews remain yours.",
    ]
    evidence["delivery_log_before_append"] = before
    evidence["current_live_state_before_append"] = state_before
    EVIDENCE.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n")

    event = {
        "event": EVENT_NAME,
        "timestamp": now.isoformat(),
        "actor": f"VS-L2-ORCHESTRATOR scheduled run {RUN_ID}",
        "agent_id": WATCHDOG_AGENT_ID,
        "workspace_id": WATCHDOG_WORKSPACE_ID,
        "schedule_id": SCHEDULE_ID,
        "schedule_run_id": RUN_ID,
        "route": WATCHDOG_ROUTE,
        "project": "portfolio",
        "status": "COMPLETED_VERIFIED_CYCLE_TWO_BOUNDED_LANE_PACKETS_VERIFIED_FIVE_LANES_IN_FLIGHT_OWNER_GATES_OPEN",
        "scope_understood": "One bounded L2 watchdog cycle under the 18 Dec 14:23 IST owner delta across the seven active lanes (Theme A, Theme B, Second Brain contract/domain/integration, Medical RX-05, Medical Cell, Medical Audio, mediaCell): independently verify runtime, source, artifact and roster truth; recover only genuinely incomplete L1 work through the existing L1 hierarchy; reject fabricated or rejected returns; preserve frozen, governed and privacy-gated artifacts; append exactly one portfolio event and one additive current-state section. No external send, git push, destructive deletion, provider/config file edit, credential action, download or unsupported completion.",
        "concurrency_and_hygiene": {
            "watchdog_route": WATCHDOG_ROUTE,
            "l0s_or_workers_never_on_watchdog_route": True,
            "interactive_l2_agent_id": INTERACTIVE_L2,
            "interactive_l2_state": "idle at close (waitingOn=4); never cancelled, archived, killed or duplicated",
            "agents_created_by_this_watchdog": 0,
            "agents_archived_cancelled_or_killed_by_this_watchdog": 0,
            "direct_l0_or_worker_assignments": 0,
            "prompts_sent": len(RECOVERY_ACTIONS),
            "prompts_sent_to_existing_l1s_only": True,
            "runtime_route_updates_on_existing_agents_by_watchdog": 1,
            "runtime_route_update_detail": "Theme B L1 9fc31aaa: google/gemini-3.5-flash-lite (429, 500/day) -> pplx-orch-a/perplexity/glm-5.3-flash (the exact route whose single authorized probe returned an exact ROUTE_PROBE_OK)",
            "new_route_probes_by_this_watchdog": 0,
            "spawn_for_target_count": 0,
            "pending_permissions": 0,
            "banned_archived_ids_not_revived": ["c6d01e6a", "6d695b4e", "7b09fe95", "668388cd", "b94f240a", "44396a3e", "7e182d41"],
            "banned_ids_all_closed": all(
                not any(x["running"] for x in v) for v in runtime["banned_archived_ids"].values()
            ),
        },
        "runtime_census": {
            "captured_at": runtime["registry"]["generated_at"],
            "by_status": runtime["registry"]["summary"]["by_status"],
            "running_l2": runtime["registry"]["summary"]["running_l2"],
            "running_l1": runtime["registry"]["summary"]["running_l1"],
            "running_l0": runtime["registry"]["summary"]["running_l0"],
            "running_workers": runtime["registry"]["summary"]["running_workers"],
            "runtime_health": runtime["health"]["state"],
            "circuit_breaker": runtime["health"]["circuit_breaker"],
            "registry_sha256": runtime["registry"]["sha256"],
            "health_dashboard_sha256": runtime["health"]["sha256"],
            "paseo_census_all_records": runtime["paseo_census_all_records"],
            "paseo_census_nonarchived": runtime["paseo_census_nonarchived"],
            "note": "35+ worker decomposition target remains unmet; counts are runtime truth, not project-progress evidence",
        },
        "source_and_downloads": {
            "source_chain": "24 calls/meetings + 14 chats + 6 directive batches, 0 configured gaps (SOURCE_CHAIN_INDEX.md, sha256 0e58e44020035a10fb9edaeae99defa35146b8a25ca07b802c1382afaae20feb)",
            "downloads_visible_files": 15,
            "downloads_visible_directories": 1,
            "downloads_directory_detail": "OWNER_REVIEW_CANDIDATE_NOT_FOR_SEND_2026-12-18/ (17 files, 11,338,147 B, mtime 22:39 IST)",
            "downloads_changed": 0,
            "downloads_missing_expected_moved": 13,
            "downloads_unexpected_missing": 0,
            "new_file_note": "the RX owner-review candidate zip was MOVED (byte-identical, sha256 7eb2f4d1...) into 02_memory/sources/downloads_migration_quarantine/2026-12-18_2311/; 4 RX benchmark files were moved byte-identically into the Med Dataset local inbox _inbox_from_L1/benchmark_2026-12-18/ with DOWNLOADS_MOVE_MANIFEST.json — patient content stayed local and was not opened in this hosted context",
        },
        "preserved_baselines": {
            "mediaCell_canonical_package": "516843ab23d54877b1525a1027147fa12ec1e7c9c7765887dde859e523e55c49",
            "medical_canonical_w5w6_package": "39656d0692a2fbe56718c4d5a73ccc4d43493a8a475a28139f4b55d8b44aa770",
            "theme_b_sealed_v5_verdict": "1e9f4047d192343ace21f915274b0fd202e7a13ac29e329f341ebc6609abcf54",
            "theme_b_frozen_fusion_both_copies": "863b6e13fc19e0d3c4d2198221a8633a7cc65ea023014f7f42161eacbf185eda",
            "nilesh_outer_zip": "a8f7675f0dd2996b74232fe0f472a2216951cc2b92d276a479fd8fa2eb999572",
            "medical_rx_baseline_records": "175/175 match (0 missing, 0 mismatch)",
            "all_unchanged": True,
        },
        "lanes": lane_summary(),
        "recovery_actions": RECOVERY_ACTIONS,
        "watchdog_non_prompt_actions": WATCHDOG_NON_PROMPT_ACTIONS,
        "owner_gates_open": evidence["owner_gates_open"],
        "owner_decision_required": evidence["owner_decision_required"],
        "cycle_verdict": {
            "whole_lane_completion_verified": 0,
            "bounded_lane_completions_verified": [
                "mediaCell attempt-3 internal packet validity (JSON parses, MANIFEST 19/19 twice, exit 0) — rights and external-delivery gates remain open",
                "Medical Cell bounded artifact set: original 17:11 verifier contract restored and replayed (RESULT PASS failures=0), L0_VERIFY_W1_W4 FAILS=0, roster v4, terminal return ACCEPTED_WITH_DEFECTS, and a truthful hash ledger (44/44, self-entry excluded by design, stale copy preserved) — owner gates remain open",
            ],
            "partial_stage_recovery_verified": [
                "Second Brain W2 green 12/12, W3 green (4 positive, 5 negative, W2 compatibility, collision/absence invariants) and W4 green (run1/run2/determinism exit 0, VERIFY_MANIFEST PASS 59 files / 0 failures) — W1, freeze, W5, terminal roster and L1 return still open",
                "Medical RX mechanical gates PASS (post-correction gate, W5 36/36, finality, self-consistency 7/7, owner package manifest 18/18) but the owner rejected the images; the acceptance label was reconciled to CURRENT_CANDIDATES_REJECTED_OWNER_EVIDENCE_SUPERSEDES_MECHANICAL_RESULT and a corrected image pass is in flight",
            ],
            "still_in_flight": ["Theme A", "Theme B", "Second Brain (W1/freeze/W5/roster/return)", "Medical RX corrected image pass", "Medical Cell continuation (MC2-W1'/W2'/W4')"],
            "no_whole_lane_acceptance_claimed": True,
            "unsupported_completion_claims": 0,
        },
        "evidence": {
            "path": str(EVIDENCE),
            "verifier_script": "scripts/l2_watchdog_9d5f2347_verify.py",
            "closeout_script": "scripts/l2_watchdog_9d5f2347_closeout.py",
            "delivery_log_before_append": before,
            "current_live_state_before_append": state_before,
        },
        "boundaries_observed": evidence["boundaries_observed"],
    }
    line = json.dumps(event, ensure_ascii=False, separators=(",", ":"))
    with LOG.open("a", encoding="utf-8") as fh:
        fh.write(line + "\n")

    section = f"""

---

## L2 watchdog cycle {RUN_ID[:8]} — 18-19 Dec 2026, {now.strftime('%H:%M')} IST

*(Additive section. Earlier sections are unchanged history. One event appended to `04_dispatch/delivery_log.jsonl`: `{EVENT_NAME}`.)*

- **Cycle verdict:** no whole-lane completion was independently verified. Two bounded lane packets were verified and five lanes remain in flight. Runtime truth: **{runtime['registry']['summary']['by_status'].get('running')} running / {runtime['registry']['summary']['by_status'].get('idle')} idle / {runtime['registry']['summary']['by_status'].get('closed')} closed / {runtime['registry']['summary']['by_status'].get('error')} error** (`04_dispatch/AGENT_RUNTIME_REGISTRY.json`, generated {runtime['registry']['generated_at']}, sha256 `{runtime['registry']['sha256'][:12]}…`), runtime health **{runtime['health']['state']}** / circuit **{runtime['health']['circuit_breaker']}**, pending permissions **0**. The 35+ worker decomposition target remains unmet; counts are not project-progress evidence.
- **Sources and Downloads:** source chain re-audited to **24 calls/meetings + 14 chats + 6 directive batches, 0 configured gaps** (`02_memory/sources/SOURCE_CHAIN_INDEX.md`, sha256 `0e58e440…`). Downloads holds **15 visible files + 1 extracted directory** (17 files, 11,338,147 B): the 14:23 set, with the RX owner-review candidate zip **moved** (byte-identical, sha256 `7eb2f4d1…`) into `02_memory/sources/downloads_migration_quarantine/2026-12-18_2311/` and 4 RX benchmark files moved byte-identically into the Med Dataset local inbox with `DOWNLOADS_MOVE_MANIFEST.json`. 13 expected moved duplicates still absent; 0 unexpected missing; 0 changed. Patient content stayed local and was never opened in this hosted context.
- **Protected baselines unchanged:** mediaCell canonical package `516843ab…`, Medical W5/W6 package `39656d06…`, Theme B sealed V5 `1e9f4047…`, both Theme B frozen-fusion copies `863b6e13…`, Nilesh outer ZIP `a8f7675f…`; Medical RX baseline **175/175** records match.
- **Theme A — IN FLIGHT, not accepted.** No `L0_ARTIFACT_MANIFEST_TERMINAL.json` and no `L1_RETURN.json`/`.md` (checked 00:24 IST). `L0_ARTIFACT_MANIFEST_V2.json` (`f417caa5…`) still declares 67 files with **3 hash mismatches** and **10 unlisted files**. Probe E `f124f5a4` returned `PROBE_OK` on the perplexity route, so the L1 staffed TA-W4B-R3 (`bf41318e`) and TA-W5A2-R3 (`87ecc8d7`) itself; both were still running and writing at close. The terminal manifest must still be generated LAST.
- **Theme B — IN FLIGHT, empirical acceptance blocked; route recovered.** Accepted root `outputs/l2_1423/theme_b` re-verified in place (suite `30 passed, exit 0`; tree digest unchanged `d4d2975e…`; manifest 57 declared / 56 match with one disclosed drift). `theme_b_recovery` stays accepted bounded evidence; `theme_b_next` and `theme_b_followup` remain rejected. **The single authorized probe SUCCEEDED**: recorded output file (1,394 B, sha256 `870be0e6…`), session `ses_d75cdd5e6ffeeU3X3m9pogCo23`, one 429 retry, then exact text `ROUTE_PROBE_OK` on `pplx-orch-a/perplexity/glm-5.3-flash` (no numeric shell exit code persisted — stated, not inferred). The watchdog moved this L1 off the 429-dead Gemini route onto that same already-probed route; the L1 then failed over the **same existing L0** `1e91e3c2` in place and issued the three-artifact execution order. **`theme_b_execution/` is still absent** — no F3 weight config, no SSH-alias results, no label packet, no independent reviewer were accepted this cycle.
- **Second Brain — W2, W3 and W4 green; lane not accepted.** Independent re-runs: W2 **12/12, exit 0**; W3 **exit 0** (4 positive, 5 negative, W2 compatibility, collision/absence invariants); W4 **exit 0** (run1 exit 0, run2 exit 0, determinism exit 0) with `VERIFY_MANIFEST PASS` (59 files, 0 failures) on the watchdog's own re-run — an earlier check had raced a manifest regeneration and seen 2 stale `summary.json` entries, so the earlier FAIL is not carried forward. Canonical schema sha `e7e39b33…`, stage result sha `a1154f4e…`, final logs in `TEST_LOGS/`. **Still open:** W1 exhaustive pass, freeze, post-freeze independent W5, terminal roster and the bounded L1 return. The L1 cancelled its own stalled replacement-L0 turn and took the W4 adapter repair in-house; no new role was created.
- **Medical RX-05 — owner rejected the images; acceptance label now reconciled.** Mechanical gates remain PASS (post-correction gate, W5 **36/36**, integration finality, self-consistency 7/7, owner package manifest **18/18** matching). The owner rejected the W3 images (`glaring/artificial effect`, `gender is still visible`, `pages look like disasters`), so the terminal return was regenerated at 23:59 IST (190,734 B, sha256 `081d22f8…`) with `acceptance_state=CURRENT_CANDIDATES_REJECTED_OWNER_EVIDENCE_SUPERSEDES_MECHANICAL_RESULT`, `image_disposition=REJECTED_NOT_FOR_SEND` and release still **BLOCKED** — the earlier `COMPLETED_VERIFIED` label no longer exists. A corrected image pass is in flight (attempt 2b errored, attempt 2c running; `LOCAL_ONLY/W3_IMAGES_ATTEMPT2/` still empty at close). **Nothing was sent to Vinay**; the candidate zip is quarantined, not shared.
- **Medical Cell — bounded artifact set verified with a truthful ledger; owner gates open.** Checker restored to the original 17:11 contract (`64acbf69…`) with the relaxed copy preserved (`96982c5d…`), roster v4 (`916284eb…`, top-level `l0_agent_id` + 5 per-worker `provider_model`), terminal return `9732ec99…` stating `ACCEPTED_WITH_DEFECTS (bounded scope)` with `release_blocked=true` and no `COMPLETED_VERIFIED` claim, and both verifiers re-run by the watchdog on final bytes (`RESULT PASS failures=0 notes=4`, `FAILS=0 []`). The hash ledger was regenerated **last** (4,866 B, sha256 `7a44e93e…`, 44/44 entries recompute OK, self-entry excluded by design with an explicit header, stale copy preserved as `L1_HASH_LEDGER_superseded_2026-12-18_2353IST.txt`). Continuation `L0-R4 217e3264…` continues in `medical_cell_next/`. Owner gates (ear check, visual/privacy/clinical review, human gold, external delivery) stay open.
- **Medical Audio — PARTIAL, truthfully bounded.** Terminal v2 (13,701 B, sha256 `791bd3eb…`) with its Markdown twin agree: `owner_gates_open=true`, technical processing unauthorized, release blocked, overall `PARTIAL`; W4 package QA is 5/7 with G5 and G7 failed. Unchanged this cycle.
- **mediaCell — bounded attempt-3 internal validity verified.** `L1_RETURN.json` (20,471 B, sha256 `7f3ac200…`) parses; `MANIFEST.sha256` (sha256 `ee20d6c9…`) verifies **19/19 OK, exit 0, twice**. Scope stays attempt-3 internal validity only: rights **10/10 missing**, external delivery **BLOCKED_OWNER_ASSET_AND_OWNER_SEND / DO NOT SEND**, no canonical CSV/ZIP rebuild and no project or commercial completion.
- **Hygiene:** this watchdog created **0** agents, archived/cancelled/killed **0**, made **0** direct L0 or worker assignments, ran **0** new route probes, and sent **{len(RECOVERY_ACTIONS)}** prompts — all to existing **L1s** (Theme A, Theme B, Second Brain, Medical RX, Medical Cell, mediaCell). One runtime route update was applied to an existing L1 (Theme B) onto the exact route whose single authorized probe returned an exact `ROUTE_PROBE_OK`; no provider or config file was edited. No archived ID was revived; all seven banned IDs remain closed. No external send, git push, destructive deletion, credential action, download, or hosted-model patient-content transfer.
- **Owner decision required:** (1) do not share the RX candidate zip (owner-rejected, quarantined) and the local Vinay draft is not send-ready; (2) mediaCell rights assets and send approval remain yours; (3) Medical RX/Cell/Audio owner visual, clinical, ear-check and human-gold reviews remain yours.
- **Machine-readable evidence:** `02_memory/events/2026-12-18_l2_watchdog_9d5f2347_evidence.json` (verifier `scripts/l2_watchdog_9d5f2347_verify.py`, closeout `scripts/l2_watchdog_9d5f2347_closeout.py`).
"""
    with STATE.open("a", encoding="utf-8") as fh:
        fh.write(section)

    after = log_stats()
    state_after = {"bytes": STATE.stat().st_size, "sha256": sha256(STATE), "lines": len(STATE.read_text(errors="replace").splitlines())}
    evidence["delivery_log_after_append"] = after
    evidence["current_live_state_after_append"] = state_after
    evidence["evidence_sha256_after_closeout"] = None
    EVIDENCE.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n")
    evidence["evidence_sha256_after_closeout"] = sha256(EVIDENCE)
    EVIDENCE.write_text(json.dumps(evidence, indent=2, ensure_ascii=False) + "\n")

    checks = {
        "log_lines_added": after["physical_lines"] - before["physical_lines"],
        "log_strict": after["strict_json_lines"] == after["physical_lines"] and not after["invalid_lines"],
        "log_trailing_newline": after["trailing_newline"],
        "log_last_event": after["last_event"],
        "state_lines_added": state_after["lines"] - state_before["lines"],
        "state_grew": state_after["bytes"] > state_before["bytes"],
        "evidence_json_valid": bool(json.loads(EVIDENCE.read_text())),
        "evidence_bytes": EVIDENCE.stat().st_size,
        "evidence_sha256": sha256(EVIDENCE),
        "evidence_has_runtime_final": "runtime_final" in json.loads(EVIDENCE.read_text()),
        "event_matches_file": json.loads(line)["event"] == EVENT_NAME,
    }
    print(json.dumps({"checks": checks, "before": before, "after": after, "state_before": state_before, "state_after": state_after}, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
