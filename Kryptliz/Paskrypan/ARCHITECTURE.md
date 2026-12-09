# Paskrypan - System Architecture

## Architecture Overview

Paskrypan is a client-only static web application. It has no backend process, database, authentication service, or server-side API.

```mermaid
flowchart TD
    A["index.html"] -->|Launch link| B["src/app.html"]
    B --> C["src/style.css"]
    B --> D["src/script.js"]
    B --> E["src/zxcvbn.js"]
    D --> F["DOM and Browser Events"]
    D --> G["Web Crypto API"]
    D --> H["HIBP Range API"]
```

For the verified visual architecture, see [the system architecture diagram](assets/documentation/diagrams/system-architecture.svg).

## Architecture Style

- Static two-page client application.
- Direct DOM manipulation.
- No framework router or component system.
- In-memory state only.
- External API used directly from the browser.

## Frontend Modules

| Module | Responsibility |
|---|---|
| `index.html` | Landing content and navigation |
| `src/app.html` | Password tool controls |
| `src/landing.css` | Landing layout and visual system |
| `src/style.css` | Tool layout and visual system |
| `src/script.js` | Analysis, generation, API lookup, history |
| `src/zxcvbn.js` | Bundled library, currently not invoked |

## Component Relationships

`src/app.html` loads `src/style.css`, `src/zxcvbn.js`, and `src/script.js`. `src/script.js` obtains named elements and binds events. The landing page links to `src/app.html`.

## Request-Response Lifecycle

```mermaid
sequenceDiagram
    participant User
    participant App as Paskrypan script.js
    participant Crypto as Web Crypto
    participant HIBP

    User->>App: Enter password
    App->>App: Analyze length and character classes
    App->>User: Show strength, entropy, crack time
    App->>Crypto: SHA-1(password)
    Crypto-->>App: 40-character hash
    App->>HIBP: GET range/{first 5 characters}
    HIBP-->>App: Matching range suffix lines
    App->>User: Show breach warning or no warning
```

## Data Flow

1. DOM input provides password text.
2. Character-pool analysis calculates entropy and strength.
3. The browser SHA-1 implementation hashes the password.
4. A five-character prefix is sent to HIBP.
5. The returned suffix list is compared locally.
6. Result text is written back to DOM elements.

Generated password values pass from Web Crypto generation to the input field, history array, and strength analysis event.

## Authentication and Authorization

No authentication or authorization exists. Any visitor with the static files can use the interface.

## Deployment Architecture

No deployment pipeline or hosting definition exists. The application may be opened directly or served with a static web server. HTTPS or localhost is recommended for Web Crypto and Clipboard behavior.

## Known Limitations

- No backend boundary or server-side validation.
- No persistent state.
- No API fallback or offline breach database.
- HIBP failures are only written to the browser console.
- The architecture is suitable for a prototype, not account-backed password management.
