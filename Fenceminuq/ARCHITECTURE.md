# System Architecture — Fenceminuq

> **Related documentation:** [README.md](README.md) · [TECH_STACK.md](TECH_STACK.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)

---

## 1. Architecture Overview

Fenceminuq uses a **multi-service, multi-tenant architecture** composed of:
1. **Frontend PWA (`frontend/`)**: React 19 + Vite 8 + Tailwind CSS 4 on port `2345`.
2. **Backend API (`backend/`)**: NestJS 11 REST + Socket.IO server on port `3456` (`/api/v1`, Swagger at `/api/docs`).
3. **Biometrics Microservice (`biometrics_service/`)**: Python FastAPI + OpenCV + ONNX Runtime service.
4. **Dual Persistence**: PostgreSQL (Prisma) for relational core entities and MongoDB (Mongoose) for telemetry, audit logs, and AI inference logs.

```mermaid
flowchart TB
    subgraph Client["Client Layer (Port 2345)"]
        FE["React 19 PWA\n(5 Role Modules)"]
    end

    subgraph API["Application Layer (Port 3456)"]
        BE["NestJS 11 API\n(/api/v1 + Socket.IO)"]
    end

    subgraph CV["Biometrics &amp; EdgeGuard AI"]
        BIO["FastAPI Service\n(OpenCV + ONNX)"]
    end

    subgraph Data["Data &amp; External Services"]
        PG["PostgreSQL (Prisma)"]
        MG["MongoDB (Mongoose)"]
        GROQ["Groq AI"]
        CLD["Cloudinary"]
    end

    FE -->|REST &amp; Socket.IO| BE
    BE -->|HTTP| BIO
    BE -->|Prisma| PG
    BE -->|Mongoose| MG
    BE -->|SDK| GROQ
    BE -->|SDK| CLD
    BIO -->|psycopg2| PG
    BIO -->|pymongo| MG
```

## 2. Architecture Style and Design Decisions

- **Service Separation:** Python handles CV/ONNX workloads (`face_auth.py`, `antispoof.py`, `ppe_detector.py`) so heavy image processing never blocks Node.js.
- **Polyglot Persistence:** PostgreSQL enforces ACID relational integrity for users, tenants, sites, shifts, and attendance; MongoDB handles high-volume append-only telemetry and audit logs.
- **Global Pipeline:** `backend/src/main.ts` configures `helmet()`, `ValidationPipe`, `HttpExceptionFilter`, `TransformInterceptor`, `AuthContextInterceptor`, and `TenantContextInterceptor`.

## 3. Service and Module Responsibilities

- **Backend Modules (`backend/src/`):** `ai`, `analytics`, `attendance`, `auth`, `biometrics`, `common`, `events`, `mongo`, `platform`, `prisma`, `reports`, `shifts`, `sites`, `users`, `vendors`, `workers`.
- **Frontend Modules (`frontend/src/modules/`):** `super-admin`, `site-admin`, `workforce-supervisor`, `vendor-manager`, `worker`.
- **Biometrics Modules (`biometrics_service/`):** `app.py`, `face_auth.py`, `fingerprint_auth.py`, `antispoof.py`, `ppe_detector.py`, `risk_engine.py`, `trust_engine.py`, `watchlist.py`, `journey_tracker.py`, `offline_cache.py`, `datalake_adapter.py`.

## 4. Authentication and Authorization Flow

1. Client submits credentials to `/api/v1/auth`.
2. `JwtAuthGuard` validates the Bearer JWT on protected routes.
3. `RolesGuard` and `TenantGuard` enforce `@Roles()`, `@PlatformScope()`, and tenant boundaries.
4. `AuthContextInterceptor` and `TenantContextInterceptor` propagate scoped context to services.

## 5. Known Architectural Limitations

- CORS origins in `backend/src/main.ts` are hardcoded to `http://localhost:2345` and `http://127.0.0.1:2345`.
- No Docker/Kubernetes manifests are currently included in the repository root.
