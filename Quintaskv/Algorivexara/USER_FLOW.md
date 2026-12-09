# User Journey Documentation — Algorivexara

## 1. User Roles and Permissions
- **Local User:** Full access to all views (Dashboard, Code Editor, Leaderboard, Forum mockup) with progress saved in `localStorage`.

## 2. Main Navigation Flow
```mermaid
flowchart TD
    A["Open index.html"] --> B["Dashboard View"]
    B --> C["Select Challenge / Editor View"]
    C --> D["Choose Language (JS / Python / C++)"]
    D --> E["Write Code &amp; Click Run/Submit"]
    E --> F["View Console Output &amp; Earn XP"]
    F --> G["Check Leaderboard / Sign Out"]
```

## 3. Feature-Specific User Journeys
- **Language Switching:** Selecting a language updates the filename tab (`solution.js`, `solution.py`, `solution.cpp`) and loads starter code.
- **Sign Out:** Clicking Sign Out clears `localStorage` and resets the session.

## 4. Error and Exception Paths
- Submitting empty code displays a simulated warning in the bottom console.

---
*Cross-references: [DESIGN.md](DESIGN.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)*
