"""
gui_server.py
-------------
Lightweight Python backend (stdlib http.server) serving a DHTML/JS frontend
for the isolated endpoint detection lab.

Endpoints:
  GET  /              -> serves index.html
  GET  /api/status    -> returns lab status, logs, quarantined files, and audit log
  POST /api/start     -> starts lab_keylogger.py (with LAB_MODE=1)
  POST /api/remediate -> runs remediate.py
  POST /api/verify    -> runs verify_system.py

Usage:
  python gui_server.py --port 8080
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

SRC_DIR = Path(__file__).resolve().parent
ROOT_DIR = SRC_DIR.parent
LOG_DIR = ROOT_DIR / "lab_logs"
INDEX_HTML = ROOT_DIR / "web" / "index.html"
AUDIT_LOG = LOG_DIR / "remediation_audit.jsonl"

_capture_proc: subprocess.Popen | None = None


def get_status() -> dict:
    global _capture_proc
    running = _capture_proc is not None and _capture_proc.poll() is None
    pid = _capture_proc.pid if running else None

    LOG_DIR.mkdir(parents=True, exist_ok=True)
    active_logs = sorted(
        [p.name for p in LOG_DIR.iterdir() if p.is_file() and (p.name.startswith("keys_") or p.name.startswith("manifest_")) and not p.name.endswith(".quarantined")]
    )
    quarantined = sorted([p.name for p in LOG_DIR.glob("*.quarantined")])

    audit_entries = []
    if AUDIT_LOG.exists():
        lines = AUDIT_LOG.read_text(encoding="utf-8").strip().splitlines()
        for line in lines[-10:]:
            try:
                audit_entries.append(json.loads(line))
            except json.JSONDecodeError:
                pass

    return {
        "capture_running": running,
        "capture_pid": pid,
        "active_logs": active_logs,
        "quarantined_files": quarantined,
        "audit_entries": list(reversed(audit_entries)),
    }


class LabHandler(BaseHTTPRequestHandler):
    def _send_json(self, data: dict, status: int = 200) -> None:
        body = json.dumps(data).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self) -> None:
        if self.path == "/" or self.path == "/index.html":
            if not INDEX_HTML.exists():
                self.send_error(404, "index.html not found")
                return
            body = INDEX_HTML.read_bytes()
            self.send_response(200)
            self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)
        elif self.path == "/api/status":
            self._send_json(get_status())
        else:
            self.send_error(404, "Not found")

    def do_POST(self) -> None:
        global _capture_proc
        if self.path == "/api/start":
            if _capture_proc is not None and _capture_proc.poll() is None:
                self._send_json({"ok": False, "message": f"Already running (PID {_capture_proc.pid})"})
                return
            env = os.environ.copy()
            env["LAB_MODE"] = "1"
            _capture_proc = subprocess.Popen(
                [sys.executable, str(SRC_DIR / "lab_keylogger.py"), "--seconds", "30"],
                env=env,
                cwd=str(ROOT_DIR),
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            self._send_json({"ok": True, "message": f"Started capture (PID {_capture_proc.pid})"})

        elif self.path == "/api/remediate":
            res = subprocess.run(
                [sys.executable, str(SRC_DIR / "remediate.py"), "--sandbox", str(LOG_DIR)],
                cwd=str(ROOT_DIR),
                capture_output=True,
                text=True,
                check=False,
            )
            self._send_json({"ok": res.returncode == 0, "output": res.stdout.strip()})

        elif self.path == "/api/type":
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length).decode("utf-8")) if length else {}
            text = str(payload.get("text", ""))
            if not text:
                self._send_json({"ok": False, "message": "No text provided"}, status=400)
                return
            try:
                from pynput.keyboard import Controller
                Controller().type(text)
                self._send_json({"ok": True, "message": f"Typed {len(text)} character(s)."})
            except Exception as exc:
                self._send_json({"ok": False, "message": str(exc)}, status=500)

        elif self.path == "/api/verify":
            res = subprocess.run(
                [sys.executable, str(ROOT_DIR / "tests" / "verify_system.py")],
                cwd=str(ROOT_DIR),
                capture_output=True,
                text=True,
                check=False,
            )
            self._send_json({"ok": res.returncode == 0, "output": (res.stdout + "\n" + res.stderr).strip()})

        else:
            self.send_error(404, "Not found")

    def log_message(self, format: str, *args) -> None:
        pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Local web GUI for the endpoint detection lab.")
    parser.add_argument("--host", default="127.0.0.1", help="Bind address (default 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8080, help="Port (default 8080)")
    args = parser.parse_args()

    server = ThreadingHTTPServer((args.host, args.port), LabHandler)
    print(f"[*] Lab GUI running at http://{args.host}:{args.port}")
    print("[*] Press Ctrl+C to stop.")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\n[*] Shutting down GUI server.")
        server.server_close()


if __name__ == "__main__":
    main()
