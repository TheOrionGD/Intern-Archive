# Contributing to Fenceminuq

> **Related documentation:** [README.md](README.md) · [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md) · [ARCHITECTURE.md](ARCHITECTURE.md) · [SECURITY.md](SECURITY.md)

---

## 1. Prerequisites

- Node.js 20+ and npm 10+
- Python 3.10+
- PostgreSQL 14+ and MongoDB 6+

## 2. Development Setup

1. Fork and clone the repository:
   ```bash
   git clone https://github.com/TheOrionGD/Fenceminuq.git
   cd Fenceminuq
   ```
2. Install dependencies for root, `backend/`, `frontend/`, and `biometrics_service/`.
3. Copy `.env.example` to `.env` and configure local database credentials.
4. Run `npx prisma generate && npx prisma db push` inside `backend/`.

## 3. Coding Standards &amp; Testing

- **Backend:** Run `npm run lint`, `npm run format`, and `npm test` inside `backend/`.
- **Frontend:** Run `npm run lint` and `npm test` inside `frontend/`.
- **Commits:** Use clear, descriptive commit messages (e.g., `feat: ...`, `fix: ...`, `docs: ...`).

## 4. Pull Request Process

1. Create a feature branch from `main` or `theoriongd`.
2. Ensure all tests and linters pass.
3. Update relevant documentation if APIs, schemas, or workflows change.
4. Open a Pull Request describing the change and verification steps.
