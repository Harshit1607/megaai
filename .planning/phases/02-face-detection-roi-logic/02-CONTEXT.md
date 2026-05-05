# Phase 2: Face Detection & ROI Logic - Context

**Gathered**: 2026-05-05
**Status**: Ready for planning
**Source**: User request and Project Initialization

<domain>
## Phase Boundary

This phase implements the core intelligence of VisionTrack. It consumes images/frames and produces ROI data and processed images. It relies on the infrastructure from Phase 1 and provides the logic for Phase 3 (Streaming).

</domain>

<decisions>
## Implementation Decisions

### 1. Detection Library
- **Mediapipe (BlazeFace)**: Selected for its balance of performance and accuracy. It works well in CPU-only environments (Docker slim).

### 2. Drawing Library
- **Pillow (PIL)**: Strictly enforced to avoid OpenCV. Used for all frame manipulation and rectangle drawing.

### 3. Coordinate System
- Mediapipe returns normalized coordinates (0.0 to 1.0).
- Our utility will map these to pixel coordinates based on the input frame's dimensions.

### 4. Data Storage
- Detections will be stored in the PostgreSQL database using the `Detection` model created in Phase 1.

</decisions>

<canonical_refs>
## Canonical References

- [.planning/PROJECT.md](file:///e:/Vs%20Code/megaai/.planning/PROJECT.md)
- [.planning/REQUIREMENTS.md](file:///e:/Vs%20Code/megaai/.planning/REQUIREMENTS.md)
- [backend/app/models/detection.py](file:///e:/Vs%20Code/megaai/backend/app/models/detection.py)

</canonical_refs>

<specifics>
## Specific Ideas

- The `FaceDetector` should be a singleton or managed via a lifespan event to avoid re-loading the model for every frame.
- The `DrawingService` should support customizable colors and line thicknesses for the ROI box.

</specifics>

<deferred>
## Deferred Ideas

- MJPEG Streaming (Phase 3).
- Real-time frontend updates (Phase 4).

</deferred>

---
*Phase: 02-face-detection-roi-logic*
*Context gathered: 2026-05-05*
