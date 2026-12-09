# Security Policy — Fenceminuq

> **Related documentation:** [README.md](README.md) · [ARCHITECTURE.md](ARCHITECTURE.md)

---

## 1. Supported Versions

Security updates apply to the active development branch of `Fenceminuq`.

## 2. Implemented Security Controls

- **Authentication &amp; Authorization:** JWT Bearer authentication (`@nestjs/jwt`, `passport-jwt`) with `JwtAuthGuard`, `RolesGuard`, and `TenantGuard`.
- **Password Hashing:** `bcrypt` in both NestJS (`^6.0.0`) and Python (`4.0.1` / `passlib`).
- **HTTP &amp; Input Security:** `helmet()`, `@nestjs/throttler` rate limiting, and global `ValidationPipe` (`whitelist: true`, `forbidNonWhitelisted: true`).
- **Secret Management:** Environment variables loaded via `@nestjs/config` and `.env` (gitignored); `.env.example` contains placeholders only.

## 3. Reporting a Vulnerability

If you discover a security vulnerability, please **do not** open a public GitHub issue. Report it privately to the maintainer at [https://github.com/TheOrionGD](https://github.com/TheOrionGD) with steps to reproduce and potential impact.

## 4. Known Security Limitations

- Default CORS origins in `backend/src/main.ts` are configured for local development (`localhost:2345`) and must be restricted to production domains before deployment.
