# User Journey Documentation — Meteoclimora

## 1. User Roles and Permissions
- **Authenticated User:** Can search weather, save locations, configure custom alerts, and export PDF reports.

## 2. Main Navigation Flow
```mermaid
flowchart TD
    A["Open http://localhost:3000"] --> B["Register / Log In"]
    B --> C["Weather Dashboard"]
    C --> D["Search City &amp; View Forecast / AQI / UV"]
    D --> E["Save Location / Set Alert Thresholds"]
    E --> F["Export PDF Report"]
```

## 3. Feature-Specific User Journeys
- **Authentication:** User submits credentials -> server hashes/verifies with `bcryptjs` -> issues JWT cookie.
- **PDF Export:** User clicks Export -> backend streams `pdfkit` document.

## 4. Error and Exception Paths
- Unauthenticated requests to protected routes return `401 Unauthorized`.

---
*Cross-references: [DESIGN.md](DESIGN.md) · [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md)*
