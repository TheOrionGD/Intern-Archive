# Feature Acceptance Requirements — Tickorhythra

## 1. Drift-Free Timing
- **Preconditions:** `index.html` opened in a browser.
- **Expected Behaviour:** Stopwatch and timers remain accurate via `performance.now()` even after switching tabs.
- **Verification Status:** Verified.

## 2. Keyboard Shortcuts & CSV Export
- **Expected Behaviour:** `Space` toggles start/pause, `L` records a lap, `R` resets, `T` switches tabs, and Export downloads a `.csv` file.
- **Verification Status:** Verified.

## 3. Web Audio Synthesis
- **Expected Behaviour:** After first user gesture, clicks and completion alarms play via Web Audio API.
- **Verification Status:** Verified.

---
*Cross-references: [PRD.md](PRD.md) · [TASK.md](TASK.md)*
