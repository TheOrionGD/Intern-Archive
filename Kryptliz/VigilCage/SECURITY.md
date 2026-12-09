# Security Policy — VigilCage

## 1. Intended Use & Scope
VigilCage is strictly for **authorized, isolated virtual machine labs**. Running input-capture software on any system you do not own or lack explicit written authorization to test is illegal.

## 2. Implemented Security Controls
- **`LAB_MODE=1` Gate:** `src/lab_keylogger.py` refuses to start unless `LAB_MODE=1` is set.
- **Path Confinement:** `validate_sandbox_path()` rejects any `--sandbox` path outside `lab_logs/`.
- **Hard Caps:** Capture auto-stops at `--seconds` (default 60s) or `--bytes` (default 1 MB).
- **No Network Exfiltration:** Zero outbound sockets; `gui_server.py` binds to `127.0.0.1` only.
- **Process Whitelist:** `src/remediate.py` skips critical Windows system processes (`svchost.exe`, `explorer.exe`, `lsass.exe`, `winlogon.exe`, `csrss.exe`, `services.exe`, `system`).

## 3. Known Security Limitations
- `src/gui_server.py` has no authentication and is intended only for `127.0.0.1` on an isolated VM.

## 4. Reporting a Vulnerability
Report security issues responsibly to the maintainer via GitHub (`https://github.com/TheOrionGD`).
