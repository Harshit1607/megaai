import sys
import os
import io
from PIL import Image

# Add backend to path
sys.path.append(os.path.join(os.getcwd(), 'backend'))

from app.services.detector import detector_service
from app.services.drawing import drawing_service

def test_on_local_image(image_path, output_path):
    print(f"Testing on {image_path}...")
    
    with open(image_path, "rb") as f:
        image_bytes = f.read()
    
    # 1. Detect
    roi, dims = detector_service.detect(image_bytes)
    
    if not roi:
        print("No face detected.")
        return

    print(f"Detected face at: {roi}")
    
    # 2. Draw
    processed_bytes = drawing_service.draw_roi(image_bytes, roi)
    
    # 3. Save
    with open(output_path, "wb") as f:
        f.write(processed_bytes)
    
    print(f"Saved processed image to {output_path}")

if __name__ == "__main__":
    # To run this, provide a path to a jpg image
    if len(sys.argv) > 1:
        test_on_local_image(sys.argv[1], "processed_test.jpg")
    else:
        print("Please provide an image path: python scratch/test_detect.py sample.jpg")
