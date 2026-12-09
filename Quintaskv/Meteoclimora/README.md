<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Meteoclimora</strong></h1>
      <p align="center">
        <em>Meteorological Insights &amp; Weather Operations Console</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="../LOGO.png" alt="Meteoclimora — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](../LICENSE)
  [![Status](https://img.shields.io/badge/Status-Implemented-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-Express.js%20%7C%20MongoDB%20%7C%20Tailwind%20CSS-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A full-stack weather intelligence console combining an Express.js + MongoDB backend with an interactive Tailwind CSS &amp; Three.js frontend.</strong>
</p>

---

## 1. Project Title and Tagline

### Meteoclimora

Meteoclimora is a full-stack meteorological insights and weather operations console built during the Prodigy InfoTech Web Development Internship. It provides real-time weather data, 5-day forecasts, Air Quality Index (AQI) and UV monitoring, saved locations, custom threshold alerts, and PDF report exports, backed by an Express.js REST API and MongoDB/Mongoose persistence.

**Tagline:** Real-time weather intelligence, custom alerts, and PDF reporting in one console.

| Project information | Details |
|---|---|
| Project name | Meteoclimora (`weatherscope-web`) |
| Project category | Full-Stack Web Application |
| Primary domain | Meteorology, Weather Intelligence &amp; Data Visualization |
| Development status | Implemented (Frontend + Express.js/MongoDB Backend) |
| Primary language | JavaScript (ES Modules) |
| Main framework | Express.js `^4.19.2`, Mongoose `^8.3.1`, Tailwind CSS |
| Repository | `p:\intern\Quintaskv\Meteoclimora` |
| License | MIT License |

### Project identity

Unlike static weather widgets, Meteoclimora pairs a responsive Tailwind CSS &amp; Three.js frontend with a dedicated Node.js/Express backend (`server.js`), JWT + `bcryptjs` authentication, MongoDB models (`models/`), and server-side PDF report generation (`pdfkit`).

The primary objective is to give users a centralized weather operations dashboard with persistent saved locations and custom alert thresholds.

The repository represents a **full-stack Node.js web application** (`server.js`, `routes/`, `models/`, `middleware/`, `public/`, `src/`).

### Project objectives

1. Deliver real-time weather, 5-day forecasts, AQI, and UV index data in a clean dashboard.
2. Authenticate users securely using JWT (`jsonwebtoken`), `cookie-parser`, and `bcryptjs`.
3. Persist saved locations and custom weather alerts in MongoDB via Mongoose.
4. Export formatted weather reports as downloadable PDFs using `pdfkit`.

---

## 2. Visual Showcase

### Primary application preview

> Note: No static screenshot files (`assets/documentation/screenshots/`) are committed in `Meteoclimora/`. Start the Express server (`npm start`) and open `http://localhost:3000` (or the configured `PORT`) to view the live interface.

### Additional visual references

| Preview | Description |
|---|---|
| `index.html` / `public/` | Interactive weather dashboard with dark/light mode and Three.js landing visuals |
| `server.js` &amp; `routes/` | Express.js REST API serving weather, auth, alerts, and PDF exports |

### Architecture preview

```mermaid
flowchart LR
    UI["Frontend (HTML5 / Tailwind CSS / Three.js)"] -->|REST API + Cookies/JWT| API["Express.js Server (server.js)"]
    API -->|Mongoose ^8.3.1| DB["MongoDB"]
    API -->|PDFKit ^0.15.0| PDF["PDF Report Export"]
```

*Figure 2: Full-stack architecture connecting the frontend, Express.js API, MongoDB, and PDFKit.*

### Visual asset information

- Main interface: Centralized weather operations console with dark/light mode, Material Symbols icons, and Three.js 3D landing visuals.
- Navigation: Dashboard views for current weather, 5-day forecast, AQI/UV, saved locations, and custom alerts.
- Primary workflow: Sign up / log in -> search or bookmark a city -> configure weather alerts -> export PDF report.
- Responsive behavior: Mobile-first Tailwind CSS layout.
- Design characteristics: Clean meteorological dashboard with dark/light theme switching.

---

## 3. About the Project

### Project overview

Meteoclimora was built to provide a complete weather intelligence platform rather than a simple forecast lookup. Users can create accounts, bookmark multiple cities, set threshold-based alerts (temperature, humidity, wind speed, AQI), and export PDF reports.

### Problem statement

Basic weather apps lack:
- Persistent user-defined alert thresholds across devices.
- Downloadable PDF weather summaries for operational or academic reporting.

### Proposed solution

Meteoclimora implements:
- **Express.js Backend (`server.js`):** Handles authentication, saved locations, alerts, and PDF generation.
- **MongoDB (`models/`):** Stores user accounts, saved cities, and alert rules.
- **Interactive Frontend (`public/`, `src/`, `js/`):** Renders forecasts, AQI/UV metrics, and 3D Three.js visuals.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Everyday Users | Check forecasts &amp; air quality | Real-time weather, 5-day forecast, AQI/UV |
| Operations / Planners | Track multiple sites &amp; export reports | Saved locations, custom alerts, PDF export |

### Project scope

**Included in the current implementation**

- Express.js `^4.19.2` server (`server.js`) with `routes/`, `models/`, `middleware/`, `utils/`.
- JWT + `bcryptjs` authentication and `cookie-parser`.
- MongoDB/Mongoose `^8.3.1` data models and `dump-db.js` utility.
- PDF generation via `pdfkit ^0.15.0`.

**Partially implemented**

- Automated test suite (none configured in `package.json`).

**Outside the current implementation**

- Native mobile apps.

### Current implementation status

The Express.js backend, Mongoose models, and frontend interface are implemented. Running all features requires a MongoDB connection and `.env` configuration.

---

## 4. Why This Project Matters

### Practical problem

Monitoring weather across multiple locations with custom safety thresholds and shareable reports requires persistent storage and server-side processing.

### Existing challenges

1. **Secure Auth:** Protecting user accounts and saved locations.
2. **Data Persistence:** Storing per-user alert thresholds and bookmarks.
3. **Report Generation:** Producing clean, offline-readable PDF weather summaries.

### Project approach

Uses Node.js (ES Modules), Express.js, Mongoose, `bcryptjs` + JWT, and `pdfkit` to deliver a cohesive full-stack solution.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Security | Hashed passwords &amp; JWT cookies | `bcryptjs`, `jsonwebtoken`, `cookie-parser` |
| Persistence | Saved locations &amp; alerts | `models/`, `mongoose` |
| Reporting | One-click PDF weather reports | `pdfkit` |

### Limitations and practical considerations

- Requires Node.js `>=14.0.0` and a running MongoDB instance.

---

## 5. Key Features

### Feature 01 — Real-Time Weather, 5-Day Forecast &amp; AQI/UV

**Purpose:** Provide comprehensive meteorological visibility.

**Description:** Displays current conditions, 5-day forecasts, Air Quality Index (AQI), and UV index.

**How it works:**

1. User searches or selects a saved city.
2. Frontend requests weather data and renders cards.
3. Metrics update dynamically in the dashboard.

**Technical implementation:** `index.html`, `js/`, `src/`, `routes/`.

**User benefit:** All key weather and air quality metrics in one view.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — User Authentication &amp; Saved Locations

**Purpose:** Personalize the weather console per user.

**Description:** Users register/log in with `bcryptjs`-hashed passwords and JWT cookies, then bookmark cities in MongoDB.

**How it works:**

1. User submits login/signup form.
2. Backend verifies credentials and issues a JWT cookie.
3. Saved locations are stored and retrieved via Mongoose.

**Technical implementation:** `middleware/`, `models/`, `routes/`, `jsonwebtoken`, `bcryptjs`.

**User benefit:** Persistent personal weather dashboard.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 03 — Custom Weather Alerts &amp; PDF Export

**Purpose:** Notify users of threshold breaches and generate shareable reports.

**Description:** Supports custom alerts for temperature, humidity, wind speed, and AQI, plus PDF report generation via `pdfkit`.

**How it works:**

1. User defines alert thresholds in the UI.
2. Rules are saved in MongoDB.
3. Clicking Export triggers `pdfkit` on the backend to stream a PDF.

**Technical implementation:** `routes/`, `utils/`, `pdfkit`.

**User benefit:** Proactive weather monitoring and instant reporting.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Express.js API | `server.js`, `routes/` | Implemented | `package.json` (`express ^4.19.2`) |
| Auth &amp; Security | `middleware/`, `models/` | Implemented | `jsonwebtoken`, `bcryptjs`, `cookie-parser` |
| PDF Export | `routes/`, `utils/` | Implemented | `pdfkit ^0.15.0` |
| Frontend UI | `index.html`, `public/`, `src/` | Implemented | Tailwind CSS &amp; Three.js |

### Supporting capabilities

- Dark/Light mode toggle.
- `dump-db.js` database inspection utility.

---

## 6. How It Works

### System execution overview

`server.js` loads environment variables via `dotenv`, connects to MongoDB via `mongoose`, registers middleware (`cookie-parser`, auth middleware), mounts API routes (`routes/`), and serves the frontend static files.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Start node server.js"] --> B["Load .env &amp; Connect MongoDB"]
    B --> C["Serve Frontend &amp; Mount Express Routes"]
    C --> D["User Logs In (JWT + Cookie)"]
    D --> E["Query Weather / Save Locations / Set Alerts"]
    E --> F["Optional PDF Export via PDFKit"]
```

### Request processing

1. **Input:** HTTP requests from the browser UI.
2. **Validation:** Auth middleware (`middleware/`) verifies JWT cookies.
3. **Processing:** Express routes (`routes/`) execute business logic.
4. **Persistence:** Mongoose (`models/`) reads/writes MongoDB.
5. **Response:** JSON data or streamed PDF (`pdfkit`).
6. **Error handling:** Express error responses.

### Component interaction

Frontend (`index.html`, `js/`, `public/`) communicates with `server.js` over HTTP; `server.js` communicates with MongoDB via Mongoose.

### Data lifecycle

User accounts, saved cities, and alert thresholds are stored in MongoDB and queried on login/dashboard load.

### Failure handling

Missing `.env` or unreachable MongoDB logs connection errors on startup.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | JavaScript (ES Modules) | Node.js `>=14.0.0` | Backend &amp; Frontend logic |
| Frontend | HTML5, Tailwind CSS, Three.js | — | Responsive UI &amp; 3D visuals |
| Backend | Express.js | `^4.19.2` | REST API &amp; static serving |
| Database | MongoDB (Mongoose) | `^8.3.1` | User, location &amp; alert storage |
| Authentication | JWT + bcryptjs + cookie-parser | `^9.0.2` / `^2.4.3` / `^1.4.6` | Auth &amp; password hashing |
| API | REST | — | Client-server communication |
| Testing | None | — | Manual testing |
| Deployment | Node.js (`npm start`) | — | Server execution |

### Programming languages

- **JavaScript (ES Modules):** Powers both the Node.js/Express backend and client-side UI.

### Frontend technologies

HTML5, Tailwind CSS, Vanilla ES6+ JavaScript, Three.js, and Google Material Symbols.

### Backend technologies

Express.js `^4.19.2`, `dotenv ^16.4.5`, `cookie-parser ^1.4.6`, `pdfkit ^0.15.0`.

### Database and storage

MongoDB with Mongoose `^8.3.1`.

### External integrations

| Integration | Purpose | Connection method | Status |
|---|---|---|---|
| MongoDB | Primary database | `mongoose.connect()` | Implemented |

### Development and build tools

- `npm`, `nodemon ^3.1.0` (`npm run dev`).

---

## 8. Application Preview

### Interface overview

Centralized weather operations console with a 3D Three.js landing experience, forecast cards, AQI/UV indicators, saved locations list, and alert settings.

### Weather Dashboard

**Purpose:** View real-time weather, forecasts, and manage alerts.

**Main elements:**
- Search bar &amp; saved locations
- Current weather, 5-day forecast, AQI &amp; UV cards
- Alert configuration &amp; PDF export button

**User interaction:** Search cities, toggle dark/light mode, save locations, and export PDFs.

### Responsive behavior

Mobile-first Tailwind CSS layout adapting across desktop, tablet, and mobile.

### Non-visual project preview

Run `npm start` in `p:\intern\Quintaskv\Meteoclimora` and open `http://localhost:3000`.

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Node.js | `>=14.0.0` | Run Express.js server |
| npm | `6+` | Install dependencies |
| MongoDB | `5+` | Database storage |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Quintaskv.git
cd Quintaskv/Meteoclimora
```

### Install dependencies

```bash
npm install
```

### Environment configuration

Create a `.env` file in `Meteoclimora/` with your MongoDB URI and JWT secret:

```env
PORT=3000
MONGODB_URI=mongodb://localhost:27017/meteoclimora
JWT_SECRET=your_jwt_secret_here
```

| Variable | Required | Purpose |
|---|---|---|
| `PORT` | No | Server port (default `3000`) |
| `MONGODB_URI` | Yes | MongoDB connection string |
| `JWT_SECRET` | Yes | Secret key for signing JWTs |

Never commit real credentials or secrets.

### Database setup

Ensure MongoDB is running locally or provide a valid `MONGODB_URI` in `.env`.

### Start the development environment

```bash
npm run dev
```

Or production mode:

```bash
npm start
```

### Build the application

No separate build step required.

### Run tests

No automated test suite is configured in `package.json`.

### Verify installation

Confirm `server.js` starts without MongoDB errors and open `http://localhost:3000`.

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| MongoDB connection error | MongoDB not running or invalid `MONGODB_URI` | Start MongoDB and check `.env` |
| Port in use | Another process on port `3000` | Change `PORT` in `.env` |

---

## 10. How to Use

### Initial access

Start the server (`npm start`) and open `http://localhost:3000`.

### Authentication workflow

Sign up or log in to receive a JWT session cookie for saving locations and alerts.

### Main application workflow

1. Log in or sign up.
2. Search for a city to view current weather, 5-day forecast, AQI, and UV index.
3. Bookmark the city to Saved Locations.
4. Set custom alert thresholds.
5. Export a PDF weather report.

### Saved Locations &amp; Alerts

**Purpose:** Monitor multiple cities and receive threshold alerts.

**Instructions:**
1. Search for a city.
2. Click Save Location.
3. Open Alerts and set temperature/humidity/wind/AQI limits.

**Expected output:** Saved cities and alerts persist in MongoDB.

**Error handling:** Unauthenticated requests return `401` from auth middleware.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Authenticated User | Save locations, set alerts, export PDFs | Scoped to own account |

### Common usage scenarios

**Scenario 1 — Exporting a Weather Report**

Select a city and click Export PDF to download a `pdfkit`-generated report.

### Ending a session

Log out to clear the session cookie, or stop the server with `Ctrl+C`.

---

## 11. Project Highlights

### Engineering highlights

- **Full-Stack ES Modules:** Clean Express.js + Mongoose backend.
- **Server-Side PDFs:** Built-in `pdfkit` report generation.
- **JWT + Cookie Auth:** Secure session handling with `bcryptjs`.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| Express + Mongoose | Rapid REST API &amp; schema modeling | Requires MongoDB |
| `pdfkit` | Generate reports without headless browsers | Lightweight server-side PDFs |

### Distinctive capabilities

Combines 3D Three.js visuals with practical meteorological tracking and PDF exports.

### Engineering challenges

Coordinating JWT cookie authentication across static frontend pages and Express API routes.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| Express Backend | Implemented | `server.js`, `routes/`, `models/` |
| Frontend UI | Implemented | `index.html`, `public/`, `src/` |
| Automated Tests | Not Implemented | — |

---

## 12. Technical Overview

### Project structure

```text
Meteoclimora/
├── middleware/      # Auth &amp; request middleware
├── models/          # Mongoose schemas
├── routes/          # Express API routes
├── utils/           # Helper utilities
├── public/          # Static public assets
├── src/             # Frontend source
├── js/              # Client-side JS
├── index.html       # Entry HTML
├── server.js        # Express server entry point
├── dump-db.js       # DB inspection script
├── package.json     # Dependencies &amp; scripts
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `server.js` | App initialization &amp; routing | Root |
| `models/` | MongoDB schemas | `models/` |
| `routes/` | REST endpoints | `routes/` |
| `middleware/` | JWT verification | `middleware/` |

### Internal architecture

Standard Express MVC-style separation (`routes/` -> `models/` + `utils/`).

### Data flow

Browser -> Express `routes/` -> `middleware/` -> Mongoose `models/` -> MongoDB -> JSON/PDF response.

### API interaction

RESTful HTTP endpoints served by `server.js`.

### Database interaction

Mongoose ODM (`^8.3.1`) connected to MongoDB.

### State and processing

Stateless JWT cookies on the server; client-side UI state in `js/`.

### Configuration management

Managed via `dotenv` (`.env`).

### Important implementation constraints

- Requires MongoDB and `.env` configuration.

---

## 13. Security and Reliability

### Authentication

JWT (`jsonwebtoken`) stored in HTTP cookies (`cookie-parser`) with `bcryptjs` password hashing.

### Authorization

Protected routes guarded by `middleware/`.

### Input validation

Route-level checks in `routes/`.

### Secret management

Loaded via `dotenv` from `.env` (excluded via `.gitignore`).

### Data protection

Passwords hashed with `bcryptjs` before saving to MongoDB.

### Error handling

Express error responses.

### Dependency security

Standard npm dependencies in `package.json`.

### Reliability considerations

Graceful startup logging for server and database connections.

### Known limitations

- No automated test suite.

---

## 14. Testing and Deployment

### Testing strategy

Manual testing of API endpoints and UI flows.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| API &amp; UI | Manual testing | Auth, weather, PDF export | Verified |

### Execute tests

No automated test command configured.

### Build verification

No build step required (`npm start`).

### CI/CD

None configured.

### Deployment architecture

Node.js server (`node server.js`) + MongoDB instance.

### Deployment procedure

1. Set `.env` variables (`MONGODB_URI`, `JWT_SECRET`, `PORT`).
2. Run `npm install --production`.
3. Run `npm start`.

### Operational verification

Verify server logs and open `http://localhost:3000`.

### Deployment limitations

Requires external MongoDB hosting in production.

---

## 15. Future Improvements

### Planned technical improvements

1. **Automated Testing:** Add Jest/Supertest for Express routes.
2. **Dockerization:** Add `Dockerfile` and `docker-compose.yml` for Node + MongoDB.

### Architecture improvements

Add centralized error-handling middleware and request validation schemas.

### Feature improvements

Add severe weather push notifications.

### Testing improvements

Add unit and integration tests.

### Security improvements

Add `helmet` and rate limiting (`express-rate-limit`).

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| Node.js &amp; Express | REST API &amp; static serving | `server.js`, `routes/` |
| MongoDB &amp; Mongoose | Data modeling &amp; persistence | `models/` |
| Auth &amp; Security | JWT + `bcryptjs` + cookies | `middleware/` |
| PDF Generation | Server-side reports | `pdfkit` |

### Engineering skills

- Full-stack JavaScript architecture with ES Modules.

### Problem-solving

Integrated 3D frontend visuals with persistent backend user data and PDF exports.

### Practical development experience

Completed as part of the Prodigy InfoTech Web Development Internship (August – September 2024).

---

## 17. Author Profile

### Project author

**Godfrey T R (TheOrionGD)**

Designed and built Meteoclimora during the Prodigy InfoTech Web Development Internship.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

Full-stack implementation of `server.js`, `routes/`, `models/`, `middleware/`, and frontend UI.

### Repository contributors

- **TheOrionGD** — Creator and maintainer.

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See the [LICENSE](../LICENSE) file for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| Express.js | Web framework | MIT |
| Mongoose | MongoDB ODM | MIT |
| PDFKit | PDF generation | MIT |

### Assets and references

- `../LOGO.png` — Portfolio banner.

### Final note

Meteoclimora is a full-stack weather operations console demonstrating Express.js, MongoDB, JWT authentication, and PDFKit reporting.

---

<p align="center">
  <sub>Powered by Express.js, MongoDB &amp; Tailwind CSS · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Meteoclimora</sub>
</p>
