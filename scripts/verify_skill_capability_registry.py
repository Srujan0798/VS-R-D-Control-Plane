#!/usr/bin/env python3
"""
Generate & verify the machine-readable WECP Skill & Capability Registry
(H7-0 / H7-1 / H7-2) for 2026-12-29.
Exits non-zero if any entry marked INSTALLED or RECIPE_ON_DISK is missing on disk.
"""

from __future__ import annotations

import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CP = Path("/Users/srujansai/Desktop/VS R&D CP")
OUT = CP / "01_portfolio/SKILL_CAPABILITY_REGISTRY_2026-12-29.json"
HOME = Path.home()

SKILLS_ROOTS = {
    "agents": HOME / ".agents/skills",
    "ecc_codex": HOME / ".codex/plugins/cache/ecc/ecc/2.2.3/skills",
    "opencode": HOME / ".config/opencode/skills",
    "south_recipes": Path("/Users/srujansai/Desktop/South/harness/kb/recipes"),
    "hack7_cp": CP / "09_hack7_adaptation",
}

# Explicit high-priority capabilities mandated by O-1254 / Protocol 22 / Hack7 30-item catalogue
PRIORITY_SPECS: list[dict[str, Any]] = [
    {"id": "ecc-pack", "name": "ECC (everything-claude-code) Codex plugin cache", "root": "ecc_codex", "rel": "", "kind": "skill_pack", "task_fit": ["research", "eval", "verification", "architecture", "market", "security"], "data_boundary": "local_only_docs", "g_phi_safe": True},
    {"id": "ecc-opencode", "name": "ECC (everything-claude-code) OpenCode mirror", "root": "opencode", "rel": "", "kind": "skill_pack", "task_fit": ["research", "eval", "verification", "video", "cost", "loop"], "data_boundary": "local_only_docs", "g_phi_safe": True},
    {"id": "ecc-deep-research", "name": "ECC deep-research", "root": "ecc_codex", "rel": "deep-research/SKILL.md", "kind": "skill", "task_fit": ["research", "v2_evolution", "market"], "data_boundary": "local_plus_web_if_allowed", "g_phi_safe": True},
    {"id": "ecc-market-research", "name": "ECC market-research", "root": "ecc_codex", "rel": "market-research/SKILL.md", "kind": "skill", "task_fit": ["market", "commercialization", "v2_evolution"], "data_boundary": "local_plus_web_if_allowed", "g_phi_safe": True},
    {"id": "ecc-search-first", "name": "ECC search-first", "root": "ecc_codex", "rel": "search-first/SKILL.md", "kind": "skill", "task_fit": ["onboarding", "audit", "taxonomy", "teardown"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-iterative-retrieval", "name": "ECC iterative-retrieval", "root": "ecc_codex", "rel": "iterative-retrieval/SKILL.md", "kind": "skill", "task_fit": ["video_rag", "graph", "retrieval"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-eval-harness", "name": "ECC eval-harness", "root": "ecc_codex", "rel": "eval-harness/SKILL.md", "kind": "skill", "task_fit": ["eval", "exit_criteria", "regression"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-benchmark-methodology", "name": "ECC benchmark-methodology", "root": "ecc_codex", "rel": "benchmark-methodology/SKILL.md", "kind": "skill", "task_fit": ["benchmark", "competitor", "ablation"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-verification-loop", "name": "ECC verification-loop", "root": "ecc_codex", "rel": "verification-loop/SKILL.md", "kind": "skill", "task_fit": ["verification", "red_team", "release_gate"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-cost-aware-llm-pipeline", "name": "ECC cost-aware-llm-pipeline", "root": "ecc_codex", "rel": "cost-aware-llm-pipeline/SKILL.md", "kind": "skill", "task_fit": ["model_routing", "cost", "cascade"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-continuous-agent-loop", "name": "ECC continuous-agent-loop", "root": "ecc_codex", "rel": "continuous-agent-loop/SKILL.md", "kind": "skill", "task_fit": ["orchestration", "version_ladder", "monitoring"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-competitive-platform-analysis", "name": "ECC competitive-platform-analysis", "root": "ecc_codex", "rel": "competitive-platform-analysis/SKILL.md", "kind": "skill", "task_fit": ["teardown", "competitor", "commercialization"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-santa-method", "name": "ECC santa-method", "root": "ecc_codex", "rel": "santa-method/SKILL.md", "kind": "skill", "task_fit": ["red_team", "adversarial_qa"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-council-multi-model", "name": "ECC council-multi-model", "root": "ecc_codex", "rel": "council-multi-model/SKILL.md", "kind": "skill", "task_fit": ["model_routing", "review"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-security-review", "name": "ECC security-review", "root": "ecc_codex", "rel": "security-review/SKILL.md", "kind": "skill", "task_fit": ["security", "g_phi", "credential_hygiene"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-videodb", "name": "ECC videodb", "root": "opencode", "rel": "videodb/SKILL.md", "kind": "skill", "task_fit": ["video_rag", "indexing"], "data_boundary": "local_only_docs", "g_phi_safe": True},
    {"id": "ecc-video-editing", "name": "ECC video-editing", "root": "opencode", "rel": "video-editing/SKILL.md", "kind": "skill", "task_fit": ["video_rag", "timeline"], "data_boundary": "local_only_docs", "g_phi_safe": True},
    {"id": "ecc-regex-vs-llm", "name": "ECC regex-vs-llm-structured-text", "root": "opencode", "rel": "regex-vs-llm-structured-text/SKILL.md", "kind": "skill", "task_fit": ["deterministic_labels", "contract_ocr"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ecc-production-audit", "name": "ECC production-audit", "root": "opencode", "rel": "production-audit/SKILL.md", "kind": "skill", "task_fit": ["production_readiness", "red_team"], "data_boundary": "local_only", "g_phi_safe": True},
    # Core ~/.agents/skills
    {"id": "graphify", "name": "graphify", "root": "agents", "rel": "graphify/SKILL.md", "kind": "skill", "task_fit": ["knowledge_graph", "architecture", "onboarding"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "mandela", "name": "mandela (eval leakage audit)", "root": "agents", "rel": "mandela/SKILL.md", "kind": "skill", "task_fit": ["eval_leakage", "red_team"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "factchk", "name": "factchk", "root": "agents", "rel": "factchk/SKILL.md", "kind": "skill", "task_fit": ["verification", "fact_check"], "data_boundary": "local_plus_web_if_allowed", "g_phi_safe": True},
    {"id": "re0-loop", "name": "re0-loop", "root": "agents", "rel": "re0-loop/SKILL.md", "kind": "skill", "task_fit": ["version_ladder", "recursive_evolution"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "laya-gate", "name": "laya-gate", "root": "agents", "rel": "laya-gate/SKILL.md", "kind": "skill", "task_fit": ["boundary_gate", "risk_escalation"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "nba", "name": "nba (next best action)", "root": "agents", "rel": "nba/SKILL.md", "kind": "skill", "task_fit": ["prioritization", "orchestration"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "readchk", "name": "readchk", "root": "agents", "rel": "readchk/SKILL.md", "kind": "skill", "task_fit": ["instruction_audit", "onboarding"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "ssotize", "name": "ssotize", "root": "agents", "rel": "ssotize/SKILL.md", "kind": "skill", "task_fit": ["ssot", "dedup", "governance"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "shower", "name": "shower (cold-read review)", "root": "agents", "rel": "shower/SKILL.md", "kind": "skill", "task_fit": ["red_team", "handoff_qa"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "sip", "name": "sip (taste-test review)", "root": "agents", "rel": "sip/SKILL.md", "kind": "skill", "task_fit": ["qa", "artifact_review"], "data_boundary": "local_only", "g_phi_safe": True},
    # Owner-named skills stored as Hack7 recipes in South/harness/kb/recipes/
    {"id": "recipe-agent-reach", "name": "Agent-Reach (Hack7 recipe)", "root": "south_recipes", "rel": "w1-agent-reach/RECIPE.yaml", "kind": "recipe", "task_fit": ["market", "social_research", "last30days"], "data_boundary": "recipe_read_only_clone_before_run", "g_phi_safe": True},
    {"id": "recipe-real-agent-reach", "name": "Agent-Reach real (Hack7 recipe)", "root": "south_recipes", "rel": "w1-real-agent-reach/RECIPE.yaml", "kind": "recipe", "task_fit": ["market", "social_research"], "data_boundary": "recipe_read_only", "g_phi_safe": True},
    {"id": "recipe-last-30-days", "name": "Last 30 Days (Hack7 recipe)", "root": "south_recipes", "rel": "w1-last-30-days/RECIPE.yaml", "kind": "recipe", "task_fit": ["market", "trend_scan", "v2_evolution"], "data_boundary": "recipe_read_only_clone_before_run", "g_phi_safe": True},
    {"id": "recipe-karpathy-skills", "name": "Karpathy Skills (Hack7 recipe)", "root": "south_recipes", "rel": "w1-karpathy-skills/RECIPE.yaml", "kind": "recipe", "task_fit": ["engineering_discipline", "eval", "minimal_diff"], "data_boundary": "recipe_read_only", "g_phi_safe": True},
    {"id": "recipe-real-karpathy", "name": "Karpathy discipline applied (Hack7 recipe)", "root": "south_recipes", "rel": "w1-real-karpathy-discipline-applied/RECIPE.yaml", "kind": "recipe", "task_fit": ["engineering_discipline", "red_team"], "data_boundary": "recipe_read_only", "g_phi_safe": True},
    {"id": "recipe-gstack", "name": "gstack / Garry Tan (Hack7 recipe)", "root": "south_recipes", "rel": "w1-gstack/RECIPE.yaml", "kind": "recipe", "task_fit": ["product_engineering", "planning", "review"], "data_boundary": "recipe_read_only", "g_phi_safe": True},
    {"id": "recipe-real-gstack", "name": "gstack real (Hack7 recipe)", "root": "south_recipes", "rel": "w1-real-gstack/RECIPE.yaml", "kind": "recipe", "task_fit": ["product_engineering", "review"], "data_boundary": "recipe_read_only", "g_phi_safe": True},
    # Control-plane Hack7 adaptation docs
    {"id": "hack7-master-spec", "name": "Hack7 Master Spec", "root": "hack7_cp", "rel": "HACK7_MASTER_SPEC.md", "kind": "spec", "task_fit": ["harness_evolution", "wecp"], "data_boundary": "local_only", "g_phi_safe": True},
    {"id": "hack7-30-catalogue", "name": "Hack7 30-item Catalogue", "root": "hack7_cp", "rel": "HACK7_30_ITEM_CATALOGUE.md", "kind": "spec", "task_fit": ["harness_inventory", "coverage"], "data_boundary": "local_only", "g_phi_safe": True},
]

# Tracked upstream / NOT_FOUND locally items (never falsely claimed installed)
EXTERNAL_UNINSTALLED = [
    {"id": "gbrain-upstream", "name": "gbrain (Garry Tan)", "status": "NOT_FOUND_ON_DISK", "note": "gstack recipes exist in South/harness/kb/recipes/w1-gstack; standalone gbrain repo NOT FOUND locally as of 2026-12-29."},
    {"id": "agent-reach-installed", "name": "Agent-Reach (live CLI/skill install)", "status": "RECIPE_ONLY_NOT_INSTALLED", "note": "Hack7 recipe exists at South/harness/kb/recipes/w1-agent-reach; live skill not installed in ~/.agents/skills."},
    {"id": "last30days-installed", "name": "last30days (live CLI/skill install)", "status": "RECIPE_ONLY_NOT_INSTALLED", "note": "Hack7 recipe exists at South/harness/kb/recipes/w1-last-30-days; live skill not installed in ~/.agents/skills."},
    {"id": "karpathy-installed", "name": "Karpathy skills (live CLI/skill install)", "status": "RECIPE_ONLY_NOT_INSTALLED", "note": "Hack7 recipe exists at South/harness/kb/recipes/w1-karpathy-skills; live skill not installed in ~/.agents/skills."},
]


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    entries: list[dict[str, Any]] = []
    missing: list[str] = []

    for spec in PRIORITY_SPECS:
        root_path = SKILLS_ROOTS[spec["root"]]
        full = root_path / spec["rel"] if spec["rel"] else root_path
        if not full.exists():
            missing.append(f"{spec['id']}: {full}")
            entries.append({**spec, "path": str(full), "status": "MISSING", "sha256": None})
            continue
        if full.is_file():
            status = "RECIPE_ON_DISK" if spec["kind"] == "recipe" else ("SPEC_ON_DISK" if spec["kind"] == "spec" else "INSTALLED")
            entries.append({
                **spec,
                "path": str(full),
                "status": status,
                "bytes": full.stat().st_size,
                "sha256": sha256_file(full),
                "callable": status == "INSTALLED",
            })
        else:
            children = sorted(p.name for p in full.iterdir() if p.is_dir() and not p.name.startswith("."))
            entries.append({
                **spec,
                "path": str(full),
                "status": "INSTALLED_PACK",
                "skill_dir_count": len(children),
                "sha256": None,
                "callable": True,
            })

    # Inventory totals per root (measured live)
    root_counts: dict[str, Any] = {}
    for key, rpath in SKILLS_ROOTS.items():
        if not rpath.exists():
            root_counts[key] = {"path": str(rpath), "exists": False, "count": 0}
            continue
        if key == "south_recipes":
            cnt = sum(1 for p in rpath.iterdir() if p.is_dir() and p.name.startswith("w1-"))
        elif key == "hack7_cp":
            cnt = sum(1 for p in rpath.iterdir() if p.is_file())
        else:
            cnt = sum(1 for p in rpath.iterdir() if p.is_dir() and not p.name.startswith("."))
        root_counts[key] = {"path": str(rpath), "exists": True, "count": cnt}

    payload = {
        "schema_version": "wecp-skill-capability-registry-v1",
        "generated_at_utc": datetime.now(timezone.utc).isoformat(),
        "root_inventory": root_counts,
        "capabilities": entries,
        "external_uninstalled_tracked": EXTERNAL_UNINSTALLED,
        "missing_count": len(missing),
    }

    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")

    summary = {
        "status": "OK" if not missing else "MISSING_PATHS",
        "output": str(OUT),
        "output_sha256": sha256_file(OUT),
        "capabilities_verified": len(entries) - len(missing),
        "missing": missing,
        "root_inventory": root_counts,
    }
    print(json.dumps(summary, indent=2))
    return 0 if not missing else 1


if __name__ == "__main__":
    raise SystemExit(main())
