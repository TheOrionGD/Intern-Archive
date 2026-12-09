<table align="center" width="100%">
  <tr>
    <td align="center" style="border: 2px solid #C9A227; padding: 28px; background-color: #414A4C;">
      <h1 align="center"><strong>Paskrypan</strong></h1>
      <p align="center">
        <em>A browser-based password strength and breach-checking tool.</em>
      </p>
    </td>
  </tr>
</table>

---

<p align="center">
  <img src="assets/documentation/project-banner.svg" alt="Paskrypan - Project Banner" width="100%" />
</p>

---

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-C9A227?style=flat-square" alt="License: MIT" /></a>
  <a href="#"><img src="https://img.shields.io/badge/Status-Functional%20Prototype-C0C0C0?style=flat-square" alt="Status: Functional Prototype" /></a>
  <a href="#"><img src="https://img.shields.io/badge/Built%20With-HTML%20%7C%20CSS%20%7C%20JavaScript-D4AF77?style=flat-square" alt="Built With HTML, CSS and JavaScript" /></a>
</p>

---

<p align="center">
  <strong>Analyze password strength, generate cryptographically random passwords, and check potential breach exposure privately from a static web interface.</strong>
</p>

---

### Documentation

- [Product Requirements Document](PRD.md)
- [UI/UX Design](DESIGN.md)
- [Technology Stack](TECH_STACK.md)
- [Development Tasks](TASK.md)
- [System Architecture](ARCHITECTURE.md)
- [Database Schema](DATABASE_SCHEMA.md)
- [API Documentation](API_DOCUMENTATION.md)
- [User Flow](USER_FLOW.md)
- [Acceptance Criteria](ACCEPTANCE_CRITERIA.md)
- [Changelog](CHANGELOG.md)
- [Contributing](CONTRIBUTING.md)
- [Security Policy](SECURITY.md)
- [Code of Conduct](CODE_OF_CONDUCT.md)
- [Environment Template](.env.example)
- [License](LICENSE)

---

## 1. Project Title and Tagline

### Paskrypan

Paskrypan is a cybersecurity-oriented password security application developed for an Adaovi internship project. It provides a focused browser interface for estimating password strength, displaying approximate crack time, generating passwords, showing passwords on demand, copying passwords, and checking whether a password appears in the Have I Been Pwned (HIBP) Pwned Passwords database.

**Tagline:** Check, understand, and generate stronger passwords.

| Project information | Details |
|---|---|
| Project name | Paskrypan |
| Project category | Cybersecurity browser application |
| Primary domain | Password security and credential hygiene |
| Development status | Functional static prototype |
| Primary language | JavaScript |
| Main framework | DHTML (HTML, CSS, JS and browser APIs) |
| Repository | https://github.com/TheOrionGD/Paskrypan |
| License | MIT |
| Intern role | Cybersecurity Intern |
| Company | Adaovi |
| Duration | June – July 2024 |

### In Plain English (Non-Technical Summary)

**Paskrypan** is a private password helper that runs right inside your web browser. It tells you how strong your password is, estimates how long it would take a hacker to guess it, creates strong random passwords for you, and checks if a password has ever been leaked in a known data breach—all without ever sending your actual password over the internet.

### Project identity

Paskrypan combines password analysis and password generation in one static interface. Its main distinction is that password generation uses `window.crypto.getRandomValues`, selected character categories are guaranteed, and breach lookup uses HIBP range lookup with a SHA-1 prefix rather than sending the full password.

The tool is intended for individual users, students, cybersecurity learners, and developers who need a simple local password utility. It does not represent an authentication system or password manager.

### Project objectives

1. Help users understand password length, character diversity, entropy, and estimated crack time.
2. Generate secure passwords using browser cryptographic randomness.
3. Detect likely exposed passwords through HIBP k-anonymity range queries.
4. Provide a responsive, dependency-light interface that can run as static files.

---

## 2. Visual Showcase

