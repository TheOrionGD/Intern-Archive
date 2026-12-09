# Acceptance Criteria

## 1. Verification Status

The criteria below are **testable requirements**. Implemented source behavior and verification status are separate:

- **Implemented:** Present in source.
- **Manually verified:** Confirmed through source or repository review.
- **Automated verification:** No test suite exists.

## 2. AC-01 — Responsive Portfolio Page

- **Preconditions:** A modern browser loads `index.html`.
- **Expected behavior:** The author header and project/document cards render.
- **Positive scenarios:** Desktop grid renders at four columns; tablet layout renders at two columns; mobile layout renders at one column.
- **Negative scenarios:** Missing CDN assets must not produce JavaScript syntax errors.
- **Edge cases:** Cards spanning two columns should become full-width in the one-column breakpoint.
- **Current status:** Implemented; manual browser verification is pending.

## 3. AC-02 — Project PDF Links

- **Preconditions:** The repository contains all four project PDF files.
- **Expected behavior:** Each Project 01-04 card opens the correct repository-relative PDF.
- **Positive scenarios:** Each PDF opens in a new browser tab.
- **Negative scenarios:** Renamed or missing files fail through browser or host navigation.
- **Current status:** Implemented and source paths exist.

## 4. AC-03 — Figma Source Links

- **Preconditions:** The repository contains `.fig` files.
- **Expected behavior:** Projects 02-04 sources are discoverable under `projects/`.
- **Limitations:** Project 01 does not have a `.fig` source.
- **Current status:** Partially implemented.

## 5. AC-04 — Internship Documents

- **Preconditions:** The three PDFs exist under `documents/`.
- **Expected behavior:** Certificate and LOR open from the card; offer letter is available directly in the repository.
- **Positive scenarios:** PDF resources open successfully.
- **Negative scenarios:** Missing or renamed documents fail through browser or host navigation.
- **Current status:** Implemented for certificate and LOR links; offer letter is repository-only.

## 6. AC-05 — GSAP Motion

- **Preconditions:** GSAP, ScrollTrigger and the DOM are available.
- **Expected behavior:** Cards enter in staggered motion and interactive cards respond to pointer hover.
- **Negative scenarios:** CDN failure should not prevent the underlying HTML structure from rendering.
- **Edge cases:** No explicit reduced-motion branch is implemented.
- **Current status:** Implemented; failure fallback is not provided.

## 7. AC-06 — No Backend, Database or API Claims

- **Preconditions:** The repository has no server, schema or route source.
- **Expected behavior:** Documentation must describe no such capability.
- **Current status:** Implemented across the repository documents.

## 8. AC-07 — Automated Tests

- **Preconditions:** A test framework or validation script exists.
- **Expected behavior:** Resource, responsive and HTML checks can run automatically.
- **Current status:** Not implemented.

## 9. Cross-References

- [Product requirements](PRD.md)
- [Testing tasks](TASK.md)
- [User flows](USER_FLOW.md)
- [Technology stack](TECH_STACK.md)
