<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Kryptliz</strong></h1>
      <p align="center">
        <em>Unified Cybersecurity Internship Portfolio combining browser-based credential hygiene and sandboxed endpoint detection labs.</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="Paskrypan/assets/documentation/project-banner.svg" alt="Kryptliz — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](Paskrypan/LICENSE)
  [![Status](https://img.shields.io/badge/Status-Verified%20Suite-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-Python%20%7C%20DHTML%20%7C%20JavaScript-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A dual-project cybersecurity suite developed during a Cybersecurity Internship at Adaovi (June – July 2024), pairing a client-side password security tool with a sandboxed Windows endpoint detection and remediation lab.</strong>
</p>

---

## 1. Project Title and Tagline

### Kryptliz

Kryptliz is a consolidated cybersecurity internship repository housing two complementary security applications developed during a **Cybersecurity Internship at Adaovi (June – July 2024)**: **Paskrypan**, a browser-based password strength analyzer, cryptographically random password generator, and privacy-preserving breach checker; and **VigilCage**, a sandboxed, self-limiting endpoint capture simulator, blue-team process remediation engine, and local DHTML/JS web console for isolated Windows virtual machines.

**Tagline:** Client-side credential hygiene and sandboxed endpoint detection in one cybersecurity suite.

| Project information | Details |
|---|---|
| Project name | Kryptliz |
| Project category | Cybersecurity Internship Portfolio (Web Security & Endpoint Lab) |
| Primary domain | Password Security, Credential Hygiene & Endpoint Detection/Remediation |
| Development status | Functional Static Prototype (`Paskrypan`) & Verified Lab Prototype (`VigilCage`) |
| Primary language | JavaScript, Python 3.10+ |
| Main framework | DHTML (HTML, CSS, Browser APIs) & Python Standard Library (`http.server`, `threading`), `pynput`, `psutil` |
| Repository | `p:\intern\Kryptliz` |
| License | MIT License |
| Intern role | Cybersecurity Intern |
| Company | Adaovi |
| Duration | June – July 2024 |

### In Plain English (Non-Technical Summary)

**Kryptliz** brings together two practical cybersecurity tools in one place: **Paskrypan**, which helps everyday users create and check strong passwords privately in their browser, and **VigilCage**, a safe training lab that teaches how to detect and stop suspicious activity on a Windows computer.

### Project identity

Kryptliz brings together two distinct security disciplines—**proactive credential hygiene** and **defensive endpoint detection & response (EDR) training**—under a single repository. Rather than relying on external backend servers for password analysis or unrestricted monitoring scripts for endpoint testing, both sub-projects enforce strict safety boundaries: `Paskrypan` performs all strength estimation (`zxcvbn.js`), CSPRNG generation (`window.crypto.getRandomValues`), and k-anonymity SHA-1 prefix breach lookups locally in the browser, while `VigilCage` enforces hard-coded `LAB_MODE=1` gates, `lab_logs/` sandbox path validation, 60-second/1 MB auto-stop caps, and SHA-256 chain-of-custody manifests.

The primary objective is to provide students, security analysts, and instructors with practical, verifiable cybersecurity tooling that operates safely in local or isolated lab environments.

The repository represents a **multi-project cybersecurity suite** combining a static DHTML web application (`Paskrypan/`) and a Python CLI + local web GUI lab toolkit (`VigilCage/`).

### Project objectives

1. Provide privacy-preserving password strength estimation, crack-time approximation, and HIBP breach checking in a static browser interface (`Paskrypan`).
2. Generate cryptographically random passwords with guaranteed character-category inclusion using `window.crypto.getRandomValues` (`Paskrypan`).
3. Enforce mandatory in-code safety gates (`LAB_MODE=1`, sandbox path validation, time/byte caps) on all endpoint capture simulations (`VigilCage`).
4. Automate blue-team process detection, critical-process whitelisting, PID termination, artifact quarantine, and SHA-256 chain-of-custody verification (`VigilCage`).

---

## 2. Visual Showcase

### Primary application preview

![Primary application preview](Paskrypan/assets/documentation/project-banner.svg)

*Figure 1: Project banner for Paskrypan, the browser-based password security application in Kryptliz.*

### Additional visual references

| Preview | Description |
|---|---|
| `Paskrypan/index.html` & `Paskrypan/src/app.html` | Static DHTML landing page and password analyzer/generator interface |
| `VigilCage/web/index.html` | Local DHTML/JS web console served by `VigilCage/src/gui_server.py` at `http://127.0.0.1:8080` |
| `VigilCage/tests/verify_system.py` | CLI verification runner outputting step-by-step `PASS` / `FAIL` status |

### Architecture preview

![System architecture](VigilCage/assets/documentation/project-banner.svg)

*Figure 2: Project banner for VigilCage, the sandboxed endpoint detection and remediation toolkit in Kryptliz.*

### Visual asset information

- Main interface: `Paskrypan` provides a static DHTML web interface (`index.html`, `src/app.html`); `VigilCage` provides a local DHTML/JS web console (`web/index.html`) served via Python `http.server`.
- Navigation: `Paskrypan` transitions between a landing page and the interactive analyzer/generator view; `VigilCage` presents a single-page lab control console.
- Primary workflow: In `Paskrypan`, users input or generate passwords and inspect strength/breach status; in `VigilCage`, analysts trigger gated capture, run remediation, and inspect quarantined manifests.
- Responsive behavior: `Paskrypan` uses CSS stylesheets (`src/landing.css`, `src/style.css`) for browser rendering; `VigilCage/web/index.html` renders in desktop browsers at `127.0.0.1:8080`.
- Design characteristics: Both projects use clean, focused interfaces with silver/gold/dark-slate visual accents in their documentation banners.

> All image paths above reference existing, verified SVG banners in `Paskrypan/assets/documentation/` and `VigilCage/assets/documentation/`.

---

## 3. About the Project

### Project overview

Kryptliz consolidates the two cybersecurity projects built during the **Adaovi Cybersecurity Internship (June – July 2024)**:

1. **Paskrypan (`Paskrypan/`):** A static, client-side web application for analyzing password strength, estimating crack times, generating cryptographically random passwords, and checking breach exposure against the Have I Been Pwned (HIBP) Pwned Passwords API using k-anonymity (SHA-1 prefix).
2. **VigilCage (`VigilCage/`):** A Windows-focused defensive security automation toolkit for isolated virtual machines. It pairs a strictly gated, self-limiting input capture simulator (`src/lab_keylogger.py`) with an automated blue-team detector and quarantine engine (`src/remediate.py`), an end-to-end verification harness (`tests/verify_system.py`), and a local DHTML/JS web console (`src/gui_server.py` + `web/index.html`).

### Problem statement

1. **Credential exposure risk:** Users often reuse weak passwords or paste sensitive passwords into untrusted online checkers that transmit plaintext credentials over the network.
2. **Unsafe EDR training scripts:** Generic endpoint monitoring or keylogging scripts used in security labs often lack hard-coded safety gates, risking accidental execution outside isolated VMs, unbounded disk writes, or unverified forensic artifacts.

### Proposed solution

- **Paskrypan** keeps all password evaluation and generation local in the browser, sending only the first 5 characters of a SHA-1 hash to the HIBP range API so the full password never leaves the client.
- **VigilCage** enforces `LAB_MODE=1` environment gating, restricts all file writes to `lab_logs/`, caps sessions at 60 seconds and 1 MB, opens zero network sockets, and generates SHA-256 chain-of-custody manifests alongside automated blue-team remediation.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Individual users & students | Check and generate strong passwords privately | `Paskrypan` strength meter, CSPRNG generator, HIBP k-anonymity check |
| Cybersecurity learners | Practice safe "attack-and-detect" workflows | `VigilCage` gated capture simulator and `remediate.py` |
| Security instructors & analysts | Verify forensic integrity and remediation | `VigilCage` SHA-256 manifests and `tests/verify_system.py` |

### Project scope

**Included in the current implementation**

- Client-side password strength scoring (`zxcvbn.js`), crack-time estimation, CSPRNG generation, and HIBP range lookup (`Paskrypan`).
- Gated endpoint capture (`lab_keylogger.py`), blue-team process scanner and quarantine engine (`remediate.py`), local web console (`gui_server.py`), and verification harness (`verify_system.py`) (`VigilCage`).

**Partially implemented**

- `VigilCage` is designed specifically for isolated Windows virtual machines and relies on `psutil` / `pynput` in that environment.

**Outside the current implementation**

- Centralized cloud backend, user accounts, or persistent password vault storage (`Paskrypan`).
- Cross-platform macOS/Linux kernel-level EDR drivers (`VigilCage`).

### Current implementation status

`Paskrypan` is a functional static prototype ready to run in any modern browser. `VigilCage` is a verified lab prototype with quarantined session logs and audit trails (`remediation_audit.jsonl`) recorded in `VigilCage/lab_logs/`.

---

## 4. Why This Project Matters

### Practical problem

Weak credentials remain a leading cause of account compromise, while hands-on endpoint security training requires realistic attack simulations that cannot accidentally harm host systems.

### Existing challenges

1. **Plaintext password leakage:** Many online password tools transmit user input to remote servers.
2. **Unbounded lab scripts:** Training scripts without time, size, or path limits can fill disks or run outside intended lab boundaries.
3. **Lack of forensic verifiability:** Basic lab scripts rarely produce tamper-evident manifests or structured audit logs.

### Project approach

Kryptliz addresses these challenges through **client-side-only cryptography** in `Paskrypan` and **defense-in-depth safety gates** in `VigilCage`, ensuring both tools are safe, transparent, and verifiable.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Privacy | Full passwords never leave the browser | `Paskrypan/src/script.js` (SHA-1 prefix HIBP range lookup) |
| Safety | Prevents accidental execution outside lab VMs | `VigilCage/src/lab_keylogger.py` (`LAB_MODE=1`, 60s/1MB caps) |
| Forensics | Tamper-evident session and remediation records | `VigilCage/lab_logs/manifest_*.json` & `remediation_audit.jsonl` |

### Limitations and practical considerations

- `Paskrypan` requires internet access only when performing live HIBP breach lookups; strength analysis and generation work offline.
- `VigilCage` is intended strictly for authorized, isolated Windows VM lab environments.

---

## 5. Key Features

### Feature 01 — Privacy-Preserving Password Analysis & Breach Check (`Paskrypan`)

**Purpose:** Evaluate password strength and check known breach exposure without exposing the password.

**Description:** Uses `zxcvbn.js` for entropy/crack-time estimation and computes a SHA-1 hash in-browser, querying the HIBP Pwned Passwords range API with only the 5-character hash prefix.

**How it works:**

1. User enters a password in `Paskrypan/src/app.html`.
2. `script.js` evaluates strength via `zxcvbn.js` and updates visual indicators.
3. For breach checking, `script.js` hashes the password with SHA-1, sends the 5-char prefix to HIBP, and checks the returned suffix list locally.

**Technical implementation:** `Paskrypan/src/script.js`, `Paskrypan/src/zxcvbn.js`, Web Crypto / Fetch APIs.

**User benefit:** Instant feedback on password resilience and breach status with zero plaintext transmission.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — Cryptographic Password Generator (`Paskrypan`)

**Purpose:** Generate strong, unpredictable passwords with guaranteed character diversity.

**Description:** Uses `window.crypto.getRandomValues` to produce random passwords matching user-selected length and character categories, with show/hide and copy-to-clipboard support.

**How it works:**

1. User selects desired length and character sets.
2. `script.js` samples bytes using `window.crypto.getRandomValues` and ensures each selected category is represented.
3. User copies the generated password directly from the UI.

**Technical implementation:** `Paskrypan/src/script.js`, `window.crypto.getRandomValues`.

**User benefit:** Eliminates weak, predictable human-chosen passwords.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 03 — Gated Endpoint Capture Simulator (`VigilCage`)

**Purpose:** Simulate endpoint input capture safely inside isolated Windows VMs.

**Description:** Captures input events only when `LAB_MODE=1` is set, writing `.jsonl`, `.txt` mirror, and `manifest_<id>.json` (with SHA-256 hashes) strictly inside `lab_logs/`.

**How it works:**

1. Verifies `LAB_MODE=1` and validates that output paths resolve inside `lab_logs/`.
2. Starts `pynput` listener with 60-second and 1 MB auto-stop limits.
3. Writes structured logs and generates a SHA-256 chain-of-custody manifest on exit.

**Technical implementation:** `VigilCage/src/lab_keylogger.py`, `pynput`, `hashlib`.

**User benefit:** Safe, reproducible red-team simulation for EDR training.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 04 — Automated Blue-Team Remediation & Web Console (`VigilCage`)

**Purpose:** Detect, terminate, and quarantine simulated capture processes and artifacts.

**Description:** Scans running processes via `psutil`, protects critical Windows system processes via a whitelist, terminates offending PIDs, quarantines log files, and exposes controls via a local DHTML/JS web console.

**How it works:**

1. `remediate.py` inspects active processes and matches against detection rules while skipping whitelisted system processes.
2. Terminates matching PIDs, renames artifacts with `.quarantined`, and appends to `remediation_audit.jsonl`.
3. `gui_server.py` serves `web/index.html` on `http://127.0.0.1:8080` for interactive control.

**Technical implementation:** `VigilCage/src/remediate.py`, `VigilCage/src/gui_server.py`, `VigilCage/web/index.html`, `psutil`.

**User benefit:** Demonstrates end-to-end automated detection, containment, and audit logging.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Password strength & crack-time estimation | `Paskrypan/src/script.js`, `zxcvbn.js` | Implemented | Static browser execution |
| CSPRNG password generator | `Paskrypan/src/script.js` | Implemented | `window.crypto.getRandomValues` |
| HIBP k-anonymity breach lookup | `Paskrypan/src/script.js` | Implemented | SHA-1 prefix range query |
| Gated capture simulator | `VigilCage/src/lab_keylogger.py` | Verified | `VigilCage/lab_logs/manifest_*.json` |
| Blue-team remediation & quarantine | `VigilCage/src/remediate.py` | Verified | `VigilCage/lab_logs/remediation_audit.jsonl` |
| Local DHTML/JS web console | `VigilCage/src/gui_server.py`, `web/index.html` | Implemented | Serves `127.0.0.1:8080` |
| End-to-end verification harness | `VigilCage/tests/verify_system.py` | Verified | Automated `PASS`/`FAIL` checks |

### Supporting capabilities

- Comprehensive SDLC documentation in both `Paskrypan/` and `VigilCage/` (`PRD.md`, `DESIGN.md`, `TECH_STACK.md`, `ARCHITECTURE.md`, `SECURITY.md`, `USER_FLOW.md`, `ACCEPTANCE_CRITERIA.md`).
- Pre-configured `.env.example` templates and `LICENSE` files in both sub-projects.

---

## 6. How It Works

### System execution overview

`Paskrypan` executes entirely in the user's browser from static HTML/CSS/JS files. `VigilCage` runs locally on Python 3.10+ either via CLI scripts (`lab_keylogger.py`, `remediate.py`, `verify_system.py`) or through its local HTTP server (`gui_server.py`) serving `web/index.html`.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Kryptliz Workspace"] --> B["Paskrypan (Browser)"]
    A --> C["VigilCage (Windows VM Lab)"]
    B --> D["zxcvbn.js Strength & CSPRNG Generator"]
    B --> E["SHA-1 Prefix -> HIBP Range API"]
    C --> F["LAB_MODE=1 Gate Check"]
    F --> G["lab_keylogger.py -> lab_logs/ + SHA-256 Manifest"]
    G --> H["remediate.py -> Process Termination & Quarantine"]
    H --> I["gui_server.py (127.0.0.1:8080) & verify_system.py"]
```

### Request processing

1. **Input:** Password text/options in `Paskrypan`; `LAB_MODE=1` env var and CLI/web commands in `VigilCage`.
2. **Validation:** Character-set checks in `Paskrypan`; `LAB_MODE=1` and `lab_logs/` path containment in `VigilCage`.
3. **Processing:** `zxcvbn.js` + Web Crypto in `Paskrypan`; `pynput` capture and `psutil` process scanning in `VigilCage`.
4. **Persistence:** Stateless in `Paskrypan`; `.jsonl`, `.txt`, `manifest_*.json`, and `remediation_audit.jsonl` in `VigilCage/lab_logs/`.
5. **Response:** Real-time DOM updates in `Paskrypan`; JSON/HTML responses and CLI `PASS`/`FAIL` output in `VigilCage`.
6. **Error handling:** Graceful network fallback in `Paskrypan`; immediate abort on missing `LAB_MODE=1` or unsafe paths in `VigilCage`.

### Component interaction

`Paskrypan/index.html` and `src/app.html` load `script.js`, `zxcvbn.js`, and CSS stylesheets. In `VigilCage`, `gui_server.py` acts as a local controller invoking `lab_keylogger.py` and `remediate.py` while serving `web/index.html`.

### Data lifecycle

`Paskrypan` holds password data only in transient browser memory. `VigilCage` writes capture logs to `lab_logs/`, hashes them into `manifest_<id>.json`, and renames them to `*.quarantined` during remediation.

### Failure handling

If HIBP is unreachable, `Paskrypan` continues local strength analysis and generation. If `LAB_MODE=1` is unset, `VigilCage` refuses to start capture.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | JavaScript (ES6+), Python | Python 3.10+ | Client-side security logic & Windows lab automation |
| Frontend | DHTML (HTML5, CSS3, Browser APIs) | — | Static UI (`Paskrypan`) & local web console (`VigilCage`) |
| Backend | Python Standard Library (`http.server`, `threading`) | 3.10+ | Local lab web server (`VigilCage`) |
| Security / Analysis | `zxcvbn.js`, `hashlib`, `window.crypto` | — | Password entropy, SHA-256 manifests, CSPRNG |
| System / Automation | `pynput`, `psutil` | — | Input simulation & process scanning/termination |
| Testing | Python (`tests/verify_system.py`) | 3.10+ | End-to-end lab verification harness |

### Programming languages

- **JavaScript:** Powers `Paskrypan` strength scoring, CSPRNG password generation, and HIBP range lookups, as well as `VigilCage/web/index.html` console interactions.
- **Python 3.10+:** Powers `VigilCage` capture simulation, blue-team remediation, SHA-256 manifest generation, HTTP server, and verification tests.

### Frontend technologies

Both `Paskrypan` and `VigilCage/web/index.html` use native DHTML (HTML, CSS, and vanilla JavaScript) with zero frontend build step.

### Backend technologies

`VigilCage/src/gui_server.py` uses Python's built-in `http.server` and `threading` modules to serve the local console on `127.0.0.1:8080`.

### Database and storage

- `Paskrypan`: Stateless (no database).
- `VigilCage`: File-based forensic storage in `VigilCage/lab_logs/` (`.jsonl`, `.txt`, `manifest_*.json`, `remediation_audit.jsonl`).

### External integrations

| Integration | Purpose | Connection method | Status |
|---|---|---|---|
| HIBP Pwned Passwords API | Check password breach exposure via k-anonymity | HTTPS `fetch` (5-char SHA-1 prefix) | Active (`Paskrypan`) |

### Development and build tools

No bundler or compiler is required; `Paskrypan` runs directly in a browser, and `VigilCage` runs directly with Python 3.10+.

---

## 8. Application Preview

### Interface overview

- **Paskrypan:** Landing page (`Paskrypan/index.html`) and main application (`Paskrypan/src/app.html`) for password testing and generation.
- **VigilCage:** Local web console (`VigilCage/web/index.html`) served at `http://127.0.0.1:8080` and CLI verification output.

### Non-visual project preview

```bash
# Run VigilCage end-to-end verification
cd VigilCage
python tests/verify_system.py
```

```bash
# Start VigilCage local web console
cd VigilCage
python src/gui_server.py
# Open http://127.0.0.1:8080 in your browser
```

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern Web Browser | Chrome / Edge / Firefox | Run `Paskrypan` and `VigilCage` web console |
| Python | 3.10+ | Run `VigilCage` scripts and local server |
| `pynput`, `psutil` | Latest | Required by `VigilCage` capture and remediation |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Kryptliz.git
cd Kryptliz
```

### Install dependencies

For `Paskrypan`, no installation is needed—open `Paskrypan/index.html` in a browser.

For `VigilCage`:

```bash
cd VigilCage
pip install pynput psutil
```

### Environment configuration

`VigilCage` requires `LAB_MODE=1` to enable capture simulation:

```bash
# PowerShell
$env:LAB_MODE="1"
```

| Variable | Required | Purpose |
|---|---|---|
| `LAB_MODE` | YES (for capture) | Safety gate preventing accidental capture outside lab |

### Start the development environment

```bash
# Paskrypan: open Paskrypan/index.html in your browser
# VigilCage: start the local web console
cd VigilCage
python src/gui_server.py
```

### Run tests

```bash
cd VigilCage
python tests/verify_system.py
```

---

## 10. How to Use

### Initial access

- **Paskrypan:** Open `Paskrypan/index.html` or `Paskrypan/src/app.html` in any modern browser.
- **VigilCage:** Run `python src/gui_server.py` inside `VigilCage/` and navigate to `http://127.0.0.1:8080`.

### Main application workflow

1. **Paskrypan:** Enter a password to view strength score and crack-time estimate, click to check HIBP breach exposure, or generate a new CSPRNG password.
2. **VigilCage:** Set `LAB_MODE=1`, trigger gated capture (`lab_keylogger.py`), run `remediate.py` to terminate and quarantine, and verify manifests in `lab_logs/`.

---

## 11. Project Highlights

### Engineering highlights

- **Zero-knowledge breach checking:** `Paskrypan` uses SHA-1 k-anonymity so full passwords never leave the client.
- **Hard-coded lab safety gates:** `VigilCage` enforces `LAB_MODE=1`, 60-second/1 MB caps, and `lab_logs/` path containment.
- **Chain-of-custody forensics:** `VigilCage` generates SHA-256 manifests and append-only `remediation_audit.jsonl` logs.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| `Paskrypan` Web App | Functional Static Prototype | Ready for browser use |
| `VigilCage` Lab Toolkit | Verified Lab Prototype | Tested on isolated Windows VM |
| SDLC Documentation | Complete | Full docs in both sub-projects |

---

## 12. Technical Overview

### Project structure

```text
Kryptliz/
│
├── Paskrypan/
│   ├── assets/
│   ├── src/
│   │   ├── app.html
│   │   ├── landing.css
│   │   ├── script.js
│   │   ├── style.css
│   │   └── zxcvbn.js
│   ├── index.html
│   ├── LICENSE
│   └── README.md
│
├── VigilCage/
│   ├── assets/
│   ├── docs/
│   ├── lab_logs/
│   ├── src/
│   │   ├── gui_server.py
│   │   ├── lab_keylogger.py
│   │   └── remediate.py
│   ├── tests/
│   │   └── verify_system.py
│   ├── web/
│   │   └── index.html
│   ├── LICENSE
│   └── README.md
│
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `Paskrypan/src/script.js` | Strength analysis, CSPRNG generation, HIBP lookup | `Paskrypan/src/script.js` |
| `VigilCage/src/lab_keylogger.py` | Gated input capture & SHA-256 manifest creation | `VigilCage/src/lab_keylogger.py` |
| `VigilCage/src/remediate.py` | Process detection, whitelisting, PID termination, quarantine | `VigilCage/src/remediate.py` |
| `VigilCage/src/gui_server.py` | Local HTTP server for `web/index.html` | `VigilCage/src/gui_server.py` |
| `VigilCage/tests/verify_system.py` | End-to-end lab verification harness | `VigilCage/tests/verify_system.py` |

---

## 13. Security and Reliability

- **Client-side privacy (`Paskrypan`):** No backend storage; HIBP lookups transmit only 5-character SHA-1 prefixes.
- **Lab containment (`VigilCage`):** `LAB_MODE=1` gate, zero network sockets, critical Windows process whitelist, and `lab_logs/` path restriction.
- **Known limitations:** `VigilCage` is designed for isolated Windows VMs and should not be run on production hosts.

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

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| `VigilCage` end-to-end lab loop | `VigilCage/tests/verify_system.py` | Capture, manifest, remediation, quarantine | Verified |
| `Paskrypan` browser UI | Manual browser verification | Strength meter, CSPRNG, HIBP lookup | Verified |

### Execute tests

```bash
cd VigilCage
python tests/verify_system.py
```

---

## 15. Future Improvements

1. **Automated browser tests for `Paskrypan`:** Add Playwright or unit tests for password generation and HIBP range parsing.
2. **Cross-platform lab support for `VigilCage`:** Extend process whitelisting and input simulation for Linux lab VMs.

---

## 16. Skills Demonstrated

| Skill | Application in this project | Evidence |
|---|---|---|
| Client-Side Cryptography | CSPRNG password generation & SHA-1 k-anonymity | `Paskrypan/src/script.js` |
| Defensive Security Automation | Gated capture, process remediation & quarantine | `VigilCage/src/lab_keylogger.py`, `remediate.py` |
| Forensic Integrity | SHA-256 manifests & audit logging | `VigilCage/lab_logs/` |
| DHTML & Local Web UI | Static web app & local lab console | `Paskrypan/src/app.html`, `VigilCage/web/index.html` |

---

## 17. Author Profile

### Project author

**TheOrionGD**

Developed `Paskrypan` and `VigilCage` during a **Cybersecurity Internship at Adaovi (June – July 2024)**.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See [Paskrypan/LICENSE](Paskrypan/LICENSE) and [VigilCage/LICENSE](VigilCage/LICENSE) for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| `zxcvbn.js` | Client-side password strength estimation | MIT License |
| Have I Been Pwned (HIBP) API | K-anonymity password breach lookup | HIBP API |
| `pynput` & `psutil` | Input simulation & process management | Open-source Python packages |

### Final note

Kryptliz serves as a consolidated, documented archive of cybersecurity internship work completed at Adaovi (June – July 2024), combining client-side credential hygiene and sandboxed endpoint detection.

---

<p align="center">
  <sub>Powered by Python, DHTML &amp; JavaScript · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Kryptliz</sub>
</p>
