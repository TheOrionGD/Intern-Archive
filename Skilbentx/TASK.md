# Development Task Tracking

## 1. Status Legend

- **Implemented:** Present in source and usable as written.
- **In progress:** No tasks in this category were identified.
- **Pending:** Defined work that has not been implemented.
- **Known limitation:** No defect claim unless reproduced by source evidence.

## 2. Completed Tasks

| ID | Area | Evidence | Status |
|---|---|---|---|
| T-01 | Portfolio structure | [index.html](index.html) | Implemented |
| T-02 | Responsive bento grid | CSS Grid and breakpoints in [index.html](index.html) | Implemented |
| T-03 | GSAP reveal and hover behavior | Scripts in [index.html](index.html) | Implemented |
| T-04 | Project PDF links | [projects/](projects/) | Implemented |
| T-05 | Figma source exports | `.fig` files for Projects 02-04 | Implemented |
| T-06 | Internship credential files | [documents/](documents/) | Implemented |
| T-07 | Repository documentation | Root Markdown documents | Implemented |

## 3. In-Progress Tasks

No in-progress implementation is recorded in source or Git history.

## 4. Pending Tasks

| Priority | Task | Dependencies | Verification |
|---|---|---|---|
| High | Add automated resource-link validation | Public repository path inventory | New test or script |
| High | Add keyboard and reduced-motion behavior | CSS and JavaScript review | Browser and accessibility verification |
| Medium | Produce verified portfolio screenshots | Browser capture tooling | Add image assets and README previews |
| Medium | Vendor or pin CDN dependencies | Hosting decision | Dependency manifest or asset directory |
| Medium | Add HTML validation | HTML test tooling | Validation report |
| Medium | Add responsive browser checks | Test tooling | Desktop/tablet/mobile results |

## 5. Known Bugs and Defects

No reproducible functional defect is currently recorded. The following are limitations rather than confirmed bugs:

- Icons, fonts and GSAP require network access.
- No custom CDN fallback exists.
- No explicit reduced-motion handling exists.
- Custom keyboard focus behavior is not styled.

## 6. Technical Debt

- CDN dependencies are not locally pinned.
- No automated tests.
- No CI/CD workflow.
- README and project assets should remain verified against future changes.
- PDF and Figma names are coupled to direct relative links.

## 7. Feature Status

| Feature | Status |
|---|---|
| Portfolio grid | Implemented |
| Project cards | Implemented |
| Credential links | Implemented |
| GSAP motion | Implemented |
| Responsive layout | Implemented |
| Backend/API | Not applicable |
| Database | Not applicable |
| Authentication | Not applicable |
| Automated tests | Pending |

## 8. Suggested Next Actions

1. Establish a manual browser checklist.
2. Add link validation before adding screenshots.
3. Add keyboard and reduced-motion handling.
4. Pin or vendor external assets.
5. Document verified GitHub Pages settings if hosting is enabled.

## 9. Cross-References

- [Acceptance criteria](ACCEPTANCE_CRITERIA.md)
- [Architecture](ARCHITECTURE.md)
- [Technology stack](TECH_STACK.md)
- [Contributing](CONTRIBUTING.md)
