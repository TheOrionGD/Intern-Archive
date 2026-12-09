# User Journey Documentation

## Roles

| Role | Static projects | Meteoclimora |
|---|---|---|
| Guest | Public access | Public splash/landing/login/signup |
| Authenticated user | Not applicable | Protected weather, locations, alerts, export, and settings |
| Admin | No role-specific static workflow | Role exists in schema; no dedicated route policy is implemented |

## Static project flows

```mermaid
flowchart TD
  Entry["Open project HTML"] --> Init["Initialize DOM and state"]
  Init --> Storage["Read local or session storage"]
  Storage --> Interact["Use project controls"]
  Interact --> Persist["Update browser state"]
  Persist --> UI["Render updated UI"]
```

## Meteoclimora registration

1. Open Meteoclimora.
2. Initial routing shows the splash, then landing/login/signup routes.
3. Submit `fullName`, `username`, `email`, and `password`.
4. Server validates required fields and duplicates.
5. Server creates the user and sets a JWT cookie.
6. Router can redirect to the dashboard.

## Meteoclimora login

1. Submit email/username and password.
2. Server finds the account and compares the bcrypt hash.
3. On success, the server sets a JWT cookie.
4. Public router restores session and permits protected routes.

## Meteoclimora protected navigation

```mermaid
sequenceDiagram
  participant User
  participant Router
  participant API
  participant Server

  User->>Router: Open protected hash route
  Router->>API: Read session
  API->>Server: GET /api/auth/session
  alt Authenticated
    Server-->>API: 200 user
    API-->>Router: Render protected view
  else Not authenticated
    Server-->>API: 401
    API-->>Router: Redirect to login
  end
```

## Weather lookup

1. Authenticated user opens search or dashboard.
2. Location query is sent to `/api/weather/search`.
3. Coordinates are passed to current/forecast routes.
4. Weather and optional AQI data render in the selected view.
5. Triggered alerts are included with current-weather responses.

## Saved location

1. Search or select a location.
2. Submit a save request to `/api/locations`.
3. Server validates required fields and duplicate coordinates.
4. On success, location is persisted for the authenticated user.
5. DELETE removes only a location owned by that user.

## Alert configuration

1. Open alerts.
2. Enter city, coordinates, metric, condition, and value.
3. Server creates an alert.
4. Current weather requests evaluate active alerts for the matching city name.
5. DELETE removes the selected alert.

## Export

1. Open export and provide city name and coordinates.
2. Server fetches current and forecast data.
3. PDFKit generates a PDF response.
4. Browser receives an attachment response.

## Logout

Logout sends `POST /api/auth/logout`, clearing the token cookie. Protected route navigation then redirects to login.

## Error paths

- Missing auth fields: HTTP 400.
- Invalid credentials: HTTP 401.
- Missing protected token: HTTP 401.
- Missing/invalid route data: HTTP 400 or Mongoose validation.
- Missing owned location/alert: HTTP 404.
- Provider/database failure: HTTP 500 JSON response.
