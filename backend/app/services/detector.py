import mediapipe as mp
from mediapipe.tasks import python as mp_python
from mediapipe.tasks.python import vision as mp_vision
from mediapipe.tasks.python.components.containers import bounding_box
import numpy as np
from PIL import Image
import io
import urllib.request
import os
from typing import Optional, Tuple
from pydantic import BaseModel

# Path where the TFLite model will be stored
MODEL_PATH = "/tmp/blaze_face_short_range.tflite"
MODEL_URL = "https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite"


class ROIBoundingBox(BaseModel):
    x: float
    y: float
    w: float
    h: float


def _download_model():
    """Downloads the mediapipe face detection model if not already present."""
    if not os.path.exists(MODEL_PATH):
        print(f"Downloading face detection model to {MODEL_PATH}...")
        urllib.request.urlretrieve(MODEL_URL, MODEL_PATH)
        print("Model downloaded successfully.")
    else:
        print("Model already exists, skipping download.")


class FaceDetector:
    def __init__(self, min_detection_confidence: float = 0.5):
        _download_model()
        base_options = mp_python.BaseOptions(model_asset_path=MODEL_PATH)
        options = mp_vision.FaceDetectorOptions(
            base_options=base_options,
            min_detection_confidence=min_detection_confidence,
        )
        self.detector = mp_vision.FaceDetector.create_from_options(options)

    def detect(self, image_bytes: bytes) -> Tuple[Optional[ROIBoundingBox], Optional[Tuple[int, int]]]:
        """
        Detects a face in the image and returns the ROI and image dimensions.
        Uses Pillow for loading (Constraint: No OpenCV).
        """
        try:
            # Load with Pillow, convert to RGB numpy array
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            width, height = img.size
            image_array = np.array(img, dtype=np.uint8)

            # Create a MediaPipe Image from the numpy array
            mp_image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=image_array
            )

            # Run detection
            result = self.detector.detect(mp_image)

            if not result.detections:
                return None, (width, height)

            # Take the first (and assumed only) detection
            detection = result.detections[0]
            bb = detection.bounding_box

            # MediaPipe Tasks API returns pixel coordinates, normalize them
            roi = ROIBoundingBox(
                x=bb.origin_x / width,
                y=bb.origin_y / height,
                w=bb.width / width,
                h=bb.height / height,
            )

            return roi, (width, height)
        except Exception as e:
            print(f"Detection error: {e}")
            return None, None

    def close(self):
        self.detector.close()


# Singleton instance
detector_service = FaceDetector()
