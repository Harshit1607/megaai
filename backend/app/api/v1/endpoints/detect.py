from fastapi import APIRouter, File, UploadFile, Depends
from fastapi.responses import Response
from app.services.detector import detector_service
from app.services.drawing import drawing_service
from app.core.database import get_db
from app.models.detection import Detection
from sqlalchemy.ext.asyncio import AsyncSession
import base64

router = APIRouter()

@router.post("/process")
async def process_image(
    file: UploadFile = File(...),
    db: AsyncSession = Depends(get_db)
):
    """
    Internal endpoint to test detection and drawing.
    In Phase 3, this logic will move to the video feed handler.
    """
    image_bytes = await file.read()
    
    # 1. Detect Face
    roi, (width, height) = detector_service.detect(image_bytes)
    
    if not roi:
        return {"status": "no face detected"}
        
    # 2. Store ROI in Database
    new_detection = Detection(
        x=roi.x,
        y=roi.y,
        w=roi.w,
        h=roi.h
    )
    db.add(new_detection)
    await db.commit()
    
    # 3. Draw ROI on image
    processed_image = drawing_service.draw_roi(image_bytes, roi)
    
    # 4. Return Data
    return {
        "roi": {
            "x": roi.x,
            "y": roi.y,
            "w": roi.w,
            "h": roi.h
        },
        "image_processed": base64.b64encode(processed_image).decode("utf-8")
    }
