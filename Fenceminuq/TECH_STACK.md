# Technology Stack Documentation — Fenceminuq

> **Related documentation:** [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)

---

## 1. Programming Languages

- **TypeScript:** `^5.7.3` (backend), `~6.0.2` (frontend), `^6.0.3` (root)
- **Python:** 3.10+ (`biometrics_service/`)

## 2. Frontend Frameworks and Libraries

| Technology | Version | Purpose |
|---|---|---|
| React / React DOM | `^19.2.6` | UI component library |
| Vite | `^8.0.12` | Build tool &amp; dev server (port `2345`) |
| Tailwind CSS | `^4.3.0` | Utility-first styling |
| React Router DOM | `^7.15.1` | Client-side routing |
| Zustand | `^5.0.13` | Global &amp; module state management |
| TanStack React Query | `^5.100.13` | Server state &amp; caching |
| React Hook Form | `^7.76.1` | Form state &amp; validation |
| Leaflet / React Leaflet | `^1.9.4` / `^5.0.0` | Interactive geofence maps |
| Socket.IO Client | `^4.8.3` | Real-time WebSocket client |
| Framer Motion | `^12.40.0` | UI animations |
| i18next / react-i18next | `^26.3.0` / `^17.0.8` | Internationalization |
| idb | `^8.0.3` | IndexedDB offline storage |
| vite-plugin-pwa | `^1.3.0` | Progressive Web App support |

## 3. Backend Frameworks and Runtime

| Technology | Version | Purpose |
|---|---|---|
| NestJS Core / Common / Express | `^11.0.1` | Enterprise REST API server (port `3456`) |
| NestJS WebSockets / Socket.IO | `^11.1.23` | Real-time event gateway |
| NestJS Swagger | `^11.4.4` | OpenAPI docs (`/api/docs`) |
| NestJS Throttler | `^6.5.0` | Rate limiting |
| Helmet | `^8.2.0` | HTTP security headers |
| class-validator / class-transformer | `^0.15.1` / `^0.5.1` | DTO validation &amp; transformation |
| PDFKit / ExcelJS | `^0.18.0` / `^4.4.0` | PDF &amp; Excel report generation |
| FastAPI / Uvicorn | `>=0.100.0` / `>=0.22.0` | Python biometrics microservice |

## 4. Database Technologies

- **PostgreSQL:** Accessed via Prisma (`@prisma/client ^7.8.0`, `@prisma/adapter-pg ^7.8.0`, `pg ^8.21.0`) in Node.js and `psycopg2-binary >=2.9.9` in Python.
- **MongoDB:** Accessed via Mongoose (`^9.6.3`, `@nestjs/mongoose ^11.0.4`) in Node.js and `pymongo >=4.6.0` in Python.

## 5. Authentication Technologies

- `@nestjs/jwt ^11.0.2`, `@nestjs/passport ^11.0.5`, `passport ^0.7.0`, `passport-jwt ^4.0.1`, `bcrypt ^6.0.0`.
- Python: `pyjwt[crypto] >=2.8.0`, `passlib[bcrypt] >=1.7.4`, `bcrypt ==4.0.1`, `cryptography >=41.0.0`.

## 6. AI/ML and Computer Vision Libraries

- **Frontend:** `@mediapipe/face_detection ^0.4.1646425229`, `@mediapipe/tasks-vision ^0.10.35`, `@vladmandic/face-api ^1.7.15`, `react-webcam ^7.2.0`.
- **Biometrics Service:** `opencv-python >=4.8.0.74`, `onnxruntime >=1.16.0`, `numpy >=1.24.0`.
- **LLM Integration:** `groq-sdk ^1.2.0` in `backend/src/ai/`.

## 7. External APIs and Integrations

| Integration | Status | Notes |
|---|---|---|
| Groq AI (`groq-sdk`) | Configured | Requires valid API key at runtime |
| Cloudinary (`cloudinary ^2.0.0`) | Configured | Requires `CLOUDINARY_URL` at runtime |

## 8. Build Tools, Testing, and Infrastructure

- **Testing:** Jest `^30.0.0` + Supertest `^7.0.0` (backend); Vitest `^4.1.7` + `@testing-library/react ^16.3.2` (frontend).
- **Linting/Formatting:** ESLint 9/10, Prettier `^3.4.2`, `typescript-eslint`.
- **Local Launcher:** `start.bat` and `kill-ports.ps1` for Windows.
