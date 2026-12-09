"""
remediate.py
------------
Blue-team detector & auto-remediation script for the isolated lab.

Capabilities:
  1. Scans running processes via psutil, skipping a whitelist of critical Windows processes.
  2. Detects processes with 'pynput' loaded in memory_maps() (catches renamed scripts).
  3. Terminates offending PIDs (excluding itself).
  4. Scans C:\\Temp\\Lab for sandbox log/manifest patterns and quarantines them (.quarantined).
  5. Writes a structured JSONL audit log to C:\\Temp\\Lab\\remediation_audit.jsonl.

Requires: pip install psutil
"""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

import psutil

DEFAULT_SANDBOX = Path(__file__).resolve().parent.parent / "lab_logs"
CRITICAL_WHITELIST = {
    "system",
    "system idle process",
    "svchost.exe",
    "explorer.exe",
    "lsass.exe",
    "winlogon.exe",
    "csrss.exe",
    "services.exe",
}

LOG_PATTERNS = [
    re.compile(r"^keys_[A-Za-z0-9_\-]+\.(jsonl|txt)$"),
    re.compile(r"^manifest_[0-9a-f]{8}\.json$"),
]


def is_admin() -> bool:
    """Check whether the current Windows process has Administrator privileges."""
    try:
        return bool(ctypes.windll.shell32.IsUserAnAdmin())
    except Exception:
        return False


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="milliseconds")


def detect_and_kill_processes() -> list[dict]:
    """Scan processes for loaded pynput modules and terminate matching PIDs."""
    actions: list[dict] = []
    my_pid = os.getpid()

    for proc in psutil.process_iter(["pid", "name", "cmdline"]):
        pid = proc.info["pid"]
        name = (proc.info.get("name") or "").lower()
        cmdline = " ".join(proc.info.get("cmdline") or []).lower()

        if pid == my_pid or name in CRITICAL_WHITELIST:
            continue

        matched_reason = None
        if "lab_keylogger" in cmdline:
            matched_reason = "lab_keylogger_cmdline"
        else:
            try:
                if any("pynput" in m.path.lower() for m in proc.memory_maps()):
                    matched_reason = "pynput_memory_map"
            except (psutil.AccessDenied, psutil.NoSuchProcess):
                pass

        if matched_reason:
            try:
                proc.terminate()
                proc.wait(timeout=3)
                status = "terminated"
            except psutil.TimeoutExpired:
                proc.kill()
                status = "killed"
            except (psutil.NoSuchProcess, psutil.AccessDenied) as exc:
                status = f"error: {exc}"

            actions.append({"pid": pid, "name": name, "reason": matched_reason, "status": status})

    return actions


def quarantine_logs(sandbox: Path) -> list[dict]:
    """Rename matching lab log/manifest files with a .quarantined suffix."""
    quarantined: list[dict] = []
    if not sandbox.exists():
        return quarantined

    for item in sandbox.iterdir():
        if not item.is_file():
            continue
        if any(pat.search(item.name) for pat in LOG_PATTERNS):
            target = item.with_name(item.name + ".quarantined")
            item.rename(target)
            quarantined.append({"original": str(item), "quarantined": str(target)})

    return quarantined


def write_audit_log(sandbox: Path, proc_actions: list[dict], file_actions: list[dict]) -> Path:
    """Append a remediation event to the audit log."""
    sandbox.mkdir(parents=True, exist_ok=True)
    audit_path = sandbox / "remediation_audit.jsonl"
    record = {
        "ts": utc_now_iso(),
        "is_admin": is_admin(),
        "processes_actioned": proc_actions,
        "files_quarantined": file_actions,
    }
    with audit_path.open("a", encoding="utf-8") as fh:
        fh.write(json.dumps(record) + "\n")
    return audit_path


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(description="Detect and remediate lab keylogger artifacts.")
    parser.add_argument("--sandbox", default=str(DEFAULT_SANDBOX), help="Lab folder to scan")
    args = parser.parse_args(argv)

    sandbox = Path(args.sandbox).resolve()
    proc_actions = detect_and_kill_processes()
    file_actions = quarantine_logs(sandbox)
    audit_path = write_audit_log(sandbox, proc_actions, file_actions)

    print(f"[*] Admin privileges : {is_admin()}")
    print(f"[*] Processes killed : {len(proc_actions)}")
    print(f"[*] Files quarantined: {len(file_actions)}")
    print(f"[*] Audit log        : {audit_path}")


if __name__ == "__main__":
    main()
