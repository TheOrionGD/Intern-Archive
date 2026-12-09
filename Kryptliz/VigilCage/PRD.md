# Product Requirements Document (PRD) — VigilCage

## 1. Product Overview & Vision
**VigilCage** is a defensive-lab-only endpoint detection and sandboxed input-capture simulation toolkit for isolated Windows virtual machines. Developed during a Cybersecurity Internship at **Adaovi (June – July 2024)**, it enables students, security analysts, and instructors to safely demonstrate and test endpoint detection without introducing uncontrolled spyware.

## 2. Problem Statement & Objectives
- **Problem:** Teaching endpoint detection requires simulating keystroke/clipboard capture, which carries risks of accidental execution, unbounded disk usage, and lack of forensic chain-of-custody.
- **Objectives:**
  1. Enforce mandatory in-code safety gates (`LAB_MODE=1`, `lab_logs/` path confinement, 60s/1 MB caps).
  2. Produce structured forensic artifacts (`.jsonl`, `.txt` mirror, SHA-256 `manifest_<id>.json`).
  3. Automate blue-team detection, process termination, file quarantine, and audit logging.
  4. Provide both a CLI verification harness and a local DHTML/JS web console.

## 3. Target Users & Personas
- **Security Student:** Runs guided attack-and-detect exercises on an isolated VM.
- **Blue-Team / SOC Analyst:** Tests process-detection rules (`psutil`) and inspects quarantine/audit logs.
- **Lab Instructor:** Uses `tests/verify_system.py` for automated `PASS`/`FAIL` verification.

## 4. Functional Requirements
| ID | Requirement | Status |
|---|---|---|
| FR-1 | Refuse execution unless `LAB_MODE=1` is set | Implemented & Verified |
| FR-2 | Restrict all file writes to `lab_logs/` | Implemented & Verified |
| FR-3 | Auto-stop on `--seconds` (60s) or `--bytes` (1 MB) or `ESC`/`SIGINT`/`SIGTERM` | Implemented & Verified |
| FR-4 | Emit `.jsonl`, `.txt` mirror, and `manifest_<id>.json` (SHA-256) | Implemented & Verified |
| FR-5 | Scan processes via `psutil` (`cmdline` + `memory_maps`), skip critical Windows whitelist, kill offending PID | Implemented & Verified |
| FR-6 | Quarantine matching logs (`.quarantined`) and write `remediation_audit.jsonl` | Implemented & Verified |
| FR-7 | Local web console (`src/gui_server.py` + `web/index.html`) | Implemented |

## 5. Non-Functional Requirements
- **Safety:** Zero network exfiltration, zero persistence/autoruns, zero obfuscation/evasion.
- **Portability:** Python 3.10+ on Windows 10/11 with graceful fallback for optional `pywin32` and `pyperclip`.
- **Auditability:** All remediation actions recorded in `lab_logs/remediation_audit.jsonl`.

## 6. Product Scope & Limitations
- **In Scope:** Isolated Windows VM lab simulation, local HTTP console (`127.0.0.1:8080`), CLI verification.
- **Out of Scope:** Production EDR deployment, persistence, stealth, network exfiltration, multi-user authentication.

## 7. Related Documentation
- [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)
