# Database Documentation — Arcadynovexa

## 1. Database Technology and Configuration
Arcadynovexa does **not** use a database server. Cross-page state is stored in **Browser `sessionStorage`**.

## 2. Entities (Client-Side State)
- **Player Configuration:** Array of player objects (name, custom color, score).
- **Game Selection:** Selected arena and grid/round settings.

## 3. Data Lifecycle
Created in `client/setup.html`, read by `client/<arena>.html`, and automatically cleared when the browser tab closes.

## 4. Migrations and Seed Data
Not applicable.

## 5. Data Integrity Considerations
If an arena is opened directly without `setup.html`, default player settings are used.

---
*Cross-references: [ARCHITECTURE.md](ARCHITECTURE.md) · [API_DOCUMENTATION.md](API_DOCUMENTATION.md)*
