# Database Documentation — Meteoclimora

## 1. Database Technology and Configuration
- **Technology:** MongoDB with **Mongoose (`^8.3.1`)**.
- **Connection:** Configured via `MONGODB_URI` in `.env` and connected in `server.js`.

## 2. Collections / Entities
Defined in `models/`:
- **Users:** Account credentials (`bcryptjs`-hashed passwords) and profile data.
- **Saved Locations:** Bookmarked cities associated with a user.
- **Weather Alerts:** User-defined threshold rules (temperature, humidity, wind speed, AQI).

## 3. Data Lifecycle
1. **Create:** Users register, save cities, and create alert rules.
2. **Read:** Dashboard queries saved locations and alerts on login.
3. **Update/Delete:** Users can manage saved locations and alerts.

## 4. Migrations and Seed Data
- `dump-db.js` is included in the root for database inspection/dumping.

## 5. Data Integrity Considerations
- Passwords are hashed with `bcryptjs` before storage.

---
*Cross-references: [ARCHITECTURE.md](ARCHITECTURE.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)*
