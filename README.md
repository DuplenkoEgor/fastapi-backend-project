# Uptime Site Monitor

REST API service for monitoring website availability and response times.

## Planned Stack
- Python 3.12+
- FastAPI
- PostgreSQL + SQLAlchemy + Alembic
- httpx (async)
- Docker & Docker Compose
- pytest

## Database Schema

### `sites`
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `int` | PK | Unique site identifier |
| `url` | `str` | UNIQUE | Target URL to monitor |
| `name` | `str` | | Display name (e.g., "Google") |
| `check_interval` | `int` | | Check interval in seconds |
| `created_at` | `datetime` | | Record creation timestamp |

### `checks`
| Column | Type | Constraints | Description |
| :--- | :--- | :--- | :--- |
| `id` | `int` | PK | Unique check identifier |
| `site_id` | `int` | FK → `sites.id` (ON DELETE CASCADE) | Reference to the monitored site |
| `status_code` | `int` | NULLABLE | HTTP response status code |
| `response_time_ms` | `float` | NULLABLE | Response time in milliseconds |
| `is_up` | `bool` | | Availability flag (`2xx`/`3xx`) |
| `checked_at` | `datetime` | INDEX | Timestamp of the check |

## API Endpoints

| Method | Path | Description |
| :--- | :--- | :--- |
| `POST` | `/sites` | Add a new site to monitoring |
| `GET` | `/sites` | List all sites with their latest status |
| `GET` | `/sites/{site_id}/history` | Get check history for a site (paginated) |
| `DELETE` | `/sites/{site_id}` | Remove a site and its check history |
| `POST` | `/sites/{site_id}/check` | Trigger an immediate async check |
