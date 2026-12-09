# Paskrypan - User Flow

## Roles

Paskrypan has one user role: a visitor. No registration, login, or permissions exist.

## Landing Page Flow

```mermaid
flowchart TD
    A["Open index.html"] --> B["Read Paskrypan overview"]
    B --> C["Select Open the password tool"]
    C --> D["Open src/app.html"]
```

## Password Analysis Flow

```mermaid
sequenceDiagram
    participant User
    participant Tool

    User->>Tool: Enter password
    Tool->>Tool: Check character classes and length
    Tool->>Tool: Calculate entropy and crack-time estimate
    Tool-->>User: Show strength and feedback
    Tool->>Tool: Wait 500 ms
    Tool->>Tool: Send SHA-1 prefix to HIBP
    Tool-->>User: Show breach warning or remain silent
```

## Password Generation Flow

```mermaid
flowchart TD
    A["Open generator"] --> B["Set optional keyword"]
    B --> C["Set length 12–64"]
    C --> D["Select character categories"]
    D --> E{"Any category or keyword?"}
    E -->|No| F["Show alert"]
    E -->|Yes| G["Create CSPRNG values"]
    G --> H["Mix optional SHA-256 keyword hash"]
    H --> I["Guarantee selected categories"]
    I --> J["Shuffle with Fisher-Yates"]
    J --> K["Place password in input"]
    K --> L["Add to history, limit five"]
    L --> M["Run analysis"]
```

## Copy and Visibility Flow

1. Select the copy button.
2. The app copies the current input with `navigator.clipboard.writeText`.
3. On success, the copy icon temporarily becomes “Copied!”.
4. Select the eye button to toggle between password and text input types.
5. The accessible label and icon update accordingly.

## Error and Exception Paths

| Condition | Behavior |
|---|---|
| Generated length below 12 | Length is changed to 12 and an alert is shown |
| No category or keyword | Alert asks for a category or keyword |
| Keyword longer than length | No blocking behavior; keyword is hashed, not appended |
| HIBP request fails | Error is logged to console |
| Password shorter than six | HIBP lookup is not started |
| Clipboard unavailable or rejected | No success confirmation; no verified fallback |

## Session Handling

No login or logout state exists. Page reload or close discards the in-memory history. Password text remains in the DOM until changed or cleared by the browser/user.

## Role-Specific Workflow

All visitors have the same capabilities. No role-specific navigation or restrictions exist.
