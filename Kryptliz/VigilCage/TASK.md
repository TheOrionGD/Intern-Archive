# Development Task Tracking — VigilCage

## 1. Completed Tasks
- [x] Implement `src/lab_keylogger.py` with `LAB_MODE=1`, `lab_logs/` path validation, 60s/1 MB caps, JSONL + `.txt` + `manifest_<id>.json`.
- [x] Implement `src/remediate.py` with Windows process whitelist, `cmdline` + `memory_maps` detection, PID termination, `.quarantined` renaming, and `remediation_audit.jsonl`.
- [x] Implement `tests/verify_system.py` end-to-end `PASS`/`FAIL` harness and verify execution.
- [x] Implement `src/gui_server.py` and `web/index.html` with 50% Silver / 40% Gold / 10% Grey palette and live `/api/*` endpoints.
- [x] Organize repository into SDLC layout (`src/`, `web/`, `tests/`, `docs/`, `lab_logs/`).
- [x] Create `assets/documentation/project-banner.svg` and comprehensive `README.md`.

## 2. Pending / Future Tasks
- [ ] Add `pytest` unit tests for `validate_sandbox_path()` and `LOG_PATTERNS`.
- [ ] Add configurable `--seconds` and `--bytes` inputs to `web/index.html`.
- [ ] Add a `LICENSE` choice when confirmed by the repository owner.

## 3. Verification Evidence
- `python tests/verify_system.py` exited with code `0` (`PASS: Process terminated and 9 file(s) quarantined.`).

## 4. Related Documentation
- [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) · [CHANGELOG.md](CHANGELOG.md)
