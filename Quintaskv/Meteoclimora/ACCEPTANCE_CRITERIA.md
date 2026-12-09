# Feature Acceptance Requirements — Meteoclimora

## 1. Server Startup & MongoDB Connection
- **Preconditions:** Valid `.env` (`MONGODB_URI`, `JWT_SECRET`) and running MongoDB.
- **Expected Behaviour:** `npm start` starts Express on `PORT` without connection errors.
- **Verification Status:** Configured.

## 2. User Authentication
- **Expected Behaviour:** Registration hashes password with `bcryptjs`; login sets a valid JWT cookie.
- **Negative Case:** Wrong password returns `401 Unauthorized`.
- **Verification Status:** Configured.

## 3. Saved Locations, Alerts & PDF Export
- **Expected Behaviour:** Authenticated users can save cities, set alert thresholds, and download a `pdfkit` PDF report.
- **Verification Status:** Configured.

---
*Cross-references: [PRD.md](PRD.md) · [TASK.md](TASK.md)*
