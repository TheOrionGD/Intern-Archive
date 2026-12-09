# Development Task Tracking — Arcadynovexa

## Completed Tasks
- [x] Build landing (`client/index.html`) and setup (`client/setup.html`) pages.
- [x] Implement all 6 game arenas (`ttt`, `dots`, `dice`, `maze`, `reflex`, `time_attack`).
- [x] Build `AudioSynthesizer` (Web Audio API) and `ParticleSystem` (Canvas) in `script/common.js`.
- [x] Fix double-click overlay glitches in `time_attack.html`.

## In-Progress Tasks
- None.

## Pending Tasks
- [ ] Add WebRTC peer-to-peer multiplayer.
- [ ] Add `localStorage` persistent leaderboard.

## Known Bugs and Defects
- None reported in current static build.

## Technical Debt
- Some arena scripts share similar turn-management boilerplate that could be consolidated into `script/common.js`.

## Feature-Wise Implementation Status
| Feature | Status | Verification Evidence |
|---|---|---|
| 6 Game Arenas | Implemented | `client/*.html`, `script/*.js` |
| AudioSynthesizer | Implemented | `script/common.js` |
| ParticleSystem | Implemented | `script/common.js` |

## Dependencies Between Tasks
- Online multiplayer requires WebRTC signaling.

## Priority and Severity
- **Medium:** Persistent `localStorage` leaderboard.

## Suggested Next Actions
1. Add automated Playwright tests for setup-to-arena `sessionStorage` flow.

---
*Cross-references: [PRD.md](PRD.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)*
