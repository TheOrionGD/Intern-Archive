# Technology Stack

## Languages

| Technology | Usage | Verification |
|---|---|---|
| JavaScript ES6+ | Browser and Node.js application logic | Implemented |
| HTML5 | Project entry points and templates | Implemented |
| CSS3 | Styling and responsive layouts | Implemented |
| JSON | Package manifests and browser state | Implemented |

## Frontend

The static projects use native HTML, CSS, and JavaScript. Meteoclimora additionally uses:

- Tailwind CSS CDN with forms/container-query plugins.
- Google Fonts.
- Google Material Symbols.
- Local `jspdf.umd.min.js`.
- Custom desktop/mobile view templates.

No React, Vue, Angular, bundler, or TypeScript configuration is present.

## Backend

| Technology | Version | Purpose |
|---|---|---|
| Node.js | Not pinned | ES module runtime |
| Express | `^4.19.2` | HTTP server and routes |
| Mongoose | `^8.3.1` | MongoDB models |
| bcryptjs | `^2.4.3` | Password hashing |
| jsonwebtoken | `^9.0.2` | JWT creation and verification |
| cookie-parser | `^1.4.6` | Read authentication cookie |
| dotenv | `^16.4.5` | Environment variables |
| PDFKit | `^0.15.0` | Server PDF generation |

## Database

MongoDB is used by Meteoclimora server routes. Database models cover users, saved locations, alerts, and weather snapshots.

## Authentication

- HTTP-only `token` cookie.
- Optional bearer token header.
- JWT expiration of 30 days.
- bcrypt password hashing.
- Mongoose `role` enum: `user` or `admin`.

## Browser APIs

- `localStorage`
- `sessionStorage`
- Web Audio API
- Canvas 2D
- `performance.now()` and requestAnimationFrame patterns where implemented

## External integrations

| Integration | Status | Verification |
|---|---|---|
| OpenWeather API | Configured in source | Live access unverified |
| OpenStreetMap Nominatim | Configured in source | Live access unverified |
| Tailwind CSS CDN | Configured in Meteoclimora HTML | Live availability unverified |
| Google Fonts/Material Symbols | Configured in Meteoclimora HTML | Live availability unverified |

## Package management

Meteoclimora provides `package.json` and `package-lock.json`. Static projects have no dependency manifests.

## Scripts

```bash
cd Meteoclimora
npm install
npm start
npm run dev
```

No build or test scripts are configured.

## Deployment

No root deployment configuration is present in the current repository snapshot. Static files are compatible with direct HTTP hosting. Meteoclimora requires a Node.js server and MongoDB.
