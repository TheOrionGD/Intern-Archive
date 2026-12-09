# Isolated Endpoint Detection Lab

## What Is This? (In Plain English)

This guide explains how to set up and run **VigilCage**, a safe cybersecurity practice lab for Windows computers. It lets students simulate a suspicious keystroke-recording program and then test an automated defense tool that detects, stops, and locks it away—with built-in safety rules so it can only ever run inside an isolated practice computer.

## Installation (Isolated Windows 10/11 VM)
```powershell
python -m pip install pynput pywin32 pyperclip psutil
```

## Running the Simulation
```powershell
# 1. Enable the lab gate for the current PowerShell session only
$env:LAB_MODE = "1"

# 2. Run the automated end-to-end verification
python verify_system.py
```

## How the Safety Gates Work
1. **`LAB_MODE=1` Gate**: `lab_keylogger.py` exits immediately unless `LAB_MODE=1` is explicitly set in the process environment.
2. **Sandbox Path Validation**: `validate_sandbox_path()` resolves `--sandbox` and rejects any path outside `p:\DBH` (the script directory).
3. **Hard Caps**: The capture loop automatically stops after `--seconds` (default `60`) or `--bytes` (default `1,000,000`), whichever comes first.
4. **Chain of Custody**: Every session writes a `manifest_<id>.json` containing the SHA-256 hash, byte count, and UTC timestamps of the `.jsonl` log.
5. **No Stealth / No Network**: No sockets are opened, no registry/startup persistence is created, and all activity is printed to stdout.

## Legal & Ethical Warning
> **Isolated Lab Use Only**: Capturing keystrokes or clipboard contents on any machine you do not own or lack explicit written authorization to test is illegal under laws such as the CFAA (US), IT Act §66 (India), and GDPR (EU). Run these scripts **only** inside a throwaway, network-isolated VM.
