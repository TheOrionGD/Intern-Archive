<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Arcadynovexa</strong></h1>
      <p align="center">
        <em>Zero-Dependency Local-Multiplayer Strategy &amp; Skill Arcade Portal</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="../LOGO.png" alt="Arcadynovexa — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](../LICENSE)
  [![Status](https://img.shields.io/badge/Status-Implemented-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-HTML5%20%7C%20CSS3%20%7C%20JavaScript-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A lightweight, zero-dependency local-multiplayer arcade featuring 6 strategy, reflex, memory, and speed-typing arenas with synthesized Web Audio and HTML5 Canvas effects.</strong>
</p>

---

## 1. Project Title and Tagline

### Arcadynovexa

Arcadynovexa is a self-contained, local-multiplayer web arcade built during the Prodigy InfoTech Web Development Internship. It expands a classic Tic-Tac-Toe assignment into six distinct game arenas—Tic-Tac-Toe (`ttt.html`), Dots &amp; Boxes (`dots.html`), Dice (`dice.html`), Maze (`maze.html`), Reflex (`reflex.html`), and Time Attack (`time_attack.html`)—styled in a cyberpunk retro-synth theme with synthesized Web Audio sound effects and HTML5 Canvas particle celebrations.

**Tagline:** Six local-multiplayer arcade arenas with zero dependencies and instant browser play.

| Project information | Details |
|---|---|
| Project name | Arcadynovexa |
| Project category | Web Application (Static Multi-Page Arcade) |
| Primary domain | Local-Multiplayer Browser Gaming |
| Development status | Implemented (Static Client-Side Prototype) |
| Primary language | JavaScript (ES6+), HTML5, CSS3 |
| Main framework | Vanilla DHTML, Web Audio API, HTML5 Canvas |
| Repository | `p:\intern\Quintaskv\Arcadynovexa` |
| License | MIT License |

### Project identity

Arcadynovexa runs entirely in the browser without external frameworks, backend servers, or audio/image asset downloads. It shares player profiles, custom colors, and round state across separate HTML pages using `sessionStorage`, and generates all sound effects programmatically via the Web Audio API (`AudioSynthesizer` in `script/common.js`).

The primary objective is to deliver immediate, offline-capable local multiplayer gaming for 2 to 8 players on a single device.

The repository represents a **static multi-page web application** (`client/`, `script/`, `style/`).

### Project objectives

1. Provide six playable local-multiplayer mini-games in a unified retro-synth cyberpunk interface.
2. Share player names, colors, and round configurations across pages using `sessionStorage`.
3. Synthesize all UI and game sound effects in real time using the Web Audio API.
4. Render celebratory particle effects using HTML5 Canvas (`ParticleSystem`).

---

## 2. Visual Showcase

### Primary application preview

> Note: No static screenshot files (`assets/documentation/screenshots/`) are committed in `Arcadynovexa/`. Open `client/index.html` in a browser to view the live landing page and game arenas.

### Additional visual references

| Preview | Description |
|---|---|
| `client/index.html` | Cyberpunk retro-synth landing page |
| `client/setup.html` | Player count, names, colors, and game selection screen |
| `client/ttt.html`, `dots.html`, `dice.html`, `maze.html`, `reflex.html`, `time_attack.html` | The six playable game arenas |

### Architecture preview

```mermaid
flowchart LR
    LAND["client/index.html"] --> SETUP["client/setup.html"]
    SETUP -->|sessionStorage| ARENA["6 Game Arenas\n(client/*.html)"]
    ARENA --> COMMON["script/common.js\n(AudioSynthesizer &amp; ParticleSystem)"]
    ARENA --> THEME["style/common.css\n(CSS Variables &amp; Neon Theme)"]
```

*Figure 2: Multi-page client-side architecture sharing state via `sessionStorage` and common utilities.*

### Visual asset information

- Main interface: Cyberpunk retro-synth dark theme with scanline gradients, neon box-shadow glows, and CSS variable theming.
- Navigation: Landing page (`index.html`) -> Player &amp; Game Setup (`setup.html`) -> Active Game Arena.
- Primary workflow: Configure 2–8 players -> launch an arena -> play turns -> view winner &amp; canvas confetti.
- Responsive behavior: CSS Grid/Flexbox layouts scaling from 3x3 to 8x8 grids across desktop and mobile screens.
- Design characteristics: Shared `style/common.css` tokens with per-arena stylesheets in `style/`.

---

## 3. About the Project

### Project overview

Arcadynovexa was created to bring back the immediacy of local multiplayer games without accounts, trackers, or heavy frameworks. Each game lives in its own modular HTML/CSS/JS trio while sharing `script/common.js` and `style/common.css`.

### Problem statement

Casual web games often require:
- Internet connections, accounts, and external servers just to play locally with friends.
- Heavy frameworks or large MP3/WAV downloads that slow down page loads.

### Proposed solution

Arcadynovexa provides:
- **Modular Arenas:** Six independent HTML/CSS/JS games.
- **Shared State:** `sessionStorage` passes player configurations seamlessly between pages.
- **Synthesized Audio:** Web Audio API oscillators generate clicks, fanfare, and alerts on the fly.
- **Canvas Particles:** `ParticleSystem` renders confetti celebrations on win states.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Friends &amp; Local Players | Quick 2–8 player games on one screen | `setup.html` &amp; 6 game arenas |
| Students &amp; Developers | Study zero-dependency JS/Canvas/Audio | `script/common.js` &amp; arena scripts |

### Project scope

**Included in the current implementation**

- Landing page (`client/index.html`) and setup page (`client/setup.html`).
- Six playable arenas: Tic-Tac-Toe, Dots &amp; Boxes, Dice, Maze, Reflex, and Time Attack.
- `AudioSynthesizer` (Web Audio API) and `ParticleSystem` (HTML5 Canvas) in `script/common.js`.

**Partially implemented**

- Persistent cross-session leaderboard (currently uses `sessionStorage` per tab).

**Outside the current implementation**

- Online/WebRTC multiplayer across different devices.
- Backend database or user accounts.

### Current implementation status

All six game arenas, the setup flow, synthesized audio, and canvas effects are implemented and playable directly in a modern browser.

---

## 4. Why This Project Matters

### Practical problem

Building multi-page, multi-player web games without a backend or framework requires careful state sharing, input locking, and lightweight media generation.

### Existing challenges

1. **Cross-Page State:** Sharing player names, colors, and scores across separate HTML files without a server.
2. **Audio Overhead:** Avoiding external MP3/WAV files while still delivering responsive sound effects.
3. **Input Race Conditions:** Preventing double-click or rapid-keystroke bugs during turn transitions.

### Project approach

Uses `sessionStorage` for JSON state transfer, Web Audio API oscillators for zero-asset sound synthesis, and strict input locking during turn transitions.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Performance | Instant load, zero external assets | `client/`, `script/`, `style/` |
| Privacy | 100% local in-browser state | `sessionStorage` |
| Maintainability | Clean per-game file separation | `script/*.js`, `style/*.css` |

### Limitations and practical considerations

- State is stored in `sessionStorage`, so closing the browser tab resets player setup.
- Audio requires an initial user click/tap due to browser autoplay policies.

---

## 5. Key Features

### Feature 01 — Six Local-Multiplayer Arenas

**Purpose:** Offer variety across strategy, reflex, memory, and typing genres.

**Description:** Includes Tic-Tac-Toe (`ttt.html`), Dots &amp; Boxes (`dots.html`), Dice (`dice.html`), Maze (`maze.html`), Reflex (`reflex.html`), and Time Attack (`time_attack.html`).

**How it works:**

1. Players configure names, colors, and game mode in `setup.html`.
2. `setup.js` saves the configuration to `sessionStorage` and navigates to the chosen arena.
3. The arena script reads `sessionStorage` and runs the game loop.

**Technical implementation:** `client/*.html`, `script/*.js`, `style/*.css`.

**User benefit:** Six distinct games in one lightweight portal.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — Real-Time Web Audio Synthesizer

**Purpose:** Provide tactile retro sound effects without audio file downloads.

**Description:** `AudioSynthesizer` in `script/common.js` uses Web Audio API oscillators and ADSR envelopes to generate clicks, ticks, rolls, alerts, and victory fanfares.

**How it works:**

1. User interaction initializes/resumes `AudioContext`.
2. Game events call synthesizer methods in `script/common.js`.
3. Oscillators generate tones in real time.

**Technical implementation:** `script/common.js` (`AudioSynthesizer`).

**User benefit:** Zero network overhead and instant audio feedback.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 03 — HTML5 Canvas Particle System

**Purpose:** Celebrate wins with smooth visual feedback.

**Description:** `ParticleSystem` draws animated confetti particles on an overlay HTML5 Canvas using `requestAnimationFrame`.

**How it works:**

1. A player wins a round.
2. The arena triggers `ParticleSystem` with player colors.
3. Canvas animates particles smoothly at 60fps.

**Technical implementation:** `script/common.js` (`ParticleSystem`).

**User benefit:** Engaging arcade-style victory feedback.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Landing &amp; Setup | `client/index.html`, `setup.html` | Implemented | `script/landing.js`, `setup.js` |
| 6 Game Arenas | `client/*.html` | Implemented | `script/ttt.js`, `dots.js`, `dice.js`, `maze.js`, `reflex.js`, `time_attack.js` |
| Audio &amp; Particles | `script/common.js` | Implemented | `AudioSynthesizer`, `ParticleSystem` |

### Supporting capabilities

- In-game "SYSTEM TIP" bar explaining controls.
- Dynamic CSS variable theming for player colors.

---

## 6. How It Works

### System execution overview

Users start at `client/index.html`, proceed to `client/setup.html` to configure players, and launch any of the six arenas. Each arena loads `style/common.css` and `script/common.js` alongside its own stylesheet and script.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Open client/index.html"] --> B["Navigate to client/setup.html"]
    B --> C["Save Players &amp; Settings to sessionStorage"]
    C --> D["Load Selected Arena (client/*.html)"]
    D --> E["Play Turns &amp; Trigger AudioSynthesizer"]
    E --> F["Win State -> ParticleSystem Confetti"]
```

### Request processing

1. **Input:** Mouse clicks, keyboard typing (`time_attack.html`), and setup forms.
2. **Validation:** Turn-lock guards prevent invalid or duplicate moves.
3. **Processing:** Arena-specific JS modules update board/score state.
4. **Persistence:** `sessionStorage` preserves player setup across page navigations.
5. **Response:** DOM updates, synthesized audio, and canvas particles.
6. **Error handling:** Input locks ignore rapid double-clicks during transitions.

### Component interaction

`client/*.html` pages are independent documents linked by navigation and `sessionStorage`, sharing `script/common.js` and `style/common.css`.

### Data lifecycle

Created in `setup.html`, stored in `sessionStorage`, read by arena scripts, and cleared when the browser tab closes.

### Failure handling

If an arena is opened directly without visiting `setup.html`, default player settings are used.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | HTML5, CSS3, JavaScript | ES6+ | Markup, styling, and game logic |
| Frontend | Vanilla DHTML | — | Zero-dependency multi-page UI |
| Backend | None | — | Client-side only |
| Database | Browser `sessionStorage` | — | Cross-page state sharing |
| Authentication | None | — | Local multiplayer |
| API | Web Audio API, Canvas API | Browser native | Sound synthesis &amp; particles |
| Testing | None | — | Manual browser testing |
| Deployment | Static files | — | Open `client/index.html` |

### Programming languages

- **HTML5, CSS3, JavaScript (ES6+)** for all UI, theming, and game mechanics.

### Frontend technologies

Vanilla DOM APIs, CSS custom properties, HTML5 Canvas, and Web Audio API.

### Backend technologies

None.

### Database and storage

Browser `sessionStorage`.

### External integrations

None (zero external runtime dependencies).

### Development and build tools

No bundler or package manager required.

---

## 8. Application Preview

### Interface overview

The portal consists of a landing page, a player/game setup screen, and six themed game arenas.

### Setup &amp; Game Arenas

**Purpose:** Configure 2–8 players and play six local-multiplayer games.

**Main elements:**
- Player name &amp; color pickers (`setup.html`)
- Game board / arena canvas
- Scoreboard and "SYSTEM TIP" footer

**User interaction:** Click, tap, or type depending on the selected arena.

### Responsive behavior

Grids and turn indicators adapt to desktop and mobile viewports.

### Non-visual project preview

Open `p:\intern\Quintaskv\Arcadynovexa\client\index.html` in any modern browser.

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern Web Browser | Chrome, Edge, Firefox, or Safari | Run HTML5, Canvas, and Web Audio |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Quintaskv.git
cd Quintaskv/Arcadynovexa
```

### Install dependencies

No dependencies required.

### Environment configuration

No `.env` file required.

### Database setup

No database setup required.

### Start the development environment

Open `client/index.html` in your browser.

### Build the application

No build step required.

### Run tests

No automated test suite is configured.

### Verify installation

Open `client/index.html`, click through to `setup.html`, configure 2 players, and launch Tic-Tac-Toe (`ttt.html`).

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| No sound | Browser blocked AudioContext before interaction | Click anywhere on the page to enable audio |
| Missing player names | Opened arena directly without `setup.html` | Start from `client/setup.html` |

---

## 10. How to Use

### Initial access

Open `client/index.html` in a browser.

### Authentication workflow

No login required.

### Main application workflow

1. Open `client/index.html` and click Play.
2. In `client/setup.html`, choose 2–8 players, names, colors, and a game.
3. Play turns in the selected arena.
4. Celebrate victory with synthesized fanfare and confetti.

### Game Arenas

**Purpose:** Play local-multiplayer strategy, reflex, or typing games.

**Instructions:**
1. Follow the on-screen "SYSTEM TIP" for the active arena.
2. Take turns on the same device.
3. View the winner modal at the end of the round.

**Expected output:** Updated scores, sound effects, and confetti on win.

**Error handling:** Invalid moves are ignored by turn-lock guards.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Local Players | Configure setup, play all 6 arenas | Single-device `sessionStorage` only |

### Common usage scenarios

**Scenario 1 — Two-Player Tic-Tac-Toe**

Configure 2 players in `setup.html`, select Tic-Tac-Toe, and play a round.

**Scenario 2 — Speed Typing Battle**

Select Time Attack (`time_attack.html`) and compete on typing speed.

### Ending a session

Close the browser tab; `sessionStorage` clears automatically.

---

## 11. Project Highlights

### Engineering highlights

- **Zero-Dependency Audio:** Custom `AudioSynthesizer` using Web Audio API.
- **Modular Multi-Page Design:** Clean separation across `client/`, `script/`, and `style/`.
- **60fps Canvas Confetti:** Custom `ParticleSystem` in `script/common.js`.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| `sessionStorage` | Share setup across HTML pages | Resets when tab closes |
| Web Audio API | Avoid MP3/WAV asset loading | Requires user gesture to unlock |
| Vanilla JS | Zero build tooling | Fast, portable static files |

### Distinctive capabilities

Six complete local-multiplayer games with synthesized audio and canvas effects in pure vanilla web technologies.

### Engineering challenges

Solved double-click overlay glitches in `time_attack.html` and dynamic grid scaling for 2–8 players.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| 6 Game Arenas | Implemented | All playable in browser |
| Audio &amp; Particles | Implemented | `script/common.js` |
| Online Multiplayer | Not Implemented | Local-only |

---

## 12. Technical Overview

### Project structure

```text
Arcadynovexa/
├── client/          # index.html, setup.html, ttt.html, dots.html, dice.html, maze.html, reflex.html, time_attack.html
├── script/          # common.js, landing.js, setup.js, and per-game JS files
├── style/           # common.css, landing.css, setup.css, and per-game CSS files
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `client/` | HTML pages for landing, setup, and arenas | `client/*.html` |
| `script/common.js` | `AudioSynthesizer` &amp; `ParticleSystem` | `script/common.js` |
| `style/common.css` | Shared cyberpunk retro-synth theme | `style/common.css` |

### Internal architecture

Multi-page static architecture sharing common JS/CSS utilities and `sessionStorage`.

### Data flow

`setup.html` writes JSON to `sessionStorage` -> Arena JS reads JSON -> Updates DOM/Canvas/Audio.

### API interaction

Browser Web Audio API and HTML5 Canvas API only.

### Database interaction

None (`sessionStorage` only).

### State and processing

Managed per-page with `sessionStorage` for cross-page persistence.

### Configuration management

Configured via `setup.html` UI.

### Important implementation constraints

- Local-only multiplayer on one device.

---

## 13. Security and Reliability

### Authentication

None required.

### Authorization

Not applicable.

### Input validation

Turn-lock and form validation in `script/*.js`.

### Secret management

No secrets used.

### Data protection

All data stays in browser `sessionStorage`.

### Error handling

Graceful fallback to default settings if `sessionStorage` is empty.

### Dependency security

Zero third-party dependencies.

### Reliability considerations

Works offline once loaded.

### Known limitations

- `sessionStorage` clears on tab close.

---

## 14. Testing and Deployment

### Testing strategy

Manual browser testing across all 6 arenas.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| 6 Game Arenas | Manual browser test | Gameplay, audio, confetti | Verified |

### Execute tests

No automated test command configured.

### Build verification

No build step required.

### CI/CD

None configured.

### Deployment architecture

Static file hosting (e.g., GitHub Pages).

### Deployment procedure

1. Host `Arcadynovexa/` on any static server.
2. Point entry to `client/index.html`.

### Operational verification

Open `client/index.html` and launch any arena.

### Deployment limitations

Requires a modern browser with Web Audio and Canvas support.

---

## 15. Future Improvements

### Planned technical improvements

1. **WebRTC Multiplayer:** Enable peer-to-peer play across devices.
2. **Persistent Leaderboard:** Store high scores in `localStorage`.
3. **Synth Panel:** Let players customize Web Audio oscillator waveforms.

### Architecture improvements

Consolidate shared arena boilerplate into reusable ES modules.

### Feature improvements

Add more mini-game arenas.

### Testing improvements

Add automated Playwright tests for setup and game flows.

### Security improvements

Sanitize custom player names before rendering in DOM.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| Vanilla JavaScript | Game loops, state, Web Audio, Canvas | `script/*.js` |
| CSS3 | Retro-synth theme &amp; responsive grids | `style/*.css` |
| HTML5 | Multi-page semantic structure | `client/*.html` |

### Engineering skills

- Zero-dependency architecture and modular file organization.

### Problem-solving

Solved cross-page state sharing and real-time audio synthesis without external libraries.

### Practical development experience

Completed as part of the Prodigy InfoTech Web Development Internship (August – September 2024).

---

## 17. Author Profile

### Project author

**Godfrey T R (TheOrionGD)**

Designed and built Arcadynovexa during the Prodigy InfoTech Web Development Internship.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

Full design and implementation of `client/`, `script/`, and `style/`.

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

- `../LOGO.png` — Portfolio banner.

### Final note

Arcadynovexa is a complete, zero-dependency local-multiplayer arcade ready for instant browser play.

---

<p align="center">
  <sub>Powered by HTML5, CSS3 &amp; JavaScript · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Arcadynovexa</sub>
</p>