### Primary application preview

![Primary application preview](assets/documentation/screenshots/app-preview.png)

*Figure 1: Paskrypan password analysis and secure generator interface.*

### Additional visual references

| Preview | Description |
|---|---|
| ![Landing page](assets/documentation/screenshots/landing-preview.png) | Entry page explaining breach checks, strength estimates, and password generation |
| ![Paskrypan logo](assets/logo.png) | Project logo used in the navigation bar and browser favicon |
| ![Fog background](climate_fog.jpg) | Existing background artwork used by the password tool |

### Architecture preview

![System architecture](assets/documentation/diagrams/system-architecture.svg)

*Figure 2: Static browser architecture and external HIBP range lookup.*

### Visual asset information

- Main interface: A narrow Swiss-inspired layout with a black rule, muted text, monochrome controls, and a pale gray/white environment.
- Navigation: The landing page uses a logo and border; the tool page uses a centered single-column card layout.
- Primary workflow: Enter or generate a password, inspect strength and crack-time feedback, then copy or reveal the result.
- Responsive behavior: The landing feature grid collapses at 800 px and the tool checkbox grid collapses at 600 px.
- Design characteristics: Minimalist typography, thin borders, uppercase labels, no framework components, and reduced-motion support.

---

## 3. About the Project

### Project overview

Paskrypan began from the need for a clear, accessible utility that explains basic password quality without requiring an account or backend service. The repository presents a landing page and a password tool implemented entirely with HTML, CSS, and JavaScript.

### Problem statement

Users often choose short, patterned, or reused passwords and have difficulty interpreting whether a password is exposed or strong enough. Many password tools also hide the mechanics of their estimate or require account registration.

### Proposed solution

Paskrypan provides a local browser workflow for checking and generating passwords:

1. The browser calculates a character pool-based entropy estimate.
2. The interface reports weak, moderate, strong, or very strong status.
3. Password generation uses CSPRNG APIs and can guarantee selected character categories.
4. A breaching check sends only the first five hexadecimal characters of an SHA-1 hash to HIBP.

### Target audience

| Audience | Requirement | Relevant functionality |
|---|---|---|
| General users | Quick password feedback | Strength, entropy, crack-time estimates |
| Students | Learn password security concepts | CSPRNG generation and breach lookup |
| Developers | Test password workflows locally | Static setup and no build process |
| Cybersecurity interns | Demonstrate a practical security project | Analysis, generation, and HIBP integration |

### Project scope

**Included in the current implementation**

- Password strength and estimated crack-time interface
- CSPRNG-based password generation
- Optional memorable keyword used to mix generated randomness
- HIBP Pwned Passwords range lookup
- Session-only history limited to the last five generated passwords
- Copy and visibility controls

**Partially implemented**

- zxcvbn.js is bundled but not invoked by the current `script.js`
- A static `.env.example` exists, but the application does not read environment variables

**Outside the current implementation**

- Server-side storage or authentication
- Password vault or account synchronization
- Automated tests and CI/CD workflows
- Deployment configuration or database persistence

### Current implementation status

The repository is a functional prototype: both pages render directly in a modern browser, the generator and analysis logic execute locally, and the breach API integration is operational when network access is available. It is not a production password manager or an authentication backend.

---

## 4. Why This Project Matters

### Practical problem

Weak passwords remain a direct risk when accounts use reused credentials, predictable patterns, or small character sets. A user needs understandable feedback without first entering credentials into a remote system.

### Existing challenges

1. **Ambiguous strength:** Generic labels do not explain length or character diversity.
2. **Reused passwords:** Credentials exposed in a known breach may be used again.
3. **Unsafe generation:** JavaScript's ordinary `Math.random` is unsuitable for secret generation.
4. **Privacy concerns:** Sending an entire password to a lookup service unnecessarily exposes it.

### Project approach

