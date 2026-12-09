# Paskrypan - Security Policy

## Supported Versions

No formal release versions or support policy are published. The repository's current main-branch implementation is the only project state treated as under review.

## Security Architecture Overview

Paskrypan is a static browser application. It does not have server-side authentication, authorization, database storage, or backend services.

For architecture details, see [ARCHITECTURE.md](ARCHITECTURE.md).

## Implemented Security Controls

| Control | Implementation |
|---|---|
| Cryptographic randomness | `window.crypto.getRandomValues` |
| SHA-256 keyword mixing | `crypto.subtle.digest("SHA-256", ...)` |
| SHA-1 breach range lookup | `crypto.subtle.digest("SHA-1", ...)` |
| K-anonymity HIBP lookup | Sends only a five-character SHA-1 prefix |
| Temporary history | In-memory array limited to five values |
| Character guarantees | Selected categories are added before filling remaining positions |

## Authentication and Authorization

No authentication or authorization is implemented. The application is publicly usable wherever its static files are hosted.

## Secret Management

No environment variables or secret configuration are used. The repository has no API key or token.

Passwords are not persisted in localStorage or sessionStorage and are not sent as complete values to the HIBP range endpoint.

## Reporting a Vulnerability

Do not publish a vulnerability in a public issue before it has been reviewed.

Send a private report to:

```text
hello.theoriongd@gmail.com
```

Include:

- A concise description
- Affected file or behavior
- Reproduction steps
- Browser and environment
- Potential impact
- Recommended mitigation, if known

Do not include real passwords, live credentials, private personal data, or unredacted secrets in a report.

## Responsible Disclosure Expectations

Please allow reasonable time for the maintainer to investigate and respond before public disclosure. Coordinate disclosure timing and avoid destructive or unauthorized testing.

## Security Response Process

The repository has no published service-level response schedule. The intended process is:

1. Acknowledge receipt.
2. Reproduce and assess impact.
3. Develop and verify a fix.
4. Publish disclosure or changelog details if appropriate.

## Dependency and Configuration Considerations

- No package dependency manifest or lock file is present.
- The bundled zxcvbn.js library is loaded but not currently invoked.
- HIBP lookup depends on external HTTPS availability.
- Clipboard use is subject to browser permissions and secure-context behavior.

## Known Security Limitations

- Password strength is an estimate based on character pool and length, not a complete attack model.
- HIBP absence does not prove that a password is secure.
- Generated password text remains visible in DOM state and session history until cleared or reloaded.
- HIBP lookup failures are only logged to the console.
- Keyword mixing is not password hashing or password derivation for account storage.
- No CSP, Subresource Integrity, or security headers are configured in the repository.
- No automated dependency or security scanning is configured.
