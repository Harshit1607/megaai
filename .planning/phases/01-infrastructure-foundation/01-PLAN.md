# Phase 1: Infrastructure & Foundation - Plan

Establish the containerized foundation for the VisionTrack project, including Backend (FastAPI), Database (PostgreSQL), and Frontend (Vite) orchestration.

## 1. Project Skeleton & Backend Setup

Initialize the core directory structure and backend dependencies.

- [ ] **Task 1.1: Create directory structure**
    - Create `backend/`, `frontend/`, `docker/`, and `migrations/` directories.
- [ ] **Task 1.2: Define backend dependencies**
    - Create `backend/requirements.txt` with `fastapi`, `uvicorn`, `sqlalchemy[asyncio]`, `asyncpg`, `alembic`, `pydantic-settings`, `python-multipart`.
    - **Note**: Add `mediapipe` and `pillow` now to prepare for Phase 2.
- [ ] **Task 1.3: Initialize FastAPI application**
    - Create `backend/app/main.py` with a basic `/health` endpoint and CORS middleware.
- [ ] **Task 1.4: Setup environment configuration**
    - Create `.env.example` and a pydantic-settings model in `backend/app/core/config.py`.

## 2. Database & Persistence Layer

Configure the PostgreSQL database and migration system.

- [ ] **Task 2.1: Define SQLAlchemy models**
    - Create `backend/app/models/detection.py` with the `Detection` table schema (x, y, w, h, timestamp).
- [ ] **Task 2.2: Setup database session management**
    - Create `backend/app/core/database.py` with async engine and session factory.
- [ ] **Task 2.3: Initialize Alembic**
    - Run `alembic init -t async migrations` and configure `env.py` to recognize the `Detection` model.

## 3. Containerization (Docker)

Orchestrate the services using Docker Compose.

- [ ] **Task 3.1: Create Backend Dockerfile**
    - Implement multi-stage build using `python:3.12-slim`.
    - Install system dependencies: `libgl1`, `libglib2.0-0`, `ffmpeg`.
- [ ] **Task 3.2: Create Frontend Dockerfile (Skeleton)**
    - Use `node:20-slim` for a basic Vite dev environment.
- [ ] **Task 3.3: Create `docker-compose.yml`**
    - Define `backend`, `frontend`, and `db` services.
    - Setup health checks for `db` to ensure `backend` waits appropriately.

## 4. Frontend Foundation

Bootstrap the Vite project.

- [ ] **Task 4.1: Initialize Vite + React**
    - Run `npm create vite@latest frontend -- --template react` (Skeleton only).
- [ ] **Task 4.2: Basic UI skeleton**
    - Create a simple layout to verify frontend-backend communication.

## 5. Verification

- [ ] **Task 5.1: Phase 1 Smoke Test**
    - Run `docker-compose up --build`.
    - Verify `backend` health check returns `{"status": "ok"}`.
    - Verify `db` migrations ran successfully.
    - Verify `frontend` is accessible on mapped port.

---
*Phase: 01-infrastructure-foundation*
*Plan created: 2026-05-05*