Paskrypan uses browser APIs for local analysis and cryptographically secure generation. For known-breach checking, it calculates SHA-1 locally and requests only the matching HIBP 5-character hash range.

### Expected benefits

| Area | Expected benefit | Implementation evidence |
|---|---|---|
| Password awareness | Immediate visual strength feedback | Character pool entropy and strength thresholds |
| Secret generation | Stronger random passwords | `crypto.getRandomValues` and Fisher-Yates shuffle |
| Breach awareness | Checks for known exposed passwords | HIBP range API in `script.js` |
| Privacy | Avoids transmitting the full password | SHA-1 prefix/suffix k-anonymity lookup |

### Limitations and practical considerations

Password strength estimates are approximations, not guarantees against every offline attack or real-world account policy. The app depends on network access for breach lookup and does not store or validate passwords in a server-side database.

---

## 5. Key Features

### Feature 01 - Live Password Analysis

**Purpose:** Provide immediate feedback as a password is entered.

**Description:** The input listener calculates character-pool size, estimated entropy, strength category, and a crack-time value.

**How it works:**

1. Read the password input value.
2. Calculate pool size and entropy from character classes and length.
3. Update the strength bar and feedback text.
4. Debounce HIBP lookup for 500 ms after input.

**Technical implementation:** Native DOM events, regular expressions, `Math.log2`, and JavaScript UI updates in `src/script.js`.

**User benefit:** Users receive immediate, visible feedback.

**Implementation status:** Implemented and verified in the browser.

### Feature 02 - Secure Password Generation

**Purpose:** Create a password from selected character categories.

**Description:** The generator accepts length, optional keyword, uppercase, lowercase, number, and symbol selections. It guarantees each selected category is present and shuffles the final array using a CSPRNG-derived value.

**How it works:**

1. Validate a length of at least 12 characters.
2. Build the allowed character pool from selected categories.
3. Create random values with `getRandomValues`.
4. Mix in a SHA-256 keyword hash if provided.
5. Shuffle and display the password.

**Technical implementation:** `window.crypto.getRandomValues`, `crypto.subtle.digest`, Fisher-Yates shuffle, and DOM state.

**User benefit:** The result is generated with browser cryptographic randomness.

**Implementation status:** Implemented and verified in the browser.

### Feature 03 - HIBP Breach Lookup

**Purpose:** Warn users if a password appears in known breach data.

**Description:** Paskrypan hashes the password locally with SHA-1 and sends only the first five characters of the uppercase hash to HIBP. It compares the remaining suffix against the returned range.

**How it works:**

1. Hash the entered password locally.
2. Split the hash into a 5-character prefix and remaining suffix.
3. Fetch HIBP's range response for the prefix.
4. Display a warning and occurrence count when a suffix matches.

**Technical implementation:** Web Crypto SHA-1, `fetch`, and HIBP Pwned Passwords range API.

**User benefit:** Users avoid sending the full password during breach lookup.

**Implementation status:** Implemented; depends on network and CORS availability.

### Feature 04 - Password Visibility and Clipboard

**Purpose:** Let users inspect and transfer a generated or entered password.

**Description:** Password visibility is controlled by an eye button. The copy button uses the modern Clipboard API and shows temporary confirmation.

**How it works:**

1. Toggle the input type between `password` and `text`.
2. Update the icon and accessible label.
3. Copy the current value to the clipboard if present.

**Technical implementation:** DOM attributes, inline SVG icons, and `navigator.clipboard`.

**User benefit:** Users can quickly verify or reuse a generated password.

**Implementation status:** Implemented and verified in browser environments that support Clipboard API.

### Feature inventory

| Feature | Module | Status | Verification evidence |
|---|---|---|---|
| Live strength analysis | `src/script.js`, `src/app.html` | Implemented | Browser DOM execution |
| Secure password generation | `src/script.js` | Implemented | Web Crypto CSPRNG |
| HIBP breach lookup | `src/script.js` | Implemented | External range fetch |
| Copy and visibility controls | `src/script.js`, `src/app.html` | Implemented | Browser API integration |
| Session history | `src/script.js` | Implemented | In-memory array, last five entries |

