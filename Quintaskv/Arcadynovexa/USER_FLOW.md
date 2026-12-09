# User Journey Documentation — Arcadynovexa

## 1. User Roles and Permissions
- **Local Players (2–8):** Configure names/colors and play turns on the same device.

## 2. Main Navigation Flow
```mermaid
flowchart TD
    A["Open client/index.html"] --> B["Click Play -> client/setup.html"]
    B --> C["Configure 2-8 Players &amp; Select Arena"]
    C --> D["Launch Arena (ttt, dots, dice, maze, reflex, time_attack)"]
    D --> E["Play Turns -> Winner + Confetti"]
```

## 3. Feature-Specific User Journeys
- **Setup:** Players enter names, pick colors, and choose an arena.
- **Gameplay:** Players follow the on-screen "SYSTEM TIP" and take turns.

## 4. Error and Exception Paths
- Rapid double-clicks during turn transitions are ignored by input-lock guards.

---
*Cross-references: [DESIGN.md](DESIGN.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)*
