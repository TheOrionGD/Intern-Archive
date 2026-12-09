# System Architecture

## 1. Overview

Quintaskv is a repository of independent applications, not a single deployable monolith. Four projects are browser-only/static; Meteoclimora has Express and MongoDB components.

Related: [README](README.md), [Tech Stack](TECH_STACK.md), [Database Schema](DATABASE_SCHEMA.md), [API Documentation](API_DOCUMENTATION.md).

## 2. Repository architecture

```mermaid
flowchart TD
  Repo["Quintaskv"]
  Repo --> Challenge["Algorivexara<br/>Static SPA"]
  Repo --> Timer["Tickorhythra<br/>Static SPA"]
  Repo --> Arcade["Arcadynovexa<br/>Static multi-page"]
  Repo --> Portfolio["Portfolio Legacy<br/>Static HTML"]
  Repo --> Weather["Meteoclimora"]

  Weather --> Frontend["Public frontend"]
  Weather --> API["Express API"]
  Frontend --> API
  API --> Mongo[(MongoDB)]
  API --> OWM["OpenWeather API"]
  API --> Geo["Nominatim"]
```

## 3. Static project architecture

Algorivexara, Tickorhythra, and the portfolio use HTML, CSS, and JavaScript directly. Arcadynovexa uses separate HTML pages plus shared CSS/JavaScript modules. Browser state is stored in `localStorage` or `sessionStorage`.

## 4. Meteoclimora frontend architecture

- `public/index.html` loads frontend modules and external resources.
- `public/js/app.js` restores session state and initializes routing.
- `public/js/router.js` maps hash routes to desktop/mobile views.
- `public/js/views/` owns view templates and interactions.
- `public/js/api.js` defines frontend API and browser-local methods.

## 5. Meteoclimora backend architecture

- `server.js` configures Express, middleware, static files, routes, database seed, and listener.
- `src/middleware/auth.js` verifies JWT.
- `src/routes/` validates and processes API requests.
- `src/models/` defines Mongoose schemas.
- `src/utils/logger.js` provides console logging middleware.

## 6. Request lifecycle

```mermaid
sequenceDiagram
  participant Browser
  participant Express
  participant Auth
  participant MongoDB
  participant External

  Browser->>Express: HTTP request
  Express->>Auth: protect middleware where required
  Auth->>MongoDB: Resolve user by JWT subject
  MongoDB-->>Auth: User or no user
  Auth-->>Express: Continue or 401
  Express->>MongoDB: Domain operation
  MongoDB-->>Express: Result or error
  Express->>External: OpenWeather/Nominatim when route requires
  External-->>Express: Provider response
  Express-->>Browser: JSON or PDF
```

## 7. Authentication flow

Registration/login creates a JWT with a 30-day expiration and sets an HTTP-only `token` cookie. Protected middleware reads the cookie first, then an `Authorization: Bearer` header. It verifies the JWT and loads the user by ID.

## 8. Data flow

- Static state: DOM -> JavaScript -> browser storage -> DOM.
- Meteoclimora: browser view -> frontend API -> Express route -> Mongoose/external API -> JSON/PDF -> browser view.

## 9. Deployment architecture

Static projects can be served by any static HTTP host. Meteoclimora requires:

```mermaid
flowchart LR
  Node["Node.js/Express process"] --> Public["public/ static files"]
  Node --> Mongo["MongoDB"]
  Node --> Weather["OpenWeather"]
  Node --> Geo["Nominatim"]
  Browser --> Node
```

No Dockerfile, Netlify configuration, CI workflow, or verified hosted deployment is present in the current snapshot.

## 10. Known limitations

- Public frontend local-storage workflows do not necessarily match server persistence.
- Meteoclimora starts listening before MongoDB connection resolution.
- Database seeding exceptions are caught and logged.
- External APIs are runtime dependencies and are not repository-service mocks.
- No service worker or offline server mode is configured.
