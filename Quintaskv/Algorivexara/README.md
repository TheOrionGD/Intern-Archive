<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Algorivexara</strong></h1>
      <p align="center">
        <em>Interactive Coding Playground &amp; Skill Metrics Platform</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="logo.png" alt="Algorivexara — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](../LICENSE)
  [![Status](https://img.shields.io/badge/Status-Implemented-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-HTML5%20%7C%20CSS3%20%7C%20JavaScript-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A client-side, single-page coding challenge playground with a synchronized code editor, simulated compiler console, XP/level progression, and local leaderboard.</strong>
</p>

---

## 1. Project Title and Tagline

### Algorivexara

Algorivexara is an interactive, browser-based coding playground and skill metrics platform developed during the Prodigy InfoTech Web Development Internship. It provides a single-page environment where users can write, test, and submit algorithm solutions in JavaScript, Python, or C++ templates, earn experience points (XP), and track their progress on a local leaderboard—all without requiring a backend server.

**Tagline:** Practice algorithms, earn XP, and level up your coding skills in the browser.

| Project information | Details |
|---|---|
| Project name | Algorivexara |
| Project category | Web Application (Client-Side Single-Page App) |
| Primary domain | Coding Practice, Developer Education &amp; Gamified Learning |
| Development status | Implemented (Static Client-Side Prototype) |
| Primary language | JavaScript (ES6+), HTML5, CSS3 |
| Main framework | Vanilla DHTML (No external frameworks) |
| Repository | `p:\intern\Quintaskv\Algorivexara` |
| License | MIT License |

### Project identity

Algorivexara combines the structured problem-solving loop of coding challenge platforms with RPG-style progression (XP, levels, streaks, and activity heatmaps) inside a dark glassmorphic interface. Unlike server-backed judges, it runs entirely in the browser using `localStorage` for state persistence and a simulated promise-based execution console.

The primary objective is to give students and junior developers an immediate, zero-setup coding playground that feels engaging and responsive.

The repository represents a **static client-side web application** (`index.html`, `styles.css`, `script.js`, `logo.png`).

### Project objectives

1. Provide a distraction-free, dark-themed coding workspace with synchronized line numbers and language templates.
2. Gamify algorithm practice with XP rewards, level progression, streaks, and a local leaderboard.
3. Persist user profiles, submissions, and progress locally in the browser using `localStorage`.
4. Deliver a responsive layout that adapts from desktop sidebars to mobile top navigation.

---

## 2. Visual Showcase

### Primary application preview

![Primary application preview](logo.png)

*Figure 1: Official Algorivexara project logo (`logo.png`).*

### Additional visual references

> Note: No static screenshot files (`assets/documentation/screenshots/`) are committed in `Algorivexara/`. Open `index.html` in a browser to view the live interactive interface.

### Architecture preview

```mermaid
flowchart LR
    UI["index.html + styles.css\n(Dark Glassmorphic SPA)"] --> JS["script.js\n(State Machine &amp; Mock Runner)"]
    JS --> LS["Browser localStorage\n(XP, Submissions, Leaderboard)"]
```

*Figure 2: Client-side architecture connecting the SPA interface, JavaScript state machine, and browser `localStorage`.*

### Visual asset information

- Main interface: Dark-themed glassmorphic dashboard (`#080d1a`, `#0f1626`) with a collapsible icon sidebar and split editor/console workspace.
- Navigation: Collapsible sidebar (72px collapsed, 260px expanded on hover) on desktop; horizontal icon topbar on mobile (`< 768px`).
- Primary workflow: Select a challenge -> choose language template -> write code -> run/submit -> view console output and XP gain.
- Responsive behavior: CSS Grid and Flexbox layouts with mobile breakpoints and horizontal scroll wrappers for wide components.
- Design characteristics: Deep blue/purple dark mode, `backdrop-filter: blur(12px)` glass cards, neon accents, and Fira Code monospace console output.

---

## 3. About the Project

### Project overview

Algorivexara was built during the Prodigy InfoTech Web Development Internship to make practicing data structures and algorithms more engaging. Traditional coding platforms can feel clinical; Algorivexara wraps a code editor, simulated terminal, leaderboard, and community forum mockup into a unified single-page application.

### Problem statement

Beginners practicing algorithms often face:
- Heavy setup requirements or slow page reloads on traditional platforms.
- Lack of immediate visual feedback and motivational progression.
- Cluttered interfaces that waste screen space on smaller laptops or mobile devices.

### Proposed solution

Algorivexara delivers a self-contained SPA (`index.html`, `styles.css`, `script.js`):
- **Code Workspace:** Synchronized line-number gutter, language switcher (JavaScript, Python, C++), and starter templates.
- **Simulated Runner:** Promise-based mock compilation and stdout/stderr console output.
- **Gamification:** XP points, levels, activity heatmap, and local leaderboard.
- **Local Persistence:** All progress is saved in `localStorage` with instant reset on sign-out.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Students &amp; Beginners | Zero-setup coding practice | Browser-based editor with starter templates |
| Interns &amp; Learners | Motivation to practice daily | XP, levels, streaks, and activity heatmap |
| Reviewers &amp; Recruiters | Inspect frontend engineering | Clean vanilla HTML5/CSS3/JS SPA |

### Project scope

**Included in the current implementation**

- Single-page application with dashboard, code editor, leaderboard, and forum views.
- Synchronized line-number textarea and simulated terminal console.
- `localStorage` persistence for user state, XP, and submissions.

**Partially implemented**

- Code execution is simulated client-side rather than compiled on a remote server.
- Community forum is a local UI mockup.

**Outside the current implementation**

- Backend server, Docker sandboxed code execution, or real-time multi-user database.
- Automated test suite.

### Current implementation status

The static frontend (`index.html`, `styles.css`, `script.js`) is complete and runs directly in any modern browser without build steps.

---

## 4. Why This Project Matters

### Practical problem

Learning algorithms requires consistent daily practice, but high friction and uninspiring interfaces often discourage beginners.

### Existing challenges

1. **Setup Friction:** Local compilers and IDEs can be intimidating for newcomers.
2. **Line-Number Desync:** Custom web editors often suffer from misaligned line numbers when scrolling or wrapping text.
3. **No Backend:** Persisting user profiles, XP, and leaderboards without a database requires careful client-side state design.

### Project approach

Algorivexara uses pure HTML5, CSS3, and ES6 JavaScript to eliminate framework overhead, disables horizontal word-wrapping (`white-space: pre`) to keep line numbers synchronized on scroll, and isolates mock execution in promise-based functions.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Accessibility | Runs anywhere in a browser | `index.html`, `styles.css`, `script.js` |
| Engagement | Gamified XP and leaderboard loop | `script.js` state &amp; XP logic |
| Privacy | Data stays on the user's device | `localStorage` persistence |

### Limitations and practical considerations

- Code is not actually compiled or executed on a server; output is simulated.
- Progress is stored per-browser in `localStorage` and will clear if browser data is wiped.

---

## 5. Key Features

### Feature 01 — Synchronized Code Editor &amp; Language Templates

**Purpose:** Provide a clean, IDE-like coding area in the browser.

**Description:** Supports switching between JavaScript (`solution.js`), Python (`solution.py`), and C++ (`solution.cpp`) with automatic starter code and synchronized line numbers.

**How it works:**

1. User selects a language from the editor dropdown.
2. `script.js` updates the active filename tab and loads the starter template.
3. Typing or scrolling synchronizes `lineNumbers.scrollTop` with the code textarea.

**Technical implementation:** `index.html`, `styles.css`, `script.js`.

**User benefit:** Smooth, distraction-free code editing without external editor libraries.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — Simulated Compilation &amp; Terminal Console

**Purpose:** Give immediate feedback when running or submitting code.

**Description:** A bottom terminal panel styled with Fira Code displays simulated stdout/stderr logs and execution status.

**How it works:**

1. User clicks Run or Submit.
2. `script.js` runs a promise-based mock execution lifecycle.
3. Results and XP rewards are printed line-by-line to the console.

**Technical implementation:** `script.js` promise-based runner.

**User benefit:** Instant feedback loop without waiting for remote servers.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 03 — Gamified XP, Heatmap &amp; Local Leaderboard

**Purpose:** Motivate consistent practice through visible progress.

**Description:** Tracks solved challenges, awards XP, updates user levels, and ranks users on a local leaderboard.

**How it works:**

1. Successful submissions increment user XP in the state object.
2. State is serialized to `localStorage`.
3. Leaderboard and profile metrics re-render immediately.

**Technical implementation:** `script.js`, `localStorage`.

**User benefit:** Makes algorithm practice feel rewarding and measurable.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Code Editor &amp; Line Sync | `index.html`, `script.js` | Implemented | Scroll &amp; input event listeners |
| Simulated Console | `script.js` | Implemented | Promise-based mock runner |
| XP &amp; Leaderboard | `script.js` | Implemented | `localStorage` state machine |
| Responsive Sidebar | `styles.css` | Implemented | Media queries (`< 768px`) |

### Supporting capabilities

- Dark glassmorphic UI with CSS custom properties.
- One-click sign-out that clears local session data.
- Mock developer forum view for community interaction.

---

## 6. How It Works

### System execution overview

When `index.html` is opened, the browser loads `styles.css` and `script.js`. The script initializes the user state from `localStorage` (or creates a default profile), binds navigation and editor event listeners, and renders the active view.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Open index.html"] --> B["Load styles.css &amp; script.js"]
    B --> C["Read State from localStorage"]
    C --> D["Render Dashboard / Editor"]
    D --> E["User Edits Code &amp; Clicks Run"]
    E --> F["Mock Promise Execution"]
    F --> G["Update Console &amp; Award XP"]
    G --> H["Save State to localStorage"]
```

### Request processing

1. **Input:** User code input, language selection, and button clicks.
2. **Validation:** Basic client-side checks for non-empty code.
3. **Processing:** `script.js` updates the SPA view and runs mock execution.
4. **Persistence:** JSON state saved to `localStorage`.
5. **Response:** Console output, XP updates, and UI notifications.
6. **Error handling:** Displays simulated error messages in the console panel.

### Component interaction

All components live in the browser: `index.html` provides the DOM structure, `styles.css` handles layout and glassmorphism, and `script.js` manages state, events, and rendering.

### Data lifecycle

User profile, XP, and submission history are created in memory, persisted to `localStorage` on updates, and cleared when the user signs out.

### Failure handling

If `localStorage` is empty or unavailable, `script.js` falls back to default in-memory state.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | HTML5, CSS3, JavaScript | ES6+ | Structure, styling, and SPA logic |
| Frontend | Vanilla DHTML | — | Zero-dependency UI |
| Backend | None | — | Client-side only |
| Database | Browser `localStorage` | — | Local state persistence |
| Authentication | Local mock login | — | Profile state management |
| API | None | — | Offline-capable |
| Testing | None | — | Manual browser testing |
| Deployment | Static files | — | Open `index.html` or static host |

### Programming languages

- **HTML5:** Semantic structure for the sidebar, editor, console, and modals.
- **CSS3:** Custom properties, Grid/Flexbox, glassmorphism (`backdrop-filter`), and responsive breakpoints.
- **JavaScript (ES6+):** DOM manipulation, line-number synchronization, mock runner, and `localStorage` state.

### Frontend technologies

Framework-free vanilla HTML, CSS, and JavaScript.

### Backend technologies

None. Runs 100% client-side.

### Database and storage

Uses browser `localStorage` to store JSON-serialized user progress.

### External integrations

| Integration | Purpose | Connection method | Status |
|---|---|---|---|
| Google Fonts (optional/if linked) | Typography | CDN `<link>` | Static |

### Development and build tools

No bundler, compiler, or package manager required.

---

## 8. Application Preview

### Interface overview

The interface features a collapsible left sidebar, a top header with user XP/level, a split code editor with synchronized line numbers, and a bottom terminal console.

### Code Workspace

![Interface preview](logo.png)

**Purpose:** Write code, switch languages, and view simulated execution output.

**Main elements:**
- Language selector (`JavaScript`, `Python`, `C++`)
- Synchronized line-number gutter and code textarea
- Bottom terminal console

**User interaction:** Type code, click Run/Submit, and inspect console output.

### Responsive behavior

Below `768px`, the collapsible sidebar converts into a horizontal top navigation bar with icons, and workspace panels stack vertically.

### Non-visual project preview

Open `p:\intern\Quintaskv\Algorivexara\index.html` directly in any modern browser to explore the full UI.

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern Web Browser | Chrome, Edge, Firefox, or Safari | Run HTML5, CSS3, and ES6+ JS |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Quintaskv.git
cd Quintaskv/Algorivexara
```

### Install dependencies

No dependencies or package installation required.

### Environment configuration

No `.env` file or environment variables are required.

### Database setup

No database setup required; uses browser `localStorage`.

### Start the development environment

Open `index.html` directly in your browser, or serve the folder with any static HTTP server.

### Build the application

No build step required.

### Run tests

No automated test suite is configured.

### Verify installation

Open `index.html` and confirm the dark glassmorphic dashboard loads, line numbers sync when typing, and clicking Run outputs to the console.

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| Progress resets | Browser `localStorage` cleared or incognito mode | Use a normal browser window |
| Layout looks unstyled | `styles.css` missing or path broken | Ensure `index.html` and `styles.css` are in the same folder |

---

## 10. How to Use

### Initial access

Open `index.html` in your web browser.

### Authentication workflow

Click Sign In / Sign Out to manage your local profile in `localStorage`.

### Main application workflow

1. Open the dashboard and select a coding challenge.
2. Choose your preferred language template.
3. Write your solution in the code editor.
4. Click **Run** or **Submit** to see simulated console output.
5. Earn XP and check your rank on the leaderboard.

### Code Editor

**Purpose:** Edit algorithm solutions with line-number alignment.

**Instructions:**
1. Pick a language from the dropdown.
2. Edit the starter code.
3. Scroll or type to see line numbers stay aligned.
4. Click Run to test.

**Expected output:** Simulated console log and XP update.

**Error handling:** Empty or invalid input triggers a console warning.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Local User | Edit code, run mock tests, view leaderboard | Progress stored locally only |

### Common usage scenarios

**Scenario 1 — Practicing a Challenge**

Select a problem, write a JavaScript solution, click Submit, and watch your XP bar increase.

**Scenario 2 — Resetting Progress**

Click Sign Out to clear `localStorage` and start fresh.

### Ending a session

Close the browser tab or click Sign Out to clear local session data.

---

## 11. Project Highlights

### Engineering highlights

- **Zero-Dependency SPA:** Full multi-view application built with vanilla HTML, CSS, and JavaScript.
- **Scroll-Synced Line Numbers:** Custom `scrollTop` synchronization without external editor libraries.
- **Glassmorphic Dark UI:** Consistent CSS variable theming and responsive mobile adaptation.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| Vanilla JS | Zero build setup and fast loading | All state managed manually in `script.js` |
| `localStorage` | Persist progress without a backend | Data is local to one browser |
| Mock Runner | Safe client-side execution | No real code compilation |

### Distinctive capabilities

Combines RPG-style XP/leveling with a clean dark IDE layout in a single static folder.

### Engineering challenges

Preventing line-number desynchronization during horizontal scrolling, solved by disabling word-wrap (`white-space: pre`) and syncing `scrollTop` on input/scroll events.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| UI &amp; Layout | Implemented | Responsive desktop &amp; mobile |
| Code Editor | Implemented | Line-number sync &amp; templates |
| Backend Compiler | Not Implemented | Uses client-side mock runner |

---

## 12. Technical Overview

### Project structure

```text
Algorivexara/
├── index.html
├── styles.css
├── script.js
├── logo.png
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `index.html` | Page markup &amp; layout | Root |
| `styles.css` | Dark glassmorphic theme &amp; responsive grid | Root |
| `script.js` | State machine, editor sync, mock runner | Root |

### Internal architecture

Single-page DOM architecture where `script.js` toggles view containers and updates DOM elements based on in-memory and `localStorage` state.

### Data flow

User input -> `script.js` event handlers -> state update -> `localStorage.setItem` -> DOM re-render.

### API interaction

None. All operations are local.

### Database interaction

`localStorage` key-value JSON storage.

### State and processing

Managed centrally in `script.js`.

### Configuration management

No external configuration required.

### Important implementation constraints

- No real server-side code execution.
- Single-browser local persistence only.

---

## 13. Security and Reliability

### Authentication

Local-only profile state; no real authentication server.

### Authorization

Not applicable (single-user client-side app).

### Input validation

Basic client-side checks in `script.js`.

### Secret management

No secrets or API keys used.

### Data protection

All data remains in the user's browser `localStorage`.

### Error handling

Console UI displays simulated error messages.

### Dependency security

Zero third-party npm or runtime dependencies.

### Reliability considerations

Works offline once loaded.

### Known limitations

- Clearing browser cache/storage erases saved XP and submissions.

---

## 14. Testing and Deployment

### Testing strategy

Manual verification in desktop and mobile browser viewports.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| UI &amp; Editor Sync | Manual browser test | Editor, console, sidebar | Verified |

### Execute tests

No automated test command configured.

### Build verification

No build step required.

### CI/CD

None configured.

### Deployment architecture

Static file hosting (e.g., GitHub Pages or local browser).

### Deployment procedure

1. Upload `Algorivexara/` files to any static host.
2. Ensure `index.html` is the entry point.

### Operational verification

Open `index.html` in a browser and verify all views render without console errors.

### Deployment limitations

Requires a modern browser with `localStorage` enabled.

---

## 15. Future Improvements

### Planned technical improvements

1. **Real Code Execution:** Connect to a Node.js/Docker backend for live C++ and Python compilation.
2. **Global Database:** Replace `localStorage` with MongoDB for real multi-user leaderboards.
3. **Syntax Highlighting:** Add token-based syntax coloring in the editor.

### Architecture improvements

Modularize `script.js` into ES modules as features grow.

### Feature improvements

Add more algorithm challenges and timed coding battles.

### Testing improvements

Add Playwright or Vitest tests for state persistence and editor sync.

### Security improvements

Add server-side sandboxing if remote code execution is introduced.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| HTML5 &amp; CSS3 | Glassmorphic dark UI &amp; responsive grid | `index.html`, `styles.css` |
| Vanilla JavaScript | State machine, DOM updates, `localStorage` | `script.js` |
| UI/UX Design | Collapsible sidebar &amp; IDE layout | `styles.css` |

### Engineering skills

- Building a responsive SPA without external frameworks.
- Synchronizing custom UI elements (`scrollTop` line numbers).

### Problem-solving

Solved editor line-number desync and mobile panel clipping using CSS overflow wrappers and JS scroll listeners.

### Practical development experience

Completed as part of the Prodigy InfoTech Web Development Internship (August – September 2024).

---

## 17. Author Profile

### Project author

**Godfrey T R (TheOrionGD)**

Designed and built Algorivexara during the Prodigy InfoTech Web Development Internship.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

Full design and implementation of `index.html`, `styles.css`, and `script.js`.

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

Algorivexara is a complete, static client-side coding playground prototype ready for browser viewing or future backend integration.

---

<p align="center">
  <sub>Powered by HTML5, CSS3 &amp; JavaScript · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Algorivexara</sub>
</p>
