from PIL import Image, ImageDraw
import io
from typing import Tuple
from app.services.detector import ROIBoundingBox

class DrawingService:
    @staticmethod
    def draw_roi(image_bytes: bytes, roi: ROIBoundingBox, color: str = "red", thickness: int = 3) -> bytes:
        """
        Draws an axis-aligned bounding box (ROI) on the image using Pillow.
        """
        try:
            # Load image using Pillow (Constraint: No OpenCV)
            img = Image.open(io.BytesIO(image_bytes)).convert("RGB")
            width, height = img.size
            
            # Map normalized coordinates to pixel coordinates
            left = int(roi.x * width)
            top = int(roi.y * height)
            right = int((roi.x + roi.w) * width)
            bottom = int((roi.y + roi.h) * height)
            
            # Ensure coordinates are within image bounds
            left = max(0, left)
            top = max(0, top)
            right = min(width, right)
            bottom = min(height, bottom)

            # Draw the rectangle
            draw = ImageDraw.Draw(img)
            draw.rectangle([left, top, right, bottom], outline=color, width=thickness)

            # Save back to bytes
            output = io.BytesIO()
            img.save(output, format="JPEG")
            return output.getvalue()
        except Exception as e:
            print(f"Drawing error: {e}")
            return image_bytes

drawing_service = DrawingService()
