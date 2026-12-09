# Paskrypan - Development Task Tracking

Status vocabulary: **Completed**, **In progress**, **Pending**, **Out of scope**, and **Unverified**.

## Completed

| Task | Evidence | Status |
|---|---|---|
| Create landing page | `index.html`, `src/landing.css` | Completed |
| Create password tool interface | `src/app.html`, `src/style.css` | Completed |
| Implement live strength feedback | `src/script.js` | Completed |
| Implement entropy and crack-time output | `src/script.js` | Completed |
| Implement CSPRNG password generator | `src/script.js` | Completed |
| Implement keyword influence | `src/script.js` | Completed |
| Implement HIBP range lookup | `src/script.js` | Completed |
| Implement copy and visibility controls | `src/script.js` | Completed |
| Implement session history | `src/script.js` | Completed |
| Add MIT license | `LICENSE` | Completed |
| Create project documentation | `README.md` and related docs | Completed |

## In Progress

No repository evidence identifies any active work items.

## Pending

| Task | Priority | Dependency | Verification needed |
|---|---|---|---|
| Integrate or remove bundled zxcvbn | Medium | Confirm intended strength model | Browser behavior tests |
| Add automated unit tests | High | Test runner selection | Test command and coverage |
| Add browser integration tests | High | Test runner and local server | User-flow verification |
| Make HIBP failures visible | Medium | Error UI design | Network-failure test |
| Add clipboard fallback | Medium | Browser compatibility decision | Clipboard rejection test |
| Document and test deployment | Low | Hosting choice | Deployment verification |

## Known Bugs and Defects

| Item | Severity | Evidence | Status |
|---|---|---|---|
| HIBP failure is console-only | Medium | `catch` logs and returns | Pending |
| Clipboard failure has no fallback | Medium | Promise success only | Pending |
| Password may remain visible after generation | Low | Input forced to `text` | By implementation |
| zxcvbn bundle is unused | Low | Script loaded, `zxcvbn` not called | Pending decision |
| Strength model is a fixed character-pool estimate | Medium | `analyzePassword()` | Known limitation |

## Technical Debt

- Inline JavaScript UI strings and HTML.
- Monolithic `src/script.js`.
- No module or build system.
- No automated test or lint configuration.
- No API timeout or retry policy.
- No environment-specific configuration.

## Feature Status

| Feature | Implementation | Verification |
|---|---|---|
| Live analysis | Implemented | Manual/browser |
| Secure generation | Implemented | Manual/browser |
| HIBP lookup | Implemented | Depends on external network |
| Session history | Implemented | Manual/browser |
| zxcvbn analysis | Partially implemented | Bundle loaded, logic unused |

## Suggested Next Actions

1. Decide whether zxcvbn should replace or supplement the existing estimator.
2. Add a browser test runner and focused tests.
3. Add a visible HIBP error state.
4. Add a clipboard fallback with explicit feedback.
5. Test mobile layout and keyboard behavior.
