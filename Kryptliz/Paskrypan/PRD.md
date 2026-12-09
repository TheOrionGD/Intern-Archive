# Paskrypan - Product Requirements Document

This document describes the verified requirements of Paskrypan. It is derived from the implementation in [README.md](README.md), [the password tool](src/app.html), and [the application script](src/script.js).

## Product Overview

Paskrypan is a static browser application for password strength analysis, password generation, and known-breach lookup. It has no account system and no application server.

## Vision

Provide a direct, dependency-light password utility that gives immediate strength feedback and uses privacy-preserving breach lookup.

## Problem Statement

Users need understandable feedback before selecting a password. The application addresses short or low-diversity passwords and potential reuse of passwords found in known breach data.

## Objectives

1. Report character diversity, entropy, strength, and estimated crack time.
2. Generate passwords with browser cryptographic randomness.
3. Check breach exposure through a k-anonymity range lookup.
4. Operate as static HTML, CSS, and JavaScript.

## Target Users

| Persona | Need | Verified capability |
|---|---|---|
| General visitor | Check or improve a password | Analysis and generation |
| Student or learner | Understand password concepts | Entropy and crack-time feedback |
| Developer | Run a static security demonstration | Direct browser execution |
| Cybersecurity intern | Demonstrate a password tool | Implemented prototype |

## Functional Requirements

| ID | Requirement | Status |
|---|---|---|
| FR-01 | Analyze password input as it changes | Implemented |
| FR-02 | Display entropy and strength category | Implemented |
| FR-03 | Display estimated crack time | Implemented |
| FR-04 | Generate 12–64 character passwords | Implemented |
| FR-05 | Offer uppercase, lowercase, number, and symbol categories | Implemented |
| FR-06 | Guarantee selected character categories in generated output | Implemented |
| FR-07 | Accept an optional memorable keyword | Implemented |
| FR-08 | Use cryptographic random values | Implemented |
| FR-09 | Check a password against HIBP using a hash range | Implemented |
| FR-10 | Copy and reveal/hide password text | Implemented |
| FR-11 | Keep at most five generated passwords in session history | Implemented |
| FR-12 | Persist users or passwords | Out of scope |
| FR-13 | Provide authentication or authorization | Out of scope |

## Non-Functional Requirements

- The interface must run in modern browsers.
- Password generation must use Web Crypto rather than `Math.random`.
- HIBP lookup must not send the complete password.
- The app must remain usable with no build or package installation.
- Generated history must remain limited to the current in-memory page state.
- The UI must include mobile breakpoints and reduced-motion behavior.

## User Stories

1. As a visitor, I want immediate strength feedback so I can improve a password.
2. As a visitor, I want a cryptographically generated password so I do not rely on predictable values.
3. As a visitor, I want to know whether a password has appeared in a known breach.
4. As a visitor, I want to copy or conceal my password.
5. As a visitor, I want to keep only temporary recent generated values.

## Scope

### In Scope

- Static landing page.
- Password analysis.
- Password generation.
- HIBP range lookup.
- Session history and clipboard controls.

### Partially Implemented

- `src/zxcvbn.js` is bundled but is not called by the current JavaScript.
- `.env.example` contains no application variables.

### Out of Scope

- Backend services.
- Database persistence.
- Authentication.
- Password vault synchronization.
- Automated test suite.
- CI/CD deployment workflows.

## Dependencies and Constraints

- Modern browser with Web Crypto support.
- Network access for HIBP breach lookup.
- Clipboard permissions for clipboard copying.
- No dependency manifest or package version lock is present.

## Success Criteria

- The landing page links to the tool.
- Typing a password updates its displayed strength and entropy.
- Generation creates a password of the selected length and categories.
- A HIBP range request compares the local SHA-1 suffix.
- No password is stored with localStorage, sessionStorage, or a database.

## Implementation Status

Core password analysis and generation are implemented. HIBP lookup is implemented but network-dependent. Authentication, persistence, test automation, and deployment infrastructure are not implemented.
