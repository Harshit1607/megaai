import face_recognition
from PIL import Image
import io
import numpy as np
from typing import Optional, Tuple
from pydantic import BaseModel


class ROIBoundingBox(BaseModel):
    x: float
    y: float
    w: float
    h: float


class FaceDetector:
    def __init__(self):
        # face_recognition uses dlib's HOG detector under the hood.
        # No OpenGL, no PyTorch, no GPU required — pure CPU inference.
        pass

    def detect(self, image_bytes: bytes) -> Tuple[Optional[ROIBoundingBox], Optional[Tuple[int, int]]]:
        """
        Detects a face using the face_recognition library (dlib HOG model).
        Image loading is handled by Pillow (Constraint: No OpenCV for detection or drawing).
        Returns normalized [0..1] ROI coordinates.
        """
        try:
            # Load image via Pillow — NO OpenCV
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            width, height = img.size
            image_array = np.array(img)

            # face_recognition returns locations as (top, right, bottom, left) tuples
            locations = face_recognition.face_locations(image_array, model="hog")

            if not locations:
                return None, (width, height)

            # Only one face assumed per requirements
            top, right, bottom, left = locations[0]

            roi = ROIBoundingBox(
                x=left / width,
                y=top / height,
                w=(right - left) / width,
                h=(bottom - top) / height,
            )
            return roi, (width, height)
        except Exception as e:
            print(f"Detection error: {e}")
            return None, None


# Singleton instance
detector_service = FaceDetector()
