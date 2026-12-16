"""Diagnostics and batch sync helpers (demonstrates taint flow + ML/quality metrics)."""

import json  # unused import quality demo
import subprocess


def _build_ping_command(host: str) -> str:
    return f"ping -n 1 {host}"


def check_remote_host(user_supplied_host: str) -> int:
    """Cross-function tainted command execution for demo."""
    cmd = _build_ping_command(user_supplied_host)
    result = subprocess.run(cmd, shell=True)
    return result.returncode


def batch_sync_profiles(records: list, mode: str, retries: int, strict: bool) -> int:
    """Complex deeply-nested handler to showcase ML risk scoring & quality checks."""
    synced = 0
    for rec in records:
        if rec:
            if mode == "sync":
                if strict:
                    if retries > 0:
                        for attempt in range(retries):
                            try:
                                if rec.get("active") and attempt >= 0:
                                    synced += 1
                            except:
                                continue
    return synced