### Supporting capabilities

- Responsive layout for desktop and mobile widths
- Keyboard-visible focus outlines and accessible labels
- Reduced-motion support in both stylesheets
- Static assets with no package installation required
- In-memory history that is cleared when the page reloads

---

## 6. How It Works

### System execution overview

The application starts by loading `index.html` or `src/app.html` directly. The tool page loads `style.css`, `zxcvbn.js`, and `script.js`. JavaScript reads named DOM elements, attaches input and button handlers, and updates the interface without a server.

### Primary execution lifecycle

```mermaid
flowchart TD
    A["Open Landing Page"] --> B["Launch Password Tool"]
    B --> C["Enter or Generate Password"]
    C --> D{"Valid Input?"}
    D -->|No| E["Show Input or Selection Message"]
    D -->|Yes| F["Analyze Character Pool and Length"]
    F --> G["Update Strength and Crack-Time UI"]
    F --> H["Hash Password Locally"]
    H --> I["Request HIBP Hash Range"]
    I --> J["Compare Remaining Hash Suffix"]
    J --> K["Show Match or Silent Result"]
    C --> L["Copy or Toggle Visibility"]
```

### Request processing

1. **Input:** Password text, generator length, category checkboxes, and optional keyword.
2. **Validation:** Minimum generated length is 12; at least one category or keyword must be present.
3. **Processing:** Character-pool analysis, entropy calculation, CSPRNG generation, or SHA-1 lookup.
4. **Persistence:** No persistent data; generated history remains only in memory.
5. **Response:** Strength text, crack-time estimate, breach warning, and generated password.
6. **Error handling:** API failures are logged to the browser console; clipboard failure has no success confirmation.

### Component interaction

The landing page navigates to `src/app.html`. The tool page performs DOM interactions locally and may call the HIBP range endpoint. Browser Web Crypto APIs handle SHA-1, SHA-256, and random values.

### Data lifecycle

Password text exists in the input field and local JavaScript variables. Generated passwords are held in an in-memory array limited to five values. The app performs no localStorage, sessionStorage, backend, or database operations.

### Failure handling

If no character type or keyword is selected, generation is blocked with an alert. If the HIBP fetch fails or returns a non-success status, the breach check logs an error and shows no breach result. Clipboard operations use a Promise and no fallback mechanism.

---

## 7. Technology Stack

### Technology overview

| Layer | Technology | Version | Purpose |
|---|---|---|---|
| Language | HTML5, CSS3, JavaScript | Browser-supported standards | Static interface and logic |
| Frontend | Native DOM | No framework | Rendering and interaction |
| Backend | None | Not applicable | No server-side processing |
| Database | None | Not applicable | No persistence |
| Authentication | None | Not applicable | No user accounts |
| API | HIBP Pwned Passwords range API | Pwned Passwords v3 range endpoint | Known-breach suffix lookup |
| Cryptography | Web Crypto API | Browser implementation | CSPRNG, SHA-1, SHA-256 |
| Testing | None configured | Not applicable | No automated test suite |
| Deployment | Static hosting or local file server | Not applicable | Direct browser delivery |

### Programming languages

- **HTML:** Defines the landing and tool interfaces.
- **CSS:** Implements the Swiss-inspired visual system and responsive behavior.
- **JavaScript:** Implements analysis, generation, HIBP lookup, history, and interaction.

### Frontend technologies

The project has no framework or build tooling. It uses semantic HTML elements, CSS custom properties, CSS Grid, Flexbox, media queries, inline SVG icons, and native DOM events.

### Backend technologies

There is no application backend. The HIBP request is made directly from the browser to an external API.

### Database and storage

No database or persistent storage is used. Session history is a JavaScript array in memory.

### External integrations

