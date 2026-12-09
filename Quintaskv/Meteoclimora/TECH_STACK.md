# Technology Stack Documentation — Meteoclimora

## 1. Programming Languages
- **JavaScript (ES Modules):** Node.js backend and browser frontend.

## 2. Frontend Frameworks and Libraries
- **Tailwind CSS:** Utility-first styling.
- **Three.js:** 3D WebGL landing visualization.
- **Google Material Symbols:** UI icons.

## 3. Backend Frameworks and Runtime
- **Node.js (`>=14.0.0`)** with **Express.js (`^4.19.2`)**.
- **PDFKit (`^0.15.0`):** Server-side PDF report generation.
- **dotenv (`^16.4.5`):** Environment variable loading.

## 4. Database Technologies
- **MongoDB** with **Mongoose (`^8.3.1`)**.

## 5. Authentication Technologies
- **jsonwebtoken (`^9.0.2`)**, **bcryptjs (`^2.4.3`)**, and **cookie-parser (`^1.4.6`)**.

## 6. AI/ML Libraries
- None.

## 7. External APIs and Integrations
- MongoDB database connection.

## 8. Build Tools and Package Managers
- **npm** and **nodemon (`^3.1.0`)** for development (`npm run dev`).

## 9. Infrastructure and Deployment Tools
- Node.js server (`npm start` -> `node server.js`).

## 10. Dependency Versions
All versions verified in `package.json`: `express ^4.19.2`, `mongoose ^8.3.1`, `jsonwebtoken ^9.0.2`, `bcryptjs ^2.4.3`, `cookie-parser ^1.4.6`, `dotenv ^16.4.5`, `pdfkit ^0.15.0`, `nodemon ^3.1.0`.

## 11. Purpose of Each Major Technology
- `server.js`: Express entry point.
- `models/`: Mongoose schemas.
- `routes/`: API endpoints.
- `middleware/`: JWT cookie verification.

## 12. Configured vs. Operationally Verified Integrations
- Express, Mongoose, JWT/bcryptjs, and PDFKit are configured in `package.json` and `server.js`.

---
*Cross-references: [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
