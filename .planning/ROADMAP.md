# Roadmap

## Phase 1: Infrastructure & Foundation
**Goal**: Establish the containerized environment and database schema.

- [x] Initialize Docker Compose setup with Backend, Frontend, and PostgreSQL services.
- [x] Implement database schema using SQLAlchemy/Alembic.
- [x] Create FastAPI skeleton with basic health check and dependency injection for DB.
- [ ] Setup CI/CD skeleton (linting, basic tests).

## Phase 2: Face Detection & Image Processing
**Goal**: Implement face detection and ROI drawing without OpenCV.

- [x] Integrate Mediapipe Face Detection model.
- [x] Implement ROI calculation logic (axis-aligned minimal bounding box).
- [x] Implement frame drawing utility using Pillow (PIL).
- [x] Create unit tests for detection accuracy and drawing logic.

## Phase 3: API & Real-time Processing
**Goal**: Build the video processing pipeline and public endpoints.

- [x] Implement `POST /video/feed` for frame ingestion and processing.
- [x] Implement `GET /video/stream` for MJPEG-style video serving.
- [x] Implement `GET /roi/data` for retrieving detection history.
- [x] Ensure proper error handling for missing faces or invalid frames.

## Phase 4: Frontend Dashboard
**Goal**: Create a premium UI to display the feed and data.

- [x] Bootstrap Vite + React project.
- [ ] Design glassmorphism UI for the video player and stats sidebar.
- [ ] Integrate with Backend endpoints for live feed and ROI data polling.
- [ ] Implement responsive layout and micro-animations.

## Phase 5: Final Polish & Documentation
**Goal**: Finalize the project for delivery.

- [ ] Generate Architecture Diagram (PNG).
- [ ] Write comprehensive README.md with 5-minute setup guide.
- [ ] Perform visual audit and performance optimization.
- [ ] Conduct final UAT to verify all constraints (especially No-OpenCV).

---
*Last updated: 2026-05-06 after Phase 3 completion*
