# Database Schema Documentation — Fenceminuq

> **Related documentation:** [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)

---

## 1. Database Technology and Configuration

Fenceminuq uses a dual-database persistence layer:
- **PostgreSQL (via Prisma 7 &amp; `@prisma/adapter-pg`):** Defined in `backend/prisma/schema.prisma`.
- **MongoDB (via Mongoose 9):** Defined in `backend/src/mongo/schemas/`.

## 2. PostgreSQL Enums (`backend/prisma/schema.prisma`)

- `Role`
- `WorkerState`
- `IncidentSeverity`

## 3. PostgreSQL Models (`backend/prisma/schema.prisma`)

| Model | Purpose | Source Line |
|---|---|---|
| `User` | Platform users, credentials, and role assignments | `schema.prisma:39` |
| `Vendor` | Staffing/contractor vendor organizations | `schema.prisma:105` |
| `Site` | Physical work sites and geofence definitions | `schema.prisma:121` |
| `WorkerSite` | Many-to-many assignment of workers to sites | `schema.prisma:135` |
| `Attendance` | Check-in/check-out records and verification metadata | `schema.prisma:151` |
| `Kiosk` | Site kiosk devices | `schema.prisma:182` |
| `Shift` | Scheduled work shifts | `schema.prisma:197` |
| `Incident` | Site safety/operational incidents | `schema.prisma:211` |
| `Tenant` | Multi-tenant organization entities | `schema.prisma:224` |
| `OrganizationRequest` | Tenant onboarding/registration requests | `schema.prisma:248` |
| `UserBiometrics` | Encrypted/encoded biometric templates | `schema.prisma:279` |
| `BiometricAuditLog` | Biometric verification audit trail | `schema.prisma:291` |

## 4. MongoDB Collections (`backend/src/mongo/schemas/`)

| Schema File | Purpose |
|---|---|
| `ai-chat.schema.ts` | AI assistant conversation history |
| `ai-inference-log.schema.ts` | AI model inference telemetry |
| `analytics-snapshot.schema.ts` | Aggregated analytics snapshots |
| `audit-log.schema.ts` | Platform-wide security &amp; operational audit logs |
| `telemetry.schema.ts` | High-frequency device/biometric telemetry |

## 5. Migrations and Seed Data

- Schema generation &amp; push: `npx prisma generate` and `npx prisma db push` in `backend/`.
- Seed script: `backend/prisma/seed.ts` (run via `npm run seed` in `backend/`).
- CSV import utility: `backend/prisma/upload-csv-data.ts`.
