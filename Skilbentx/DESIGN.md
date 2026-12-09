# UI/UX Design Documentation

## 1. Design Philosophy

The portfolio uses a premium, dark bento-grid presentation. The visual goal is to keep the author identity, project deliverables and supporting credentials visible in a compact hierarchy.

Related documentation:

- [README](README.md)
- [Architecture](ARCHITECTURE.md)
- [User flows](USER_FLOW.md)
- [Acceptance criteria](ACCEPTANCE_CRITERIA.md)

## 2. Color Palette

| Use | Value | Purpose |
|---|---|---|
| Gold | `#C9A227` | Silver/gold identity accent and borders |
| Light gold | `#D4AF77` | Secondary badge accent |
| Silver | `#C0C0C0` | Neutral status and architectural borders |
| Charcoal | `#414A4C` | Header and neutral visual surfaces |
| Page background | `#050505` | Cinematic dark canvas |
| Card background | `#111111` | Surface contrast |
| Primary text | `#F3F3F3` | High-emphasis text |
| Muted text | `#888888` | Supporting text |

Card accents also include cyan `#06B6D4`, magenta `#D946EF`, green `#22C55E`, yellow `#EAB308`, and blue `#3B82F6`.

## 3. Typography

- Headings: Fraunces, serif fallback.
- Body text: Inter, sans-serif fallback.
- Tags and subtitle: monospace.
- Heading weight: 900 for card titles and 900 for the main portfolio heading.

Typography is loaded through Google Fonts with a CDN dependency.

## 4. Layout System

- Maximum grid width: `1200px`.
- Desktop columns: 4.
- Main gap: `2rem`.
- Card radius: `32px`.
- Card padding: `3rem 2.5rem`.
- Tablet and small desktop gap: `1.5rem`.
- Mobile card padding: `2.5rem 2rem`.

The header and Project 02 card span two columns on desktop. The internship-document card and Projects 01, 03 and 04 use one column.

## 5. Responsive Behaviour

| Viewport | Columns | Span behavior |
|---|---:|---|
| Above 1024 px | 4 | `.span-2-col` spans two columns |
| 1024 px and below | 2 | `.span-2-col` spans two columns |
| 640 px and below | 1 | `.span-2-col` spans one column |

The body uses horizontal overflow protection and top/bottom padding of `5rem 2rem`.

## 6. Components

| Component | Purpose | Implementation |
|---|---|---|
| Header card | Introduce the author and role | Static `.header-card` |
| Project card | Link to a PDF deliverable | `.bento-card.interactive-card` |
| Document card | List credential PDFs | `.bento-card` and `.doc-link` |
| Tags | Identify project disciplines | `.tag` |
| Icon wrapper | Present colored Feather icons | `.icon-wrapper` |

## 7. Navigation

Navigation is intentionally direct rather than route-based:

- Project cards open repository-relative PDF links.
- Document links open repository-relative PDF links.
- The offer letter is present in the repository but is not shown as a card link.
- Links use `target="_blank"`.

## 8. Interaction and Animation

- GSAP reveals `.bento-card` elements with `opacity: 0`, `y: 30`, staggered timing and `power2.out`.
- ScrollTrigger starts the reveal when the grid reaches 85% of the viewport.
- Hover lifts a card by 6 px, scales it to 1.01, strengthens the shadow and border, brightens tags and reveals link icons.
- Hover timelines reverse on pointer exit.
- There is no custom keyboard interaction beyond native link behavior.

## 9. Accessibility

### Implemented

- Semantic `main`, heading, paragraph, and anchor elements.
- Viewport metadata.
- Image alternative text on README assets.

### Not verified

- Keyboard-only focus styling.
- Automated contrast checks.
- Reduced-motion preferences.
- Screen-reader testing.
- PDF and Figma document accessibility.

## 10. Existing Visual References

Project previews and source files are available in [projects/](projects/). The repository also contains [project-banner.svg](assets/documentation/project-banner.svg) and [system-architecture.svg](assets/documentation/diagrams/system-architecture.svg).

No page screenshots were detected in the source repository before the README banner assets were added.

## 11. Known Limitations

- CDN resources are required for full visual fidelity.
- External assets can fail without a local fallback.
- Motion behavior should honor `prefers-reduced-motion`, but it does not yet have explicit handling.
- Card hover feedback is pointer-oriented; native links are not given a stronger custom focus treatment.
