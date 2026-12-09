<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>VigilCage</strong></h1>
      <p align="center">
        <em>Sandboxed, self-limiting endpoint capture, blue-team remediation, and automated verification toolkit for isolated Windows VMs.</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="assets/documentation/project-banner.svg" alt="VigilCage — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](LICENSE)
  [![Status](https://img.shields.io/badge/Status-Verified%20Lab%20Prototype-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-Python%203.10%2B-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A defensive "attack-and-detect" simulation toolkit built during a Cybersecurity Internship at Adaovi (June – July 2024) for isolated Windows virtual machines.</strong>
</p>

---

## 1. Project Title and Tagline

### VigilCage

Endpoint Detection Lab (DBH) is a Windows-focused security automation toolkit designed for authorized, isolated virtual machine (VM) exercises. It pairs a strictly gated, self-limiting input capture simulator (`lab_keylogger.py`) with an automated blue-team detector and quarantine engine (`remediate.py`), an end-to-end verification harness (`verify_system.py`), and a local DHTML/JS web console (`gui_server.py` + `web/index.html`).

**Tagline:** Sandboxed endpoint simulation, automated process remediation, and chain-of-custody verification for isolated security labs.

| Project information | Details |
|---|---|
| Project name | VigilCage |
| Project category | Defensive Security Automation / Lab Toolkit |
| Primary domain | Endpoint Detection & Response (EDR) Training |
| Development status | Verified Lab Prototype |
| Primary language | Python 3.10+ |
| Main framework | Python Standard Library (`http.server`, `threading`), `pynput`, `psutil` |
| Repository | Local workspace (`p:\DBH`) |
| License | MIT License |
| Intern role | Cybersecurity Intern |
| Company | Adaovi |
| Duration | June – July 2024 |

### In Plain English (Non-Technical Summary)

**VigilCage** is a safe "practice range" for cybersecurity students and analysts. It simulates how a suspicious program might record keystrokes on a computer, and then automatically detects, stops, and locks away that program—while keeping strict safety limits so it can only ever run inside an isolated practice computer, never on a real-world system.

### Project identity

Unlike generic monitoring scripts, this toolkit enforces hard-coded defensive safety gates directly in code: it refuses to execute without `LAB_MODE=1`, restricts all file writes to `lab_logs/`, enforces 60-second and 1 MB auto-stop caps, opens zero network sockets, and generates SHA-256 chain-of-custody manifests.

The primary objective is to provide students, security analysts, and instructors with a reproducible, self-contained "attack-and-detect" loop on isolated Windows VMs.

The repository represents a **developer/security-analyst CLI and local web GUI tool** organized in an SDLC directory layout (`src/`, `web/`, `tests/`, `docs/`, `lab_logs/`).

### Project objectives

1. Enforce mandatory in-code safety gates (`LAB_MODE=1`, sandbox path validation, time/byte caps) on all capture operations.
2. Provide structured forensic output (`.jsonl`, `.txt` mirror, and `manifest_<id>.json` with SHA-256) for every capture session.
3. Automate blue-team detection and remediation by scanning processes (`psutil`), respecting a critical Windows process whitelist, terminating offending PIDs, and quarantining log artifacts.
4. Provide both a CLI verification harness (`tests/verify_system.py`) and a local DHTML/JS web console (`src/gui_server.py` + `web/index.html`).

---

## 2. Visual Showcase

### Primary application preview

No static screenshot files (`assets/documentation/screenshots/...`) are stored in this repository. The live interface is served directly by `src/gui_server.py` from `web/index.html` at `http://127.0.0.1:8080`.

### Additional visual references

| Preview | Description |
|---|---|
| `web/index.html` | DHTML/JS console styled with a 50% Silver, 40% Gold, 10% Grey palette |
| `tests/verify_system.py` | CLI verification runner outputting step-by-step `PASS` / `FAIL` status |

### Architecture preview

See the Mermaid system lifecycle diagram in **Section 6 (How It Works)**.

### Visual asset information

- Main interface: Single-page DHTML/JS dashboard (`web/index.html`) with live status badge, active/quarantined file lists, command output, and audit log viewer.
- Navigation: Action buttons for **Start Capture (30s)**, **Run Remediation**, **Run Full Verification**, **Type Test String**, and **Refresh**.
- Primary workflow: Start capture -> simulate/type input -> run remediation -> verify process termination and `.quarantined` file creation.
- Responsive behavior: CSS Grid layout (`repeat(auto-fit, minmax(260px, 1fr))`) adapting to desktop and narrower viewports.
- Design characteristics: 50% Silver (`#d4d8dd`, `#e5e8ec`), 40% Gold (`#d4af37`, `#b8962e`), and 10% Grey (`#2f353d`, `#5a626e`) color ratio.

---

## 3. About the Project

### Project overview

This repository was developed as part of a **Cybersecurity Internship at Adaovi (June – July 2024)** to demonstrate safe endpoint-detection testing on isolated Windows VMs. It combines red-team simulation (with strict guardrails) and blue-team automated response in one self-contained codebase.

### Problem statement

Teaching and testing endpoint detection often requires simulating keystroke/clipboard capture. Running unrestricted capture scripts poses accidental deployment risks, lacks forensic chain-of-custody, and leaves no automated way to verify that detection and remediation scripts actually terminate the process and quarantine artifacts.

### Proposed solution

The toolkit splits responsibilities across four modules:
- `src/lab_keylogger.py` simulates input capture while enforcing `LAB_MODE=1`, `lab_logs/` path confinement, and 60s/1 MB caps.
- `src/remediate.py` scans running processes via `psutil`, skips whitelisted Windows system processes, terminates matching processes, quarantines log/manifest files, and appends to `remediation_audit.jsonl`.
- `tests/verify_system.py` automates the full loop and asserts `PASS` or `FAIL`.
- `src/gui_server.py` + `web/index.html` expose these workflows over HTTP on `127.0.0.1:8080`.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Security Students | Safe, hands-on endpoint detection lab | `lab_keylogger.py` with `LAB_MODE=1` and auto-caps |
| Blue-Team Analysts | Process detection, quarantine, and audit trail | `remediate.py` and `remediation_audit.jsonl` |
| Lab Instructors | Repeatable automated grading/verification | `tests/verify_system.py` (`PASS`/`FAIL` exit codes) |

### Project scope

**Included in the current implementation**

- Sandboxed keyboard, mouse-click, and optional clipboard/active-window capture (`src/lab_keylogger.py`)
- Process detection (`cmdline` + `memory_maps`), Windows whitelist, termination, file quarantine, and JSONL audit logging (`src/remediate.py`)
- Automated end-to-end verification (`tests/verify_system.py`)
- Local Python `ThreadingHTTPServer` + DHTML/JS web console (`src/gui_server.py`, `web/index.html`)

**Partially implemented**

- Active-window title and clipboard polling gracefully fall back to `None`/disabled if `pywin32` or `pyperclip` are not installed.

**Outside the current implementation**

- Persistence, registry autoruns, obfuscation, AMSI/Defender evasion, and network exfiltration (explicitly prohibited by design).

### Current implementation status

All core modules (`lab_keylogger.py`, `remediate.py`, `gui_server.py`, `verify_system.py`) are implemented and verified on Windows 10/11 with `tests/verify_system.py` passing.

---

## 4. Why This Project Matters

### Practical problem

Security teams and students need a safe way to validate endpoint detection rules without introducing uncontrolled spyware or leaving unencrypted, un-hashed logs scattered across a host.

### Existing challenges

1. **Accidental Execution:** Raw capture scripts run anywhere without environment checks.
2. **Unbounded Logs:** Without time or byte caps, capture scripts can fill disk space.
3. **Detection Blind Spots:** Pure-Python `pynput` hooks on Windows do not always load a `pynput` DLL in `memory_maps()`, requiring `cmdline()` inspection as well.

### Project approach

The project enforces in-code gates (`LAB_MODE=1`, `Path.resolve().relative_to()`), combines `cmdline` and `memory_maps()` inspection in `remediate.py`, and verifies the entire lifecycle automatically via `verify_system.py`.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Safety | Prevents accidental execution outside lab | `LAB_MODE=1` gate and `validate_sandbox_path()` in `src/lab_keylogger.py` |
| Forensics | Verifiable log integrity | `manifest_<id>.json` with SHA-256 in `src/lab_keylogger.py` |
| Remediation | Automated containment and auditability | `remediate.py` + `lab_logs/remediation_audit.jsonl` |

### Limitations and practical considerations

- Intended **strictly** for isolated VMs owned and controlled by the operator.
- On Windows, `remediate.py` may require Administrator privileges to inspect or terminate elevated processes (`is_admin()` is logged in `remediation_audit.jsonl`).

---

## 5. Key Features

### Feature 01 — Sandboxed Input Capture (`src/lab_keylogger.py`)

**Purpose:** Safely simulate endpoint keystroke, mouse-click, and clipboard capture in an isolated lab.

**Description:** Captures keyboard events via `pynput`, optional foreground window titles via `pywin32`, and optional clipboard changes via `pyperclip`, writing structured JSONL, a `.txt` mirror, and a SHA-256 `manifest_<id>.json`.

**How it works:**

1. Checks `os.environ.get("LAB_MODE") == "1"` and validates `--sandbox` resolves inside `lab_logs/`.
2. Starts keyboard/mouse listeners, a 5-second heartbeat thread, and a 2-second clipboard poller.
3. Stops gracefully on `ESC`, `SIGINT`, `SIGTERM`, `--seconds` (default 60), or `--bytes` (default 1,000,000), then writes `manifest_<id>.json`.

**Technical implementation:** Python 3.10+, `pynput`, `pywin32` (optional), `pyperclip` (optional), `hashlib`, `threading`.

**User benefit:** Reproducible forensic-grade capture with zero risk of runaway execution or network exfiltration.

**Implementation status:** `IMPLEMENTED_AND_VERIFIED`

### Feature 02 — Process Detection & Auto-Remediation (`src/remediate.py`)

**Purpose:** Detect active capture processes, terminate them, quarantine lab artifacts, and log actions.

**Description:** Iterates running processes with `psutil`, skips critical Windows processes (`svchost.exe`, `explorer.exe`, `lsass.exe`, `winlogon.exe`, `csrss.exe`, `services.exe`, `system`), and terminates processes matching `lab_keylogger` in `cmdline` or `pynput` in `memory_maps()`.

**How it works:**

1. Scans `psutil.process_iter(["pid", "name", "cmdline"])` and terminates matching PIDs.
2. Scans `lab_logs/` for `keys_*.jsonl`, `keys_*.txt`, and `manifest_*.json` and renames them with `.quarantined`.
3. Appends a timestamped JSON record to `lab_logs/remediation_audit.jsonl`.

**Technical implementation:** `psutil`, `ctypes.windll.shell32.IsUserAnAdmin()`, `re`, `pathlib`.

**User benefit:** Automated blue-team containment with a persistent audit trail.

**Implementation status:** `IMPLEMENTED_AND_VERIFIED`

### Feature 03 — Automated Verification Harness (`tests/verify_system.py`)

**Purpose:** Validate the end-to-end attack-and-detect loop automatically.

**Description:** Launches `lab_keylogger.py` with `LAB_MODE=1`, types `lab_test_123` via `pynput.keyboard.Controller`, runs `remediate.py`, and asserts that the process is dead and `.quarantined` files exist.

**How it works:**

1. Spawns `src/lab_keylogger.py --seconds 30` with `LAB_MODE=1`.
2. Simulates typing `lab_test_123`.
3. Runs `src/remediate.py --sandbox lab_logs` and prints `PASS` or `FAIL`.

**Technical implementation:** `subprocess`, `pynput.keyboard.Controller`.

**User benefit:** One-command regression testing of detection and quarantine.

**Implementation status:** `IMPLEMENTED_AND_VERIFIED`

### Feature 04 — Local Web Console (`src/gui_server.py` + `web/index.html`)

**Purpose:** Provide a browser-based control panel alongside the CLI.

**Description:** Serves `web/index.html` on `127.0.0.1:8080` and exposes JSON endpoints (`/api/status`, `/api/start`, `/api/remediate`, `/api/verify`, `/api/type`).

**How it works:**

1. `ThreadingHTTPServer` serves static HTML and handles `GET`/`POST` API routes.
2. `web/index.html` polls `/api/status` every 2 seconds and displays live process state, logs, and audit entries.

**Technical implementation:** Python stdlib `http.server`, vanilla DHTML/JS (`fetch`).

**User benefit:** Interactive lab control without needing multiple terminal windows.

**Implementation status:** `IMPLEMENTED_AND_VERIFIED`

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Sandboxed Capture | `src/lab_keylogger.py` | Verified | Executed by `tests/verify_system.py` |
| Auto-Remediation | `src/remediate.py` | Verified | Terminated PID & quarantined files in test run |
| E2E Verification | `tests/verify_system.py` | Verified | Returned `PASS` (exit code 0) |
| Local Web GUI | `src/gui_server.py`, `web/index.html` | Implemented | Endpoints wired to `src/` and `tests/` |

### Supporting capabilities

- Graceful fallback when optional dependencies (`pywin32`, `pyperclip`) are absent.
- `ctypes` Administrator privilege check logged in `remediation_audit.jsonl`.

---

## 6. How It Works

### System execution overview

The system can be driven either from the CLI (`tests/verify_system.py` or individual scripts) or from the local web console (`src/gui_server.py`).

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Start: verify_system.py or gui_server.py"] --> B["Set LAB_MODE=1 & Validate lab_logs/"]
    B --> C["Launch src/lab_keylogger.py"]
    C --> D["Capture Keys, Mouse, Clipboard -> .jsonl & .txt"]
    D --> E["Run src/remediate.py"]
    E --> F["Scan psutil (Whitelist + cmdline/memory_maps)"]
    F --> G["Terminate Capture PID"]
    G --> H["Quarantine Logs (.quarantined)"]
    H --> I["Append to lab_logs/remediation_audit.jsonl"]
```

### Request processing

1. **Input:** CLI arguments (`--sandbox`, `--seconds`, `--bytes`, `--port`) or HTTP `POST` requests to `/api/*`.
2. **Validation:** `LAB_MODE=1` environment check and `Path.resolve().relative_to()` sandbox check.
3. **Processing:** `pynput` listeners / `psutil` process scanner.
4. **Persistence:** JSONL/TXT/JSON files written to `lab_logs/`.
5. **Response:** Stdout status, `PASS`/`FAIL` exit code, or JSON HTTP response.
6. **Error handling:** `PermissionError` / `psutil.AccessDenied` / `psutil.NoSuchProcess` handled gracefully without crashing the scanner.

### Component interaction

`web/index.html` communicates with `src/gui_server.py` over `fetch('/api/...')`, which invokes `src/lab_keylogger.py`, `src/remediate.py`, and `tests/verify_system.py` as subprocesses operating on `lab_logs/`.

### Data lifecycle

1. Capture creates `keys_<host>_<timestamp>_<id>.jsonl` and `.txt` in `lab_logs/`.
2. Finalization writes `manifest_<id>.json` with SHA-256.
3. Remediation renames active log/manifest files to `*.quarantined` and records the event in `remediation_audit.jsonl`.

### Failure handling

If `LAB_MODE=1` is missing or `--sandbox` points outside `lab_logs/`, `lab_keylogger.py` exits immediately via `SystemExit`. If the backend is offline, `web/index.html` displays `[error] Backend unreachable`.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | Python | 3.10+ | Core automation, CLI, and backend server |
| Frontend | DHTML / CSS / Vanilla JS | HTML5 / ES6 | Local web console (`web/index.html`) |
| Backend | `http.server` (`ThreadingHTTPServer`) | Python stdlib | Serves UI and `/api/*` endpoints |
| Input Hook | `pynput` | 1.8.2 (verified) | Keyboard/mouse capture & test typing |
| Process Scan | `psutil` | 7.2.2 (verified) | Process enumeration & termination |
| Optional OS | `pywin32`, `pyperclip` | 312 / 1.11.0 | Active window title & clipboard polling |
| Testing | `verify_system.py` | Custom | End-to-end `PASS`/`FAIL` verification |

### Programming languages

- **Python 3.10+**: Powers `src/lab_keylogger.py`, `src/remediate.py`, `src/gui_server.py`, and `tests/verify_system.py`.
- **HTML / CSS / JavaScript**: Powers `web/index.html`.

### Frontend technologies

Single-file DHTML/JS (`web/index.html`) using CSS custom properties (`:root`), CSS Grid, and `fetch()` polling.

### Backend technologies

`src/gui_server.py` uses Python's built-in `ThreadingHTTPServer` and `subprocess`—no external web framework required.

### Database and storage

File-based storage in `lab_logs/` using newline-delimited JSON (`.jsonl`), plain text (`.txt`), and JSON manifests (`.json`).

### External integrations

None. All network sockets (except the local `127.0.0.1:8080` GUI server when explicitly started) are absent by design.

### Development and build tools

`pip` for dependency installation (`pynput`, `psutil`, `pywin32`, `pyperclip`).

---

## 8. Application Preview

### Interface overview

The web console (`web/index.html`) provides a single-screen dashboard with control buttons, status cards, command output, and an audit log viewer.

### Non-visual project preview

Running `python tests/verify_system.py` produces:

```text
[1/4] Starting lab_keylogger.py...
[2/4] Typing test string...
[3/4] Running remediate.py...
[*] Admin privileges : False
[*] Processes killed : 1
[*] Files quarantined: 2
[*] Audit log        : P:\DBH\lab_logs\remediation_audit.jsonl
[4/4] Verifying results...

PASS: Process terminated and 6 file(s) quarantined.
```

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Windows OS | Windows 10 / 11 (Isolated VM) | Target lab environment |
| Python | 3.10+ | Runtime for all scripts |
| `pip` | Latest | Install Python dependencies |

### Clone the repository

```powershell
cd p:\DBH
```

### Install dependencies

```powershell
python -m pip install pynput pywin32 pyperclip psutil
```

### Environment configuration

`LAB_MODE=1` is required to run `src/lab_keylogger.py` directly:

```powershell
$env:LAB_MODE = "1"
```

| Variable | Required | Purpose |
|---|---|---|
| `LAB_MODE` | Yes (for `lab_keylogger.py`) | Safety gate; must equal `"1"` |

### Start the development environment

```powershell
python src/gui_server.py --port 8080
```

Then open `http://127.0.0.1:8080` in a browser.

### Run tests

```powershell
python tests/verify_system.py
```

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| `ModuleNotFoundError: No module named 'pynput'` | Dependencies not installed | Run `python -m pip install pynput pywin32 pyperclip psutil` |
| `Refusing to run: LAB_MODE=1 is not set` | Safety gate active | Set `$env:LAB_MODE = "1"` in PowerShell |
| `AccessDenied` in `remediate.py` | Target process is elevated | Run terminal as Administrator in the lab VM |

---

## 10. How to Use

### Initial access

Run either the CLI verification script (`python tests/verify_system.py`) or start the web GUI (`python src/gui_server.py --port 8080`).

### Main application workflow

1. Start the GUI server (`python src/gui_server.py --port 8080`) and open `http://127.0.0.1:8080`.
2. Click **Start Capture (30s)** to launch `src/lab_keylogger.py` with `LAB_MODE=1`.
3. Type a test string (or use **Type Test String**).
4. Click **Run Remediation** to terminate the capture process and quarantine logs in `lab_logs/`.
5. Inspect the **Recent Remediation Audit Log** panel.

### Ending a session

Press `ESC` or `Ctrl+C` in the CLI, or wait for the `--seconds` / `--bytes` cap to trigger automatic shutdown and manifest generation.

---

## 11. Project Highlights

### Engineering highlights

- **Defense-in-Depth Safety Gates:** `LAB_MODE=1` check + `Path.resolve().relative_to()` sandbox enforcement + hard time/byte caps.
- **Dual Process Detection:** Checks both `proc.cmdline()` and `proc.memory_maps()` so pure-Python `pynput` hooks on Windows are reliably caught.
- **Zero-Framework Web GUI:** Built entirely on Python's standard library `ThreadingHTTPServer` and vanilla DHTML/JS.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| `cmdline()` + `memory_maps()` scan | `pynput` on Windows uses `ctypes` without a `pynput` DLL | Reliably detects `lab_keylogger.py` |
| `lab_logs/` confinement | Prevent writes outside the lab directory | Enforced via `Path.relative_to()` |
| Stdlib `http.server` | Avoid heavy web framework dependencies | Runs anywhere Python 3.10+ is installed |

---

## 12. Technical Overview

### Project structure

```text
p:\DBH\
├── assets\
│   └── documentation\
│       └── project-banner.svg # Silver/Gold/Grey SVG banner
├── src\
│   ├── lab_keylogger.py       # Sandboxed capture tool with safety gates
│   ├── remediate.py           # Process detector, killer, and log quarantiner
│   └── gui_server.py          # ThreadingHTTPServer backend for the web UI
├── web\
│   └── index.html             # DHTML/JS control panel (50% Silver / 40% Gold / 10% Grey)
├── tests\
│   └── verify_system.py       # Automated end-to-end PASS/FAIL test
├── docs\
│   └── README.md              # Quick-start lab notes
├── lab_logs\                  # Active logs, manifests, .quarantined files, audit log
├── .env.example               # Environment variable template (LAB_MODE)
├── .gitignore
├── ACCEPTANCE_CRITERIA.md     # Feature acceptance requirements
├── API_DOCUMENTATION.md       # Local HTTP API reference
├── ARCHITECTURE.md            # System architecture & Mermaid diagrams
├── CHANGELOG.md               # Project change history
├── CODE_OF_CONDUCT.md         # Contributor Covenant v2.1
├── CONTRIBUTING.md            # Contribution guidelines
├── DATABASE_SCHEMA.md         # File-based JSONL/JSON storage schema
├── DESIGN.md                  # UI/UX design & palette documentation
├── LICENSE                    # MIT License
├── PRD.md                     # Product Requirements Document
├── README.md                  # Comprehensive repository documentation
├── SECURITY.md                # Security policy & controls
├── TASK.md                    # Development task tracking
├── TECH_STACK.md              # Technology stack documentation
└── USER_FLOW.md               # User journey documentation
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| Capture | Sandboxed input logging + manifest | `src/lab_keylogger.py` |
| Remediation | Process kill + file quarantine + audit | `src/remediate.py` |
| Web Backend | HTTP API + static UI serving | `src/gui_server.py` |
| Web Frontend | Live status & action triggers | `web/index.html` |
| Verification | Automated E2E test | `tests/verify_system.py` |

---

## 13. Security and Reliability

### Input validation

`validate_sandbox_path()` in `src/lab_keylogger.py` resolves `--sandbox` and rejects any path outside `lab_logs/`.

### Secret management

No API keys, passwords, or external credentials are used or stored.

### Error handling

`remediate.py` catches `psutil.AccessDenied`, `psutil.NoSuchProcess`, and `psutil.TimeoutExpired` (falling back to `proc.kill()`).

### Known limitations

- Designed exclusively for isolated Windows VMs; not intended for production deployment.
- Does not include authentication on `127.0.0.1:8080` (binds to localhost only).


### Why Windows Security Rules Flag Similar Tools — and Why VigilCage Is Accepted in Lab Environments

- **Why Windows rules reject this category of tool:** Windows Defender, SmartScreen, and EDR policies flag user-space input-capture hooks (`pynput`) and automated process-termination scripts (`psutil`) because unrestricted keyloggers and process killers exhibit behavioral signatures associated with credential harvesting, spyware, and defense-evasion malware (such as covert persistence, unbounded background capture, or exfiltration over network sockets).
- **Why Windows / lab environments accept `VigilCage`:** `VigilCage` is explicitly engineered as a **defensive, self-limiting lab simulation** rather than a covert agent:
  1. **Explicit opt-in gate (`LAB_MODE=1`):** Refuses to execute unless `LAB_MODE=1` is explicitly set in the environment.
  2. **Zero network sockets:** Opens no outbound or inbound network connections, eliminating data-exfiltration behavior.
  3. **Strict sandbox & resource caps:** Restricts all writes to `lab_logs/` and enforces hard 60-second and 1 MB auto-stop limits.
  4. **Critical Windows process whitelist:** `remediate.py` protects essential Windows system processes from termination.
  5. **Transparent forensic auditability:** Generates SHA-256 chain-of-custody manifests (`manifest_*.json`) and append-only `remediation_audit.jsonl` logs for authorized VM verification.

---

## 14. Testing and Deployment

### Testing strategy

End-to-end integration testing via `tests/verify_system.py`.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| Capture + Type + Remediate + Quarantine | `tests/verify_system.py` | Full lifecycle | `PASS` (exit code 0) |

### Execute tests

```powershell
python tests/verify_system.py
```

---

## 15. Future Improvements

### Planned technical improvements

1. **Unit Tests:** Add `pytest` unit tests for `validate_sandbox_path()` and `LOG_PATTERNS` regex matching.
2. **Manifest Viewer:** Add a dedicated endpoint in `gui_server.py` to inspect `manifest_<id>.json` SHA-256 hashes in the UI.
3. **Configurable Caps in UI:** Allow setting `--seconds` and `--bytes` from `web/index.html`.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| Python Systems Programming | Process inspection, signals, threading | `src/lab_keylogger.py`, `src/remediate.py` |
| Endpoint Security Automation | Whitelist, PID termination, quarantine, SHA-256 | `src/remediate.py`, `src/lab_keylogger.py` |
| Full-Stack Local Tooling | `ThreadingHTTPServer` + DHTML/JS | `src/gui_server.py`, `web/index.html` |
| Automated Verification | End-to-end `PASS`/`FAIL` harness | `tests/verify_system.py` |

### Engineering skills

- Defensive-by-design guardrail engineering (`LAB_MODE=1`, path confinement, hard caps).
- SDLC directory structuring (`src/`, `web/`, `tests/`, `docs/`, `lab_logs/`).

---

## 17. Author Profile

### Project author

**TheOrionGD** — Cybersecurity Intern, **Adaovi** (June – July 2024)

Developed the sandboxed endpoint capture simulator, automated remediation engine, verification harness, and local web console for isolated security lab exercises.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| `pynput` | Keyboard and mouse event hooks | LGPL-3.0 |
| `psutil` | Cross-platform process utilities | BSD-3-Clause |
| `pywin32` | Windows foreground window API | PSF |
| `pyperclip` | Clipboard access | BSD-3-Clause |

### Final note

This toolkit is strictly for **authorized, isolated virtual machine labs**. Never run input-capture software on any system you do not own or lack explicit written authorization to test.

---

<p align="center">
  <sub>Powered by Python 3.10+, pynput &amp; psutil · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · VigilCage</sub>
</p>
