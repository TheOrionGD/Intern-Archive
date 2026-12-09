# Technology Stack Documentation — Algorivexara

## 1. Programming Languages
- **HTML5:** Semantic SPA structure (`index.html`).
- **CSS3:** Custom properties, Grid/Flexbox, glassmorphism, media queries (`styles.css`).
- **JavaScript (ES6+):** State machine, DOM updates, line-number sync, mock runner (`script.js`).

## 2. Frontend Frameworks and Libraries
- **None:** 100% vanilla DHTML (zero external frameworks).

## 3. Backend Frameworks and Runtime
- **None:** Client-side only.

## 4. Database Technologies
- **Browser `localStorage`:** Stores JSON-serialized user profile, XP, and submissions.

## 5. Authentication Technologies
- **Local Mock Profile:** Managed in `script.js` via `localStorage`; Sign Out clears local state.

## 6. AI/ML Libraries
- None.

## 7. External APIs and Integrations
- None.

## 8. Build Tools and Package Managers
- None required; runs directly in any modern browser.

## 9. Infrastructure and Deployment Tools
- Static file hosting (e.g., GitHub Pages or local `index.html`).

## 10. Dependency Versions
- Zero npm or external runtime dependencies.

## 11. Purpose of Each Major Technology
- `index.html`: DOM structure.
- `styles.css`: Dark glassmorphic theme & responsive layout.
- `script.js`: Application state, editor sync, and mock execution.

## 12. Configured vs. Operationally Verified Integrations
- All client-side features (`localStorage`, DOM, CSS Grid) are operationally verified in modern browsers.

---
*Cross-references: [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
