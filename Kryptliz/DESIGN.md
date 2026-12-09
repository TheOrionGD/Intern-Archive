# UI/UX Design Documentation — Kryptliz

## 1. Design Philosophy and Principles

Kryptliz follows a clean, focused, security-first visual language across both sub-projects:
- **Clarity under pressure:** Immediate visual feedback for password strength (`Paskrypan`) and lab/quarantine status (`VigilCage`).
- **Zero-clutter DHTML interfaces:** Native HTML5, CSS3, and vanilla JavaScript without heavy frontend frameworks.

## 2. Colour Palette and Typography

| Token | Hex | Usage |
|---|---|---|
| Primary Gold | `#C9A227` | Borders, badges, primary accents |
| Warm Gold | `#D4AF77` | Technology badges and highlights |
| Silver | `#C0C0C0` | Status badges and secondary surfaces |
| Dark Slate | `#414A4C` | Header backgrounds and dark containers |

Both [Paskrypan/DESIGN.md](Paskrypan/DESIGN.md) and [VigilCage/DESIGN.md](VigilCage/DESIGN.md) document their respective component-level styling.

## 3. Layout and Navigation

- **Paskrypan:** Landing page (`Paskrypan/index.html`) linking to the interactive analyzer/generator (`Paskrypan/src/app.html`), styled with `src/landing.css` and `src/style.css`.
- **VigilCage:** Single-page local DHTML/JS web console (`VigilCage/web/index.html`) served at `http://127.0.0.1:8080` by `VigilCage/src/gui_server.py`.

## 4. Visual Assets

- `Paskrypan/assets/documentation/project-banner.svg`
- `Paskrypan/assets/logo.png`
- `VigilCage/assets/documentation/project-banner.svg`

## 5. Known UI/UX Limitations

- `VigilCage/web/index.html` is designed for local desktop browser access during VM lab exercises rather than mobile viewports.