| Integration | Purpose | Connection method | Status |
|---|---|---|---|
| Have I Been Pwned Pwned Passwords | Detect whether a hash suffix has appeared in breaches | HTTPS range endpoint using 5-character SHA-1 prefix | Implemented, network-dependent |

### Development and build tools

There is no package manifest, bundler, transpiler, linter, or automated build command. Development consists of editing static files and opening them through a browser or local static server.

---

## 8. Application Preview

### Interface overview

The landing page introduces three capabilities and links to `src/app.html`. The tool page provides the password input, strength meter, crack-time output, generator controls, copy/visibility buttons, and optional history card.

### Landing Page

![Landing page preview](assets/documentation/screenshots/landing-preview.png)

**Purpose:** Introduce Paskrypan and route the user to the password tool.

**Main elements:**
- Project navigation with logo
- Hero heading and explanation
- Three feature cards
- Launch button

**User interaction:** The launch button opens `src/app.html`.

### Password Tool

![Password tool preview](assets/documentation/screenshots/app-preview.png)

**Purpose:** Analyze, generate, copy, and inspect passwords.

**Main elements:**
- Password text field
- Strength meter and feedback
- Generator keyword field and length slider
- Character category checkboxes
- Session history card after generation

**User interaction:** Typing triggers analysis and a debounced breach check; clicking the generator creates and analyzes a password.

### Responsive behavior

The landing grid changes from 12 columns to a six-column/mobile layout below 800 px. The password tool switches its checkbox grid from two columns to one below 600 px and reduces page and heading padding.

### Non-visual project preview

There are no backend endpoints or CLI commands. The main externally observable behavior is the HIBP range request, which uses a URL shaped like `https://api.pwnedpasswords.com/range/<5-character-SHA1-prefix>`.

---

## 9. Getting Started

### Prerequisites

Ensure the following are installed:

| Requirement | Minimum version | Purpose |
|---|---|---|
| Modern web browser | A browser supporting Web Crypto | Run local analysis and generation |
| Internet connection | Not applicable | Optional HIBP breach lookup |
| Git | Any recent version | Clone the repository |

Only include prerequisites actually required by the repository.

### Clone the repository

```bash
git clone https://github.com/TheOrionGD/Paskrypan.git
cd Paskrypan
```

### Install dependencies

No dependencies or package installation are required. The repository includes static HTML, CSS, JavaScript, and assets.

### Environment configuration

No runtime environment variables are used. The `.env.example` file documents that no `process.env`, `import.meta.env`, or operating-system environment variables are detected.

### Database setup

No database setup is required.

### Start the development environment

Open `index.html` directly in a browser, or serve the repository with any static server:

```bash
python -m http.server 8080
```

Then open `http://localhost:8080/`.

### Build the application

No build command is required.

### Run tests

No automated test command or test suite is configured.

### Verify installation

The landing page should load with the Paskrypan logo and launch link. Clicking the launch link should open `src/app.html`, where generating a password should display a value and strength estimate.

### Troubleshooting

| Problem | Possible cause | Resolution |
|---|---|---|
| Clipboard copy does nothing | Clipboard permission or non-secure context | Serve the app over HTTPS or localhost |
| HIBP check returns no warning | No network access or API failure | Check network and browser console |
| Generator returns no password | No category or keyword selected | Select a category or enter a keyword |
| Web Crypto is unavailable | Browser or context does not support it | Use a modern browser over HTTPS or localhost |

---

## 10. How to Use

### Initial access

Open `index.html` and select **Open the password tool**.

### Authentication workflow

There is no authentication workflow. Paskrypan is an unauthenticated local utility.

### Main application workflow

1. Enter a password or generate one.
2. Review strength, entropy, and estimated crack time.
3. Wait for the debounced breach check.
4. Copy or reveal the password as needed.
5. Generate up to five recent passwords shown in the session history.

### Password analysis

**Purpose:** Estimate password strength and inspect a known-breach match.

