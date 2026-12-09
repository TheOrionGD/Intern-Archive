# Paskrypan - Database Schema

## Database Status

Paskrypan has **no database**.

No tables, collections, migrations, indexes, seed data, connection strings, or ORM configuration are present in the repository.

## Runtime Data Structures

The only verified data structures are in browser memory:

| Structure | Location | Type | Lifecycle |
|---|---|---|---|
| Password input | DOM `#passwordInput` | String | Until changed or page reload |
| Generated password history | `passwordHistory` | Array of strings | Maximum five; cleared on reload |
| Generator length | DOM range input | Number | Current page state |
| Character category flags | DOM checkboxes | Boolean | Current page state |
| Optional keyword | DOM text input | String | Current page state |

## Fields

No database fields exist. The existing runtime values are not persisted entities.

## Relationships

No database relationships exist.

## Constraints

- Password history length is capped at five in `src/script.js`.
- Password input is not sent to any database.
- Generated password text remains in DOM and JavaScript memory.

## Data Lifecycle

Values are created in browser memory, used for analysis or generation, and discarded on page reload or close.

## Migrations and Seeds

Not applicable.

## Integrity Considerations

The application does not attempt to authenticate, store, encrypt, or synchronize data. Breach lookup is not a database operation; it is a call to an external range API.
