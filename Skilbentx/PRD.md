# Product Requirements Document

## 1. Product Overview

**Skilbentx** is a static UI/UX internship portfolio for Godfrey T R. The repository presents the SkillCraft internship projects and official supporting documents through [index.html](index.html), [projects/](projects/) and [documents/](documents/).

Repository links:

- [README](README.md)
- [Design documentation](DESIGN.md)
- [Technology stack](TECH_STACK.md)
- [Architecture](ARCHITECTURE.md)
- [User flows](USER_FLOW.md)
- [Acceptance criteria](ACCEPTANCE_CRITERIA.md)

## 2. Problem Statement

Internship project outputs and supporting credentials are stored across PDFs, Figma source files and separate credential PDFs. A plain file tree does not provide a consistent hierarchy or polished presentation for a reviewer.

## 3. Objectives

1. Provide a single portfolio entry point.
2. Link all four project deliverables.
3. Expose official internship credentials.
4. Provide a responsive, animated browser experience.
5. Preserve editable Figma sources and PDF presentations.

## 4. Target Users

| Persona | Need | Supported interaction |
|---|---|---|
| Recruiter | Quickly review internship work | Open project cards and PDF deliverables |
| Mentor | Verify work and credentials | Open project PDFs and supporting documents |
| Peer | Inspect design output or sources | Open PDF and available `.fig` files |
| Public visitor | View the portfolio | Browse the responsive static page |

## 5. Functional Requirements

| ID | Requirement | Implementation status |
|---|---|---|
| FR-01 | Render a responsive bento-grid portfolio | Implemented |
| FR-02 | Identify the author and internship role | Implemented |
| FR-03 | Link to Projects 01-04 | Implemented |
| FR-04 | Link to the certificate and letter of recommendation | Implemented |
| FR-05 | Preserve the offer-letter PDF in the repository | Implemented |
| FR-06 | Provide available Figma `.fig` sources | Partially implemented; sources exist for Projects 02-04 |
| FR-07 | Apply entrance and hover animations | Implemented |
| FR-08 | Add automated resource or UI tests | Not implemented |
| FR-09 | Add backend/API features | Outside the current implementation |

## 6. Non-Functional Requirements

- **Compatibility:** Use current desktop and mobile browsers.
- **Responsiveness:** Reflow from four columns to two columns below 1024 px and one column below 640 px.
- **Hosting:** Work as static files on GitHub Pages or direct local browser access.
- **Performance:** Avoid a framework build step or package-manager dependency.
- **Accessibility:** Semantic structure and keyboard navigation should be preserved; formal accessibility verification is not implemented.
- **Reliability:** CDN availability affects fonts, icons and GSAP. These dependencies are not vendored locally.

## 7. User Stories

- As a recruiter, I can open a project card so I can review its presentation.
- As a mentor, I can open the certificate or recommendation so I can verify supporting records.
- As a peer, I can access a Figma source where one is available.
- As a mobile visitor, I can read all cards without desktop-only layout assumptions.

## 8. Use Cases

1. A visitor loads the page and scans the author and project cards.
2. A visitor selects a project and opens its PDF in a new browser tab.
3. A visitor selects certificate or recommendation documentation.
4. A visitor accesses the repository and opens an available `.fig` source.

## 9. Scope

### Included

- Static portfolio interface.
- Direct project and credential links.
- GSAP and ScrollTrigger animations.
- Responsive CSS.
- Supporting repository documentation.

### Out of scope

- Accounts or authentication.
- Database persistence.
- HTTP APIs or backend services.
- Dynamic forms or application state.
- Automated tests and CI/CD.
- Runtime configuration or environment variables.

## 10. Dependencies and Constraints

- Google Fonts CDN.
- unpkg.com Feather Icons CDN.
- cdnjs.cloudflare.com GSAP and ScrollTrigger CDNs.
- A browser with CSS Grid and modern JavaScript support.
- Stable repository-relative file names.

No package manifest or lockfile is present.

## 11. Success Criteria

The implementation is successful when `index.html` renders the grid, every existing project/document link resolves, responsive breakpoints behave as documented, and CDN resources load. Automated pass/fail verification is not available.

## 12. Implementation Status

The portfolio is implemented and suitable for static hosting. Visual dependency availability and resource links require manual verification. No backend or test requirements are currently satisfied because no such implementation exists.
