# API Documentation — Kryptliz

## 1. Overview

- **`Paskrypan` External API:** Queries the Have I Been Pwned (HIBP) Pwned Passwords Range API (`https://api.pwnedpasswords.com/range/{prefix}`) using `GET` with a 5-character SHA-1 hash prefix.
- **`VigilCage` Local HTTP Server:** `VigilCage/src/gui_server.py` serves `VigilCage/web/index.html` and local lab control endpoints on `http://127.0.0.1:8080`.

## 2. HIBP Range Lookup (`Paskrypan`)

- **Method & URL:** `GET https://api.pwnedpasswords.com/range/{5-char-sha1-prefix}`
- **Authentication:** None required.
- **Privacy:** Only the first 5 characters of the SHA-1 hash are sent; suffix matching happens locally in `Paskrypan/src/script.js`.

See [Paskrypan/API_DOCUMENTATION.md](Paskrypan/API_DOCUMENTATION.md) and [VigilCage/API_DOCUMENTATION.md](VigilCage/API_DOCUMENTATION.md) for endpoint-level details.
