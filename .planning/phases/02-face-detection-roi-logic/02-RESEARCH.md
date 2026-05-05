# Phase 2: Face Detection & ROI Logic - Research

## 1. Mediapipe Face Detection Patterns

### Initialization
```python
import mediapipe as mp
mp_face_detection = mp.solutions.face_detection
face_detection = mp_face_detection.FaceDetection(model_selection=0, min_detection_confidence=0.5)
```
- `model_selection=0`: Short-range model (best for faces within 2m).
- `model_selection=1`: Full-range model (better for faces up to 5m).

### Processing
```python
results = face_detection.process(image_rgb)
if results.detections:
    for detection in results.detections:
        bbox = detection.location_data.relative_bounding_box
        # bbox.xmin, bbox.ymin, bbox.width, bbox.height (normalized 0.0-1.0)
```

## 2. Pillow Drawing Patterns

### Drawing Rectangles
```python
from PIL import Image, ImageDraw
img = Image.fromarray(image_rgb)
draw = ImageDraw.Draw(img)
draw.rectangle([left, top, right, bottom], outline="red", width=3)
```

### Byte Conversions
- **Input**: `io.BytesIO(byte_data)` -> `Image.open()`.
- **Output**: `Image.save(buffer, format="JPEG")` -> `buffer.getvalue()`.

## 3. Pixel Coordinate Mapping

```python
width, height = img.size
left = int(bbox.xmin * width)
top = int(bbox.ymin * height)
w = int(bbox.width * width)
h = int(bbox.height * height)
```

## 4. Potential Pitfalls

- **Color Space**: Mediapipe expects RGB. OpenCV (if used elsewhere) uses BGR. Pillow usually handles RGB correctly but we must be careful when converting from raw byte streams.
- **Headless Environment**: Mediapipe might try to import `cv2` for internal utilities. The `opencv-python-headless` package satisfies this without requiring X11.
- **Resource Management**: Model initialization is expensive. Use a context manager or a dedicated class to manage the lifecycle of the `FaceDetection` object.

---
*Phase: 02-face-detection-roi-logic*
*Research complete: 2026-05-05*
