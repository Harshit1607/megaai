# Requirements

## 1. Backend API (FastAPI)

- **Video Ingestion Endpoint (`POST /video/feed`)**:
    - Accepts a video stream or sequence of frames.
    - Processes each frame for face detection.
    - Calculates the axis-aligned minimal bounding box (ROI).
    - Draws the ROI rectangle using Pillow.
    - Stores detection metadata (frame_id, timestamp, ROI coords) in PostgreSQL.
- **Video Serving Endpoint (`GET /video/stream`)**:
    - Serves the processed video feed using `multipart/x-mixed-replace`.
    - Native browser support via `<img>` tag.
- **ROI Data Endpoint (`GET /roi/data`)**:
    - Returns JSON data containing historical or real-time ROI coordinates.
- **Health Check Endpoint (`GET /health`)**:
    - Verifies connectivity to the database and detection model status.

## 2. Face Detection Logic (Mediapipe + Pillow)

- **Detection**: Use Mediapipe Face Detection model (BlazeFace).
- **Coordinate Mapping**: Map Mediapipe's normalized coordinates to pixel coordinates.
- **ROI Drawing**: Use `PIL.ImageDraw` to render a rectangle around the detected face.
- **Constraint**: No use of `cv2` (OpenCV) for any detection or drawing logic.

## 3. Data Storage (PostgreSQL)

- **Schema**:
    - `detections` table:
        - `id` (UUID/Primary Key)
        - `frame_id` (Integer)
        - `timestamp` (DateTime)
        - `roi_x` (Float)
        - `roi_y` (Float)
        - `roi_w` (Float)
        - `roi_h` (Float)
        - `confidence` (Float)

## 4. Frontend Dashboard (Vite + React + CSS)

- **Live View**: Display the processed video feed in a central glassmorphism container.
- **ROI Stats**: Display real-time ROI coordinates and detection status.
- **Responsive Design**: Ensure the dashboard looks premium on mobile and desktop.
- **Tech**: Vite, React, Vanilla CSS (Glassmorphism, Google Fonts).

## 5. Infrastructure (Docker)

- **`docker-compose.yml`**:
    - `backend`: Python environment with Mediapipe, FastAPI, SQLAlchemy.
    - `frontend`: Node environment for Vite build.
    - `db`: PostgreSQL instance.
- **Volume persistence**: Ensure DB data survives restarts.

## 6. Documentation & Quality

- **README.md**: Clear instructions to run the project in 5 minutes using Docker.
- **Architecture Diagram**: Provided as a generated PNG artifact.
- **Testing**: Unit tests for detection logic and integration tests for API endpoints.
