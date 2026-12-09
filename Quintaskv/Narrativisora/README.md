<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Narrativisora</strong></h1>
      <p align="center">
        <em>Interactive Personal Portfolio &amp; Academic Showcase for Godfrey T R</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="logo.png" alt="Narrativisora — Project Banner" width="100%" />
</p>

---

<p align="center">
  [![License](https://img.shields.io/badge/License-MIT-C9A227?style=flat-square)](../LICENSE)
  [![Status](https://img.shields.io/badge/Status-Implemented-C0C0C0?style=flat-square)]()
  [![Technology](https://img.shields.io/badge/Built%20With-HTML5%20%7C%20CSS3%20%7C%20JavaScript-D4AF77?style=flat-square)]()
</p>

---

<p align="center">
  <strong>A responsive, glassmorphic personal portfolio website presenting academic achievements, certifications, and software engineering projects.</strong>
</p>

---

## 1. Project Title and Tagline

### Narrativisora

Narrativisora is a personal portfolio web application developed during the Prodigy InfoTech Web Development Internship. Designed as a digital identity for Godfrey T R, it presents academic background, certifications, technical skills, and software engineering projects in a "Red + Silver" dark-mode glassmorphic interface built with vanilla HTML5, CSS3, and JavaScript.

**Tagline:** A clean, interactive digital portfolio for showcasing engineering work and credentials.

| Project information | Details |
|---|---|
| Project name | Narrativisora |
| Project category | Web Application (Static Personal Portfolio) |
| Primary domain | Personal Branding, Portfolio &amp; Resume Showcase |
| Development status | Implemented (Static Client-Side Website) |
| Primary language | HTML5, CSS3, JavaScript |
| Main framework | Vanilla DHTML (No external frameworks) |
| Repository | `p:\intern\Quintaskv\Narrativisora` |
| License | MIT License |

### Project identity

Narrativisora uses semantic HTML5, CSS custom properties, and vanilla JavaScript to deliver a fast, framework-free portfolio with glassmorphism effects (`backdrop-filter`) and responsive Grid/Flexbox layouts.

The primary objective is to give recruiters, mentors, and peers a single, polished page to review Godfrey T R's education, certifications, and projects.

The repository represents a **static personal portfolio website** (`index.html`, `styles.css`, `script.js`, `logo.png`).

### Project objectives

1. Present academic background, certifications, and project work in a structured visual hierarchy.
2. Deliver a responsive "Red + Silver" dark-mode glassmorphic UI across desktop and mobile viewports.
3. Maintain fast load times with zero frontend framework dependencies.
4. Provide interactive navigation and smooth section transitions via `script.js`.

---

## 2. Visual Showcase

### Primary application preview

![Primary application preview](logo.png)

*Figure 1: Official Narrativisora project logo (`logo.png`).*

### Additional visual references

> Note: No static screenshot files (`assets/documentation/screenshots/`) are committed in `Narrativisora/`. Open `index.html` in a browser to view the live portfolio interface.

### Architecture preview

```mermaid
flowchart LR
    HTML["index.html\n(Semantic Sections)"] --> CSS["styles.css\n(Red + Silver Glassmorphic Theme)"]
    HTML --> JS["script.js\n(Interactive Navigation &amp; UI)"]
```

*Figure 2: Static portfolio architecture combining `index.html`, `styles.css`, and `script.js`.*

### Visual asset information

- Main interface: Dark-mode "Red + Silver" glassmorphic portfolio with hero section, about/education, skills, projects, and contact sections.
- Navigation: Smooth-scrolling navigation bar adapting to mobile viewports.
- Primary workflow: Browse sections -> inspect project cards &amp; certifications -> view contact/profile links.
- Responsive behavior: CSS Grid and Flexbox layouts scaling from ultra-wide monitors down to narrow mobile screens.
- Design characteristics: CSS custom properties, `backdrop-filter` glass cards, and high-contrast typography.

---

## 3. About the Project

### Project overview

Narrativisora was built during the Prodigy InfoTech Web Development Internship to create a professional, fast-loading digital portfolio without relying on heavy SPA frameworks.

### Problem statement

Standard static resumes and plain text profiles:
- Fail to showcase interactive UI/UX and frontend engineering skills.
- Often suffer from poor mobile responsiveness or slow framework bundles.

### Proposed solution

Narrativisora provides:
- **Semantic HTML5 (`index.html`):** Accessible sections for bio, education, certifications, and projects.
- **CSS Variable Theming (`styles.css`):** Consistent "Red + Silver" dark-mode palette and glassmorphism.
- **Interactive JS (`script.js`):** Smooth scrolling, active state handling, and UI interactions.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| Recruiters &amp; Hiring Managers | Quickly evaluate skills &amp; projects | Structured project &amp; certification sections |
| Mentors &amp; Peers | Review academic &amp; internship output | Clean, inspectable vanilla codebase |

### Project scope

**Included in the current implementation**

- Complete static portfolio (`index.html`, `styles.css`, `script.js`, `logo.png`).
- Responsive desktop, tablet, and mobile layouts.

**Partially implemented**

- Automated Lighthouse/accessibility CI checks.

**Outside the current implementation**

- Backend CMS or database-driven blog.
- Automated test suite.

### Current implementation status

The static portfolio is complete and ready to open directly in any browser or host on GitHub Pages.

---

## 4. Why This Project Matters

### Practical problem

A developer's portfolio is often the first impression for recruiters; it needs to load instantly, look intentional, and work reliably on every screen size.

### Existing challenges

1. **Cross-Browser Glassmorphism:** Standardizing `backdrop-filter` and CSS variables across WebKit, Blink, and Gecko.
2. **Responsive Scaling:** Keeping complex grids intact from ultra-wide monitors to mobile phones.

### Project approach

Uses semantic HTML5, centralized CSS custom properties, and lightweight vanilla JavaScript.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Performance | Instant load, zero framework overhead | `index.html`, `styles.css`, `script.js` |
| Responsiveness | Clean layout on all devices | Media queries in `styles.css` |

### Limitations and practical considerations

- Static content requires editing `index.html` to update projects or credentials.

---

## 5. Key Features

### Feature 01 — Glassmorphic "Red + Silver" Dark UI

**Purpose:** Deliver a memorable, high-contrast visual identity.

**Description:** Uses CSS custom properties and `backdrop-filter` to style cards, headers, and navigation.

**How it works:**

1. `styles.css` defines root color and spacing variables.
2. Cards apply translucent backgrounds and blur filters.
3. Hover states provide subtle visual feedback.

**Technical implementation:** `styles.css`.

**User benefit:** Clean, modern reading experience.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature 02 — Interactive Navigation &amp; Project Showcase

**Purpose:** Let visitors jump smoothly between bio, skills, certifications, and projects.

**Description:** `script.js` handles navigation interactions and dynamic UI states.

**How it works:**

1. Visitor clicks a navigation link or project card.
2. `script.js` updates active states and scrolls smoothly.

**Technical implementation:** `index.html`, `script.js`.

**User benefit:** Effortless browsing of portfolio sections.

**Implementation status:** IMPLEMENTED_AND_VERIFIED

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Semantic Portfolio | `index.html` | Implemented | Full HTML5 sections |
| Glassmorphic Theme | `styles.css` | Implemented | CSS variables &amp; media queries |
| UI Interactions | `script.js` | Implemented | DOM event listeners |

### Supporting capabilities

- Zero-dependency static hosting compatibility.

---

## 6. How It Works

### System execution overview

Opening `index.html` loads `styles.css` for layout/theming and `script.js` for interactive navigation.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Open index.html"] --> B["Load styles.css &amp; script.js"]
    B --> C["Render Hero, Bio, Skills &amp; Projects"]
    C --> D["User Navigates Sections"]
```

### Request processing

1. **Input:** Mouse clicks, scroll events, and navigation taps.
2. **Validation:** Native browser rendering.
3. **Processing:** `script.js` updates active UI states.
4. **Persistence:** None required (static site).
5. **Response:** Smooth scrolling and visual state updates.
6. **Error handling:** Graceful CSS fallbacks.

### Component interaction

`index.html`, `styles.css`, and `script.js` operate together in the browser with no backend.

### Data lifecycle

Static content defined in `index.html`.

### Failure handling

If `backdrop-filter` is unsupported, browsers fall back to solid/translucent background colors.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | HTML5, CSS3, JavaScript | ES6+ | Structure, styling, interactivity |
| Frontend | Vanilla DHTML | — | Zero-dependency portfolio |
| Backend | None | — | Static site |
| Database | None | — | Static content |
| Authentication | None | — | Public portfolio |
| API | None | — | Offline-capable |
| Testing | None | — | Manual browser review |
| Deployment | Static files | — | GitHub Pages / local browser |

### Programming languages

- **HTML5, CSS3, JavaScript (ES6+)**.

### Frontend technologies

Vanilla HTML5, CSS3 (Grid, Flexbox, custom properties), and JavaScript.

### Backend technologies

None.

### Database and storage

None.

### External integrations

None required at runtime.

### Development and build tools

No bundler or package manager required.

---

## 8. Application Preview

### Interface overview

Single-page portfolio with hero introduction, academic background, certifications, skills, and project showcase.

### Portfolio Page

![Interface preview](logo.png)

**Purpose:** Present Godfrey T R's engineering profile and projects.

**Main elements:**
- Navigation bar
- Hero &amp; About sections
- Skills, Certifications, and Project cards

**User interaction:** Scroll, click navigation links, and open project/profile links.

### Responsive behavior

Adapts cleanly from desktop to tablet and mobile viewports.

### Non-visual project preview

Open `p:\intern\Quintaskv\Narrativisora\index.html` in any modern browser.

---

## 9. Getting Started

### Prerequisites

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern Web Browser | Chrome, Edge, Firefox, or Safari | Render HTML5, CSS3, and JS |

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Quintaskv.git
cd Quintaskv/Narrativisora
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

Open `index.html` and confirm all sections, styles, and navigation links work properly.

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| Styles missing | `styles.css` not in same folder | Keep `index.html`, `styles.css`, and `script.js` together |

---

## 10. How to Use

### Initial access

Open `index.html` in a browser.

### Authentication workflow

Public site; no login required.

### Main application workflow

1. Open `index.html`.
2. Use the navigation bar to jump to About, Skills, or Projects.
3. Click external links to view GitHub/LinkedIn profiles.

### Project Showcase

**Purpose:** Review completed software projects.

**Instructions:**
1. Scroll to the Projects section.
2. Inspect project descriptions and links.

**Expected output:** Clear overview of each project.

**Error handling:** External links open in a new tab.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Visitor | Browse portfolio &amp; open links | Read-only |

### Common usage scenarios

**Scenario 1 — Recruiter Review**

A recruiter opens the portfolio, reviews education and certifications, and clicks through to GitHub.

### Ending a session

Close the browser tab.

---

## 11. Project Highlights

### Engineering highlights

- **Zero-Dependency Portfolio:** Fast, clean vanilla HTML/CSS/JS.
- **CSS Variable Theming:** Consistent "Red + Silver" dark mode.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| Vanilla DHTML | Maximum speed &amp; simplicity | No build step |

### Distinctive capabilities

Combines academic credentials, certifications, and project showcases in one cohesive dark-mode layout.

### Engineering challenges

Maintaining responsive grid alignment and cross-browser `backdrop-filter` consistency.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| Portfolio UI | Implemented | `index.html`, `styles.css`, `script.js` |

---

## 12. Technical Overview

### Project structure

```text
Narrativisora/
├── index.html
├── styles.css
├── script.js
├── logo.png
└── README.md
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `index.html` | Portfolio markup | Root |
| `styles.css` | Theme &amp; responsive layout | Root |
| `script.js` | Navigation &amp; UI behavior | Root |

### Internal architecture

Static single-page document.

### Data flow

Static HTML rendered by the browser.

### API interaction

None.

### Database interaction

None.

### State and processing

Minimal UI state in `script.js`.

### Configuration management

None required.

### Important implementation constraints

- Static content; manual HTML edits required for updates.

---

## 13. Security and Reliability

### Authentication

None required.

### Authorization

Not applicable.

### Input validation

Not applicable (no backend forms).

### Secret management

No secrets used.

### Data protection

Public portfolio only.

### Error handling

Native browser handling.

### Dependency security

Zero third-party dependencies.

### Reliability considerations

Static files are highly reliable on any host.

### Known limitations

- No automated tests.

---

## 14. Testing and Deployment

### Testing strategy

Manual browser testing across desktop and mobile viewports.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| Layout &amp; Links | Manual browser test | Desktop &amp; mobile | Verified |

### Execute tests

No automated test command configured.

### Build verification

No build step required.

### CI/CD

None configured.

### Deployment architecture

Static hosting (GitHub Pages).

### Deployment procedure

1. Upload `Narrativisora/` to any static host.
2. Serve `index.html`.

### Operational verification

Open `index.html` and verify layout and links.

### Deployment limitations

None.

---

## 15. Future Improvements

### Planned technical improvements

1. **Contact Form Backend:** Connect a serverless function for direct email inquiries.
2. **Automated Audits:** Add Lighthouse CI checks.

### Architecture improvements

Extract project cards into a JSON data file rendered by `script.js`.

### Feature improvements

Add dark/light theme toggle.

### Testing improvements

Add link-checker and responsive screenshot tests.

### Security improvements

Add Content Security Policy (CSP) headers when hosted.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| HTML5 | Semantic portfolio structure | `index.html` |
| CSS3 | Glassmorphism &amp; responsive grids | `styles.css` |
| JavaScript | Interactive navigation | `script.js` |

### Engineering skills

- Clean, framework-free frontend engineering.

### Problem-solving

Balanced visual glassmorphism with responsive layout stability.

### Practical development experience

Completed as part of the Prodigy InfoTech Web Development Internship (August – September 2024).

---

## 17. Author Profile

### Project author

**Godfrey T R (TheOrionGD)**

Designed and built Narrativisora during the Prodigy InfoTech Web Development Internship.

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

Narrativisora is a complete, static personal portfolio ready for immediate browser viewing or GitHub Pages hosting.

---

<p align="center">
  <sub>Powered by HTML5, CSS3 &amp; JavaScript · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Narrativisora</sub>
</p>
