# Product Requirements Document (PRD) — Tickorhythra

## 1. Product Overview and Vision
**Tickorhythra** is a precision browser-based chronometer, stopwatch, countdown timer, and Pomodoro focus utility built during the Prodigy InfoTech Web Development Internship.

## 2. Problem Statement and Objectives
- **Problem:** Naive `setInterval` web timers drift when browser tabs are backgrounded, and many online timers rely on tracking scripts or external audio files.
- **Objectives:**
  1. Maintain sub-millisecond timing accuracy using `performance.now()` and `requestAnimationFrame`.
  2. Synthesize all ticks, clicks, and alarms locally via the Web Audio API.
  3. Support keyboard shortcuts (`Space`, `L`, `R`, `T`) and client-side CSV lap export.
  4. Persist user preferences in `localStorage`.

## 3. Target Users and Personas
- **Students & Professionals:** Use Pomodoro focus/break timers.
- **Athletes & Testers:** Record centisecond laps and export CSVs.

## 4. Functional Requirements
- **FR-01:** Multi-tab mode switching (Stopwatch, Timer, Pomodoro).
- **FR-02:** Monotonic `performance.now()` timing loop with SVG progress rings.
- **FR-03:** Web Audio synthesizer with lazy `AudioContext` unlock on first user gesture.
- **FR-04:** Keyboard shortcuts (`Space`, `L`, `R`, `T`) and CSV lap export.

## 5. Non-Functional Requirements
- **Accuracy:** Zero drift when tabs are minimized or backgrounded.
- **Privacy:** 100% client-side; no tracking or servers.

## 6. User Stories and Use Cases
- *As a student*, I want a distraction-free Pomodoro timer with keyboard shortcuts and synthesized alarms.

## 7. Product Scope and Limitations
- **In Scope:** Static utility (`index.html`, `style.css`, `main.js`, `logo.png`).
- **Out of Scope:** Backend sync, PWA service worker (planned).

## 8. Dependencies and Constraints
- Modern browser with Web Audio API, `performance.now()`, and `localStorage`.

## 9. Success Criteria
- Timer catches up accurately after tab backgrounding; CSV downloads cleanly.

## 10. Current Implementation Status vs. Planned
- **Implemented:** Stopwatch, Timer, Pomodoro, Web Audio synth, shortcuts, CSV export, `localStorage`.
- **Planned:** PWA offline service worker, multi-timer stacking.

---
*Cross-references: [README.md](README.md) · [DESIGN.md](DESIGN.md) · [TECH_STACK.md](TECH_STACK.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