**Instructions:**

1. Type a password in **Analyze Password**.
2. Read the strength label and entropy value.
3. Review the estimated crack time.
4. Look for a breach warning after the lookup completes.

**Expected output:** A weak-to-very-strong label, entropy in bits, and a crack-time estimate.

**Error handling:** API failures are logged to the console and do not return an explicit user-facing error message.

### Password generation

**Purpose:** Generate a password from selected categories.

**Instructions:**

1. Enter an optional memorable keyword.
2. Choose a length from 12 to 64 characters.
3. Select one or more character categories.
4. Select **Generate Secure Password**.

**Expected output:** A shuffled password in the analysis field and a session-history entry.

**Error handling:** Length below 12 is enforced to 12; missing categories and keyword trigger an alert.

### Role-based operations

| Role | Available actions | Restrictions |
|---|---|---|
| Visitor | Analyze, generate, copy, and reveal passwords | No authentication or persistent account data |

### Common usage scenarios

**Scenario 1 - Check an existing password**

Enter the password into the analysis field and wait for the strength and breach feedback.

**Scenario 2 - Generate a new password**

Choose a length and character categories, optionally add a keyword, and generate the password.

### Ending a session

Close or refresh the page. The in-memory password history is discarded.

---

## 11. Project Highlights

### Engineering highlights

- **Local cryptographic generation:** Uses `crypto.getRandomValues` rather than `Math.random`.
- **Category guarantees:** Ensures selected character classes appear in generated passwords.
- **Privacy-preserving lookup:** Sends only a five-character SHA-1 prefix to HIBP.
- **Framework-free implementation:** Runs as static HTML, CSS, and JavaScript.

### Important implementation decisions

| Decision | Reason | Technical impact |
|---|---|---|
| Static-only architecture | Internship-friendly deployment and portability | No backend or database |
| HIBP range API | Avoid sending complete passwords | Adds network dependency |
| In-memory history | Keeps history temporary | Clears on page reload |
| Swiss-inspired layout | Creates a clear, restrained interface | Custom CSS with no UI framework |

### Distinctive capabilities

Paskrypan exposes entropy and crack-time estimates while keeping breach checking and random generation in the browser.

### Engineering challenges

The implementation combines multiple browser APIs, debounces network checks, guarantees character category inclusion, and prevents ordinary state leakage from plain password history when the page reloads.

### Implementation status summary

| Area | Status | Notes |
|---|---|---|
| Landing page | Implemented | Static HTML and CSS |
| Password analysis | Implemented | Custom JavaScript estimate |
| Password generation | Implemented | Web Crypto CSPRNG |
| HIBP lookup | Implemented | Network-dependent |
| Automated testing | Not configured | Manual browser verification required |

---

## 12. Technical Overview

### Project structure

```text
Paskrypan/
├── index.html
├── LICENSE
├── .env.example
├── climate_fog.jpg
├── climate_rain.jpg
├── assets/
│   ├── logo.png
│   └── documentation/
│       ├── project-banner.svg
│       ├── screenshots/
│       └── diagrams/
└── src/
    ├── app.html
    ├── script.js
    ├── style.css
    ├── landing.css
    └── zxcvbn.js
```

### Module responsibilities

| Module | Responsibility | Main implementation |
|---|---|---|
| `index.html` | Landing page | Feature introduction and launch link |
| `src/app.html` | Password tool interface | Input, generator, history, and controls |
| `src/script.js` | Application behavior | Analysis, generation, API lookup |
| `src/style.css` | Tool visual design | Layout, controls, responsive behavior |
| `src/landing.css` | Landing visual design | Hero, navigation, feature cards |
| `src/zxcvbn.js` | Bundled third-party library | Present but not invoked |

### Internal architecture

The application is organized around DOM elements rather than frameworks or components. Event listeners call pure or browser-API-backed JavaScript functions, and direct DOM properties update result elements.

### Data flow

