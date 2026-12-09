# Database & Storage Schema — VigilCage

VigilCage does not use a relational or NoSQL database server; it uses structured file-based storage in `lab_logs/`.

## 1. Capture Log (`lab_logs/keys_<host>_<timestamp>_<session_id>.jsonl`)
Newline-delimited JSON records:
- `ts` (string, ISO-8601 UTC): Event timestamp.
- `event` (string): `"session_start"`, `"key"`, `"mouse_click"`, `"clipboard"`, `"heartbeat"`, `"stop"`, `"session_end"`.
- `session_id` (string, 8-char hex): Unique session identifier.
- `kind` / `value` (strings, for `key`): `"char"` or `"special"` and key value.
- `window` (string | null): Foreground window title.

## 2. Chain-of-Custody Manifest (`lab_logs/manifest_<session_id>.json`)
- `session_id` (string), `host` (string), `user` (string)
- `start_utc` (string), `end_utc` (string), `reason` (string)
- `log_file` (string), `log_sha256` (string), `log_bytes` (integer)

## 3. Remediation Audit Log (`lab_logs/remediation_audit.jsonl`)
- `ts` (string, ISO-8601 UTC)
- `is_admin` (boolean)
- `processes_actioned` (array of `{pid, name, reason, status}`)
- `files_quarantined` (array of `{original, quarantined}`)

## 4. Related Documentation
- [ARCHITECTURE.md](ARCHITECTURE.md) · [SECURITY.md](SECURITY.md)
