# UI/UX Design Documentation

## 1. Design philosophy

Quintaskv uses project-specific visual identities while maintaining a shared internship portfolio context.

## 2. Silver and gold palette

The repository-wide documentation palette is:

| Role | Value | Use |
|---|---|---|
| Gold | `#C9A227` | Primary emphasis |
| Deep gold | `#D4AF77` | Secondary emphasis |
| Silver | `#C0C0C0` | Neutral/status text |
| Charcoal silver | `#414A4C` | Panel backgrounds |

Project-specific colors remain defined in their own CSS.

```mermaid
flowchart LR
  Gold["#C9A227"] --> Primary["Primary emphasis"]
  Silver["#C0C0C0"] --> Neutral["Neutral text and status"]
  Charcoal["#414A4C"] --> Panel["Document and project panels"]
```

## 3. Typography

- Meteoclimora uses Plus Jakarta Sans, Inter, Sora, and Geist through Google Fonts.
- Tickorhythra uses Outfit and JetBrains Mono according to its existing CSS.
- Algorivexara uses a custom dark IDE-oriented type system.
- Arcadynovexa uses Orbitron, Rajdhani, and Inter.
- Narrativisora uses the styles in `styles.css`.

Typography is not globally normalized across projects.

## 4. Layout and spacing

- Static projects use CSS Flexbox and/or Grid.
- Meteoclimora uses Tailwind utility classes loaded by CDN and custom variables.
- Meteoclimora router switches templates at 1024px: 1023px and below is mobile; 1024px and above is desktop.
- Tickorhythra includes mobile-specific bottom-sheet/modal behavior.
- Arcadynovexa uses CSS Grid for game selection and per-game layouts.

## 5. Component patterns

| Project | Reusable patterns |
|---|---|
| Algorivexara | Sidebar navigation, challenge cards, editor, mock terminal, toast UI |
| Tickorhythra | Tab panels, glass cards, modals, SVG progress, lap table |
| Arcadynovexa | Header bar, game cards, setup screen, canvas particle layer |
| Narrativisora | Navigation bar, content sections, cards, buttons |
| Meteoclimora | Desktop/mobile layouts, shared top/navigation components, views, toast, loader |

## 6. Navigation and page layouts

- Algorivexara uses SPA tab switching in `script.js`.
- Tickorhythra switches tab panels.
- Arcadynovexa navigates between separate HTML pages, with setup state in `sessionStorage`.
- Narrativisora uses anchor navigation.
- Meteoclimora uses hash routing and route guards.

## 7. Interaction patterns

- Buttons trigger timers, tabs, games, and form submissions.
- Meteoclimora uses asynchronous API methods and toast notifications.
- Arcadynovexa uses Web Audio and canvas particles.
- Tickorhythra uses keyboard shortcuts and synthesized audio.
- Algorivexara uses mock execution output and local state updates.

## 8. Accessibility

No formal automated accessibility audit is present. Existing HTML includes labels and viewport metadata in several entry pages, but the repository does not document a complete WCAG conformance claim.

Recommended manual checks include keyboard navigation, visible focus states, color contrast, reduced-motion support, form labels, and screen-reader text.

## 9. Visual references

Existing branding assets:

- [Repository logo](LOGO.png)
- [Algorivexara logo](Algorivexara/logo.png)
- [Tickorhythra logo](Tickorhythra/logo.png)
- [Portfolio logo](Narrativisora/logo.png)

No dedicated screenshot or architecture diagram directory is present.

## 10. Known UI/UX limitations

- Static projects are not connected to a shared root catalog in the current snapshot.
- Meteoclimora depends on CDN assets for complete styling and fonts.
- Meteoclimora public API state can differ from server-persisted state.
- No automated visual regression or accessibility testing is configured.
