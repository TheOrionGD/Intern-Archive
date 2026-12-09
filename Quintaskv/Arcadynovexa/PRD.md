# Product Requirements Document (PRD) — Arcadynovexa

## 1. Product Overview and Vision
**Arcadynovexa** is a zero-dependency, local-multiplayer strategy and skill arcade portal built during the Prodigy InfoTech Web Development Internship. It brings 6 distinct mini-games into a unified cyberpunk retro-synth web experience that runs entirely in the browser.

## 2. Problem Statement and Objectives
- **Problem:** Modern casual web games often require accounts, internet connections, trackers, and heavy frameworks just to play locally with friends.
- **Objectives:**
  1. Deliver 6 playable local-multiplayer arenas (Tic-Tac-Toe, Dots & Boxes, Dice, Maze, Reflex, Time Attack).
  2. Support 2 to 8 players with custom names and colors shared across pages via `sessionStorage`.
  3. Synthesize all sound effects in real time via the Web Audio API (`AudioSynthesizer`).
  4. Render 60fps celebratory confetti via HTML5 Canvas (`ParticleSystem`).

## 3. Target Users and Personas
- **Local Players & Friends:** Want instant 2–8 player games on a single device.
- **Developers & Students:** Study zero-dependency DOM, Web Audio API, and HTML5 Canvas patterns.

## 4. Functional Requirements
- **FR-01:** Landing page (`client/index.html`) and player/game setup (`client/setup.html`).
- **FR-02:** Six independent arenas (`ttt.html`, `dots.html`, `dice.html`, `maze.html`, `reflex.html`, `time_attack.html`).
- **FR-03:** Cross-page state persistence via `sessionStorage`.
- **FR-04:** Synthesized audio feedback (`AudioSynthesizer`) and win confetti (`ParticleSystem`).

## 5. Non-Functional Requirements
- **Performance:** Zero external asset downloads; instant page loads.
- **Privacy:** 100% local `sessionStorage`; no network requests.

## 6. User Stories and Use Cases
- *As a group of friends*, we want to enter our names and colors once in `setup.html` and play any of the 6 games together.

## 7. Product Scope and Limitations
- **In Scope:** Static multi-page arcade (`client/`, `script/`, `style/`).
- **Out of Scope:** Online/WebRTC multiplayer, backend database.

## 8. Dependencies and Constraints
- Requires a modern browser with Web Audio API, HTML5 Canvas, and `sessionStorage`.

## 9. Success Criteria
- All 6 arenas load player names/colors from `sessionStorage`, lock inputs during transitions, and trigger audio + confetti on win.

## 10. Current Implementation Status vs. Planned
- **Implemented:** Landing, setup, 6 arenas, `AudioSynthesizer`, `ParticleSystem`.
- **Planned:** WebRTC peer-to-peer multiplayer, `localStorage` persistent leaderboard.

---
*Cross-references: [README.md](README.md) · [DESIGN.md](DESIGN.md) · [TECH_STACK.md](TECH_STACK.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
