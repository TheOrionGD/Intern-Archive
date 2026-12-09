# UI/UX Design Documentation — Meteoclimora

## 1. Design Philosophy and Principles
- **Operational Clarity:** Centralized weather console surfacing current conditions, 5-day forecasts, AQI, and UV index at a glance.
- **Immersive Entry:** WebGL 3D visualization with Three.js on the landing experience.

## 2. Colour Palette and Typography
- **Theming:** Seamless Dark/Light mode switching powered by Tailwind CSS.
- **Icons:** Google Material Symbols.

## 3. Spacing, Sizing, and Layout System
- Mobile-first Tailwind CSS layout with `@tailwindcss/forms` and container queries.

## 4. Component Design and Reusable Patterns
- Weather metric cards, 5-day forecast strip, saved locations list, and alert threshold forms.

## 5. Navigation and Page Layouts
- Landing view -> Auth (Login/Signup) -> Weather Operations Dashboard.

## 6. Responsive Design Behaviour
- Responsive across mobile, tablet, and desktop viewports via Tailwind CSS breakpoints.

## 7. Interaction Patterns and Animations
- Smooth dark/light theme transitions and Three.js 3D landing animations.

## 8. Accessibility Considerations
- Semantic HTML5 markup and Google Material Symbols.

## 9. Existing Screenshots and Design References
- No static screenshots are committed in `Meteoclimora/`. Start the server (`npm start`) and open `http://localhost:3000` to view the live UI.

## 10. Known UI/UX Limitations
- Requires JavaScript enabled for Three.js and dynamic dashboard updates.

---
*Cross-references: [README.md](README.md) · [PRD.md](PRD.md) · [USER_FLOW.md](USER_FLOW.md)*
