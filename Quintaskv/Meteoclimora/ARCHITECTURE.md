# System Architecture — Meteoclimora

## 1. Architecture Overview
Meteoclimora is a **full-stack Node.js web application** using an Express.js REST API (`server.js`), MongoDB/Mongoose (`models/`), and a Tailwind CSS + Three.js frontend.

## 2. Architecture Style and Design Decisions
- **MVC-Style Express Backend:** Separates `routes/`, `models/`, `middleware/`, and `utils/`.
- **ES Modules:** `"type": "module"` in `package.json`.

## 3. Frontend Architecture
- `index.html`, `public/`, `src/`, `js/`: Renders weather dashboards, Three.js visuals, and sends HTTP requests to `server.js`.

## 4. Backend Architecture
- `server.js`: Loads `.env`, connects to MongoDB, registers `cookie-parser` and static/API routes.

## 5. Service and Module Responsibilities
| Module | Responsibility |
|---|---|
| `server.js` | Express app initialization |
| `routes/` | REST API endpoints |
| `models/` | Mongoose schemas |
| `middleware/` | JWT cookie authentication |
| `utils/` | Helper utilities |

## 6. Component Relationships & Data Flow
```mermaid
flowchart LR
    UI["Frontend (index.html / js/)"] -->|HTTP + Cookies| API["Express Server (server.js)"]
    API --> MW["middleware/ (JWT)"]
    MW --> RT["routes/"]
    RT --> DB["MongoDB (models/)"]
    RT --> PDF["PDFKit Export"]
```

## 7. Request-Response Lifecycle
Client request -> `cookie-parser` -> auth `middleware/` -> `routes/` -> `models/` (MongoDB) -> JSON or PDF response.

## 8. Authentication and Authorization Flow
Login issues a signed JWT stored in an HTTP cookie; protected routes verify the cookie via `middleware/`.

## 9. Deployment Architecture
Node.js process (`npm start`) connected to a MongoDB instance.

## 10. Known Architectural Limitations
- Requires MongoDB and `.env` configuration.

---
*Cross-references: [TECH_STACK.md](TECH_STACK.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)*
