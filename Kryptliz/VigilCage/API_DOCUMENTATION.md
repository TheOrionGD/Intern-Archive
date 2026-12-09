# API Documentation — VigilCage

Base URL: `http://127.0.0.1:8080` (served by `src/gui_server.py`).
Authentication: None (localhost-only lab console).

## Endpoints

### `GET /` or `GET /index.html`
- **Response:** `200 OK` (`text/html`) — Serves `web/index.html`.

### `GET /api/status`
- **Response (`200 OK`):**
```json
{
  "capture_running": false,
  "capture_pid": null,
  "active_logs": [],
  "quarantined_files": ["keys_HOST_20261209_120000_a1b2c3d4.jsonl.quarantined"],
  "audit_entries": []
}
```

### `POST /api/start`
- **Action:** Launches `src/lab_keylogger.py --seconds 30` with `LAB_MODE=1`.
- **Response (`200 OK`):** `{"ok": true, "message": "Started capture (PID 1234)"}`

### `POST /api/type`
- **Request Body:** `{"text": "lab_test_123"}`
- **Response (`200 OK`):** `{"ok": true, "message": "Typed 12 character(s)."}`
- **Error (`400 Bad Request`):** `{"ok": false, "message": "No text provided"}`

### `POST /api/remediate`
- **Action:** Runs `src/remediate.py --sandbox lab_logs`.
- **Response (`200 OK`):** `{"ok": true, "output": "..."}`

### `POST /api/verify`
- **Action:** Runs `tests/verify_system.py`.
- **Response (`200 OK`):** `{"ok": true, "output": "PASS: ..."}`

## Related Documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) · [USER_FLOW.md](USER_FLOW.md)
