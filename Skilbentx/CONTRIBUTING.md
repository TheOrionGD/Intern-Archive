# Contributing to Skilbentx

## Prerequisites

- Git.
- A modern browser for opening or testing `index.html`.
- Repository access for direct contributions.

No package-manager installation is required because no dependency manifest or build system exists.

## Repository Setup

```bash
git clone https://github.com/TheOrionGD/Skilbentx.git
cd Skilbentx
```

Open `index.html` directly in a browser or serve the repository root with a static server of your choice.

## Development Workflow

1. Review [README.md](README.md), [PRD.md](PRD.md) and [DESIGN.md](DESIGN.md).
2. Create a worktree or branch from the current branch.
3. Make focused changes.
4. Verify project, credential and asset links manually.
5. Test the layout at desktop, tablet and mobile widths.
6. Submit a pull request with a clear summary.

No branch-naming convention is defined in repository history or configuration.

## Coding Standards

- Preserve semantic HTML.
- Keep CSS custom properties and existing card patterns consistent.
- Keep JavaScript simple and static.
- Use repository-relative paths for project and document assets.
- Do not add fake backend, database or API behavior.
- Update directly related documentation.

No linting or formatting command is configured.

## Commit Messages

No formal commit-message convention is defined. Existing history uses short imperative or conventional commit-style subjects.

## Issues and Feature Proposals

- Use the GitHub issue tracker for reproducible bugs or focused proposals.
- Describe the browser, viewport and relevant file.
- For a design change, include the affected card or layout breakpoint.
- For resource changes, identify renamed or missing files.

## Pull Request Requirements

Include:

- The affected files.
- A concise description.
- Browser verification evidence.
- Any changed resource paths.
- Documentation updates.

## Testing

There is currently no automated test suite. Verify:

- `index.html` renders.
- Project and credential links resolve.
- Four, two and one-column layouts render without horizontal overflow.
- GSAP and Feather Icons load when network access is available.
- Any documentation links use existing relative paths.

## Code Review Expectations

- Verify facts against source rather than assumptions.
- Avoid introducing unimplemented backend or infrastructure claims.
- Preserve the MIT license and existing credentials.
- Keep Silver/Gold identity elements consistent.

## Documentation

Cross-reference relevant files using relative Markdown links. Keep implementation status consistent across [TASK.md](TASK.md), [ACCEPTANCE_CRITERIA.md](ACCEPTANCE_CRITERIA.md) and [README.md](README.md).
