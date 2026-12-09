# Development Task Tracking

## Status legend

- **Completed:** Implemented and source-verified.
- **In progress:** No active task is recorded.
- **Pending:** Not implemented or not operatively verified.
- **Known limitation:** Existing behavior or configuration gap.

## Completed

| Task | Evidence | Status |
|---|---|---|
| Build Algorivexara UI and state | `Algorivexara/script.js` | Completed |
| Build Tickorhythra modes | `Tickorhythra/main.js` | Completed |
| Build Arcadynovexa game pages | `Arcadynovexa/client/` and `script/` | Completed |
| Build portfolio page | `Narrativisora/index.html` | Completed |
| Build Meteoclimora Express routes | `Meteoclimora/src/routes/` | Completed |
| Build Meteoclimora Mongoose models | `Meteoclimora/src/models/` | Completed |
| Build Meteoclimora frontend router/views | `Meteoclimora/public/js/` | Completed |

## In progress

No in-progress work is tracked in source or Git history.

## Pending

| Priority | Task | Dependency |
|---|---|---|
| High | Add automated tests | Test framework and test cases |
| High | Verify live MongoDB deployment | MongoDB instance |
| High | Verify OpenWeather integration | Valid API key and network |
| High | Align Meteoclimora browser mock state with server state | API/local-storage decision |
| Medium | Restore a root catalog page | Confirmed static hosting structure |
| Medium | Remove or replace placeholder portfolio links | Verified project URLs/content |
| Medium | Add CI/CD workflow | Hosting and test decisions |

## Known bugs and defects

No reproducible defects are recorded in issues or tests. The following source-confirmed risks are not confirmed runtime bugs:

- Missing root `index.html` in the current snapshot.
- Meteoclimora public README contains endpoints no longer matching source route names.
- Meteoclimora `dump-db.js` database-name variables contain `DATABSE` spelling, shared with server fallback behavior.
- Meteoclimora PDF footer describes NOAA/Doppler sources not evidenced by its weather provider integration.
- Meteoclimora public API stores passwords in browser `localStorage` for mock authentication.
- Automatic demo seeding creates a known password when the database has no users.

## Technical debt

- Public local-storage API behavior overlaps server API behavior.
- No test framework or test scripts.
- CDN dependencies.
- No formal environment schema validation.
- No migration framework.
- No deployment or health-check documentation verified.

## Priority actions

1. Run Meteoclimora with a disposable local MongoDB instance and placeholder credentials.
2. Verify each server route in [API Documentation](API_DOCUMENTATION.md).
3. Add one focused test suite for auth and location/alert data access.
4. Decide whether browser mock mode or server mode is the supported Meteoclimora default.
