# System Architecture — Narrativisora

## 1. Architecture Overview
Narrativisora is a **static single-page portfolio** (`index.html`, `styles.css`, `script.js`, `logo.png`).

## 2. Architecture Style and Design Decisions
- **Zero-Dependency Static Site:** Fast loading and trivial hosting.

## 3. Frontend Architecture
- `index.html` -> `styles.css` (theme/grid) + `script.js` (navigation).

## 4. Backend Architecture
- None.

## 5. Service and Module Responsibilities
| File | Responsibility |
|---|---|
| `index.html` | Content & semantic structure |
| `styles.css` | Visual theme & responsiveness |
| `script.js` | Smooth scrolling & UI state |

## 6. Component Relationships & Data Flow
```mermaid
flowchart LR
    HTML["index.html"] --> CSS["styles.css"]
    HTML --> JS["script.js"]
```

## 7. Request-Response Lifecycle
Browser loads `index.html` -> renders CSS -> `script.js` binds navigation listeners.

## 8. Authentication and Authorization Flow
None required.

## 9. Deployment Architecture
Static file hosting.

## 10. Known Architectural Limitations
- Static content only.

---
*Cross-references: [TECH_STACK.md](TECH_STACK.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)*
