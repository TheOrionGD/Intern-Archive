# Technology Stack — Kryptliz

## 1. Overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Client-Side Language | JavaScript (ES6+) | — | `Paskrypan` strength analysis, CSPRNG, HIBP lookup; `VigilCage` web console |
| Markup & Styling | DHTML (HTML5, CSS3, Browser APIs) | — | Static UI (`Paskrypan`) & local console (`VigilCage/web/index.html`) |
| Lab Automation Language | Python | 3.10+ | `VigilCage` capture, remediation, HTTP server, verification |
| Python Standard Library | `http.server`, `threading`, `hashlib`, `json` | 3.10+ | Local web server, concurrency, SHA-256 manifests |
| Third-Party Python | `pynput`, `psutil` | Latest | Input capture simulation & process scanning/termination |
| Client-Side Library | `zxcvbn.js` | — | Local password strength & crack-time estimation |
| External API | Have I Been Pwned (HIBP) Pwned Passwords | v3 Range | K-anonymity SHA-1 prefix breach lookup |

## 2. Configured vs. Operationally Verified

- **Verified:** `Paskrypan` static execution in browser; `VigilCage` Python 3.10+ scripts and `tests/verify_system.py` in isolated Windows VM.
- **External Dependency:** HIBP Range API requires internet connectivity for live breach checks; all other features run offline.

See [Paskrypan/TECH_STACK.md](Paskrypan/TECH_STACK.md) and [VigilCage/TECH_STACK.md](VigilCage/TECH_STACK.md) for sub-project details.
