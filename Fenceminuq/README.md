<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Fenceminuq</strong></h1>
      <p align="center">
        <em>Multi-Tenant Biometric Workforce Intelligence &amp; Geofenced Attendance Platform</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="assets/documentation/project-banner.svg" alt="Fenceminuq — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](LICENSE)
  [![Status](https://img.shields.io/badge/Status-Active%20Development-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-NestJS%20%7C%20React%20%7C%20FastAPI-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>Enterprise workforce attendance, biometric verification, geofenced site monitoring, and AI-assisted operational intelligence in a unified multi-tenant platform.</strong>
</p>

---

## 1. Project Title and Tagline

### Fenceminuq

Fenceminuq is a multi-tenant biometric workforce intelligence and geofenced attendance management platform. It combines a NestJS REST/WebSocket backend, a React 19 Progressive Web App (PWA) frontend with role-based dashboards, and a Python FastAPI biometrics microservice for facial recognition, anti-spoofing, PPE detection, and risk scoring.

**Tagline:** Biometric Workforce Intelligence & Geofenced Site Operations Platform.

| Project information | Details |
|---|---|
| Project name | Fenceminuq |
| Project category | Full-Stack Web Application &amp; Microservice Platform |
| Primary domain | Workforce Management, Biometric Verification &amp; Site Attendance |
| Development status | Active Development (`v2.0.0-production` launcher) |
| Primary language | TypeScript, Python |
| Main framework | NestJS, ReactJS |
| Repository | [https://github.com/TheOrionGD/Fenceminuq](https://github.com/TheOrionGD/Fenceminuq) |
| License | MIT License |
| Intern role | Full Stack Development Intern (academic internship) |
| Company | VDart Academy |
| Duration | January 2026 |

### In Plain English (Non-Technical Summary)

**Fenceminuq** is a smart workplace attendance and safety system. Instead of signing a paper sheet or using a basic punch card, workers check in on their phone or tablet using face or fingerprint verification, and the system confirms they are actually at the right job site. Managers and supervisors get live dashboards to track attendance, safety gear compliance, and site activity.

### Project identity

Fenceminuq is designed as an enterprise multi-tenant workforce platform rather than a single-tenant timeclock. It separates operations across distinct organizational roles—Super Admin, Site Admin, Workforce Supervisor, Vendor Manager, and Worker—while enforcing tenant isolation via Prisma/PostgreSQL, JWT authentication, and role/tenant guards.

The repository represents a multi-service web application composed of:
- `backend/`: NestJS 11 API server with Prisma (PostgreSQL), Mongoose (MongoDB), Socket.IO, Swagger, and Groq AI integration.
- `frontend/`: React 19 + Vite 8 + Tailwind CSS 4 PWA with Leaflet mapping, MediaPipe/face-api client-side vision, and role-scoped modules.
- `biometrics_service/`: Python FastAPI microservice using OpenCV and ONNX Runtime for facial authentication, fingerprint auth, anti-spoofing, PPE detection, and offline caching.

### Project objectives

1. Enforce verifiable, anti-spoofed biometric check-in and check-out for distributed field and site workers.
2. Provide multi-tenant isolation and role-based access control across Super Admins, Site Admins, Supervisors, Vendor Managers, and Workers.
3. Combine relational workforce records (PostgreSQL via Prisma) with high-volume telemetry, audit logs, and AI inference logs (MongoDB via Mongoose).
4. Deliver real-time operational visibility through WebSocket attendance streams, geofenced site maps, and automated PDF/Excel reporting.

---

## 2. Visual Showcase

### Primary application preview

> Note: No screenshot files are currently committed under `assets/documentation/screenshots/` in this repository. Use the Mermaid architecture diagram below and the module breakdown in Section 8 and Section 12 for verified system structure.

### Architecture preview

```mermaid
flowchart LR
    UI["React 19 PWA Frontend\n(Vite :2345)"] -->|REST /api/v1 & Socket.IO| API["NestJS Backend\n(:3456)"]
    API -->|Prisma ORM| PG["PostgreSQL"]
    API -->|Mongoose| MG["MongoDB Telemetry & Logs"]
    API -->|HTTP| BIO["FastAPI Biometrics Service"]
    API -->|SDK| GROQ["Groq AI"]
    API -->|SDK| CLD["Cloudinary"]
    BIO -->|psycopg2 / pymongo| PG
    BIO -->|pymongo| MG
```

*Figure 2: Verified multi-service architecture connecting the React frontend, NestJS backend, FastAPI biometrics service, PostgreSQL, MongoDB, Groq AI, and Cloudinary.*

### Visual asset information

- Main interface: Role-based web dashboards (`super-admin`, `site-admin`, `workforce-supervisor`, `vendor-manager`, `worker`) built with React 19, Tailwind CSS 4, Framer Motion, and Lucide icons.
- Navigation: `react-router-dom` v7 with dedicated route trees per role module.
- Primary workflow: Worker biometric/geofenced check-in and check-out, supervisor live attendance monitoring, and admin/vendor reporting.
- Responsive behavior: Configured as a PWA via `vite-plugin-pwa` with Tailwind CSS responsive utilities.
- Design characteristics: Modular role-oriented UI with Leaflet interactive maps, webcam capture (`react-webcam`), and real-time Socket.IO updates.

---

## 3. About the Project

### Project overview

Fenceminuq addresses the challenge of managing distributed, multi-vendor workforces across physical sites where traditional manual sign-in sheets or basic GPS check-ins are vulnerable to buddy-punching, spoofing, and fragmented reporting.

The platform coordinates three core runtime services:
- **Backend (`backend/`)**: Handles authentication, tenant scoping, shift/site/vendor/worker management, attendance recording, report generation (PDFKit & ExcelJS), and AI assistant endpoints.
- **Frontend (`frontend/`)**: Provides role-specific portals, client-side face detection (`@mediapipe/tasks-vision`, `@vladmandic/face-api`), interactive geofence maps (`leaflet`, `react-leaflet`), and offline-capable storage (`idb`).
- **Biometrics Service (`biometrics_service/`)**: Executes server-side computer vision and security checks including face authentication, fingerprint authentication, anti-spoofing, watchlist screening, PPE detection, trust scoring, and risk evaluation.

### Problem statement

Workforce-heavy operations (construction, facilities, industrial sites, and vendor-managed labor) struggle with:
- Attendance fraud and proxy check-ins ("buddy punching").
- Lack of real-time visibility into who is physically present at which geofenced site.
- Disconnected systems for vendor contracts, shift scheduling, compliance documents, and incident escalation.

### Proposed solution

Fenceminuq unifies identity, location, and operational telemetry:
- Workers check in/out using biometric verification backed by anti-spoofing and trust/risk engines.
- Supervisors monitor live attendance streams, occupancy, geofence alerts, and manual attendance approvals via Socket.IO.
- Site Admins, Vendor Managers, and Super Admins manage sites, shifts, workers, billing/compliance, and exportable reports.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Super Admin | Platform-wide governance, tenant/org management, security &amp; audit oversight | `super-admin` module, `platform` controller, MongoDB audit logs |
| Site Admin | Site configuration, geofencing, shift management, local workforce oversight | `site-admin` module, `sites` &amp; `shifts` backend modules |
| Workforce Supervisor | Live attendance monitoring, incident escalation, task assignment | `workforce-supervisor` module, `events.gateway.ts` Socket.IO stream |
| Vendor Manager | Vendor worker onboarding, contract assignment, compliance &amp; billing reports | `vendor-manager` module, `vendors` &amp; `reports` backend modules |
| Worker | Fast check-in/out, shift schedule viewing, attendance history, document upload | `worker` module, `attendance` &amp; `biometrics` endpoints |

### Project scope

**Included in the current implementation**

- NestJS 11 backend with JWT auth, role/tenant guards, Swagger (`/api/docs`), Helmet, Throttler, and global validation/transform interceptors.
- PostgreSQL schema via Prisma (`backend/prisma/schema.prisma`) and MongoDB schemas via Mongoose (`ai-chat`, `ai-inference-log`, `analytics-snapshot`, `audit-log`, `telemetry`).
- React 19 frontend with 5 role modules, Zustand state management, TanStack Query, i18next, and Leaflet maps.
- Python FastAPI biometrics service with face/fingerprint auth, anti-spoof, PPE detector, watchlist, risk engine, trust engine, and offline cache.

**Partially implemented**

- Visual documentation assets (`assets/documentation/screenshots/` and `project-banner.svg` are not yet committed).
- Automated end-to-end coverage across all three services simultaneously.

**Outside the current implementation**

- Native iOS/Android mobile binaries (delivered as a web PWA instead).
- Production Kubernetes/Docker orchestration manifests in the repository root.

### Current implementation status

The core application code across `backend/`, `frontend/`, and `biometrics_service/` is implemented and structured for local multi-service execution (including `start.bat` for Windows). Unit/e2e test suites exist for backend (`jest`) and frontend (`vitest`), while full cross-service integration depends on external database and API credentials.

---

## 4. Why This Project Matters

### Practical problem

Managing multi-vendor workforces across multiple physical sites requires verifiable proof of presence, clear tenant boundaries, and immediate visibility into attendance anomalies or safety compliance gaps.

### Existing challenges

1. **Identity Spoofing:** Basic PIN or badge systems allow proxy check-ins without verifying the physical person.
2. **Fragmented Tooling:** Attendance, vendor management, shift scheduling, and incident reporting often live in separate tools.
3. **Delayed Reporting:** Manual reconciliation of worker hours across vendors delays billing and compliance audits.

### Project approach

Fenceminuq separates transactional workforce state (PostgreSQL/Prisma) from high-frequency telemetry and AI/audit logs (MongoDB/Mongoose), while offloading compute-intensive computer vision to a dedicated Python FastAPI service (`biometrics_service/`).

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Attendance Integrity | Reduced proxy check-ins via facial/fingerprint verification &amp; anti-spoofing | `biometrics_service/face_auth.py`, `antispoof.py`, `backend/src/biometrics/` |
| Multi-Tenant Security | Strict role and tenant isolation across organizations | `backend/src/auth/tenant.guard.ts`, `roles.guard.ts`, `tenant-scope.ts` |
| Operational Visibility | Real-time attendance stream and geofence alerts | `backend/src/events/events.gateway.ts`, `frontend/src/modules/workforce-supervisor/` |

### Limitations and practical considerations

- Requires PostgreSQL, MongoDB, and optional Cloudinary/Groq API credentials to run all features.
- Biometrics service relies on Python CV dependencies (`opencv-python`, `onnxruntime`, `numpy`) and model files (`download_models.py`).
- `start.bat` targets Windows environments for one-click local booting of Backend (`3456`) and Frontend (`2345`).

---

## 5. Key Features

### Feature 01 — Multi-Tenant Authentication &amp; RBAC

**Purpose:** Securely authenticate users and enforce strict tenant and role boundaries across all API endpoints and UI routes.

**Description:** Implements JWT-based authentication with Passport, bcrypt password hashing, platform-scope decorators, role guards, and tenant context interceptors.

**How it works:**

1. User authenticates via `/api/v1/auth` endpoints and receives a signed JWT.
2. `JwtAuthGuard`, `RolesGuard`, and `TenantGuard` validate token claims and route permissions.
3. `AuthContextInterceptor` and `TenantContextInterceptor` attach scoped context to downstream service calls.

**Technical implementation:** `backend/src/auth/`, `backend/src/common/interceptors/`, `frontend/src/store/useAuthStore.ts`.

**User benefit:** Prevents cross-tenant data leakage and tailors UI capabilities to each user's exact role.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — Biometric Verification &amp; EdgeGuard AI

**Purpose:** Verify worker identity and site safety compliance using computer vision and risk scoring.

**Description:** A dedicated FastAPI service processes facial and fingerprint authentication, anti-spoofing checks, PPE detection, watchlist screening, and trust/risk scoring.

**How it works:**

1. Frontend captures webcam/biometric input (`react-webcam`, `@mediapipe/tasks-vision`, `@vladmandic/face-api`).
2. Backend forwards verification payloads to `biometrics_service/app.py`.
3. CV modules (`face_auth.py`, `antispoof.py`, `ppe_detector.py`, `risk_engine.py`, `trust_engine.py`) return verification and risk results.

**Technical implementation:** `biometrics_service/`, `backend/src/biometrics/`.

**User benefit:** Eliminates buddy-punching and flags spoofing or PPE compliance issues in real time.

**Implementation status:** IMPLEMENTED_NOT_FULLY_VERIFIED

### Feature 03 — Geofenced Attendance &amp; Real-Time Monitoring

**Purpose:** Track worker clock-in/clock-out events against site geofences and stream live updates to supervisors.

**Description:** Combines Leaflet site mapping with Socket.IO WebSockets to broadcast attendance events, occupancy updates, and geofence alerts.

**How it works:**

1. Workers clock in/out from the `worker` portal with location and biometric data.
2. `attendance.service.ts` validates shift/site rules and persists records in PostgreSQL.
3. `events.gateway.ts` emits real-time updates to `workforce-supervisor` dashboards.

**Technical implementation:** `backend/src/attendance/`, `backend/src/events/`, `backend/src/sites/`, `frontend/src/modules/workforce-supervisor/`.

**User benefit:** Supervisors get immediate visibility into site occupancy and attendance exceptions.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 04 — Automated Reporting &amp; AI Assistant

**Purpose:** Generate exportable operational reports and provide AI-assisted workforce insights.

**Description:** Supports PDF and Excel report generation (`pdfkit`, `exceljs`) alongside Groq-powered AI chat and inference logging in MongoDB.

**How it works:**

1. Admins or Vendor Managers request attendance or billing reports via `/api/v1/reports`.
2. `reports.service.ts` aggregates PostgreSQL data and formats PDF/XLSX outputs.
3. `ai.service.ts` processes natural-language queries via `groq-sdk` and logs interactions to MongoDB.

**Technical implementation:** `backend/src/reports/`, `backend/src/ai/`, `backend/src/mongo/schemas/ai-chat.schema.ts`.

**User benefit:** Eliminates manual spreadsheet compilation and speeds up operational analysis.

**Implementation status:** IMPLEMENTED_NOT_FULLY_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Authentication &amp; RBAC | `backend/src/auth` | Implemented | `auth.controller.ts`, `auth.service.spec.ts` |
| Attendance Management | `backend/src/attendance` | Implemented | `attendance.controller.ts`, `attendance.service.spec.ts` |
| Biometrics Integration | `backend/src/biometrics` &amp; `biometrics_service` | Implemented | `biometrics.service.spec.ts`, `biometrics_service/app.py` |
| Real-Time WebSockets | `backend/src/events` | Implemented | `events.gateway.ts`, `supervisor.socket.ts` |
| Sites, Shifts &amp; Vendors | `backend/src/sites`, `shifts`, `vendors` | Implemented | Controllers, DTOs, and services present |
| Reports &amp; Analytics | `backend/src/reports`, `analytics` | Implemented | `pdfkit`, `exceljs`, `analytics-snapshot.schema.ts` |
| AI Assistant | `backend/src/ai` | Implemented | `ai.service.ts` (`groq-sdk`) |

### Supporting capabilities

- Internationalization (`i18next`, `react-i18next`) in the frontend.
- Offline caching (`idb` on frontend, `offline_cache.py` in biometrics service).
- Rate limiting (`@nestjs/throttler`) and security headers (`helmet`).
- OpenAPI/Swagger documentation served at `/api/docs`.

---

## 6. How It Works

### System execution overview

On startup, the NestJS backend initializes on port `3456` with global prefix `/api/v1`, Helmet security headers, CORS for `http://localhost:2345`, global `ValidationPipe`, `HttpExceptionFilter`, and context interceptors. The React frontend runs on port `2345` via Vite and communicates with the backend over REST and Socket.IO. The Python FastAPI biometrics service runs independently and connects to PostgreSQL and MongoDB.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Client Request (React PWA :2345)"] --> B["NestJS Global Pipes &amp; Helmet (:3456)"]
    B --> C["JWT, Role &amp; Tenant Guards"]
    C --> D["Controller &amp; Service Layer"]
    D --> E{"Biometric Check?"}
    E -->|Yes| F["FastAPI Biometrics Service"]
    E -->|No| G["Prisma (PostgreSQL) / Mongoose (MongoDB)"]
    F --> G
    G --> H["TransformInterceptor &amp; Socket.IO Broadcast"]
    H --> I["JSON / File Response to Client"]
```

### Request processing

1. **Input:** JSON/multipart HTTP requests to `/api/v1/*` or WebSocket events via Socket.IO.
2. **Validation:** `ValidationPipe` (`whitelist: true`, `transform: true`, `forbidNonWhitelisted: true`) validates DTOs using `class-validator`.
3. **Processing:** Domain services (`auth`, `attendance`, `biometrics`, `sites`, `shifts`, `vendors`, `workers`, `reports`, `ai`) execute business logic.
4. **Persistence:** Prisma (`@prisma/adapter-pg`) persists relational data in PostgreSQL; Mongoose persists telemetry, audit logs, and AI logs in MongoDB.
5. **Response:** `TransformInterceptor` standardizes API responses; `BigInt.prototype.toJSON` safely serializes 64-bit integers.
6. **Error handling:** `HttpExceptionFilter` catches and formats exceptions consistently.

### Component interaction

- **Frontend ↔ Backend:** Axios/fetch (`frontend/src/utils/api.ts`) + `socket.io-client`.
- **Backend ↔ Biometrics:** HTTP calls from `biometrics.service.ts` to the FastAPI service.
- **Backend ↔ External APIs:** `groq-sdk` for AI inference and `cloudinary` for media storage.

### Data lifecycle

Data enters via authenticated forms or webcam/biometric capture, is validated at DTO boundaries, stored in PostgreSQL (core entities) and MongoDB (logs/telemetry), queried for dashboards/reports, and archived or deleted via admin/platform endpoints.

### Failure handling

- MongoDB client initialization in `biometrics_service/app.py` is non-blocking and degrades gracefully if `MONGO_URI` is unset or unreachable.
- NestJS `HttpExceptionFilter` ensures structured error payloads on validation, auth, or runtime failures.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | TypeScript / Python | TS `^5.7.3` (backend), `~6.0.2` (frontend) | Application &amp; CV service logic |
| Frontend | React, Vite, Tailwind CSS | React `^19.2.6`, Vite `^8.0.12`, Tailwind `^4.3.0` | Role-based PWA &amp; UI |
| Backend | NestJS, Express, Socket.IO | NestJS `^11.0.1` | REST API &amp; real-time WebSockets |
| Database | PostgreSQL (Prisma) &amp; MongoDB (Mongoose) | Prisma `^7.8.0`, Mongoose `^9.6.3` | Relational core &amp; telemetry/logs |
| Authentication | Passport, JWT, bcrypt | `@nestjs/jwt ^11.0.2`, `bcrypt ^6.0.0` | Token auth &amp; password hashing |
| API | REST (`/api/v1`), Swagger, WebSockets | `@nestjs/swagger ^11.4.4` | OpenAPI docs &amp; real-time events |
| Testing | Jest (backend), Vitest (frontend) | Jest `^30.0.0`, Vitest `^4.1.7` | Unit &amp; e2e testing |
| Deployment | Windows Launcher (`start.bat`), Vite PWA | `vite-plugin-pwa ^1.3.0` | Local multi-service startup &amp; PWA |

### Programming languages

- **TypeScript:** Powers both the NestJS backend and React frontend.
- **Python:** Powers the FastAPI biometrics and computer vision microservice (`biometrics_service/`).

### Frontend technologies

- **UI &amp; Styling:** React 19, Tailwind CSS 4, Framer Motion, Lucide React.
- **State &amp; Data:** Zustand, TanStack React Query, React Hook Form, IndexedDB (`idb`).
- **Maps &amp; Vision:** Leaflet, React Leaflet, `react-webcam`, `@mediapipe/tasks-vision`, `@vladmandic/face-api`.

### Backend technologies

- **Framework:** NestJS 11 (`@nestjs/common`, `@nestjs/core`, `@nestjs/platform-express`, `@nestjs/websockets`).
- **Security &amp; Docs:** `helmet`, `@nestjs/throttler`, `@nestjs/swagger`.
- **Reporting &amp; AI:** `pdfkit`, `exceljs`, `groq-sdk`, `cloudinary`.

### Database and storage

- **PostgreSQL:** Accessed via Prisma 7 (`@prisma/client`, `@prisma/adapter-pg`, `pg`) in the backend and `psycopg2-binary` in Python.
- **MongoDB:** Accessed via Mongoose 9 in the backend and `pymongo` in Python for `ai-chat`, `ai-inference-log`, `analytics-snapshot`, `audit-log`, and `telemetry`.

### External integrations

| Integration | Purpose | Connection method | Status |
|---|---|---|---|
| Groq AI | AI assistant &amp; inference | `groq-sdk` | Implemented |
| Cloudinary | Media &amp; image storage | `cloudinary` SDK | Implemented |

### Development and build tools

- **Backend:** Nest CLI, ESLint 9, Prettier 3, `ts-jest`, `ts-node`.
- **Frontend:** Vite 8, TypeScript, ESLint 10, Vitest 4, `@testing-library/react`.

---

## 8. Application Preview

### Interface overview

The frontend (`frontend/src/modules/`) is organized into five role-specific portals:
- `super-admin`: Organization management, system monitoring, storage management, billing, security, and user management.
- `site-admin`: Site configuration, geofence management, shift setup, and local administration.
- `workforce-supervisor`: Live workforce page, attendance stream, manual attendance approval, incident reports, and task assignment.
- `vendor-manager`: My workers, worker assignment, compliance status, and billing/attendance reports.
- `worker`: Check-in/out, shift schedule, attendance history, documents, profile, and support.

### Responsive behavior

Built with Tailwind CSS 4 and configured as a Progressive Web App (`vite-plugin-pwa`), supporting desktop and mobile viewports.

### Non-visual project preview

- **Swagger OpenAPI UI:** Available at `http://localhost:3456/api/docs` when the backend is running.
- **API Base Path:** `http://localhost:3456/api/v1`

---

## 9. Getting Started

### Prerequisites

Ensure the following are installed:

| Requirement | Minimum version | Purpose |
|---|---|---|
| Node.js | 20+ (recommended) | Running NestJS backend &amp; Vite frontend |
| npm | 10+ | Installing JS/TS dependencies |
| Python | 3.10+ | Running `biometrics_service` |
| PostgreSQL | 14+ | Primary relational database |
| MongoDB | 6+ | Telemetry, audit, and AI logs |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Fenceminuq.git
cd Fenceminuq
```

### Install dependencies

```bash
# Root dependencies
npm install

# Backend dependencies
cd backend
npm install

# Frontend dependencies
cd ../frontend
npm install

# Biometrics service dependencies
cd ../biometrics_service
pip install -r requirements.txt
```

### Environment configuration

Create a local environment file using the example configuration:

```bash
cp .env.example .env
```

Configure the required variables:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/fenceminuq
MONGODB_URI=mongodb://localhost:27017/fenceminuq
CLOUDINARY_URL=cloudinary://api_key:api_secret@cloud_name
```

| Variable | Required | Purpose |
|---|---|---|
| `DATABASE_URL` | Yes | PostgreSQL connection string for Prisma |
| `MONGODB_URI` | Yes | MongoDB connection string for Mongoose |
| `CLOUDINARY_URL` | No | Cloudinary media upload credentials |

Never commit real credentials or secrets.

### Database setup

Run Prisma migrations/push and seed from `backend/`:

```bash
cd backend
npx prisma generate
npx prisma db push
npm run seed
```

### Start the development environment

On Windows, you can use the interactive launcher:

```bash
start.bat
```

Or start each service manually:

```bash
# Terminal 1 — Backend (port 3456)
cd backend
npm run start:dev

# Terminal 2 — Frontend (port 2345)
cd frontend
npm run dev

# Terminal 3 — Biometrics Service
cd biometrics_service
uvicorn app:app --reload
```

### Build the application

```bash
# Backend build
cd backend
npm run build

# Frontend build
cd frontend
npm run build
```

### Run tests

```bash
# Backend unit tests
cd backend
npm test

# Frontend unit tests
cd frontend
npm test
```

### Verify installation

- Backend API &amp; Swagger: `http://localhost:3456/api/docs`
- Frontend UI: `http://localhost:2345`

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| Ports `3456` or `2345` in use | Previous dev server still running | Run `kill-ports.ps1` or option `[2]` in `start.bat` |
| Prisma client errors | Client not generated after schema pull | Run `npx prisma generate` inside `backend/` |
| Biometrics service import errors | Missing Python CV packages | Run `pip install -r biometrics_service/requirements.txt` |

---

## 10. How to Use

### Initial access

Start the backend (`3456`), frontend (`2345`), and biometrics service, then open `http://localhost:2345` in your browser.

### Authentication workflow

Users log in through the frontend authentication screen, which posts credentials to `/api/v1/auth` and stores the returned JWT in `useAuthStore`. Subsequent requests include the Bearer token.

### Main application workflow

1. Admin/Vendor Manager registers sites, shifts, and workers.
2. Worker opens the `worker` portal and initiates check-in with webcam/biometric capture.
3. Backend validates geofence/shift rules and delegates biometric verification to `biometrics_service`.
4. Attendance is recorded in PostgreSQL and broadcast via Socket.IO to `workforce-supervisor`.
5. Supervisors and Admins review live attendance, handle exceptions, and export PDF/Excel reports.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Super Admin | Platform-wide org, user, security, and storage management | Scoped to platform administration |
| Site Admin | Site, geofence, and shift administration | Scoped to assigned tenant/sites |
| Workforce Supervisor | Live monitoring, manual attendance approval, incident escalation | Cannot alter platform-level billing |
| Vendor Manager | Worker onboarding, contract assignment, compliance &amp; billing reports | Scoped to vendor's workers |
| Worker | Check-in/out, view schedule &amp; history, upload documents | Self-service only |

### Ending a session

Users log out from the frontend UI, clearing the local auth store (`useAuthStore`). Local services can be stopped via `kill-ports.ps1` or `Ctrl+C`.

---

## 11. Project Highlights

### Engineering highlights

- **Dual-Database Architecture:** Uses PostgreSQL (Prisma) for relational integrity and MongoDB (Mongoose) for high-volume telemetry, audit logs, and AI inference logs.
- **Dedicated CV Microservice:** Isolates Python/OpenCV/ONNX workloads in `biometrics_service/` rather than blocking the Node.js event loop.
- **Role-Modular Frontend:** Cleanly separates `super-admin`, `site-admin`, `workforce-supervisor`, `vendor-manager`, and `worker` into independent feature modules.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| NestJS + FastAPI split | Leverage TypeScript for enterprise APIs and Python for CV/ONNX | Requires running two backend processes |
| Prisma + Mongoose | Separate transactional entities from append-heavy telemetry | Dual connection strings (`DATABASE_URL`, `MONGODB_URI`) |
| Vite PWA + Leaflet | Offline-capable field usage and interactive geofence mapping | Browser-first deployment without native app stores |

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| Backend API (`backend/`) | Implemented | NestJS 11, Prisma, Mongoose, Swagger |
| Frontend PWA (`frontend/`) | Implemented | React 19, Vite 8, 5 role modules |
| Biometrics Service (`biometrics_service/`) | Implemented | FastAPI, OpenCV, ONNX Runtime |

---

## 12. Technical Overview

### Project structure

```text
Fenceminuq/
│
├── backend/
│   ├── prisma/              # schema.prisma, seed.ts, upload-csv-data.ts
│   ├── src/
│   │   ├── ai/              # Groq AI assistant
│   │   ├── analytics/       # Analytics service
│   │   ├── attendance/      # Check-in/out &amp; attendance records
│   │   ├── auth/            # JWT, roles, tenant guards
│   │   ├── biometrics/      # Biometrics proxy &amp; DTOs
│   │   ├── common/          # Filters, interceptors, tenant-scope
│   │   ├── events/          # Socket.IO gateway
│   │   ├── mongo/           # Mongoose schemas
│   │   ├── platform/        # Platform controller
│   │   ├── prisma/          # PrismaService
│   │   ├── reports/         # PDFKit &amp; ExcelJS exports
│   │   ├── shifts/          # Shift management
│   │   ├── sites/           # Site &amp; geofence management
│   │   ├── users/           # User service
│   │   ├── vendors/         # Vendor management
│   │   └── workers/         # Worker &amp; worker-request controllers
│   └── package.json
│
├── biometrics_service/
│   ├── app.py               # FastAPI entry point
│   ├── face_auth.py         # Facial recognition
│   ├── fingerprint_auth.py  # Fingerprint verification
│   ├── antispoof.py         # Anti-spoofing detection
│   ├── ppe_detector.py      # PPE compliance detection
│   ├── risk_engine.py       # Risk scoring
│   ├── trust_engine.py      # Trust scoring
│   ├── watchlist.py         # Watchlist screening
│   ├── offline_cache.py     # Offline cache sync
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── modules/         # super-admin, site-admin, workforce-supervisor, vendor-manager, worker
│   │   ├── store/           # useAuthStore.ts
│   │   └── utils/           # api.ts, cryptoUtils.ts, terminalLogger.ts
│   └── package.json
│
├── .env.example
├── kill-ports.ps1
├── start.bat
├── LICENSE
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `backend/src/auth` | JWT auth, RBAC, tenant isolation | `auth.service.ts`, `tenant.guard.ts`, `roles.guard.ts` |
| `backend/src/attendance` | Attendance recording &amp; validation | `attendance.controller.ts`, `attendance.service.ts` |
| `backend/src/events` | Real-time WebSocket broadcasting | `events.gateway.ts` |
| `biometrics_service/` | CV biometric &amp; safety inference | `app.py`, `face_auth.py`, `antispoof.py` |
| `frontend/src/modules/` | Role-specific UI portals | `super-admin`, `site-admin`, `workforce-supervisor`, `vendor-manager`, `worker` |

---

## 13. Security and Reliability

### Authentication

JWT-based authentication (`@nestjs/jwt`, `passport-jwt`) with `bcrypt` password hashing.

### Authorization

Enforced via `JwtAuthGuard`, `RolesGuard`, `@Roles()`, `@PlatformScope()`, and `TenantGuard`.

### Input validation

Global `ValidationPipe` with `whitelist: true`, `transform: true`, and `forbidNonWhitelisted: true`.

### Secret management

Environment variables are loaded via `@nestjs/config` and `.env` (excluded from Git via `.gitignore`, with `.env.example` provided as a template).

### Data protection

- `helmet` middleware for HTTP security headers.
- `@nestjs/throttler` for rate limiting.
- `cryptography` (AES) in `biometrics_service/app.py`.

### Error handling

Global `HttpExceptionFilter` in NestJS and non-blocking MongoDB fallback in `biometrics_service/app.py`.

### Known limitations

- Default `start.bat` and CORS origins (`localhost:2345`) are configured for local development and must be updated for production domains.

---

## 14. Testing and Deployment

### Testing strategy

Unit and integration tests are configured per service using Jest (`backend/`) and Vitest (`frontend/`).

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| Backend unit tests | Jest | `app.controller.spec.ts`, `attendance.service.spec.ts`, `auth.service.spec.ts`, `biometrics.service.spec.ts` | Configured |
| Backend E2E tests | Jest + Supertest | `backend/test/app.e2e-spec.ts` | Configured |
| Frontend unit tests | Vitest + Testing Library | `cryptoUtils.spec.ts` | Configured |

### Execute tests

```bash
cd backend && npm test
cd frontend && npm test
```

### Build verification

```bash
cd backend && npm run build
cd frontend && npm run build
```

### Operational verification

Verify backend health and API schema at `http://localhost:3456/api/docs` and frontend availability at `http://localhost:2345`.

---

## 15. Future Improvements

### Planned technical improvements

1. **Containerization:** Add `Dockerfile` and `docker-compose.yml` for unified multi-service deployment.
2. **Visual Documentation:** Add verified screenshots and architecture diagrams under `assets/documentation/`.
3. **Expanded E2E Coverage:** Add cross-service integration tests covering NestJS ↔ FastAPI biometrics flows.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| Full-Stack TypeScript | NestJS 11 backend &amp; React 19 frontend | `backend/src/`, `frontend/src/` |
| Computer Vision &amp; AI | Facial/fingerprint auth, anti-spoof, PPE detection | `biometrics_service/` |
| Dual-Database Design | PostgreSQL (Prisma) + MongoDB (Mongoose) | `backend/prisma/`, `backend/src/mongo/` |
| Real-Time Systems | Socket.IO attendance &amp; alert streaming | `backend/src/events/events.gateway.ts` |

### Engineering skills

- Multi-tenant RBAC architecture and interceptor-based context propagation.
- Microservice separation between Node.js APIs and Python CV workloads.
- Automated PDF/Excel reporting and Swagger API documentation.

---

## 17. Author Profile

### Project author

**TheOrionGD**

Creator and maintainer of the Fenceminuq platform.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

Designed and implemented the multi-tenant NestJS backend, React 19 role-based PWA frontend, and FastAPI biometrics microservice.

### Repository contributors

| Contributor | Project Role &amp; Responsibility | GitHub Profile |
|---|---|---|
| **TheOrionGD** | Biometrics Services Maintainer (`biometrics_service/`) &amp; Project Lead | [https://github.com/TheOrionGD](https://github.com/TheOrionGD) |
| **GRISH-SWIZZ** | Backend Services Maintainer (`backend/`) | [https://github.com/GRISH-SWIZZ](https://github.com/GRISH-SWIZZ) |
| **Girijesh26** | Frontend Services Maintainer (`frontend/`) | [https://github.com/Girijesh26](https://github.com/Girijesh26) |

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| NestJS | Backend framework | MIT License |
| React &amp; Vite | Frontend framework &amp; bundler | MIT License |
| FastAPI &amp; OpenCV | Biometrics microservice &amp; CV | MIT / Apache-2.0 |
| Prisma &amp; Mongoose | Database ORMs | Apache-2.0 / MIT |

### Final note

Fenceminuq is an active multi-service workforce intelligence platform combining biometric verification, geofenced attendance, and role-based operational dashboards.

---

<p align="center">
  <sub>Powered by NestJS, React, FastAPI, PostgreSQL &amp; MongoDB · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Fenceminuq</sub>
</p>
