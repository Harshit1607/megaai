# Phase 2: Face Detection & ROI Logic - Plan

Integrate Mediapipe for face detection and implement ROI extraction and Pillow-based drawing logic.

## 1. Core Detection Service

- [ ] **Task 1.1: Implement `FaceDetector` service**
    - Create `backend/app/services/detector.py`.
    - Initialize Mediapipe Face Detection (BlazeFace).
    - Implement a method `detect(image_data)` that returns normalized bounding box coordinates.
- [ ] **Task 1.2: ROI Calculation Utility**
    - Implement logic to convert normalized coordinates to pixel coordinates.
    - Calculate the axis-aligned minimal bounding box (ROI).

## 2. Drawing & Visualization (Constraint: No OpenCV)

- [ ] **Task 2.1: Implement `DrawingService`**
    - Create `backend/app/services/drawing.py`.
    - Use **Pillow (PIL)** to open images/frames from byte arrays.
    - Draw a rectangle around the detected face using `ImageDraw`.
    - Convert the processed image back to bytes for the response.

## 3. API Integration (Internal)

- [ ] **Task 3.1: Create internal detection endpoint**
    - Create `backend/app/api/v1/endpoints/detect.py`.
    - Accept an image file (multipart), process it, and return JSON with ROI data + processed image bytes (base64 or direct stream).
- [ ] **Task 3.2: Register endpoint in `main.py`**

## 4. Verification & Testing

- [ ] **Task 4.1: Unit Tests for Detection**
    - Create `backend/app/tests/test_detection.py`.
    - Mock Mediapipe output and verify pixel-to-coordinate mapping.
- [ ] **Task 4.2: Visual Verification Script**
    - Create a scratch script `scratch/test_detect.py` that takes a local image, runs the detector + drawing, and saves the output to `artifacts/`.

---
*Phase: 02-face-detection-roi-logic*
*Plan created: 2026-05-05*
