# Feature Acceptance Requirements — Fenceminuq

> **Related documentation:** [README.md](README.md) · [PRD.md](PRD.md) · [TASK.md](TASK.md) · [USER_FLOW.md](USER_FLOW.md)

---

## 1. Authentication &amp; Multi-Tenant RBAC

- **Preconditions:** PostgreSQL running with seeded users; backend running on port `3456`.
- **Expected Behaviour:** Valid credentials return a signed JWT; protected routes reject missing/invalid tokens with `401` and unauthorized roles with `403`.
- **Verification Status:** Unit tests present in `backend/src/auth/auth.service.spec.ts`.

## 2. Biometric Verification &amp; Anti-Spoofing

- **Preconditions:** `biometrics_service` running with OpenCV/ONNX dependencies.
- **Expected Behaviour:** Live facial/fingerprint payloads return verification status, anti-spoof score, and risk/trust evaluation; spoofed or mismatched inputs are rejected.
- **Verification Status:** Unit tests present in `backend/src/biometrics/biometrics.service.spec.ts`; live CV flow requires runtime verification.

## 3. Geofenced Attendance &amp; Real-Time Stream

- **Preconditions:** Authenticated Worker assigned to an active Site and Shift.
- **Expected Behaviour:** Check-in/out persists to `Attendance` in PostgreSQL and emits a Socket.IO event to `workforce-supervisor`.
- **Verification Status:** Unit tests present in `backend/src/attendance/attendance.service.spec.ts`.

## 4. Automated Reporting (PDF &amp; Excel)

- **Preconditions:** Authenticated Admin or Vendor Manager with attendance data.
- **Expected Behaviour:** `/api/v1/reports` generates valid PDF (`pdfkit`) or XLSX (`exceljs`) exports.
- **Verification Status:** Implemented in `backend/src/reports/reports.service.ts`; runtime export verification pending.
