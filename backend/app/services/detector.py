import mediapipe as mp
import numpy as np
from PIL import Image
import io
from typing import Optional, Tuple, List
from pydantic import BaseModel

class ROIBoundingBox(BaseModel):
    x: float
    y: float
    w: float
    h: float
    
class FaceDetector:
    def __init__(self, min_detection_confidence: float = 0.5):
        self.mp_face_detection = mp.solutions.face_detection
        self.detector = self.mp_face_detection.FaceDetection(
            model_selection=0, 
            min_detection_confidence=min_detection_confidence
        )

    def detect(self, image_bytes: bytes) -> Tuple[Optional[ROIBoundingBox], Optional[Tuple[int, int]]]:
        """
        Detects a face in the image and returns the ROI and image dimensions.
        """
        try:
            # Load image using Pillow (Constraint: No OpenCV)
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            width, height = img.size
            image_array = np.array(img)

            # Process image with Mediapipe
            results = self.detector.process(image_array)

            if not results.detections:
                return None, (width, height)

            # Assume only one face as per requirements
            detection = results.detections[0]
            bbox = detection.location_data.relative_bounding_box

            roi = ROIBoundingBox(
                x=bbox.xmin,
                y=bbox.ymin,
                w=bbox.width,
                h=bbox.height
            )

            return roi, (width, height)
        except Exception as e:
            print(f"Detection error: {e}")
            return None, None

    def close(self):
        self.detector.close()

# Singleton instance
detector_service = FaceDetector()
