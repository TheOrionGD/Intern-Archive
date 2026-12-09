# User Journey Documentation

## 1. Roles and Permissions

| Role | Permissions |
|---|---|
| Public visitor | View the page and open public repository files |
| Contributor | Requires GitHub repository access to edit files |

No application login or role-based authorization exists.

Related documentation:

- [README](README.md)
- [Design](DESIGN.md)
- [Architecture](ARCHITECTURE.md)
- [API documentation](API_DOCUMENTATION.md)

## 2. Registration and Login

No registration or login journey is implemented.

## 3. Onboarding

The first visit presents the portfolio directly. The header identifies the author and SkillCraft internship role.

## 4. Main Navigation Flow

```mermaid
flowchart TD
    classDef gold fill:#F8F6F0,stroke:#C9A227,stroke-width:2px,color:#414A4C
    classDef silver fill:#F2F2F2,stroke:#C0C0C0,stroke-width:2px,color:#414A4C

    A["Open index.html"]:::gold --> B["View author header"]:::silver
    B --> C{"Select card"}
    C --> D["Open project PDF"]:::gold
    C --> E["Open Figma source"]:::silver
    C --> F["Open credential PDF"]:::gold
```

## 5. Project Journey

1. The visitor selects one of Projects 01-04.
2. The browser opens the linked PDF in a new tab.
3. For Projects 02-04, the visitor can open the repository `.fig` source directly from `projects/`.

## 6. Credential Journey

1. The visitor selects the Internship Docs card.
2. The visitor selects the certificate or letter of recommendation.
3. The browser opens the selected PDF.
4. The offer letter can be opened directly from `documents/`; it is not a card link.

## 7. Form and Submission Flows

No forms or submissions exist.

## 8. Error and Exception Paths

- Missing or renamed resources produce browser or host navigation behavior.
- CDN failure can prevent fonts, icons or animation code from loading.
- The page has no custom fallback interface.

## 9. Logout and Session Handling

No session or logout behavior exists. Closing or leaving the page ends the static interaction.

## 10. Responsive Journey

At 1024 px and below, cards reflow into two columns. At 640 px and below, cards reflow into one column. Direct resource actions remain unchanged.
