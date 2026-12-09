# Technology Stack Documentation — Arcadynovexa

## 1. Programming Languages
- **HTML5, CSS3, JavaScript (ES6+).**

## 2. Frontend Frameworks and Libraries
- **None:** Zero-dependency vanilla DHTML, Web Audio API, and HTML5 Canvas.

## 3. Backend Frameworks and Runtime
- **None:** 100% client-side.

## 4. Database Technologies
- **Browser `sessionStorage`:** Transfers player setup and round state across HTML pages.

## 5. Authentication Technologies
- None (local multiplayer).

## 6. AI/ML Libraries
- None.

## 7. External APIs and Integrations
- Browser-native Web Audio API and HTML5 Canvas API.

## 8. Build Tools and Package Managers
- None required.

## 9. Infrastructure and Deployment Tools
- Static file hosting (GitHub Pages or local `client/index.html`).

## 10. Dependency Versions
- Zero external dependencies.

## 11. Purpose of Each Major Technology
- `client/*.html`: Page structure for landing, setup, and 6 arenas.
- `script/common.js`: `AudioSynthesizer` and `ParticleSystem`.
- `style/common.css`: Shared retro-synth theme tokens.

## 12. Configured vs. Operationally Verified Integrations
- All 6 arenas, Web Audio synthesis, Canvas particles, and `sessionStorage` are operationally verified in modern browsers.

---
*Cross-references: [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
