# User Journey Documentation — Fenceminuq

> **Related documentation:** [README.md](README.md) · [PRD.md](PRD.md) · [DESIGN.md](DESIGN.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)

---

## 1. User Roles and Permissions

- **Super Admin:** Platform-wide tenant, user, security, and audit management.
- **Site Admin:** Site configuration, geofence boundaries, kiosks, and shifts.
- **Workforce Supervisor:** Live attendance stream, manual attendance approval, task assignment, incident escalation.
- **Vendor Manager:** Worker registration, contract assignment, compliance &amp; billing reports.
- **Worker:** Biometric check-in/out, shift schedule, attendance history, document upload.

## 2. Authentication &amp; Check-In Flow

```mermaid
sequenceDiagram
    actor W as Worker
    participant FE as React PWA (:2345)
    participant BE as NestJS API (:3456)
    participant BIO as FastAPI Biometrics
    participant DB as PostgreSQL

    W->>FE: Open CheckInOutPage &amp; capture face
    FE->>BE: POST /api/v1/attendance (JWT + Biometric + GPS)
    BE->>BIO: Verify face, anti-spoof &amp; risk score
    BIO-->>BE: Verification result
    BE->>DB: Persist Attendance record
    BE-->>FE: 201 Created (Attendance confirmed)
```

## 3. Main Navigation Flow

1. User authenticates via `/api/v1/auth` and JWT is stored in `useAuthStore`.
2. `react-router-dom` routes the user to their role-specific module (`super-admin`, `site-admin`, `workforce-supervisor`, `vendor-manager`, or `worker`).
3. Supervisors receive live updates via `supervisor.socket.ts` (`socket.io-client`).
4. Logging out clears `useAuthStore` and terminates the session.
