# Product Requirements Document

## 1. Product overview

Quintaskv is an internship portfolio containing five independent web projects. The maintained product scope is a browser-first suite plus Meteoclimora, a Node.js/Express weather application backed by MongoDB.

Related documents: [README](README.md), [Design](DESIGN.md), [Architecture](ARCHITECTURE.md), [Acceptance Criteria](ACCEPTANCE_CRITERIA.md).

## 2. Problem statement

The repository demonstrates several practical web-development requirements in one place: coding practice, time measurement, local multiplayer games, personal portfolio presentation, and meteorological data operations.

## 3. Objectives

- Provide runnable static browser projects without a framework build step.
- Persist user settings and progress where browser storage is appropriate.
- Provide protected weather operations through Express routes.
- Clearly identify implemented behavior and external-service dependencies.

## 4. Target users

| Persona | Goal | Relevant implementation |
|---|---|---|
| Internship evaluator | Review implemented web development work | Static projects and Meteoclimora |
| Learner/developer | Practice algorithms or timing workflows | Algorivexara and Tickorhythra |
| Local multiplayer users | Play games with people nearby | Arcadynovexa |
| Weather application user | Search, view, save, and export weather data | Meteoclimora |
| Recruiter/viewer | Review author and project information | Narrativisora |

## 5. Functional requirements

### Implemented

- Static Algorivexara challenge selection, language templates, mock terminal, XP/streak UI, and browser persistence.
- Tickorhythra stopwatch, countdown timer, Pomodoro modes, lap export, keyboard shortcuts, sound synthesis, and browser settings.
- Arcadynovexa landing/setup pages and six game modules.
- Narrativisora static profile, project, and contact sections.
- Meteoclimora authentication: register, login, logout, and session.
- Meteoclimora protected profile, location, alert, snapshot, weather, forecast, and PDF export routes.
- Meteoclimora desktop/mobile route templates and breakpoint switching.

### Partially implemented

- Meteoclimora public `api.js` includes browser-local account/location/alert behavior in parallel with server APIs.
- Meteoclimora README describes features and routes beyond the server implementation; this document follows source-verified routes.
- Portfolio project cards point to placeholder project-link content.
- PDF export assumes current weather and forecast responses contain fields used by the PDF code.

### Unverified

- Live MongoDB connectivity.
- Live OpenWeather API responses.
- Live Nominatim responses.
- Automated tests and deployment outcomes.

### Planned

No project roadmap is adopted as a requirement unless it is explicitly confirmed in existing project documentation.

## 6. Non-functional requirements

- Static projects should run in a modern browser without package installation.
- Meteoclimora should isolate protected resources with JWT middleware.
- Passwords should be hashed with bcrypt before persistence.
- Browser storage should remain local to the browser for static projects.
- Meteoclimora database failures should return JSON errors rather than unhandled process failures.
- Interfaces should provide desktop and mobile layout behavior where implemented.

## 7. User stories

- As a learner, I can select a challenge and switch language templates.
- As a timer user, I can start, pause, reset, lap, and export stopwatch data.
- As a local player, I can configure players and open a game arena.
- As a visitor, I can view the legacy portfolio.
- As a weather user, I can register or log in and access protected weather views.
- As an authenticated user, I can save locations and configure alerts.
- As an authenticated user, I can export a weather PDF report.

## 8. Scope and limitations

Included: source code in the five project directories and Meteoclimora server/public directories.

Excluded or not verified:

- Real code compilation in Algorivexara.
- Server-side arcade multiplayer.
- Cross-device timer state.
- CI/CD.
- Automated test coverage.
- Production deployment configuration.
- Global Meteoclimora data synchronization for every browser-local public feature.

## 9. Dependencies and constraints

- Meteoclimora requires Node.js, npm, MongoDB, a JWT secret, and an OpenWeather API key for complete server-backed weather operation.
- The public Meteoclimora page uses Tailwind and Google Fonts CDNs.
- Static projects use browser APIs that may vary across engines.
- Meteoclimora database seeding creates demo data only when no users exist.

## 10. Success criteria

The static projects meet success criteria when entry HTML pages load and core interactions execute in a modern browser. Meteoclimora meets success criteria when server startup succeeds, MongoDB connects, authentication succeeds, and protected routes return the documented JSON or PDF responses.
