# System Architecture

## 1. Architecture Overview

Skilbentx is a static browser-hosted portfolio. It has no application server, database, authentication service or API layer.

Related documents:

- [README](README.md)
- [Technology stack](TECH_STACK.md)
- [User flows](USER_FLOW.md)
- [Database schema](DATABASE_SCHEMA.md)
- [API documentation](API_DOCUMENTATION.md)

## 2. Architecture Style

The implementation is a single-document static frontend. Presentation, styling and browser interaction are colocated in [index.html](index.html). Project PDFs and Figma sources are static repository resources.

```mermaid
flowchart LR
    classDef gold fill:#F8F6F0,stroke:#C9A227,stroke-width:2px,color:#414A4C
    classDef silver fill:#F2F2F2,stroke:#C0C0C0,stroke-width:2px,color:#414A4C
    classDef dark fill:#111111,stroke:#414A4C,stroke-width:2px,color:#F3F3F3

    Browser["Browser"]:::dark --> Index["index.html"]:::gold
    Index --> Grid["Bento grid UI"]:::silver
    Index --> Icons["Feather Icons CDN"]:::silver
    Index --> Motion["GSAP / ScrollTrigger CDN"]:::silver
    Grid --> Projects["projects/"]:::gold
    Grid --> Documents["documents/"]:::gold
```

## 3. Frontend Architecture

The HTML document defines all cards and links. CSS in the same file controls layout, typography, states and media queries. JavaScript initializes Feather Icons, registers GSAP plugins and creates pointer-hover timelines.

No framework router or component framework is used.

## 4. Backend Architecture

No backend exists.

## 5. Module Responsibilities

| Module | Responsibility |
|---|---|
| `index.html` | Page markup, CSS, external dependency loading and browser interactions |
| `projects/` | PDF and Figma project artifacts |
| `documents/` | Certificate, recommendation and offer-letter PDFs |
| `assets/documentation/` | README banner and Mermaid-supporting SVG assets |
| Markdown files | Requirements, design, operations and repository guidance |

## 6. Component Relationships

`index.html` is the entry point. Its cards link directly to files under `projects/` and `documents/`. External CDNs supply fonts, icons and motion code. No other runtime component is connected.

## 7. Request/Response Lifecycle

```mermaid
sequenceDiagram
    participant Browser
    participant Host as Static Host
    participant CDN
    participant Files as Repository Files

    Browser->>Host: GET /
    Host-->>Browser: index.html
    Browser->>CDN: GET fonts, icons, GSAP
    CDN-->>Browser: External assets
    Browser->>Files: GET linked PDF or .fig path
    Files-->>Browser: Static file or browser error
```

## 8. Data Flow

There is no application data flow or persistence. The browser receives static markup and resources, executes animation code and navigates to linked files.

## 9. Authentication and Authorization

No authentication or authorization layer exists. Repository editing is governed outside the application by GitHub repository permissions.

## 10. Deployment Architecture

The intended form is static hosting. GitHub Pages is referenced in existing repository documentation, but deployment settings and workflow files were not verified.

No server, container, database or infrastructure automation is present.

## 11. Known Architectural Limitations

- External CDN availability affects the complete interface.
- Resource names are coupled to direct relative links.
- Static hosting has no custom application error or 404 behavior.
- No build isolation or dependency lockfile exists.
