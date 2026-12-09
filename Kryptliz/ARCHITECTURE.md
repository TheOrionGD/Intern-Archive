# System Architecture — Kryptliz

## 1. Architecture Overview

Kryptliz is organized as a dual-project monorepo containing two independent, self-contained security applications:

```mermaid
flowchart TD
    Root["Kryptliz (p:\intern\Kryptliz)"] --> P["Paskrypan/ (Static DHTML)"]
    Root --> V["VigilCage/ (Python 3.10+ & DHTML)"]
    P --> P1["index.html & src/app.html"]
    P1 --> P2["src/script.js + src/zxcvbn.js"]
    P2 --> HIBP["HIBP Range API (5-char SHA-1 prefix)"]
    V --> V1["src/gui_server.py (127.0.0.1:8080)"]
    V1 --> V2["web/index.html"]
    V --> V3["src/lab_keylogger.py (LAB_MODE=1)"]
    V --> V4["src/remediate.py (psutil + quarantine)"]
    V3 --> Logs["lab_logs/ (manifests & .jsonl)"]
    V4 --> Logs
```

## 2. Module Responsibilities

- **`Paskrypan/`**: Pure client-side architecture. No backend server; all computation occurs in the browser.
- **`VigilCage/`**: Local CLI + HTTP controller architecture. `gui_server.py` serves `web/index.html` and coordinates `lab_keylogger.py` and `remediate.py`, persisting forensic artifacts in `lab_logs/`.

See [Paskrypan/ARCHITECTURE.md](Paskrypan/ARCHITECTURE.md) and [VigilCage/ARCHITECTURE.md](VigilCage/ARCHITECTURE.md) for detailed component diagrams.
