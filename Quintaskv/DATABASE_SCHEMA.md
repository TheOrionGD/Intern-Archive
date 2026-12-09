# Database Schema

Meteoclimora is the only project in this repository with MongoDB/Mongoose persistence. The schema information below comes from `Meteoclimora/src/models/`.

## Technology

- MongoDB
- Mongoose 8.3.1
- Default database/server values:
  - Server fallback: `mongodb://127.0.0.1:27017/weatherscope`
  - Server fallback database name: `weatherscope`
  - `dump-db.js` fallback: `mongodb://127.0.0.1:27017/weatherscope`
  - `dump-db.js` fallback name: `WeatherScope`

Cross-references: [Architecture](ARCHITECTURE.md), [API Documentation](API_DOCUMENTATION.md), [Environment Template](.env.example).

## User

Model: `User`

| Field | Type | Required | Constraints |
|---|---|---|---|
| `_id` | ObjectId | Mongoose-generated | Primary identifier |
| `username` | String | Yes | Unique, trimmed, lowercase |
| `email` | String | Yes | Unique, trimmed, lowercase |
| `password` | String | Yes | bcrypt-hashed before save |
| `fullName` | String | Yes | — |
| `role` | String enum | No | `user` or `admin`; default `user` |
| `plan` | String | No | Default `Professional Plan` |
| `settings.units` | String enum | No | `metric` or `imperial`; default `metric` |
| `settings.theme` | String enum | No | `light` or `dark`; default `light` |
| `createdAt` | Date | No | Default `Date.now` |

Password updates trigger the pre-save bcrypt hook.

## SavedLocation

Model: `SavedLocation`

| Field | Type | Required | Constraints |
|---|---|---|---|
| `_id` | ObjectId | Mongoose-generated | Primary identifier |
| `userId` | ObjectId | Yes | References `User` |
| `name` | String | Yes | Trimmed |
| `country` | String | Yes | Trimmed |
| `lat` | Number | Yes | — |
| `lon` | Number | Yes | — |
| `createdAt` | Date | No | Default `Date.now` |

Unique compound index: `{ userId: 1, lat: 1, lon: 1 }`.

## Alert

Model: `Alert`

| Field | Type | Required | Constraints |
|---|---|---|---|
| `_id` | ObjectId | Mongoose-generated | Primary identifier |
| `userId` | ObjectId | Yes | References `User` |
| `cityName` | String | Yes | Trimmed |
| `lat` | Number | Yes | — |
| `lon` | Number | Yes | — |
| `metric` | String enum | Yes | `temp`, `humidity`, `wind_speed`, `aqi` |
| `condition` | String enum | Yes | `greater_than`, `less_than` |
| `value` | Number | Yes | — |
| `isActive` | Boolean | No | Default `true` |
| `createdAt` | Date | No | Default `Date.now` |

## WeatherSnapshot

Model: `WeatherSnapshot`

| Field | Type | Required | Constraints |
|---|---|---|---|
| `_id` | ObjectId | Mongoose-generated | Primary identifier |
| `userId` | ObjectId | Yes | References `User` |
| `cityName` | String | Yes | — |
| `lat` | Number | Yes | — |
| `lon` | Number | Yes | — |
| `weatherData` | Mixed | Yes | Raw payload supplied by the caller |
| `createdAt` | Date | No | Default `Date.now` |

## Relationships

```mermaid
erDiagram
  USER ||--o{ SAVED_LOCATION : owns
  USER ||--o{ ALERT : configures
  USER ||--o{ WEATHER_SNAPSHOT : creates

  USER {
    ObjectId _id PK
    string username UK
    string email UK
    string password
    string fullName
  }
  SAVED_LOCATION {
    ObjectId _id PK
    ObjectId userId FK
    number lat
    number lon
  }
  ALERT {
    ObjectId _id PK
    ObjectId userId FK
    string metric
    string condition
    number value
  }
  WEATHER_SNAPSHOT {
    ObjectId _id PK
    ObjectId userId FK
    Mixed weatherData
  }
```

## Seed data

When no `User` document exists, `server.js` creates:

- One demo user with fixed display/profile fields and a known development password.
- Four saved locations: London, San Francisco, Tokyo, and Chennai.
- One active Chennai temperature alert with threshold `30`, condition `greater_than`.

This seeding is only intended to be observed in development; the known password must not be used for production.

## Data lifecycle

- User documents are created by registration or seeding.
- Locations and alerts are created and deleted through protected routes.
- Weather snapshots are created and listed through protected routes.
- Profile fields are updated through `PUT /api/user/profile`.
- No migrations or TTL indexes are implemented.
