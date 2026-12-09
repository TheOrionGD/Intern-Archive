# API Documentation

Meteoclimora is the only repository component exposing HTTP APIs.

**Base URL:** `http://localhost:3000`

**API prefix:** `/api`

No API version prefix or rate limiting is implemented.

## Authentication

Protected routes use `protect` middleware.

- Preferred: HTTP-only cookie named `token`.
- Alternative: `Authorization: Bearer <jwt>`.
- JWT subject: user `_id`.
- JWT expiration: 30 days.

All JSON errors use:

```json
{
  "success": false,
  "error": "Human-readable message"
}
```

## Auth

### POST /api/auth/register

Request body:

```json
{
  "fullName": "Example User",
  "username": "example",
  "email": "example@example.com",
  "password": "replace-with-a-safe-test-password"
}
```

Success: `201`, sets `token` cookie.

Errors: `400` missing/duplicate fields; `500` server error.

### POST /api/auth/login

Request body:

```json
{
  "email": "example@example.com",
  "password": "replace-with-a-safe-test-password"
}
```

Success: `200`, sets `token` cookie.

Errors: `400` missing fields; `401` invalid credentials; `500` server error.

### POST /api/auth/logout

No body. Clears `token` cookie.

Success: `200`.

### GET /api/auth/session

Authentication: required.

Success: `200` with `req.user`.

Errors: `401` missing/invalid token.

## User

### PUT /api/user/profile

Authentication: required.

Optional body fields:

```json
{
  "fullName": "Example User",
  "email": "example@example.com",
  "password": "new-test-password",
  "settings": {
    "units": "metric",
    "theme": "dark"
  }
}
```

Success: `200` with updated public user fields.

Errors: `400` email taken/settings invalid through Mongoose; `404` user not found; `500` server error.

## Weather

### GET /api/weather/search

Authentication: required.

Query: `query` required.

Success: `200`:

```json
{
  "success": true,
  "data": []
}
```

Implemented provider: OpenStreetMap Nominatim.

Errors: `400` missing query; `500` provider/request failure.

### GET /api/weather/current

Authentication: required.

Query parameters: `lat`, `lon`.

Success: `200` with `weather`, optional `aqi`, and `triggeredAlerts`.

Implemented provider: OpenWeather current weather and air pollution.

Errors: `400` missing coordinates; `500` provider/request failure.

### GET /api/weather/forecast

Authentication: required.

Query parameters: `lat`, `lon`.

Implemented provider: OpenWeather 5-day/3-hour forecast endpoint.

Errors: `400` missing coordinates; `500` provider/request failure.

### GET /api/weather/snapshots

Authentication: required.

Success: `200` with the user's snapshot array.

### POST /api/weather/snapshots

Authentication: required.

Body:

```json
{
  "cityName": "London",
  "lat": 51.5074,
  "lon": -0.1278,
  "weatherData": {}
}
```

Success: `201`.

Errors: `400` missing fields; `500` server error.

## Locations

### GET /api/locations

Authentication: required.

Success: `200` with the user's saved locations.

### POST /api/locations

Authentication: required.

Body:

```json
{
  "name": "London",
  "country": "GB",
  "lat": 51.5074,
  "lon": -0.1278
}
```

Success: `201`.

Errors: `400` missing fields or duplicate coordinates; `500` server error.

### DELETE /api/locations/:id

Authentication: required.

Success: `200`.

Errors: `404` not found for this user; `500` server error.

## Alerts

### GET /api/alerts

Authentication: required.

Success: `200` with the user's alerts.

### POST /api/alerts

Authentication: required.

Body:

```json
{
  "cityName": "Chennai",
  "lat": 13.0827,
  "lon": 80.2707,
  "metric": "temp",
  "condition": "greater_than",
  "value": 30
}
```

Allowed metrics: `temp`, `humidity`, `wind_speed`, `aqi`.

Allowed conditions: `greater_than`, `less_than`.

Success: `201`.

Errors: `400` missing fields or Mongoose enum validation; `500` server error.

### DELETE /api/alerts/:id

Authentication: required.

Success: `200`.

Errors: `404` alert not found for this user; `500` server error.

## Export

### GET /api/export/weather

Authentication: required.

Query parameters: `cityName`, `lat`, `lon`.

Success: `200` with `Content-Type: application/pdf` and attachment disposition.

Errors: `400` missing parameters; `500` provider/PDF failure.

## External providers

- OpenWeather current, forecast, and air-pollution requests are server-side.
- Nominatim geocoding is server-side.
- Provider calls require network access and configured credentials where applicable.

## Webhooks

No webhooks are implemented.
