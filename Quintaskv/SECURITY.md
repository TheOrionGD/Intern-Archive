# Security Policy

## Supported versions

The repository does not publish releases or declare a supported-version matrix. Security reports should target the current default branch.

## Security architecture

Meteoclimora is the only repository component with server-side authentication and database access.

Implemented controls verified in source:

- bcryptjs password hashing through a Mongoose pre-save hook.
- JWT authentication.
- HTTP-only `token` cookie.
- `sameSite: "strict"` cookie policy.
- Secure cookie flag in `NODE_ENV=production`.
- Bearer-token fallback.
- Password omitted from protected user queries.
- User ownership checks for locations and alerts.

## Secret management

Set secrets through environment variables, using [.env.example](.env.example) only as a template.

Variables include `JWT_SECRET`, `VITE_JWT_SECRET`, `WEATHER_API_KEY`, and `VITE_WEATHER_API_KEY`.

Do not commit `.env`, credentials, or real API keys. The repository `.gitignore` excludes `.env` and `.env.local`.

## Authentication and authorization

Protected Meteoclimora routes use `protect` middleware. The middleware verifies the JWT and resolves the user before continuing.

The `User.role` field has `user` and `admin` values, but no verified admin-only route policy is implemented.

## Reporting vulnerabilities

Do not publish secrets or exploit details in public issues. Report security concerns privately through GitHub:

https://github.com/TheOrionGD

Include:

- Affected file or endpoint.
- Reproduction steps.
- Impact.
- Suggested mitigation.
- Relevant environment details without real credentials.

## Responsible disclosure

Allow the maintainer reasonable time to investigate and prepare a fix before public disclosure.

## Known limitations

- Meteoclimora public browser code includes browser-local mock authentication and stores passwords in `localStorage`.
- Demo database seeding creates a known development password.
- No rate limiting is implemented.
- No formal input sanitization library or centralized validation schema is implemented.
- No security headers, CSP, CSRF library, or request-size policy is configured beyond Express JSON defaults.
- No automated dependency audit or security CI workflow is present.
- External provider responses are runtime dependencies.
- JWT behavior can fall back to undefined values if no secret is configured.
- No release support policy or security response SLA is declared.

## Dependency considerations

Meteoclimora dependencies are listed in [package.json](Meteoclimora/package.json) and locked in `package-lock.json`.

The repository does not include evidence of an executed audit. Contributors should consider an npm audit, but no npm audit result is claimed here.
