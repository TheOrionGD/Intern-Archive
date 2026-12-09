# UI/UX Design Documentation — Arcadynovexa

## 1. Design Philosophy and Principles
- **Cyberpunk Retro-Synth:** Neon glows, scanline gradients, and high-contrast dark surfaces.
- **Immediate Clarity:** Every arena includes a "SYSTEM TIP" footer explaining controls.

## 2. Colour Palette and Typography
- **Shared Tokens:** Defined in `style/common.css` using CSS custom properties, including dynamic player color variables.
- **Accents:** Silver (`#C0C0C0`), Gold (`#C9A227`), and neon player highlights.

## 3. Spacing, Sizing, and Layout System
- Responsive CSS Grid and Flexbox layouts scaling from 3x3 to 8x8 game boards.

## 4. Component Design and Reusable Patterns
- Shared `style/common.css` and `script/common.js` (`AudioSynthesizer`, `ParticleSystem`) across all 6 arenas.

## 5. Navigation and Page Layouts
- `client/index.html` -> `client/setup.html` -> `client/<arena>.html`.

## 6. Responsive Design Behaviour
- Adapts grid sizes and turn indicators for desktop and mobile viewports.

## 7. Interaction Patterns and Animations
- Turn-lock guards prevent double-click race conditions; `ParticleSystem` animates 60fps Canvas confetti on win.

## 8. Accessibility Considerations
- High-contrast neon-on-dark palette and clear keyboard/mouse "SYSTEM TIP" instructions.

## 9. Existing Screenshots and Design References
- No static screenshots are committed in `Arcadynovexa/`. Open `client/index.html` in a browser to view the live UI.

## 10. Known UI/UX Limitations
- Audio requires an initial user click/tap due to browser autoplay policies.

---
*Cross-references: [README.md](README.md) · [PRD.md](PRD.md) · [USER_FLOW.md](USER_FLOW.md)*
