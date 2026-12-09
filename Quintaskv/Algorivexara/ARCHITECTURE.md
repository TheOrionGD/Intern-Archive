# System Architecture — Algorivexara

## 1. Architecture Overview
Algorivexara is a **client-side Single-Page Application (SPA)** with zero backend services. All UI rendering, state management, and simulated code execution run in the browser.

## 2. Architecture Style and Design Decisions
- **Vanilla SPA:** Avoids build tools and framework overhead.
- **Promise-Based Mock Runner:** Isolates execution behind promises so a remote API can be swapped in later without rewriting the UI.

## 3. Frontend Architecture
- `index.html`: Defines all SPA view containers, sidebar, editor, and console.
- `styles.css`: CSS custom properties, Grid/Flexbox, glassmorphism, and responsive media queries.
- `script.js`: Manages active views, editor line-number sync, mock runner, and `localStorage`.

## 4. Backend Architecture
- None (100% client-side).

## 5. Service and Module Responsibilities
| File | Responsibility |
|---|---|
| `index.html` | Semantic DOM structure |
| `styles.css` | Theme tokens & responsive layout |
| `script.js` | State machine, editor sync, mock runner |

## 6. Component Relationships & Data Flow
```mermaid
flowchart LR
    UI["index.html + styles.css"] -->|Events| JS["script.js"]
    JS -->|Read/Write| LS["Browser localStorage"]
    JS -->|DOM Updates| UI
```

## 7. Request-Response Lifecycle
User clicks Run -> `script.js` validates input -> Promise-based mock runner resolves -> Console updates + XP increments -> `localStorage` saves state.

## 8. Authentication and Authorization Flow
Local profile state only; Sign Out clears `localStorage`.

## 9. Deployment Architecture
Static file hosting (open `index.html` directly or serve via GitHub Pages).

## 10. Known Architectural Limitations
- No real server-side code execution.
- Single-browser `localStorage` persistence.

---
*Cross-references: [TECH_STACK.md](TECH_STACK.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)*
