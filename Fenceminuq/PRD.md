# Product Requirements Document (PRD) — Fenceminuq

> **Related documentation:** [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [DESIGN.md](DESIGN.md) · [USER_FLOW.md](USER_FLOW.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)

---

## 1. Product Overview and Vision

**Fenceminuq** is a multi-tenant biometric workforce intelligence and geofenced attendance management platform. Its vision is to eliminate attendance fraud, enforce site safety compliance, and unify multi-vendor workforce operations under a single real-time platform.

## 2. Problem Statement and Objectives

### Problem Statement
Distributed, vendor-managed workforces across physical sites face:
- Proxy check-ins ("buddy punching") with PIN or badge systems.
- Lack of real-time visibility into site occupancy and geofence compliance.
- Fragmented tools for shift scheduling, vendor billing, compliance documents, and incident reporting.

### Objectives
1. Enforce biometric verification (facial and fingerprint) with anti-spoofing and risk scoring.
2. Provide strict multi-tenant isolation across organizations, sites, and vendors.
3. Deliver real-time attendance streams and geofence alerts to supervisors.
4. Automate PDF/Excel reporting and AI-assisted operational insights.

## 3. Target Users and User Personas

| Persona | Role | Primary Goals |
|---|---|---|
| **Super Admin** | Platform Owner | Manage tenants/organizations, platform security, storage, and global audit logs |
| **Site Admin** | Site Operations Lead | Configure sites, geofences, kiosks, shifts, and local workforce |
| **Workforce Supervisor** | Field Supervisor | Monitor live attendance streams, approve manual attendance, handle incidents |
| **Vendor Manager** | Staffing / Contractor Lead | Onboard workers, assign contracts, track compliance and billing reports |
| **Worker** | Field / Site Employee | Check in/out biometrically, view shift schedules, upload compliance documents |

## 4. Functional Requirements

| ID | Requirement | Module | Status |
|---|---|---|---|
| FR-01 | JWT authentication &amp; role-based access control | `backend/src/auth` | Implemented |
| FR-02 | Multi-tenant organization &amp; site scoping | `backend/src/common`, `sites` | Implemented |
| FR-03 | Biometric enrollment &amp; verification (face/fingerprint/anti-spoof) | `biometrics_service/`, `backend/src/biometrics` | Implemented (requires runtime verification) |
| FR-04 | Geofenced attendance check-in/check-out | `backend/src/attendance`, `frontend/src/modules/worker` | Implemented |
| FR-05 | Real-time attendance &amp; alert streaming via Socket.IO | `backend/src/events` | Implemented |
| FR-06 | Shift, vendor, and worker lifecycle management | `backend/src/shifts`, `vendors`, `workers` | Implemented |
| FR-07 | PDF and Excel report generation | `backend/src/reports` | Implemented |
| FR-08 | AI-assisted operational chat &amp; inference logging | `backend/src/ai`, `backend/src/mongo` | Implemented (requires Groq API key) |

## 5. Non-Functional Requirements

- **Security:** Helmet headers, rate limiting (`@nestjs/throttler`), `ValidationPipe` (`whitelist: true`, `forbidNonWhitelisted: true`), bcrypt password hashing, and JWT Bearer auth.
- **Scalability &amp; Separation:** Compute-heavy CV workloads isolated in Python FastAPI (`biometrics_service/`); relational data in PostgreSQL and telemetry/logs in MongoDB.
- **Availability &amp; Offline Support:** Frontend PWA (`vite-plugin-pwa`) with IndexedDB (`idb`) and `biometrics_service/offline_cache.py`.

## 6. User Stories and Use Cases

- **As a Worker**, I want to check in at my assigned site using facial verification so my attendance is logged accurately.
- **As a Workforce Supervisor**, I want to see live check-ins and geofence alerts so I can respond to site anomalies immediately.
- **As a Vendor Manager**, I want to export attendance and billing reports in PDF/Excel so I can reconcile contractor hours.
- **As a Super Admin**, I want to review audit logs and manage tenant organizations so platform security is maintained.

## 7. Product Scope and Limitations

- **In Scope:** Web PWA frontend, NestJS REST/WebSocket API, FastAPI biometrics microservice, PostgreSQL + MongoDB persistence.
- **Out of Scope:** Native iOS/Android binaries, Kubernetes/Terraform production manifests.
- **Limitations:** Requires external PostgreSQL, MongoDB, and optional Cloudinary/Groq credentials; `start.bat` targets Windows local development.

## 8. Dependencies and Constraints

- Node.js 20+, Python 3.10+, PostgreSQL 14+, MongoDB 6+.
- External optional services: Groq AI (`groq-sdk`), Cloudinary (`cloudinary`).

## 9. Success Criteria

- All 5 role portals render and authenticate against `/api/v1/auth`.
- Attendance check-in/out persists to PostgreSQL and broadcasts via Socket.IO.
- Biometric verification returns structured trust/risk/anti-spoof results.

## 10. Current Implementation Status vs. Planned Requirements

- **Implemented:** Core backend modules, 5 frontend role modules, Prisma/Mongoose schemas, FastAPI biometrics service.
- **Partially Implemented / Unverified:** End-to-end cross-service automated tests; visual documentation screenshots.
- **Planned:** Containerized deployment (`Dockerfile` / `docker-compose.yml`).
