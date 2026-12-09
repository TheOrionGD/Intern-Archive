# Database Documentation — Algorivexara

## 1. Database Technology and Configuration
Algorivexara does **not** use a relational or NoSQL database server. All persistence is handled client-side via **Browser `localStorage`**.

## 2. Entities (Client-Side State)
State is stored as JSON strings in `localStorage`, managed by `script.js`:
- **User Profile:** Username, XP, level, streak count.
- **Submissions / Solved Challenges:** List of completed challenge IDs and timestamps.
- **Leaderboard:** Local ranking entries derived from user XP.

## 3. Data Lifecycle
1. **Create:** Initialized with default profile values on first load if `localStorage` is empty.
2. **Read:** Parsed from `localStorage` on page load.
3. **Update:** Serialized back to `localStorage` whenever XP or submissions change.
4. **Delete:** Cleared when the user clicks **Sign Out** or clears browser site data.

## 4. Migrations and Seed Data
Not applicable (no database server).

## 5. Data Integrity Considerations
- Relies on browser `localStorage` availability; falls back to in-memory state if unavailable.

---
*Cross-references: [ARCHITECTURE.md](ARCHITECTURE.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)*
