# Product Requirements Document (PRD) — Narrativisora

## 1. Product Overview and Vision
**Narrativisora** is a static personal portfolio website for Godfrey T R, built during the Prodigy InfoTech Web Development Internship. It presents academic background, certifications, technical skills, and software engineering projects in a "Red + Silver" dark-mode glassmorphic interface.

## 2. Problem Statement and Objectives
- **Problem:** Plain resumes fail to demonstrate frontend UI/UX craftsmanship and interactive web engineering.
- **Objectives:**
  1. Present education, certifications, and projects in a clean visual hierarchy.
  2. Deliver a responsive "Red + Silver" dark-mode glassmorphic UI with zero framework overhead.
  3. Provide smooth section navigation via vanilla JavaScript (`script.js`).

## 3. Target Users and Personas
- **Recruiters & Hiring Managers:** Review skills, education, and project links.
- **Mentors & Peers:** Inspect vanilla HTML5/CSS3/JS implementation.

## 4. Functional Requirements
- **FR-01:** Semantic portfolio sections (Hero, About, Skills, Certifications, Projects, Contact).
- **FR-02:** Interactive navigation bar with smooth scrolling (`script.js`).
- **FR-03:** Responsive layout adapting across desktop, tablet, and mobile viewports.

## 5. Non-Functional Requirements
- **Performance:** Instant load with zero external framework bundles.
- **Compatibility:** Cross-browser CSS custom properties and `backdrop-filter` fallbacks.

## 6. User Stories and Use Cases
- *As a recruiter*, I want to quickly navigate to Projects and Certifications and open Godfrey's GitHub/LinkedIn profiles.

## 7. Product Scope and Limitations
- **In Scope:** Static portfolio (`index.html`, `styles.css`, `script.js`, `logo.png`).
- **Out of Scope:** Backend CMS, contact form email server, automated test suite.

## 8. Dependencies and Constraints
- Requires only a modern web browser.

## 9. Success Criteria
- All sections render cleanly on desktop and mobile; navigation links scroll smoothly.

## 10. Current Implementation Status vs. Planned
- **Implemented:** Complete static portfolio (`index.html`, `styles.css`, `script.js`).
- **Planned:** Serverless contact form, Lighthouse CI checks.

---
*Cross-references: [README.md](README.md) · [DESIGN.md](DESIGN.md) · [TECH_STACK.md](TECH_STACK.md) · [ARCHITECTURE.md](ARCHITECTURE.md)*
