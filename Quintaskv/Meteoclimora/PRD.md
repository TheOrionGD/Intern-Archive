# Product Requirements Document (PRD) — Meteoclimora

## 1. Product Overview and Vision
**Meteoclimora** (`weatherscope-web`) is a full-stack meteorological insights and weather operations console built during the Prodigy InfoTech Web Development Internship. It combines an Express.js + MongoDB backend with an interactive Tailwind CSS & Three.js frontend.

## 2. Problem Statement and Objectives
- **Problem:** Basic weather widgets lack persistent saved locations, custom threshold alerts, and downloadable PDF weather reports.
- **Objectives:**
  1. Display real-time weather, 5-day forecasts, Air Quality Index (AQI), and UV index.
  2. Authenticate users with JWT (`jsonwebtoken`), `cookie-parser`, and `bcryptjs`.
  3. Store saved locations and custom alerts in MongoDB via Mongoose (`^8.3.1`).
  4. Generate downloadable PDF weather reports using `pdfkit` (`^0.15.0`).

## 3. Target Users and Personas
- **Everyday Users:** Check forecasts, AQI, and UV levels.
- **Planners / Operations:** Track multiple saved cities, configure threshold alerts, and export PDFs.

## 4. Functional Requirements
- **FR-01:** User registration and login with `bcryptjs` password hashing and JWT cookies.
- **FR-02:** Real-time weather, 5-day forecast, AQI, and UV monitoring.
- **FR-03:** Saved locations and custom threshold alerts (temperature, humidity, wind speed, AQI).
- **FR-04:** PDF weather report export via `pdfkit`.

## 5. Non-Functional Requirements
- **Responsiveness:** Mobile-first Tailwind CSS layout with dark/light mode.
- **Security:** Hashed passwords (`bcryptjs`) and HTTP cookie JWTs (`jsonwebtoken`).

## 6. User Stories and Use Cases
- *As a user*, I want to save my favorite cities, set a high-temperature alert, and export a PDF summary.

## 7. Product Scope and Limitations
- **In Scope:** Express.js server (`server.js`), MongoDB models (`models/`), REST routes (`routes/`), auth middleware (`middleware/`), and frontend (`index.html`, `public/`, `src/`, `js/`).
- **Out of Scope:** Native mobile apps, automated test suite.

## 8. Dependencies and Constraints
- Requires Node.js `>=14.0.0`, MongoDB, and `.env` configuration (`MONGODB_URI`, `JWT_SECRET`).

## 9. Success Criteria
- Server starts cleanly (`npm start`), connects to MongoDB, authenticates users, and exports PDFs.

## 10. Current Implementation Status vs. Planned
- **Implemented:** Express.js backend, Mongoose models, JWT auth, PDFKit export, Tailwind/Three.js frontend.
- **Planned:** Automated Jest/Supertest suite, Dockerization.

---
*Cross-references: [README.md](README.md) · [DESIGN.md](DESIGN.md) · [TECH_STACK.md](TECH_STACK.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