User input flows into the password-analysis function. Generated passwords return through `generateSecurePassword` to the input field and then through the input event for re-analysis. Breach results flow from SHA-1 computation and the HIBP response to the visible warning element.

### API interaction

The HIBP range endpoint receives a 5-character SHA-1 prefix. The response contains suffix/count pairs that are parsed locally.

### Database interaction

No database or data-access layer exists.

### State and processing

The app maintains a password input state, generator option state, and an array for the latest five generated passwords. No global framework state or persistence mechanism is used.

### Configuration management

No application configuration file is loaded. `.env.example` is documentation only and contains no actual variables.

### Important implementation constraints

The app requires modern browser APIs for Web Crypto and Clipboard support. HIBP lookup requires network access and SHA-1 support. It may be used from a static server or directly by a browser, depending on browser security restrictions.

---

## 13. Security and Reliability

### Authentication

There is no authentication mechanism.

### Authorization

There are no users, roles, or protected resources.

### Input validation

Generated length is coerced to at least 12 characters. The generator requires at least one category or an optional keyword. Password input is HTML text and is not persisted.

### Secret management

Passwords are not written to files or sent as full values to HIBP. Generated passwords remain in DOM input and temporary JavaScript state.

### Data protection

The application does not use localStorage or server storage. Breach lookup uses the HIBP k-anonymity range approach.

### Error handling

The HIBP function catches fetch or response failures and logs them. Generator validation uses alerts. Clipboard success does not include an error fallback.

### Dependency security

The runtime dependencies are browser APIs and one bundled zxcvbn JavaScript file. The repository has no package manifest or dependency lock file.

### Reliability considerations

HIBP lookup is debounced and API failures do not block local analysis. There is no retry, timeout configuration, monitoring, or offline breach database.

### Known limitations

- Strength estimates use character classes and fixed thresholds rather than a full attack model.
- A password absent from HIBP is not necessarily secure.
- Keyword hashing influences generation but is not a password derivation or storage mechanism.
- HIBP lookup failures are silent to users.
- Generated passwords are not saved after page reload.

---

## 14. Testing and Deployment

### Testing strategy

There is no configured automated testing strategy. Verification is currently browser-based and manual.

### Test inventory

| Test area | Framework or method | Coverage | Verification status |
|---|---|---|---|
| Landing navigation | Manual browser check | Launch link | Not automated |
| Password generation | Manual browser check | Length and categories | Not automated |
| Strength feedback | Manual browser check | UI updates | Not automated |
| HIBP lookup | Manual browser check | Network response | Not automated |
| Responsive layout | Browser resize | 800 px and 600 px breakpoints | Not automated |

### Execute tests

No automated test command is configured.

### Build verification

No build command is configured.

### CI/CD

No GitHub Actions, CI configuration, or deployment workflow is present in the repository.

### Deployment architecture

The project can be deployed as static files by a web host or served locally. It has no containers, server runtime, environment services, or database.

### Deployment procedure

1. Publish the repository root to a static host.
2. Preserve `index.html`, `src/`, and `assets/` paths.
3. Use HTTPS or localhost for browser cryptography and clipboard support.
4. Open the landing page and verify navigation to `src/app.html`.

### Operational verification

Open the tool in a browser and confirm that strength feedback updates, generation creates a password, copy/reveal controls work, and HIBP lookup completes when network access is available.

### Deployment limitations

No deployment configuration or hosting service is verified in the repository.

---

## 15. Future Improvements

### Planned technical improvements

1. **Add automated tests:** Use browser testing to cover generation, thresholds, visibility, copy behavior, and API mocks.
2. **Use zxcvbn consistently:** Integrate the bundled library into strength analysis or remove the unused bundle.
3. **Improve API failure feedback:** Display timeout and network errors without exposing user data.
4. **Persist optional settings:** Provide an explicit and privacy-reviewed settings mechanism if needed.

### Architecture improvements

