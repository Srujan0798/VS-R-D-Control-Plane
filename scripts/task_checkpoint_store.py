#!/usr/bin/env python3
"""Durable atomic task and checkpoint store for VS-RDCP (Gates G5, G6, G9)."""
from __future__ import annotations

import datetime as dt
import fcntl
import hashlib
import json
import os
import tempfile
from pathlib import Path
from typing import Any

ROOT = Path("/Users/srujansai/Desktop/VS R&D CP")
DEFAULT_STORE_PATH = ROOT / "04_dispatch" / "TASK_CHECKPOINT_STORE.json"
DEFAULT_LOCK_PATH = Path.home() / ".vs-rdcp" / "task_checkpoint_store.lock"


def _utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat()


def _default_data() -> dict[str, Any]:
    return {
        "schema": "vs_rdcp_task_checkpoint_store_v1",
        "updated_at": _utc_now(),
        "roles": {},
        "tasks": {},
        "decisions": [],
        "repair_tasks": [],
    }


def _atomic_write(path: Path, data: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(data, indent=2, ensure_ascii=False) + "\n"
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    finally:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)


class TaskCheckpointStore:
    """Thread/process-safe JSON store for tasks, roles, checkpoints, and recovery."""

    def __init__(self, store_path: Path | str = DEFAULT_STORE_PATH, lock_path: Path | str | None = None):
        self.store_path = Path(store_path)
        self.lock_path = Path(lock_path) if lock_path else (
            DEFAULT_LOCK_PATH if self.store_path == DEFAULT_STORE_PATH else self.store_path.with_suffix(".lock")
        )

    def _with_lock(self, write: bool, fn):
        self.lock_path.parent.mkdir(parents=True, exist_ok=True)
        with self.lock_path.open("a+", encoding="utf-8") as lock:
            fcntl.flock(lock, fcntl.LOCK_EX if write else fcntl.LOCK_SH)
            try:
                if self.store_path.exists():
                    data = json.loads(self.store_path.read_text(encoding="utf-8"))
                else:
                    data = _default_data()
                result = fn(data)
                if write:
                    data["updated_at"] = _utc_now()
                    _atomic_write(self.store_path, data)
                return result
            finally:
                fcntl.flock(lock, fcntl.LOCK_UN)

    def load(self) -> dict[str, Any]:
        return self._with_lock(False, lambda data: data)

    def register_role(self, role_id: str, metadata: dict[str, Any]) -> dict[str, Any]:
        def op(data: dict[str, Any]) -> dict[str, Any]:
            existing = data["roles"].get(role_id, {})
            merged = {**existing, **metadata, "role_id": role_id, "updated_at": _utc_now()}
            data["roles"][role_id] = merged
            return merged

        return self._with_lock(True, op)

    def register_task(
        self,
        task_id: str,
        lane: str,
        assigned_role: str,
        parent_role: str,
        input_refs: list[str],
        output_path: str,
        acceptance_criteria: list[str],
        status: str = "QUEUED",
        metadata: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        def op(data: dict[str, Any]) -> dict[str, Any]:
            now = _utc_now()
            existing = data["tasks"].get(task_id)
            task = {
                "task_id": task_id,
                "lane": lane,
                "assigned_role": assigned_role,
                "parent_role": parent_role,
                "input_refs": input_refs,
                "output_path": output_path,
                "acceptance_criteria": acceptance_criteria,
                "status": status,
                "checkpoints": existing.get("checkpoints", []) if existing else [],
                "recovery_history": existing.get("recovery_history", []) if existing else [],
                "metadata": {**(existing.get("metadata", {}) if existing else {}), **(metadata or {})},
                "created_at": existing["created_at"] if existing else now,
                "updated_at": now,
            }
            data["tasks"][task_id] = task
            return task

        return self._with_lock(True, op)

    def save_checkpoint(
        self,
        task_id: str,
        role_id: str,
        session_id: str,
        step_completed: int,
        state_payload: dict[str, Any],
        artifact_sha256: str | None = None,
    ) -> dict[str, Any]:
        def op(data: dict[str, Any]) -> dict[str, Any]:
            if task_id not in data["tasks"]:
                raise KeyError(f"Unknown task_id: {task_id}")
            task = data["tasks"][task_id]
            cp = {
                "checkpoint_index": len(task["checkpoints"]) + 1,
                "step_completed": step_completed,
                "role_id": role_id,
                "session_id": session_id,
                "artifact_sha256": artifact_sha256,
                "state_payload": state_payload,
                "saved_at": _utc_now(),
            }
            task["checkpoints"].append(cp)
            task["last_checkpoint"] = cp
            task["updated_at"] = cp["saved_at"]
            return cp

        return self._with_lock(True, op)

    def replace_session(
        self,
        role_id: str,
        old_session_id: str,
        new_session_id: str,
        provider_model: str,
        reason: str = "session_restart_or_provider_failover",
    ) -> dict[str, Any]:
        """Replace backing model session while preserving logical role, tasks, checkpoints, and decisions."""
        def op(data: dict[str, Any]) -> dict[str, Any]:
            role = data["roles"].setdefault(role_id, {"role_id": role_id})
            history = role.setdefault("session_history", [])
            history.append({
                "old_session_id": old_session_id,
                "new_session_id": new_session_id,
                "provider_model": provider_model,
                "reason": reason,
                "replaced_at": _utc_now(),
            })
            role["active_session_id"] = new_session_id
            role["provider_model"] = provider_model
            role["updated_at"] = _utc_now()
            return role

        return self._with_lock(True, op)

    def recover_from_checkpoint(
        self,
        task_id: str,
        new_worker_session_id: str,
        supervisor_role: str = "L0",
    ) -> dict[str, Any]:
        """Load the last valid checkpoint for a task and compute the resume step (step_completed + 1)."""
        def op(data: dict[str, Any]) -> dict[str, Any]:
            if task_id not in data["tasks"]:
                raise KeyError(f"Unknown task_id: {task_id}")
            task = data["tasks"][task_id]
            checkpoints = task.get("checkpoints", [])
            last_cp = checkpoints[-1] if checkpoints else None
            resume_step = (last_cp["step_completed"] + 1) if last_cp else 1
            recovery_record = {
                "recovered_at": _utc_now(),
                "supervisor_role": supervisor_role,
                "new_worker_session_id": new_worker_session_id,
                "resumed_from_checkpoint_index": last_cp["checkpoint_index"] if last_cp else 0,
                "resumed_from_step": last_cp["step_completed"] if last_cp else 0,
                "next_step": resume_step,
                "state_payload": last_cp["state_payload"] if last_cp else {},
            }
            task["recovery_history"].append(recovery_record)
            task["status"] = "RECOVERED_RESUMING"
            task["updated_at"] = recovery_record["recovered_at"]
            return recovery_record

        return self._with_lock(True, op)

    def add_repair_task(self, gate_name: str, reason: str, context: dict[str, Any]) -> dict[str, Any]:
        def op(data: dict[str, Any]) -> dict[str, Any]:
            digest = hashlib.sha256(f"{gate_name}:{reason}:{_utc_now()}".encode()).hexdigest()[:8]
            repair_id = f"REPAIR-{digest}"
            item = {
                "repair_task_id": repair_id,
                "gate_name": gate_name,
                "reason": reason,
                "context": context,
                "status": "OPEN",
                "created_at": _utc_now(),
            }
            data["repair_tasks"].append(item)
            return item

        return self._with_lock(True, op)

    def record_decision(self, decision_id: str, summary: str, source: str) -> dict[str, Any]:
        def op(data: dict[str, Any]) -> dict[str, Any]:
            item = {
                "decision_id": decision_id,
                "summary": summary,
                "source": source,
                "recorded_at": _utc_now(),
            }
            data["decisions"].append(item)
            return item

        return self._with_lock(True, op)


if __name__ == "__main__":
    store = TaskCheckpointStore()
    snap = store.load()
    print(json.dumps({
        "store_path": str(store.store_path),
        "roles": len(snap.get("roles", {})),
        "tasks": len(snap.get("tasks", {})),
        "decisions": len(snap.get("decisions", [])),
        "repair_tasks": len(snap.get("repair_tasks", [])),
    }, indent=2))
