# Feature Acceptance Requirements — Algorivexara

## 1. Synchronized Code Editor
- **Preconditions:** `index.html` loaded in a modern browser.
- **Expected Behaviour:** Typing or scrolling in the code textarea keeps the line-number gutter aligned.
- **Verification Status:** Verified.

## 2. Language Template Switching
- **Preconditions:** User is in the Editor view.
- **Expected Behaviour:** Selecting JavaScript, Python, or C++ updates the tab filename and loads the corresponding starter template.
- **Verification Status:** Verified.

## 3. Simulated Runner & XP Persistence
- **Preconditions:** Non-empty code in editor.
- **Expected Behaviour:** Clicking Run/Submit outputs simulated logs to the console, increments XP, and saves state to `localStorage`.
- **Negative Case:** Empty code triggers a console warning without awarding XP.
- **Verification Status:** Verified.

## 4. Responsive Layout
- **Expected Behaviour:** Below `768px`, the sidebar collapses into a horizontal topbar.
- **Verification Status:** Verified.

---
*Cross-references: [PRD.md](PRD.md) · [TASK.md](TASK.md)*
