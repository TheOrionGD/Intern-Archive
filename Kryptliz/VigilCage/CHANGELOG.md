# Changelog — VigilCage

All notable changes to this repository are documented here.

## [Unreleased] — 2024–2026
### Added
- `src/lab_keylogger.py`: Sandboxed, self-limiting capture with `LAB_MODE=1`, `lab_logs/` path validation, 60s/1 MB caps, JSONL + `.txt` + `manifest_<id>.json` (SHA-256).
- `src/remediate.py`: `psutil` process scanner (`cmdline` + `memory_maps`), Windows critical process whitelist, `.quarantined` file renaming, and `remediation_audit.jsonl`.
- `tests/verify_system.py`: Automated end-to-end `PASS`/`FAIL` verification harness.
- `src/gui_server.py` & `web/index.html`: Local `ThreadingHTTPServer` + DHTML/JS console with 50% Silver / 40% Gold / 10% Grey palette.
- `assets/documentation/project-banner.svg`: SVG project banner.
- Full SDLC directory structure (`src/`, `web/`, `tests/`, `docs/`, `lab_logs/`) and documentation suite.
