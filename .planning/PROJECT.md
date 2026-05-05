# VisionTrack API

## What This Is

VisionTrack is a containerized backend API and frontend dashboard designed for real-time face detection and tracking in video feeds. It processes incoming video, identifies the axis-aligned minimal bounding box (ROI) for a face, and serves both the modified video feed and the raw ROI data through a streamlined API.

## Core Value

Reliable, low-latency face tracking and ROI data extraction without dependency on the OpenCV Python library.

## Requirements

### Validated

(None yet — ship to validate)

### Active

- [ ] **Video Ingestion**: Endpoint to receive a video feed or stream.
- [ ] **Face Detection**: Detect a single face in each frame and calculate the axis-aligned minimal bounding box (ROI).
- [ ] **ROI Drawing**: Draw the ROI rectangle on each frame using Pillow (avoiding OpenCV).
- [ ] **Data Storage**: Store frame ROI coordinates and detection metadata in a PostgreSQL database.
- [ ] **Video Serving**: Endpoint to serve the processed video feed with the ROI drawn.
- [ ] **Data Serving**: Endpoint to serve historical or real-time ROI data.
- [ ] **Frontend Dashboard**: A premium UI to display the live video feed and ROI stats.
- [ ] **Containerization**: Full Docker Compose setup for the backend, frontend, and database.
- [ ] **Architecture Diagram**: Visual representation of the system design.

### Out of Scope

- [ ] **Multi-face Tracking**: Only one face is assumed to be present.
- [ ] **OpenCV Python Library**: Explicitly forbidden for detection and drawing tasks.
- [ ] **Cloud-specific Managed Services**: Building a portable, containerized solution instead of using AWS Rekognition or similar.

## Context

The project aims to demonstrate a decoupled architecture where video processing logic is isolated from standard computer vision libraries like OpenCV. It prioritizes modern backend practices (FastAPI) and high-quality frontend design (Vite + CSS).

## Constraints

- **Tech Stack**: Must use Python for backend, but NOT OpenCV (`cv2`) for detection or drawing.
- **Packaging**: Must be containerized using Docker.
- **ROI Type**: Must be an axis-aligned minimal bounding box.
- **Database**: Must use a database appropriate for relational tracking data (PostgreSQL chosen).

## Key Decisions

| Decision | Rationale | Outcome |
|----------|-----------|---------|
| FastAPI | High performance, asynchronous support for streaming. | — Pending |
| Mediapipe | Modern, fast face detection that doesn't require OpenCV for its core logic. | — Pending |
| Pillow (PIL) | Robust library for image manipulation to replace OpenCV's drawing functions. | — Pending |
| PostgreSQL | Industry standard for relational tracking data. | — Pending |
| Vite + React | Modern, fast development and premium UI capabilities. | — Pending |

## Evolution

This document evolves at phase transitions and milestone boundaries.

**After each phase transition** (via `/gsd-transition`):
1. Requirements invalidated? → Move to Out of Scope with reason
2. Requirements validated? → Move to Validated with phase reference
3. New requirements emerged? → Add to Active
4. Decisions to log? → Add to Key Decisions
5. "What This Is" still accurate? → Update if drifted

**After each milestone** (via `/gsd-complete-milestone`):
1. Full review of all sections
2. Core Value check — still the right priority?
3. Audit Out of Scope — reasons still valid?
4. Update Context with current state

---
*Last updated: 2026-05-05 after initialization*
