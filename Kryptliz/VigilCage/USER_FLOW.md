# User Flow — VigilCage

## 1. User Roles
- **Lab Operator (Student / Analyst / Instructor):** Full local access to CLI scripts and `http://127.0.0.1:8080`.

## 2. Main Web Console Journey
```mermaid
flowchart TD
    A["Start gui_server.py"] --> B["Open http://127.0.0.1:8080"]
    B --> C["Click Start Capture (30s)"]
    C --> D["Type Test String / Interact"]
    D --> E["Click Run Remediation"]
    E --> F["View Quarantined Files & Audit Log"]
```

## 3. Automated CLI Verification Journey
1. Run `python tests/verify_system.py`.
2. Script starts `src/lab_keylogger.py` (`LAB_MODE=1`), types `lab_test_123`, runs `src/remediate.py`, and outputs `PASS` or `FAIL`.

## 4. Related Documentation
- [DESIGN.md](DESIGN.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)
