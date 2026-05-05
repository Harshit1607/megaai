# Phase 3: Streaming & Serving - Plan

Implement the real-time video processing pipeline, MJPEG streaming, and data retrieval endpoints.

## 1. Video Processing Pipeline

- [ ] **Task 1.1: Implement `StreamingService`**
    - Create `backend/app/services/streaming.py`.
    - Implement a thread-safe `StreamManager` class to hold the `latest_frame`.
    - Implement an async `frame_generator` to yield MJPEG chunks.
- [ ] **Task 1.2: Frame Ingestion Endpoint**
    - Create `backend/app/api/v1/endpoints/video.py`.
    - Implement `POST /feed` to receive raw image bytes.
    - Integration: Call `detector_service.detect()` and `drawing_service.draw_roi()`.
    - Update the `StreamManager` with the processed image.

## 2. Serving & Retrieval

- [ ] **Task 2.1: Implement `GET /stream`**
    - Expose the `StreamingResponse` using the `frame_generator`.
- [ ] **Task 2.2: Implement `GET /roi/history`**
    - Create `backend/app/api/v1/endpoints/roi.py`.
    - Fetch detection records from the database (latest 50 by default).

## 3. Integration & Simulation

- [ ] **Task 3.1: Register routers in `main.py`**
    - Add `video` and `roi` routers.
- [ ] **Task 3.2: Create `scratch/simulate_feed.py`**
    - A script that reads a local image and POSTs it to `/feed` repeatedly to test the stream.

## 4. Verification

- [ ] **Task 4.1: Stream Health Check**
    - Verify the MJPEG stream opens in a browser.
- [ ] **Task 4.2: Data Integrity Check**
    - Verify that `POST /feed` results in a new entry in the `detections` table.

---
*Phase: 03-streaming-serving*
*Plan finalized: 2026-05-06*
