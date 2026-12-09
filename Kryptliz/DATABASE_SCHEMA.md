# Database & Storage Schema — Kryptliz

## 1. Overview

Neither `Paskrypan` nor `VigilCage` uses a relational or NoSQL database server:
- **`Paskrypan`**: Stateless; all password analysis and generation occur in transient browser memory.
- **`VigilCage`**: Uses structured file-based forensic storage inside `VigilCage/lab_logs/`.

## 2. Verified File Entities (`VigilCage/lab_logs/`)

| Artifact | Format | Purpose |
|---|---|---|
| `keys_<host>_<timestamp>_<id>.jsonl` | JSON Lines | Timestamped input capture events (quarantined as `*.quarantined`) |
| `keys_<host>_<timestamp>_<id>.txt` | Plain Text | Human-readable mirror of captured events (quarantined as `*.quarantined`) |
| `manifest_<id>.json` | JSON | Chain-of-custody manifest with SHA-256 hashes of session artifacts |
| `remediation_audit.jsonl` | JSON Lines | Append-only audit log of blue-team process terminations and quarantines |

See [Paskrypan/DATABASE_SCHEMA.md](Paskrypan/DATABASE_SCHEMA.md) and [VigilCage/DATABASE_SCHEMA.md](VigilCage/DATABASE_SCHEMA.md) for full details.
