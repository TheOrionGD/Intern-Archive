# System Architecture — Tickorhythra

## 1. Architecture Overview
Tickorhythra is a **client-side single-page utility** (`index.html`, `style.css`, `main.js`).

## 2. Architecture Style and Design Decisions
- **Monotonic Timing:** `performance.now()` + `requestAnimationFrame` prevents background-tab drift.
- **Zero-Asset Audio:** Web Audio API synthesizes all sounds locally.

## 3. Frontend Architecture
- `index.html` + `style.css` + `main.js`.

## 4. Backend Architecture
- None.

## 5. Service and Module Responsibilities
| File | Responsibility |
|---|---|
| `index.html` | UI & SVG rings |
| `style.css` | Glassmorphic theme & responsive sheets |
| `main.js` | Timing loop, Web Audio, shortcuts, CSV |

## 6. Component Relationships & Data Flow
```mermaid
flowchart LR
    UI["index.html + style.css"] -->|Events / Shortcuts| JS["main.js"]
    JS -->|rAF + performance.now()| UI
    JS --> AUDIO["Web Audio API"]
    JS --> LS["localStorage"]
```

## 7. Request-Response Lifecycle
User gesture -> `AudioContext.resume()` -> `performance.now()` start -> `rAF` updates -> Alarm / CSV export.

## 8. Authentication and Authorization Flow
None required.

## 9. Deployment Architecture
Static file hosting.

## 10. Known Architectural Limitations
- Single-tab local execution.

---
*Cross-references: [TECH_STACK.md](TECH_STACK.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)*
