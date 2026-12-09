# UI/UX Design Documentation — VigilCage

## 1. Design Philosophy & Principles
- **Clarity & High Contrast:** Surface live process status, active logs, quarantined artifacts, and audit entries on a single screen without clutter.
- **Honest State:** No simulated or offline demo data; if the backend is unreachable, the UI explicitly reports `[error] Backend unreachable`.

## 2. Colour Palette & Typography
The interface uses a **50% Silver / 40% Gold / 10% Grey** ratio defined in `web/index.html` (`:root`):
- **Silver (50%):** `#d4d8dd` (`--bg`), `#c4c9cf` (`--bg-2`), `#e5e8ec` (`--card`), `#dcdfe4` (`--card-2`)
- **Gold (40%):** `#d4af37` (`--accent`, `--border`), `#b8962e` (`--accent-2`), `#9e7e1b` (`--ok`)
- **Grey (10%):** `#2f353d` (`--text`), `#5a626e` (`--muted`)
- **Typography:** System sans-serif stack (`system-ui, -apple-system, Segoe UI, Roboto, sans-serif`).

## 3. Layout, Navigation & Components
- **Responsive Grid:** CSS Grid (`repeat(auto-fit, minmax(260px, 1fr))`) for status, active logs, and quarantined files.
- **Controls:** Action buttons for **Start Capture (30s)**, **Run Remediation**, **Run Full Verification**, **Type Test String**, and **Refresh**.
- **Polling:** Automatic `/api/status` refresh every 2 seconds while on the home screen.

## 4. Visual Assets
- Project banner: [assets/documentation/project-banner.svg](assets/documentation/project-banner.svg)

## 5. Known UI/UX Limitations
- Binds to `127.0.0.1:8080` without authentication (intended for single-user local VM use).
- No dedicated UI form yet for custom `--seconds` or `--bytes` parameters.

## 6. Related Documentation
- [README.md](README.md) · [USER_FLOW.md](USER_FLOW.md)
