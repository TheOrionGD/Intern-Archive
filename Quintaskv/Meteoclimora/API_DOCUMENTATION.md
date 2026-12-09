# API Reference — Meteoclimora

## 1. API Overview
- **Base URL:** `http://localhost:3000` (or configured `PORT` in `.env`).
- **Authentication:** JWT stored in HTTP cookies (`cookie-parser`, `jsonwebtoken`), verified by `middleware/`.

## 2. Endpoint Categories (`routes/`)
- **Auth Routes:** User registration, login, and logout.
- **Weather Routes:** Current weather, 5-day forecast, AQI, and UV data.
- **Locations & Alerts Routes:** CRUD operations for saved cities and custom alert thresholds.
- **Export Routes:** Generates and streams PDF weather reports via `pdfkit`.

## 3. HTTP Status Codes
- `200 OK` / `201 Created`: Successful request.
- `400 Bad Request`: Invalid input.
- `401 Unauthorized`: Missing or invalid JWT cookie.
- `500 Internal Server Error`: Server or database error.

---
*Cross-references: [ARCHITECTURE.md](ARCHITECTURE.md) · [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md)*
