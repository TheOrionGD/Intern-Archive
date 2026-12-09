# User Journey Documentation — Kryptliz

## 1. Paskrypan User Flow

```mermaid
flowchart LR
    A["Open Paskrypan/index.html"] --> B["Navigate to src/app.html"]
    B --> C["Enter or Generate Password"]
    C --> D["View zxcvbn.js Strength & Crack Time"]
    C --> E["Check HIBP Breach Exposure (SHA-1 Prefix)"]
```

## 2. VigilCage User Flow

```mermaid
flowchart LR
    A["Set LAB_MODE=1 in Windows VM"] --> B["Run gui_server.py (127.0.0.1:8080) or CLI"]
    B --> C["Start Gated Capture (lab_keylogger.py)"]
    C --> D["Run Remediation (remediate.py)"]
    D --> E["Verify Quarantined Logs & Manifests"]
```

See [Paskrypan/USER_FLOW.md](Paskrypan/USER_FLOW.md) and [VigilCage/USER_FLOW.md](VigilCage/USER_FLOW.md) for detailed step-by-step journeys.
