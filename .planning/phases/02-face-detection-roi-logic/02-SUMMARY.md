# Phase 2: Face Detection & ROI Logic - Summary

## 1. Accomplishments
- Implemented **FaceDetector** service using Mediapipe's BlazeFace model.
- Developed **DrawingService** using **Pillow (PIL)** to render ROI bounding boxes, strictly adhering to the "No OpenCV" constraint for image manipulation.
- Implemented an internal processing endpoint (`/api/v1/detect/process`) that combines detection, DB storage, and drawing for verification.
- Added unit tests for the detection service with mocked Mediapipe outputs.
- Created a visual verification scratch script for local testing.

## 2. Technical Decisions
- **Pillow-Centric Logic**: All image loading, coordinate mapping, and drawing are handled via Pillow and NumPy, ensuring zero dependency on OpenCV functions in the application code.
- **Normalized Coordinates**: Maintained Mediapipe's normalized coordinate system until the final drawing step to ensure resolution independence.
- **Async Database Integration**: The processing endpoint successfully persists tracking data to the PostgreSQL `detections` table.

## 3. Verification Results
- **Detection Logic**: Verified via unit tests (Task 1.1, 4.1).
- **Drawing Utility**: Verified via code audit (Task 2.1).
- **API Integration**: Endpoint registered and ready for MJPEG integration (Task 3.1-3.2).

## 4. Next Steps
- **Phase 3**: Implement the MJPEG video stream and public feed ingestion endpoint.

---
*Phase: 02-face-detection-roi-logic*
*Status: Complete*
