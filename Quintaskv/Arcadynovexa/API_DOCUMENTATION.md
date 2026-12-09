# API Reference — Arcadynovexa

## 1. API Overview
Arcadynovexa is a **100% client-side static application** and does **not** expose or consume any HTTP/REST APIs.

## 2. Browser APIs Used
- **Web Audio API:** Used by `AudioSynthesizer` in `script/common.js` to generate sound effects.
- **HTML5 Canvas API:** Used by `ParticleSystem` in `script/common.js` for confetti animations.
- **Web Storage API (`sessionStorage`):** Used to share player setup across pages.

---
*Cross-references: [ARCHITECTURE.md](ARCHITECTURE.md) · [TECH_STACK.md](TECH_STACK.md)*
