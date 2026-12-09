# Paskrypan - UI/UX Design Documentation

This design documentation reflects [src/style.css](src/style.css), [src/landing.css](src/landing.css), and the two existing HTML pages.

## Design Philosophy

Paskrypan uses a restrained Swiss-inspired visual system: high contrast, thin rules, minimal decoration, and direct labels.

## Approved Palette

| Role | Hex | Use |
|---|---|---|
| Silver | `#C0C0C0` | Status and neutral accents |
| Gold | `#C9A227` | Project identity accents |
| Warm gold | `#D4AF77` | Secondary badge accent |
| Charcoal | `#414A4C` | Documentation identity panel |
| Black | `#000000` | Rules, text, primary buttons |
| Warm white | `#F5F1E8` | Feature and document-adjacent surfaces |
| White | `#FFFFFF` | Main page surfaces |
| Muted text | `#4B5563` | Supporting text |
| Rule gray | `#E5E7EB` | Dividers |

The application also uses weak red, moderate amber, and strong green status colors defined in `src/style.css`.

## Typography

- Primary stack: `"Helvetica Neue"`, `Helvetica`, `Arial`, sans-serif
- Headings use light weight and tight negative letter spacing.
- Labels use uppercase tracking in some landing elements.
- History values use the same sans-serif stack with wrap support.

## Layout

- Landing navigation is constrained to a 72rem content width.
- The hero uses a 12-column desktop grid and six-column layout below 800 px.
- Feature cards span four columns and collapse below 800 px.
- The tool uses a 36rem centered container.
- Tool padding changes from 4rem to 2rem below 600 px.
- Checkbox controls use a two-column grid that becomes one column below 600 px.

## Reusable Components

| Component | Behavior |
|---|---|
| Text input | Bottom-border editing style |
| Password visibility button | Toggles input type and accessible label |
| Copy button | Copies input and temporarily displays “Copied!” |
| Strength bar | Changes width and color |
| Checkbox card | Custom checkmark over an invisible native checkbox |
| Primary button | Square black button with uppercase text |
| History card | Block revealed after password generation |

## Navigation

The landing page contains a project logo and a launch button. The tool page is a single-page interface with no application router or sidebar.

## Interaction and Motion

- Strength feedback updates on password input.
- HIBP lookup waits 500 ms after the latest input.
- Strength-bar width and card colors transition for 200 ms.
- Hover and focus states use black or tan/gold-adjacent contrast.
- Reduced-motion media queries disable transitions.

## Accessibility

Implemented:
- Viewport metadata
- Labels and `aria-label` attributes
- `aria-pressed` on the visibility control
- Visible keyboard focus outlines
- Native form controls

Not verified or limited:
- No automated accessibility testing
- No live-region status for every dynamic result
- No explicit clipboard permission feedback
- HIBP failure is console-only

## Visual References

- [Landing page preview](assets/documentation/screenshots/landing-preview.png)
- [Password tool preview](assets/documentation/screenshots/app-preview.png)
- [Project banner](assets/documentation/project-banner.svg)

## Known UI/UX Limitations

- The layout is dependent on a single static stylesheet path per page.
- The copy control has no explicit browser-api fallback.
- Long passwords wrap only in history values.
- HIBP failures do not have a visible error state.
- The zxcvbn bundle is loaded but no visual feedback comes from it.
