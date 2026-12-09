# UI/UX Design Documentation — Tickorhythra

## 1. Design Philosophy and Principles
- **Dark Glassmorphism:** `backdrop-filter: blur(25px)` panels over subtle ambient glow states.
- **Typographical Stability:** `tabular-nums` monospace digits (`JetBrains Mono`) prevent horizontal layout jitter.

## 2. Colour Palette and Typography
- **Ambient States:** Cyan (Stopwatch), Emerald Green (Break), Coral Orange (Focus).
- **Fonts:** `Outfit` for UI controls, `JetBrains Mono` for timer digits.

## 3. Spacing, Sizing, and Layout System
- Centered responsive layout scaling from 320px mobile viewports to 4K monitors.

## 4. Component Design and Reusable Patterns
- Circular SVG progress ring, mode tabs, lap table, and mobile bottom-sheet modals.

## 5. Navigation and Page Layouts
- Single-page multi-tab interface (`T` key or click).

## 6. Responsive Design Behaviour
- Desktop modals convert into touch-friendly bottom-drawer sheets on mobile.

## 7. Interaction Patterns and Animations
- 60fps `requestAnimationFrame` SVG ring updates and hardware-accelerated CSS transitions.

## 8. Accessibility Considerations
- Full keyboard shortcut support (`Space`, `L`, `R`, `T`).

## 9. Existing Screenshots and Design References
- `logo.png` is present in the root. Open `index.html` in a browser to view the live chronometer.

## 10. Known UI/UX Limitations
- Audio requires an initial user click/key press due to browser autoplay policies.

---
*Cross-references: [README.md](README.md) · [PRD.md](PRD.md) · [USER_FLOW.md](USER_FLOW.md)*
