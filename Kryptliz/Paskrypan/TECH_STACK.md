# Paskrypan - Technology Stack

## Verified Stack

| Layer | Technology | Version | Purpose | Verification |
|---|---|---|---|---|
| Language | HTML5 | Current browser standard | Page structure | Implemented |
| Language | CSS3 | Current browser standard | Layout and visual behavior | Implemented |
| Language | JavaScript | ECMAScript supported by browser | Interaction and logic | Implemented |
| Frontend framework | None | Not applicable | Native DOM application | Verified |
| Backend | None | Not applicable | No server | Verified |
| Database | None | Not applicable | No persistence | Verified |
| Authentication | None | Not applicable | No accounts | Verified |
| Cryptography | Web Crypto API | Browser-supported | SHA-1, SHA-256, CSPRNG | Implemented |
| External API | HIBP Pwned Passwords range API | Range endpoint | Known-breach suffix lookup | Implemented, network-dependent |
| Bundled library | zxcvbn.js | Version embedded in bundle | Present third-party bundle | Loaded but not invoked |
| Package manager | None | Not applicable | No dependency manifest | Verified |
| Build tool | None | Not applicable | Static files | Verified |
| Test framework | None | Not applicable | No test suite | Verified |
| Deployment | Static hosting or browser file access | Not applicable | File delivery | Not configured |

## Programming Languages

- HTML for `index.html` and `src/app.html`.
- CSS for `src/landing.css` and `src/style.css`.
- JavaScript for `src/script.js` and the bundled `src/zxcvbn.js`.

## Browser APIs

- `window.crypto.getRandomValues`
- `crypto.subtle.digest`
- `TextEncoder`
- `fetch`
- `navigator.clipboard`
- Native DOM events and `style` properties

## External Integration

The application requests:

```text
https://api.pwnedpasswords.com/range/{5-character-SHA1-prefix}
```

It compares the remaining SHA-1 suffix locally and displays a warning with the breach count. It does not send the complete password.

## Environment and Infrastructure

No environment variables are read. No server runtime, database, container, CI workflow, or deployment configuration is present.

## Dependency Versions

No package manifest or lock file provides dependency versions. The exact browser API implementation is supplied by the user's browser.
