# UI/UX Design Documentation — Algorivexara

## 1. Design Philosophy and Principles
- **Visual Ergonomics:** Low-light dark theme (`#080d1a`, `#0f1626`) to minimize eye strain.
- **Glassmorphism:** `backdrop-filter: blur(12px)` with semi-transparent borders for layered cards and sidebars.
- **Space Maximization:** Collapsible icon sidebar (`72px` to `260px`) that keeps focus on the code workspace.

## 2. Colour Palette and Typography
- **Backgrounds:** Deep navy/slate (`#080d1a`, `#0f1626`).
- **Accents:** Neon gradients and silver/gold highlights (`#C0C0C0`, `#C9A227`).
- **Typography:** Clean sans-serif UI labels and `Fira Code` monospace for the terminal console and code editor.

## 3. Spacing, Sizing, and Layout System
- Flexible CSS Grid (`repeat(auto-fill, minmax(...))`) and Flexbox panels.
- Horizontal overflow wrappers for wide components like the activity heatmap.

## 4. Component Design and Reusable Patterns
- **Collapsible Sidebar:** Icon-first navigation that expands on hover.
- **Code Workspace:** Line-number gutter + `white-space: pre` textarea + bottom terminal console.

## 5. Navigation and Page Layouts
- Single-page view switching managed via `script.js` class toggles (Dashboard, Editor, Leaderboard, Forum mockup).

## 6. Responsive Design Behaviour
- Above `768px`: Collapsible left sidebar + split workspace.
- Below `768px`: Horizontal topbar with SVG icons + vertically stacked workspace panels.

## 7. Interaction Patterns and Animations
- Smooth CSS transitions on sidebar expansion and card hover states.
- Line-by-line console output simulation.

## 8. Accessibility Considerations
- Semantic HTML5 landmarks and high-contrast dark-mode text.

## 9. Existing Screenshots and Design References
- `logo.png` is present in the repository root. No static UI screenshots are committed; open `index.html` to view the live UI.

## 10. Known UI/UX Limitations
- No token-level syntax highlighting inside the plain `<textarea>` editor.

---
*Cross-references: [README.md](README.md) · [PRD.md](PRD.md) · [USER_FLOW.md](USER_FLOW.md)*
