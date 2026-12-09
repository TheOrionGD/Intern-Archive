# Product Requirements Document (PRD) — Kryptliz

## 1. Product Overview and Vision

**Kryptliz** is a consolidated cybersecurity internship portfolio developed during a **Cybersecurity Internship at Adaovi (June – July 2024)**. It unifies two complementary security applications:
- **Paskrypan** ([Paskrypan/README.md](Paskrypan/README.md)): A static, client-side DHTML password strength analyzer, cryptographic password generator, and privacy-preserving breach-checking web application.
- **VigilCage** ([VigilCage/README.md](VigilCage/README.md)): A sandboxed, self-limiting Windows endpoint capture simulator, automated blue-team process remediation engine, and local DHTML/JS web console for isolated virtual machines.

## 2. Problem Statement and Objectives

- **Credential Exposure:** Users often rely on weak passwords or paste sensitive passwords into online checkers that transmit plaintext credentials.
- **Unsafe Lab Scripts:** Endpoint security training scripts often lack hard-coded safety gates, risking accidental execution outside isolated VMs or unbounded disk writes.

**Core Objectives:**
1. Provide local, zero-plaintext-transmission password strength analysis and HIBP k-anonymity breach checking (`Paskrypan`).
2. Generate cryptographically random passwords via `window.crypto.getRandomValues` (`Paskrypan`).
3. Enforce `LAB_MODE=1` gating, `lab_logs/` path containment, and 60s/1MB auto-stop caps on endpoint capture (`VigilCage`).
4. Automate blue-team detection, critical-process whitelisting, PID termination, artifact quarantine, and SHA-256 manifest verification (`VigilCage`).

## 3. Target Users and Personas

| Persona | Need | Relevant Module |
|---|---|---|
| Individual Users & Students | Evaluate and generate strong passwords privately | `Paskrypan/src/app.html` |
| Cybersecurity Learners | Practice safe "attack-and-detect" endpoint workflows | `VigilCage/src/lab_keylogger.py`, `remediate.py` |
| Security Instructors & Analysts | Verify forensic chain-of-custody and automated remediation | `VigilCage/tests/verify_system.py`, `lab_logs/` |

## 4. Functional Requirements

- **FR-01 (`Paskrypan`):** Evaluate password strength and crack time locally using `zxcvbn.js`.
- **FR-02 (`Paskrypan`):** Generate random passwords using `window.crypto.getRandomValues` with guaranteed character-category inclusion.
- **FR-03 (`Paskrypan`):** Query the HIBP Pwned Passwords range API using only a 5-character SHA-1 prefix.
- **FR-04 (`VigilCage`):** Refuse capture execution unless `LAB_MODE=1` is set; restrict all writes to `lab_logs/`.
- **FR-05 (`VigilCage`):** Automatically stop capture at 60 seconds or 1 MB and generate `manifest_<id>.json` with SHA-256 hashes.
- **FR-06 (`VigilCage`):** Scan processes via `psutil`, protect whitelisted Windows processes, terminate offending PIDs, and quarantine logs.

## 5. Non-Functional Requirements

- **Privacy:** Zero plaintext password transmission (`Paskrypan`).
- **Safety:** Zero network sockets opened by `VigilCage` capture/remediation; mandatory `LAB_MODE=1` gate.
- **Auditability:** Append-only `remediation_audit.jsonl` and SHA-256 manifests.

## 6. Product Scope and Limitations

- **Included:** Static DHTML password tool (`Paskrypan`), Python 3.10+ Windows VM lab toolkit (`VigilCage`), local HTTP console (`gui_server.py`).
- **Out of Scope:** Cloud backend/user accounts (`Paskrypan`); macOS/Linux kernel-level EDR drivers (`VigilCage`).

## 7. Current Implementation Status

- `Paskrypan`: Functional static prototype (implemented).
- `VigilCage`: Verified lab prototype with quarantined session artifacts and `verify_system.py` harness (implemented & verified).
