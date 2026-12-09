# System Architecture — Arcadynovexa

## 1. Architecture Overview
Arcadynovexa is a **multi-page static web application** (`client/`, `script/`, `style/`) communicating across pages via `sessionStorage`.

## 2. Architecture Style and Design Decisions
- **Decoupled Multi-Page:** Each arena is an independent HTML/CSS/JS trio sharing `script/common.js` and `style/common.css`.

## 3. Frontend Architecture
- `client/index.html` -> `client/setup.html` -> `client/<arena>.html`.

## 4. Backend Architecture
- None (100% client-side).

## 5. Service and Module Responsibilities
| Module | Responsibility |
|---|---|
| `client/` | HTML documents |
| `script/common.js` | `AudioSynthesizer` & `ParticleSystem` |
| `script/<arena>.js` | Game-specific state & rules |
| `style/common.css` | Shared CSS variables & theme |

## 6. Component Relationships & Data Flow
```mermaid
flowchart LR
    SETUP["client/setup.html"] -->|JSON| SS["sessionStorage"]
    SS -->|Read| ARENA["client/*.html + script/*.js"]
    ARENA --> COMMON["script/common.js"]
```

## 7. Request-Response Lifecycle
Player action -> Turn-lock check -> Arena JS updates state -> `AudioSynthesizer` / `ParticleSystem` feedback.

## 8. Authentication and Authorization Flow
None required.

## 9. Deployment Architecture
Static file hosting.

## 10. Known Architectural Limitations
- `sessionStorage` resets when the browser tab closes.

---
*Cross-references: [TECH_STACK.md](TECH_STACK.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)*
