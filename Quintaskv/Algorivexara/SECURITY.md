# Security Policy — Algorivexara

## Supported Versions
- `1.0.x` (Current static client-side prototype).

## Security Architecture
- **100% Client-Side:** Algorivexara executes entirely in the browser with zero backend servers, databases, or external API calls.
- **No Real Code Execution:** Code entered in the editor is processed by a simulated promise-based mock runner, preventing arbitrary code execution risks.
- **Local Storage:** User progress is stored strictly in the user's browser `localStorage` and can be cleared at any time via Sign Out.

## Reporting a Vulnerability
If you discover a security issue, please report it responsibly by contacting the maintainer via GitHub ([TheOrionGD](https://github.com/TheOrionGD)) rather than opening a public issue.
