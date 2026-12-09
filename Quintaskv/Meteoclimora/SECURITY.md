# Security Policy — Meteoclimora

## Supported Versions
- `1.0.x` (Current Express.js + MongoDB implementation).

## Security Architecture
- **Password Hashing:** Uses `bcryptjs` (`^2.4.3`).
- **Session Tokens:** Uses `jsonwebtoken` (`^9.0.2`) with `cookie-parser` (`^1.4.6`).
- **Secret Management:** `MONGODB_URI` and `JWT_SECRET` are loaded via `dotenv` from `.env` (excluded via `.gitignore`).

## Reporting a Vulnerability
Please report security issues responsibly by contacting the maintainer via GitHub ([TheOrionGD](https://github.com/TheOrionGD)).
