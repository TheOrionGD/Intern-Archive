# Contributing to VigilCage

## Prerequisites
- Windows 10/11 isolated VM
- Python 3.10+
- Dependencies: `python -m pip install pynput pywin32 pyperclip psutil`

## Development Workflow
1. Keep all source modules in `src/`, frontend assets in `web/`, tests in `tests/`, and docs in `docs/`.
2. Never remove or bypass the `LAB_MODE=1` gate, `lab_logs/` path validation, or time/byte caps.
3. Never add persistence, obfuscation, AMSI/Defender evasion, or network exfiltration.
4. Run `python tests/verify_system.py` and confirm `PASS` before submitting changes.

## Related Documentation
- [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [SECURITY.md](SECURITY.md)
