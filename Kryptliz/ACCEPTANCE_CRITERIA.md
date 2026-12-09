# Acceptance Criteria — Kryptliz

## 1. Paskrypan

| ID | Criterion | Verification |
|---|---|---|
| AC-P01 | Password strength and crack-time update in real time via `zxcvbn.js` | Verified in browser (`src/app.html`) |
| AC-P02 | Generated passwords use `window.crypto.getRandomValues` and include selected categories | Verified in `src/script.js` |
| AC-P03 | HIBP lookup sends only 5-char SHA-1 prefix | Verified in `src/script.js` |

## 2. VigilCage

| ID | Criterion | Verification |
|---|---|---|
| AC-V01 | Capture refuses to start without `LAB_MODE=1` | Verified by `tests/verify_system.py` |
| AC-V02 | Capture stops at 60s or 1MB and writes SHA-256 `manifest_<id>.json` | Verified in `lab_logs/` |
| AC-V03 | `remediate.py` terminates offending PIDs, protects whitelisted processes, and quarantines logs | Verified in `remediation_audit.jsonl` |

See [Paskrypan/ACCEPTANCE_CRITERIA.md](Paskrypan/ACCEPTANCE_CRITERIA.md) and [VigilCage/ACCEPTANCE_CRITERIA.md](VigilCage/ACCEPTANCE_CRITERIA.md).
