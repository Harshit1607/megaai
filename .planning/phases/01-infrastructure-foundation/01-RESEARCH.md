# Phase 1: Infrastructure & Foundation - Research

## 1. Stack Recommendations

### FastAPI + PostgreSQL + Async SQLAlchemy 2.0
- **Version**: FastAPI 0.110+, SQLAlchemy 2.0.25+, PostgreSQL 16.
- **Pattern**: Use `async_sessionmaker` and `AsyncSession` for database interaction.
- **Why**: Modern FastAPI development thrives on async DB drivers (`asyncpg`) to handle high concurrency, which is critical for video metadata ingestion.

### Docker Setup for Python ML/Video Apps
- **Base Image**: `python:3.12-slim` for a balance of speed and size.
- **System Dependencies**: Even for Phase 1, the backend Dockerfile should include dependencies for future phases to avoid major rebuilds.
    - `libgl1`, `libglib2.0-0` (for Mediapipe/headless environments).
- **Network**: Use a dedicated Docker bridge network for internal service communication (`backend` -> `db`).

## 2. Implementation Patterns

### Database Migrations (Alembic)
- **Workflow**: Initialize Alembic with the `async` template.
- **Command**: `alembic init -t async migrations`.
- **Automation**: Include a startup script in the backend container to run `alembic upgrade head` before the server starts.

### Docker Compose Configuration
```yaml
services:
  db:
    image: postgres:16-alpine
    environment:
      - POSTGRES_DB=visiontrack
      - POSTGRES_USER=user
      - POSTGRES_PASSWORD=pass
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  backend:
    build: .
    environment:
      - DATABASE_URL=postgresql+asyncpg://user:pass@db:5432/visiontrack
    depends_on:
      - db
```

## 3. Potential Pitfalls

- **Async Connection Issues**: Ensure `asyncpg` is used in the `DATABASE_URL`. Standard `psycopg2` is synchronous.
- **Database Readiness**: The backend might try to connect before the DB is fully ready. Use a health check in the `db` service or a `wait-for-it` style script in the backend.
- **CORS**: Early setup of CORS in FastAPI is necessary for the Frontend to communicate from a different port in the development environment.

---
*Phase: 01-infrastructure-foundation*
*Research complete: 2026-05-05*
