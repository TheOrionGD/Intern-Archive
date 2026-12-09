# Contributing to Paskrypan

Thank you for your interest in contributing. Please review [the Code of Conduct](CODE_OF_CONDUCT.md) and [the Security Policy](SECURITY.md) before participating.

## Prerequisites

- Git
- A modern web browser
- A text or code editor
- Optional Python 3 for serving the static site locally

No package manager or application dependencies are required.

## Development Setup

```bash
git clone https://github.com/TheOrionGD/Paskrypan.git
cd Paskrypan
python -m http.server 8080
```

Open `http://localhost:8080/`. The landing page is `index.html`; the tool is `src/app.html`.

If Python 3 is unavailable, use any static file server. Opening the HTML files directly may work, but localhost or HTTPS is preferred for Web Crypto and Clipboard behavior.

## Repository Areas

| Area | Responsibility |
|---|---|
| `index.html` | Landing page |
| `src/app.html` | Password tool |
| `src/script.js` | Analysis, generation, and API logic |
| `src/landing.css` | Landing styling |
| `src/style.css` | Tool styling |
| `assets/` | Logo and documentation assets |

## Branches

No branch naming convention is defined in the repository. Before proposing a change, inspect existing branches and follow the maintainer's guidance on an issue or pull request.

## Coding Standards

- Preserve the native HTML/CSS/JavaScript architecture unless a proposal changes it intentionally.
- Keep browser compatibility and static hosting in mind.
- Do not introduce dependencies without documenting why they are required.
- Use semantic HTML and accessible labels.
- Do not persist passwords through localStorage or server storage.
- Do not send full passwords to a breach API.
- Keep README documentation consistent with implementation facts.

## Commit Messages

The repository does not define a formal convention. Existing commits use concise imperative or feature-prefixed subjects. Keep commit summaries short and describe the meaningful change.

## Issue Reporting

Include:

- Browser and browser version
- Reproduction steps
- Expected behavior
- Actual behavior
- Relevant console output
- Screenshots when UI behavior is involved

Do not include passwords, API tokens, or private data in issues.

## Feature Proposals

Describe:

- Problem being addressed
- Proposed behavior
- Scope
- Accessibility impact
- Privacy implications
- External dependencies
- Verification method

Update [PRD.md](PRD.md) and [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) when an accepted proposal changes product behavior.

## Pull Request Requirements

- Explain the problem and implementation.
- Link related issues when available.
- Add or update documentation for behavior changes.
- Preserve existing [LICENSE](LICENSE) terms.
- Include manual verification steps.
- Avoid unrelated formatting or code changes.
- Do not commit secrets or generated credentials.

## Testing

No automated test command or test framework is configured. For changes, manually verify the relevant page behavior:

1. Open `index.html`.
2. Verify navigation to `src/app.html`.
3. Test password analysis.
4. Test all selected generator categories.
5. Test the 12-character minimum and no-selection alert.
6. Test copy and visibility controls.
7. Test HIBP behavior with network access.
8. Resize to below 800 px and 600 px widths.

## Code Review

Reviewers should check correctness, browser compatibility, privacy implications, accessibility, documentation consistency, and whether a change introduces unsupported dependencies or infrastructure.

## Documentation Requirements

When behavior changes:

- Update [README.md](README.md).
- Update the relevant product, architecture, design, API, task, or acceptance document.
- Keep [TECH_STACK.md](TECH_STACK.md) factual.
- Do not claim an integration is operational unless it was verified.
