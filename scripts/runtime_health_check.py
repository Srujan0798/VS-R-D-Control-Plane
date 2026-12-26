#!/usr/bin/env python3
"""V8 runtime health snapshot and circuit breaker; no destructive process actions."""

import datetime
import fcntl
import json
import os
from pathlib import Path
import platform
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "04_dispatch" / "RUNTIME_HEALTH_DASHBOARD.json"
EVENTS = ROOT / "04_dispatch" / "runtime_health_events.jsonl"
STATE = ROOT / "04_dispatch" / "runtime_health_state.json"
LOCK = Path.home() / ".vs-rdcp" / "runtime_health_check.lock"
PASEO = "/Applications/Paseo.app/Contents/Resources/bin/paseo"


def run(command):
    return subprocess.run(command, capture_output=True, text=True, check=False)


def main():
    LOCK.parent.mkdir(parents=True, exist_ok=True)
    with LOCK.open("w") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            print(json.dumps({"status": "ALREADY_RUNNING"}))
            return

        config = json.loads((Path.home() / ".paseo" / "config.json").read_text())
        providers = config.get("agents", {}).get("providers", {})
        owned_config = {}
        for name in ("opencode", "nvidia-nim"):
            env = providers.get(name, {}).get("env", {})
            owned_config[name] = bool(env) and bool(env.get("PATH"))

        processes = run(["ps", "-axo", "pid,ppid,lstart,command"]).stdout.splitlines()
        owned_processes = [
            line.strip()
            for line in processes
            if "opencode serve" in line and "--port 0" in line
        ]
        legacy_processes = [
            line.strip()
            for line in processes
            if "opencode serve" in line and "--service" in line
        ]
        listeners = run(["lsof", "-nP", "-iTCP", "-sTCP:LISTEN"]).stdout.splitlines()
        owned_listeners = sorted(
            {
                int(match.group(1))
                for line in listeners
                if "opencode" in line
                for match in [re.search(r"127\.0\.0\.1:(\d+)", line)]
                if match and int(match.group(1)) != 49374
            }
        )
        legacy_listener = any(
            "opencode" in line and "127.0.0.1:49374" in line for line in listeners
        )

        agent_result = run([PASEO, "agent", "ls", "--json"])
        agents = json.loads(agent_result.stdout) if agent_result.returncode == 0 else []
        running = [agent for agent in agents if agent.get("status") == "running"]
        opencode_running = [
            agent for agent in running if str(agent.get("provider", "")).startswith("opencode/")
        ]
        def is_nvidia_l2(agent):
            if not str(agent.get("provider", "")).startswith("nvidia-nim/"):
                return False
            labels = agent.get("labels") or {}
            level = str(labels.get("level", "")).lower()
            name = " ".join(
                str(agent.get(key, ""))
                for key in ("name", "title")
            )
            return (
                agent.get("id") == "2a3aa31c-bfa3-4bac-8c7e-f7277890d696"
                or level == "l2"
                or "VS-L2-ORCHESTRATOR" in name
            )

        independent_l2 = any(is_nvidia_l2(agent) for agent in running)
        persistent_l2 = any(
            agent.get("id") == "2a3aa31c-bfa3-4bac-8c7e-f7277890d696"
            and str(agent.get("provider", "")).startswith("nvidia-nim/")
            for agent in running
        )

        owned_ready = bool(owned_processes and owned_listeners)
        all_owned_configured = all(owned_config.values())
        if not all_owned_configured:
            runtime_state = "CONFIGURATION_ERROR"
            failure = True
        elif owned_ready or opencode_running:
            runtime_state = "HEALTHY" if owned_ready else "DEGRADED_LEGACY_ONLY"
            failure = not owned_ready and bool(opencode_running)
        elif legacy_listener:
            runtime_state = "STANDBY_LEGACY_DRAIN"
            failure = False
        else:
            runtime_state = "STANDBY_OWNED"
            failure = False

        previous = json.loads(STATE.read_text()) if STATE.exists() else {}
        failures = previous.get("consecutive_unhealthy", 0) + 1 if failure else 0
        circuit_open = failures >= 3
        now = datetime.datetime.now(datetime.timezone.utc).isoformat()
        snapshot = {
            "checked_at": now,
            "platform": platform.system(),
            "supervisor": "Paseo daemon owned OpenCode runtime; no competing launchd service",
            "owned_mode": {
                "configured": owned_config,
                "processes": owned_processes,
                "listening_ports": owned_listeners,
                "readiness": "30s startup bound + authenticated server.info in Paseo V2Runtime.start",
                "recovery": "failed generation is evicted; next acquire starts a fresh dynamic-port server from checkpoint",
            },
            "legacy_49374": {
                "processes": legacy_processes,
                "listener": legacy_listener,
                "new_dispatch_allowed": False,
                "disposition": "drain older sessions; do not kill underneath active work",
            },
            "agents": {
                "running_total": len(running),
                "opencode_running": len(opencode_running),
                "independent_nvidia_nim_l2_running": independent_l2,
                "persistent_nvidia_nim_l2_running": persistent_l2,
            },
            "runtime_state": runtime_state,
            "consecutive_unhealthy": failures,
            "circuit_breaker": {
                "state": "OPEN" if circuit_open else "CLOSED",
                "threshold": 3,
                "opencode_new_dispatch_allowed": not circuit_open,
                "action": "after bounded failures, preserve checkpoints and route eligible work to independent providers; never mark all agents failed",
            },
        }
        OUT.write_text(json.dumps(snapshot, indent=2) + "\n")
        STATE.write_text(json.dumps({"consecutive_unhealthy": failures}) + "\n")
        event = {
            "time": now,
            "state": runtime_state,
            "owned_ports": owned_listeners,
            "legacy_listener": legacy_listener,
            "independent_l2": independent_l2,
            "persistent_l2": persistent_l2,
            "circuit_open": circuit_open,
        }
        with EVENTS.open("a") as handle:
            handle.write(json.dumps(event, separators=(",", ":")) + "\n")
        print(json.dumps({"output": str(OUT), "state": runtime_state, "circuit_open": circuit_open}, indent=2))


if __name__ == "__main__":
    main()
