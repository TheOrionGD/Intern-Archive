# System Architecture — VigilCage

## 1. Architecture Overview
VigilCage uses a modular local client-server and CLI architecture:
- **`src/lab_keylogger.py`**: Standalone capture process gated by `LAB_MODE=1`.
- **`src/remediate.py`**: Standalone blue-team detector/remediator using `psutil`.
- **`src/gui_server.py`**: `ThreadingHTTPServer` bridging `web/index.html` to the Python modules via `subprocess`.
- **`tests/verify_system.py`**: Automated E2E test orchestrator.
- **`lab_logs/`**: File-based persistence layer for logs, manifests, quarantined files, and audit records.

## 2. Component Diagram
```mermaid
flowchart LR
    UI["web/index.html (DHTML/JS)"] -->|HTTP GET/POST| SRV["src/gui_server.py"]
    SRV -->|subprocess| KL["src/lab_keylogger.py"]
    SRV -->|subprocess| REM["src/remediate.py"]
    SRV -->|subprocess| VER["tests/verify_system.py"]
    KL -->|writes| LOGS["lab_logs/"]
    REM -->|scans & quarantines| LOGS
    REM -->|terminates| KL
```

## 3. Known Architectural Limitations
- Single-host, localhost-only (`127.0.0.1:8080`).
- No database server; relies on filesystem atomic renames and JSONL append-only logs.

## 4. Related Documentation
- [API_DOCUMENTATION.md](API_DOCUMENTATION.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)
