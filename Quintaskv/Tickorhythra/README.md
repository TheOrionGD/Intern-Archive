<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Tickorhythra</strong></h1>
      <p align="center">
        <em>Precision Multi-Tab Chronometer, Stopwatch &amp; Pomodoro Focus Timer</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="logo.png" alt="Tickorhythra — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](../LICENSE)
  [![Status](https://img.shields.io/badge/Status-Implemented-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-HTML5%20%7C%20CSS3%20%7C%20JavaScript-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A zero-dependency, offline-capable stopwatch, countdown timer, and Pomodoro focus utility with Web Audio sound synthesis, keyboard shortcuts, and CSV lap export.</strong>
</p>

---

## 1. Project Title and Tagline

### Tickorhythra

Tickorhythra is a precision browser-based chronometer and productivity timer built during the Prodigy InfoTech Web Development Internship. It combines a centisecond stopwatch with lap tracking, a countdown timer, and a Pomodoro focus/break timer inside a dark glassmorphic UI, powered by `performance.now()` monotonic timing, `requestAnimationFrame`, and synthesized Web Audio alerts.

**Tagline:** Clockwork-precise timing and focus sessions, 100% in your browser.

| Project information | Details |
|---|---|
| Project name | Tickorhythra |
| Project category | Web Application (Client-Side Productivity Utility) |
| Primary domain | Time Tracking, Stopwatch &amp; Pomodoro Focus |
| Development status | Implemented (Static Client-Side Utility) |
| Primary language | JavaScript (ES6+), HTML5, CSS3 |
| Main framework | Vanilla DHTML, Web Audio API |
| Repository | `p:\intern\Quintaskv\Tickorhythra` |
| License | MIT License |

### Project identity

Unlike basic `setInterval` web timers that drift when browser tabs are backgrounded, Tickorhythra calculates elapsed time using `performance.now()` and `requestAnimationFrame`, catching up accurately when a tab regains focus. All tick, click, and alarm sounds are synthesized locally via the Web Audio API, and lap records can be exported directly to CSV.

The primary objective is to provide a fast, distraction-free, privacy-first timing utility that works offline.

The repository represents a **static client-side web application** (`index.html`, `style.css`, `main.js`, `logo.png`).

### Project objectives

1. Maintain sub-millisecond timing accuracy using `performance.now()` and `requestAnimationFrame`.
2. Synthesize custom tick, click, and alarm sounds locally via the Web Audio API.
3. Support full keyboard navigation (`Space`, `L`, `R`, `T`) and mobile bottom-sheet modals.
4. Export stopwatch lap times to CSV client-side without any server.

---

## 2. Visual Showcase

### Primary application preview

![Primary application preview](logo.png)

*Figure 1: Official Tickorhythra project logo (`logo.png`).*

### Additional visual references

> Note: No static screenshot files (`assets/documentation/screenshots/`) are committed in `Tickorhythra/`. Open `index.html` in a browser to view the live chronometer interface.

### Architecture preview

```mermaid
flowchart LR
    UI["index.html + style.css\n(Dark Glassmorphic UI)"] --> JS["main.js\n(performance.now() + rAF Loop)"]
    JS --> AUDIO["Web Audio API\n(Synthesized Ticks &amp; Alarms)"]
    JS --> LS["Browser localStorage\n(Preferences &amp; Pomodoro Settings)"]
    JS --> CSV["Client-Side CSV Export"]
```

*Figure 2: Client-side architecture connecting the UI, `performance.now()` timing loop, Web Audio synthesizer, `localStorage`, and CSV export.*

### Visual asset information

- Main interface: Dark glassmorphic dashboard (`backdrop-filter: blur(25px)`) with circular SVG progress rings and ambient glow states (cyan for stopwatch, emerald for break, coral orange for focus).
- Navigation: Multi-tab switcher (`T` key or click) between Stopwatch, Timer, and Pomodoro modes.
- Primary workflow: Select mode -> start/pause (`Space`) -> record laps (`L`) -> export CSV or reset (`R`).
- Responsive behavior: Adapts from desktop 4K monitors down to 320px mobile viewports with touch-friendly bottom-sheet modals.
- Design characteristics: Tabular-num monospace digits (`JetBrains Mono`) so ticking numbers never cause layout jitter.

---

## 3. About the Project

### Project overview

Tickorhythra was built to replace bloated, ad-heavy online timers with a clean, offline-capable utility that respects user privacy and maintains accurate timing even when tabs are minimized.

### Problem statement

Typical web timers suffer from:
- Timer drift caused by browser background-tab throttling of `setInterval`.
- External audio file dependencies that fail offline.
- Layout jitter when digits change width.

### Proposed solution

Tickorhythra implements:
- **Monotonic Timing (`main.js`):** Uses `performance.now()` deltas + `requestAnimationFrame`.
- **Web Audio Synthesizer:** Generates ticks, clicks, and alarms on the fly.
- **Client-Side CSV Export:** Encodes lap tables into downloadable `.csv` files.
- **Local Preferences:** Saves Pomodoro durations and volume in `localStorage`.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Students &amp; Professionals | Distraction-free focus sessions | Pomodoro mode &amp; keyboard shortcuts |
| Athletes &amp; Testers | Accurate lap timing &amp; export | Centisecond stopwatch &amp; CSV export |

### Project scope

**Included in the current implementation**

- Stopwatch with centiseconds, lap table, and CSV export.
- Countdown timer and Pomodoro focus/break modes.
- Web Audio synthesizer with lazy `AudioContext` activation.
- Keyboard shortcuts (`Space`, `L`, `R`, `T`).

**Partially implemented**

- PWA offline service worker (not yet registered).

**Outside the current implementation**

- Backend sync or user accounts.
- Automated test suite.

### Current implementation status

All three timing modes, Web Audio synthesis, keyboard shortcuts, `localStorage` settings, and CSV export are implemented and ready to use in any modern browser.

---

## 4. Why This Project Matters

### Practical problem

Browser engines throttle inactive tabs to 1 tick per second or pause them, breaking naive `setInterval` stopwatches and Pomodoro timers.

### Existing challenges

1. **Background Throttling:** `setInterval` drifts when a tab is hidden.
2. **Autoplay Restrictions:** Browsers block `AudioContext` before user interaction.
3. **Digit Jitter:** Proportional fonts shift horizontally as numbers tick.

### Project approach

Uses `performance.now()` delta calculations, lazy `AudioContext.resume()` on first user gesture, and `tabular-nums` monospace typography.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Accuracy | Zero drift on tab switch | `performance.now()` in `main.js` |
| Offline Audio | No MP3/WAV requests | Web Audio API in `main.js` |
| Privacy | Zero tracking or servers | `localStorage` only |

### Limitations and practical considerations

- Audio requires at least one click or key press to unlock `AudioContext`.

---

## 5. Key Features

### Feature 01 — Monotonic Stopwatch, Timer &amp; Pomodoro

**Purpose:** Provide accurate timing across three productivity modes.

**Description:** Calculates elapsed time from `performance.now()` timestamps and renders smooth 60fps SVG progress rings.

**How it works:**

1. User starts a timer (`Space` or button).
2. `main.js` records the start timestamp via `performance.now()`.
3. `requestAnimationFrame` updates the display and SVG ring every frame.

**Technical implementation:** `main.js`, `index.html`.

**User benefit:** Accurate timing even if the tab is minimized.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — Web Audio Synthesizer &amp; Consent Activation

**Purpose:** Deliver crisp sound feedback without external audio files.

**Description:** Lazily initializes `AudioContext` on the first user click/key press and synthesizes ticks, clicks, and completion alarms.

**How it works:**

1. First user interaction resumes `AudioContext`.
2. Timer events trigger oscillator nodes in `main.js`.

**Technical implementation:** `main.js` (Web Audio API).

**User benefit:** Instant, offline-ready audio alerts.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 03 — Keyboard Shortcuts &amp; CSV Lap Export

**Purpose:** Speed up workflow and allow external analysis of lap times.

**Description:** Supports `Space` (start/pause), `L` (lap), `R` (reset), `T` (switch tab), and one-click CSV download of lap records.

**How it works:**

1. Global keydown listener maps shortcuts to timer actions.
2. Export builds a CSV data URI and triggers a browser download.

**Technical implementation:** `main.js`.

**User benefit:** Fast hands-free control and portable lap data.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Stopwatch, Timer, Pomodoro | `main.js`, `index.html` | Implemented | `performance.now()` + `rAF` |
| Web Audio Synth | `main.js` | Implemented | Lazy `AudioContext` |
| CSV Lap Export | `main.js` | Implemented | Data URI download |
| Responsive Glass UI | `style.css` | Implemented | Mobile bottom-sheet modals |

### Supporting capabilities

- `localStorage` persistence for volume and Pomodoro durations.

---

## 6. How It Works

### System execution overview

`index.html` loads `style.css` and `main.js`. `main.js` restores saved preferences from `localStorage`, binds keyboard and button listeners, and drives the active timer via `requestAnimationFrame`.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Open index.html"] --> B["Load Preferences from localStorage"]
    B --> C["User Starts Timer (Space / Click)"]
    C --> D["Unlock AudioContext &amp; Record performance.now()"]
    D --> E["requestAnimationFrame Loop Updates Display &amp; SVG"]
    E --> F["Lap (L) -> Table / CSV Export | Complete -> Web Audio Alarm"]
```

### Request processing

1. **Input:** Button clicks or keyboard shortcuts (`Space`, `L`, `R`, `T`).
2. **Validation:** Guards against invalid countdown durations.
3. **Processing:** `main.js` computes time deltas and updates SVG/DOM.
4. **Persistence:** `localStorage` saves user settings.
5. **Response:** Visual timer updates, synthesized audio, or CSV download.
6. **Error handling:** Resumes suspended `AudioContext` safely.

### Component interaction

`index.html`, `style.css`, and `main.js` run entirely in the browser.

### Data lifecycle

Settings are stored in `localStorage`; lap records live in memory and can be exported to CSV.

### Failure handling

If `AudioContext` is suspended, `main.js` calls `.resume()` on the next user gesture.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | HTML5, CSS3, JavaScript | ES6+ | UI, styling, timing logic |
| Frontend | Vanilla DHTML | — | Zero-dependency utility |
| Backend | None | — | Client-side only |
| Database | Browser `localStorage` | — | Settings persistence |
| Authentication | None | — | Local utility |
| API | Web Audio API, `performance.now()` | Browser native | Sound &amp; monotonic timing |
| Testing | None | — | Manual browser testing |
| Deployment | Static files | — | Open `index.html` |

### Programming languages

- **HTML5, CSS3, JavaScript (ES6+)**.

### Frontend technologies

Vanilla DOM, SVG progress rings, CSS Grid/Flexbox, `backdrop-filter` glassmorphism.

### Backend technologies

None.

### Database and storage

Browser `localStorage`.

### External integrations

Google Fonts (`Outfit`, `JetBrains Mono`) if linked; zero other external dependencies.

### Development and build tools

No bundler or package manager required.

---

## 8. Application Preview

### Interface overview

Centered glassmorphic chronometer with mode tabs, circular SVG progress ring, large monospace digits, control buttons, and lap table.

### Chronometer &amp; Focus Modes

![Interface preview](logo.png)

**Purpose:** Track elapsed time, countdowns, and Pomodoro focus/break intervals.

**Main elements:**
- Mode tabs (Stopwatch, Timer, Pomodoro)
- SVG progress ring &amp; `tabular-nums` display
- Start/Pause, Lap, Reset, and Export CSV controls

**User interaction:** Click buttons or use `Space`, `L`, `R`, `T` shortcuts.

### Responsive behavior

Scales from 320px mobile screens (with bottom-sheet modals) to 4K desktops.

### Non-visual project preview

Open `p:\intern\Quintaskv\Tickorhythra\index.html` in any modern browser.

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern Web Browser | Chrome, Edge, Firefox, or Safari | Run HTML5, Web Audio, and `performance.now()` |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Quintaskv.git
cd Quintaskv/Tickorhythra
```

### Install dependencies

No dependencies required.

### Environment configuration

No `.env` file required.

### Database setup

No database setup required.

### Start the development environment

Open `index.html` in your browser.

### Build the application

No build step required.

### Run tests

No automated test suite is configured.

### Verify installation

Open `index.html`, press `Space` to start the stopwatch, `L` to record a lap, and `R` to reset.

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| No sound | Browser blocked audio before interaction | Click any button or press `Space` |

---

## 10. How to Use

### Initial access

Open `index.html` in a browser.

### Authentication workflow

No login required.

### Main application workflow

1. Press `T` or click a tab to choose Stopwatch, Timer, or Pomodoro.
2. Press `Space` to start or pause.
3. Press `L` to record a lap (Stopwatch mode).
4. Click Export CSV to download lap times, or press `R` to reset.

### Stopwatch &amp; CSV Export

**Purpose:** Measure split times and export them.

**Instructions:**
1. Start the stopwatch (`Space`).
2. Press `L` for each lap.
3. Click Export CSV.

**Expected output:** A `.csv` file downloads with your lap times.

**Error handling:** Export is disabled or empty if no laps are recorded.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Local User | Use all timer modes, configure settings, export CSV | Local browser only |

### Common usage scenarios

**Scenario 1 — Pomodoro Focus Session**

Switch to Pomodoro mode, start a 25-minute focus block, and hear the synthesized alarm when it finishes.

### Ending a session

Close the browser tab; your settings remain saved in `localStorage`.

---

## 11. Project Highlights

### Engineering highlights

- **Drift-Free Timing:** `performance.now()` + `requestAnimationFrame` instead of `setInterval`.
- **Zero-Asset Audio:** Web Audio API synthesizer with lazy `AudioContext` unlock.
- **Client-Side CSV:** Instant spreadsheet export with no backend.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| `performance.now()` | Prevent background tab drift | Accurate catch-up on tab focus |
| Web Audio API | Offline-first sound | Requires user gesture to start |

### Distinctive capabilities

Combines hardware-accelerated glassmorphism, `tabular-nums` stability, and synthesized audio in a tiny static footprint.

### Engineering challenges

Solved browser background-tab throttling and `AudioContext` autoplay restrictions.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| Timing &amp; Modes | Implemented | Stopwatch, Timer, Pomodoro |
| Audio &amp; Export | Implemented | Web Audio + CSV |

---

## 12. Technical Overview

### Project structure

```text
Tickorhythra/
├── index.html
├── style.css
├── main.js
├── logo.png
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `index.html` | Chronometer markup &amp; SVG rings | Root |
| `style.css` | Dark glassmorphic theme &amp; mobile sheets | Root |
| `main.js` | Timing loop, Web Audio, shortcuts, CSV | Root |

### Internal architecture

Single-page static utility driven by `main.js`.

### Data flow

User input -> `main.js` -> `performance.now()` / `localStorage` -> DOM/SVG/Audio.

### API interaction

Browser Web Audio API and `performance.now()`.

### Database interaction

`localStorage` for user preferences.

### State and processing

Managed in `main.js` with `requestAnimationFrame`.

### Configuration management

Saved in `localStorage`.

### Important implementation constraints

- Single-tab local execution.

---

## 13. Security and Reliability

### Authentication

None required.

### Authorization

Not applicable.

### Input validation

Numeric bounds on timer inputs in `main.js`.

### Secret management

No secrets used.

### Data protection

All data stays in the user's browser.

### Error handling

Safe `AudioContext.resume()` handling.

### Dependency security

Zero third-party npm dependencies.

### Reliability considerations

Works offline once loaded.

### Known limitations

- No PWA service worker yet.

---

## 14. Testing and Deployment

### Testing strategy

Manual testing across desktop and mobile browsers.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| Timing, Audio &amp; CSV | Manual browser test | All 3 modes &amp; shortcuts | Verified |

### Execute tests

No automated test command configured.

### Build verification

No build step required.

### CI/CD

None configured.

### Deployment architecture

Static hosting (GitHub Pages).

### Deployment procedure

1. Upload `Tickorhythra/` to any static host.
2. Serve `index.html`.

### Operational verification

Open `index.html` and test `Space`, `L`, `R`, `T` shortcuts.

### Deployment limitations

None.

---

## 15. Future Improvements

### Planned technical improvements

1. **PWA Service Worker:** Enable full offline installation.
2. **Multi-Timer Stacking:** Run multiple countdowns in parallel.

### Architecture improvements

Modularize `main.js` into separate mode controllers.

### Feature improvements

Add custom alarm tone selection.

### Testing improvements

Add automated Playwright tests for timer accuracy and CSV export.

### Security improvements

Add CSP headers when hosted.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| Vanilla JavaScript | `performance.now()`, `rAF`, Web Audio, CSV | `main.js` |
| CSS3 | Glassmorphism, `tabular-nums`, mobile sheets | `style.css` |
| HTML5 | Semantic structure &amp; SVG rings | `index.html` |

### Engineering skills

- High-precision browser timing and zero-dependency audio synthesis.

### Problem-solving

Eliminated `setInterval` drift and `AudioContext` autoplay errors.

### Practical development experience

Completed as part of the Prodigy InfoTech Web Development Internship (August – September 2024).

---

## 17. Author Profile

### Project author

**Godfrey T R (TheOrionGD)**

Designed and built Tickorhythra during the Prodigy InfoTech Web Development Internship.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

Full design and implementation of `index.html`, `style.css`, and `main.js`.

### Repository contributors

- **TheOrionGD** — Creator and maintainer.

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See the [LICENSE](../LICENSE) file for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| None | Zero external runtime dependencies | — |

### Assets and references

- `logo.png` — Project logo.

### Final note

Tickorhythra is a complete, offline-capable precision chronometer and Pomodoro timer ready for immediate browser use.

---

<p align="center">
  <sub>Powered by HTML5, CSS3 &amp; JavaScript · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Tickorhythra</sub>
</p>
