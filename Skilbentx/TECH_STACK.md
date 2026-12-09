# Technology Stack

## 1. Audit Summary

The repository is a static HTML portfolio. No package manifest, build configuration or backend source is present.

Related documentation:

- [README](README.md)
- [Architecture](ARCHITECTURE.md)
- [Environment template](.env.example)
- [Contributing](CONTRIBUTING.md)

## 2. Programming Languages

| Technology | Usage | Verification |
|---|---|---|
| HTML5 | Page structure and project/document links | Implemented in `index.html` |
| CSS3 | Bento grid, visual system and responsive layout | Implemented in `index.html` |
| JavaScript | Icon initialization and hover animation wiring | Implemented in `index.html` |
| SVG | Documentation banner and architecture diagram | Implemented under `assets/` |
| Mermaid | Repository architecture documentation | Used in Markdown diagrams |

## 3. Frontend Technologies

| Technology | Declared version/source | Purpose | Status |
|---|---|---|---|
| Vanilla HTML/CSS/JavaScript | Browser standard | Static UI | Implemented |
| GSAP | 3.12.2 CDN script | Entrance and hover animations | Configured; external load |
| GSAP ScrollTrigger | 3.12.2 CDN script | Scroll-aware reveal trigger | Configured; external load |
| Feather Icons | unpkg.com CDN, no pinned version | SVG icons | Configured; external load |
| Google Fonts | Current CDN endpoint | Fraunces and Inter fonts | Configured; external load |

No frontend framework, component library or state-management library is used.

## 4. Backend

No backend framework or runtime is implemented.

## 5. Database

No database technology is configured or implemented. See [DATABASE_SCHEMA.md](DATABASE_SCHEMA.md).

## 6. Authentication

No authentication or authorization technology is implemented.

## 7. AI/ML

No AI or machine learning library is implemented.

## 8. External APIs and Integrations

| Integration | Purpose | Configuration | Operational status |
|---|---|---|---|
| Google Fonts | Load Fraunces and Inter | `fonts.googleapis.com` | Configured; not operationally audited |
| unpkg.com | Load Feather Icons | CDN script tag | Configured; not operationally audited |
| cdnjs.cloudflare.com | Load GSAP and ScrollTrigger | CDN script tags | Configured; not operationally audited |
| GitHub Pages | Static public hosting | Repository deployment setting | Referenced in existing documentation; settings not verified |

No application API is implemented.

## 9. Build Tools and Package Managers

- No `package.json`.
- No lockfile.
- No bundler.
- No compiler.
- No task runner.
- No test runner.

The page is authored directly in `index.html` and can be opened or served as static files.

## 10. Infrastructure and Deployment

No infrastructure-as-code, container, workflow or deployment configuration is present. GitHub Pages is the referenced intended hosting option, but repository settings and a published deployment were not verified in source.

## 11. Dependency Versions

Only GSAP and ScrollTrigger include an explicit version in source: `3.12.2`. Feather Icons and Google Fonts do not have locally pinned versions. No dependency manifest records other versions.

## 12. Limitations

- CDN dependencies are not vendored.
- The repository is not offline-capable.
- Dependency integrity and license automation are not configured.
- The static implementation cannot perform server-side processing or authentication.
