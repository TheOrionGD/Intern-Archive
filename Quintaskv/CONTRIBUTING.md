# Contributing

## Prerequisites

- A modern browser for static projects.
- Node.js and npm for Meteoclimora.
- MongoDB for server-backed Meteoclimora development.
- Git.

No exact Node.js, npm, or MongoDB versions are pinned beyond Meteoclimora's project README statement of Node.js 14 or later.

## Static project development

Open an entry HTML file directly or serve the repository with a local static server:

```bash
npx http-server
```

There is no package installation or build step for static projects.

## Meteoclimora development

```bash
cd Meteoclimora
npm install
npm run dev
```

The default server port is 3000 unless `PORT` or `VITE_PORT` is set.

Use `.env.example` only as a variable reference. Never commit real credentials.

## Repository workflow

- Keep changes isolated to one project or one documentation task.
- Review existing project READMEs before changing project instructions.
- Use relative Markdown links.
- Preserve the MIT [LICENSE](LICENSE).
- Run source-appropriate manual verification.

No enforced branch naming convention is present. No conventional commit policy is formally configured, although recent history includes conventional-style commit subjects.

## Coding expectations

- Follow existing HTML/CSS/JavaScript style in the project being changed.
- Keep static projects framework-free unless a project-specific dependency change is justified.
- Keep Meteoclimora ES modules consistent with `server.js` and `src/`.
- Do not store real secrets in source files or browser storage.
- Document any external API or database requirement.

## Testing

No automated test suite or test command is configured. Changes should include the smallest available manual verification:

```text
Static project: open the entry HTML and exercise the changed workflow.
Meteoclimora server: start npm, verify startup, MongoDB connection, and relevant HTTP route.
Documentation: verify relative links and source claims.
```

Do not claim tests passed unless they were actually executed.

## Issue and feature proposals

Open a GitHub issue with:

- The affected project or documentation file.
- Existing behavior.
- Expected behavior.
- Reproduction steps.
- Environment details.
- Evidence or source references.

## Pull requests

A pull request should:

- Describe the scope and rationale.
- Link related issues when applicable.
- Avoid unrelated formatting changes.
- Update directly related documentation.
- State what was and was not tested.
- Preserve source-compatible environment variable names.
- Include no secrets or private data.

## Documentation requirements

Update [README](README.md) and the relevant documents in this set when behavior, configuration, schema, or API endpoints change. Keep implementation status accurate:

- Implemented
- Partially implemented
- Unverified
- Planned
