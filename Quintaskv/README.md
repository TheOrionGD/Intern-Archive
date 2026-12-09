<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Quintaskv</strong></h1>
      <p align="center">
        <em>A portfolio of five web applications built during the Prodigy InfoTech Web Development Internship</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="LOGO.png" alt="Quintaskv — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](LICENSE)
  [![Status](https://img.shields.io/badge/Status-Implemented-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-HTML5%20%7C%20CSS3%20%7C%20JavaScript-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A client-side internship project suite with a Node.js weather application.</strong>
</p>

---

## Documentation

| Document | Purpose |
|---|---|
| [PRD.md](PRD.md) | Product scope and requirements |
| [DESIGN.md](DESIGN.md) | UI/UX and silver/gold visual identity |
| [TECH_STACK.md](TECH_STACK.md) | Verified technologies and dependencies |
| [TASK.md](TASK.md) | Implementation progress and remaining work |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Internal structure and data flow |
| [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md) | Verified Mongoose entities |
| [API_DOCUMENTATION.md](API_DOCUMENTATION.md) | Meteoclimora HTTP endpoints |
| [USER_FLOW.md](USER_FLOW.md) | User journeys and route behavior |
| [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) | Testable feature expectations |
| [.env.example](.env.example) | Verified environment variables |
| [CHANGELOG.md](CHANGELOG.md) | Git-derived change history |
| [CONTRIBUTING.md](CONTRIBUTING.md) | Development and contribution workflow |
| [SECURITY.md](SECURITY.md) | Security controls and reporting |

---

## 1. Project Title and Tagline

### Quintaskv

Quintaskv is a unified internship portfolio repository containing five distinct web development projects created for the **Prodigy InfoTech Web Development Internship**. It combines a coding challenge playground, timing utilities, a local multiplayer arcade, a personal portfolio, and a full weather operations console. The repository demonstrates practical frontend engineering and a backend integration developed during an intensive internship.

**Tagline:** Five practical web applications, built in one internship portfolio.

| Project information | Details |
|---|---|
| Project name | Quintaskv |
| Project category | Web Development Internship Portfolio |
| Primary domain | Frontend applications and Node.js backend development |
| Development status | Implemented; Meteoclimora includes a verified frontend/backend split |
| Primary language | JavaScript |
| Main framework | 5 projects total: 4 utilize DHTML, and the last one utilizes JavaScript (with Express.js for Meteoclimora) |
| Repository | https://github.com/TheOrionGD/Quintaskv |
| License | MIT |
| Intern role | Web Development Intern |
| Company | Prodigy InfoTech |
| Duration | August – September 2024 |

### In Plain English (Non-Technical Summary)

**Quintaskv** is a collection of five everyday web apps built during a web development internship: a coding practice page, a stopwatch/timer, a two-player game, a personal portfolio site, and a live weather dashboard. Four of them run directly in your web browser, and the weather app connects to a small helper service to fetch live forecasts.

### Project identity

Quintaskv is not a monolithic application. It is a collection of independent projects with a common internship context and a consistent goal of demonstrating usable browser-based software.

The primary objectives are to create:

1. Interactive browser applications using HTML5, CSS3, and JavaScript.
2. Practical state management with browser storage and, where required, MongoDB.
3. Responsive, accessible interfaces with distinct design systems.
4. Backend and API capabilities for authentication, weather data, alerts, locations, and exports.

### Project objectives

1. Demonstrate proficiency in vanilla frontend development.
2. Apply browser APIs for timers, audio, canvas, and local persistence.
3. Build reusable UI workflows for coding, gaming, timing, and weather operations.
4. Integrate Node.js, Express, MongoDB, and external APIs in Meteoclimora.

---

## 2. Visual Showcase

### Primary application preview

![Primary application preview](LOGO.png)

*Figure 1: Quintaskv repository logo; dedicated application screenshots are not currently stored in the repository.*

### Additional visual references

| Preview | Description |
|---|---|
| ![Algorivexara logo](Algorivexara/logo.png) | Branding asset for the coding playground. |
| ![Tickorhythra logo](Tickorhythra/logo.png) | Branding asset for the timer and Pomodoro utility. |
| ![Portfolio logo](Narrativisora/logo.png) | Personal portrait asset used by the legacy portfolio. |
| Meteoclimora entry page | Live HTML application entry point: `Meteoclimora/public/index.html`; no screenshot asset is included. |

### Architecture preview

No separate architecture diagram asset is currently maintained in the repository.

*Figure 2: The architecture is documented textually in Section 6 and Section 12.*

### Visual asset information

- Main interface: no root application catalog interface is present in the current repository snapshot.
- Navigation: each subproject contains its own entry page and internal navigation.
- Primary workflow: open a static project directly or start Meteoclimora through Node.js.
- Responsive behavior: arcade, timer, portfolio, and Meteoclimora applications include viewport-specific CSS or JavaScript layout handling.
- Design characteristics: glassmorphism, neon arcade styling, portfolio presentation, and weather operations dashboards.

> This repository currently contains branding assets and application entry files, but no dedicated screenshot or diagram directory.

---

## 3. About the Project

### Project overview

Quintaskv represents a collection of web application assignments completed in an intensive Web Development Internship at Prodigy InfoTech. The repository includes a mix of zero-dependency browser tools, a multi-page arcade experience, and a Node.js/MongoDB weather console.

### Problem statement

Internship work needed a practical way to demonstrate several development competencies rather than a single isolated exercise. Separate implementations were required for coding practice, time management, local multiplayer play, personal presentation, and weather data operations.

### Proposed solution

The repository organizes each assignment as an independent project:

- Algorivexara provides challenge prompts, coding templates, a mock terminal, XP, streak, forum, and leaderboard-style views.
- Tickorhythra provides stopwatch, countdown, and Pomodoro workflows entirely in the browser.
- Arcadynovexa provides six games that share reusable setup and audio/particle utilities.
- Narrativisora provides a personal resume and project presentation.
- Meteoclimora provides an Express/MongoDB backend and an SPA-style public frontend.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Internship evaluators | Evidence of implemented web skills | Five working project implementations |
| Learners | Examples of vanilla JavaScript patterns | Challenge, timer, arcade, and portfolio source |
| Local weather users | Authentication, locations, forecasts, and alerts | Meteoclimora |
| Recruiters | Reviewable project and author information | Portfolio and this repository |

### Project scope

**Included in the current implementation**

- Five independent web project directories.
- Local storage-based state in the four browser-focused projects.
- Express routes and Mongoose models for Meteoclimora.
- Authentication, saved locations, alerts, weather snapshots, and PDF export routes.
- MIT licensing and project-level documentation.

**Partially implemented**

- Meteoclimora's public API module uses browser `localStorage` for some workflows, while separate server routes are available in the backend.
- The legacy portfolio references a few placeholder project links.

**Outside the current implementation**

- A verified root catalog page in the current repository snapshot.
- Automated test suites.
- CI/CD workflows and deployment configuration files.

### Current implementation status

The static projects are source-complete browser applications. Meteoclimora is more complex: the public frontend includes local mock/API behavior and a server implementation includes MongoDB-backed routes, but a live MongoDB instance and weather API key are required for the complete server flow. There is no automated verification suite in the repository.

---

## 4. Why This Project Matters

### Practical problem

The projects address common, understandable web engineering needs: practicing algorithms, tracking focused time, playing browser games locally, presenting a developer profile, and understanding weather conditions.

### Existing challenges

1. **Learning breadth:** Building only one page does not demonstrate state, events, storage, backend integration, or responsive behavior across several application types.
2. **Browser reliability:** Timers and media feedback require handling tab throttling and browser autoplay restrictions.
3. **State distribution:** Coding progress, timer settings, arcade setup, and weather settings require appropriate persistence strategies.
4. **Backend integration:** Weather applications require authentication, external data providers, database storage, and error handling.

### Project approach

The repository separates projects so each can use the smallest appropriate architecture. Static projects use native browser capabilities and avoid framework dependencies. Meteoclimora uses Express and Mongoose for server-side data and protected routes.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Frontend practice | Reusable DOM and state patterns | ES6 modules, event handlers, responsive CSS |
| Productivity | Precise timekeeping and focus modes | Stopwatch, timer, and Pomodoro logic |
| Interactivity | Browser-only game experiences | Arcade setup, scoring, canvas particles, Web Audio |
| Backend knowledge | Protected API and persistence | JWT middleware, Mongoose models, Express routes |

### Limitations and practical considerations

Meteoclimora requires network access and third-party services, the public API behavior may differ from the server implementation, and static browser projects are not server-backed. There is no current automated test suite or operational deployment manifest.

---

## 5. Key Features

### Feature 01 — Coding Challenge Workspace

**Purpose:** Provide a browser-based coding practice environment.

**Description:** Algorivexara includes algorithm prompts, JavaScript/Python/C++ templates, example test cases, XP progression, streak tracking, saved drafts, a mock terminal, leaderboard-style data, and forum posts.

**How it works:**

1. The application loads challenge data and persisted state.
2. The user selects a challenge and programming language.
3. Code edits are retained in the active session and progress can be saved locally.

**Technical implementation:** HTML5, CSS3, vanilla JavaScript, and `localStorage`.

**User benefit:** Offers a complete self-contained practice interface without a code execution backend.

**Implementation status:** Implemented and verified through source inspection.

### Feature 02 — Precision Timer Suite

**Purpose:** Measure elapsed time and manage countdowns and focus sessions.

**Description:** Tickorhythra supports centisecond stopwatch updates, lap tracking, countdown presets, Pomodoro work/break modes, keyboard shortcuts, settings, and CSV lap export.

**How it works:**

1. Start, pause, reset, or lap through controls or keyboard shortcuts.
2. The interface calculates elapsed time with browser timing APIs.
3. Settings and mute state persist in `localStorage`.

**Technical implementation:** Vanilla JavaScript, CSS, SVG progress elements, and Web Audio API.

**User benefit:** Provides immediate local timekeeping without network requests or server state.

**Implementation status:** Implemented and verified through source inspection.

### Feature 03 — Arcadynovexa

**Purpose:** Provide local multiplayer strategy and reflex games.

**Description:** The arcade contains Tic-Tac-Toe, Dots & Boxes, Dice Race, Maze Memory, Reflex Arena, and Cyber Type Battle.

**How it works:**

1. Players select a game and configure it through shared setup screens.
2. Each game uses a dedicated JavaScript module and HTML page.
3. Shared session state, sound synthesis, and canvas effects support gameplay.

**Technical implementation:** ES6 JavaScript, session storage, CSS, Canvas 2D, and Web Audio API.

**User benefit:** Supports short, interactive local-multiplayer sessions.

**Implementation status:** Implemented and verified through source inspection.

### Feature 04 — Meteoclimora

**Purpose:** Provide weather data, account management, and meteorological visualizations.

**Description:** Meteoclimora includes authentication, saved locations, weather and forecast views, air quality, alerts, precipitation, UV, wind, cyclone, and export functionality.

**How it works:**

1. A user registers or logs in.
2. Express routes verify JWT credentials and process requests.
3. MongoDB stores users and domain data; external providers supply location and weather information.

**Technical implementation:** Express.js, Mongoose, JWT, bcryptjs, PDFKit, vanilla JavaScript, and Tailwind CSS CDN.

**User benefit:** Provides a centralized weather operations interface.

**Implementation status:** Implemented, with live external-service verification not performed.

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Challenge selection and editor | Algorivexara | Implemented | Challenge database and DOM logic in `script.js` |
| Local XP, streak, and draft state | Algorivexara | Implemented | `localStorage` state and save functions |
| Stopwatch, timer, and Pomodoro | Tickorhythra | Implemented | Dedicated UI and timing logic in `main.js` |
| Local game hub and six arenas | Arcadynovexa | Implemented | Six client pages and modular scripts |
| Portfolio biography and projects | Narrativisora | Implemented | Static HTML and CSS |
| Weather authentication and API routes | Meteoclimora | Implemented | Express routes and JWT middleware |
| MongoDB persistence | Meteoclimora | Implemented | Mongoose models and route handlers |

### Supporting capabilities

- Responsive CSS layouts and mobile-specific components.
- Browser storage through `localStorage` and `sessionStorage`.
- Web Audio API feedback and synthesized alerts.
- Canvas-based particle effects for arcade wins.
- PDF generation through PDFKit and jsPDF.

---

## 6. How It Works

### System execution overview

The static projects initialize in the browser by loading their HTML entry file, attaching DOM event listeners, reading browser storage, and updating the interface in response to user actions.

Meteoclimora starts an Express server, serves the `public` directory, registers API routes, and starts a MongoDB connection after the HTTP listener begins. Protected routes verify a JWT cookie or bearer token before accessing user-specific resources.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Open a project in a browser"] --> B["Load HTML and CSS"]
    B --> C["Initialize JavaScript modules"]
    C --> D["Read browser storage or server session"]
    D --> E["Render the current view"]
    E --> F["Accept user input"]
    F --> G["Validate and process locally or through the API"]
    G --> H["Persist or fetch data"]
    H --> I["Update the interface"]
```

*This lifecycle represents the verified browser and backend execution patterns.*

### Request processing

1. **Input:** Browser events, form values, query parameters, cookies, or bearer tokens.
2. **Validation:** Route-level required-field checks and Mongoose model constraints.
3. **Processing:** JavaScript modules or Express route handlers execute application logic.
4. **Persistence:** `localStorage`, `sessionStorage`, or MongoDB.
5. **Response:** DOM updates or JSON API responses.
6. **Error handling:** Console warnings, UI toasts, HTTP status codes, and JSON error objects.

### Component interaction

The static applications do not share application state with Meteoclimora. Meteoclimora's public JavaScript communicates with local browser state or the Express routes depending on the module in use. The backend communicates with MongoDB and external Nominatim/OpenWeather APIs.

### Data lifecycle

Static project data enters through user interactions and is serialized to browser storage. Meteoclimora accepts registration, profile, location, alert, snapshot, and settings data, validates it in route/model code, stores it in MongoDB, and retrieves it for protected responses.

### Failure handling

The code surfaces missing fields as HTTP 400 responses, authentication failures as 401 responses, and server/model failures as HTTP 500 responses. Browser modules catch malformed storage values and audio or network failures where explicit fallbacks are implemented.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | JavaScript | ES6+ | Browser logic and Node.js runtime |
| Frontend | HTML5 and CSS3 | Current browser standards | Structure and presentation |
| Frontend framework | None in static projects | N/A | Direct browser implementation |
| Backend | Express.js | 4.19.2 | Meteoclimora API and static serving |
| Database | MongoDB with Mongoose | Mongoose 8.3.1 | Meteoclimora persistence |
| Authentication | JWT and bcryptjs | 9.0.2 / 2.4.3 | Session and password protection |
| API | REST-style Express routes | N/A | Weather, auth, alerts, locations, export |
| Testing | No configured framework | N/A | No automated suite is present |
| Deployment | GitHub Pages-compatible static files | N/A | Static project hosting; no root catalog in current snapshot |

### Programming languages

JavaScript is used for browser modules and server code. HTML defines application structures, and CSS provides responsive layouts and visual systems. JSON is used for package and configuration data.

### Frontend technologies

The static projects use native DOM APIs and ES6 modules. Meteoclimora also uses Tailwind CSS through the CDN, Google Fonts, Material Symbols, local jsPDF, and custom desktop/mobile templates.

### Backend technologies

Meteoclimora uses Node.js ES modules, Express middleware, cookie parsing, JWT authorization, Mongoose models, PDFKit, and a custom logger.

### Database and storage

MongoDB persists Meteoclimora users, locations, alerts, and weather snapshots. Browser projects persist settings and application state with `localStorage` or `sessionStorage`.

### External integrations

| Integration | Purpose | Connection method | Status |
|---|---|---|---|
| OpenWeather API | Current weather, forecast, and AQI | HTTP from Express route | Requires `WEATHER_API_KEY` |
| OpenStreetMap Nominatim | Location search and geocoding | HTTP from Express route | Implemented |
| Google Fonts | Typography | CDN stylesheet | Optional network dependency |
| Tailwind CSS CDN | Meteoclimora utility styles | CDN script | Optional network dependency |

### Development and build tools

Meteoclimora provides npm scripts for `node server.js` and Nodemon development. The static projects have no package manifest or build step. No linter, formatter, bundler, or test runner is configured.

---

## 8. Application Preview

### Interface overview

The five project interfaces use different visual languages:

- Algorivexara presents IDE-inspired challenge panels.
- Tickorhythra uses premium glassmorphism and tabbed timing controls.
- Arcadynovexa uses cyberpunk panels and neon game cards.
- Narrativisora uses a red-and-silver personal presentation.
- Meteoclimora uses responsive desktop and mobile weather dashboards.

### Algorivexara

![Interface preview](Algorivexara/logo.png)

**Purpose:** Coding challenge practice and progress presentation.

**Main elements:**
- Challenge and language selectors
- Code editor and mock terminal
- XP, streak, leaderboard, and forum views

**User interaction:** Select a challenge, choose a language, edit code, run mock tests, and persist state locally.

### Tickorhythra

![Interface preview](Tickorhythra/logo.png)

**Purpose:** Stopwatch, countdown, and Pomodoro management.

**Main elements:**
- Stopwatch display and laps
- Timer setup and SVG progress
- Pomodoro work/break controls

**User interaction:** Use buttons or keyboard shortcuts, adjust settings, and export laps.

### Arcadynovexa

**Purpose:** Local-multiplayer and reaction game hub.

**Main elements:**
- Six game selection cards
- Player setup controls
- Per-game status and score interfaces

**User interaction:** Configure games, select players, and play across dedicated HTML pages.

### Meteoclimora

**Purpose:** Meteorological data and account operations.

**Main elements:**
- Splash and landing screens
- Authentication views
- Dashboard, forecast, alerts, locations, and settings

**User interaction:** Sign in, search locations, save places, configure alerts, and export reports.

### Responsive behavior

The arcade uses shared responsive CSS and dedicated setup/game pages. Meteoclimora contains desktop and mobile templates plus a 1024px breakpoint in its router. Static portfolios and utilities use viewport-based CSS layouts.

### Non-visual project preview

Meteoclimora exposes Express routes such as `/api/auth/login`, `/api/weather/current`, `/api/weather/forecast`, `/api/locations`, `/api/alerts`, and `/api/export`. These routes return JSON or download artifacts as implemented.

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern browser | Current Chrome, Edge, Firefox, or Safari | Run static projects |
| Node.js | 14 or later, as documented by Meteoclimora | Run Meteoclimora |
| npm | Bundled with Node.js | Install Meteoclimora dependencies |
| MongoDB | Local or hosted instance | Persist Meteoclimora data |
| OpenWeather API key | N/A | Fetch Meteoclimora weather and AQI data |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Quintaskv.git
cd Quintaskv
```

### Static project usage

Open a project entry file directly or serve the repository with a local static server:

```bash
npx http-server
```

Relevant entry files:

```text
Algorivexara/index.html
Tickorhythra/index.html
Arcadynovexa/client/index.html
Narrativisora/index.html
Meteoclimora/public/index.html
```

### Meteoclimora installation

```bash
cd Meteoclimora
npm install
```

### Environment configuration

Create a `.env` file in `Meteoclimora`:

```env
PORT=3000
MONGODB_URI=mongodb://127.0.0.1:27017/weatherscope
JWT_SECRET=replace_with_a_long_random_secret
WEATHER_API_KEY=replace_with_an_openweather_api_key
NODE_ENV=development
```

| Variable | Required | Purpose |
|---|---|---|
| `PORT` | No | Express listener; defaults to `3000` |
| `MONGODB_URI` | No | MongoDB connection; code has a local fallback |
| `JWT_SECRET` | Yes | Signs and verifies JWT sessions |
| `WEATHER_API_KEY` | Yes | Fetches OpenWeather data |
| `NODE_ENV` | No | Controls cookie security behavior |

Never commit real credentials or secrets.

### Database setup

MongoDB must be running or reachable before starting Meteoclimora. The server automatically connects, seeds a demo user only when no users exist, and creates default locations and one alert.

```bash
mongod
```

### Start the development environment

```bash
cd Meteoclimora
npm start
```

For automatic restarts:

```bash
npm run dev
```

Open `http://localhost:3000` for Meteoclimora.

### Build the application

No build command is required for the static projects or Meteoclimora. Meteoclimora serves the existing `public` directory directly.

### Run tests

No test framework or test command is configured in the repository.

### Verify installation

The Meteoclimora server logs its listening address and MongoDB connection status. A successful server process is indicated when the Express listener starts and MongoDB reports a successful connection.

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| Meteoclimora cannot load data | MongoDB is not running or the URI is incorrect | Start MongoDB and verify `MONGODB_URI` |
| Weather requests fail | Missing or invalid OpenWeather key | Set `WEATHER_API_KEY` or `VITE_WEATHER_API_KEY` |
| Authentication fails | Missing JWT secret or cleared cookies | Set `JWT_SECRET` and log in again |
| Static page cannot load linked files | Opened with an incorrect relative path | Serve the repository directory through a local HTTP server |
| Timer audio is silent | Browser blocked or suspended AudioContext | Interact with the page before starting alerts |

---

## 10. How to Use

### Initial access

Open each static project by its HTML entry file or serve the repository through a local HTTP server. Meteoclimora should be started through npm and then accessed on its configured port.

### Authentication workflow

Meteoclimora registers and logs in users through `/api/auth/register` and `/api/auth/login`. Successful authentication sets an HTTP-only JWT cookie and also supports a bearer-token fallback. Logout clears the token cookie.

### Main application workflow

1. Open a project or Meteoclimora.
2. Complete the initial setup or authentication step.
3. Choose a challenge, timer mode, game, portfolio section, or weather feature.
4. Interact with the application controls.
5. Review the resulting data or state change.

### Algorivexara

**Purpose:** Practice challenges in a mock coding environment.

**Instructions:**

1. Open `Algorivexara/index.html`.
2. Select a challenge and preferred language.
3. Edit the code template.
4. Use the interface controls to inspect mock runs and progress.

**Expected output:** Challenge UI updates and browser-persisted practice state.

**Error handling:** Malformed persisted state is logged and replaced by initialization behavior.

### Tickorhythra

**Purpose:** Track elapsed time and focus intervals.

**Instructions:**

1. Open `Tickorhythra/index.html`.
2. Choose Stopwatch, Timer, or Pomodoro.
3. Configure and start the selected mode.
4. Use lap or reset controls as needed.

**Expected output:** Live timing updates, alarms, and local settings.

**Error handling:** Audio and storage failures are handled with console warnings where supported.

### Meteoclimora

**Purpose:** Display weather and manage account settings.

**Instructions:**

1. Start the server and open it in a browser.
2. Register or log in.
3. Search for a location.
4. Review dashboard, forecast, alerts, and saved locations.

**Expected output:** Protected weather views and persisted account data.

**Error handling:** Route-level JSON errors and frontend toast notifications.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Guest | Open public pages and static projects | Cannot access Meteoclimora protected routes |
| Authenticated user | Access dashboard, weather, locations, alerts, export, and settings | Requires valid JWT and user account |
| Admin | Model includes an admin role | No dedicated route authorization policy is verified |

### Common usage scenarios

**Scenario 1 — Practice and persist progress**

Open Algorivexara, select a challenge, edit the template, and refresh the page to verify locally saved progress.

**Scenario 2 — Run a timed focus session**

Open Tickorhythra, select Pomodoro, configure durations, start the session, and allow the Web Audio alerts to notify the user.

### Ending a session

Static projects remain in browser storage until data is cleared or the tab/session is closed. Meteoclimora logout clears the authentication cookie and redirects protected routes back to login.

---

## 11. Project Highlights

### Engineering highlights

- **Zero-build static applications:** Most projects run directly in a browser.
- **Persistent browser state:** Challenge progress and timer preferences survive refreshes.
- **Modular arcade architecture:** Shared setup and effects support six independent games.
- **Web API synthesis:** Sound feedback is generated without external audio files.
- **Server-side weather integration:** Express, MongoDB, JWT, and external APIs support Meteoclimora.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| Use vanilla JavaScript | Keep static projects lightweight and framework-independent | Direct DOM and browser API dependencies |
| Use browser storage | Provide offline persistence without a backend | Data remains isolated to the user's browser |
| Use Express for Meteoclimora | Separate weather routes and serve the frontend | Requires Node.js and external services |
| Use JWT cookies | Protect user-specific resources | Supports HTTP-only cookies and bearer fallback |
| Use separate project directories | Demonstrate distinct internship assignments | Projects must be launched independently |

### Distinctive capabilities

The arcade's shared utilities combine retro SVG avatars, Web Audio synthesis, canvas particle effects, and session setup. Tickorhythra uses native timing and audio APIs instead of third-party timing libraries. Meteoclimora combines a protected backend with responsive desktop/mobile frontend templates.

### Engineering challenges

The source demonstrates handling browser timing, audio activation, responsive layouts, local persistence, authentication, external weather requests, MongoDB seeding, and PDF/export functionality.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| Static frontend projects | Implemented | No root catalog page in current snapshot |
| Meteoclimora backend | Implemented | Requires MongoDB and API configuration |
| Meteoclimora public frontend | Implemented | Some workflows use browser-local mock storage |
| Automated tests | Not present | No test files or test scripts |
| CI/CD | Not present | No workflow configuration found |

---

## 12. Technical Overview

### Project structure

```text
Quintaskv/
├── LOGO.png
├── LICENSE
├── README.md
├── Algorivexara/
│   ├── index.html
│   ├── script.js
│   ├── styles.css
│   └── logo.png
├── Tickorhythra/
│   ├── index.html
│   ├── main.js
│   ├── style.css
│   └── logo.png
├── Arcadynovexa/
│   ├── client/
│   ├── script/
│   └── style/
├── Narrativisora/
│   ├── index.html
│   ├── script.js
│   ├── styles.css
│   └── logo.png
└── Meteoclimora/
    ├── public/
    │   └── js/
    ├── src/
    │   ├── middleware/
    │   ├── models/
    │   ├── routes/
    │   └── utils/
    ├── server.js
    └── package.json
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| Algorivexara | Challenge editor and local progress | `Algorivexara/script.js` |
| Tickorhythra | Timing and audio state | `Tickorhythra/main.js` |
| Arcadynovexa | Game selection and per-game logic | `Arcadynovexa/script/` |
| Narrativisora | Personal information and project showcase | `Narrativisora/index.html` |
| Meteoclimora server | Express startup, middleware, and route registration | `Meteoclimora/server.js` |
| Meteoclimora frontend | Views, routing, and API access | `Meteoclimora/public/js/` |

### Internal architecture

The static projects use direct DOM and module boundaries. Meteoclimora separates middleware, models, routes, utilities, public views, and API helpers. The frontend router maps hashes to auth-aware views and selects desktop or mobile templates.

### Data flow

Static data flows from DOM input to JavaScript state to browser storage and back to rendered UI. Meteoclimora flows through Express route handlers, Mongoose models or external HTTP calls, and JSON responses before frontend state and templates are updated.

### API interaction

Meteoclimora uses protected Express routes for auth, users, weather, locations, alerts, and exports. The weather route calls OpenWeather and Nominatim. The public API module also maintains local browser data for some features.

### Database interaction

Mongoose models represent users, saved locations, alerts, and weather snapshots. Express routes query and update these models using Mongoose operations.

### State and processing

Static projects use local variables and browser storage. Meteoclimora uses hash-based frontend routing and an application state object while the server uses request context and MongoDB documents.

### Configuration management

Meteoclimora uses `dotenv` and environment variables for port, MongoDB, JWT, and weather API configuration. The public frontend retains API keys and mock records in browser `localStorage` in some workflows.

### Important implementation constraints

- Meteoclimora relies on Tailwind and fonts loaded from CDNs.
- Live weather data requires a valid API key and network access.
- MongoDB is required for server-side persistence.
- The public API module and server API do not share identical persistence behavior.
- No root launcher is present in the current snapshot.

---

## 13. Security and Reliability

### Authentication

Meteoclimora uses bcryptjs password hashing and JWT signing. The login route sets an HTTP-only cookie and supports bearer tokens for protected requests.

### Authorization

The `protect` middleware verifies tokens, loads the user, and attaches the user to `req.user`. Protected route handlers use the authenticated user ID for user-specific data.

### Input validation

Auth and weather routes check required fields and return JSON validation errors. Mongoose schemas enforce selected field types and allowed enum values.

### Secret management

JWT and weather credentials are intended to be loaded through environment variables. `.env` files should not be committed.

### Data protection

Passwords are hashed before Mongoose saves. Protected responses omit password fields. JWT cookies are HTTP-only and use `sameSite: "strict"`.

### Error handling

Express routes catch database and external-service errors and return JSON error responses. Meteoclimora frontend helpers display loader and toast states. Database seeding failures are logged.

### Dependency security

Dependencies are declared in `package.json` and locked through `package-lock.json`. The repository does not include a verified dependency audit or security automation workflow.

### Reliability considerations

The weather route continues with null AQI data if the air-quality request fails. Static storage operations catch some parse/write failures. Meteoclimora does not implement verified retry, backup, health-check, or graceful-shutdown logic.

### Known limitations

- A missing JWT secret may fall back to an undefined signing value.
- Public frontend local storage is less secure and durable than server-backed authentication.
- Third-party CDN availability affects Meteoclimora presentation.
- The server seeds a demo account with known credentials if an empty database is detected.
- Automated security checks and tests are not included.

---

## 14. Testing and Deployment

### Testing strategy

No automated testing strategy is configured. Verification is currently manual through direct browser and server execution.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| Static UI | Manual browser testing | Not formally captured | Unverified by automation |
| Meteoclimora routes | Manual API testing | Not formally captured | Unverified by automation |
| Database flow | Manual MongoDB testing | Not formally captured | Unverified by automation |

### Execute tests

No verified test command is available.

### Build verification

No build command is required for the static projects or Meteoclimora's current direct-serving setup.

### CI/CD

No GitHub Actions, build workflow, or deployment automation was found in the repository.

### Deployment architecture

Static projects are compatible with direct hosting or GitHub Pages-style static hosting. Meteoclimora requires Node.js and MongoDB and serves its frontend from Express.

### Deployment procedure

1. Publish the static directories to a static web host.
2. Preserve relative project paths.
3. Provision MongoDB and environment variables for Meteoclimora.
4. Install dependencies and start `npm start` with the production environment configured.

### Operational verification

Verify Meteoclimora by loading `http://localhost:3000`, registering or logging in, and checking protected weather and location routes. Static projects can be verified through their entry HTML files.

### Deployment limitations

There is no verified deployment manifest, production container, hosting configuration, or CI pipeline.

---

## 15. Future Improvements

### Planned technical improvements

1. **Root launcher:** Restore or add a catalog page that links all projects in a single deployment.
2. **Unified Meteoclimora storage:** Align the public frontend API with server-backed MongoDB behavior.
3. **Automated tests:** Add unit and integration coverage for timers, routes, models, and frontend workflows.

### Architecture improvements

Consolidate Meteoclimora API behavior, remove CDN-only dependencies where practical, and add environment validation and build tooling.

### Feature improvements

Complete placeholder portfolio links, add persistent leaderboard data, and expand weather error and offline states.

### Testing improvements

Use browser tests for user workflows and Node test tools for authentication, weather route, and database behavior.

### Security improvements

Remove demo credentials from automatic seeding in production, improve server-side environment validation, enforce secrets, and add rate limiting and input sanitization.

### Lessons Learned

This internship portfolio demonstrates that complete web applications require more than individual programming concepts. It requires interface design, state management, browser compatibility, API integration, database behavior, configuration, and practical error handling.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| HTML and CSS | Responsive project interfaces | Each project directory |
| JavaScript | DOM state, events, timers, and games | `script.js` and modular arcade files |
| Browser APIs | Web Audio, Canvas, local/session storage | Timer and arcade modules |
| Node.js and Express | Weather server and API routes | `Meteoclimora/server.js` |
| MongoDB and Mongoose | User and weather persistence | Meteoclimora models and routes |
| Authentication | JWT and bcryptjs protection | Meteoclimora auth and middleware |

### Engineering skills

- Independent project decomposition
- Browser state management
- Responsive interface implementation
- API route design
- Database modeling and seeding
- User-facing error handling

### Problem-solving

The projects demonstrate handling timer accuracy, browser audio restrictions, responsive navigation, game state, external API calls, authentication, and storage fallbacks.

### Practical development experience

The repository shows practical integration across pure frontend applications and a more complete Express/MongoDB application, with direct evidence of configuration, routing, persistence, and export behavior.

---

## 17. Author Profile

### Project author

**Godfrey T R**

The repository identifies Godfrey T R as the developer for the Prodigy InfoTech internship work. Source files, portfolio content, and badges provide this confirmed author identity.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

Godfrey T R authored the internship portfolio implementations and portfolio presentation represented in this repository. Verified responsibilities include the frontend projects and Meteoclimora source structure.

### Repository contributors

No additional contributors are verified through repository data.

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| Express.js | Backend framework | MIT |
| Mongoose | MongoDB object modeling | MIT |
| bcryptjs | Password hashing | MIT |
| jsonwebtoken | JWT authentication | MIT |
| PDFKit | Server-side PDF export | MIT |
| jsPDF | Browser-side PDF rendering | MIT |
| OpenWeather | Weather and AQI data | External service terms apply |
| OpenStreetMap Nominatim | Location search | OSM usage policies apply |

### Assets and references

The repository includes local logo and branding assets. Meteoclimora loads Google Fonts and Tailwind CSS from CDNs and includes a local jsPDF build.

### Final note

Quintaskv is an implemented internship portfolio with five independently runnable projects. Static browser functionality is directly verifiable, while Meteoclimora additionally requires external API configuration and MongoDB for its complete server-backed workflow.

---

<p align="center">
  <sub>Powered by HTML5, CSS3, JavaScript, Node.js, Express, and MongoDB · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Quintaskv</sub>
</p>