Separate DOM rendering, analysis, generation, and API logic into maintainable modules. Remove unused libraries and add a small build-free module structure if browser support permits.

### Feature improvements

Add pattern detection, generated-password history controls, configurable API timeout, copy fallback support, and explicit privacy and offline information.

### Testing improvements

Add unit tests for entropy and category guarantees, integration tests for API lookup, and responsive browser tests.

### Security improvements

Improve strength estimation with a tested model, validate and escape all displayed values, add secure-context detection, and define clearer behavior for API failures.

### Lessons Learned

Paskrypan demonstrates that a complete static cybersecurity utility can combine browser security APIs, external range lookups, responsive design, and direct DOM interaction without a backend. The project also highlights the importance of distinguishing estimates from guarantees and of making privacy implications visible to users.

---

## 16. Skills Demonstrated

### Technical skills

| Skill | Application in this project | Evidence |
|---|---|---|
| HTML/CSS | Built two static responsive interfaces | `index.html`, `src/app.html`, CSS files |
| JavaScript | Implemented UI events and security logic | `src/script.js` |
| Web Cryptography | Generated passwords and hashes | `crypto.getRandomValues`, `crypto.subtle.digest` |
| External API integration | Performed HIBP range lookup | Pwned Passwords fetch |
| Responsive design | Added desktop and mobile breakpoints | CSS media queries |

### Engineering skills

- Separating page structure, presentation, and behavior
- Debouncing expensive input-triggered work
- Using browser APIs without framework dependencies
- Designing clear security warnings and estimated results
- Reviewing implementation boundaries and documenting limitations

### Problem-solving

The project solves the practical problem of basic password evaluation by combining local character analysis with a privacy-preserving HIBP prefix lookup. It also solves random generation requirements by using Web Crypto and ensuring selected character categories appear.

### Practical development experience

The repository demonstrates static web development, browser API integration, responsive styling, visual asset use, and manual verification of cybersecurity-oriented functionality.

---

## 17. Author Profile

### Project author

**Godfrey T R**

The repository's MIT license identifies Godfrey T R as copyright holder. The Git history identifies TheOrionGD as the latest committer and project repository owner.

### Profiles

- GitHub: [https://github.com/TheOrionGD](https://github.com/TheOrionGD)
- LinkedIn: [https://www.linkedin.com/in/theoriongd/](https://www.linkedin.com/in/theoriongd/)

### Project contribution

The identified contributor owns and maintains the repository and implemented the Paskrypan static application, including the landing page, password tool, visual design, and JavaScript functionality.

### Repository contributors

The repository evidence identifies TheOrionGD as the repository owner and commit author; no additional contributor list is verified.

---

## 18. License and Acknowledgements

### License

This project is distributed under the **MIT License**.

See the [LICENSE](LICENSE) file for complete licensing terms.

### Third-party acknowledgements

| Resource | Purpose | Attribution or license |
|---|---|---|
| zxcvbn.js | Password strength library bundled in the repository | Bundled library attribution is retained in the source |
| Have I Been Pwned | Pwned Passwords breach range data | Data and API require HIBP terms and attribution |
| Helvetica Neue / system fonts | Interface typography | Uses local system font availability |
| Climate background images | Tool and landing visual backgrounds | Repository-contained assets |

### Assets and references

The Pwned Passwords API is the external data source used for breach matching. The project also contains `climate_fog.jpg`, `climate_rain.jpg`, and `assets/logo.png` as local visual assets.

### Final note

Paskrypan is a useful cybersecurity prototype for learning and practical password feedback. It is not a password manager, authentication provider, or guarantee of account security.

---

<p align="center">
  <sub>Powered by HTML · CSS · JavaScript · Web Crypto · Developed and maintained by <a href="https://github.com/TheOrionGD">TheOrionGD</a></sub>
</p>

<p align="center">
  <sub>Part of TheOrionGD Product Line · Paskrypan</sub>
</p>
