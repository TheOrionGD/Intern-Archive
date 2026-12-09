# User Journey Documentation — Tickorhythra

## 1. User Roles and Permissions
- **Local User:** Full access to Stopwatch, Timer, Pomodoro, settings, and CSV export.

## 2. Main Navigation Flow
```mermaid
flowchart TD
    A["Open index.html"] --> B["Select Mode (T): Stopwatch / Timer / Pomodoro"]
    B --> C["Start / Pause (Space)"]
    C --> D["Record Lap (L) or Reset (R)"]
    D --> E["Export CSV / Hear Alarm"]
```

---
*Cross-references: [DESIGN.md](DESIGN.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)*
