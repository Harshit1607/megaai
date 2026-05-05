# Phase 3: Streaming & Serving - Context

**Gathered**: 2026-05-06
**Status**: Ready for planning
**Source**: User request and Phase 2 completion

<domain>
## Phase Boundary

This phase builds the data transportation and visualization pipeline. It connects the logic from Phase 2 (Detection/Drawing) to the public API. It handles incoming video frames, processes them, and serves a live MJPEG stream.

</domain>

<decisions>
## Implementation Decisions

### 1. Streaming Protocol
- **MJPEG**: Selected for its simplicity and native browser support. Delivered via `multipart/x-mixed-replace`.

### 2. Frame Buffer Mechanism
- **Shared State**: A global `latest_frame` variable or a simple `asyncio.Queue` (with a max size of 1) to ensure low latency. We want the *latest* frame, not a backlog.

### 3. API Design
- `POST /api/v1/video/feed`: Ingests frames.
- `GET /api/v1/video/stream`: Serves the MJPEG feed.
- `GET /api/v1/roi/data`: Serves the detection metadata.

### 4. Concurrency
- Use `asyncio` for the streaming generator to avoid blocking the main event loop.

</decisions>

<canonical_refs>
## Canonical References

- [.planning/PROJECT.md](file:///e:/Vs%20Code/megaai/.planning/PROJECT.md)
- [.planning/REQUIREMENTS.md](file:///e:/Vs%20Code/megaai/.planning/REQUIREMENTS.md)
- [backend/app/services/detector.py](file:///e:/Vs%20Code/megaai/backend/app/services/detector.py)
- [backend/app/services/drawing.py](file:///e:/Vs%20Code/megaai/backend/app/services/drawing.py)

</canonical_refs>

<specifics>
## Specific Ideas

- The `GET /stream` endpoint should set `Cache-Control: no-cache`.
- ROI history should return data in reverse chronological order (latest first).

</specifics>

<deferred>
## Deferred Ideas

- Polished Frontend Dashboard (Phase 4).
- Production deployment hardening (Phase 5).

</deferred>

---
*Phase: 03-streaming-serving*
*Context gathered: 2026-05-06*
