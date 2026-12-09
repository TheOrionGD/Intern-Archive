# Acceptance Criteria

## AC-01: Static project entry

**Preconditions:** Repository files are available locally.

- Algorivexara, Tickorhythra, Arcade, and Portfolio entry HTML files load in a modern browser.
- Meteoclimora public entry loads through the Express server.
- **Negative:** Missing assets may prevent styling or scripts from loading.
- **Current status:** Source-verified; browser automation unverified.

## AC-02: Algorivexara challenge workflow

- A challenge appears in the challenge list.
- Selecting a challenge loads instructions and a language template.
- Switching language updates the editor template.
- Local state can be serialized to `localStorage`.
- Mock terminal output is displayed.
- **Negative:** No real remote compiler or server-side code execution is present.
- **Current status:** Implemented; live compiler behavior unverified.

## AC-03: Tickorhythra operations

- Stopwatch starts, pauses, resets, and records laps.
- Countdown accepts configuration and reaches a completion alert.
- Pomodoro work/break modes use configured durations.
- Settings and mute state persist in `localStorage`.
- CSV lap export initiates a browser download.
- **Negative:** Audio may remain silent until browser user interaction permits it.
- **Current status:** Implemented; cross-browser testing unverified.

## AC-04: Arcadynovexa setup

- The landing page shows six game cards.
- Setup writes player configuration to `sessionStorage`.
- Selecting a game opens its dedicated page.
- Shared audio and particle utilities do not require network assets.
- **Negative:** Closing the browser session can clear `sessionStorage`.
- **Current status:** Implemented; gameplay test suite unverified.

## AC-05: Meteoclimora registration and login

- Register rejects missing or duplicate fields with HTTP 400.
- Login accepts a matching email or username and password.
- Login sets an HTTP-only JWT cookie.
- Invalid credentials return HTTP 401.
- **Negative:** JWT secret and MongoDB must be configured.
- **Current status:** Implemented source; live database unverified.

## AC-06: Meteoclimora protected routes

- Protected routes accept the cookie or bearer JWT.
- Missing or invalid tokens return HTTP 401.
- User-specific location, alert, and snapshot records are filtered by user ID.
- **Current status:** Implemented; integration testing unverified.

## AC-07: Saved locations

- POST requires name, country, lat, and lon.
- Duplicate user/coordinates return HTTP 400.
- GET lists only the authenticated user's locations.
- DELETE returns 404 for a location not owned by or not found for the user.
- **Current status:** Implemented; MongoDB runtime unverified.

## AC-08: Alerts

- POST requires city, coordinates, metric, condition, and value.
- Metric must be a supported enum.
- Condition must be `greater_than` or `less_than`.
- DELETE removes only the authenticated user's matching alert.
- **Current status:** Implemented; runtime unverified.

## AC-09: Weather and forecast

- Current and forecast routes require lat/lon.
- Current route returns weather, optional AQI, and triggered alerts.
- Forecast route returns the provider payload.
- Provider failures return HTTP 500 JSON responses.
- **Negative:** Valid OpenWeather and network access are required.
- **Current status:** Source implemented; external provider unverified.

## AC-10: PDF export

- Export requires cityName, lat, and lon.
- Success response is a PDF attachment.
- Missing parameters return HTTP 400.
- Provider failure returns HTTP 500.
- **Current status:** Implemented; PDF runtime unverified.

## AC-11: Profile

- Authenticated users can update full name, email, password, units, and theme.
- Duplicate email returns HTTP 400.
- Password updates trigger hashing in the Mongoose pre-save hook.
- **Negative:** No username or plan update route is implemented.
- **Current status:** Implemented; integration testing unverified.
