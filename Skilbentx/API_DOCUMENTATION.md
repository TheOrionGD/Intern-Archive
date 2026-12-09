# API Documentation

## 1. API Status

No application HTTP API is implemented in this repository.

Related documentation:

- [Architecture](ARCHITECTURE.md)
- [Database schema](DATABASE_SCHEMA.md)
- [User flows](USER_FLOW.md)
- [Security](SECURITY.md)

## 2. Base URL

No API base URL exists. The static portfolio uses relative URLs to repository files.

## 3. API Versioning

No API versioning scheme exists.

## 4. Authentication

No API authentication is required or implemented.

## 5. Endpoints

No application endpoints are implemented. The browser uses direct static resource links, for example:

- `projects/SKILLCAFT_UIUX-01.pdf`
- `projects/SKILLCAFT_UIUX-02.pdf`
- `projects/SKILLCAFT_UIUX-03.pdf`
- `projects/SKILLCAFT_UIUX-04.pdf`
- `documents/UIUX-Certificate_1_1.pdf`
- `documents/UIUX-LOR_1_1.pdf`

The offer letter is available at `documents/UIUX-Offer Letter_1_1.pdf` but is not linked from `index.html`.

## 6. Request and Response Schemas

Not applicable. Static file delivery is controlled by the browser and hosting provider.

## 7. HTTP Statuses

No application status codes are defined. Host behavior, such as 404 responses, is deployment-dependent.

## 8. Validation and Error Formats

No API validation or JSON error format exists.

## 9. Authorization, Rate Limits and Webhooks

No authorization rules, rate limits or webhooks are implemented.

## 10. External Integrations

The portfolio loads visual dependencies through CDNs:

- Google Fonts
- Feather Icons
- GSAP
- ScrollTrigger

These are client-side assets, not application APIs.
