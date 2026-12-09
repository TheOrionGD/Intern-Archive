# Security Policy

## Supported Versions

No formal release versions or support schedule are defined. The repository's current default branch is the only maintained source available in this workspace.

Related documentation:

- [Contributing](CONTRIBUTING.md)
- [Environment template](.env.example)
- [License](LICENSE)

## Security Overview

Skilbentx is a static browser portfolio. It has no backend, database, authentication system or application API.

## Implemented Security Controls

No application-specific security controls were detected. Public repository files are delivered by the selected static host.

## Authentication and Authorization

Not applicable to the portfolio runtime.

## Secret Management

No environment variables or secrets are detected. `.env.example` contains comments only. No credentials, private keys or tokens should be added to repository files.

## Vulnerability Reporting

No private vulnerability-reporting channel is verified. For a non-sensitive report, open a GitHub issue on:

https://github.com/TheOrionGD/Skilbentx/issues

Do not publish passwords, access tokens, private keys or private personal data in an issue.

## Responsible Disclosure Expectations

- Provide a minimal reproducible description.
- Identify affected files and browser behavior.
- Avoid destructive testing or access to unrelated resources.
- Allow maintainers time to investigate and respond.

## Security Response Process

No formal response SLA or incident process is documented. Maintainers should coordinate repository changes, limit public disclosure of sensitive details and update this policy when a verified reporting channel exists.

## Dependency Considerations

The page loads Google Fonts, Feather Icons and GSAP through CDNs. They are not pinned in a package manifest or vendored locally. The repository has no automated dependency audit configuration.

## Known Limitations

- No local vendoring or Subresource Integrity configuration.
- No Content Security Policy file or hosting configuration in the repository.
- No automated security scanning workflow.
- No formal supported-version policy.
- Public PDFs may contain personal or professional information and should be reviewed before redistribution.
