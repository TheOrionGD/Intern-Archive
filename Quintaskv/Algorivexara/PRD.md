# Product Requirements Document (PRD) — Algorivexara

## 1. Product Overview and Vision
**Algorivexara** is a client-side, single-page coding challenge playground and skill metrics platform built during the Prodigy InfoTech Web Development Internship. Its vision is to make practicing data structures and algorithms engaging by combining an IDE-like workspace with RPG-style XP, levels, and a local leaderboard.

## 2. Problem Statement and Objectives
- **Problem:** Traditional coding platforms can feel clinical or require heavy setup, and beginners lack immediate motivational feedback.
- **Objectives:**
  1. Provide a zero-setup, browser-based code editor with synchronized line numbers and language templates (JavaScript, Python, C++).
  2. Gamify algorithm practice with XP, levels, streaks, and a local leaderboard.
  3. Persist user state locally in `localStorage` without requiring a backend server.

## 3. Target Users and Personas
- **Students & Beginners:** Need a friction-free place to practice coding templates.
- **Interns & Learners:** Want visual progress (XP, levels, activity heatmap).
- **Reviewers:** Inspect clean vanilla HTML5/CSS3/JS SPA engineering.

## 4. Functional Requirements
- **FR-01:** Language selector switching between JavaScript (`solution.js`), Python (`solution.py`), and C++ (`solution.cpp`) with starter templates.
- **FR-02:** Synchronized line-number gutter that scrolls in lockstep with the code textarea.
- **FR-03:** Simulated promise-based code runner outputting stdout/stderr logs to a bottom terminal console.
- **FR-04:** Gamified XP, level progression, and local leaderboard persisted in `localStorage`.
- **FR-05:** Sign-out action that resets local session state.

## 5. Non-Functional Requirements
- **Performance:** Instant load with zero external framework bundles.
- **Responsiveness:** Collapsible sidebar on desktop (`72px` collapsed / `260px` hover) converting to a horizontal topbar below `768px`.
- **Privacy:** 100% client-side execution; no data leaves the browser.

## 6. User Stories and Use Cases
- *As a learner*, I want to pick a language template, write code, and click Run to see console output and earn XP.
- *As a mobile user*, I want the sidebar to collapse into a top icon bar so I have maximum space for the editor.

## 7. Product Scope and Limitations
- **In Scope:** Static SPA (`index.html`, `styles.css`, `script.js`), mock runner, `localStorage` persistence.
- **Out of Scope:** Real server-side compilation, Docker sandboxing, multi-user remote database.

## 8. Dependencies and Constraints
- Depends only on a modern web browser with `localStorage` enabled.

## 9. Success Criteria
- Editor line numbers remain aligned during typing and scrolling.
- State persists across page reloads in `localStorage` and clears on Sign Out.

## 10. Current Implementation Status vs. Planned
- **Implemented:** SPA layout, editor sync, mock runner, XP/leaderboard, `localStorage` persistence.
- **Planned:** Node.js/Docker remote compiler, MongoDB global leaderboard, syntax highlighting.

---
*Cross-references: [README.md](README.md) · [DESIGN.md](DESIGN.md) · [TECH_STACK.md](TECH_STACK.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
