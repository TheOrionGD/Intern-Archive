# UI/UX Design Documentation — Fenceminuq

> **Related documentation:** [README.md](README.md) · [PRD.md](PRD.md) · [USER_FLOW.md](USER_FLOW.md) · [TECH_STACK.md](TECH_STACK.md)

---

## 1. Design Philosophy and Principles

Fenceminuq's interface is designed for **operational clarity** and **role isolation**. Each user role (`super-admin`, `site-admin`, `workforce-supervisor`, `vendor-manager`, `worker`) receives a dedicated workspace tailored to its daily tasks, minimizing cognitive load and preventing unauthorized actions.

## 2. Colour Palette and Typography

- **Brand / Documentation Accent Palette:** Silver (`#C0C0C0`) and Gold (`#C9A227` / `#D4AF77`) paired with slate charcoal (`#414A4C`).
- **Application Styling:** Built with **Tailwind CSS v4** (`@tailwindcss/vite`) utility classes for consistent spacing, contrast, and theming across all 5 role modules.
- **Iconography:** `lucide-react` vector icons for crisp, uniform UI controls.

## 3. Spacing, Sizing, and Layout System

- Responsive grid and flex layouts powered by Tailwind CSS 4.
- Role-based dashboard shells with persistent navigation, header status indicators, and main content viewports.

## 4. Component Design and Reusable Patterns

- **Forms &amp; Validation:** `react-hook-form` with `@hookform/resolvers` for structured input handling.
- **Maps &amp; Geofencing:** `leaflet` and `react-leaflet` for interactive site boundary visualization.
- **Biometric Capture:** `react-webcam` paired with `@mediapipe/tasks-vision` and `@vladmandic/face-api` for client-side face detection before server submission.

## 5. Navigation and Page Layouts

Routing is managed by `react-router-dom` v7, with dedicated route files per module:
- `frontend/src/modules/super-admin/routes/super-admin.routes.tsx`
- `frontend/src/modules/site-admin/routes/`
- `frontend/src/modules/workforce-supervisor/routes/workforce-supervisor.routes.tsx`
- `frontend/src/modules/vendor-manager/routes/vendor-manager.routes.tsx`
- `frontend/src/modules/worker/routes/worker.routes.tsx`

## 6. Responsive Design Behaviour

- Configured as a Progressive Web App via `vite-plugin-pwa`.
- Adapts from desktop command-center views (Super Admin, Supervisor) to mobile-friendly check-in flows (Worker).

## 7. Interaction Patterns and Animations

- **Animations:** `framer-motion` (`^12.40.0`) for smooth transitions and micro-interactions.
- **Real-Time Updates:** `socket.io-client` (`^4.8.3`) updates supervisor attendance streams without manual page refreshes.

## 8. Accessibility Considerations

- Semantic HTML structure and Lucide icon labeling.
- Internationalization support via `i18next` and `react-i18next`.

## 9. Existing Screenshots and Design References

- No static screenshot assets are currently committed under `assets/documentation/screenshots/`.

## 10. Known UI/UX Limitations

- Visual regression tests and formal WCAG audit reports are not yet implemented.
