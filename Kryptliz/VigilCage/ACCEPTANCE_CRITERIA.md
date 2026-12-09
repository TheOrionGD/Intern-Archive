# Acceptance Criteria — VigilCage

## 1. `LAB_MODE=1` Safety Gate (`src/lab_keylogger.py`)
- **Precondition:** `LAB_MODE` is unset or `!= "1"`.
- **Expected:** Process exits immediately with `SystemExit` and writes zero files.

## 2. Sandbox Path Validation (`src/lab_keylogger.py`)
- **Precondition:** `--sandbox C:\Windows\Temp` passed.
- **Expected:** `validate_sandbox_path()` rejects the path and exits immediately.

## 3. End-to-End Detection & Quarantine (`tests/verify_system.py`)
- **Precondition:** Dependencies installed (`pynput`, `psutil`).
- **Expected:** `python tests/verify_system.py` exits with code `0` and prints `PASS: Process terminated and <N> file(s) quarantined.`
- **Status:** Verified passing.

## 4. Related Documentation
- [PRD.md](PRD.md) · [TASK.md](TASK.md)
