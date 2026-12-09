# Security Policy — Kryptliz

## Supported Scope

This policy covers `Paskrypan/` and `VigilCage/` within `Kryptliz`.

## Implemented Security Controls

- **`Paskrypan`:** Client-side-only execution; CSPRNG generation via `window.crypto.getRandomValues`; HIBP k-anonymity lookups transmitting only 5-character SHA-1 prefixes.
- **`VigilCage`:** Mandatory `LAB_MODE=1` environment gate; zero network sockets; `lab_logs/` path containment; 60-second / 1 MB auto-stop caps; critical Windows process whitelist; SHA-256 chain-of-custody manifests.

## Reporting a Vulnerability

Please report security issues responsibly to the maintainer via GitHub ([TheOrionGD](https://github.com/TheOrionGD)) rather than opening public issues with exploitable details.
